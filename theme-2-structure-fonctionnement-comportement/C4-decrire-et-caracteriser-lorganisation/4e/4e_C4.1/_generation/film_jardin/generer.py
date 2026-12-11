# -*- coding: utf-8 -*-
"""generer.py — le jardin connecté du collège, en 3D, quand la terre sèche (4e_C4.1, activité 1).

Construit de zéro, dans Blender (≥ 5.0, Cycles sur la carte graphique), le jardin que décrit la séquence : trois bacs
de culture et leurs capteurs d'humidité, un réservoir et son électropompe, une électrovanne, un panneau solaire sur un
poteau, et le boîtier étanche (carte programmable et son module Wi-Fi, relais, régulateur de charge, batterie 12 V).
Aucun fichier .blend, aucun modèle, aucune texture venus d'ailleurs (règle d'or n°1) : tout est écrit ici, avec
l'outillage commun `_ressources-communes/blender-atelier/`. Les mots sont ceux du schéma des deux chaînes de la séquence.

Le film (8 s), filmé en cinq temps (`cinq_temps`, 10/12/2026) : le soleil éclaire le panneau ; les capteurs mesurent, le boîtier envoie ses mesures par le Wi-Fi ; la
terre est sèche : la pompe se met en marche, l'électrovanne s'ouvre, l'eau va du réservoir aux bacs, goutte à goutte,
et la terre fonce ; les capteurs mesurent de nouveau, la pompe s'arrête ; le boîtier s'ouvre. Deux vues :
  · `large` : le jardin entier ;
  · `loupe` : le boîtier ouvert, de près.
`habiller.py` les assemble avec les pastilles numérotées ; `assembler.sh` encode.

    blender -b --factory-startup -P generer.py -- --sortie rendus [--essai] [--sans-film] [--echantillons N] [--images 30,90]

Ce que le modèle simplifie (écrit sous le film, dans la page) : le soleil, ses rayons, les ondes du Wi-Fi et l'eau dans
les tuyaux sont dessinés ; quelques minutes d'arrosage passent en quelques secondes ; une seule électrovanne pour les
trois bacs (la « vanne commune » du schéma) ; les pièces du boîtier sont rangées pour qu'on les voie.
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
A.PRE = "jd_"                            # préfixe de tout ce que ce script crée : rien d'autre n'est touché
FIN = 192                                # 8 s à 24 images/s
LOUPE = 380                              # la loupe est plus petite : le jardin prend plus de place
MESURE1 = 22                             # les capteurs mesurent : la terre est sèche
WIFI = (34, 62)                          # le boîtier envoie ses mesures
ARROSE = (64, 132)                       # la pompe tourne, la vanne est ouverte
MESURE2 = 128                            # les capteurs mesurent de nouveau : assez d'eau
PORTE = (138, 166)                       # le boîtier s'ouvre
ECHANTILLONS = 160
# Les couleurs qui portent un sens sont celles du schéma des deux chaînes (règle d'or n°120) : la tête des capteurs
# #61dafb (acquérir), les ondes et le voyant du module Wi-Fi #81fba1 (communiquer), l'étiquette de la batterie #ffd66b
# (stocker). Les voyants de la pompe, de la vanne et de la carte sont blancs : ils disent « en marche », sans code.
COMMUNIQUER = "#81fba1"
BLANC = "#e4eaf5"

hexa, matiere, bsdf, cle, interpoler = A.hexa, A.matiere, A.bsdf, A.cle, A.interpoler
m_boite, m_cyl, m_sphere, m_disque, m_tore = A.m_boite, A.m_cyl, A.m_sphere, A.m_disque, A.m_tore

BACS = [(-0.75, -0.45), (-0.75, 0.55), (-0.75, 1.55)]   # A, B, C : du plus proche au plus loin
BAC_L, BAC_P, BAC_H = 1.1, 0.6, 0.4
POTEAU = (0.35, 0.15)                    # le poteau du panneau et du boîtier
RESERVOIR = (-2.15, 0.4)
POMPE = (-2.0, -0.5)
VANNE = (-1.2, -1.05)


def fini(mat, arrondi=0.004, grain=0.3):
    return A.affiner(mat, arrondi=arrondi, grain=grain, echelle=40.0)


def marque(o, passe):
    o["passe"] = passe
    return o


def doux(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def m_dome(nom, r, n=24):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=n // 2, radius=r)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-6], context='VERTS')
    bmesh.ops.holes_fill(bm, edges=bm.edges, sides=0)
    return A._maille(nom, bm)


def emetteur(nom, couleur, teinte="#e9eef5", rug=0.3):
    mat = matiere(nom, teinte, rug=rug, emis=couleur, force=0.0)
    return mat, bsdf(mat).inputs["Emission Strength"]


def animer(entree, points, chemin="default_value"):
    for f, v in points:
        setattr(entree, chemin, v)
        entree.keyframe_insert(chemin, frame=f)


def dessin(nom, couleur, force=1.6):
    return matiere(nom, "#000000", rug=1.0, emis=couleur, force=force, mode='BLENDED')


def fondre(mat, points):
    a = bsdf(mat).inputs["Alpha"]
    for f, v in points:
        a.default_value = v
        a.keyframe_insert("default_value", frame=f)


def matieres():
    return dict(
        galva=fini(matiere("galva", "#a2abb7", rug=0.4, metal=0.85), 0.003, 0.5),
        acier=fini(matiere("acier", "#c9d0da", rug=0.28, metal=0.9), 0.002, 0.25),
        laiton=fini(matiere("laiton", "#c9a24a", rug=0.3, metal=0.9), 0.002, 0.25),
        anthracite=fini(matiere("anthracite", "#3a3f48", rug=0.45, metal=0.5), 0.004, 0.3),
        noir=fini(matiere("noir", "#17191e", rug=0.6), 0.002, 0.3),
        cable=matiere("cable", "#121418", rug=0.55),
        sol=fini(matiere("sol", "#7d848e", rug=0.92), 0.006, 0.6),
        bois=fini(matiere("bois", "#9a6a42", rug=0.75), 0.006, 0.7),
        bois_fonce=fini(matiere("bois_fonce", "#7a5233", rug=0.8), 0.004, 0.7),
        feuille=fini(matiere("feuille", "#5faa4b", rug=0.55), 0.004, 0.3),
        feuille2=fini(matiere("feuille2", "#7cc25d", rug=0.55), 0.004, 0.3),
        cadre=fini(matiere("cadre", "#ffb454", rug=0.3, metal=0.6), 0.002, 0.3),
        cellule=matiere("cellule", "#16264a", rug=0.12, metal=0.2),
        grille=matiere("grille", "#5a7bb8", rug=0.4, metal=0.5),
        reservoir=fini(matiere("reservoir", "#2f6db0", rug=0.45), 0.01, 0.3),
        pompe=fini(matiere("pompe", "#2c5aa0", rug=0.35, metal=0.4), 0.004, 0.3),
        boitier=fini(matiere("boitier", "#d4dae3", rug=0.45), 0.006, 0.35),
        plaque=fini(matiere("plaque", "#c3cad6", rug=0.55), 0.002, 0.3),
        batterie=fini(matiere("batterie", "#1d2027", rug=0.55), 0.004, 0.3),
        vert_carte=fini(matiere("vert_carte", "#1f6b46", rug=0.42), 0.002, 0.2),
        bleu=fini(matiere("bleu", "#2c4f8f", rug=0.42), 0.002, 0.2),
        relais=fini(matiere("relais", "#3e7be0", rug=0.3), 0.002, 0.2),
        module=fini(matiere("module", "#2b3a4a", rug=0.4), 0.002, 0.2),
        puce=matiere("puce", "#0d0f14", rug=0.35),
        rouge=matiere("rouge", "#d83a3a", rug=0.4),
        jaune=matiere("jaune", "#ffd66b", rug=0.4),
        ecran=matiere("ecran", "#0b2a3a", rug=0.2, emis="#61dafb", force=0.6),
        tuyau=fini(matiere("tuyau", "#23272e", rug=0.5), 0.002, 0.2),
    )


# ───────────────────────────── la cour, les bacs, les plantes
def terre(nom):
    """La terre du bac : sèche (claire) au début, elle fonce quand l'eau arrive."""
    mat = fini(matiere(nom, "#c9a273", rug=0.95), 0.004, 0.8)
    return mat, bsdf(mat).inputs["Base Color"]


def cour(at, m):
    """Un sol invisible qui ne garde que les ombres : le jardin se pose, le fond reste uni."""
    A.sol(at, 0.0, taille=12.0)


def bacs(at, m):
    terres = []
    for i, (x, y) in enumerate(BACS):
        nom = "bac%d" % i
        e = 0.035
        for cote, d, loc in (("av", (BAC_L, e, BAC_H), (x, y - BAC_P / 2, BAC_H / 2)),
                             ("ar", (BAC_L, e, BAC_H), (x, y + BAC_P / 2, BAC_H / 2)),
                             ("g", (e, BAC_P, BAC_H), (x - BAC_L / 2, y, BAC_H / 2)),
                             ("d", (e, BAC_P, BAC_H), (x + BAC_L / 2, y, BAC_H / 2))):
            at.objet(nom + cote, m_boite(nom + cote, *d, biseau=0.006), loc, mat=m["bois"])
        for k in range(1, 3):                                   # les joints des planches
            at.objet(nom + "joint%d" % k, m_boite("joint", BAC_L + 0.002, e + 0.002, 0.006, biseau=0),
                     (x, y - BAC_P / 2, k * BAC_H / 3), mat=m["bois_fonce"])
        for sx in (-1, 1):                                      # les poteaux d'angle
            for sy in (-1, 1):
                at.objet(nom + "angle", m_boite("angle", 0.05, 0.05, BAC_H + 0.02, biseau=0.006),
                         (x + sx * (BAC_L / 2 - 0.01), y + sy * (BAC_P / 2 - 0.01), (BAC_H + 0.02) / 2), mat=m["bois_fonce"])
        mat, couleur = terre("terre%d" % i)
        at.objet(nom + "terre", m_boite(nom + "terre", BAC_L - 0.06, BAC_P - 0.06, 0.03, biseau=0.005),
                 (x, y, BAC_H - 0.035), mat=mat)
        terres.append(couleur)
        # trois salades, faites de feuilles rondes
        for j, dx in enumerate((-0.33, 0.0, 0.33)):
            for k in range(6):
                a = 2 * math.pi * k / 6 + j
                f = at.objet(nom + "feuille%d_%d" % (j, k), m_sphere("feuille", 0.075, 16, 8),
                             (x + dx + 0.05 * math.cos(a), y + 0.05 * math.sin(a) + 0.04, BAC_H - 0.01),
                             rot=(0.5 * math.sin(a), 0.5 * math.cos(a), 0), mat=m["feuille" if k % 2 else "feuille2"])
                f.scale = (1.0, 0.75, 0.45)
    # la terre fonce quand l'eau arrive, du bac A au bac C
    sec, mouille = hexa("#c9a273"), hexa("#3f2817")
    for i, couleur in enumerate(terres):
        d = ARROSE[0] + 10 + 6 * i
        for f, c in ((1, sec), (d, sec), (d + 48, mouille), (FIN, mouille)):
            couleur.default_value = c
            couleur.keyframe_insert("default_value", frame=f)
    at.reperes["bacs"] = (None, (BACS[0][0] - BAC_L / 2 + 0.06, BACS[0][1] - BAC_P / 2, BAC_H * 0.55))


def capteurs(at, m):
    """Un capteur d'humidité par bac : deux pointes dans la terre, une petite tête, un câble vers le boîtier."""
    m_tete, f_tete = emetteur("capteur_tete", "#61dafb", "#61dafb", 0.25)
    animer(f_tete, [(1, 0.0), (MESURE1 - 4, 0.0), (MESURE1, 6.0), (MESURE1 + 10, 0.4), (MESURE2 - 4, 0.4), (MESURE2, 6.0),
                    (MESURE2 + 12, 0.4), (FIN, 0.4)])
    px, py = POTEAU
    for i, (x, y) in enumerate(BACS):
        cx, cy = x + 0.47, y - 0.19
        at.objet("capteur%d" % i, m_boite("capteur", 0.05, 0.016, 0.07, biseau=0.006), (cx, cy, BAC_H + 0.05), mat=m_tete)
        at.objet("capteur_pied%d" % i, m_boite("capteur_pied", 0.04, 0.006, 0.08, biseau=0.002), (cx, cy, BAC_H - 0.02),
                 mat=m["vert_carte"])
        A.tuyau(at, "capteur_cable%d" % i, [(cx + 0.02, cy, BAC_H + 0.085), (cx + 0.1, cy, BAC_H + 0.06),
                                            (x + BAC_L / 2 + 0.04, cy, BAC_H - 0.05), (x + BAC_L / 2 + 0.07, cy, 0.03),
                                            (px - 0.12, py - 0.05 + 0.02 * i, 0.03), (px - 0.03, py - 0.1, 0.25),
                                            (px - 0.02, py - 0.12, 0.72)], 0.0045, m["cable"])
        if i == 0:
            at.reperes["capteur"] = (None, (cx, cy - 0.01, BAC_H + 0.07))


def eau(at, m):
    """Le réservoir et sa pompe, l'électrovanne, les tuyaux et le goutte-à-goutte ; l'eau dessinée qui y circule."""
    rx, ry = RESERVOIR
    at.objet("reservoir", A.m_cyl("reservoir", 0.32, 0.86, 48), (rx, ry, 0.43), mat=m["reservoir"])
    at.objet("reservoir_couvercle", m_cyl("reservoir_couvercle", 0.2, 0.04, 40), (rx, ry, 0.88), mat=m["noir"])
    for z in (0.2, 0.45, 0.7):
        at.objet("reservoir_cerclage", m_tore("reservoir_cerclage", 0.322, 0.008, 48, 8), (rx, ry, z), mat=m["reservoir"])
    at.reperes["reservoir"] = (None, (rx - 0.12, ry - 0.29, 0.62))
    # l'électropompe, posée devant le réservoir
    px, py = POMPE
    socle = at.objet("pompe_socle", m_boite("pompe_socle", 0.3, 0.2, 0.03, biseau=0.006), (px, py, 0.015), mat=m["anthracite"])
    pompe = at.objet("pompe", None, (px, py, 0.13))
    at.objet("pompe_moteur", m_cyl("pompe_moteur", 0.07, 0.18, 32), (0.05, 0, 0), rot=(0, math.pi / 2, 0), mat=m["pompe"],
             parent=pompe)
    for k in range(8):                                         # les ailettes du moteur
        a = 2 * math.pi * k / 8
        at.objet("pompe_ailette%d" % k, m_boite("ailette", 0.16, 0.006, 0.014, biseau=0.002),
                 (0.05, 0.072 * math.cos(a), 0.072 * math.sin(a)), rot=(a, 0, 0), mat=m["pompe"], parent=pompe)
    at.objet("pompe_volute", m_cyl("pompe_volute", 0.075, 0.07, 32), (-0.08, 0, 0), rot=(0, math.pi / 2, 0), mat=m["noir"],
             parent=pompe)
    at.objet("pompe_pieds", m_boite("pompe_pieds", 0.2, 0.12, 0.05, biseau=0.006), (0.02, 0, -0.09), mat=m["anthracite"],
             parent=pompe)
    m_voyant, f_voyant = emetteur("pompe_voyant", BLANC, BLANC, 0.2)
    at.objet("pompe_voyant", m_sphere("pompe_voyant", 0.01, 12, 6), (0.12, -0.06, 0.05), mat=m_voyant, parent=pompe)
    animer(f_voyant, [(1, 0.0), (ARROSE[0] - 1, 0.0), (ARROSE[0], 8.0), (ARROSE[1], 8.0), (ARROSE[1] + 1, 0.0)])
    for f in range(1, FIN + 1):                                # elle vibre un peu quand elle tourne
        marche = ARROSE[0] <= f <= ARROSE[1]
        cle(pompe, "location", f, (px + (0.0025 * math.sin(f * 2.7) if marche else 0.0), py, 0.13 + (0.0018 * math.sin(f * 3.9) if marche else 0.0)))
    interpoler(pompe, 'LINEAR')
    at.reperes["pompe"] = (pompe, (0.05, -0.07, 0.03))
    # l'électrovanne : un corps de laiton, sa bobine noire, un voyant
    vx, vy = VANNE
    at.objet("vanne_corps", m_cyl("vanne_corps", 0.035, 0.12, 24), (vx, vy, 0.08), rot=(0, math.pi / 2, 0), mat=m["laiton"])
    at.objet("vanne_bobine", m_boite("vanne_bobine", 0.07, 0.07, 0.08, biseau=0.01), (vx, vy, 0.16), mat=m["noir"])
    m_vv, f_vv = emetteur("vanne_voyant", BLANC, BLANC, 0.2)
    at.objet("vanne_voyant", m_sphere("vanne_voyant", 0.01, 12, 6), (vx, vy - 0.036, 0.18), mat=m_vv)
    animer(f_vv, [(1, 0.0), (ARROSE[0] - 1, 0.0), (ARROSE[0], 8.0), (ARROSE[1], 8.0), (ARROSE[1] + 1, 0.0)])
    at.reperes["vanne"] = (None, (vx, vy - 0.04, 0.16))
    # les tuyaux : réservoir → pompe → vanne → rampe → goutte-à-goutte dans chaque bac
    r = 0.016
    trajets = [[(rx + 0.05, ry - 0.3, 0.08), (px - 0.2, py + 0.25, 0.1), (px - 0.13, py, 0.13)],
               [(px - 0.1, py, 0.2), (px, py - 0.25, 0.15), (vx - 0.4, vy + 0.05, 0.09), (vx - 0.06, vy, 0.08)],
               [(vx + 0.06, vy, 0.08), (vx - 0.1, vy + 0.1, 0.06), (-1.42, vy + 0.25, 0.05), (-1.42, BACS[0][1], 0.05),
                (-1.42, BACS[2][1], 0.05)]]
    for i, pts in enumerate(trajets):
        A.tuyau(at, "tuyau%d" % i, pts, r, m["tuyau"])
    gouttes = []
    for i, (x, y) in enumerate(BACS):
        x0 = x - BAC_L / 2
        A.tuyau(at, "rampe%d" % i, [(-1.42, y, 0.05), (x0 - 0.05, y, 0.05), (x0 - 0.03, y, BAC_H + 0.05), (x0 + 0.05, y, BAC_H - 0.02),
                                    (x + BAC_L / 2 - 0.08, y, BAC_H - 0.02)], 0.009, m["tuyau"])
        for dx in (-0.33, 0.0, 0.33):                           # un goutteur par salade
            at.objet("goutteur", m_cyl("goutteur", 0.012, 0.02, 12), (x + dx - 0.12, y, BAC_H - 0.005), mat=m["noir"])
            gouttes.append((x + dx - 0.12, y, i))
    # l'eau dessinée : des traits bleus qui filent dans les tuyaux, des gouttes qui tombent
    m_eau = dessin("eau", "#61b4ff", 2.4)
    fondre(m_eau, [(1, 0.0), (ARROSE[0], 0.0), (ARROSE[0] + 4, 0.9), (ARROSE[1] - 4, 0.9), (ARROSE[1], 0.0)])
    chemin = [Vector(p) for p in (trajets[0] + trajets[1] + trajets[2])]
    longueurs = [0.0]
    for a, b in zip(chemin, chemin[1:]):
        longueurs.append(longueurs[-1] + (b - a).length)

    def sur_chemin(t):
        d = t * longueurs[-1]
        for k in range(len(chemin) - 1):
            if longueurs[k + 1] >= d:
                u = (d - longueurs[k]) / max(1e-6, longueurs[k + 1] - longueurs[k])
                return chemin[k].lerp(chemin[k + 1], u), (chemin[k + 1] - chemin[k]).normalized()
        return chemin[-1], (chemin[-1] - chemin[-2]).normalized()
    for i in range(10):
        trait = marque(at.objet("eau_trait%d" % i, m_cyl("eau_trait", 0.02, 0.12, 8), (0, 0, 0), mat=m_eau, ombre=False), "large")
        trait.visible_shadow = False
        for f in range(ARROSE[0] - 2, ARROSE[1] + 3):
            p, axe = sur_chemin(((f - ARROSE[0]) * 0.02 + i / 10.0) % 1.0)
            cle(trait, "location", f, tuple(p + Vector((0, 0, 0.02))))
            cle(trait, "rotation_euler", f, tuple(axe.to_track_quat('Z', 'Y').to_euler()))
        interpoler(trait, 'LINEAR')
    for k, (gx, gy, i) in enumerate(gouttes):
        goutte = marque(at.objet("goutte%d" % k, m_sphere("goutte", 0.02, 12, 8), (gx, gy, BAC_H), mat=m_eau, ombre=False), "large")
        goutte.visible_shadow = False
        goutte.scale = (1, 1, 1.5)
        debut = ARROSE[0] + 8 + 6 * i
        for f in range(1, FIN + 1):
            t = ((f - debut) % 12) / 12.0 if debut <= f <= ARROSE[1] else 0.0
            cle(goutte, "location", f, (gx, gy, BAC_H - 0.02 - 0.06 * t))
        interpoler(goutte, 'LINEAR')


# ───────────────────────────── le poteau : panneau solaire, boîtier
def poteau(at, m):
    x0, y0 = POTEAU
    at.objet("poteau_platine", m_boite("poteau_platine", 0.22, 0.22, 0.015, biseau=0.003), (x0, y0, 0.008), mat=m["galva"])
    at.objet("poteau", m_cyl("poteau", 0.038, 2.0, 32), (x0, y0, 1.0), mat=m["galva"])
    at.objet("poteau_chapeau", m_cyl("poteau_chapeau", 0.042, 0.02, 32), (x0, y0, 2.01), mat=m["anthracite"])
    # 1 · le panneau solaire, incliné vers le soleil
    zp = 2.12
    A.tige(at, "panneau_tige", (x0, y0, 2.0), (x0, y0, zp - 0.03), 0.018, m["galva"], n=16)
    panneau = at.objet("panneau", None, (x0, y0, zp), rot=(math.radians(18), math.radians(-24), 0))
    at.objet("panneau_cadre", m_boite("panneau_cadre", 0.78, 0.52, 0.035, biseau=0.004), (0, 0, 0), mat=m["cadre"], parent=panneau)
    at.objet("panneau_verre", m_boite("panneau_verre", 0.75, 0.49, 0.006, biseau=0.001), (0, 0, 0.016), mat=m["cellule"],
             parent=panneau)
    for i in range(1, 7):
        at.objet("panneau_lx%d" % i, m_boite("panneau_lx", 0.003, 0.49, 0.002, biseau=0), (-0.375 + i * 0.107, 0, 0.0195),
                 mat=m["grille"], parent=panneau)
    for j in range(1, 4):
        at.objet("panneau_ly%d" % j, m_boite("panneau_ly", 0.75, 0.003, 0.002, biseau=0), (0, -0.245 + j * 0.1225, 0.0195),
                 mat=m["grille"], parent=panneau)
    at.reperes["panneau"] = (panneau, (0.37, -0.24, 0.02))
    A.tuyau(at, "panneau_cable", [(x0 + 0.03, y0 - 0.03, 2.08), (x0 + 0.05, y0 - 0.04, 1.8), (x0 + 0.045, y0 - 0.04, 1.32)],
            0.005, m["cable"])

    # 7 · le boîtier étanche, tourné vers le jardin ; sa porte s'ouvre
    zc, Lc, Pc, Hc, e = 0.95, 0.34, 0.16, 0.46, 0.012
    R = 0.038
    yc = y0 - (R + 0.03 + Pc / 2)
    for nom, d, loc in (("fond", (Lc, e, Hc), (x0, yc + Pc / 2, zc)), ("gauche", (e, Pc, Hc), (x0 - Lc / 2, yc, zc)),
                        ("droite", (e, Pc, Hc), (x0 + Lc / 2, yc, zc)), ("haut", (Lc + e, Pc + e, e), (x0, yc, zc + Hc / 2)),
                        ("bas", (Lc + e, Pc + e, e), (x0, yc, zc - Hc / 2))):
        at.objet("boitier_" + nom, m_boite("boitier_" + nom, *d, biseau=0.005), loc, mat=m["boitier"])
    for z in (zc - 0.14, zc + 0.14):
        at.objet("boitier_collier", m_tore("boitier_collier", R + 0.006, 0.006, 32, 8), (x0, y0, z), mat=m["acier"])
        A.tige(at, "boitier_patte", (x0, y0 - R, z), (x0, yc + Pc / 2, z), 0.01, m["acier"], n=10)
    for k, dx in enumerate((-0.1, -0.03, 0.04)):               # les presse-étoupes des câbles, sous le boîtier
        at.objet("presse%d" % k, m_cyl("presse", 0.012, 0.025, 6), (x0 + dx, yc - 0.02, zc - Hc / 2 - 0.018), mat=m["noir"])
    A.tige(at, "antenne", (x0 + Lc / 2 - 0.05, yc + 0.02, zc + Hc / 2), (x0 + Lc / 2 - 0.05, yc + 0.02, zc + Hc / 2 + 0.17),
           0.007, m["noir"], n=10)
    at.objet("antenne_pied", m_cyl("antenne_pied", 0.013, 0.02, 12), (x0 + Lc / 2 - 0.05, yc + 0.02, zc + Hc / 2 + 0.01), mat=m["noir"])
    at.reperes["antenne"] = (None, (x0 + Lc / 2 - 0.05, yc + 0.02, zc + Hc / 2 + 0.17))
    charniere = at.objet("charniere", None, (x0 - Lc / 2 - 0.004, yc - Pc / 2 - e / 2, zc))
    at.objet("porte", m_boite("porte", Lc + 0.008, e, Hc + 0.008, biseau=0.005), (Lc / 2 + 0.004, 0, 0), mat=m["boitier"],
             parent=charniere)
    at.objet("porte_serrure", m_cyl("porte_serrure", 0.012, 0.012, 24), (Lc - 0.03, -e / 2 - 0.004, 0), rot=(math.pi / 2, 0, 0),
             mat=m["acier"], parent=charniere)
    for z in (-0.15, 0.15):
        at.objet("gond", m_cyl("gond", 0.008, 0.05, 16), (0, 0, z), mat=m["acier"], parent=charniere)
    for f, a in ((1, 0.0), (PORTE[0], 0.0), (PORTE[1], math.radians(-158))):
        cle(charniere, "rotation_euler", f, (0, 0, a))
    for fc in A.courbes(charniere):
        for k in fc.keyframe_points:
            k.interpolation, k.easing = 'SINE', 'EASE_IN_OUT'
    at.reperes["boitier"] = (None, (x0 + Lc / 2 + 0.006, yc, zc - 0.12))
    at.reperes["zone"] = (None, (x0, yc - Pc / 2, zc))

    # dans le boîtier : carte programmable et module Wi-Fi, relais, régulateur de charge, batterie 12 V
    yp = yc + Pc / 2 - e / 2 - 0.004
    at.objet("plaque", m_boite("plaque", Lc - 0.04, 0.006, Hc - 0.04, biseau=0.002), (x0, yp, zc), mat=m["plaque"])
    yf = yp - 0.003

    def piece(nom, d, x, z, mat, cle_repere=None):
        o = at.objet(nom, m_boite(nom, d[0], d[1], d[2], biseau=min(d) * 0.15), (x0 + x, yf - d[1] / 2, z), mat=mat)
        if cle_repere:
            at.reperes[cle_repere] = (None, (x0 + x, yf - d[1], z))
        return o

    piece("batterie", (0.17, 0.075, 0.11), -0.06, zc - 0.145, m["batterie"], "batterie")
    at.objet("batterie_etiquette", m_boite("batterie_etiquette", 0.13, 0.002, 0.035, biseau=0), (x0 - 0.06, yf - 0.0765, zc - 0.14),
             mat=m["jaune"])
    for x, mat in ((-0.12, "rouge"), (0.0, "noir")):
        at.objet("borne", m_cyl("borne", 0.008, 0.014, 16), (x0 + x, yf - 0.035, zc - 0.083), mat=m[mat])
    piece("regulateur", (0.08, 0.035, 0.11), 0.1, zc - 0.145, m["bleu"], "regulateur")
    at.objet("regulateur_ecran", m_boite("regulateur_ecran", 0.05, 0.002, 0.025, biseau=0), (x0 + 0.1, yf - 0.0365, zc - 0.12),
             mat=m["ecran"])
    piece("carte", (0.15, 0.008, 0.1), -0.045, zc + 0.04, m["vert_carte"], "carte")
    for i, (dx, dz, w) in enumerate(((-0.035, 0.012, 0.032), (0.02, 0.018, 0.02), (0.035, -0.022, 0.016), (-0.03, -0.028, 0.012))):
        at.objet("carte_puce%d" % i, m_boite("carte_puce", w, 0.004, w, biseau=0.0008), (x0 - 0.045 + dx, yf - 0.01, zc + 0.04 + dz),
                 mat=m["puce"])
    m_led_carte, f_led_carte = emetteur("carte_led", BLANC, BLANC, 0.2)
    at.objet("carte_led", m_sphere("carte_led", 0.0045, 12, 6), (x0 + 0.015, yf - 0.011, zc + 0.075), mat=m_led_carte)
    animer(f_led_carte, [(f, 5.0 if (f // 8) % 2 == 0 else 0.4) for f in range(1, FIN + 1)])
    piece("wifi", (0.06, 0.008, 0.045), -0.08, zc + 0.165, m["module"], "wifi")
    m_led_wifi, f_led_wifi = emetteur("wifi_led", COMMUNIQUER, COMMUNIQUER, 0.2)
    at.objet("wifi_led", m_sphere("wifi_led", 0.004, 12, 6), (x0 - 0.06, yf - 0.011, zc + 0.18), mat=m_led_wifi)
    animer(f_led_wifi, [(1, 0.4), (WIFI[0] - 1, 0.4)] + [(f, 6.0 if (f // 4) % 2 == 0 else 0.4) for f in range(WIFI[0], WIFI[1])]
           + [(WIFI[1], 0.4), (FIN, 0.4)])
    piece("relais", (0.075, 0.008, 0.06), 0.095, zc + 0.155, m["vert_carte"], "relais")
    at.objet("relais_boite", m_boite("relais_boite", 0.04, 0.03, 0.032, biseau=0.003), (x0 + 0.09, yf - 0.023, zc + 0.155), mat=m["relais"])
    m_led_relais, f_led_relais = emetteur("relais_led", "#ff7b88", "#ff7b88", 0.2)
    at.objet("relais_led", m_sphere("relais_led", 0.004, 12, 6), (x0 + 0.12, yf - 0.011, zc + 0.175), mat=m_led_relais)
    animer(f_led_relais, [(1, 0.0), (ARROSE[0] - 1, 0.0), (ARROSE[0], 5.0), (ARROSE[1], 5.0), (ARROSE[1] + 1, 0.0)])
    for i, pts in enumerate((
            [(x0 - 0.12, yf - 0.035, zc - 0.083), (x0 - 0.135, yf - 0.02, zc - 0.05), (x0 - 0.11, yf - 0.015, zc + 0.0)],
            [(x0 + 0.0, yf - 0.035, zc - 0.083), (x0 + 0.05, yf - 0.02, zc - 0.075), (x0 + 0.095, yf - 0.02, zc - 0.09)],
            [(x0 + 0.03, yf - 0.012, zc + 0.07), (x0 + 0.06, yf - 0.02, zc + 0.11), (x0 + 0.08, yf - 0.012, zc + 0.14)],
            [(x0 - 0.05, yf - 0.012, zc + 0.09), (x0 - 0.06, yf - 0.02, zc + 0.12), (x0 - 0.07, yf - 0.012, zc + 0.145)],
            [(x0 - 0.06, yf - 0.012, zc + 0.19), (x0 + 0.05, yf - 0.03, zc + 0.215), (x0 + Lc / 2 - 0.05, yc + 0.02, zc + Hc / 2 - 0.01)])):
        A.tuyau(at, "fil%d" % i, pts, 0.0028, m["rouge"] if i == 0 else (m["jaune"] if i == 2 else m["cable"]))
    # les câbles d'alimentation de la pompe et de la vanne, qui sortent sous le boîtier
    vx, vy = VANNE
    px, py = POMPE
    A.tuyau(at, "cable_pompe", [(x0 + 0.04, yc - 0.02, zc - Hc / 2 - 0.03), (x0 + 0.04, yc - 0.05, 0.3), (x0 - 0.05, yc - 0.12, 0.02),
                                (-1.0, -1.25, 0.02), (px + 0.3, py - 0.35, 0.02), (px + 0.13, py - 0.06, 0.12)], 0.005, m["cable"])
    A.tuyau(at, "cable_vanne", [(x0 - 0.03, yc - 0.02, zc - Hc / 2 - 0.03), (x0 - 0.03, yc - 0.06, 0.3), (x0 - 0.15, yc - 0.15, 0.02),
                                (-0.6, -1.18, 0.02), (vx + 0.15, vy - 0.03, 0.02), (vx + 0.03, vy, 0.16)], 0.005, m["cable"])


# ───────────────────────────── le soleil (dessiné), le Wi-Fi (dessiné)
def soleil(at, panneau):
    depart = Vector((-3.2, 2.4, 2.6))
    m_disque_sol = dessin("soleil", "#ffd66b", 1.8)
    disque = marque(at.objet("soleil", m_sphere("soleil", 0.2, 32, 16), tuple(depart), mat=m_disque_sol, ombre=False), "large")
    disque.visible_shadow = False
    m_rayon = dessin("rayon", "#ffd66b", 2.2)
    fondre(m_rayon, [(1, 0.7), (FIN, 0.7)])
    cible = Vector(panneau)
    for i in range(7):
        decal = Vector(((i - 3) * 0.07, 0.0, (i % 3 - 1) * 0.09))
        a, b = depart + decal, cible + decal * 0.4
        axe = (b - a).normalized()
        trait = marque(at.objet("rayon%d" % i, m_cyl("rayon", 0.006, 0.3, 8), tuple(a), mat=m_rayon, ombre=False), "large")
        trait.rotation_euler = axe.to_track_quat('Z', 'Y').to_euler()
        trait.visible_shadow = False
        longueur = (b - a).length
        for f in range(1, FIN + 1):
            t = ((f * 0.04 + i * 0.37) % 1.0)
            cle(trait, "location", f, tuple(a + axe * (0.2 + t * (longueur - 0.6))))
        interpoler(trait, 'LINEAR')
    lampe = bpy.data.lights.new(A.PRE + "soleil_lampe", 'SUN')
    lampe.color, lampe.angle, lampe.energy = hexa("#fff1d6")[:3], math.radians(2.0), 4.5
    o = at.objet("soleil_lampe", lampe, (0, 0, 5))
    o.rotation_euler = (Vector((-0.8, 0.5, 0.4)) - depart).to_track_quat('-Z', 'Y').to_euler()


def ondes(at, source):
    """Trois arcs violets qui partent de l'antenne : le boîtier envoie ses mesures (dessiné)."""
    m_onde = dessin("onde", COMMUNIQUER, 2.4)
    fondre(m_onde, [(1, 0.0), (WIFI[0], 0.0), (WIFI[0] + 3, 0.95), (WIFI[1] - 3, 0.95), (WIFI[1], 0.0)])
    s = Vector(source)
    for k in range(3):
        arc = marque(at.objet("onde%d" % k, A.m_arc("onde", 0.06, 0.06 - 0.012, 0.01, math.radians(-50), math.radians(50)),
                              tuple(s), rot=(math.pi / 2, 0, math.radians(20)), mat=m_onde, ombre=False), "large")
        arc.visible_shadow = False
        for f in range(1, FIN + 1):
            t = (((f - WIFI[0]) / 14.0) + k / 3.0) % 1.0 if WIFI[0] <= f <= WIFI[1] else 0.0
            sc = 1.0 + 4.0 * t
            cle(arc, "scale", f, (sc, sc, 1.0))
        interpoler(arc, 'LINEAR', "scale")


# ───────────────────────────── construire, changer de vue, rendre

# ───────────────────────────── la caméra en cinq temps (skill bible-cinema, 10/12/2026)
def cinq_temps(cam, cible_fin, part_fin=0.04):
    """La caméra de la vue large suit la grammaire d'un film d'explication (skill `bible-cinema`, comme le film du
    lampadaire de 5e_C4.1) :
      1. situer — le jardin entier, un peu plus large qu'à la fin (images 1 à 24) ;
      2. approcher — travelling avant vers les bacs pendant que les capteurs mesurent et que le Wi-Fi envoie (24 à 64) ;
      3. tenir — sur les bacs pendant l'arrosage : l'eau arrive goutte à goutte, la terre fonce (64 à 120) ;
      4. revenir — travelling arrière jusqu'à l'image complète (120 à 139), avant que la loupe du boîtier arrive (5,8 s) ;
      5. conclure — l'image complète tenue jusqu'au bout (139 à 192), la même que le film d'avant : les pastilles,
         calculées à la dernière image, restent à leur place (n°176).
    Mouvements en douce-douce, sans rotation autour de l'axe de l'objectif, un seul mouvement à la fois."""
    fin = cam.location.copy().lerp(Vector(cible_fin), part_fin)
    vise_fin = Vector(cible_fin)
    bacs = Vector((-1.3, 0.1, 0.4))                                  # tout le trajet de l'eau : réservoir, pompe, vanne, bacs
    loin = fin + (fin - vise_fin) * 0.12                              # 1. un peu plus large
    pres = fin.lerp(bacs, 0.36)                                       # 2. plus près, toujours au-dessus
    pres.z = max(pres.z, bacs.z + 1.5)
    dx, dy = cam.data.shift_x, cam.data.shift_y
    poses = [(1, loin, vise_fin, dx, dy), (24, loin, vise_fin, dx, dy), (64, pres, bacs, 0.0, 0.0),
             (120, pres, bacs, 0.0, 0.0), (139, fin, vise_fin, dx, dy), (FIN, fin, vise_fin, dx, dy)]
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
    at = A.Atelier("jardin", fond)
    at.reperes = {}
    at.sc.frame_end = FIN
    m = matieres()
    cour(at, m)
    bacs(at, m)
    capteurs(at, m)
    eau(at, m)
    poteau(at, m)
    soleil(at, (POTEAU[0], POTEAU[1], 2.12))
    ondes(at, at.reperes["antenne"][1])
    vise = (-0.75, 0.45, 0.75)
    large = at.camera((2.4, -4.2, 2.4), vise, 38)
    large.data.shift_x, large.data.shift_y = 0.13, 0.03
    zc, R, Pc = 0.95, 0.038, 0.16
    yc = POTEAU[1] - (R + 0.03 + Pc / 2)
    loupe = at.camera((POTEAU[0] + 0.04, yc - 0.86, zc + 0.03), (POTEAU[0], yc + 0.03, zc), 50)
    marque(at.lumiere("loupe", (POTEAU[0] + 0.5, yc - 1.2, zc + 0.8), 20, taille=0.8, cible=(POTEAU[0], yc, zc)), "loupe")
    at.cams = {"large": large, "loupe": loupe}
    at.exposition = {"large": 0.0, "loupe": -0.6}
    at.trois_points(cible=(-0.8, 0.5, 0.8), k=0.6)
    A.soigner(at, echantillons, force=1.2 if fond == "sombre" else 1.0)
    at.sc.render.use_motion_blur = True
    at.sc.render.motion_blur_shutter = 0.35
    cinq_temps(large, vise)
    passe(at, "large")
    return at


def passe(at, nom):
    sc = at.sc

    def cache(o):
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
            with open(os.path.join(sortie, "jardin_reperes.json"), "w", encoding="utf-8") as f:
                json.dump(reperes(at), f, indent=1, sort_keys=True)
        for vue in ("large", "loupe"):
            passe(at, vue)
            print("écrit :", A.rendre_image(at.sc, os.path.join(sortie, "jardin_%s_%s.png" % (vue, fond)), image=FIN), flush=True)
            if essai and vue == "large":
                for i in images:
                    if i != FIN:
                        print("écrit :", A.rendre_image(at.sc, os.path.join(sortie, "jardin_large_%03d.png" % i), image=i), flush=True)
            if film and not essai and fond == "sombre":
                print("écrit :", A.rendre_film(at.sc, os.path.join(sortie, "jardin_%s_maitre.mp4" % vue)), flush=True)
    A.menage()
    print("fini", flush=True)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    sortie = args[args.index("--sortie") + 1] if "--sortie" in args else os.path.join(ICI, "rendus")
    n = int(args[args.index("--echantillons") + 1]) if "--echantillons" in args else ECHANTILLONS
    images = tuple(int(x) for x in args[args.index("--images") + 1].split(",")) if "--images" in args else (FIN,)
    tout(os.path.abspath(sortie), film="--sans-film" not in args, essai="--essai" in args, echantillons=n, images=images)
