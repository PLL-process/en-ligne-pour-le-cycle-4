#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc du film du lampadaire dans « SOS panne — dépanner le lampadaire » (5e_C5.1, activité 1, bloc #lampadaire-3d).

    python3 tests_lampadaire_3d_depanner.py

Posé le 04/12/2026, refait le 24/12/2026 : le film réaliste « Comment ça marche ? » a remplacé le film muet de 8 s. C'est celui de
5e_C4.1, dans sa version SANS NUMÉROS, sans copie : l'inspection a ses six zones, numérotées 1 à 6.
Ce qu'il vérifie : la place du bloc (activité 1, juste avant le dessin des six zones) ; les adresses mènent aux fichiers de 5e_C4.1 ;
aucune légende numérotée ; le texte dit un lampadaire QUI MARCHE, à comparer avec le lampadaire n°3 ; la description du film ne
nomme aucune panne ; le film lui-même, par le banc commun ; dans Chromium : silence à l'ouverture, 390 et 1 280 px, « mouvement
réduit », impression (trois pages, comme avant), mode mission, épinglé sans copie du film (n°375).
Ce qu'il NE vérifie PAS : que le film aide l'élève (cela se regarde, en classe) ; sa lecture sur les postes du collège, sous Safari
ou sur tablette (seul Chromium tourne ici).
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (node, ffmpeg, Playwright).
"""
import html as H
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "_outils" / "film_3d"))
from banc_page import Banc  # noqa: E402

R = "../../../C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/"
b = Banc(ICI / "sequence_5e_C5.1-C5.3_depanner_lampadaire.html", "lampadaire-3d", ["lampadaire_sans"])
t = b.t
b.pose(apres='id="act1"', avant='data="Images/lampadaire_six_zones.svg"')
t("rien ne s'intercale entre le film et le dessin des six zones",
  b.html.find('data="Images/lampadaire_six_zones.svg"') - b.fin_bloc < 400, str(b.html.find('data="Images/lampadaire_six_zones.svg"') - b.fin_bloc))
sources = re.findall(r'<source src="([^"]+)" type="video/(mp4|webm)">', b.dedans)
t("deux sources, vers les fichiers de 5e_C4.1, qui existent",
  sorted(s for s, _ in sources) == [R + "Films/lampadaire_sans_fonctionnement." + x for x in ("mp4", "webm")]
  and all((ICI / s).resolve().exists() for s, _ in sources), str(sources))
texte = H.unescape(re.sub(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", b.dedans, flags=re.S))
t("aucune légende numérotée (les numéros de la figure n'ont pas cours ici)", "<li value=" not in b.dedans and "<ol" not in b.dedans)
t("le texte : un lampadaire qui marche, à comparer avec le lampadaire n°3 ; et ce que le modèle simplifie",
  all(m in texte for m in ("qui marche", "Compare", "lampadaire n°3", "gardien", "modèle simplifié")), texte[:300])
v = (re.search(r"<video[^>]*>", b.dedans) or re.search("", "")).group(0)
t("le film est décrit (aria-label), sans nommer de panne", re.search(r'aria-label="Film en 3D de \d+ secondes[^"]{120,}"', v)
  and not re.search(r"en panne|cass|grill|défectueu", v, re.I), v[:200])
b.commun()
b.dans_la_page(pages_a4=3, activite="L'inspection visuelle du lampadaire n°3")
b.fin()
