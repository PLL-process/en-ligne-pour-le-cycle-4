#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc des films du lampadaire (5e_C4.1, activité 1, bloc #lampadaire-3d) : le film réaliste, puis le même lampadaire en 2D.

    python3 tests_lampadaire_3d.py

Refait le 24/12/2026 : le film « Comment ça marche ? » a remplacé le film muet de 8 s (03/12/2026) et le film « pièce par pièce ».
Ce qu'il vérifie : la place du bloc (après le schéma annoté, avant la figure à manipuler) ; plus aucun fichier de l'ancien film ;
le film réaliste lui-même, par le banc commun `_outils/film_3d/banc_films.mjs` (question, bande d'images, mots, affiche = dernière
image, n°176) ; le film en 2D : ses treize numéros disent les mots de la figure « pièce par pièce » (n°348), son lecteur, ses
sous-titres, sa voix ; dans Chromium : silence à l'ouverture, 390 et 1 280 px, « mouvement réduit », impression (six pages, comme
avant), mode mission, épinglé ; les scripts qui fabriquent encore l'image sans numéros.
Ce qu'il NE vérifie PAS : que le film soit clair pour un élève (cela se regarde, en classe) ; sa lecture sur les postes du collège,
sous Safari ou sur tablette (seul Chromium tourne ici).
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (node, ffmpeg, Playwright).
"""
import ast
import base64
import html as H
import pathlib
import re
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "_outils" / "film_3d"))
from banc_page import Banc  # noqa: E402

b = Banc(ICI / "sequence_5e_C4.1-C4.8_lampadaire_intelligent.html", "lampadaire-3d", ["lampadaire"])
t = b.t
b.pose(apres='data="Images/lampadaire_fonctions_solutions.svg"', avant='id="a1-figure-lampadaire"')
anciens = [f.name for d in ("Films", "Images") for f in (ICI / d).glob("lampadaire_*")
           if re.match(r"lampadaire_(3d(_sans_numeros)?(_narre)?\.(mp4|webm|fr\.vtt)|3d\.jpg|pieces\.)", f.name)]
t("les fichiers de l'ancien film sont partis, et la page n'en parle plus",
  not anciens and not re.search(r"lampadaire_3d(_narre)?\.(mp4|webm|jpg)|lampadaire_pieces", b.html), str(anciens))
b.commun()

# le même lampadaire en 2D : sa légende est celle de la figure « pièce par pièce » (n°348)
deux = b.dedans[b.dedans.find('id="lampadaire-2d"'):]
figure = dict((int(n), H.unescape(m).strip()) for n, m in
              re.findall(r"<li><b>(\d{1,2})</b> <span><strong>([^<]+)</strong>", (ICI / "lampadaire_en_pieces.html").read_text(encoding="utf-8")))
legende = [(int(n), H.unescape(re.sub(r"<[^>]+>", "", m))) for n, m in re.findall(r'<li value="(\d+)">(.+?)</li>', deux)]


def norme(m):
    return re.sub(r"^(l'|le |la |les )", "", m.lower()).split(" (")[0].strip()[:9]


t("film en 2D : treize numéros, rangés dans l'ordre, avec les mots de la figure « pièce par pièce »",
  len(figure) >= 13 and [n for n, _ in legende] == list(range(1, 14)) and all(norme(figure.get(n, "?")) == norme(m) for n, m in legende),
  str([(n, m, figure.get(n)) for n, m in legende if norme(figure.get(n, "?")) != norme(m)]))
v = (re.search(r"<video[^>]*>", deux) or re.search("", "")).group(0)
t("film en 2D : controls, playsinline, preload=\"none\", une affiche ; ni muet, ni autoplay, ni loop (n°387)",
  all(m in v for m in (" controls", " playsinline", 'preload="none"', 'poster="Images/lampadaire_2d.jpg"'))
  and " muted" not in v and "autoplay" not in deux and " loop" not in deux, v)
sources = re.findall(r'<source src="(Films/lampadaire_2d_narre\.(?:mp4|webm))"', deux)


def son(f):
    return "audio" in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(f)],
                                     capture_output=True, text=True).stdout


t("film en 2D : .mp4 puis .webm, qui existent et qui parlent",
  sources == ["Films/lampadaire_2d_narre.mp4", "Films/lampadaire_2d_narre.webm"] and all((ICI / s).exists() and son(ICI / s) for s in sources), str(sources))
piste = re.search(r'<track kind="captions" src="data:text/vtt;charset=utf-8;base64,([^"]+)" srclang="fr"', deux)
t("film en 2D : ses sous-titres français, écrits dans la page, sont la copie exacte du fichier .vtt",
  piste and base64.b64decode(piste.group(1)).decode("utf-8") == (ICI / "Films/lampadaire_2d_narre.fr.vtt").read_text(encoding="utf-8"))

# l'image sans numéros sort encore de ces scripts
GEN = ICI / "_generation" / "film_lampadaire"
for f in ("generer.py", "habiller.py"):
    try:
        ast.parse((GEN / f).read_text(encoding="utf-8"))
        ok = True
    except (OSError, SyntaxError):
        ok = False
    t("script %s présent et lisible par Python (il fabrique `lampadaire_3d_sans_numeros.jpg`)" % f, ok)
t("cette image est là", (ICI / "Images/lampadaire_3d_sans_numeros.jpg").read_bytes()[:2] == b"\xff\xd8")

b.dans_la_page(pages_a4=6, activite="Fonctions, solutions… et matériaux")
b.fin()
