#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""habiller.py — le lampadaire en 3D : la vue large, la loupe du coffret ouvert, les pastilles numérotées.

Les numéros sont ceux de la figure « Le lampadaire, pièce par pièce » (lampadaire_en_pieces.html), pour que l'élève
passe de l'une à l'autre sans rien réapprendre (règle d'or n°348). Tout le travail est fait par
`_ressources-communes/blender-atelier/composer.py`.

    python3 habiller.py RENDUS SORTIE [--sans-numeros]

`--sans-numeros` : la même vue large et la même loupe, sans aucune pastille. C'est la version posée dans les
séquences qui ne parlent pas la langue de la figure (5e_C5.1, ses six zones d'inspection ; 5e_C6.1, son programme) :
des numéros qui ne seraient pas les leurs y brouilleraient la lecture (règle d'or n°348).

Codes de sortie : 0 fait, 1 un rendu manque ou ffmpeg a échoué, 2 mauvais appel.
"""
import os
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(ICI, *([".."] * 6), "_ressources-communes", "blender-atelier")))
from composer import Cadre, composer  # noqa: E402

CADRE = Cadre(duree=8.0, debut=6.2, pas=0.1, loupe_debut=5.6, loupe_fondu=0.5)   # la loupe : quand la porte s'ouvre
# (numéro de la figure, vue, repère de generer.py, décalage de la pastille en pixels)
PLAN = {"zone": ("zone", 24), "pastilles": [
    (1, "large", "panneau", (62, -20)), (2, "large", "tete", (-40, 46)), (3, "large", "luminosite", (-50, -36)),
    (4, "large", "bras", (10, -52)), (5, "large", "pir", (-62, 0)), (6, "large", "mat", (60, 0)),
    (12, "large", "cable", (64, 10)), (7, "large", "coffret", (62, 24)), (13, "large", "socle", (74, -2)),
    (8, "loupe", "batterie", (-80, 24)), (9, "loupe", "regulateur", (72, 14)), (10, "loupe", "carte", (-88, -6)),
    (11, "loupe", "interrupteur", (74, -12))]}


def main(args):
    if len(args) < 2:
        print(__doc__)
        return 2
    rendus, sortie = args[0], args[1]
    plan = dict(PLAN, pastilles=[]) if "--sans-numeros" in args[2:] else PLAN
    os.makedirs(sortie, exist_ok=True)
    for vue in ("large", "loupe"):
        if not os.path.exists(os.path.join(rendus, "lampadaire_%s_maitre.mp4" % vue)):
            print("habiller.py : il manque lampadaire_%s_maitre.mp4 dans %s" % (vue, rendus))
            return 1
    try:
        print("assemblé :", composer("lampadaire", plan, rendus, sortie, CADRE))
    except subprocess.CalledProcessError as e:
        print("habiller.py : ffmpeg a échoué (%s)" % e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
