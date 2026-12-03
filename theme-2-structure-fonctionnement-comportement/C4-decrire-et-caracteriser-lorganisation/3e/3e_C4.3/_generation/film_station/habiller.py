#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""habiller.py — la station d'alerte en 3D : la vue large, la loupe du coffret ouvert, les pastilles numérotées.

Les numéros sont ceux de la figure « La station d'alerte, pièce par pièce » (station_en_pieces.html), pour que
l'élève passe de l'une à l'autre sans rien réapprendre (règle d'or n°348). Tout le travail est fait par
`_ressources-communes/blender-atelier/composer.py`.

    python3 habiller.py RENDUS SORTIE

Codes de sortie : 0 fait, 1 un rendu manque ou ffmpeg a échoué, 2 mauvais appel.
"""
import os
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(ICI, *([".."] * 6), "_ressources-communes", "blender-atelier")))
from composer import Cadre, composer  # noqa: E402

CADRE = Cadre(duree=7.0, debut=4.9, pas=0.11, loupe_debut=4.4, loupe_fondu=0.5)   # la loupe : quand la porte s'ouvre
# (numéro de la figure, vue, repère de generer.py, décalage de la pastille en pixels)
PLAN = {"zone": ("zone", 24), "pastilles": [
    (1, "large", "anemometre", (-62, -8)), (2, "large", "girouette", (58, 4)), (6, "large", "pluviometre", (-66, 0)),
    (5, "large", "panneau", (-62, -36)), (3, "large", "antenne", (70, 24)), (4, "large", "gyrophare", (56, 34)),
    (7, "large", "sirene", (92, -4)), (9, "large", "coffret", (62, 30)), (11, "large", "mat", (60, 0)),
    (12, "loupe", "radio", (70, 0)), (13, "loupe", "barometre", (-70, 0)), (14, "loupe", "micro", (95, 10)),
    (15, "loupe", "convertisseur", (-75, 0)), (16, "loupe", "fusible", (70, -10)), (17, "loupe", "regulateur", (70, 14)),
    (18, "loupe", "batterie", (-80, 24))]}


def main(args):
    if len(args) < 2:
        print(__doc__)
        return 2
    rendus, sortie = args[0], args[1]
    os.makedirs(sortie, exist_ok=True)
    for vue in ("large", "loupe"):
        if not os.path.exists(os.path.join(rendus, "station_%s_maitre.mp4" % vue)):
            print("habiller.py : il manque station_%s_maitre.mp4 dans %s" % (vue, rendus))
            return 1
    try:
        print("assemblé :", composer("station", PLAN, rendus, sortie, CADRE))
    except subprocess.CalledProcessError as e:
        print("habiller.py : ffmpeg a échoué (%s)" % e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
