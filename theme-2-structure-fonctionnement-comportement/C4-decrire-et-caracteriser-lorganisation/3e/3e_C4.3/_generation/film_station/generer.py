# -*- coding: utf-8 -*-
"""generer.py — la station d'alerte du collège, en 3D, quand le vent se lève (3e_C4.3, activité 1).

Construit de zéro, dans Blender (≥ 5.0, Cycles sur la carte graphique), la station telle que la décrit la figure
« La station d'alerte, pièce par pièce » (station_en_pieces.html) : son mât vissé sur le toit, ses capteurs, son
panneau, son gyrophare, sa sirène, son antenne, son coffret. Aucun fichier .blend, aucun modèle, aucune texture venus
d'ailleurs (règle d'or n°1) : tout est écrit ici, avec l'outillage commun `_ressources-communes/blender-atelier/`.

Le film (7 s), filmé en cinq temps (`cinq_temps`, 11/12/2026) : le calme ; le vent se lève et la pluie tombe, l'anémomètre accélère, la girouette tourne ; l'alerte :
le gyrophare clignote, la sirène sonne, l'antenne émet ; le coffret s'ouvre. Deux vues, par deux caméras :
  · `large` : la station entière, sur le toit ;
  · `loupe` : le coffret ouvert, de près (les pièces 12 à 18 de la figure).
`habiller.py` les assemble avec les pastilles numérotées (les numéros de la figure) ; `assembler.sh` encode.

    blender -b --factory-startup -P generer.py -- --sortie rendus [--essai] [--sans-film]

Ce que le modèle simplifie (écrit sous le film, dans la page) : le vent, la pluie, le son et les ondes radio sont
dessinés ; le temps est accéléré ; les pièces du coffret sont rangées pour qu'on les voie toutes.
"""
import importlib
import json
import math
import os
import random
import sys

import bpy
from mathutils import Vector

ICI = os.path.dirname(os.path.abspath(__file__))
for _d in (ICI, os.path.normpath(os.path.join(ICI, *([".."] * 6), "_ressources-communes", "blender-atelier"))):
    if os.path.exists(os.path.join(_d, "atelier.py")) and _d not in sys.path:
        sys.path.insert(0, _d)
import atelier as A  # noqa: E402

A = importlib.reload(A)
A.PRE = "st_"                            # préfixe de tout ce que ce script crée : rien d'autre n'est touché
FIN = 168                                # 7 s à 24 images/s
LOUPE = 480
VENT, ALERTE, PORTE = (30, 70), 74, (100, 128)   # le vent monte · l'alerte part · le coffret s'ouvre
ECHANTILLONS = 160

hexa, matiere, aplat, bsdf, cle, interpoler = A.hexa, A.matiere, A.aplat, A.bsdf, A.cle, A.interpoler
m_boite, m_cyl, m_sphere, m_disque, m_tore = A.m_boite, A.m_cyl, A.m_sphere, A.m_disque, A.m_tore


def fini(mat, arrondi=0.004, grain=0.3):
    return A.affiner(mat, arrondi=arrondi, grain=grain, echelle=40.0)


def marque(o, passe):
    o["passe"] = passe
    return o


def doux(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def vent(f):
    """La force du vent, de 0 (calme) à 1 (rafales), image par image."""
    return doux((f - VENT[0]) / (VENT[1] - VENT[0]))


def m_cone(nom, r1, r2, h, n=48, bouts=True):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=bouts, cap_tris=False, segments=n, radius1=r1, radius2=r2, depth=h)
    return A._maille(nom, bm)


def m_coupelle(nom, r, n=24):
    """Une demi-sphère creuse : la coupelle de l'anémomètre, ouverte vers -Y."""
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=n // 2, radius=r)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -1e-6], context='VERTS')
    return A._maille(nom, bm)


def matieres():
    m = dict(
        galva=fini(matiere("galva", "#a2abb7", rug=0.4, metal=0.85), 0.003, 0.5),
        acier=fini(matiere("acier", "#c9d0da", rug=0.28, metal=0.9), 0.002, 0.25),
        noir=fini(matiere("noir", "#17191e", rug=0.6), 0.002, 0.3),
        cable=matiere("cable", "#121418", rug=0.55),
        capteur=fini(matiere("capteur", "#61dafb", rug=0.32), 0.003, 0.2),
        blanc=fini(matiere("blanc", "#e9eef5", rug=0.35), 0.004, 0.3),
        cadre=fini(matiere("cadre", "#ffb454", rug=0.3, metal=0.6), 0.002, 0.3),
        cellule=matiere("cellule", "#16264a", rug=0.12, metal=0.2),
        grille=matiere("grille", "#5a7bb8", rug=0.4, metal=0.5),
        jaune=fini(matiere("jaune", "#ffd66b", rug=0.35), 0.002, 0.2),
        sirene=fini(matiere("sirene", "#ff7b88", rug=0.36, metal=0.3), 0.004, 0.3),
        coffret=fini(matiere("coffret", "#d4dae3", rug=0.45), 0.006, 0.35),
        plaque=fini(matiere("plaque", "#c3cad6", rug=0.55), 0.002, 0.3),
        batterie=fini(matiere("batterie", "#1d2027", rug=0.55), 0.004, 0.3),
        vert=matiere("vert", "#81fba1", rug=0.4),
        violet=fini(matiere("violet", "#6a4fa6", rug=0.42), 0.002, 0.2),
        bleu=fini(matiere("bleu", "#2c4f8f", rug=0.42), 0.002, 0.2),
        puce=matiere("puce", "#0d0f14", rug=0.35),
        rouge=matiere("rouge", "#d83a3a", rug=0.4),
        ecran=matiere("ecran", "#0b2a3a", rug=0.2, emis="#61dafb", force=0.6),
    )
    m["led"] = matiere("led", "#81fba1", rug=0.2, emis="#81fba1", force=4.0)
    return m


def cerclage(at, nom, z, m, r=0.045):
    """Un collier autour du mât, là où un bras est fixé."""
    at.objet(nom, m_cyl(nom, r, 0.07, 48), (0, 0, z), mat=m["galva"])
    for k in range(2):
        a = k * math.pi
        at.objet(nom + "_vis%d" % k, m_cyl(nom + "_vis", 0.008, 0.03, 6), (r * math.cos(a), r * math.sin(a), z),
                 rot=(0, math.pi / 2, a), mat=m["acier"])


# ───────────────────────────── la station
def station(at):
    m = matieres()
    R = 0.03                                                    # le mât : 6 cm de diamètre
    # 11 · le mât, vissé sur le toit par sa platine
    at.objet("platine", m_boite("platine", 0.32, 0.32, 0.012, biseau=0.003), (0, 0, 0.006), mat=m["galva"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            at.objet("boulon", m_cyl("boulon", 0.012, 0.02, 6), (sx * 0.12, sy * 0.12, 0.02), mat=m["acier"])
    for k in range(4):                                          # quatre goussets au pied du mât
        a = k * math.pi / 2
        at.objet("gousset%d" % k, m_boite("gousset", 0.09, 0.006, 0.09, biseau=0.002),
                 ((R + 0.045) * math.cos(a), (R + 0.045) * math.sin(a), 0.055), rot=(0, 0, a), mat=m["galva"])
    at.objet("mat", m_cyl("mat", R, 3.2, 48), (0, 0, 1.61), mat=m["galva"])
    at.objet("mat_bouchon", m_cyl("mat_bouchon", R + 0.004, 0.02, 48), (0, 0, 3.22), mat=m["noir"])
    A.sol(at, 0.0)
    at.reperes["mat"] = (None, (R, -0.005, 0.45))

    # le bras du haut : 1 · anémomètre à gauche, 2 · girouette à droite
    zh = 3.1
    cerclage(at, "collier_haut", zh, m)
    A.tige(at, "bras_haut", (-0.46, 0, zh), (0.46, 0, zh), 0.014, m["galva"], n=20)
    xa, xg = -0.44, 0.44
    for x in (xa, xg):
        A.tige(at, "potelet", (x, 0, zh - 0.02), (x, 0, zh + 0.13), 0.01, m["galva"], n=16)
    anemo = at.objet("anemometre", None, (xa, 0, zh + 0.16))
    at.objet("anemo_moyeu", m_cyl("anemo_moyeu", 0.022, 0.04, 32), (0, 0, 0), mat=m["capteur"], parent=anemo)
    for k in range(3):
        a = k * 2 * math.pi / 3
        A.tige(at, "anemo_bras%d" % k, (0, 0, 0), (0.12 * math.cos(a), 0.12 * math.sin(a), 0), 0.005, m["acier"],
               n=10, parent=anemo)
        at.objet("anemo_coupelle%d" % k, m_coupelle("anemo_coupelle", 0.04), (0.14 * math.cos(a), 0.14 * math.sin(a), 0),
                        rot=(0, 0, a), mat=m["capteur"], parent=anemo)
    angle, vitesse = 0.0, {}
    for f in range(1, FIN + 1):                                 # de 0,6 à 2,2 tours par seconde
        tps = 0.6 + 1.6 * vent(f)
        angle -= 2 * math.pi * tps / 24
        cle(anemo, "rotation_euler", f, (0, 0, angle))
    interpoler(anemo, 'LINEAR')
    at.reperes["anemometre"] = (anemo, (0, 0, 0.0))
    girouette = at.objet("girouette", None, (xg, 0, zh + 0.16))
    at.objet("girouette_pivot", m_cyl("girouette_pivot", 0.016, 0.05, 24), (0, 0, 0), mat=m["capteur"], parent=girouette)
    A.tige(at, "girouette_tige", (-0.2, 0, 0.01), (0.16, 0, 0.01), 0.006, m["acier"], n=10, parent=girouette)
    at.objet("girouette_aileron", m_boite("girouette_aileron", 0.13, 0.004, 0.1, biseau=0.001), (-0.2, 0, 0.04),
             mat=m["capteur"], parent=girouette)
    at.objet("girouette_pointe", m_cone("girouette_pointe", 0.022, 0.0, 0.06), (0.18, 0, 0.01),
             rot=(0, math.pi / 2, 0), mat=m["capteur"], parent=girouette)
    a0, a1 = math.radians(-25), math.radians(155)               # elle se tourne vers le vent, qui vient de la mer
    for f in range(1, FIN + 1):
        t = (f - 36) / 30.0
        if t <= 0:
            a = a0 + math.radians(6) * math.sin(f / 7.0)
        else:
            a = a1 + (a0 - a1) * math.exp(-3.2 * t) * math.cos(5.5 * t)
        cle(girouette, "rotation_euler", f, (0, 0, a))
    interpoler(girouette, 'LINEAR')
    at.reperes["girouette"] = (girouette, (-0.2, 0, 0.04))

    # 6 · le pluviomètre, sur son propre bras
    zp = 2.62
    cerclage(at, "collier_pluvio", zp, m)
    A.tige(at, "bras_pluvio", (0, 0, zp), (-0.4, 0, zp), 0.012, m["galva"], n=16)
    xp = -0.46
    at.objet("pluvio_corps", m_cyl("pluvio_corps", 0.075, 0.24, 48), (xp, 0, zp + 0.06), mat=m["blanc"])
    at.objet("pluvio_bague", m_tore("pluvio_bague", 0.078, 0.008, 48, 10), (xp, 0, zp + 0.18), mat=m["capteur"])
    at.objet("pluvio_entonnoir", m_cone("pluvio_entonnoir", 0.012, 0.07, 0.07, 48, bouts=False), (xp, 0, zp + 0.15),
             mat=m["noir"])
    at.objet("pluvio_pied", m_boite("pluvio_pied", 0.06, 0.05, 0.05, biseau=0.006), (xp + 0.05, 0, zp - 0.02), mat=m["galva"])
    at.reperes["pluviometre"] = (None, (xp, -0.075, zp + 0.06))

    # le grand bras : 5 · panneau solaire à gauche, 4 · gyrophare et 3 · antenne à droite
    zb = 2.0
    cerclage(at, "collier_bras", zb, m)
    A.tige(at, "grand_bras", (-0.62, 0, zb), (0.56, 0, zb), 0.016, m["galva"], n=20)
    panneau = at.objet("panneau", None, (-0.68, -0.04, zb + 0.09), rot=(math.radians(28), 0, 0))
    at.objet("panneau_cadre", m_boite("panneau_cadre", 0.56, 0.38, 0.03, biseau=0.004), (0, 0, 0), mat=m["cadre"],
             parent=panneau)
    at.objet("panneau_verre", m_boite("panneau_verre", 0.53, 0.35, 0.006, biseau=0.001), (0, 0, 0.014),
             mat=m["cellule"], parent=panneau)
    for i in range(1, 6):
        at.objet("panneau_lx%d" % i, m_boite("panneau_lx", 0.003, 0.35, 0.002, biseau=0), (-0.265 + i * 0.0883, 0, 0.0175),
                 mat=m["grille"], parent=panneau)
    for j in range(1, 4):
        at.objet("panneau_ly%d" % j, m_boite("panneau_ly", 0.53, 0.003, 0.002, biseau=0), (0, -0.175 + j * 0.0875, 0.0175),
                 mat=m["grille"], parent=panneau)
    A.tige(at, "panneau_support", (-0.62, 0, zb), (-0.68, -0.02, zb + 0.07), 0.012, m["galva"], n=12)
    at.reperes["panneau"] = (panneau, (0.05, 0.02, 0.02))
    xg2, xant = 0.38, 0.54
    at.objet("gyro_socle", m_cyl("gyro_socle", 0.05, 0.03, 40), (xg2, 0, zb + 0.03), mat=m["noir"])
    m_gyro = matiere("gyro_dome", "#ff7b88", rug=0.15, emis="#ff6b78", force=0.0)
    m_gyro_b = bsdf(m_gyro)
    m_gyro_b.inputs["Transmission Weight"].default_value = 0.6
    at.objet("gyro_dome", m_sphere("gyro_dome", 0.048, 32, 16), (xg2, 0, zb + 0.07), mat=m_gyro)
    at.objet("gyro_cylindre", m_cyl("gyro_cylindre", 0.048, 0.04, 40), (xg2, 0, zb + 0.065), mat=m_gyro)
    lueur = bpy.data.lights.new(A.PRE + "gyro_lueur", 'POINT')
    lueur.color, lueur.shadow_soft_size = hexa("#ff7b88")[:3], 0.03
    at.objet("gyro_lueur", lueur, (xg2, -0.02, zb + 0.08))
    force = m_gyro_b.inputs["Emission Strength"]
    for f in range(1, FIN + 1):                                 # éteint, puis un éclat toutes les demi-secondes
        allume = f >= ALERTE and ((f - ALERTE) % 12) < 6
        force.default_value = 6.0 if allume else 0.0
        force.keyframe_insert("default_value", frame=f)
        lueur.energy = 25.0 if allume else 0.0
        lueur.keyframe_insert("energy", frame=f)
    at.reperes["gyrophare"] = (None, (xg2, -0.048, zb + 0.075))
    at.objet("antenne_pied", m_cyl("antenne_pied", 0.018, 0.05, 24), (xant, 0, zb + 0.035), mat=m["jaune"])
    A.tige(at, "antenne", (xant, 0, zb + 0.06), (xant, 0, zb + 0.84), 0.0055, m["acier"], n=12)
    at.objet("antenne_bout", m_sphere("antenne_bout", 0.012), (xant, 0, zb + 0.845), mat=m["jaune"])
    at.reperes["antenne"] = (None, (xant, 0, zb + 0.55))
    tete_antenne = Vector((xant, 0, zb + 0.82))

    # 7 · la sirène : un pavillon tourné vers le quartier
    zs = 1.58
    cerclage(at, "collier_sirene", zs, m)
    direction = Vector((-0.55, -0.83, 0)).normalized()
    A.tige(at, "sirene_bras", (0, 0, zs), tuple(Vector((0, 0, zs)) + direction * 0.12), 0.012, m["galva"], n=12)
    sirene = at.objet("sirene", None, tuple(Vector((0, 0, zs)) + direction * 0.14))
    sirene.rotation_euler = direction.to_track_quat('Z', 'Y').to_euler()
    at.objet("sirene_moteur", m_cyl("sirene_moteur", 0.045, 0.1, 40), (0, 0, 0.02), mat=m["sirene"], parent=sirene)
    at.objet("sirene_pavillon", m_cone("sirene_pavillon", 0.04, 0.13, 0.2, 48, bouts=False), (0, 0, 0.17),
             mat=m["sirene"], parent=sirene)
    at.objet("sirene_bord", m_tore("sirene_bord", 0.13, 0.006, 48, 8), (0, 0, 0.27), mat=m["sirene"], parent=sirene)
    at.objet("sirene_fond", m_disque("sirene_fond", 0.04, 32), (0, 0, 0.071), mat=m["noir"], parent=sirene)
    bouche = Vector((0, 0, zs)) + direction * (0.14 + 0.27)
    at.reperes["sirene"] = (None, tuple(Vector((0, 0, zs)) + direction * 0.3))

    # 9 · le coffret, fixé au mât à hauteur de main, et sa porte qui s'ouvre ; 10 · la LED d'alimentation
    zc, Lc, Pc, Hc, e = 1.1, 0.36, 0.18, 0.48, 0.012
    yc = -(R + 0.03 + Pc / 2)                                   # devant le mât
    for nom, d, loc in (("fond", (Lc, e, Hc), (0, yc + Pc / 2, zc)), ("gauche", (e, Pc, Hc), (-Lc / 2, yc, zc)),
                        ("droite", (e, Pc, Hc), (Lc / 2, yc, zc)), ("haut", (Lc + e, Pc + e, e), (0, yc, zc + Hc / 2)),
                        ("bas", (Lc + e, Pc + e, e), (0, yc, zc - Hc / 2))):
        at.objet("coffret_" + nom, m_boite("coffret_" + nom, *d, biseau=0.005), loc, mat=m["coffret"])
    for z in (zc - 0.15, zc + 0.15):                            # deux colliers qui tiennent le coffret au mât
        at.objet("coffret_collier", m_tore("coffret_collier", R + 0.006, 0.006, 32, 8), (0, 0, z), mat=m["acier"])
        A.tige(at, "coffret_patte", (0, -R, z), (0, yc + Pc / 2, z), 0.01, m["acier"], n=10)
    for x in (-0.1, 0.1):                                       # deux presse-étoupes sous le coffret
        at.objet("presse_etoupe", m_cyl("presse_etoupe", 0.014, 0.03, 6), (x, yc, zc - Hc / 2 - 0.02), mat=m["noir"])
    at.objet("presse_haut", m_cyl("presse_haut", 0.012, 0.025, 6), (0.1, yc + 0.04, zc + Hc / 2 + 0.017), mat=m["noir"])
    charniere = at.objet("charniere", None, (-Lc / 2 - 0.004, yc - Pc / 2 - e / 2, zc))
    at.objet("porte", m_boite("porte", Lc + 0.008, e, Hc + 0.008, biseau=0.005), (Lc / 2 + 0.004, 0, 0), mat=m["coffret"],
             parent=charniere)
    at.objet("porte_serrure", m_cyl("porte_serrure", 0.012, 0.012, 24), (Lc - 0.03, -e / 2 - 0.004, 0), rot=(math.pi / 2, 0, 0),
             mat=m["acier"], parent=charniere)
    at.objet("porte_led", m_sphere("porte_led", 0.009, 16, 8), (Lc - 0.06, -e / 2 - 0.002, Hc / 2 - 0.06), mat=m["led"],
             parent=charniere)
    for z in (-0.16, 0.16):
        at.objet("gond", m_cyl("gond", 0.008, 0.05, 16), (0, 0, z), mat=m["acier"], parent=charniere)
    for f, a in ((1, 0.0), (PORTE[0], 0.0), (PORTE[1], math.radians(-158))):
        cle(charniere, "rotation_euler", f, (0, 0, a))
    for fc in A.courbes(charniere):
        for k in fc.keyframe_points:
            k.interpolation, k.easing = 'SINE', 'EASE_IN_OUT'
    at.reperes["coffret"] = (None, (Lc / 2 + 0.006, yc, zc - 0.1))
    at.reperes["zone"] = (None, (0, yc - Pc / 2, zc))

    # dans le coffret : 18 · batterie, 17 · régulateur, 16 · fusible, 15 · convertisseur, 14 · microcontrôleur,
    # 13 · baromètre, 12 · module radio ; posés sur une plaque de montage
    yp = yc + Pc / 2 - e / 2 - 0.004
    at.objet("plaque", m_boite("plaque", Lc - 0.04, 0.006, Hc - 0.04, biseau=0.002), (0, yp, zc), mat=m["plaque"])
    yf = yp - 0.003                                             # la face avant de la plaque

    def piece(nom, d, x, z, mat, cle_repere=None):
        o = at.objet(nom, m_boite(nom, d[0], d[1], d[2], biseau=min(d) * 0.15), (x, yf - d[1] / 2, z), mat=mat)
        if cle_repere:
            at.reperes[cle_repere] = (None, (x, yf - d[1], z))
        return o

    piece("batterie", (0.17, 0.075, 0.11), -0.06, zc - 0.155, m["batterie"], "batterie")
    at.objet("batterie_etiquette", m_boite("batterie_etiquette", 0.13, 0.002, 0.04, biseau=0), (-0.06, yf - 0.0765, zc - 0.15),
             mat=m["vert"])
    for x, mat in ((-0.12, "rouge"), (0.0, "noir")):
        at.objet("borne", m_cyl("borne", 0.008, 0.014, 16), (x, yf - 0.035, zc - 0.095), mat=m[mat])
    piece("regulateur", (0.085, 0.035, 0.11), 0.105, zc - 0.155, m["bleu"], "regulateur")
    at.objet("regulateur_ecran", m_boite("regulateur_ecran", 0.05, 0.002, 0.025, biseau=0), (0.105, yf - 0.0365, zc - 0.13),
             mat=m["ecran"])
    piece("fusible", (0.025, 0.025, 0.055), 0.115, zc - 0.045, m["noir"], "fusible")
    at.objet("fusible_capot", m_cyl("fusible_capot", 0.01, 0.012, 16), (0.115, yf - 0.025, zc - 0.03), rot=(math.pi / 2, 0, 0),
             mat=m["rouge"])
    piece("convertisseur", (0.06, 0.025, 0.045), -0.1, zc - 0.035, m["acier"], "convertisseur")
    piece("micro", (0.13, 0.008, 0.085), 0.0, zc + 0.065, m["violet"], "micro")
    for i, (dx, dz, w) in enumerate(((-0.03, 0.01, 0.03), (0.025, 0.012, 0.022), (0.03, -0.022, 0.016), (-0.035, -0.025, 0.012))):
        at.objet("micro_puce%d" % i, m_boite("micro_puce", w, 0.004, w, biseau=0.0008), (dx, yf - 0.01, zc + 0.065 + dz),
                 mat=m["puce"])
    m_led_micro = matiere("micro_led", "#61dafb", rug=0.2, emis="#61dafb", force=0.0)
    at.objet("micro_led", m_sphere("micro_led", 0.0045, 12, 6), (0.05, yf - 0.011, zc + 0.095), mat=m_led_micro)
    fl = bsdf(m_led_micro).inputs["Emission Strength"]
    for f in range(1, FIN + 1):
        fl.default_value = 5.0 if (f // 6) % 2 == 0 or f >= ALERTE else 0.3
        fl.keyframe_insert("default_value", frame=f)
    piece("barometre", (0.05, 0.006, 0.04), -0.11, zc + 0.165, m["violet"], "barometre")
    at.objet("barometre_capteur", m_cyl("barometre_capteur", 0.008, 0.006, 16), (-0.11, yf - 0.008, zc + 0.165),
             rot=(math.pi / 2, 0, 0), mat=m["acier"])
    piece("radio", (0.06, 0.006, 0.045), 0.105, zc + 0.165, m["bleu"], "radio")
    at.objet("radio_prise", m_cyl("radio_prise", 0.006, 0.014, 12), (0.125, yf - 0.012, zc + 0.18), rot=(math.pi / 2, 0, 0),
             mat=m["jaune"])
    for i, pts in enumerate((                                   # quelques fils, pour faire vrai
            [(-0.12, yf - 0.035, zc - 0.095), (-0.13, yf - 0.02, zc - 0.06), (-0.11, yf - 0.02, zc - 0.035)],
            [(0.0, yf - 0.035, zc - 0.095), (0.06, yf - 0.02, zc - 0.08), (0.105, yf - 0.02, zc - 0.1)],
            [(-0.1, yf - 0.02, zc - 0.012), (-0.06, yf - 0.012, zc + 0.02), (-0.02, yf - 0.01, zc + 0.03)],
            [(0.125, yf - 0.012, zc + 0.19), (0.13, yf - 0.02, zc + 0.215), (0.1, yf + 0.03, zc + Hc / 2 + 0.01)])):
        A.tuyau(at, "fil%d" % i, pts, 0.0028, m["rouge"] if i == 0 else (m["jaune"] if i == 3 else m["cable"]))

    # 8 · le câble de la sirène, et le câble du panneau qui descend le long du mât
    A.tuyau(at, "cable_sirene", [(-0.1, yc, zc - Hc / 2 - 0.035), (-0.12, yc + 0.02, zc - Hc / 2 - 0.1),
                                 (-0.05, -R - 0.012, zc - Hc / 2 - 0.08), (-R - 0.006, -0.012, zc + 0.1),
                                 (-R - 0.006, -0.012, zs - 0.1), tuple(Vector((0, 0, zs)) + direction * 0.1)], 0.006, m["cable"])
    A.tuyau(at, "cable_panneau", [(-0.62, 0.01, zb - 0.02), (-0.3, 0.02, zb - 0.03), (-R - 0.004, 0.012, zb - 0.08),
                                  (-R - 0.004, 0.012, zc + Hc / 2 + 0.1), (0.1, yc + 0.04, zc + Hc / 2 + 0.03)], 0.006, m["cable"])
    A.tuyau(at, "cable_antenne", [(0.1, yc + 0.04, zc + Hc / 2 + 0.03), (R + 0.004, 0.0, zc + Hc / 2 + 0.12),
                                  (R + 0.004, 0.0, zb - 0.08), (0.4, 0.012, zb - 0.025), (xant, 0.0, zb + 0.02)], 0.005, m["cable"])
    return m, tete_antenne, bouche, direction


# ───────────────────────────── ce qui est dessiné : vent, pluie, son, ondes radio
def dessin(nom, couleur, force=1.6):
    m = matiere(nom, "#000000", rug=1.0, emis=couleur, force=force, mode='BLENDED')
    return m


def fondre(mat, points):
    a = bsdf(mat).inputs["Alpha"]
    for f, v in points:
        a.default_value = v
        a.keyframe_insert("default_value", frame=f)


def vent_et_pluie(at):
    alea = random.Random(731)
    m_vent = dessin("vent", "#e4eaf5", 1.4)
    fondre(m_vent, [(1, 0.0), (VENT[0], 0.0), (VENT[1], 0.3)])
    for i in range(18):                                         # des traits qui filent, de la mer vers la terre
        z, y = alea.uniform(1.3, 3.5), alea.uniform(-0.9, 0.7)
        long = alea.uniform(0.3, 0.6)
        trait = marque(at.objet("vent%02d" % i, m_cyl("vent", 0.003, long, 8), (0, y, z), rot=(0, math.pi / 2, 0),
                                mat=m_vent, ombre=False), "large")
        trait.visible_shadow = False
        x, phase = 0.0, alea.uniform(0, 4.0)
        for f in range(1, FIN + 1):
            x = 2.2 - ((phase + sum(0.02 + 0.11 * vent(g) for g in range(1, f + 1))) % 4.4)
            cle(trait, "location", f, (x, y, z))
        interpoler(trait, 'LINEAR')
    m_pluie = dessin("pluie", "#9bbefc", 1.2)
    fondre(m_pluie, [(1, 0.0), (44, 0.0), (70, 0.6)])
    for i in range(50):                                         # la pluie, poussée par le vent
        x0, y = alea.uniform(-1.6, 1.8), alea.uniform(-1.0, 0.8)
        goutte = marque(at.objet("pluie%02d" % i, m_cyl("pluie", 0.0025, 0.08, 6), (x0, y, 3.0),
                                 rot=(0, math.radians(24), 0), mat=m_pluie, ombre=False), "large")
        goutte.visible_shadow = False
        phase = alea.uniform(0, 3.8)
        for f in range(1, FIN + 1):
            h = (phase + f * 0.16) % 3.8
            cle(goutte, "location", f, (x0 - 0.45 * h, y, 3.8 - h))
        interpoler(goutte, 'LINEAR')


def arc(at, nom, centre, axe, haut, rayon, ouverture, mat, epais=0.012):
    """Un arc d'onde, en tube fin, centré sur `centre`, ouvert de ±ouverture autour de `axe`, dans le plan (axe, haut)."""
    pts = []
    for k in range(13):
        t = math.radians(-ouverture + 2 * ouverture * k / 12)
        pts.append(tuple(Vector(centre) + (axe * math.cos(t) + haut * math.sin(t)) * rayon))
    o = A.tuyau(at, nom, pts, epais, mat)
    o.visible_shadow = False
    return o


def ondes(at, source, axe, haut, couleur, debut, periode, nom, rayon_max, ouverture, deux_cotes=False):
    """Des arcs qui partent de `source` et s'élargissent en s'effaçant, sans fin jusqu'à la dernière image : le son de
    la sirène, les ondes radio. Leur épaisseur à l'image reste la même, quel que soit leur rayon final."""
    k, f0 = 0, debut
    while f0 < FIN - 2:
        fin = f0 + 34
        for cote in ((1, -1) if deux_cotes else (1,)):
            mat = dessin("%s%d%s" % (nom, k, "g" if cote < 0 else ""), couleur, 2.0)
            pivot = at.objet("%s_pivot%d_%d" % (nom, k, cote), None, tuple(source))
            o = arc(at, "%s%d_%d" % (nom, k, cote), (0, 0, 0), axe * cote, haut, 1.0, ouverture, mat,
                    epais=0.011 / rayon_max)
            o.parent = pivot
            cle(pivot, "scale", 1, (0.001,) * 3)
            cle(pivot, "scale", f0, (0.06,) * 3)
            cle(pivot, "scale", fin, (rayon_max,) * 3)
            interpoler(pivot, 'LINEAR')
            fondre(mat, [(1, 0.0), (f0, 0.0), (f0 + 3, 0.95), (fin - 8, 0.6), (fin, 0.0)])
        k, f0 = k + 1, f0 + periode


# ───────────────────────────── construire, changer de vue, rendre
def cinq_temps(cam, cible_fin, part_fin=0.04):
    """La caméra de la vue large suit la grammaire d'un film d'explication (skill `bible-cinema`, comme les films du
    lampadaire de 5e_C4.1 et du jardin de 4e_C4.1) :
      1. situer — la station entière sur le toit, un peu plus large qu'à la fin (images 1 à 20) ;
      2. approcher — travelling avant vers le haut du mât pendant que le vent se lève (20 à 50) ;
      3. tenir — capteurs, gyrophare, antenne et sirène dans le cadre pendant le vent et l'alerte (50 à 88) ;
      4. revenir — travelling arrière jusqu'à l'image complète (88 à 104), avant que la loupe du coffret arrive (4,4 s) ;
      5. conclure — l'image complète tenue jusqu'au bout (104 à 168), la même que le film d'avant : les pastilles,
         calculées à la dernière image, restent à leur place (n°176).
    Mouvements en douce-douce, sans rotation autour de l'axe de l'objectif, un seul mouvement à la fois."""
    fin = cam.location.copy().lerp(Vector(cible_fin), part_fin)
    vise_fin = Vector(cible_fin)
    haut = Vector((0.1, 0.0, 2.5))                                    # de la sirène aux capteurs, en passant par l'alerte
    loin = fin + (fin - vise_fin) * 0.12                              # 1. un peu plus large
    pres = fin.lerp(haut, 0.30)                                       # 2. plus près, à hauteur du haut du mât
    pres.z = haut.z - 0.05
    dx, dy = cam.data.shift_x, cam.data.shift_y
    poses = [(1, loin, vise_fin, dx, dy), (20, loin, vise_fin, dx, dy), (50, pres, haut, 0.0, 0.0),
             (88, pres, haut, 0.0, 0.0), (104, fin, vise_fin, dx, dy), (FIN, fin, vise_fin, dx, dy)]
    for image, lieu, vise, sx, sy in poses:
        cam.location = lieu
        A.viser(cam, vise)
        cam.keyframe_insert("location", frame=image)
        cam.keyframe_insert("rotation_euler", frame=image)
        cam.data.shift_x, cam.data.shift_y = sx, sy
        cam.data.keyframe_insert("shift_x", frame=image)
        cam.data.keyframe_insert("shift_y", frame=image)
    for bloc in (cam, cam.data):
        for fc in A.courbes(bloc):
            for k in fc.keyframe_points:
                k.interpolation = 'SINE'
                k.easing = 'EASE_IN_OUT'
    return cam


def construire(fond="sombre", echantillons=ECHANTILLONS):
    at = A.Atelier("station", fond)
    at.reperes = {}
    at.sc.frame_end = FIN
    m, tete_antenne, bouche, direction = station(at)
    vent_et_pluie(at)
    large = at.camera((3.1, -6.6, 1.15), (0.0, 0.0, 1.72), 45)
    large.data.shift_x = 0.235                                  # la station à gauche : la loupe viendra à droite
    droite = (large.rotation_euler.to_quaternion() @ Vector((1, 0, 0))).normalized()   # pas matrix_world : pas à jour
    ondes(at, bouche, direction, Vector((0, 0, 1)), "#ff7b88", ALERTE + 4, 10, "son", 0.75, 38)
    ondes(at, tete_antenne, droite, Vector((0, 0, 1)), "#ffd66b", ALERTE + 10, 10, "radio", 0.42, 42, deux_cotes=True)
    loupe = at.camera((0.04, -0.98, 1.13), (0.0, -0.12, 1.1), 50)
    marque(at.lumiere("loupe", (0.5, -1.4, 1.9), 22, taille=0.8, cible=(0, -0.12, 1.1)), "loupe")
    at.cams = {"large": large, "loupe": loupe}
    at.exposition = {"large": 0.0, "loupe": -0.65}
    at.trois_points(cible=(0, 0, 1.7), k=1.15)
    A.soigner(at, echantillons, force=0.8 if fond == "sombre" else 0.65)
    at.sc.render.use_motion_blur = True
    at.sc.render.motion_blur_shutter = 0.35
    cinq_temps(large, (0.0, 0.0, 1.72))
    passe(at, "large")
    return at


def passe(at, nom):
    sc = at.sc
    for o in sc.objects:
        cache = o.get("passe") not in (None, nom)
        o.hide_render = o.hide_viewport = cache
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


def tout(sortie, film=True, essai=False, echantillons=ECHANTILLONS):
    os.makedirs(sortie, exist_ok=True)
    A.menage()
    for fond in ("sombre",) if essai else ("sombre", "clair"):
        at = construire(fond, echantillons)
        if fond == "sombre":
            with open(os.path.join(sortie, "station_reperes.json"), "w", encoding="utf-8") as f:
                json.dump(reperes(at), f, indent=1, sort_keys=True)
        for vue in ("large", "loupe"):
            passe(at, vue)
            print("écrit :", A.rendre_image(at.sc, os.path.join(sortie, "station_%s_%s.png" % (vue, fond)), image=FIN), flush=True)
            if film and not essai and fond == "sombre":
                print("écrit :", A.rendre_film(at.sc, os.path.join(sortie, "station_%s_maitre.mp4" % vue)), flush=True)
    A.menage()
    print("fini", flush=True)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    sortie = args[args.index("--sortie") + 1] if "--sortie" in args else os.path.join(ICI, "rendus")
    n = int(args[args.index("--echantillons") + 1]) if "--echantillons" in args else ECHANTILLONS
    tout(os.path.abspath(sortie), film="--sans-film" not in args, essai="--essai" in args, echantillons=n)
