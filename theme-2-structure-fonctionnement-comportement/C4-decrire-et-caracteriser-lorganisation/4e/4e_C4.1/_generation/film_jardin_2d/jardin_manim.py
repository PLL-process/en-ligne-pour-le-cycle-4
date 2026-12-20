# -*- coding: utf-8 -*-
"""« Le jardin, quand la terre sèche » (4e_C4.1) en 2D, avec Manim Community — chantier « animations uniformes »,
vague 1 (20/12/2026). Même planche que le film 2D du lampadaire (5e_C4.1/_generation/film_lampadaire_2d/) :
palette du site, légende-bandeau en bas, pastilles blanches numérotées comme la légende de la page.

    manim -qh --fps 30 -r 1440,1014 jardin_manim.py Jardin

Les quatre phrases de la voix (Audio/film_jardin_phrase1..4, les mêmes que le film en 3D) sont posées ensuite par
ffmpeg aux instants de DEBUT_PHRASES.
"""
from manim import *

BG = "#050f24"; JOUR = "#2966b1"; TEXTE = "#e4eaf5"; SUB = "#9bbefc"; BORD = "#274a8a"
ENERGIE = "#ffb454"; LUMIERE = "#ffd66b"; HL = "#61dafb"; OK = "#81fba1"; EAU = "#4fb3ff"
BOIS = "#b07a45"; TERRE_SECHE = "#c9a36b"; TERRE_HUMIDE = "#6b4a2b"; FEUILLE = "#5fcf6a"
POLICE = "Inter"

config.frame_height = 8.0
config.frame_width = 8.0 * 1440 / 1014
config.background_color = JOUR             # le jour, comme le film 2D du lampadaire

DEBUT_PHRASES = [0.4, 4.6, 11.6, 17.9]            # les mêmes instants que le film en 3D narré


def legende(txt):
    t = Text(txt, font=POLICE, font_size=34, color=TEXTE, weight=MEDIUM)
    bande = RoundedRectangle(corner_radius=0.18, width=t.width + 0.8, height=t.height + 0.5,
                             fill_color=BG, fill_opacity=0.82, stroke_width=0)
    return VGroup(bande, t).move_to(DOWN * 3.35)


def pastille(n, point):
    c = Circle(radius=0.3, fill_color=WHITE, fill_opacity=1, stroke_color=BG, stroke_width=2)
    t = Text(str(n), font=POLICE, font_size=26 if n < 10 else 22, color=BG, weight=BOLD).move_to(c)
    return VGroup(c, t).move_to(point)


class Jardin(Scene):
    def construct(self):
        sol = Line(LEFT * 7, RIGHT * 7, color=BORD, stroke_width=6).shift(DOWN * 2.4)
        # le réservoir (5) et la pompe (4), à gauche
        reservoir = RoundedRectangle(corner_radius=0.12, width=1.1, height=1.7, fill_color="#3f7fd0",
                                     fill_opacity=1, stroke_width=0).move_to([-5.3, -1.5, 0])
        niveau = Rectangle(width=1.0, height=1.1, fill_color=EAU, fill_opacity=0.55,
                           stroke_width=0).align_to(reservoir, DOWN).shift(UP * 0.05).set_x(-5.3)
        pompe = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.36, fill_color="#2b4f8f",
                                 fill_opacity=1, stroke_color=HL, stroke_width=1.5).move_to([-4.45, -2.2, 0])
        # le tuyau, l'électrovanne (3), puis les trois bacs (6) avec leur capteur (2)
        xs = [-2.6, -0.4, 1.8]
        tuyau = VMobject(color="#1d2a44", stroke_width=7).set_points_as_corners(
            [[-4.2, -2.2, 0], [-3.6, -2.2, 0], [-3.6, -0.55, 0], [xs[2] + 0.6, -0.55, 0]])
        vanne = Square(side_length=0.34, fill_color=OK, fill_opacity=1, stroke_width=0).move_to([-3.6, -1.3, 0])
        bacs, terres, plantes, capteurs, gouttes_pos = VGroup(), VGroup(), VGroup(), VGroup(), []
        for x in xs:
            bac = Rectangle(width=1.8, height=0.95, fill_color=BOIS, fill_opacity=1, stroke_width=0).move_to([x, -1.85, 0])
            terre = Rectangle(width=1.65, height=0.22, fill_color=TERRE_SECHE, fill_opacity=1,
                              stroke_width=0).align_to(bac, UP).set_x(x)
            for dx in (-0.45, 0.05, 0.5):
                plantes.add(Ellipse(width=0.42, height=0.24, fill_color=FEUILLE, fill_opacity=1,
                                    stroke_width=0).move_to([x + dx, -1.2, 0]))
            cap = VGroup(Line([x + 0.75, -1.0, 0], [x + 0.75, -1.6, 0], color="#c9d3e6", stroke_width=4),
                         Dot([x + 0.75, -0.98, 0], radius=0.08, color="#8090a8"))
            bacs.add(bac); terres.add(terre); capteurs.add(cap)
            gouttes_pos.append([x - 0.2, -0.55, 0])
        # le poteau, le panneau (1), le boîtier (7)
        PX = 4.4
        poteau = Line([PX, -2.4, 0], [PX, 2.3, 0], color="#c9d3e6", stroke_width=9)
        panneau = Rectangle(width=1.9, height=0.12, fill_color="#1b2f55", fill_opacity=1, stroke_color=LUMIERE,
                            stroke_width=2).rotate(0.35).move_to([PX - 0.1, 2.55, 0])
        boitier = RoundedRectangle(corner_radius=0.06, width=0.85, height=1.05, fill_color="#e4eaf5",
                                   fill_opacity=1, stroke_width=0).move_to([PX - 0.55, 0.1, 0])
        antenne = Line(boitier.get_corner(UR) + LEFT * 0.12, boitier.get_corner(UR) + LEFT * 0.12 + UP * 0.45,
                       color="#c9d3e6", stroke_width=4)
        fil = VMobject(color="#2a3550", stroke_width=3).set_points_as_corners(
            [boitier.get_bottom(), [PX - 0.55, -0.55, 0], [xs[2] + 0.75, -0.55, 0]])
        jardin = VGroup(sol, fil, tuyau, reservoir, niveau, pompe, vanne, bacs, terres, plantes, capteurs,
                        poteau, panneau, boitier, antenne)
        OFF = RIGHT * 0.45 + UP * 0.45                  # tout le jardin dans le cadre, le bandeau dessous
        jardin.shift(OFF)
        gouttes_pos = [list(np.array(p) + OFF) for p in gouttes_pos]
        self.add(jardin)

        # ── 1. le soleil éclaire le panneau (0 → 4,6 s) ──
        soleil = Circle(radius=0.55, fill_color=LUMIERE, fill_opacity=1, stroke_width=0).move_to([1.2, 3.1, 0])
        self.add(soleil)
        rayons = VGroup(*[DashedLine(soleil.get_center() + d, panneau.get_center() + d * 0.4, dash_length=0.12,
                                     color=LUMIERE, stroke_width=3) for d in (UP * 0.18, ORIGIN, DOWN * 0.18)])
        l1 = legende("Le soleil éclaire le panneau")
        self.add(l1)
        self.play(LaggedStart(*[Create(r) for r in rayons], lag_ratio=0.25), run_time=2.1, rate_func=linear)
        self.play(panneau.animate.set_stroke(LUMIERE, width=5), run_time=0.8)
        self.wait(1.7)                                             # 4,6 s

        # ── 2. les capteurs mesurent, le boîtier envoie par Wi-Fi (4,6 → 11,6 s) ──
        self.remove(l1)
        l2 = legende("Les capteurs mesurent l'humidité")
        self.add(l2)
        for cap in capteurs:
            self.play(cap[1].animate.set_color(HL).scale(1.6), run_time=0.45, rate_func=rate_functions.ease_out_expo)
            self.play(cap[1].animate.set_color("#8090a8").scale(1 / 1.6), run_time=0.35)
        mesures = VGroup(*[DashedLine(c[1].get_center(), boitier.get_left(), dash_length=0.1, color=HL,
                                      stroke_width=2.5) for c in capteurs])
        self.play(LaggedStart(*[Create(m) for m in mesures], lag_ratio=0.2), run_time=1.2, rate_func=linear)
        self.remove(l2)
        l2b = legende("Le boîtier envoie les mesures par Wi-Fi")
        self.add(l2b)
        ondes = VGroup(*[Arc(radius=r, start_angle=-PI / 4, angle=PI / 2, color=HL, stroke_width=3)
                         .move_arc_center_to(antenne.get_end()) for r in (0.3, 0.55, 0.8)])
        for _ in range(2):
            self.play(LaggedStart(*[Create(o) for o in ondes], lag_ratio=0.3), run_time=0.9, rate_func=linear)
            self.play(FadeOut(ondes), run_time=0.35)
        self.play(FadeOut(mesures), run_time=0.4)
        self.wait(0.7)                                             # 11,6 s

        # ── 3. la terre est sèche : la pompe, l'eau jusqu'aux bacs (11,6 → 17,9 s) ──
        self.remove(l2b)
        l3 = legende("Terre sèche : l'arrosage démarre")
        self.add(l3)
        self.play(pompe.animate.set_fill(HL), vanne.animate.set_fill(LUMIERE), run_time=0.6)
        eau = tuyau.copy().set_stroke(EAU, width=4)
        self.play(Create(eau), run_time=2.0, rate_func=linear)
        gouttes = VGroup(*[Line(p, [p[0], -1.25, 0], color=EAU, stroke_width=5) for p in gouttes_pos])
        self.play(LaggedStart(*[Create(g) for g in gouttes], lag_ratio=0.25),
                  niveau.animate.stretch_to_fit_height(0.6).align_to(reservoir, DOWN).shift(UP * 0.05),
                  run_time=1.3)
        self.play(*[t.animate.set_fill(TERRE_HUMIDE) for t in terres], run_time=1.4)
        self.play(FadeOut(gouttes), pompe.animate.set_fill("#2b4f8f"), vanne.animate.set_fill(OK),
                  FadeOut(eau), run_time=0.6)
        self.wait(0.4)                                             # ≈ 17,9 s

        # ── 4. le boîtier s'ouvre : cinq pièces, une à la fois (17,9 → ≈ 25,6 s) ──
        self.remove(l3)
        loupe = Circle(radius=1.6, fill_color="#0d2347", fill_opacity=1, stroke_color=SUB,
                       stroke_width=3).move_to([-3.4, 1.75, 0])
        lien = Line(boitier.get_left(), loupe.point_at_angle(-PI * 0.12), color=SUB, stroke_width=2)

        def piece(couleur, w, h, pos):
            return RoundedRectangle(corner_radius=0.06, width=w, height=h, fill_color=couleur, fill_opacity=1,
                                    stroke_width=0).move_to(loupe.get_center() + pos)
        carte = piece("#2e8b57", 1.0, 0.6, UP * 0.55 + LEFT * 0.35)
        wifi = piece("#3a4660", 0.36, 0.3, UP * 0.75 + RIGHT * 0.65)
        relais = piece("#5b8def", 0.42, 0.42, UP * 0.02 + RIGHT * 0.75)
        regul = piece("#8f7bd8", 0.5, 0.5, DOWN * 0.72 + RIGHT * 0.55)
        batt = piece("#ff7b88", 1.0, 0.48, DOWN * 0.68 + LEFT * 0.45)
        fils = VGroup(Line(batt.get_top(), carte.get_bottom(), color=ENERGIE, stroke_width=3),
                      Line(regul.get_top(), relais.get_bottom(), color=ENERGIE, stroke_width=3))
        dedans = VGroup(fils, carte, wifi, relais, regul, batt)
        l4 = legende("Dans le boîtier, cinq pièces")
        self.add(l4)
        self.play(Create(lien), GrowFromPoint(loupe, boitier.get_center()), run_time=1.2,
                  rate_func=rate_functions.ease_out_expo)
        self.play(LaggedStart(*[FadeIn(p, scale=0.9) for p in dedans], lag_ratio=0.2), run_time=1.5,
                  rate_func=rate_functions.ease_out_expo)
        for n, p in [(8, carte), (9, wifi), (10, relais), (11, regul), (12, batt)]:
            self.play(FadeIn(pastille(n, p.get_corner(UL) + LEFT * 0.05 + UP * 0.05), scale=0.8),
                      run_time=0.55, rate_func=rate_functions.ease_out_expo)
            self.wait(0.45)

        # ── 5. l'image complète : toutes les pastilles, puis immobile 1,5 s (n°176) ──
        self.remove(l4)
        reperes = [(1, panneau.get_center() + LEFT * 0.75 + UP * 0.45), (2, capteurs[0][1].get_center() + UP * 0.5),
                   (3, vanne.get_center() + LEFT * 0.5), (4, pompe.get_center() + DOWN * 0.6),
                   (5, reservoir.get_top() + UP * 0.45), (6, bacs[1].get_center() + DOWN * 0.05),
                   (7, boitier.get_center() + LEFT * 0.75 + DOWN * 0.35)]
        self.play(LaggedStart(*[FadeIn(pastille(n, p), scale=0.8) for n, p in reperes], lag_ratio=0.08),
                  run_time=1.3, rate_func=rate_functions.ease_out_expo)
        self.wait(1.5)
