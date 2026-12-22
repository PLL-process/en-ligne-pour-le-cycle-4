#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Règle d'or n°394 — la correction démontre, la manipulation est guidée.

Pascal, 22/12/2026 : « les corrections doivent justifier la réponse car bien souvent on a la correction sans savoir la
raison […] démontrer un résultat comme pour un exercice de maths bien corrigé » ; « on demande d'entrer des IP, sans
donner la méthode avec captures d'écran à l'appui ou courte vidéo didactique » ; « valable pour n'importe quel logiciel
ou site comme Vittascience » ; « le tout fera l'objet d'une vulgarisation scientifique afin d'être compris par tous ».

PÉRIMÈTRE — les pages d'élève des trois thèmes (séquences, TP, ateliers, activités), hors archive, hors QCM.

Mesuré, donc établi :
  D1  ✘  une page n'est pas à jour avec sa donnée `demonstrations_*.json` (poser.py --verifier-tout).
  D2  ⚠  une correction dont plus de six éléments sur dix (paragraphes, lignes) donnent une réponse sans aucune raison :
         ni « pourquoi », « parce que », « car », « donc », « sinon »…, ni calcul écrit.
         Une correction lue en entier et jugée suffisante est notée dans `_outils/demonstration/relues.json`, avec son motif et
         l'empreinte de son texte : elle ne compte plus, sauf si son texte change.
  D3  ⚠  un « Pourquoi » qui répète la réponse : il n'apporte pas quatre mots que la question et la réponse ne disaient déjà.
  D4  ⚠  la page fait manipuler un logiciel ou un site, et ne guide pas ce geste (ni bloc `.methode`, ni la suite d'images
         « geste » de la n°32).
  D5  ✘  une majuscule de nom perdue au début d'une raison (« pC1 garde son adresse », « wPC300N »).
Le nombre de ⚠ par page est noté dans `_outils/demonstration/etat.json` : il ne peut que baisser. Une page qui en gagne est
en défaut (✘). `--ecrire` met le registre à jour, seulement à la baisse (ou pour une page nouvelle avec --ecrire-tout).

NON mesuré, à juger à l'œil : que la raison soit la bonne, qu'elle soit comprise par un élève, que la capture montre le bon
endroit. Le modèle à suivre : 5e_C4.7 ; la méthode : skill `correction-demontree`.

Usage : python3 _outils/controle_correction_demontree.py [--liste] [--ecrire|--ecrire-tout] [chemin…]
Sortie : 0 rien en défaut · 1 au moins un ✘ · 2 rien lu.
"""
import hashlib, html, json, pathlib, re, subprocess, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
ETAT = RACINE / "_outils/demonstration/etat.json"
RELUES = RACINE / "_outils/demonstration/relues.json"     # corrections lues en entier par une personne ou une session : la raison y est déjà
RAISON = re.compile(r"pourquoi|parce qu|\bcar\b|puisqu|\bdonc\b|en effet|\bsinon\b|c'est ce qui|cela (vient|montre|prouve|permet|veut)|sert à"
                    r"|pour (que|ne pas|éviter|savoir)|[0-9]\s*[×÷*/+−-]\s*[0-9]|[0-9]\s*=\s*[0-9]|=\s*[0-9]|\bsi\b .{3,70}[,:]|grâce|à cause|empêche|évite"
                    r"|on (vérifie|cherche|sait|compare)|: (il|elle|on|c'est|cela|ce|ton|ta|tes)\b|comme (un|une|le|la) |\bpas « [^»]+» ?:|✘ « [^»]+» ?:|ne suffit|il manque|il faut|\bmais\b.{12,}|— (il|elle|on|c'est|cela|parce)\b", re.I)
OUTILS = {"Packet Tracer": r"packet ?tracer", "Filius": r"\bfilius\b", "Vittascience": r"vittascience", "Tinkercad": r"tinkercad", "mBlock": r"mblock",
          "Onshape": r"onshape", "FreeCAD": r"freecad", "Scratch": r"\bscratch\b", "draw.io": r"draw\.io|diagrams\.net", "GanttProject": r"ganttproject",
          "Tableur": r"\btableur\b|libreoffice calc|\bexcel\b", "EdPy": r"\bedpy\b"}
# pages qui guident déjà chaque geste (relues le 22/12/2026) : fais, ce que tu vois, pourquoi, image du résultat
GUIDENT = {"tp_5e_de_onshape.html": "Onshape", "tp_5e_de_calottes.html": "Onshape", "tp_4e_socle_assemblage.html": "Onshape", "tp_3e_boitier_etanche.html": "Onshape"}
GESTE = re.compile(r"\b(clique|cliquer|ouvre|ouvrir|onglet|glisse|glisser|menu|coche|cocher|tape|taper|télécharge|sélectionne)\b", re.I)


def texte(x):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x))).strip()


def empreinte(c):
    """L'empreinte du texte : si la correction change, elle redevient à relire."""
    return hashlib.sha1(re.sub(r"\W", "", texte(c)).encode()).hexdigest()[:12]


def relues():
    return {x["empreinte"] for x in json.loads(RELUES.read_text(encoding="utf-8"))["corrections"]} if RELUES.exists() else set()


def pages(args):
    if args: return [pathlib.Path(a).resolve() for a in args]
    l = subprocess.check_output(["git", "-C", str(RACINE), "ls-files", "-z", "theme-*.html"]).decode().split("\0")
    return [RACINE / f for f in l if re.search(r"/(sequence|tp|atelier|activite)[^/]*\.html$", f) and "_archive" not in f]


def mots(t):
    return {m[:6] for m in re.findall(r"[a-zà-ÿ0-9œ.]{3,}", t.lower())} - {"pourqu", "les", "des", "une", "est", "que", "qui", "pour", "dans", "avec", "son", "ses", "pas"}


def juger(p):
    s = re.sub(r"<!--(?! demonstration-394).*?-->|<script.*?</script>|<style.*?</style>|<svg.*?</svg>", "", p.read_text(encoding="utf-8"), flags=re.S)
    D2, D3, D4, D5 = [], [], [], []
    vues = relues()
    for c in re.findall(r'<details class="[^"]*\bcorrection\b[^"]*"[^>]*>(.*?)</details>', s, re.S):
        if 'class="demo' in c: continue                    # la correction porte une démonstration
        b = [x for x in (texte(y) for y in re.findall(r"<(?:p|li|tr)\b[^>]*>(.*?)</(?:p|li|tr)>", c, re.S)) if len(x) > 12]
        if b and sum(not RAISON.search(x) for x in b) / len(b) > .6 and empreinte(c) not in vues: D2.append(" ".join(b)[:110])
    for m in re.finditer(r"<p>((?:(?!</p>).)*?→ <b>(?:(?!</p>).)*?)<br>\s*Pourquoi\s*:\s*((?:(?!</p>).)*?)</p>", s, re.S):
        if len(mots(texte(m[2])) - mots(texte(m[1]))) < 4: D3.append("%s ← %s" % (texte(m[1])[-90:], texte(m[2])[:110]))
    for m in re.finditer(r"(?:»|&raquo;) ?: ([a-z][A-Z][A-Z0-9][\w-]*)", html.unescape(s)): D5.append(m[1])
    t = texte(re.sub(r'<details class="[^"]*\bcorrection\b.*?</details>', "", s, flags=re.S))
    faits = {html.unescape(x) for x in re.findall(r'data-logiciel="([^"]+)"', s)}
    if p.name in GUIDENT: faits.add(GUIDENT[p.name])
    for motif, nom in (("geste_vitta", "Vittascience"), ("geste_tableur|geste_activite", "Tableur")):          # la suite d'images de la n°32
        if re.search(r'<img[^>]+src="[^"]*(?:%s)' % motif, s): faits.add(nom)
    for nom, pat in OUTILS.items():
        k = list(re.finditer(pat, t, re.I))
        if len(k) >= 4 and nom not in faits and sum(bool(GESTE.search(t[max(0, i.start() - 160):i.end() + 160])) for i in k) >= 2: D4.append(nom)
    return D2, D3, D4, D5


def main(a):
    args = [x for x in a if not x.startswith("--")]; ko = 0
    r = subprocess.run([sys.executable, str(RACINE / "_outils/demonstration/poser.py"), "--verifier-tout"], capture_output=True, text=True)
    for l in (r.stdout + r.stderr).splitlines():
        if l.startswith("✘"): ko += 1; print("✘ D1 " + l[2:])
    P = [p for p in pages(args) if p.exists()]
    if not P: print("⛔ aucune page lue"); return 2
    etat = json.loads(ETAT.read_text(encoding="utf-8")) if ETAT.exists() else {}
    tot = [0, 0, 0]; neuf = dict(etat)
    for p in P:
        D2, D3, D4, D5 = juger(p); rel = p.relative_to(RACINE).as_posix(); n = [len(D2), len(D3), len(D4)]
        for i in range(3): tot[i] += n[i]
        for x in D5: ko += 1; print("✘ D5 %s : « %s »" % (p.name, x))
        av = etat.get(rel, [0, 0, 0])
        for nom, x, y in zip(("D2 correction sans raison", "D3 « pourquoi » qui répète", "D4 logiciel non guidé"), n, av):
            if x > y and "--ecrire-tout" not in a: ko += 1; print("✘ %s : %s, %d au lieu de %d au plus" % (p.name, nom, x, y))
        if "--ecrire-tout" in a or all(x <= y for x, y in zip(n, av)): neuf[rel] = n
        if "--liste" in a and any(n):
            print("· %s" % p.name)
            for k, L in (("D2", D2), ("D3", D3), ("D4", D4)):
                for x in L: print("    %s %s" % (k, x))
    if not args and ("--ecrire" in a or "--ecrire-tout" in a):
        ETAT.write_text(json.dumps({k: v for k, v in sorted(neuf.items()) if any(v) and (RACINE / k).exists()}, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    dm = sum(len(re.findall(r'<section class="demo"', p.read_text(encoding="utf-8"))) for p in P); me = sum(len(re.findall(r'<section class="methode"', p.read_text(encoding="utf-8"))) for p in P)
    print("%d page(s) lue(s) · %d démonstration(s), %d méthode(s) · reste : %d correction(s) sans raison, %d « pourquoi » qui répète(nt), %d logiciel(s) non guidé(s)" % (len(P), dm, me, *tot))
    print("✅ aucun écart nouveau (n°394)" if not ko else "⛔ %d écart(s) (n°394)" % ko)
    return 1 if ko else 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
