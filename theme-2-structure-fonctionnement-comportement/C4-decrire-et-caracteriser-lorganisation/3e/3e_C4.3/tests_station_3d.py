#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc des films de la station entière (3e_C4.3, activité 1, bloc #station-3d) : le film réaliste, puis la même station en 2D.

    python3 tests_station_3d.py

Refait le 24/12/2026 : le film « Comment ça marche ? » (du vent jusqu'à l'alerte) a remplacé le film Blender de 28 s (03/12/2026).
Ce qu'il vérifie : la place du bloc (après le schéma annoté, avant la figure à manipuler) ; plus aucun fichier de l'ancien film ; les
dix-huit numéros de la légende sont ceux de la dernière image et de la figure « pièce par pièce », avec ses mots (n°348) ; le bloc ne
nomme aucune des quatre fonctions, ni la vitesse du seuil : ce sont les réponses de l'activité (n°177) ; les deux films réalistes de
la page se distinguent par leur titre, et le lecteur commun n'est chargé qu'une fois ; le film lui-même, par le banc commun ; le film
en 2D ; dans Chromium : silence à l'ouverture, 390 et 1 280 px, « mouvement réduit », impression (cinq pages, comme avant), mode
mission, épinglé.
Ce qu'il NE vérifie PAS : que le film soit clair pour un élève (cela se regarde, en classe) ; sa lecture sur les postes du collège,
sous Safari ou sur tablette (seul Chromium tourne ici).
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (node, ffmpeg, Playwright).
"""
import base64
import html as H
import json
import pathlib
import re
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent
DEPOT = ICI.parents[3]
sys.path.insert(0, str(DEPOT / "_outils" / "film_3d"))
from banc_page import Banc  # noqa: E402

b = Banc(ICI / "sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html", "station-3d", ["station_alerte"])
t = b.t
b.pose(apres='data="Images/station_alerte_annotee.svg"', avant='id="a1-figure-station"')
anciens = [f.name for d in ("Films", "Images") for f in (ICI / d).glob("station-alerte_3d*")]
t("les fichiers de l'ancien film sont partis, et la page n'en parle plus",
  not anciens and not re.search(r"station-alerte_3d|s3dFilm|s3dJouer", b.html), str(anciens))
t("le lecteur commun des films n'est chargé qu'une fois", b.html.count("film3d/film3d.js") == 1 == b.html.count("film3d/film3d.css"),
  "%d script(s), %d feuille(s)" % (b.html.count("film3d/film3d.js"), b.html.count("film3d/film3d.css")))
titres = [H.unescape(x) for x in re.findall(r"<span>🎬 (.*?) <small>", b.html)]
t("deux films réalistes dans la page, deux titres différents", len(titres) == 2 == len(set(titres)), str(titres))
b.commun()

# les numéros : ceux de la dernière image et de la figure « pièce par pièce », avec ses mots (n°348)
legende = [(int(n), H.unescape(m)) for n, m in re.findall(r'<li value="(\d+)">([^<]+)</li>', b.dedans)]
image = json.loads((DEPOT / "_outils/film_reperes/reperes.json").read_text(encoding="utf-8")).get("station_alerte_fonctionnement.jpg", {}).get("reperes", [])
t("légende : dix-huit numéros, rangés dans l'ordre, ceux de la dernière image du film",
  [n for n, _ in legende] == list(range(1, 19)) == sorted(r[0] for r in image), "%s / %s" % ([n for n, _ in legende], sorted(r[0] for r in image)))
figure = dict((int(n), re.sub(r"<[^>]+>", "", H.unescape(m)).strip()) for n, m in
              re.findall(r"<li><b>(\d{1,2})</b> <span><strong>(.+?)</strong>", (ICI / "station_en_pieces.html").read_text(encoding="utf-8")))


def norme(m):
    return re.sub(r"^(l'|le |la |les )", "", m.lower()).split(" (")[0].strip()[:9]


t("chaque numéro dit le même mot que la figure « pièce par pièce »",
  len(figure) >= 18 and all(norme(figure.get(n, "?")) == norme(m) for n, m in legende),
  str([(n, m, figure.get(n)) for n, m in legende if norme(figure.get(n, "?")) != norme(m)]))
texte = H.unescape(re.sub(r"<script[^>]*>.*?</script>|<[^>]+>", " ", b.dedans, flags=re.S)) + " ".join(H.unescape(x) for x in re.findall(r'aria-label="([^"]+)"', b.dedans))
souffle = re.findall(r"\b(?:acqui\w*|acquér\w*|trait(?:er|e|ent)|communiqu\w*|aliment(?:er|e|ent)|118|km/h)\b", texte, re.I)
t("le bloc ne souffle ni une des quatre fonctions ni la vitesse du seuil : ce sont des réponses (n°177)", not souffle, str(souffle))

# la même station en 2D
deux = b.dedans[b.dedans.find('id="station-2d"'):]
v = (re.search(r"<video[^>]*>", deux) or re.search("", "")).group(0)
t("film en 2D : controls, playsinline, preload=\"none\", une affiche ; ni muet, ni autoplay, ni loop (n°387)",
  all(m in v for m in (" controls", " playsinline", 'preload="none"', 'poster="Images/station-alerte_2d.jpg"'))
  and " muted" not in v and "autoplay" not in deux and " loop" not in deux, v)
sources = re.findall(r'<source src="(Films/station-alerte_2d_narre\.(?:mp4|webm))"', deux)


def son(f):
    return "audio" in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(f)],
                                     capture_output=True, text=True).stdout


t("film en 2D : .mp4 puis .webm, qui existent et qui parlent",
  sources == ["Films/station-alerte_2d_narre.mp4", "Films/station-alerte_2d_narre.webm"] and all((ICI / s).exists() and son(ICI / s) for s in sources), str(sources))
piste = re.search(r'<track kind="captions" src="data:text/vtt;charset=utf-8;base64,([^"]+)" srclang="fr"', deux)
t("film en 2D : ses sous-titres français, écrits dans la page, sont la copie exacte du fichier .vtt",
  piste and base64.b64decode(piste.group(1)).decode("utf-8") == (ICI / "Films/station-alerte_2d_narre.fr.vtt").read_text(encoding="utf-8"))

b.dans_la_page(pages_a4=5, activite="Décoder la station")
b.fin()
