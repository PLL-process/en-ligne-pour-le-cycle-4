# -*- coding: utf-8 -*-
"""Banc de la lecture d'une pastille numérotée (`_outils/film_reperes/detecter.py`, clé de voûte n°392).

    python3 _outils/tests_controle_film_reperes.py

Des images fabriquées ici, où l'on sait ce qu'il y a : la pastille est vue là où elle est (seule, sur un fond blanc, au bout d'un trait
blanc), et n'est PAS vue là où elle n'est pas (décalée, absente, un simple rond clair sans anneau). Sortie : 0 tout passe, 1 sinon.
"""
import pathlib
import sys
import tempfile

from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "film_reperes"))
from detecter import disque  # noqa: E402

res = []


def t(nom, ok):
    res.append(bool(ok))
    print("✔" if ok else "✘", nom)


def image(dossier, nom, fond, pastille=None, trait=None, anneau=True, r=17):
    i = Image.new("RGB", (960, 676), fond)
    d = ImageDraw.Draw(i)
    if pastille:
        x, y = pastille
        if anneau:
            d.ellipse([x - r - 4, y - r - 4, x + r + 4, y + r + 4], fill="#0d2347")
        if trait:
            d.line([x, y, *trait], fill="white", width=5)
        d.ellipse([x - r, y - r, x + r, y + r], fill="#f4f7fc")
        d.line([x, y - 7, x, y + 7], fill="#0d2347", width=4)
    f = pathlib.Path(dossier) / nom
    i.save(f)
    return f


with tempfile.TemporaryDirectory() as D:
    t("une pastille sur un fond sombre est vue", disque(image(D, "a.png", "#22334a", (300, 200)), 300, 200))
    t("une pastille devant une porte blanche est vue", disque(image(D, "b.png", "#eceff3", (300, 200)), 300, 200))
    t("une pastille au bout d'un trait blanc est vue", disque(image(D, "c.png", "#22334a", (300, 200), (520, 330)), 300, 200))
    t("une petite pastille (téléphone) est vue", disque(image(D, "d.png", "#8899aa", (300, 200), r=11), 300, 200))
    t("à 8 px du centre : encore vue (la règle tolère 12 px)", disque(image(D, "e.png", "#22334a", (300, 200)), 306, 205))
    t("à 40 px du centre : refusée (l'affiche a changé)", not disque(image(D, "f.png", "#22334a", (300, 200)), 340, 200))
    t("aucune pastille : refusée", not disque(image(D, "g.png", "#eceff3"), 300, 200))
    t("un rond clair sans anneau sombre : refusé", not disque(image(D, "h.png", "#8899aa", (300, 200), anneau=False), 300, 200))

print("\n%d / %d" % (sum(res), len(res)))
sys.exit(0 if all(res) else 1)
