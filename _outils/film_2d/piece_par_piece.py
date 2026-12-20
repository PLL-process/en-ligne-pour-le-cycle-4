# -*- coding: utf-8 -*-
"""Film « pièce par pièce » d'un objet 3D du site, avec Manim — chantier « animations uniformes », vague 5 (20/12/2026).

    FILM_SPEC=<spec.json> manim -qh --fps 30 -r 1440,1014 _outils/film_2d/piece_par_piece.py PieceParPiece

La spec (écrite par `objets.py`) donne : l'image (l'affiche large de l'objet, 1600 × 1200, pastilles comprises),
ses repères [n, x, y] en pixels (`_outils/film_reperes/reperes.json`), le nom de chaque pièce (la légende de la page)
et la durée de chaque phrase de la voix. Pour chaque pièce, à son tour : un anneau grandit autour de sa pastille, le
bandeau dit « n — nom », pendant que la voix le dit ; les pièces déjà dites restent cerclées, plus pâles. À la fin :
toutes cerclées, immobile 1,5 s (n°176 : l'affiche du film est cette dernière image).
Même planche que les films 2D des séquences : palette du site, bandeau en bas, anneaux couleur « HL ».
"""
import json
import os

from manim import *

BG = "#050f24"; TEXTE = "#e4eaf5"; HL = "#61dafb"; SUB = "#9bbefc"
POLICE = "Inter"
config.frame_height = 8.0
config.frame_width = 8.0 * 1440 / 1014
config.background_color = BG

SPEC = json.loads(open(os.environ["FILM_SPEC"], encoding="utf-8").read())
H_IMG = 6.3                                    # hauteur de l'image dans le cadre (unités Manim)
CENTRE = np.array([0, 0.55, 0])
DEBUT, PAUSE = 0.5, 0.45                       # avant la première phrase ; entre deux phrases


def bandeau(txt):
    t = Text(txt, font=POLICE, font_size=32, color=TEXTE, weight=MEDIUM)
    if t.width > config.frame_width - 1.4:
        t.scale_to_fit_width(config.frame_width - 1.4)
    b = RoundedRectangle(corner_radius=0.18, width=t.width + 0.8, height=t.height + 0.5,
                         fill_color="#0d2347", fill_opacity=0.92, stroke_width=0)
    return VGroup(b, t).move_to(DOWN * 3.35)


def point(img, x, y, W, H):
    return img.get_corner(UL) + RIGHT * (x / W) * img.width + DOWN * (y / H) * img.height


class PieceParPiece(Scene):
    def construct(self):
        img = ImageMobject(SPEC["image"]).set_height(H_IMG).move_to(CENTRE)
        cadre = RoundedRectangle(corner_radius=0.2, width=img.width + 0.12, height=img.height + 0.12,
                                 stroke_color="#274a8a", stroke_width=2, fill_opacity=0).move_to(img)
        W, H = SPEC["taille"]
        self.add(img, cadre)
        titre = bandeau(SPEC["titre"])
        self.add(titre)
        self.wait(DEBUT)
        anneaux = []
        for (n, x, y), nom, d in zip(SPEC["reperes"], SPEC["noms"], SPEC["durees"]):
            p = point(img, x, y, W, H)
            a = Circle(radius=0.42, color=HL, stroke_width=6).move_to(p)
            self.remove(titre)
            titre = bandeau("%d — %s" % (n, nom))
            self.add(titre)
            for b in anneaux:
                b.set_stroke(SUB, width=3, opacity=0.7)
            self.play(GrowFromCenter(a), run_time=0.45, rate_func=rate_functions.ease_out_expo)
            anneaux.append(a)
            self.wait(max(0.2, d + PAUSE - 0.45))
        self.remove(titre)
        for b in anneaux:
            b.set_stroke(HL, width=4, opacity=1)
        self.add(bandeau(SPEC["fin"]))
        self.wait(1.5)
