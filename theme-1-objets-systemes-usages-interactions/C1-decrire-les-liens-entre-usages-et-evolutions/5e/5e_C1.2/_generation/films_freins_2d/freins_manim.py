# -*- coding: utf-8 -*-
"""Les trois freins (5e_C1.2) en 2D, avec Manim Community — chantier « animations uniformes », vague 3 (20/12/2026).
Même planche que les films 2D du lampadaire, du jardin et de la station : palette du site, bandeau, pastilles.

    manim -qh --fps 30 -r 1440,1014 freins_manim.py Patins Disque Tambour

Une roue vue de côté, dans sa fourche ; on serre le levier ; les pièces viennent se toucher ; la roue ralentit et
s'arrête ; l'endroit qui a frotté devient orange. Le film ne trace pas la distance à l'axe : c'est la question (n°177).
Les quatre phrases communes (Audio/film_freins_phrase1..4) sont posées par `_outils/film_narre/narrer.py --fixe`
aux instants 0,3 ; 3,5 ; 5,6 ; 10,4 s — les mêmes que les films en 3D narrés.
"""
from manim import *

BG = "#050f24"; TEXTE = "#e4eaf5"; SUB = "#9bbefc"; METAL = "#c9d3e6"; PNEU = "#1d2433"; CHAUD = "#ff8a3d"
HL = "#61dafb"; POLICE = "Inter"
config.frame_height = 8.0
config.frame_width = 8.0 * 1440 / 1014
config.background_color = "#2966b1"

C = np.array([-0.8, -0.2, 0])      # l'axe de la roue
R = 2.15                            # rayon de la jante


def legende(txt):
    t = Text(txt, font=POLICE, font_size=34, color=TEXTE, weight=MEDIUM)
    bande = RoundedRectangle(corner_radius=0.18, width=t.width + 0.8, height=t.height + 0.5,
                             fill_color=BG, fill_opacity=0.82, stroke_width=0)
    return VGroup(bande, t).move_to(DOWN * 3.35)


def pastille(n, point):
    c = Circle(radius=0.3, fill_color=WHITE, fill_opacity=1, stroke_color=BG, stroke_width=2)
    t = Text(str(n), font=POLICE, font_size=26, color=BG, weight=BOLD).move_to(c)
    return VGroup(c, t).move_to(point)


class Frein(Scene):
    TYPE = "patins"

    def roue(self):
        pneu = Annulus(inner_radius=R, outer_radius=R + 0.32, fill_color=PNEU, fill_opacity=1, stroke_width=0).move_to(C)
        jante = Annulus(inner_radius=R - 0.16, outer_radius=R, fill_color=METAL, fill_opacity=1, stroke_width=0).move_to(C)
        rayons = VGroup(*[Line(C, C + R * np.array([np.cos(a), np.sin(a), 0]), color=METAL, stroke_width=2)
                          for a in np.linspace(0, 2 * PI, 12, endpoint=False)])
        moyeu = Circle(radius=0.32, fill_color="#5b6b88", fill_opacity=1, stroke_width=0).move_to(C)
        return pneu, jante, rayons, moyeu

    def construct(self):
        pneu, jante, rayons, moyeu = self.roue()
        fourche = VGroup(Line(C + UP * 0.05, C + UP * 3.25 + RIGHT * 0.5, color="#8090a8", stroke_width=10),
                         Line(C + UP * 3.25 + RIGHT * 0.5, [4.6, 3.05, 0], color="#8090a8", stroke_width=8))
        guidon = Line([4.2, 3.05, 0], [5.6, 3.05, 0], color=PNEU, stroke_width=14)
        levier = Line([5.5, 2.9, 0], [4.6, 2.4, 0], color=METAL, stroke_width=6)
        t = self.TYPE
        fonds = []
        if t == "patins":                       # deux patins qui pincent la jante, en haut de la roue
            p = C + UP * (R - 0.08)
            pieces = VGroup(RoundedRectangle(corner_radius=0.04, width=0.22, height=0.45, fill_color="#3a4660", fill_opacity=1,
                                             stroke_width=0).move_to(p + LEFT * 0.42),
                            RoundedRectangle(corner_radius=0.04, width=0.22, height=0.45, fill_color="#3a4660", fill_opacity=1,
                                             stroke_width=0).move_to(p + RIGHT * 0.42))
            serre = [m.animate.shift(RIGHT * 0.3 if i == 0 else LEFT * 0.3) for i, m in enumerate(pieces)]
            bras = VGroup(Line(p + LEFT * 0.42 + UP * 0.2, p + UP * 1.05, color=METAL, stroke_width=5),
                          Line(p + RIGHT * 0.42 + UP * 0.2, p + UP * 1.05, color=METAL, stroke_width=5))
            transmission = VMobject(color=PNEU, stroke_width=4).set_points_smoothly([p + UP * 1.05, p + UP * 1.5 + RIGHT * 2, [4.7, 2.5, 0]])
            chaud = Annulus(inner_radius=R - 0.16, outer_radius=R, fill_color=CHAUD, fill_opacity=0, stroke_width=0).move_to(C)
            nums = [(1, [5.4, 2.2, 0]), (2, p + UP * 1.35 + RIGHT * 2.3), (3, p + UP * 1.0 + LEFT * 0.75),
                    (4, p + RIGHT * 1.05 + DOWN * 0.05), (5, C + DOWN * (R - 0.08) + RIGHT * 0.95)]
        elif t == "disque":                     # un petit disque au moyeu, pincé par l'étrier
            disque = Annulus(inner_radius=0.34, outer_radius=0.78, fill_color="#9aa7bd", fill_opacity=1, stroke_width=0).move_to(C)
            fonds = [disque]
            q = C + UP * 0.62 + RIGHT * 0.36
            etrier = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.7, fill_color="#c0392b", fill_opacity=0.9,
                                      stroke_width=0).move_to(q + UP * 0.12)
            pieces = VGroup(Rectangle(width=0.14, height=0.3, fill_color="#3a4660", fill_opacity=1, stroke_width=0).move_to(q + LEFT * 0.12),
                            Rectangle(width=0.14, height=0.3, fill_color="#3a4660", fill_opacity=1, stroke_width=0).move_to(q + RIGHT * 0.12))
            serre = [m.animate.set_fill("#1d2433") for m in pieces]
            bras = VGroup(etrier)
            transmission = VMobject(color=PNEU, stroke_width=4).set_points_smoothly([q + UP * 0.45, q + UP * 2.0 + RIGHT * 1.6, [4.7, 2.5, 0]])
            chaud = Annulus(inner_radius=0.34, outer_radius=0.78, fill_color=CHAUD, fill_opacity=0, stroke_width=0).move_to(C)
            nums = [(1, [5.4, 2.2, 0]), (2, q + UP * 1.8 + RIGHT * 1.6), (3, q + RIGHT * 0.75 + UP * 0.35),
                    (4, q + LEFT * 0.7 + UP * 0.25), (5, C + DOWN * 0.95 + RIGHT * 0.55)]
        else:                                   # le tambour, au moyeu, avec ses deux mâchoires
            tambour = Annulus(inner_radius=0.7, outer_radius=0.9, fill_color="#9aa7bd", fill_opacity=1, stroke_width=0).move_to(C)
            fond = Circle(radius=0.7, fill_color="#0d2347", fill_opacity=1, stroke_width=0).move_to(C)
            fonds = [fond, tambour]
            pieces = VGroup(Arc(radius=0.48, start_angle=PI * 0.6, angle=PI * 0.8, color="#d5dbe8", stroke_width=12).move_arc_center_to(C),
                            Arc(radius=0.48, start_angle=-PI * 0.4, angle=PI * 0.8, color="#d5dbe8", stroke_width=12).move_arc_center_to(C))
            came = Rectangle(width=0.14, height=0.36, fill_color=METAL, fill_opacity=1, stroke_width=0).move_to(C + UP * 0.12 + RIGHT * 0.02)
            serre = [pieces[0].animate.scale(1.33, about_point=C), pieces[1].animate.scale(1.33, about_point=C), Rotate(came, PI / 3)]
            bras = VGroup(came)
            transmission = VMobject(color=PNEU, stroke_width=4).set_points_smoothly([C + UP * 0.95 + RIGHT * 0.3, C + UP * 2.4 + RIGHT * 2.4, [4.7, 2.5, 0]])
            chaud = Annulus(inner_radius=0.7, outer_radius=0.9, fill_color=CHAUD, fill_opacity=0, stroke_width=0).move_to(C)
            nums = [(1, [5.4, 2.2, 0]), (2, C + UP * 2.6 + RIGHT * 2.2), (3, C + UP * 0.25 + RIGHT * 1.35),
                    (4, C + LEFT * 1.35 + DOWN * 0.1), (5, C + DOWN * 1.35 + RIGHT * 0.5)]
        self.add(pneu, jante, rayons, moyeu, *fonds, chaud, fourche, transmission, guidon, levier, bras, pieces)
        tourne = VGroup(rayons)

        # 1. la roue tourne ; on serre le levier (0 → 3,5 s)
        l1 = legende("On serre le levier")
        self.add(l1)
        self.play(Rotate(tourne, -PI * 1.2, about_point=C), run_time=2.0, rate_func=linear)
        self.play(Rotate(tourne, -PI * 0.75, about_point=C), Rotate(levier, 0.22, about_point=levier.get_start()),
                  run_time=1.2, rate_func=linear)
        self.play(Rotate(tourne, -PI * 0.25, about_point=C), run_time=0.3, rate_func=linear)
        # 2. les pièces viennent se toucher (3,5 → 5,6 s)
        self.remove(l1)
        l2 = legende("Regarde ce qui se touche")
        self.add(l2)
        self.play(*serre, Rotate(tourne, -PI * 0.6, about_point=C), run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.play(Rotate(tourne, -PI * 0.7, about_point=C), run_time=1.2, rate_func=linear)
        # 3. la roue ralentit, puis s'arrête ; l'endroit qui frotte chauffe (5,6 → 10,4 s)
        self.remove(l2)
        l3 = legende("La roue ralentit, puis s'arrête")
        self.add(l3)
        self.play(Rotate(tourne, -PI * 1.6, about_point=C), chaud.animate.set_fill(opacity=0.75), run_time=3.6,
                  rate_func=rate_functions.ease_out_cubic)
        self.wait(1.2)
        # 4. où a-t-elle chauffé ? les numéros (10,4 → 15 s)
        self.remove(l3)
        l4 = legende("Où la roue a-t-elle chauffé ?")
        self.add(l4)
        self.play(chaud.animate.set_fill(opacity=1), run_time=0.8)
        self.wait(1.0)
        self.remove(l4)
        self.play(LaggedStart(*[FadeIn(pastille(n, pt), scale=0.8) for n, pt in nums], lag_ratio=0.1), run_time=1.3,
                  rate_func=rate_functions.ease_out_expo)
        self.wait(1.5)


class Patins(Frein):
    TYPE = "patins"


class Disque(Frein):
    TYPE = "disque"


class Tambour(Frein):
    TYPE = "tambour"
