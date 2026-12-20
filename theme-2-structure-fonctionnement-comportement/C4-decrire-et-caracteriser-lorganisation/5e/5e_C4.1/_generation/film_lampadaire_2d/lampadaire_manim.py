# -*- coding: utf-8 -*-
"""Essai : « Le lampadaire, du jour à la nuit » (5e_C4.1) refait en 2D avec Manim Community,
selon la planche d'esthétique de `remotion-film-pedagogique/esthetique.md` (20/12/2026).

    manim -qh --fps 30 -r 1440,1014 lampadaire_manim.py Lampadaire

Les quatre phrases de la voix existante (Audio/film_lampadaire_phrase1..4) sont posées ensuite par ffmpeg
aux instants de DEBUT_PHRASES.
"""
from manim import *

# palette du site (_outils/jetons/palette.json)
BG = "#050f24"; JOUR = "#2966b1"; TEXTE = "#e4eaf5"; SUB = "#9bbefc"; BORD = "#274a8a"
ENERGIE = "#ffb454"; LUMIERE = "#ffd66b"; HL = "#61dafb"; OK = "#81fba1"; CONV = "#c68ef2"
POLICE = "Inter"

config.frame_height = 8.0
config.frame_width = 8.0 * 1440 / 1014
config.background_color = JOUR

# instants (s) où chaque phrase commence ; la phrase n dure D[n]
DEBUT_PHRASES = [0.5, 8.1, 15.0, 22.1]          # ralenti ×1,3 le 20/12 (Pascal : « légèrement » trop rapide)


def legende(txt):
    """Un sous-titre court (2 à 6 mots), centré en bas, sur une bande unie."""
    t = Text(txt, font=POLICE, font_size=34, color=TEXTE, weight=MEDIUM)
    bande = RoundedRectangle(corner_radius=0.18, width=t.width + 0.8, height=t.height + 0.5,
                             fill_color=BG, fill_opacity=0.82, stroke_width=0)
    g = VGroup(bande, t).move_to(DOWN * 3.35)
    return g


def pastille(n, point):
    c = Circle(radius=0.3, fill_color=WHITE, fill_opacity=1, stroke_color=BG, stroke_width=2)
    t = Text(str(n), font=POLICE, font_size=26, color=BG, weight=BOLD).move_to(c)
    return VGroup(c, t).move_to(point)


class Lampadaire(Scene):
    def construct(self):
        # ── le lampadaire (dessiné une fois, il ne bouge plus : il est le sujet) ──
        X = -1.2
        sol = Line(LEFT * 7, RIGHT * 7, color=BORD, stroke_width=6).shift(DOWN * 2.6)
        socle = RoundedRectangle(corner_radius=0.06, width=0.9, height=0.32, fill_color="#5b6b88",
                                 fill_opacity=1, stroke_width=0).move_to([X, -2.45, 0])
        mat = Line([X, -2.3, 0], [X, 2.3, 0], color="#c9d3e6", stroke_width=10)
        bras = Line([X, 2.2, 0], [X - 2.1, 2.45, 0], color="#c9d3e6", stroke_width=8)
        tete = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.26, fill_color="#3a4660",
                                fill_opacity=1, stroke_width=0).move_to([X - 2.35, 2.42, 0])
        led = Rectangle(width=0.9, height=0.07, fill_color="#8090a8", fill_opacity=1,
                        stroke_width=0).next_to(tete, DOWN, buff=0)
        capteur = Dot([X - 2.85, 2.62, 0], radius=0.06, color=HL)
        pir = Arc(radius=0.13, start_angle=PI / 2, angle=PI, fill_color=WHITE, fill_opacity=1,
                  stroke_width=0).move_to([X - 0.1, 0.75, 0])          # sur le mât, comme dans le film en 3D
        panneau = Rectangle(width=1.8, height=0.12, fill_color="#1b2f55", fill_opacity=1,
                            stroke_color=LUMIERE, stroke_width=2).rotate(0.32).move_to([X + 0.55, 2.75, 0])
        support = Line([X, 2.3, 0], [X + 0.4, 2.7, 0], color="#c9d3e6", stroke_width=5)
        coffret = RoundedRectangle(corner_radius=0.06, width=0.62, height=0.82, fill_color="#e4eaf5",
                                   fill_opacity=1, stroke_width=0).move_to([X + 0.42, -0.9, 0])
        cable = Line([X + 0.1, 2.1, 0], [X + 0.1, -0.5, 0], color="#2a3550", stroke_width=3)
        lampe = VGroup(sol, socle, cable, mat, bras, support, panneau, tete, led, capteur, pir, coffret)
        jauge_fond = Rectangle(width=0.36, height=0.12, stroke_color=BG, stroke_width=1.5,
                               fill_opacity=0).move_to(coffret.get_center() + DOWN * 0.22)
        jauge = Rectangle(width=0.01, height=0.1, fill_color=ENERGIE, fill_opacity=1,
                          stroke_width=0).move_to(jauge_fond).align_to(jauge_fond, LEFT).shift(RIGHT * 0.01)
        self.add(lampe, jauge_fond, jauge)

        # ── 1. le jour : la lumière va du soleil au panneau (flux continu : vitesse linéaire) ──
        soleil = Circle(radius=0.55, fill_color=LUMIERE, fill_opacity=1, stroke_width=0).move_to([-4.3, 2.75, 0])
        self.add(soleil)
        cible = panneau.get_center()
        rayons = VGroup(*[DashedLine(soleil.get_center() + d, cible + d * 0.4, dash_length=0.12,
                                     color=LUMIERE, stroke_width=3)
                          for d in (UP * 0.18, ORIGIN, DOWN * 0.18)])
        l1 = legende("Le panneau capte la lumière")
        self.add(l1)
        self.play(LaggedStart(*[Create(r) for r in rayons], lag_ratio=0.25), run_time=2.08, rate_func=linear)
        jauge_pleine = jauge.copy().stretch_to_fit_width(0.32).align_to(jauge_fond, LEFT).shift(RIGHT * 0.02)
        self.play(Transform(jauge, jauge_pleine), run_time=3.12, rate_func=rate_functions.ease_out_expo)
        self.wait(1.56)                                            # 5,2 s

        # ── 2. la nuit tombe : tout le fond change d'un coup, le soleil sort poussé vers le bas ──
        self.remove(l1)
        nuit = Rectangle(width=config.frame_width + 1, height=config.frame_height + 1, fill_color=BG,
                         fill_opacity=0, stroke_width=0)
        self.add_foreground_mobjects()
        self.bring_to_back(nuit)
        self.play(nuit.animate.set_fill(opacity=1), soleil.animate.shift(DOWN * 5),
                  FadeOut(rayons, run_time=0.52), run_time=1.3, rate_func=rate_functions.ease_in_out_sine)
        self.remove(soleil)
        cone = Polygon(led.get_corner(DL), led.get_corner(DR), [X - 1.1, -2.6, 0], [X - 3.6, -2.6, 0],
                       fill_color="#fff1b8", fill_opacity=0, stroke_width=0)
        self.bring_to_back(cone); self.bring_to_back(nuit)
        l2 = legende("La nuit : la LED éclaire faiblement")
        self.add(l2)
        self.play(cone.animate.set_fill(opacity=0.12), led.animate.set_fill(LUMIERE, 0.55),
                  run_time=1.56, rate_func=rate_functions.ease_out_expo)
        self.wait(4.94)                                            # 11,2 s

        # ── 3. quelqu'un passe : le détecteur réagit, la LED passe à pleine puissance ──
        self.remove(l2)
        tete_p = Circle(radius=0.2, fill_color="#d5dbe8", fill_opacity=1, stroke_width=0)
        corps = RoundedRectangle(corner_radius=0.15, width=0.42, height=1.15, fill_color="#d5dbe8",
                                 fill_opacity=1, stroke_width=0)
        passant = VGroup(tete_p, corps.next_to(tete_p, DOWN, buff=0.06)).move_to([5.6, -1.75, 0])
        self.bring_to_back(passant); self.bring_to_back(cone); self.bring_to_back(nuit)
        l3 = legende("Un passant : pleine lumière")
        self.add(l3)
        self.play(passant.animate.move_to([X - 2.4, -1.75, 0]), run_time=2.86, rate_func=rate_functions.ease_out_cubic)
        ondes = VGroup(*[Arc(radius=r, start_angle=-PI * 0.75, angle=-PI * 0.5 + PI, color=HL, stroke_width=3)
                         .move_arc_center_to(pir.get_center()) for r in (0.35, 0.6, 0.85)])
        self.play(LaggedStart(*[Create(o) for o in ondes], lag_ratio=0.3), run_time=1.04, rate_func=linear)
        self.play(cone.animate.set_fill(opacity=0.38), led.animate.set_fill(LUMIERE, 1),
                  FadeOut(ondes), run_time=1.17, rate_func=rate_functions.ease_out_expo)
        self.wait(2.08)                                            # 15,7 s

        # ── 4. dans le coffret : quatre pièces, numérotées comme la légende de la page ──
        self.remove(l3)
        loupe = Circle(radius=1.55, fill_color="#0d2347", fill_opacity=1, stroke_color=SUB,
                       stroke_width=3).move_to([3.6, 0.2, 0])
        lien = Line(coffret.get_right(), loupe.point_at_angle(PI * 1.12), color=SUB, stroke_width=2)

        def piece(nom, couleur, w, h, pos):
            return RoundedRectangle(corner_radius=0.06, width=w, height=h, fill_color=couleur, fill_opacity=1,
                                    stroke_width=0).move_to(loupe.get_center() + pos)
        batterie = piece("batterie", "#ff7b88", 1.1, 0.5, DOWN * 0.7 + LEFT * 0.45)
        regulateur = piece("régulateur", "#5b8def", 0.5, 0.62, DOWN * 0.66 + RIGHT * 0.62)
        carte = piece("carte", "#2e8b57", 1.0, 0.6, UP * 0.42 + LEFT * 0.25)
        inter = piece("interrupteur", HL, 0.36, 0.36, UP * 0.78 + RIGHT * 0.75)
        fils = VGroup(Line(batterie.get_top(), carte.get_bottom(), color=ENERGIE, stroke_width=3),
                      Line(regulateur.get_top(), inter.get_bottom(), color=ENERGIE, stroke_width=3))
        dedans = VGroup(fils, batterie, regulateur, carte, inter)
        l4 = legende("Dans le coffret, quatre pièces")
        self.add(l4)
        self.play(Create(lien), GrowFromPoint(loupe, coffret.get_center()), run_time=1.17,
                  rate_func=rate_functions.ease_out_expo)
        self.play(LaggedStart(*[FadeIn(p, scale=0.9) for p in dedans], lag_ratio=0.2), run_time=1.56,
                  rate_func=rate_functions.ease_out_expo)
        pp = [(8, batterie), (9, regulateur), (10, carte), (11, inter)]
        for n, p in pp:
            self.play(FadeIn(pastille(n, p.get_corner(UL) + LEFT * 0.05 + UP * 0.05), scale=0.8),
                      run_time=0.65, rate_func=rate_functions.ease_out_expo)
            self.wait(0.72)                                       # une pièce à la fois, au rythme de la voix
        self.wait(0.78)                                            # ≈ 21,5 s

        # ── 5. l'image complète : toutes les pastilles, puis immobile 1,5 s (n°176) ──
        self.remove(l4)
        reperes = [(1, panneau.get_center() + UP * 0.6), (2, tete.get_left() + LEFT * 0.45),
                   (3, capteur.get_center() + UP * 0.5), (4, bras.point_from_proportion(0.45) + UP * 0.5),
                   (5, pir.get_center() + LEFT * 0.55), (6, mat.point_from_proportion(0.75) + RIGHT * 0.55),
                   (7, coffret.get_right() + RIGHT * 0.5 + DOWN * 0.4), (12, cable.point_from_proportion(0.88) + LEFT * 0.55),
                   (13, socle.get_right() + RIGHT * 0.55)]
        self.play(LaggedStart(*[FadeIn(pastille(n, p), scale=0.8) for n, p in reperes], lag_ratio=0.08),
                  run_time=1.3, rate_func=rate_functions.ease_out_expo)
        self.wait(1.5)
