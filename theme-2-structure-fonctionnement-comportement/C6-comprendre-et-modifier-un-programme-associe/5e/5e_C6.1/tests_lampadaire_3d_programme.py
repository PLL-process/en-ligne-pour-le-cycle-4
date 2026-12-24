#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc du film du lampadaire dans « Programmer le lampadaire » (5e_C6.1, activité 3, bloc #lampadaire-3d).

    python3 tests_lampadaire_3d_programme.py

Posé le 04/12/2026, refait le 24/12/2026 : le film réaliste « Comment ça marche ? » a remplacé le film muet de 8 s. C'est celui de
5e_C4.1, dans sa version SANS NUMÉROS, sans copie : la séquence parle du programme, de ses entrées et de ses sorties.
Ce qu'il vérifie : la place du bloc (activité 3, juste avant le document « paramètres et effets ») ; les adresses mènent aux fichiers
de 5e_C4.1 ; aucune légende numérotée ; le texte dit les réglages d'origine, que le simulateur fait varier ; le film lui-même, par le
banc commun ; dans Chromium : silence à l'ouverture, 390 et 1 280 px, « mouvement réduit », impression (pas une page de plus
qu'avant), mode mission, épinglé sans copie du film (n°375).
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
b = Banc(ICI / "sequence_5e_C6.1-C6.3_programmer_lampadaire.html", "lampadaire-3d", ["lampadaire_sans"])
t = b.t
b.pose(apres='id="act3"', avant='data="Images/parametres_et_effets.svg"')
t("rien ne s'intercale entre le film et le document « paramètres et effets »",
  b.html.find('data="Images/parametres_et_effets.svg"') - b.fin_bloc < 400, str(b.html.find('data="Images/parametres_et_effets.svg"') - b.fin_bloc))
sources = re.findall(r'<source src="([^"]+)" type="video/(mp4|webm)">', b.dedans)
t("deux sources, vers les fichiers de 5e_C4.1, qui existent",
  sorted(s for s, _ in sources) == [R + "Films/lampadaire_sans_fonctionnement." + x for x in ("mp4", "webm")]
  and all((ICI / s).resolve().exists() for s, _ in sources), str(sources))
texte = H.unescape(re.sub(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", b.dedans, flags=re.S))
t("aucune légende numérotée (les numéros de la figure n'ont pas cours ici)", "<li value=" not in b.dedans and "<ol" not in b.dedans)
t("le texte : les réglages d'origine, que le simulateur fait varier ; et ce que le modèle simplifie",
  all(m in texte for m in ("réglages d'origine", "simulateur", "modèle simplifié")), texte[:300])
b.commun()
b.dans_la_page(pages_a4=3, activite="Aux commandes des paramètres")
b.fin()
