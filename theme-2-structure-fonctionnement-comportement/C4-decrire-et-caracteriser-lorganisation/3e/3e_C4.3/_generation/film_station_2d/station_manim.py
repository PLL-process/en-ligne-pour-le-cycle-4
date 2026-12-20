# -*- coding: utf-8 -*-
"""« La station quand le vent se lève » (3e_C4.3) en 2D, avec Manim Community — chantier « animations uniformes »,
vague 2 (20/12/2026). Même planche que les films 2D du lampadaire et du jardin : palette du site, légende-bandeau en
bas, pastilles blanches numérotées comme la légende de la page (sans 8 ni 10, comme le film en 3D).

    manim -qh --fps 30 -r 1440,1014 station_manim.py Station

Les quatre phrases de la voix (Audio/film_station_phrase1..4, les mêmes que le film en 3D) sont posées ensuite par
ffmpeg aux instants de DEBUT_PHRASES.
"""
import random

from manim import *

BG = "#050f24"; TEXTE = "#e4eaf5"; SUB = "#9bbefc"; BORD = "#274a8a"
ENERGIE = "#ffb454"; LUMIERE = "#ffd66b"; HL = "#61dafb"; ALERTE = "#ff7b88"; METAL = "#c9d3e6"
POLICE = "Inter"

config.frame_height = 8.0
config.frame_width = 8.0 * 1440 / 1014
config.background_color = BG               # l'orage : le même fond nuit que le film en 3D

DEBUT_PHRASES = [0.4, 4.8, 12.0, 19.6]      # les mêmes instants que le film en 3D narré


def legende(txt):
    t = Text(txt, font=POLICE, font_size=34, color=TEXTE, weight=MEDIUM)
    bande = RoundedRectangle(corner_radius=0.18, width=t.width + 0.8, height=t.height + 0.5,
                             fill_color="#0d2347", fill_opacity=0.9, stroke_width=0)
    return VGroup(bande, t).move_to(DOWN * 3.35)


def pastille(n, point):
    c = Circle(radius=0.3, fill_color=WHITE, fill_opacity=1, stroke_color=BG, stroke_width=2)
    t = Text(str(n), font=POLICE, font_size=26 if n < 10 else 22, color=BG, weight=BOLD).move_to(c)
    return VGroup(c, t).move_to(point)


class Station(Scene):
    def construct(self):
        random.seed(4)
        X = -1.6
        toit = Line(LEFT * 7, RIGHT * 7, color=BORD, stroke_width=6).shift(DOWN * 2.6)
        socle = RoundedRectangle(corner_radius=0.05, width=0.9, height=0.25, fill_color="#5b6b88", fill_opacity=1,
                                 stroke_width=0).move_to([X, -2.48, 0])
        mat = Line([X, -2.4, 0], [X, 2.9, 0], color=METAL, stroke_width=9)
        traverse = Line([X - 1.5, 2.55, 0], [X + 1.5, 2.55, 0], color=METAL, stroke_width=6)
        # l'anémomètre (1) à gauche : un axe et trois coupelles
        axe_a = Line([X - 1.4, 2.55, 0], [X - 1.4, 2.95, 0], color=METAL, stroke_width=4)
        moulinet = VGroup(*[VGroup(Line(ORIGIN, RIGHT * 0.42, color=METAL, stroke_width=3),
                                   Circle(radius=0.11, fill_color=HL, fill_opacity=1, stroke_width=0).move_to(RIGHT * 0.45))
                            .rotate(a, about_point=ORIGIN) for a in (0, 2 * PI / 3, 4 * PI / 3)]).move_to([X - 1.4, 3.0, 0])
        # la girouette (2) à droite : une flèche sur un pivot
        axe_g = Line([X + 1.4, 2.55, 0], [X + 1.4, 2.9, 0], color=METAL, stroke_width=4)
        girouette = VGroup(Line(LEFT * 0.45, RIGHT * 0.45, color=METAL, stroke_width=4),
                           Triangle(fill_color=METAL, fill_opacity=1, stroke_width=0).scale(0.12).rotate(-PI / 2).move_to(RIGHT * 0.48),
                           Square(side_length=0.26, fill_color=HL, fill_opacity=1, stroke_width=0).move_to(LEFT * 0.45)
                           ).move_to([X + 1.4, 2.95, 0]).rotate(PI * 0.6)
        # l'antenne radio (3), le gyrophare (4), le panneau (5), le pluviomètre (6), la sirène (7), le coffret (9)
        antenne = Line([X + 1.05, 0.9, 0], [X + 1.05, 2.4, 0], color=METAL, stroke_width=3)
        bras = Line([X, 0.9, 0], [X + 1.3, 0.9, 0], color=METAL, stroke_width=5)
        gyro = VGroup(RoundedRectangle(corner_radius=0.05, width=0.36, height=0.12, fill_color="#3a4660", fill_opacity=1,
                                       stroke_width=0),
                      Arc(radius=0.16, start_angle=0, angle=PI, fill_color="#8a3040", fill_opacity=1, stroke_width=0)
                      .shift(UP * 0.06)).move_to([X + 1.3, 1.02, 0])
        panneau = Rectangle(width=1.4, height=0.12, fill_color="#1b2f55", fill_opacity=1, stroke_color=LUMIERE,
                            stroke_width=2).rotate(-0.25).move_to([X - 0.95, 0.95, 0])
        bras_p = Line([X, 0.9, 0], [X - 0.4, 0.9, 0], color=METAL, stroke_width=5)
        pluvio = RoundedRectangle(corner_radius=0.05, width=0.36, height=0.5, fill_color=TEXTE, fill_opacity=1,
                                  stroke_width=0).move_to([X - 0.42, 1.95, 0])
        bras_pl = Line([X, 1.95, 0], [X - 0.25, 1.95, 0], color=METAL, stroke_width=4)
        sirene = VGroup(Polygon([0, -0.13, 0], [0, 0.13, 0], [-0.42, 0.28, 0], [-0.42, -0.28, 0], fill_color=ALERTE,
                                fill_opacity=1, stroke_width=0)).move_to([X - 0.3, 0.05, 0])
        coffret = RoundedRectangle(corner_radius=0.06, width=0.85, height=1.0, fill_color=TEXTE, fill_opacity=1,
                                   stroke_width=0).move_to([X, -0.95, 0])
        station = VGroup(toit, socle, mat, traverse, axe_a, axe_g, antenne, bras, bras_p, bras_pl, panneau, gyro,
                         pluvio, sirene, coffret, girouette, moulinet)
        self.add(station)

        # ── 1. le vent se lève, la pluie tombe (0 → 4,8 s) ──
        l1 = legende("Le vent se lève, la pluie tombe")
        self.add(l1)

        def vent(n, y0, y1):
            return VGroup(*[Line(ORIGIN, RIGHT * random.uniform(0.6, 1.4), color=SUB, stroke_width=2, stroke_opacity=0.7)
                            .move_to([random.uniform(-6.5, -2), random.uniform(y0, y1), 0]) for _ in range(n)])

        def pluie(n):
            return VGroup(*[Line(ORIGIN, DOWN * 0.35 + RIGHT * 0.12, color=HL, stroke_width=2, stroke_opacity=0.6)
                            .move_to([random.uniform(-6.5, 6.5), random.uniform(-2.2, 3.6), 0]) for _ in range(n)])
        rafales = vent(14, -2, 3.6)
        gouttes = pluie(30)
        self.play(rafales.animate.shift(RIGHT * 8).set_opacity(0.2), FadeIn(gouttes), run_time=2.4, rate_func=linear)
        self.play(gouttes.animate.shift(DOWN * 0.8 + RIGHT * 0.3), Rotate(moulinet, PI, about_point=moulinet.get_center()),
                  run_time=2.0, rate_func=linear)
        self.remove(rafales)

        # ── 2. l'anémomètre accélère, la girouette se tourne vers le vent (4,8 → 12 s) ──
        self.remove(l1)
        l2 = legende("L'anémomètre tourne de plus en plus vite")
        self.add(l2)
        souffles = []
        for k, dur in enumerate((1.6, 1.2, 0.9, 0.8, 0.8)):
            souffles.append(vent(10, -2, 3.6))
            anims = [Rotate(moulinet, 2 * PI, about_point=moulinet.get_center()),
                     gouttes.animate.shift(DOWN * 0.5 + RIGHT * 0.4), souffles[-1].animate.shift(RIGHT * 9)]
            if k == 1:
                anims.append(Rotate(girouette, -PI * 0.6, about_point=girouette[0].get_center()))
            self.play(*anims, run_time=dur, rate_func=linear)
        self.remove(*souffles)
        self.wait(1.3)

        # ── 3. l'alerte part : gyrophare, sirène, radio (12 → 19,6 s) ──
        self.remove(l2)
        l3 = legende("L'alerte part : lumière, son, radio")
        self.add(l3)
        son = VGroup(*[Arc(radius=r, start_angle=PI * 0.75, angle=PI * 0.5, color=ALERTE, stroke_width=4)
                       .move_arc_center_to(sirene.get_left()) for r in (0.3, 0.55, 0.8)])
        radio = VGroup(*[Arc(radius=r, start_angle=-PI / 4, angle=PI / 2, color=LUMIERE, stroke_width=3)
                         .move_arc_center_to(antenne.get_end()) for r in (0.25, 0.5, 0.75)])
        for _ in range(3):
            self.play(gyro[1].animate.set_fill(ALERTE).scale(1.15), LaggedStart(*[Create(a) for a in son], lag_ratio=0.3),
                      LaggedStart(*[Create(a) for a in radio], lag_ratio=0.3), Rotate(moulinet, 2 * PI, about_point=moulinet.get_center()),
                      run_time=1.3, rate_func=linear)
            self.play(gyro[1].animate.set_fill("#8a3040").scale(1 / 1.15), FadeOut(son), FadeOut(radio),
                      Rotate(moulinet, PI, about_point=moulinet.get_center()), run_time=0.9, rate_func=linear)
        self.wait(0.6)

        # ── 4. le coffret s'ouvre : sept pièces, une à la fois (19,6 → ≈ 27 s) ──
        self.remove(l3)
        self.play(FadeOut(gouttes), run_time=0.4)
        loupe = Circle(radius=1.75, fill_color="#0d2347", fill_opacity=1, stroke_color=SUB,
                       stroke_width=3).move_to([3.4, 0.5, 0])
        lien = Line(coffret.get_right(), loupe.point_at_angle(PI * 1.05), color=SUB, stroke_width=2)

        def piece(couleur, w, h, pos):
            return RoundedRectangle(corner_radius=0.05, width=w, height=h, fill_color=couleur, fill_opacity=1,
                                    stroke_width=0).move_to(loupe.get_center() + pos)
        radio_m = piece("#3a4660", 0.42, 0.3, UP * 1.05 + RIGHT * 0.45)
        barometre = piece("#8f7bd8", 0.36, 0.36, UP * 1.05 + LEFT * 0.5)
        micro = piece("#2e8b57", 0.95, 0.55, UP * 0.3 + LEFT * 0.1)
        conv = piece("#5b8def", 0.42, 0.34, DOWN * 0.35 + LEFT * 0.85)
        fusible = piece(LUMIERE, 0.16, 0.36, DOWN * 0.3 + RIGHT * 0.95)
        regul = piece("#4aa3a8", 0.48, 0.48, DOWN * 0.95 + RIGHT * 0.55)
        batt = piece(ALERTE, 0.95, 0.46, DOWN * 0.95 + LEFT * 0.4)
        fils = VGroup(Line(batt.get_top(), micro.get_bottom(), color=ENERGIE, stroke_width=3),
                      Line(regul.get_top(), fusible.get_bottom(), color=ENERGIE, stroke_width=3))
        dedans = VGroup(fils, radio_m, barometre, micro, conv, fusible, regul, batt)
        l4 = legende("Dans le coffret, sept pièces")
        self.add(l4)
        self.play(Create(lien), GrowFromPoint(loupe, coffret.get_center()), run_time=1.0,
                  rate_func=rate_functions.ease_out_expo)
        self.play(LaggedStart(*[FadeIn(p, scale=0.9) for p in dedans], lag_ratio=0.15), run_time=1.2,
                  rate_func=rate_functions.ease_out_expo)
        for n, p in [(12, radio_m), (13, barometre), (14, micro), (15, conv), (16, fusible), (17, regul), (18, batt)]:
            self.play(FadeIn(pastille(n, p.get_corner(UL) + LEFT * 0.05 + UP * 0.05), scale=0.8),
                      run_time=0.45, rate_func=rate_functions.ease_out_expo)
            self.wait(0.3)

        # ── 5. l'image complète : toutes les pastilles, puis immobile 1,5 s (n°176) ──
        self.remove(l4)
        reperes = [(1, moulinet.get_center() + LEFT * 0.75), (2, girouette.get_center() + RIGHT * 0.7),
                   (3, antenne.get_center() + RIGHT * 0.45), (4, gyro.get_center() + RIGHT * 0.5 + UP * 0.1),
                   (5, panneau.get_center() + LEFT * 0.55 + DOWN * 0.45), (6, pluvio.get_center() + LEFT * 0.55),
                   (7, sirene.get_center() + LEFT * 0.6), (9, coffret.get_center() + LEFT * 0.75),
                   (11, mat.point_from_proportion(0.12) + RIGHT * 0.45)]
        self.play(LaggedStart(*[FadeIn(pastille(n, p), scale=0.8) for n, p in reperes], lag_ratio=0.08),
                  run_time=1.3, rate_func=rate_functions.ease_out_expo)
        self.wait(1.5)
