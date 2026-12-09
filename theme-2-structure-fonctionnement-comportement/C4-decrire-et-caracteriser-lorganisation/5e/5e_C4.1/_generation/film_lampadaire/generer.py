# -*- coding: utf-8 -*-
"""generer.py — le lampadaire solaire du parking, en 3D, du jour à la nuit (5e_C4.1, activité 1).

Construit de zéro, dans Blender (≥ 5.0, Cycles sur la carte graphique), le lampadaire tel que le décrit la figure
« Le lampadaire, pièce par pièce » (lampadaire_en_pieces.html) : son socle de béton, son mât, son coffret, son
détecteur de mouvement, son bras, sa tête à LED et son capteur de luminosité, son panneau solaire, son câble. Aucun
fichier .blend, aucun modèle, aucune texture venus d'ailleurs (règle d'or n°1) : tout est écrit ici, avec l'outillage
commun `_ressources-communes/blender-atelier/`.

Le film (8 s), comme le raconte la situation de la séquence, filmé en cinq temps (`cinq_temps`, 09/12/2026) : le jour, le soleil éclaire le panneau ; il se couche ;
la nuit tombe, la LED s'allume en veille (faiblement) ; quelqu'un passe dans l'allée, la LED passe à pleine
puissance ; le coffret s'ouvre. Deux vues, par deux caméras :
  · `large` : le lampadaire entier, au bord du parking ;
  · `loupe` : le coffret ouvert, de près (les pièces 8 à 11 de la figure).
`habiller.py` les assemble avec les pastilles numérotées (les numéros de la figure) ; `assembler.sh` encode.

    blender -b --factory-startup -P generer.py -- --sortie rendus [--essai] [--sans-film] [--echantillons N]

Ce que le modèle simplifie (écrit sous le film, dans la page) : le soleil et ses rayons sont dessinés ; une journée
passe en quelques secondes ; le passant est une silhouette ; les pièces du coffret sont rangées pour qu'on les voie.
"""
import importlib
import json
import math
import os
import sys

import bpy
from mathutils import Vector

ICI = os.path.dirname(os.path.abspath(__file__))
for _d in (ICI, os.path.normpath(os.path.join(ICI, *([".."] * 6), "_ressources-communes", "blender-atelier"))):
    if os.path.exists(os.path.join(_d, "atelier.py")) and _d not in sys.path:
        sys.path.insert(0, _d)
import atelier as A  # noqa: E402

A = importlib.reload(A)
A.PRE = "lp_"                            # préfixe de tout ce que ce script crée : rien d'autre n'est touché
FIN = 192                                # 8 s à 24 images/s
LOUPE = 480
COUCHER = (40, 80)                       # le soleil se couche
NUIT = 84                                # la LED s'allume en veille
PASSANT = (84, FIN)                      # quelqu'un traverse l'allée
DETECTE = 120                            # le détecteur le repère : pleine puissance
PORTE = (134, 162)                       # le coffret s'ouvre
ECHANTILLONS = 160

hexa, matiere, bsdf, cle, interpoler = A.hexa, A.matiere, A.bsdf, A.cle, A.interpoler
m_boite, m_cyl, m_sphere, m_disque, m_tore = A.m_boite, A.m_cyl, A.m_sphere, A.m_disque, A.m_tore

MAT_X, MAT_Y = 0.0, 0.45                 # le pied du mât, sur le trottoir, au bord du parking
HAUT_MAT = 3.0
ANGLE_BRAS = math.atan2(-0.6, -0.8)      # le bras part vers l'allée, au-dessus du parking


def fini(mat, arrondi=0.004, grain=0.3):
    return A.affiner(mat, arrondi=arrondi, grain=grain, echelle=40.0)


def marque(o, passe):
    o["passe"] = passe
    return o


def doux(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def jour(f):
    """1 en plein jour, 0 la nuit."""
    return 1.0 - doux((f - COUCHER[0]) / (COUCHER[1] - COUCHER[0]))


def m_cone(nom, r1, r2, h, n=48, bouts=True):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=bouts, cap_tris=False, segments=n, radius1=r1, radius2=r2, depth=h)
    return A._maille(nom, bm)


def m_dome(nom, r, n=24):
    """Une demi-sphère pleine, ouverte vers -Z : le dôme du détecteur, le capteur de luminosité."""
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=n // 2, radius=r)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-6], context='VERTS')
    bmesh.ops.holes_fill(bm, edges=bm.edges, sides=0)
    return A._maille(nom, bm)


def matieres():
    m = dict(
        galva=fini(matiere("galva", "#a2abb7", rug=0.4, metal=0.85), 0.003, 0.5),
        acier=fini(matiere("acier", "#c9d0da", rug=0.28, metal=0.9), 0.002, 0.25),
        anthracite=fini(matiere("anthracite", "#3a3f48", rug=0.45, metal=0.5), 0.004, 0.3),
        noir=fini(matiere("noir", "#17191e", rug=0.6), 0.002, 0.3),
        cable=matiere("cable", "#121418", rug=0.55),
        beton=fini(matiere("beton", "#9aa1ab", rug=0.9), 0.01, 0.6),
        trottoir=fini(matiere("trottoir", "#565c67", rug=0.9), 0.008, 0.6),
        bitume=fini(matiere("bitume", "#2b3038", rug=0.88), 0.006, 0.5),
        peinture=matiere("peinture", "#e8ecf2", rug=0.6),
        cadre=fini(matiere("cadre", "#ffb454", rug=0.3, metal=0.6), 0.002, 0.3),
        cellule=matiere("cellule", "#16264a", rug=0.12, metal=0.2),
        grille=matiere("grille", "#5a7bb8", rug=0.4, metal=0.5),
        coffret=fini(matiere("coffret", "#d4dae3", rug=0.45), 0.006, 0.35),
        plaque=fini(matiere("plaque", "#c3cad6", rug=0.55), 0.002, 0.3),
        batterie=fini(matiere("batterie", "#1d2027", rug=0.55), 0.004, 0.3),
        rose=matiere("rose", "#ff7b88", rug=0.4),
        vert_carte=fini(matiere("vert_carte", "#1f6b46", rug=0.42), 0.002, 0.2),
        bleu=fini(matiere("bleu", "#2c4f8f", rug=0.42), 0.002, 0.2),
        relais=fini(matiere("relais", "#3e7be0", rug=0.3), 0.002, 0.2),
        puce=matiere("puce", "#0d0f14", rug=0.35),
        rouge=matiere("rouge", "#d83a3a", rug=0.4),
        jaune=matiere("jaune", "#ffd66b", rug=0.4),
        ecran=matiere("ecran", "#0b2a3a", rug=0.2, emis="#61dafb", force=0.6),
        silhouette=fini(matiere("silhouette", "#aeb8c8", rug=0.6), 0.004, 0.2),
        silhouette_bas=fini(matiere("silhouette_bas", "#5b6a7e", rug=0.7), 0.004, 0.2),
    )
    return m


def emetteur(nom, couleur, teinte="#e9eef5", rug=0.3):
    """Une matière qui peut s'allumer : on anime la force de son émission."""
    mat = matiere(nom, teinte, rug=rug, emis=couleur, force=0.0)
    return mat, bsdf(mat).inputs["Emission Strength"]


def animer(entree, points, chemin="default_value"):
    for f, v in points:
        setattr(entree, chemin, v)
        entree.keyframe_insert(chemin, frame=f)


# ───────────────────────────── le parking, le trottoir
def parking(at, m):
    # le trottoir, où le lampadaire est planté, et le bord du parking (bitume, marquage)
    at.objet("trottoir", m_boite("trottoir", 4.4, 1.0, 0.12, biseau=0.01), (-0.6, MAT_Y + 0.25, 0.06), mat=m["trottoir"])
    at.objet("bordure", m_boite("bordure", 4.4, 0.14, 0.14, biseau=0.015), (-0.6, MAT_Y - 0.32, 0.07), mat=m["beton"])
    at.objet("bitume", m_boite("bitume", 4.4, 2.1, 0.06, biseau=0.01), (-0.6, MAT_Y - 1.44, -0.01), mat=m["bitume"])
    for x in (-2.35, 0.9):                                     # deux lignes blanches de place de parking
        at.objet("ligne", m_boite("ligne", 0.09, 1.6, 0.004, biseau=0.0), (x, MAT_Y - 1.4, 0.021), mat=m["peinture"])


# ───────────────────────────── le lampadaire
def lampadaire(at, m):
    x0, y0, zt = MAT_X, MAT_Y, 0.12                            # zt : le dessus du trottoir
    # 13 · le socle de béton, sa platine et ses tiges d'ancrage
    at.objet("socle", m_boite("socle", 0.5, 0.5, 0.16, biseau=0.012), (x0, y0, zt + 0.02), mat=m["beton"])
    at.objet("platine", m_boite("platine", 0.27, 0.27, 0.014, biseau=0.003), (x0, y0, zt + 0.107), mat=m["galva"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            at.objet("ecrou", m_cyl("ecrou", 0.014, 0.024, 6), (x0 + sx * 0.1, y0 + sy * 0.1, zt + 0.124), mat=m["acier"])
            at.objet("tige", m_cyl("tige", 0.007, 0.05, 12), (x0 + sx * 0.1, y0 + sy * 0.1, zt + 0.14), mat=m["acier"])
    at.reperes["socle"] = (None, (x0 + 0.1, y0 - 0.25, zt + 0.07))     # la face avant du bloc, au-dessus du trottoir
    # 6 · le mât, un peu conique, vissé sur sa platine
    z0 = zt + 0.114
    at.objet("mat_pied", m_cyl("mat_pied", 0.068, 0.1, 48), (x0, y0, z0 + 0.05), mat=m["galva"])
    at.objet("mat", m_cone("mat", 0.055, 0.042, HAUT_MAT - z0, 48), (x0, y0, (HAUT_MAT + z0) / 2), mat=m["galva"])
    at.objet("mat_chapeau", m_cyl("mat_chapeau", 0.048, 0.03, 48), (x0, y0, HAUT_MAT + 0.015), mat=m["anthracite"])
    at.reperes["mat"] = (None, (x0 + 0.045, y0 - 0.02, 2.35))

    # 7 · le coffret, à hauteur d'homme, tourné vers le parking ; sa porte s'ouvre
    zc, Lc, Pc, Hc, e = 0.98, 0.32, 0.16, 0.46, 0.012
    R = 0.052
    yc = y0 - (R + 0.03 + Pc / 2)
    for nom, d, loc in (("fond", (Lc, e, Hc), (x0, yc + Pc / 2, zc)), ("gauche", (e, Pc, Hc), (x0 - Lc / 2, yc, zc)),
                        ("droite", (e, Pc, Hc), (x0 + Lc / 2, yc, zc)), ("haut", (Lc + e, Pc + e, e), (x0, yc, zc + Hc / 2)),
                        ("bas", (Lc + e, Pc + e, e), (x0, yc, zc - Hc / 2))):
        at.objet("coffret_" + nom, m_boite("coffret_" + nom, *d, biseau=0.005), loc, mat=m["coffret"])
    at.objet("coffret_toit", m_boite("coffret_toit", Lc + 0.04, Pc + 0.03, 0.012, biseau=0.004), (x0, yc - 0.01, zc + Hc / 2 + 0.012),
             mat=m["coffret"])
    for z in (zc - 0.14, zc + 0.14):                           # deux colliers qui tiennent le coffret au mât
        at.objet("coffret_collier", m_tore("coffret_collier", R + 0.006, 0.006, 32, 8), (x0, y0, z), mat=m["acier"])
        A.tige(at, "coffret_patte", (x0, y0 - R, z), (x0, yc + Pc / 2, z), 0.01, m["acier"], n=10)
    at.objet("presse_haut", m_cyl("presse_haut", 0.012, 0.025, 6), (x0 + 0.1, yc + 0.04, zc + Hc / 2 + 0.03), mat=m["noir"])
    charniere = at.objet("charniere", None, (x0 - Lc / 2 - 0.004, yc - Pc / 2 - e / 2, zc))
    at.objet("porte", m_boite("porte", Lc + 0.008, e, Hc + 0.008, biseau=0.005), (Lc / 2 + 0.004, 0, 0), mat=m["coffret"],
             parent=charniere)
    at.objet("porte_serrure", m_cyl("porte_serrure", 0.012, 0.012, 24), (Lc - 0.03, -e / 2 - 0.004, 0), rot=(math.pi / 2, 0, 0),
             mat=m["acier"], parent=charniere)
    for i in range(3):                                         # des ouïes d'aération
        at.objet("ouie%d" % i, m_boite("ouie", 0.12, 0.004, 0.008, biseau=0.001), (Lc / 2, -e / 2 - 0.002, -0.16 + i * 0.022),
                 mat=m["plaque"], parent=charniere)
    for z in (-0.15, 0.15):
        at.objet("gond", m_cyl("gond", 0.008, 0.05, 16), (0, 0, z), mat=m["acier"], parent=charniere)
    for f, a in ((1, 0.0), (PORTE[0], 0.0), (PORTE[1], math.radians(-158))):
        cle(charniere, "rotation_euler", f, (0, 0, a))
    for fc in A.courbes(charniere):
        for k in fc.keyframe_points:
            k.interpolation, k.easing = 'SINE', 'EASE_IN_OUT'
    at.reperes["coffret"] = (None, (x0 + Lc / 2 + 0.006, yc, zc - 0.12))
    at.reperes["zone"] = (None, (x0, yc - Pc / 2, zc))

    # dans le coffret : 8 · batterie, 9 · régulateur de charge, 10 · carte programmable, 11 · interrupteur commandé
    yp = yc + Pc / 2 - e / 2 - 0.004
    at.objet("plaque", m_boite("plaque", Lc - 0.04, 0.006, Hc - 0.04, biseau=0.002), (x0, yp, zc), mat=m["plaque"])
    yf = yp - 0.003

    def piece(nom, d, x, z, mat, cle_repere=None):
        o = at.objet(nom, m_boite(nom, d[0], d[1], d[2], biseau=min(d) * 0.15), (x0 + x, yf - d[1] / 2, z), mat=mat)
        if cle_repere:
            at.reperes[cle_repere] = (None, (x0 + x, yf - d[1], z))
        return o

    piece("batterie", (0.17, 0.075, 0.11), -0.055, zc - 0.145, m["batterie"], "batterie")
    at.objet("batterie_etiquette", m_boite("batterie_etiquette", 0.13, 0.002, 0.035, biseau=0), (x0 - 0.055, yf - 0.0765, zc - 0.14),
             mat=m["rose"])
    for x, mat in ((-0.115, "rouge"), (0.005, "noir")):
        at.objet("borne", m_cyl("borne", 0.008, 0.014, 16), (x0 + x, yf - 0.035, zc - 0.083), mat=m[mat])
    piece("regulateur", (0.08, 0.035, 0.11), 0.095, zc - 0.145, m["bleu"], "regulateur")
    at.objet("regulateur_ecran", m_boite("regulateur_ecran", 0.05, 0.002, 0.025, biseau=0), (x0 + 0.095, yf - 0.0365, zc - 0.12),
             mat=m["ecran"])
    piece("carte", (0.15, 0.008, 0.1), -0.04, zc + 0.05, m["vert_carte"], "carte")
    for i, (dx, dz, w) in enumerate(((-0.035, 0.012, 0.032), (0.02, 0.018, 0.02), (0.035, -0.022, 0.016), (-0.03, -0.028, 0.012))):
        at.objet("carte_puce%d" % i, m_boite("carte_puce", w, 0.004, w, biseau=0.0008), (x0 - 0.04 + dx, yf - 0.01, zc + 0.05 + dz),
                 mat=m["puce"])
    m_led_carte, f_led_carte = emetteur("carte_led", "#81fba1", "#81fba1", 0.2)
    at.objet("carte_led", m_sphere("carte_led", 0.0045, 12, 6), (x0 + 0.02, yf - 0.011, zc + 0.085), mat=m_led_carte)
    animer(f_led_carte, [(f, 5.0 if (f // 8) % 2 == 0 else 0.4) for f in range(1, FIN + 1)])
    piece("interrupteur", (0.075, 0.008, 0.06), 0.09, zc + 0.155, m["vert_carte"], "interrupteur")
    at.objet("relais", m_boite("relais", 0.04, 0.03, 0.032, biseau=0.003), (x0 + 0.085, yf - 0.023, zc + 0.155), mat=m["relais"])
    m_led_relais, f_led_relais = emetteur("relais_led", "#ff7b88", "#ff7b88", 0.2)
    at.objet("relais_led", m_sphere("relais_led", 0.004, 12, 6), (x0 + 0.115, yf - 0.011, zc + 0.175), mat=m_led_relais)
    animer(f_led_relais, [(1, 0.0), (NUIT - 1, 0.0), (NUIT, 5.0)])
    for i, pts in enumerate((                                  # quelques fils, pour faire vrai
            [(x0 - 0.115, yf - 0.035, zc - 0.083), (x0 - 0.13, yf - 0.02, zc - 0.05), (x0 - 0.1, yf - 0.015, zc + 0.0)],
            [(x0 + 0.005, yf - 0.035, zc - 0.083), (x0 + 0.05, yf - 0.02, zc - 0.075), (x0 + 0.09, yf - 0.02, zc - 0.09)],
            [(x0 + 0.03, yf - 0.012, zc + 0.08), (x0 + 0.06, yf - 0.02, zc + 0.12), (x0 + 0.075, yf - 0.012, zc + 0.14)],
            [(x0 + 0.11, yf - 0.012, zc + 0.18), (x0 + 0.12, yf - 0.02, zc + 0.205), (x0 + 0.1, yc + 0.04, zc + Hc / 2 + 0.01)])):
        A.tuyau(at, "fil%d" % i, pts, 0.0028, m["rouge"] if i == 0 else (m["jaune"] if i == 2 else m["cable"]))

    # 5 · le détecteur de mouvement, sur le mât, tourné vers l'allée
    zd = 1.95
    at.objet("pir_collier", m_tore("pir_collier", R - 0.004 + 0.006, 0.006, 32, 8), (x0, y0, zd), mat=m["acier"])
    A.tige(at, "pir_patte", (x0, y0 - R + 0.004, zd), (x0, y0 - R - 0.05, zd - 0.01), 0.008, m["acier"], n=10)
    at.objet("pir_boitier", m_boite("pir_boitier", 0.07, 0.05, 0.07, biseau=0.012), (x0, y0 - R - 0.07, zd - 0.02),
             mat=m["coffret"])
    m_pir, f_pir = emetteur("pir_dome", "#c68ef2", "#efe8fb", 0.18)
    dome = at.objet("pir_dome", m_dome("pir_dome", 0.03), (x0, y0 - R - 0.095, zd - 0.025), rot=(math.radians(100), 0, 0),
                    mat=m_pir)
    bsdf(m_pir).inputs["Transmission Weight"].default_value = 0.4
    animer(f_pir, [(1, 0.0), (DETECTE - 2, 0.0), (DETECTE + 2, 7.0), (DETECTE + 30, 1.2), (FIN, 1.2)])
    at.reperes["pir"] = (None, (x0, y0 - R - 0.11, zd - 0.025))

    # 4 · le bras, 2 · la tête à LED, 3 · le capteur de luminosité : dans le repère du bras, qui part vers l'allée
    zb = HAUT_MAT - 0.12
    at.objet("bras_collier", m_cyl("bras_collier", 0.056, 0.09, 40), (x0, y0, zb), mat=m["galva"])
    pivot = at.objet("bras_pivot", None, (x0, y0, zb), rot=(0, 0, ANGLE_BRAS))
    lb = 0.78
    A.tige(at, "bras", (0.04, 0, 0), (lb, 0, 0.06), 0.026, m["galva"], n=24, parent=pivot)
    A.tige(at, "bras_jambe", (0.04, 0, -0.18), (0.42, 0, 0.03), 0.012, m["galva"], n=12, parent=pivot)
    tete = at.objet("tete", None, (lb + 0.24, 0, 0.05), parent=pivot)
    at.objet("tete_corps", m_boite("tete_corps", 0.5, 0.26, 0.06, biseau=0.02), (0, 0, 0), mat=m["anthracite"], parent=tete)
    for i in range(7):                                         # le dissipateur : des ailettes sur le dessus
        at.objet("ailette%d" % i, m_boite("ailette", 0.4, 0.006, 0.028, biseau=0.002), (0, -0.09 + i * 0.03, 0.044),
                 mat=m["anthracite"], parent=tete)
    at.objet("tete_manchon", m_cyl("tete_manchon", 0.034, 0.12, 24), (-0.27, 0, 0.0), rot=(0, math.pi / 2, 0),
             mat=m["anthracite"], parent=tete)
    m_led, f_led = emetteur("led", "#fff0c8", "#f4f1e6", 0.25)
    at.objet("led_vitre", m_boite("led_vitre", 0.44, 0.2, 0.008, biseau=0.002), (0, 0, -0.032), mat=m_led, parent=tete)
    for i in range(3):                                         # les rangées de LED, sous la vitre
        for j in range(8):
            at.objet("led%d_%d" % (i, j), m_cyl("led", 0.009, 0.004, 12), (-0.175 + j * 0.05, -0.06 + i * 0.06, -0.037),
                     mat=m_led, parent=tete)
    veille, plein = 0.5, 14.0
    animer(f_led, [(1, 0.0), (NUIT - 6, 0.0), (NUIT + 6, veille), (DETECTE + 1, veille), (DETECTE + 8, plein), (FIN, plein)])
    spot = bpy.data.lights.new(A.PRE + "led_spot", 'SPOT')
    spot.color, spot.spot_size, spot.spot_blend, spot.shadow_soft_size = hexa("#ffe6b8")[:3], math.radians(128), 0.55, 0.18
    at.objet("led_spot", spot, (0, 0, -0.06), parent=tete)
    animer(spot, [(1, 0.0), (NUIT - 6, 0.0), (NUIT + 6, 140.0), (DETECTE + 1, 140.0), (DETECTE + 8, 2400.0), (FIN, 2400.0)], "energy")
    m_lum, f_lum = emetteur("luminosite", "#61dafb", "#61dafb", 0.25)
    at.objet("luminosite_pied", m_cyl("luminosite_pied", 0.024, 0.016, 24), (0.17, 0.07, 0.068), mat=m["noir"], parent=tete)
    at.objet("luminosite", m_dome("luminosite", 0.022), (0.17, 0.07, 0.076), mat=m_lum, parent=tete)
    animer(f_lum, [(1, 0.0), (COUCHER[1] - 18, 0.0), (COUCHER[1] - 10, 6.0), (NUIT + 8, 6.0), (NUIT + 22, 1.0), (FIN, 1.0)])
    at.reperes["bras"] = (pivot, (0.45, 0, 0.05))
    at.reperes["tete"] = (tete, (0.25, -0.13, 0.0))
    at.reperes["luminosite"] = (tete, (0.17, 0.07, 0.1))

    # 1 · le panneau solaire, au sommet, incliné vers le soleil
    zp = HAUT_MAT + 0.16
    A.tige(at, "panneau_tige", (x0, y0, HAUT_MAT + 0.03), (x0, y0, zp - 0.03), 0.02, m["galva"], n=16)
    panneau = at.objet("panneau", None, (x0, y0, zp), rot=(math.radians(14), math.radians(-22), 0))
    at.objet("panneau_berceau", m_boite("panneau_berceau", 0.2, 0.08, 0.03, biseau=0.004), (0, 0, -0.03), mat=m["galva"],
             parent=panneau)
    at.objet("panneau_cadre", m_boite("panneau_cadre", 0.7, 0.48, 0.035, biseau=0.004), (0, 0, 0), mat=m["cadre"], parent=panneau)
    at.objet("panneau_verre", m_boite("panneau_verre", 0.67, 0.45, 0.006, biseau=0.001), (0, 0, 0.016), mat=m["cellule"],
             parent=panneau)
    for i in range(1, 7):
        at.objet("panneau_lx%d" % i, m_boite("panneau_lx", 0.003, 0.45, 0.002, biseau=0), (-0.335 + i * 0.0957, 0, 0.0195),
                 mat=m["grille"], parent=panneau)
    for j in range(1, 4):
        at.objet("panneau_ly%d" % j, m_boite("panneau_ly", 0.67, 0.003, 0.002, biseau=0), (0, -0.225 + j * 0.1125, 0.0195),
                 mat=m["grille"], parent=panneau)
    at.reperes["panneau"] = (panneau, (0.33, -0.2, 0.02))

    # 12 · le câble : du coffret, il monte le long du mât jusqu'au bras, puis à la tête
    ca, sa = math.cos(ANGLE_BRAS), math.sin(ANGLE_BRAS)

    def dans_bras(u, z):
        return (x0 + ca * u, y0 + sa * u, zb + z)
    A.tuyau(at, "cable", [(x0 + 0.1, yc + 0.04, zc + Hc / 2 + 0.04), (x0 + 0.07, y0 - 0.02, zc + Hc / 2 + 0.15),
                          (x0 + 0.05, y0 - 0.025, 1.6), (x0 + 0.047, y0 - 0.022, zd - 0.12), (x0 + 0.045, y0 + 0.02, zd + 0.1),
                          (x0 + 0.043, y0 + 0.02, zb - 0.25), dans_bras(0.09, -0.06), dans_bras(0.5, 0.012),
                          dans_bras(lb - 0.02, 0.035)], 0.0065, m["cable"])
    for z in (1.4, 2.4):                                       # deux colliers de câble
        at.objet("collier_cable", m_tore("collier_cable", 0.05, 0.004, 32, 6), (x0, y0, z), mat=m["noir"])
    at.reperes["cable"] = (None, (x0 + 0.055, y0 - 0.03, 1.55))
    return m


# ───────────────────────────── le soleil (dessiné), le ciel qui s'assombrit, le passant
def dessin(nom, couleur, force=1.6):
    return matiere(nom, "#000000", rug=1.0, emis=couleur, force=force, mode='BLENDED')


def fondre(mat, points):
    a = bsdf(mat).inputs["Alpha"]
    for f, v in points:
        a.default_value = v
        a.keyframe_insert("default_value", frame=f)


def soleil(at, panneau):
    """Le soleil, dessiné en haut à gauche, et des traits de lumière qui vont vers le panneau ; il se couche."""
    depart, fin_course = Vector((-2.9, 2.6, 4.25)), Vector((-4.4, 2.6, 2.9))
    m_disque_sol = dessin("soleil", "#ffd66b", 3.0)
    fondre(m_disque_sol, [(1, 1.0), (COUCHER[0], 1.0), (COUCHER[1], 0.0)])
    disque = marque(at.objet("soleil", m_sphere("soleil", 0.28, 32, 16), tuple(depart), mat=m_disque_sol, ombre=False), "large")
    disque.visible_shadow = False
    for f in (1, COUCHER[0], COUCHER[1]):
        cle(disque, "location", f, tuple(depart.lerp(fin_course, doux((f - COUCHER[0]) / (COUCHER[1] - COUCHER[0])))))
    m_rayon = dessin("rayon", "#ffd66b", 2.2)
    fondre(m_rayon, [(1, 0.7), (COUCHER[0], 0.7), (COUCHER[0] + 22, 0.0)])
    cible = Vector(panneau)
    for i in range(7):                                         # des traits qui filent du soleil vers le panneau
        decal = Vector(((i - 3) * 0.07, 0.0, (i % 3 - 1) * 0.09))
        a, b = depart + decal, cible + decal * 0.4
        axe = (b - a).normalized()
        trait = marque(at.objet("rayon%d" % i, m_cyl("rayon", 0.006, 0.34, 8), tuple(a), mat=m_rayon, ombre=False), "large")
        trait.rotation_euler = axe.to_track_quat('Z', 'Y').to_euler()
        trait.visible_shadow = False
        longueur = (b - a).length
        for f in range(1, COUCHER[0] + 24):
            t = ((f * 0.045 + i * 0.37) % 1.0)
            cle(trait, "location", f, tuple(a + axe * (0.2 + t * (longueur - 0.6))))
        interpoler(trait, 'LINEAR')
    lampe = bpy.data.lights.new(A.PRE + "soleil_lampe", 'SUN')
    lampe.color, lampe.angle = hexa("#fff1d6")[:3], math.radians(1.5)
    o = at.objet("soleil_lampe", lampe, (0, 0, 5))
    o.rotation_euler = (cible - depart).to_track_quat('-Z', 'Y').to_euler()
    animer(lampe, [(f, 6.0 * jour(f)) for f in (1, COUCHER[0], (COUCHER[0] + COUCHER[1]) // 2, COUCHER[1])], "energy")


def ciel(at):
    """Le monde éclaire la scène sans être vu : fort le jour, faible la nuit."""
    fond = next(n for n in at.sc.world.node_tree.nodes if n.bl_idname == "ShaderNodeBackground")
    force = fond.inputs["Strength"]
    haut = force.default_value
    animer(force, [(1, haut), (COUCHER[0], haut), (COUCHER[1], haut * 0.22), (FIN, haut * 0.22)])


def crepuscule(at):
    """Le fond du film : un ciel bleu le jour, qui passe au bleu nuit de la page quand le soleil se couche. La dernière
    image (l'affiche) garde le fond de la page."""
    ng = at.sc.compositing_node_group
    rgb = next(n for n in ng.nodes if n.bl_idname == "CompositorNodeRGB")
    for f, c in ((1, "#3f7cc8"), (COUCHER[0], "#3f7cc8"), ((COUCHER[0] + COUCHER[1]) // 2, "#2d2f66"), (COUCHER[1] + 4, A.FOND["sombre"])):
        rgb.outputs[0].default_value = hexa(c)
        rgb.outputs[0].keyframe_insert("default_value", frame=f)


def passant(at, m):
    """Une silhouette qui longe le trottoir, de droite à gauche (vue de la caméra), jusque sous la tête à LED."""
    y = MAT_Y - 0.72
    x_debut, x_fin = 3.9, -0.75
    corps = marque(at.objet("passant", None, (x_debut, y, 0.02)), "large")
    corps.rotation_euler = (0, 0, math.pi + math.radians(10))
    at.objet("passant_torse", m_cyl("passant_torse", 0.15, 0.56, 32), (0, 0, 1.22), mat=m["silhouette"], parent=corps)
    at.objet("passant_epaules", m_sphere("passant_epaules", 0.15, 24, 12), (0, 0, 1.5), mat=m["silhouette"], parent=corps)
    at.objet("passant_bassin", m_sphere("passant_bassin", 0.145, 24, 12), (0, 0, 0.95), mat=m["silhouette_bas"], parent=corps)
    at.objet("passant_cou", m_cyl("passant_cou", 0.045, 0.1, 16), (0, 0, 1.62), mat=m["silhouette"], parent=corps)
    at.objet("passant_tete", m_sphere("passant_tete", 0.105, 24, 12), (0, 0, 1.74), mat=m["silhouette"], parent=corps)
    membres = []
    for cote in (-1, 1):
        hanche = at.objet("hanche%d" % cote, None, (0, cote * 0.08, 0.92), parent=corps)
        at.objet("jambe%d" % cote, m_cyl("jambe", 0.06, 0.86, 16), (0, 0, -0.43), mat=m["silhouette_bas"], parent=hanche)
        at.objet("pied%d" % cote, m_boite("pied", 0.2, 0.08, 0.06, biseau=0.02), (0.04, 0, -0.86), mat=m["silhouette_bas"], parent=hanche)
        epaule = at.objet("epaule%d" % cote, None, (0, cote * 0.19, 1.47), parent=corps)
        at.objet("bras%d" % cote, m_cyl("bras_passant", 0.042, 0.6, 16), (0, 0, -0.3), mat=m["silhouette"], parent=epaule)
        membres.append((hanche, epaule, cote))
    pas = 26.0                                                 # images par pas
    for f in range(1, FIN + 1):
        t = doux((f - PASSANT[0]) / 6.0) if f >= PASSANT[0] else 0.0
        x = x_debut + (x_fin - x_debut) * max(0.0, (f - PASSANT[0])) / (PASSANT[1] - PASSANT[0])
        phase = 2 * math.pi * max(0, f - PASSANT[0]) / pas
        cle(corps, "location", f, (x, y, 0.02 + 0.012 * abs(math.sin(phase)) * t))
        for hanche, epaule, cote in membres:
            cle(hanche, "rotation_euler", f, (0, cote * math.radians(24) * math.sin(phase) * t, 0))
            cle(epaule, "rotation_euler", f, (0, -cote * math.radians(18) * math.sin(phase) * t, 0))
    for o in [corps] + [h for h, _, _ in membres] + [e for _, e, _ in membres]:
        interpoler(o, 'LINEAR')
    for f, k in ((1, 0.001), (PASSANT[0] - 1, 0.001), (PASSANT[0], 1.0)):   # absent avant d'entrer (il est hors champ)
        cle(corps, "scale", f, (k, k, k))
    interpoler(corps, 'CONSTANT', "scale")
    return corps


# ───────────────────────────── la caméra en cinq temps (skill bible-cinema, 09/12/2026)
def cinq_temps(cam, cible_fin, part_fin=0.04):
    """La caméra de la vue large suit la grammaire d'un film d'explication (skill `bible-cinema`) :
      1. situer — plan d'ensemble du parking, un peu plus large qu'à la fin (images 1 à 24) ;
      2. approcher — travelling avant qui monte vers le panneau et la tête pendant que le soleil se couche (24 à 84) ;
      3. tenir — sur la tête, quand la nuit tombe et que la LED s'allume (84 à 112) ;
      4. revenir — travelling arrière jusqu'à l'image complète (112 à 134), avant la loupe (5,6 s) ;
      5. conclure — l'image complète tenue jusqu'au bout (134 à 192), la même que le film d'avant : les pastilles,
         calculées à la dernière image (`reperes`), restent à leur place (n°176).
    Mouvements en douce-douce (skill motion-design : une caméra démarre et s'arrête doucement) ; aucune rotation
    autour de l'axe de l'objectif ; un seul mouvement à la fois."""
    fin = cam.location.copy().lerp(Vector(cible_fin), part_fin)       # l'image finale du film d'avant
    vise_fin = Vector(cible_fin)
    tete = Vector((MAT_X - 0.45, MAT_Y, HAUT_MAT - 0.05))           # entre la tête à LED et le panneau
    loin = fin + (fin - vise_fin) * 0.12                              # 1. un peu plus large
    pres = fin.lerp(tete, 0.42)                                       # 2. plus près : tête, bras et panneau entiers
    pres.z = tete.z - 0.3
    decal = cam.data.shift_x
    poses = [(1, loin, vise_fin, decal), (24, loin, vise_fin, decal), (84, pres, tete, 0.0),
             (112, pres, tete, 0.0), (134, fin, vise_fin, decal), (FIN, fin, vise_fin, decal)]
    for image, lieu, vise, d in poses:
        cam.location = lieu
        A.viser(cam, vise)
        cam.keyframe_insert("location", frame=image)
        cam.keyframe_insert("rotation_euler", frame=image)
        cam.data.shift_x = d
        cam.data.keyframe_insert("shift_x", frame=image)
    for bloc in (cam, cam.data):
        for fc in A.courbes(bloc):
            for k in fc.keyframe_points:
                k.interpolation = 'SINE'
                k.easing = 'EASE_IN_OUT'
    return cam


# ───────────────────────────── construire, changer de vue, rendre
def construire(fond="sombre", echantillons=ECHANTILLONS):
    at = A.Atelier("lampadaire", fond)
    at.reperes = {}
    at.sc.frame_end = FIN
    m = matieres()
    parking(at, m)
    lampadaire(at, m)
    soleil(at, (MAT_X, MAT_Y, HAUT_MAT + 0.16))
    passant(at, m)
    large = at.camera((3.0, -6.9, 1.45), (-0.45, 0.2, 1.62), 48)
    large.data.shift_x, large.data.shift_y = 0.25, 0.03                                  # le lampadaire à gauche : la loupe viendra à droite
    zc, R, Pc = 0.98, 0.052, 0.16
    yc = MAT_Y - (R + 0.03 + Pc / 2)
    loupe = at.camera((MAT_X + 0.04, yc - 0.86, zc + 0.03), (MAT_X, yc + 0.03, zc), 50)
    marque(at.lumiere("loupe", (MAT_X + 0.5, yc - 1.2, zc + 0.8), 20, taille=0.8, cible=(MAT_X, yc, zc)), "loupe")
    at.cams = {"large": large, "loupe": loupe}
    at.exposition = {"large": 0.0, "loupe": -0.6}
    at.trois_points(cible=(-0.4, 0.3, 1.5), k=0.7)
    A.soigner(at, echantillons, force=1.3 if fond == "sombre" else 1.0)
    ciel(at)
    if fond == "sombre":
        crepuscule(at)
    at.sc.render.use_motion_blur = True
    at.sc.render.motion_blur_shutter = 0.35
    cinq_temps(large, (-0.45, 0.2, 1.62))
    passe(at, "large")
    return at


def passe(at, nom):
    sc = at.sc

    def cache(o):                                              # caché si lui ou un de ses parents est d'une autre vue
        while o is not None:
            if o.get("passe") not in (None, nom):
                return True
            o = o.parent
        return False
    for o in sc.objects:
        o.hide_render = o.hide_viewport = cache(o)
    sc.camera = at.cams[nom]
    sc.view_settings.exposure = at.exposition[nom]
    sc.render.resolution_x, sc.render.resolution_y = (A.LARG, A.HAUT) if nom == "large" else (LOUPE, LOUPE)
    return sc


def reperes(at):
    sc, sortie = at.sc, {}
    for nom in ("large", "loupe"):
        passe(at, nom)
        A.activer(sc, FIN)
        bpy.context.view_layer.update()
        sortie[nom] = {}
        for cle_r, (objet, point) in at.reperes.items():
            monde = objet.matrix_world @ Vector(point) if objet is not None else Vector(point)
            sortie[nom][cle_r] = A.projeter(sc, at.cams[nom], monde)
    passe(at, "large")
    return sortie


def tout(sortie, film=True, essai=False, echantillons=ECHANTILLONS, images=(FIN,)):
    os.makedirs(sortie, exist_ok=True)
    A.menage()
    for fond in ("sombre",) if essai else ("sombre", "clair"):
        at = construire(fond, echantillons)
        if fond == "sombre":
            with open(os.path.join(sortie, "lampadaire_reperes.json"), "w", encoding="utf-8") as f:
                json.dump(reperes(at), f, indent=1, sort_keys=True)
        for vue in ("large", "loupe"):
            passe(at, vue)
            print("écrit :", A.rendre_image(at.sc, os.path.join(sortie, "lampadaire_%s_%s.png" % (vue, fond)), image=FIN), flush=True)
            if essai and vue == "large":
                for i in images:
                    if i != FIN:
                        print("écrit :", A.rendre_image(at.sc, os.path.join(sortie, "lampadaire_large_%03d.png" % i), image=i),
                              flush=True)
            if film and not essai and fond == "sombre":
                print("écrit :", A.rendre_film(at.sc, os.path.join(sortie, "lampadaire_%s_maitre.mp4" % vue)), flush=True)
    A.menage()
    print("fini", flush=True)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    sortie = args[args.index("--sortie") + 1] if "--sortie" in args else os.path.join(ICI, "rendus")
    n = int(args[args.index("--echantillons") + 1]) if "--echantillons" in args else ECHANTILLONS
    images = tuple(int(x) for x in args[args.index("--images") + 1].split(",")) if "--images" in args else (FIN,)
    tout(os.path.abspath(sortie), film="--sans-film" not in args, essai="--essai" in args, echantillons=n, images=images)
