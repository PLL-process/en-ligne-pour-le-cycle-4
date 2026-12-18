# -*- coding: utf-8 -*-
"""resoudre_conflits_communs.py — résoudre les conflits des fichiers communs pendant une fusion ou un rebasage.

    python3 _outils/resoudre_conflits_communs.py [--sans-regenerer]

À lancer quand `git merge origin/main` (ou `git rebase`) s'arrête sur un conflit. Né le 05/12/2026 : ce jour-là, trois
PR parallèles ont buté trois fois sur le journal (chaque lot ajoute son entrée à la fin), et deux fusions faites bloc
par bloc ont rendu `nouveautes.json` et `index_complements.json` illisibles (une virgule manquante entre deux blocs).

Ce que fait l'outil, fichier par fichier (les autres conflits restent à la main, et il les nomme) :

  JOURNAL_DES_DECISIONS.md   les deux côtés sont vrais (skill livraison-depot-cycle4) : dans chaque bloc en conflit,
                             les lignes de main d'abord, puis celles du lot. Refus si un même numéro de règle d'or
                             apparaît deux fois dans le registre (deux lots ont pris le même : à renuméroter).
  nouveautes.json            la version de main, plus en tête les entrées que le lot a ajoutées (lues contre l'ancêtre
                             commun) ; le JSON est relu avant d'être écrit.
  _outils/index_complements.json
                             la version de main, plus ce que le lot a changé : lignes ajoutées à `_lisezmoi`, groupes
                             d'`acces_rapide` et de `ranges_ailleurs` ajoutés ou modifiés (clé : groupe ou code + chemin).
                             Refus si les deux côtés ont changé le même groupe différemment.
  index.html, README.md, audit_couverture.csv / .json, catalogue_ressources.json et _ressources-communes/recherche/
                             (catalogue, plein_texte, lexique .js), competences.html, tableau-de-bord-qualite.html,
                             parcours-revision.html, _ressources-communes/parcours/banque_*.js
                             fichiers engendrés : jamais fusionnés à la main ; la version de main, puis
                             `build_audit.py` et `make_index.py` (sauf --sans-regenerer).

Côtés : pendant une fusion (`git merge origin/main`), « ours » est le lot et « theirs » est main ; pendant un rebasage,
c'est l'inverse. L'outil le lit dans `.git` (MERGE_HEAD, rebase-merge, rebase-apply).

Sortie : 0 tout est résolu et ajouté (`git add`) · 1 un conflit reste à la main, nommé · 2 aucun conflit trouvé.
Banc : python3 _outils/tests_resoudre_conflits_communs.py
"""
import json
import os
import re
import subprocess
import sys

ENGENDRES = ["index.html", "README.md", "audit_couverture.csv", "audit_couverture.json",
             # 11/12/2026 — le catalogue et la recherche de l'index (_outils/catalogue/), engendrés par make_index.py
             "catalogue_ressources.json", "_ressources-communes/recherche/catalogue.js",
             "_ressources-communes/recherche/plein_texte.js", "_ressources-communes/recherche/lexique.js",
             # la carte des compétences et le tableau de bord qualité (_outils/catalogue/pages.py), même génération
             "competences.html", "tableau-de-bord-qualite.html",
             # le parcours de révision et sa banque de questions (pages.py, banque_parcours.mjs), même génération
             "parcours-revision.html", "_ressources-communes/parcours/banque_5e.js",
             "_ressources-communes/parcours/banque_4e.js", "_ressources-communes/parcours/banque_3e.js",
             # l'export Moodle des QCM pour Éléa (export_moodle_xml.mjs, relancé par make_index.py depuis le 18/12/2026)
             "_exports/moodle/5e.xml", "_exports/moodle/4e.xml", "_exports/moodle/3e.xml",
             "_exports/moodle/ateliers.xml", "_exports/moodle/INVENTAIRE.md"]
JOURNAL, NOUVEAUTES, COMPLEMENTS = "JOURNAL_DES_DECISIONS.md", "nouveautes.json", "_outils/index_complements.json"
BLOC = re.compile(r"^<<<<<<< [^\n]*\n(.*?)^=======\n(.*?)^>>>>>>> [^\n]*\n", re.S | re.M)


def git(*a, ok=False):
    r = subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8")
    if r.returncode and not ok:
        raise RuntimeError("git %s : %s" % (" ".join(a), r.stderr.strip()))
    return r.stdout


def en_rebasage():
    d = git("rev-parse", "--git-dir").strip()
    return os.path.isdir(os.path.join(d, "rebase-merge")) or os.path.isdir(os.path.join(d, "rebase-apply"))


def etage(n, f):
    """1 ancêtre commun, 2 « ours », 3 « theirs » ; None si le côté n'a pas le fichier."""
    r = subprocess.run(["git", "show", ":%d:%s" % (n, f)], capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


def cotes(f):
    """(ancêtre, main, lot) pour le fichier f."""
    base, ours, theirs = etage(1, f), etage(2, f), etage(3, f)
    return (base, ours, theirs) if en_rebasage() else (base, theirs, ours)


def resoudre_journal():
    s = open(JOURNAL, encoding="utf-8").read()
    rebase = en_rebasage()
    # dans le fichier, le haut d'un bloc est « ours » : le lot pendant une fusion, main pendant un rebasage
    def un(m):
        haut, bas = m.group(1), m.group(2)
        cote_main, cote_lot = (haut, bas) if rebase else (bas, haut)
        return cote_main.rstrip("\n") + "\n\n" + cote_lot
    s2, n = BLOC.subn(un, s)
    if re.search(r"^(<<<<<<<|>>>>>>>) ", s2, re.M):
        return "des marqueurs restent après résolution (bloc imbriqué ?) : à la main"
    numeros = re.findall(r"^\| ?(\d{1,4}) \|", s2.split("\n## ", 1)[0], re.M)
    doubles = sorted({x for x in numeros if numeros.count(x) > 1}, key=int)
    if doubles:
        return "le registre porte deux fois le numéro %s : deux lots ont pris le même, renuméroter l'un d'eux" % ", ".join(doubles)
    open(JOURNAL, "w", encoding="utf-8").write(s2)
    return None if n else "aucun bloc en conflit lu dans le journal"


def ecrire_json(f, d, modele):
    ind = 2 if modele and '\n  "' in modele[:300] else (1 if modele and '\n "' in modele[:300] else 2)
    texte = json.dumps(d, ensure_ascii=False, indent=ind) + ("\n" if (modele or "\n").endswith("\n") else "")
    json.loads(texte)
    open(f, "w", encoding="utf-8").write(texte)


def resoudre_nouveautes():
    base, main, lot = cotes(NOUVEAUTES)
    if main is None or lot is None:
        return "un côté a supprimé nouveautes.json : à la main"
    B = json.loads(base)["entrees"] if base else []
    M, L = json.loads(main), json.loads(lot)
    neuves = [e for e in L["entrees"] if e not in B and e not in M["entrees"]]
    M["entrees"] = neuves + M["entrees"]
    ecrire_json(NOUVEAUTES, M, main)
    return None


def _cle(g):
    return (g.get("groupe") or g.get("code") or "", g.get("chemin", ""))


def _fusion_liste(b, m, l, nom):
    """la liste de main, plus les éléments que le lot a ajoutés ou modifiés (contre l'ancêtre)."""
    bi = {_cle(g): g for g in b}
    out = list(m)
    pos = {_cle(g): i for i, g in enumerate(out)}
    for g in l:
        k = _cle(g)
        if k in bi and bi[k] == g:
            continue                                   # le lot n'y a pas touché
        if k in pos:
            gm = out[pos[k]]
            if gm == g:
                continue
            if k in bi and gm != bi[k]:
                return "%s : le groupe %s a changé des deux côtés, différemment — à la main" % (nom, " · ".join(k))
            out[pos[k]] = g
        else:
            out.append(g); pos[k] = len(out) - 1
    return out


def resoudre_complements():
    base, main, lot = cotes(COMPLEMENTS)
    if main is None or lot is None:
        return "un côté a supprimé index_complements.json : à la main"
    B, M, L = (json.loads(base) if base else {}), json.loads(main), json.loads(lot)
    for cle in ("acces_rapide", "ranges_ailleurs"):
        r = _fusion_liste(B.get(cle, []), M.get(cle, []), L.get(cle, []), cle)
        if isinstance(r, str):
            return r
        M[cle] = r
    lis = M.get("_lisezmoi", [])
    for x in L.get("_lisezmoi", []):
        if x not in B.get("_lisezmoi", []) and x not in lis:
            lis.append(x)
    M["_lisezmoi"] = lis
    ecrire_json(COMPLEMENTS, M, main)
    return None


def main(argv):
    regenerer = "--sans-regenerer" not in argv
    conflits = [f for f in git("diff", "--name-only", "--diff-filter=U").split("\n") if f]
    if not conflits:
        print("○ aucun fichier en conflit : rien à résoudre (sortie 2, n°299)")
        return 2
    print("%s en cours · %d fichier(s) en conflit" % ("rebasage" if en_rebasage() else "fusion", len(conflits)))
    restes, faits = [], []
    for f in conflits:
        if f == JOURNAL:
            e = resoudre_journal()
        elif f == NOUVEAUTES:
            e = resoudre_nouveautes()
        elif f == COMPLEMENTS:
            e = resoudre_complements()
        elif f in ENGENDRES:
            # la version de main ; régénérée plus bas
            git("checkout", "--ours" if en_rebasage() else "--theirs", "--", f)
            e = None
        else:
            e = "pas un fichier commun : à résoudre à la main"
        if e:
            restes.append((f, e))
        else:
            git("add", "--", f); faits.append(f)
    if regenerer and any(f in ENGENDRES for f in faits):
        for outil in ("_outils/build_audit.py", "_outils/make_index.py"):
            r = subprocess.run([sys.executable, outil], capture_output=True, text=True)
            if r.returncode:
                restes.append((outil, "a échoué : " + (r.stderr or r.stdout).strip()[-200:]))
        git("add", "--", *[f for f in ENGENDRES if os.path.exists(f)])
    for f in faits:
        print("  ✔ %s" % f)
    for f, e in restes:
        print("  ✘ %s — %s" % (f, e))
    if restes:
        print("⛔ %d conflit(s) à finir à la main" % len(restes))
        return 1
    print("✅ conflits des fichiers communs résolus et ajoutés ; relire `git diff --cached`, puis `git commit` (ou `git rebase --continue`)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
