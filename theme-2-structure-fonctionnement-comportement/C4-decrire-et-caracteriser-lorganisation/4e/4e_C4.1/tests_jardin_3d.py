#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc des films du jardin (4e_C4.1, activité 1, bloc #jardin-3d) : le film réaliste du jardin entier, puis le même jardin en 2D.

    python3 tests_jardin_3d.py

Refait le 24/12/2026 : le film « Comment ça marche ? » (trois bacs, une pompe, une électrovanne par bac) a remplacé le film Blender
de 29 s (04/12/2026).
Ce qu'il vérifie : la place du bloc (activité 1, avant sa consigne et le schéma à compléter) ; plus aucun fichier de l'ancien film
(son affiche reste : 4e_C6.1 la montre) ; les douze numéros de la légende sont ceux de la dernière image, avec les mots du schéma
des deux chaînes (n°348) ; ni la légende, ni la note, ni la description ne nomment une fonction ou une forme d'énergie : ce sont les
réponses de l'activité (n°177) ; le film lui-même, par le banc commun ; le film en 2D ; dans Chromium : silence à l'ouverture, 390 et
1 280 px, « mouvement réduit », impression (trois pages, comme avant), mode mission, épinglé.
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

b = Banc(ICI / "sequence_4e_C4.1-C4.9_jardin_connecte.html", "jardin-3d", ["jardin_entier"])
t = b.t
b.pose(apres='id="act1"', avant="a) Pose chaque fonction dans son bloc")
anciens = [f.name for f in (ICI / "Films").glob("jardin_3d*")]
t("les fichiers de l'ancien film sont partis, et la page n'en parle plus",
  not anciens and not re.search(r"jardin_3d(_narre)?\.(mp4|webm|jpg)|j3dFilm|j3dJouer", b.html), str(anciens))
b.commun()

# les numéros : ceux de la dernière image, avec les mots du schéma des deux chaînes (n°348)
legende = [(int(n), H.unescape(re.sub(r"<[^>]+>", "", m))) for n, m in re.findall(r'<li value="(\d+)">(.+?)</li>', b.dedans)]
image = json.loads((DEPOT / "_outils/film_reperes/reperes.json").read_text(encoding="utf-8")).get("jardin_entier_fonctionnement.jpg", {}).get("reperes", [])
t("légende : douze numéros, rangés dans l'ordre, ceux de la dernière image du film",
  [n for n, _ in legende] == list(range(1, 13)) == sorted(r[0] for r in image), "%s / %s" % ([n for n, _ in legende], sorted(r[0] for r in image)))
schema = [H.unescape(m).strip().lower().replace("’", "'") for m in
          re.findall(r"<text[^>]*>([^<]+)</text>", (ICI / "Images/chaines_jardin_connecte.svg").read_text(encoding="utf-8"))]


def racine(m):
    return re.sub(r"^(l'|le |la |les )", "", m.lower()).split(" (")[0].strip().replace("’", "'")[:8]


# le boîtier n'est pas dans le schéma (il n'a ni fonction ni énergie) : la séquence l'appelle « le boîtier de la carte »
t("chaque mot de la légende est un mot du schéma des deux chaînes",
  len(schema) >= 30 and all(any(racine(m) in x for x in schema) for _, m in legende if m != "le boîtier de la carte"),
  str([m for _, m in legende if not any(racine(m) in x for x in schema)]))
texte = H.unescape(re.sub(r"<script[^>]*>.*?</script>|<[^>]+>", " ", b.dedans, flags=re.S)) + " ".join(H.unescape(x) for x in re.findall(r'aria-label="([^"]+)"', b.dedans))
souffle = re.findall(r"\b(?:acquérir|traiter|communiquer|stocke\w*|distribu\w*|conver[ts]\w*|alimente\w*|énergie (?:lumineuse|électrique|chimique|cinétique))\b", texte, re.I)
t("le bloc ne souffle ni une fonction ni une forme d'énergie : ce sont les réponses de l'activité (n°177)", not souffle, str(souffle))
t("la légende dit combien il y en a : une électrovanne par bac, un relais par électrovanne et un pour la pompe",
  "l'électrovanne (une par bac)" in texte and "un par électrovanne, un pour la pompe" in texte)

# le même jardin en 2D
deux = b.dedans[b.dedans.find('id="jardin-2d"'):]
t("film en 2D : le texte dit qu'une seule électrovanne y est dessinée", "une seule électrovanne est dessinée" in H.unescape(re.sub(r"<[^>]+>", "", deux)))
v = (re.search(r"<video[^>]*>", deux) or re.search("", "")).group(0)
t("film en 2D : controls, playsinline, preload=\"none\", une affiche ; ni muet, ni autoplay, ni loop (n°387)",
  all(m in v for m in (" controls", " playsinline", 'preload="none"', 'poster="Images/jardin_2d.jpg"'))
  and " muted" not in v and "autoplay" not in deux and " loop" not in deux, v)
sources = re.findall(r'<source src="(Films/jardin_2d_narre\.(?:mp4|webm))"', deux)


def son(f):
    return "audio" in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(f)],
                                     capture_output=True, text=True).stdout


t("film en 2D : .mp4 puis .webm, qui existent et qui parlent",
  sources == ["Films/jardin_2d_narre.mp4", "Films/jardin_2d_narre.webm"] and all((ICI / s).exists() and son(ICI / s) for s in sources), str(sources))
piste = re.search(r'<track kind="captions" src="data:text/vtt;charset=utf-8;base64,([^"]+)" srclang="fr"', deux)
t("film en 2D : ses sous-titres français, écrits dans la page, sont la copie exacte du fichier .vtt",
  piste and base64.b64decode(piste.group(1)).decode("utf-8") == (ICI / "Films/jardin_2d_narre.fr.vtt").read_text(encoding="utf-8"))
t("l'ancienne affiche est gardée pour 4e_C6.1, qui la montre", (ICI / "Images/jardin_3d.jpg").read_bytes()[:2] == b"\xff\xd8")

b.dans_la_page(pages_a4=3, activite="Suivre l'énergie du soleil jusqu'à l'eau")
b.fin()
