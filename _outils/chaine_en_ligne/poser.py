#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""poser.py — pose (ou met à jour) le bloc « chaîne en ligne » (cel.css + cel.js) dans les pages qui dessinent une
chaîne en HTML ou par un moteur : la chaîne se lit de gauche à droite sur tous les écrans, et son cadre défile de
côté quand elle est plus large que l'écran (règle d'or n°376, 03/12/2026). Mode d'emploi : README.md, à côté.

    python3 _outils/chaine_en_ligne/poser.py <page.html> […]     # poser ou mettre à jour
    python3 _outils/chaine_en_ligne/poser.py --site               # toutes les pages qui en ont besoin
    python3 _outils/chaine_en_ligne/poser.py --verifier --site    # ne rien écrire : le bloc est-il là et à jour ?

Une page en a besoin quand elle porte un cadre `class="… cel …"`, une chaîne à compléter (`data-cac=`) ou une chaîne
pas à pas (`ChainePasAPas(`). Le bloc se place juste avant `</head>`, entre deux marqueurs, comme les autres blocs
posés (mode mission, lisibilité) ; il ne touche rien d'autre.

Code de sortie (n°299) : 0 fait ou à jour · 1 des pages ne sont pas à jour (--verifier) · 2 aucune page lue.
"""
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
DEPOT = ICI.parents[1]
VERSION = "v1"
DEBUT = ("<!-- chaine-en-ligne %s : début — la chaîne se lit de gauche à droite sur tous les écrans (n°376) ; source "
         "unique : _outils/chaine_en_ligne/ (poser.py). Ne pas le modifier dans la page. -->" % VERSION)
FIN = "<!-- chaine-en-ligne : fin -->"
BLOC_RE = re.compile(r"<!-- chaine-en-ligne [^ ]+ : début.*?<!-- chaine-en-ligne : fin -->", re.S)
BESOIN_RE = re.compile(r'class="[^"]*\bcel\b[^"]*"|data-cac=|ChainePasAPas\(')


def bloc():
    css = (ICI / "cel.css").read_text(encoding="utf-8")
    js = (ICI / "cel.js").read_text(encoding="utf-8")
    return DEBUT + "\n<style>\n" + css + "</style>\n<script>\n" + js + "</script>\n" + FIN


def a_besoin(html):
    """Une page qui dessine une chaîne en ligne : hors des blocs posés eux-mêmes (le moteur cite ChainePasAPas)."""
    return bool(BESOIN_RE.search(BLOC_RE.sub("", html)))


def poser_page(html):
    """La page avec le bloc à jour (ValueError : deux blocs, ou pas de </head> unique)."""
    b = bloc()
    trouves = BLOC_RE.findall(html)
    if len(trouves) > 1:
        raise ValueError("%d blocs chaîne-en-ligne dans la page" % len(trouves))
    if trouves:
        return BLOC_RE.sub(lambda _m: b, html, count=1)
    if html.count("</head>") != 1:
        raise ValueError("pas de </head> unique où poser le bloc")
    return html.replace("</head>", b + "\n</head>", 1)


def pages_du_site():
    r = subprocess.run(["git", "-C", str(DEPOT), "-c", "core.quotepath=false", "ls-files", "*.html"],
                       capture_output=True, text=True)
    for f in r.stdout.splitlines():
        if f.startswith("_archive") or "/_archive" in f:
            continue
        p = DEPOT / f
        html = p.read_text(encoding="utf-8", errors="replace")
        if a_besoin(html) or BLOC_RE.search(html):
            yield p


def principal(args):
    verifier = "--verifier" in args
    pages = [Path(a) for a in args if not a.startswith("--")]
    if "--site" in args:
        pages = list(pages_du_site())
    if not pages:
        print("PANNE — aucune page à lire (code 2)", file=sys.stderr)
        return 2
    retard = 0
    for p in pages:
        html = p.read_text(encoding="utf-8")
        try:
            neuf = poser_page(html)
        except ValueError as e:
            print("✘", p, "—", e)
            retard += 1
            continue
        if neuf != html:
            if verifier:
                print("✘ pas à jour :", p.relative_to(DEPOT) if p.is_absolute() else p)
                retard += 1
            else:
                p.write_text(neuf, encoding="utf-8")
                print("posé :", p.relative_to(DEPOT) if p.is_absolute() else p)
    print("%d page(s) lue(s), %d %s" % (len(pages), retard, "en retard" if verifier else "en erreur"))
    return 1 if retard else 0


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
