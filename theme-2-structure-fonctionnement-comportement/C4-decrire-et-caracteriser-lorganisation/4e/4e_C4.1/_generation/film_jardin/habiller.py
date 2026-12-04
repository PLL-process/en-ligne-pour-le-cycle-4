#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""habiller.py — le jardin connecté en 3D : la vue large, la loupe du boîtier ouvert, les pastilles numérotées.

Les mots sont ceux du schéma des deux chaînes de la séquence (Images/chaines_jardin_connecte.svg) : panneau solaire,
capteurs d'humidité, électrovanne, électropompe, réservoir, bacs, carte programmable, module Wi-Fi, relais,
régulateur de charge, batterie 12 V (règle d'or n°348) ; le boîtier, absent du schéma, garde le nom que lui donne la
séquence, « le boîtier de la carte ». La séquence n'a pas de figure « pièce par pièce » : les numéros
naissent ici, et la légende sous le film les donne. Tout le travail est fait par
`_ressources-communes/blender-atelier/composer.py`. La loupe est plus petite que pour la station ou le lampadaire
(380 px, en haut à droite) : le jardin est large, il lui faut la place.

    python3 habiller.py RENDUS SORTIE

Codes de sortie : 0 fait, 1 un rendu manque ou ffmpeg a échoué, 2 mauvais appel.
"""
import os
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(ICI, *([".."] * 6), "_ressources-communes", "blender-atelier")))
from composer import Cadre, composer  # noqa: E402

CADRE = Cadre(duree=8.0, debut=6.4, pas=0.1, loupe_debut=5.8, loupe_fondu=0.5, loupe=(560, 40), cote=380, rayon=182)
# (numéro, vue, repère de generer.py, décalage de la pastille en pixels)
PLAN = {"zone": ("zone", 22), "pastilles": [
    (1, "large", "panneau", (-70, 40)), (2, "large", "capteur", (40, -55)), (3, "large", "vanne", (52, 52)),
    (4, "large", "pompe", (-8, 72)), (5, "large", "reservoir", (-62, -30)), (6, "large", "bacs", (90, 80)),
    (7, "large", "boitier", (55, 30)),
    (8, "loupe", "carte", (-80, 0)), (9, "loupe", "wifi", (-60, -30)), (10, "loupe", "relais", (60, -30)),
    (11, "loupe", "regulateur", (70, 30)), (12, "loupe", "batterie", (-70, 40))]}


def main(args):
    if len(args) < 2:
        print(__doc__)
        return 2
    rendus, sortie = args[0], args[1]
    os.makedirs(sortie, exist_ok=True)
    for vue in ("large", "loupe"):
        if not os.path.exists(os.path.join(rendus, "jardin_%s_maitre.mp4" % vue)):
            print("habiller.py : il manque jardin_%s_maitre.mp4 dans %s" % (vue, rendus))
            return 1
    try:
        print("assemblé :", composer("jardin", PLAN, rendus, sortie, CADRE))
    except subprocess.CalledProcessError as e:
        print("habiller.py : ffmpeg a échoué (%s)" % e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
