#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc du film de la station dans « SOS station » (3e_C5.1, activité 1, bloc #station-3d).

    python3 tests_station_3d_sos.py

Posé le 03/12/2026, refait le 24/12/2026 : le film réaliste « Comment ça marche ? » a remplacé le film Blender. C'est celui de
3e_C4.3, sans copie (comme la figure « pièce par pièce »).
Ce qu'il vérifie : la place du bloc (après le relevé des symptômes, avant la figure à manipuler) ; les adresses mènent aux fichiers de
3e_C4.3 ; la légende est celle de 3e_C4.3, avec les deux pièces de l'enquête, le câble de la sirène (8) et la LED (10) ; le texte dit
que le film montre la station avant le cyclone, quand tout marche, et le fait comparer au relevé ; la description ne nomme aucune
panne ; dans Chromium : silence à l'ouverture, 390 et 1 280 px, « mouvement réduit », impression (quatre pages, comme avant), mode
mission, épinglé sans copie du film (n°375).
Ce qu'il NE vérifie PAS : le film lui-même (banc commun, appelé par `3e_C4.3/tests_station_3d.py`) ; qu'il aide l'élève (cela se
regarde, en classe) ; sa lecture sur les postes du collège, sous Safari ou sur tablette (seul Chromium tourne ici).
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (node, ffmpeg, Playwright).
"""
import html as H
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "_outils" / "film_3d"))
from banc_page import Banc  # noqa: E402

R = "../../../C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/"
b = Banc(ICI / "sequence_3e_C5.1-C5.4_sos_station_reparer.html", "station-3d", ["station_alerte"])
t = b.t
b.pose(apres='data="Images/station_en_panne_symptomes.svg"', avant='id="a1-figure-station"')
t("la page ne parle plus de l'ancien film", not re.search(r"station-alerte_3d|s3dFilm|s3dJouer", b.html))
sources = re.findall(r'<source src="([^"]+fonctionnement[^"]+)" type="video/(mp4|webm)">', b.dedans)
t("deux sources, vers les fichiers de 3e_C4.3, qui existent",
  sorted(s for s, _ in sources) == [R + "Films/station_alerte_fonctionnement." + x for x in ("mp4", "webm")]
  and all((ICI / s).resolve().exists() for s, _ in sources), str(sources))
liste = lambda h: re.findall(r'<li value="(\d+)">([^<]+)</li>', h)
autre = (ICI / R / "sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html").resolve().read_text(encoding="utf-8")
autre = autre[autre.find('<section class="s3d" id="station-3d"'):]
t("légende : dix-huit numéros, mot pour mot celle de 3e_C4.3", len(liste(b.dedans)) == 18 and liste(b.dedans) == liste(autre[:autre.find("</section>")]), str(liste(b.dedans)))
nums = dict(liste(b.dedans))
t("les deux pièces de l'enquête y sont : le câble de la sirène (8) et la LED d'alimentation (10)", "câble de la sirène" in nums.get("8", "") and "LED" in nums.get("10", ""))
texte = H.unescape(re.sub(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", b.dedans, flags=re.S))
t("le texte : la station avant le cyclone, quand tout marche, à comparer avec le relevé",
  all(m in texte for m in ("avant le cyclone, quand tout marche", "Compare", "relevé")), texte[:300])
v = (re.search(r"<video[^>]*>", b.dedans) or re.search("", "")).group(0)
t("le film est décrit (aria-label), sans nommer de panne", re.search(r'aria-label="Film en 3D de \d+ secondes[^"]{120,}"', v)
  and not re.search(r"en panne|cass|grill|défectueu|muette", v, re.I), v[:200])
b.dans_la_page(pages_a4=4, activite="L'enquête commence : lire les symptômes")
b.fin()
