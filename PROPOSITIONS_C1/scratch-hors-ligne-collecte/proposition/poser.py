# -*- coding: utf-8 -*-
"""Pose (ou met à jour) le bloc « réseau » de la règle d'or n°384 dans les pages du site.

    python3 _outils/hors_ligne/poser.py --tout                    # toutes les pages vivantes (sauf l'attente, ci-dessous)
    python3 _outils/hors_ligne/poser.py <page.html> […]           # ces pages
    python3 _outils/hors_ligne/poser.py --verifier --tout         # ne rien écrire : chaque page porte-t-elle le bloc à jour ?
    python3 _outils/hors_ligne/poser.py --tout --avec-attente     # y compris les pages de `en_attente.txt`

Le bloc (`reseau.css` + `reseau.js`, ce dossier) se place juste avant le DERNIER `</body>` de la page, entre deux
marqueurs « hors-ligne … : début / fin ». Il ne porte qu'une donnée propre à la page : `data-racine`, le chemin
relatif de la page à la racine du site (où vivent `sw.js` et `hors-ligne.html`). Rien d'autre dans la page n'est touché.

Les pages vivantes sont celles que lit `controle_hors_ligne.mjs` : tout le dépôt sauf `.git`, `node_modules`,
`_archive-anciennes-versions`, `_outils/` et `_generation/`. Deux pages sont à part : `hors-ligne.html` (la page de secours du service
worker, qui ne vit à aucune adresse fixe) et `index.html` (posé par `make_index.py`, qui l'importe d'ici).

`en_attente.txt` : les chemins (ou fragments de chemin) que d'autres sessions tiennent au moment de la pose
(clé de voûte n°383, skill `session-autonome` § 4). Ils sont SAUTÉS et comptés ; on les pose quand leur ligne de
`CHANTIERS_EN_COURS.md` est « fini », avec `--avec-attente`, puis on vide le fichier.

`--tout` écrit aussi `_ressources-communes/hors-ligne/fichiers.json` : pour chaque dossier qui contient une page, les
images, sons, films et modèles qu'il porte (hors sous-dossiers `_…`, et hors dossiers d'autres pages). Le service
worker s'en sert pour garder une séquence entière, y compris les fichiers dont la page construit le nom en JavaScript
(les voix `Audio/pompe_etape` + n + `.mp3`), qu'une lecture du HTML ne voit pas. `--verifier --tout` le vérifie.

Sortie (n°299) : 0 tout est à jour (ou posé) · 1 au moins une page sans bloc, ou avec un bloc périmé (--verifier),
ou une page où aucune place n'a été trouvée · 2 rien n'a été lu.
"""
import os
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
DEPOT = ICI.parent.parent
VERSION = "v1"
DEBUT = ("<!-- hors-ligne %s : début — règle d'or n°384, le site se garde ; source unique : "
         "_outils/hors_ligne/ (poser.py). Ne pas le modifier dans la page. -->" % VERSION)
FIN = "<!-- hors-ligne %s : fin -->" % VERSION
BLOC_RE = re.compile(r"<!-- hors-ligne [^ ]+ : début.*?<!-- hors-ligne [^ ]+ : fin -->", re.S)
# `_generation/` : la fabrication (sources, bancs enseignant), pas des pages d'élève — 24/12/2026
IGNORES = {".git", "node_modules", "_archive-anciennes-versions", "_outils", "_generation"}
A_PART = {"hors-ligne.html"}


def racine_de(page: pathlib.Path) -> str:
    rel = os.path.relpath(DEPOT, page.resolve().parent).replace(os.sep, "/")
    return "./" if rel == "." else rel + "/"


def bloc(racine: str) -> str:
    css = (ICI / "reseau.css").read_text(encoding="utf-8")
    js = (ICI / "reseau.js").read_text(encoding="utf-8")
    return (DEBUT + "\n<style>\n" + css + "</style>\n<script data-racine=\"%s\">\n" % racine + js + "</script>\n" + FIN)


def poser(html: str, racine: str) -> str:
    """Rend la page avec le bloc à jour, ou lève ValueError (deux blocs)."""
    b = bloc(racine)
    trouves = BLOC_RE.findall(html)
    if len(trouves) > 1:
        raise ValueError("%d blocs « hors-ligne » dans la page" % len(trouves))
    if trouves:
        return BLOC_RE.sub(lambda _m: b, html, count=1)
    pos = html.lower().rfind("</body>")
    if pos >= 0:
        return html[:pos] + b + "\n" + html[pos:]
    pos = html.lower().rfind("</html>")
    if pos >= 0:
        return html[:pos] + b + "\n" + html[pos:]
    return html.rstrip("\n") + "\n" + b + "\n"


def retirer(html: str) -> str:
    """L'inverse de `poser` — pour les bancs et un retrait voulu."""
    return re.sub(r"\n?" + BLOC_RE.pattern + r"\n?", "\n", html, flags=re.S) if BLOC_RE.search(html) else html


def pages_vivantes():
    out = []
    for d, sous, fichiers in os.walk(DEPOT):
        sous[:] = sorted(s for s in sous if s not in IGNORES and not s.startswith("."))
        for f in sorted(fichiers):
            if f.lower().endswith(".html"):
                p = pathlib.Path(d) / f
                if p.relative_to(DEPOT).as_posix() in A_PART:
                    continue
                out.append(p)
    return out


EXT_FICHIERS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".svg", ".ico", ".mp3", ".ogg", ".oga", ".opus", ".wav",
                ".m4a", ".mp4", ".webm", ".vtt", ".glb", ".gltf", ".js", ".css", ".json", ".woff", ".woff2", ".ttf", ".otf",
                ".pdf"}
TAILLE_MAX = 20 * 1024 * 1024
LISTE = DEPOT / "_ressources-communes" / "hors-ligne" / "fichiers.json"


def projet_scratch_eleve(f):
    """Les départs sont au premier niveau de Scratch/ ; les corrigés ne sont jamais précollectés."""
    return f.parent.name.lower() == "scratch" and bool(re.search(r"_(?:eleve|depart|a_corriger)\.sb3$", f.name, re.I))


def liste_fichiers(pages):
    """{dossier de page (relatif, finissant par /) : [fichiers à garder, relatifs à la racine]}."""
    import json
    dossiers = sorted({p.parent.relative_to(DEPOT).as_posix() + "/" for p in pages if p.parent != DEPOT})
    out = {}
    for d in dossiers:
        autres = [g for g in dossiers if g != d and g.startswith(d)]
        fichiers = []
        for racine, sous, noms in os.walk(DEPOT / d):
            sous[:] = sorted(s for s in sous if not s.startswith(("_", ".")) and s != "node_modules")
            for n in sorted(noms):
                f = pathlib.Path(racine) / n
                rel = f.relative_to(DEPOT).as_posix()
                if (f.suffix.lower() not in EXT_FICHIERS and not projet_scratch_eleve(f)) or any(rel.startswith(g) for g in autres):
                    continue
                if n.startswith(("manifest", "mission_", "trois_lignes", "vocabulaire_", "qcm_aides", "documents_qcm")) and f.suffix == ".json":
                    continue          # données de fabrication, lues par les outils, pas par la page
                if f.stat().st_size > TAILLE_MAX:
                    continue
                fichiers.append(rel)
        if fichiers:
            out[d] = fichiers
    return json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True) + "\n"


def attente():
    f = ICI / "en_attente.txt"
    if not f.exists():
        return []
    return [l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def en_attente(p: pathlib.Path, motifs) -> bool:
    rel = p.relative_to(DEPOT).as_posix()
    return any(m in rel for m in motifs)


def main(args):
    verifier = "--verifier" in args
    tout = "--tout" in args
    avec_attente = "--avec-attente" in args
    noms = [a for a in args if not a.startswith("--")]
    if tout:
        pages = pages_vivantes()
    elif noms:
        pages = [pathlib.Path(n).resolve() for n in noms]
    else:
        print(__doc__)
        return 2
    motifs = [] if (avec_attente or not tout) else attente()
    poses = a_jour = sautes = refus = 0
    for p in pages:
        if motifs and en_attente(p, motifs):
            sautes += 1
            continue
        html = p.read_text(encoding="utf-8")
        try:
            neuf = poser(html, racine_de(p))
        except ValueError as e:
            print("✘ %s : %s" % (p.relative_to(DEPOT), e))
            refus += 1
            continue
        if neuf == html:
            a_jour += 1
        elif verifier:
            print("✘ %s : %s" % (p.relative_to(DEPOT), "bloc périmé (relancer poser.py)" if BLOC_RE.search(html) else "sans bloc"))
            refus += 1
        else:
            p.write_text(neuf, encoding="utf-8")
            poses += 1
    if not pages:
        print("Aucune page lue : NON VÉRIFIÉ (n°299).")
        return 2
    if tout:
        liste = liste_fichiers(pages)
        if verifier:
            if not LISTE.exists() or LISTE.read_text(encoding="utf-8") != liste:
                print("✘ %s : périmé (relancer poser.py --tout)" % LISTE.relative_to(DEPOT))
                refus += 1
        elif not LISTE.exists() or LISTE.read_text(encoding="utf-8") != liste:
            LISTE.write_text(liste, encoding="utf-8")
            print("✎ %s écrit" % LISTE.relative_to(DEPOT))
    print("hors-ligne (n°384) : %d page(s) lue(s) · %d à jour · %d %s · %d en attente (autres sessions) · %d refus"
          % (len(pages), a_jour, poses, "posée(s) ou mise(s) à jour", sautes, refus))
    return 1 if refus else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
