#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc du film « Voyage dans la borne » (Book Train, début de la séance 2, carte #exemple-borne) — 24/12/2026.

    python3 tests_voyage_dans_la_borne.py

Ce qu'il vérifie : la carte ouvre la séance 2, avant l'activité 2.1 ; sa consigne tient en trois gestes ; le film lui-même, par le
banc commun `_outils/film_3d/banc_films.mjs` (question, bande d'images, mots, affiche = dernière image, et le schéma qui se
construit) ; les deux chaînes : l'information en haut, l'énergie en bas, les fonctions du vocabulaire fixe, l'ordre qui arrive sur
DISTRIBUER, « cinétique » et jamais « mécanique » (n°310, n°376) ; huit numéros, huit noms ; la page de Hangzhou mène droit à la
carte ; dans Chromium : silence à l'ouverture, 390 et 1 280 px, « mouvement réduit », impression, mode mission.
Ce qu'il NE vérifie PAS : que le film soit clair pour un élève (cela se regarde, en classe) ; Safari, une tablette.
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (node, ffmpeg, Playwright).
"""
import html as H
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "_outils" / "film_3d"))
from banc_page import Banc  # noqa: E402

b = Banc(ICI / "sequence_4e_C4.1-C4.2-C4.4_book-train.html", "exemple-borne", ["borne_velo"])
t = b.t
# la carte contient des <div> : son vrai bout est la carte suivante, celle de l'activité 2.1
b.fin_bloc = b.html.find("Activité 2.1 — Que devient l'énergie entre les blocs", b.debut)
b.dedans = b.html[b.debut:b.fin_bloc]
b.pose(avant="Activité 2.1 — Que devient l'énergie entre les blocs")
consigne = H.unescape(re.sub(r"<[^>]+>", "", (re.search(r'<div class="consigne">.*?</div>', b.dedans, re.S) or re.search("", "")).group(0)))
t("la consigne : trois gestes, numérotés", all(n in consigne for n in "①②③") and "④" not in consigne, consigne[:200])
svg = (re.search(r'<figure class="f3d-chaine">.*?</figure>', b.dedans, re.S) or re.search("", "")).group(0)
textes = " ".join(H.unescape(re.sub(r"<[^>]+>", " ", x)) for x in re.findall(r"<text.*?</text>", svg, re.S))
for f in ("ACQUÉRIR", "TRAITER", "COMMUNIQUER", "ALIMENTER", "DISTRIBUER", "CONVERTIR", "TRANSMETTRE"):
    t("le schéma porte la fonction %s" % f, f in textes)
t("le schéma dit « cinétique », jamais « mécanique »", "cinétique" in textes.lower() and "mécanique" not in textes.lower())
t("il se lit en ligne, dans un cadre qui défile au téléphone (n°376)", 'class="cel"' in svg)
numeros = re.findall(r"<li>(.*?)</li>", (re.search(r'<ol class="f3d-liste">.*?</ol>', b.dedans, re.S) or re.search("", "")).group(0), re.S)
t("huit numéros, huit noms", len(numeros) == 8, str(len(numeros)))
hangzhou = ICI.parents[3] / "theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.1/sequence_4e_C2_hangzhou_borne.html"
t("la page de Hangzhou mène droit à cette carte", re.search(r'href="[^"]*4e_C4\.1_book-train/sequence_4e_C4\.1-C4\.2-C4\.4_book-train\.html#exemple-borne"', hangzhou.read_text(encoding="utf-8")))
b.commun()
b.dans_la_page(pages_a4=4, au_papier=None)
b.fin()
