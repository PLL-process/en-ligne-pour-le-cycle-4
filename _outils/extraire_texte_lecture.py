#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rend le texte d'une page tel qu'on le lit, ligne source par ligne source — pour une relecture en entier.

    python3 _outils/extraire_texte_lecture.py <page ou dossier>… --vers <dossier>     # un fichier .txt par page

Pour une séquence ou un atelier : le texte visible, chaque ligne précédée de son numéro dans le fichier source, les
figures par leurs mots (SVG en ligne) ou leur description (`alt`), les choix (« ◦ », « □ »), puis les lignes de script
qui portent les réponses attendues. Pour un QCM du gabarit maison : la banque `const QUESTIONS`, ligne par ligne.
La première ligne du fichier rendu est le chemin de la page. Rien n'est écrit dans le dépôt : `--vers` est obligatoire.

Une séquence du thème 1 fait 7 500 à 19 000 mots ; sa page, 400 Ko. Lire la page brute, c'est lire surtout du code :
c'est ainsi que l'audit du 21/11/2026 n'avait relu « aucune séance en entier ». Skill `relecture-ligne-a-ligne`.

Non rendu : ce qu'un script écrit au chargement, le texte des images (PNG, SVG liés), l'audio.
Codes de sortie (n°299) : 0 fait · 2 aucune page lue, ou `--vers` absent.
"""
import glob
import html
import os
import re
import sys

BANQUE = re.compile(r"(const|var|let)\s+QUESTIONS\s*=")
CLES = re.compile(r"\batt\s*=\s*\{|CHECKS\s*=|REPONSES|attendu")


def page(source):
    s = "\n".join("\x01%d\x02%s" % (i + 1, l) for i, l in enumerate(source.split("\n")))
    s = re.sub(r"<head\b.*?</head>|<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", "", s, flags=re.S)
    nu = lambda t: html.unescape(re.sub(r"<[^>]+>|\x01\d+\x02", "", t)).strip()
    s = re.sub(r"<svg\b.*?</svg>", lambda k: " [SVG : " + " / ".join(
        nu(t) for t in re.findall(r"<text\b.*?</text>|<title>.*?</title>|<desc>.*?</desc>", k.group(0), re.S)) + "] ", s, flags=re.S)
    s = re.sub(r'<img\b[^>]*alt="([^"]*)"[^>]*>', r" [IMAGE : \1] ", s)
    s = re.sub(r"<option\b[^>]*>", " ◦ ", s)
    s = re.sub(r"<input\b[^>]*>", " □ ", s)
    s = re.sub(r"<h([1-6])\b[^>]*>", lambda k: "\n" + "#" * int(k.group(1)) + " ", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</t[dh]>", " | ", s)))
    sortie = []
    for l in s.split("\n"):
        n = re.search("\x01(\\d+)\x02", l)
        l = re.sub(r"\s+", " ", re.sub("\x01\\d+\x02", "", l)).strip()
        if l:
            sortie.append(("%s: " % n.group(1) if n else "") + l)
    cles = ["%d: %s" % (i + 1, l.strip()[:1500]) for i, l in enumerate(source.split("\n")) if CLES.search(l)]
    return "\n".join(sortie) + ("\n\n=== RÉPONSES ATTENDUES (script) ===\n" + "\n".join(cles[-40:]) if cles else "")


def banque(source):
    L = source.split("\n")
    a = next(i for i, l in enumerate(L) if BANQUE.search(l))
    b = next((i for i in range(a + 1, len(L)) if re.match(r"\s*\]\s*;", L[i])), len(L) - 1)
    return "\n".join("%d: %s" % (i + 1, re.sub(r"data:[^\"']{200,}", "data…", L[i])) for i in range(a, b + 1))


def main(args):
    if "--vers" not in args or args.index("--vers") + 1 >= len(args):
        print(__doc__)
        return 2
    k = args.index("--vers")
    vers, args = args[k + 1], args[:k] + args[k + 2:]
    pages = []
    for a in args:
        pages += sorted(glob.glob(os.path.join(a, "**", "*.html"), recursive=True)) if os.path.isdir(a) else [a] if os.path.isfile(a) else []
    if not pages:
        print("Aucune page lue (n°299).", file=sys.stderr)
        return 2
    os.makedirs(vers, exist_ok=True)
    for p in pages:
        source = open(p, encoding="utf-8", errors="replace").read()
        t = banque(source) if BANQUE.search(source) else page(source)
        nom = os.path.basename(os.path.dirname(os.path.abspath(p))) + "__" + os.path.basename(p)[:-5] + ".txt"
        open(os.path.join(vers, nom), "w", encoding="utf-8").write(p + "\n" + t)
        print("%7d mots  %s" % (len(t.split()), nom))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
