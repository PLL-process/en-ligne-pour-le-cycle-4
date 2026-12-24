#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc des trois films des appareils de mesure (5e_C1.1, activité 1, bloc #appareils-3d).

    python3 tests_trois_appareils_3d.py

Trois films réalistes « Comment ça marche ? » (24/12/2026) ont remplacé les trois films Blender du 28/11/2026.
Ce qu'il vérifie : la place du bloc (après « D'abord, ce qu'on mesure », avant l'animation en schéma), plus aucun fichier des
anciens films ; les trois films eux-mêmes, par le banc commun `_outils/film_3d/banc_films.mjs` (question, bande d'images, mots,
affiche = dernière image, n°176) ; un seul volet ouvert à la fois ; les numéros, aux mots de la page ; aucune réponse de
l'activité soufflée (n°177) ; l'animation en schéma montre un extrait des mêmes fichiers, sans copie, et son lien mène au film
entier ; dans Chromium : silence à l'ouverture, 390 et 1 280 px, « mouvement réduit », mode mission, épinglé ; à l'impression :
le bloc est caché (la bande des trois appareils sur fond clair le remplace), la séance 1 toujours sur quatre pages A4.
Ce qu'il NE vérifie PAS : que les films soient clairs pour un élève (cela se regarde, en classe) ; leur lecture sur les postes du
collège, sous Safari ou sur tablette (seul Chromium tourne ici).
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (node, ffmpeg, Playwright).
"""
import html as H
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
OUTILS = ICI.parents[3] / "_outils" / "film_3d"
sys.path.insert(0, str(OUTILS))
from banc_page import Banc, sync_playwright  # noqa: E402

FILMS = {"lumiere": ("lampe", "faisceau", "grains", "capteur"),
         "pesee": ("air", "filtre", "pompe", "balance"),
         "rayonnement": ("source", "bande", "dépôt", "compteur")}
# ce que l'élève doit trouver lui-même (questions a1_1 à a1_7, et son choix) : ces mots ne sont ni dits, ni écrits dans les films
REPONSES = r"fonction|principe|solution|encrass|dériv|lentille|alerte|radioacti|meilleur|critère|€|même quantité d'air"

b = Banc(ICI / "sequence_5e_C1.1-C1.6_chengdu_air.html", "appareils-3d", ["poussiere_" + f for f in FILMS])
t = b.t
b.pose(apres='<div class="p3unite">', avant="<!-- trois_principes_pas_a_pas : début")
anciens = [f.name for f in (ICI / "Films").glob("trois-principes_*")] + [f.name for f in (ICI / "Images").glob("trois-principes_*") if "_impression" not in f.name]
t("les fichiers des anciens films sont partis (les images claires, pour le papier, restent)", not anciens and len(list((ICI / "Images").glob("trois-principes_*_3d_impression.jpg"))) == 3, str(anciens))

for f, mots in FILMS.items():
    s = json.loads((OUTILS / "films" / ("poussiere_" + f) / "film.json").read_text(encoding="utf-8"))
    v = b.dedans[b.dedans.find('id="appareil3d_%s-film-volet"' % f):]
    v = v[:v.find("<!-- film-3d v1 : fin -->")]
    noms = [H.unescape(re.sub(r"<[^>]+>", "", x)).lower() for x in re.findall(r"<li[^>]*>(.*?)</li>", (re.search(r'<ol class="f3d-liste".*?</ol>', v, re.S) or re.search("", "")).group(0), re.S)]
    t("%s : %d numéros, aux mots de la page (%s)" % (f, len(mots), ", ".join(mots)), len(noms) == len(mots) and all(m in n for m, n in zip(mots, noms)), str(noms))
    dit = " ".join(p["dit"] for p in s["phrases"]) + " " + s["resume"] + " " + s["note"] + " " + s["question"]["q"] + " " + " ".join(s["question"]["c"]) + " " + s["question"]["dit"] + " " + " ".join(e["titre"] for e in s["etapes"])
    t("%s : ni la voix ni les textes ne soufflent une réponse de l'activité (n°177)" % f, not re.search(REPONSES, dit, re.I), str(re.findall(REPONSES, dit, re.I)))
    # l'animation en schéma : un extrait du même fichier, dans la durée du film
    e = re.search(r'mp4: "Films/poussiere_%s_fonctionnement\.mp4", webm: "Films/poussiere_%s_fonctionnement\.webm",\s*affiche: "Images/poussiere_%s_fonctionnement\.jpg", de: ([\d.]+), a: ([\d.]+), entier: "#appareil3d_%s-film-volet"' % (f, f, f, f), b.html)
    de, a = (float(e.group(1)), float(e.group(2))) if e else (0, 0)
    t("%s : l'étape du schéma montre un extrait de 4 à 9 s du même film (de %.1f à %.1f s sur %.1f)" % (f, de, a, s["duree"]), e and 4 <= a - de <= 9 and a < s["duree"])
b.commun()

with sync_playwright() as p:
    nav = p.chromium.launch()
    pg = nav.new_context(viewport={"width": 390, "height": 844}).new_page()
    pg.goto(b.page.as_uri())
    pg.wait_for_timeout(900)
    ouverts = "() => [...document.querySelectorAll('#appareils-3d .f3d-volet')].filter(d => d.open).map(d => d.id)"
    tous = []
    for f in FILMS:
        pg.evaluate("(i) => { const d = document.getElementById(i); if (!d.open) d.querySelector('summary').click(); }", "appareil3d_%s-film-volet" % f)
        pg.wait_for_timeout(300)
        tous.append(pg.evaluate(ouverts))
    t("un seul volet ouvert à la fois", tous == [["appareil3d_%s-film-volet" % f] for f in FILMS], str(tous))
    nav.close()

b.dans_la_page(pages_a4=4, au_papier="caché")
b.fin()
