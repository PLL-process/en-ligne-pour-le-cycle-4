#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc des trois films de freins (5e_C1.2, activité 1, bloc #freins-3d).

    python3 tests_trois_freins_3d.py

Refait le 24/12/2026 : trois films réalistes « Comment ça marche ? » ont remplacé les trois films muets de 4,5 s du 28/11/2026.
Ce qu'il vérifie : la place du bloc (après les trois vidéos, avant la manipulation), les blocs « ressource » intacts, plus aucun
fichier des anciens films ; les trois films eux-mêmes, par le banc commun `_outils/film_3d/banc_films.mjs` (question, bande
d'images, mots, affiche = dernière image, n°176) ; un seul volet ouvert à la fois ; chaque film s'arrête au premier contact, sans
proposer de réponse (l'élève cherche dans son cahier) ; les cinq mêmes numéros pour les trois freins, aux mots de la page ; le même
frein en 2D dans chaque volet ; dans Chromium : silence à l'ouverture, 390 et 1 280 px, « mouvement réduit », mode mission,
épinglé ; à l'impression : la bande des trois images sur fond clair, et la séance 1 toujours sur cinq pages A4.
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

FREINS = ("patins", "disque", "tambour")
MOTS = {"patins": ("levier", "câble", "bras", "patins", "jante"),
        "disque": ("levier", "durite", "étrier", "plaquettes", "disque"),
        "tambour": ("levier", "câble", "came", "mâchoires", "tambour")}
b = Banc(ICI / "sequence_5e_C1.2_sainte_luce_freinage.html", "freins-3d", ["frein_" + f for f in FREINS])
t = b.t
b.pose(apres="<!-- /ressource: res-5e-C1-2-tambour -->", avant="a) La manipulation")
t("les trois blocs « ressource » sont intacts (une ouverture, une fermeture chacun)",
  all(b.html.count("<!-- %sressource: res-5e-C1-2-%s -->" % (x, k)) == 1 for k in ("jante", "disque", "tambour") for x in ("", "/")))
anciens = [f.name for f in (ICI / "Films").glob("trois-freins_*") if not re.search(r"_2d_narre\.(mp4|webm)$|^trois-freins_narre\.fr\.vtt$", f.name)]
t("les fichiers des anciens films sont partis", not anciens, str(anciens))

# les cinq numéros : les mêmes rôles, les mots de la page
volets = {f: b.dedans[b.dedans.find('id="frein3d_%s-film-volet"' % f):] for f in FREINS}
for f in FREINS:
    v = volets[f][:volets[f].find("<!-- film-3d v1 : fin -->")]
    noms = [H.unescape(re.sub(r"<[^>]+>", "", x)).lower() for x in re.findall(r"<li[^>]*>(.*?)</li>", (re.search(r'<ol class="f3d-liste".*?</ol>', v, re.S) or re.search("", "")).group(0), re.S)]
    t("frein à %s : cinq numéros, aux mots de la page (%s)" % (f, ", ".join(MOTS[f])), len(noms) == 5 and all(m in n for m, n in zip(MOTS[f], noms)), str(noms))
    t("frein à %s : le même frein dessiné en 2D est dans son volet" % f, "Films/trois-freins_%s_2d_narre.mp4" % f in v and (ICI / "Films" / ("trois-freins_%s_2d_narre.mp4" % f)).exists())
    q = json.loads((OUTILS / "films" / ("frein_" + f) / "film.json").read_text(encoding="utf-8"))["question"]
    t("frein à %s : l'arrêt au premier contact ne propose pas de réponse" % f, not q.get("c") and "arret" in q, str(q)[:200])
b.commun()

with sync_playwright() as p:
    nav = p.chromium.launch()
    pg = nav.new_context(viewport={"width": 390, "height": 844}).new_page()
    pg.goto(b.page.as_uri())
    pg.wait_for_timeout(900)
    ouverts = "() => [...document.querySelectorAll('#freins-3d .f3d-volet')].filter(d => d.open).map(d => d.id)"
    tous = []
    for f in FREINS:
        pg.evaluate("(i) => { const d = document.getElementById(i); if (!d.open) d.querySelector('summary').click(); }", "frein3d_%s-film-volet" % f)
        pg.wait_for_timeout(300)
        tous.append(pg.evaluate(ouverts))
    t("un seul volet ouvert à la fois", tous == [["frein3d_%s-film-volet" % f] for f in FREINS], str(tous))
    nav.close()

papier = re.findall(r'<div><img src="Images/trois-freins_(\w+)_3d_impression\.jpg"[^>]*alt="([^"]+)"[^>]*><p>.*?</p><ol class="freins3d-mini">(.*?)</ol></div>', b.dedans)
t("à l'impression : trois images décrites, légendées par cinq numéros, aux mêmes mots",
  [x[0] for x in papier] == list(FREINS) and all(len(x[1]) > 60 and x[2].count("<li>") == 5 and all(m in x[2] for m in MOTS[x[0]]) for x in papier))
b.dans_la_page(pages_a4=5, au_papier="montré", montre_au_papier=".freins3d-papier img")
b.fin()
