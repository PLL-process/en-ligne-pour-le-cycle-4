# -*- coding: utf-8 -*-
"""Pose (ou met à jour) le moteur commun des essais prédits dans des pages.

    python3 _outils/essai_predit/poser.py <page.html> [<page.html> …]

Le bloc (style + script de `essai-predit.css` et `essai-predit.js`, ce dossier) se place juste avant `</head>`, entre
deux marqueurs « essai-predit … : début / fin ». Une page qui le porte déjà le reçoit à jour, à la même place ; une
page qui ne le porte pas le reçoit une fois. La page garde son dessin, ses essais et son appel `EssaiPredit(…)`.

Le moteur est copié dans chaque page (et non chargé depuis `_outils/`) : une page s'ouvre seule, en `file://`, sur la
clé de Pascal ou le réseau du collège (n°305), et chaque thème reste dans son périmètre (garde-périmètre).
Le contrôle `_outils/controle_essai_predit.py` refuse une page dont le bloc n'est pas celui d'ici.
"""
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
VERSION = "v1"
DEBUT = "<!-- essai-predit %s : début — moteur commun « prévoir, essayer, constater » ; source unique : " \
        "_outils/essai_predit/ (poser.py). Ne pas le modifier dans la page. -->" % VERSION
FIN = "<!-- essai-predit %s : fin -->" % VERSION
_BLOC_RE = re.compile(r"<!-- essai-predit [^ ]+ : début.*?<!-- essai-predit [^ ]+ : fin -->", re.S)


def bloc():
    css = (ICI / "essai-predit.css").read_text(encoding="utf-8")
    js = (ICI / "essai-predit.js").read_text(encoding="utf-8")
    return DEBUT + "\n<style>\n" + css + "</style>\n<script>\n" + js + "</script>\n" + FIN


def blocs_de(html):
    return _BLOC_RE.findall(html)


def poser(html):
    """Rend la page avec le bloc à jour, ou lève ValueError (deux blocs, pas de </head>)."""
    b = bloc()
    trouves = blocs_de(html)
    if len(trouves) > 1:
        raise ValueError("%d blocs du moteur dans la page" % len(trouves))
    if trouves:
        return _BLOC_RE.sub(lambda _m: b, html, count=1)
    if html.count("</head>") != 1:
        raise ValueError("pas de </head> unique où poser le moteur")
    return html.replace("</head>", b + "\n</head>", 1)


def main(args):
    if not args:
        print(__doc__)
        return 2
    code = 0
    for chemin in args:
        p = pathlib.Path(chemin)
        avant = p.read_text(encoding="utf-8")
        try:
            apres = poser(avant)
        except ValueError as e:
            print("  ✘ %s — %s" % (p, e)); code = 1
            continue
        if apres != avant:
            p.write_text(apres, encoding="utf-8")
            print("  ✔ %s — moteur posé ou mis à jour" % p)
        else:
            print("  · %s — déjà à jour" % p)
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
