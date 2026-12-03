# -*- coding: utf-8 -*-
"""Engendre les trois films « en 3D » de l'animation des trois principes (5e_C1.1, bloc #trois-principes-pas-a-pas) :
P1 lumière, P2 pesée, P3 rayonnement. Chaque scène est construite par ce script, de zéro : aucun fichier .blend,
aucun modèle ni texture venu d'ailleurs (skill du dépôt `blender-visualisation-pedagogique`), avec l'outillage commun
`_ressources-communes/blender-atelier/atelier.py`.

    blender -b --factory-startup -P generer.py -- --sortie DOSSIER                  # les trois : images et films
    blender -b --factory-startup -P generer.py -- --sortie DOSSIER --appareils p1   # un seul
    blender -b --factory-startup -P generer.py -- --sortie DOSSIER --essai          # la dernière image, fond sombre

CE QUI SORT, par appareil (p1_lumiere, p2_pesee, p3_rayonnement)
  <nom>_sombre.png   la dernière image, fond de la page (#071633) : l'image complète, affiche du film (n°176)
  <nom>_clair.png    la même sur fond clair, pour l'impression (n°102)
  <nom>_maitre.mp4   le film maître, 4,5 s, 24 images/s, 960 × 676, presque sans perte ;
                     assembler.sh en tire le film léger de la page

DEUX VERSIONS
  · 26/11/2026 : EEVEE, formes simples (premier lot Blender du dépôt).
  · 28/11/2026 : Cycles (la lumière qui rebondit, les ombres douces, le vrai verre), ombre au sol, pièces plus
    proches des vraies (boîtier vissé sur son poteau, module laser à ailettes, tube de verre épais, moteur à
    ailettes, bobines de papier, capsule marquée du trèfle), travelling lent. Demande de Pascal : « oui si le
    résultat est plus réaliste et esthétiquement premium ». Mêmes étapes, mêmes pastilles, mêmes légendes.

CE QUE LES FILMS RESPECTENT
  · les couleurs du schéma (n°120) : lumière #ffd08a, poussière #9bbefc, capteur #61dafb, filtre #f4f6fb,
    dépôt #4b5a78, pompe #81fba1, source #ffb454, rayonnement #c68ef2 ;
  · les mots du schéma (n°348) : les pastilles numérotées renvoient à la légende écrite dans la page ;
  · ce sont des MODÈLES SIMPLIFIÉS, pas des photos : les grains sont grossis, le rayonnement est dessiné.
    La page le dit sous chaque film.

Blender 5.x ; Cycles sur la carte graphique (OptiX), à lancer en arrière-plan. Vérifié avec Blender 5.1.1.
"""
import importlib
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Vector

ICI = os.path.dirname(os.path.abspath(__file__))
for _d in (ICI, os.path.normpath(os.path.join(ICI, *([".."] * 6), "_ressources-communes", "blender-atelier"))):
    if os.path.exists(os.path.join(_d, "atelier.py")) and _d not in sys.path:
        sys.path.insert(0, _d)
import atelier as A  # noqa: E402

A = importlib.reload(A)
A.PRE = "tp_"                           # préfixe de tout ce que le script crée : rien d'autre n'est touché
FIN = A.FIN                             # 108 images, 4,5 s : l'étape la plus courte dure 4,6 s en mode « Regarder »
NOMS = {"p1": "p1_lumiere", "p2": "p2_pesee", "p3": "p3_rayonnement"}
ECHANTILLONS = 128

hexa, matiere, aplat, bsdf, cle, interpoler = A.hexa, A.matiere, A.aplat, A.bsdf, A.cle, A.interpoler
m_boite, m_cyl, m_sphere, m_disque, m_tore = A.m_boite, A.m_cyl, A.m_sphere, A.m_disque, A.m_tore


def fini(mat, arrondi=0.006, grain=0.3):
    return A.affiner(mat, arrondi=arrondi, grain=grain)


def m_cone(nom, r1, r2, h, n=48):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=n, radius1=r1, radius2=r2, depth=h)
    return A._maille(nom, bm)


def fondu(mats, points):
    """La même transparence animée pour plusieurs matières (la façade et ce qui y est fixé)."""
    for m in mats:
        a = bsdf(m).inputs["Alpha"]
        for image, v in points:
            a.default_value = v
            a.keyframe_insert("default_value", frame=image)


def vis(at, nom, loc, rot, mat, r=0.022):
    o = at.objet(nom, m_cyl(nom, r, 0.012, 20), loc, rot=rot, mat=mat)
    at.objet(nom + "_fente", m_boite(nom + "_fente", r * 1.5, 0.004, 0.008, biseau=0), (0, 0, 0.006),
             mat=matiere(nom + "_fente", "#2a2f38", rug=0.8), parent=o)
    return o


# ───────────────────────────── P1 : observer la lumière ─────────────────────────────
def p1(at):
    L, P, H, e = 1.7, 0.55, 1.15, 0.04
    zf = 0.14                                                   # hauteur du faisceau
    coque = fini(matiere("p1_coque", "#e1e6ee", rug=0.38), 0.008, 0.35)
    dedans = fini(matiere("p1_dedans", "#0e2247", rug=0.85), 0, 0.2)
    galva = fini(matiere("p1_galva", "#a3acb8", rug=0.42, metal=0.85), 0.004, 0.55)
    acier = fini(matiere("p1_acier", "#c5ccd6", rug=0.3, metal=0.9), 0.002, 0.2)
    caoutchouc = fini(matiere("p1_caoutchouc", "#1b1e24", rug=0.75), 0.004, 0.3)
    # le boîtier : cinq panneaux et leur doublure sombre, la façade à part
    for nom, d, loc in (("fond", (L, e, H), (0, P / 2, 0)), ("gauche", (e, P, H), (-L / 2, 0, 0)),
                        ("droite", (e, P, H), (L / 2, 0, 0)), ("haut", (L + e, P + e, e), (0, 0, H / 2)),
                        ("bas", (L + e, P + e, e), (0, 0, -H / 2))):
        at.objet("p1_" + nom, m_boite("p1_" + nom, *d, biseau=0.016), loc, mat=coque)
    for nom, d, loc in (("fond", (L - e, 0.008, H - e), (0, P / 2 - e / 2 - 0.006, 0)),
                        ("gauche", (0.008, P - e, H - e), (-L / 2 + e / 2 + 0.006, 0, 0)),
                        ("droite", (0.008, P - e, H - e), (L / 2 - e / 2 - 0.006, 0, 0)),
                        ("haut", (L - e, P - e, 0.008), (0, 0, H / 2 - e / 2 - 0.006)),
                        ("bas", (L - e, P - e, 0.008), (0, 0, -H / 2 + e / 2 + 0.006))):
        at.objet("p1_doublure_" + nom, m_boite("p1_doublure_" + nom, *d, biseau=0), loc, mat=dedans)
    # le couvercle : une ligne de joint tout autour, sous le dessus
    joint = matiere("p1_joint", "#59606c", rug=0.6)
    at.objet("p1_joint", m_boite("p1_joint", L + e + 0.006, P + e + 0.006, 0.012, biseau=0.003), (0, 0, H / 2 - 0.07),
             mat=joint)
    # la façade et ses ouïes : opaques au début, puis on voit à travers
    facade = fini(matiere("p1_facade", "#e1e6ee", rug=0.38, mode='DITHERED'), 0.008, 0.35)
    ouies = matiere("p1_ouies", "#3a414d", rug=0.7, mode='DITHERED')
    visfa = matiere("p1_vis", "#c5ccd6", rug=0.3, metal=0.9, mode='DITHERED')
    at.objet("p1_facade", m_boite("p1_facade", L + e, e, H + e, biseau=0.016), (0, -P / 2, 0), mat=facade, ombre=False)
    for i in range(9):
        at.objet("p1_ouie%d" % i, m_boite("p1_ouie", 0.5, 0.014, 0.03, biseau=0.006),
                 (0.42, -P / 2 - e / 2 - 0.004, -0.32 + i * 0.08), mat=ouies, ombre=False)
    for i, (x, z) in enumerate(((-L / 2 + 0.08, H / 2 - 0.08), (L / 2 - 0.08, H / 2 - 0.08),
                                (-L / 2 + 0.08, -H / 2 + 0.08), (L / 2 - 0.08, -H / 2 + 0.08))):
        v = at.objet("p1_visf%d" % i, m_cyl("p1_visf", 0.024, 0.012, 20), (x, -P / 2 - e / 2 - 0.006, z),
                     rot=(math.pi / 2, 0, 0), mat=visfa, ombre=False)
        v.visible_shadow = False
    fondu((facade, ouies, visfa), ((1, 1.0), (16, 1.0), (40, 0.0)))
    # le poteau de la cour, ses deux colliers et leurs écrous, l'antenne, le presse-étoupe et son câble
    xp = -L / 2 - 0.17
    at.objet("p1_poteau", m_cyl("p1_poteau", 0.14, 8.0, 64), (xp, 0.12, 0), mat=galva)
    for j, z in enumerate((-0.38, 0.38)):
        at.objet("p1_collier%d" % j, m_tore("p1_collier", 0.152, 0.018, 64, 12), (xp, 0.12, z), mat=acier)
        at.objet("p1_patte%d" % j, m_boite("p1_patte", 0.2, 0.3, 0.07, biseau=0.01), (-L / 2 - 0.06, 0.12, z), mat=acier)
        for dy in (-0.1, 0.1):
            at.objet("p1_ecrou%d" % j, m_cyl("p1_ecrou", 0.022, 0.028, 6), (-L / 2 - 0.04, 0.12 + dy, z + 0.048), mat=acier)
    xa = -0.55
    at.objet("p1_antenne_pied", m_cyl("p1_antenne_pied", 0.045, 0.05, 24), (xa, 0.05, H / 2 + 0.035), mat=acier)
    at.objet("p1_antenne_rotule", m_cyl("p1_antenne_rotule", 0.03, 0.06, 24), (xa, 0.05, H / 2 + 0.09), mat=caoutchouc)
    at.objet("p1_antenne", m_cone("p1_antenne", 0.026, 0.018, 0.42), (xa, 0.05, H / 2 + 0.33), mat=caoutchouc)
    at.objet("p1_antenne_bout", m_sphere("p1_antenne_bout", 0.019), (xa, 0.05, H / 2 + 0.54), mat=caoutchouc)
    pe = (L / 2 - 0.28, 0.05, -H / 2 - 0.045)
    at.objet("p1_presse_etoupe", m_cyl("p1_presse_etoupe", 0.045, 0.07, 6), pe, mat=caoutchouc)
    A.tuyau(at, "p1_cable", [(pe[0], pe[1], pe[2] - 0.03), (pe[0], 0.1, -H / 2 - 0.35), (xp + 0.2, 0.18, -H / 2 - 0.55),
                             (xp + 0.13, 0.2, -H / 2 - 0.9), (xp + 0.13, 0.2, -4.0)], 0.018, caoutchouc)
    for nom, z in (("entree", H / 2 + 0.09), ("sortie", -H / 2 - 0.09)):
        at.objet("p1_" + nom, m_cyl("p1_" + nom, 0.15, 0.16, 64), (0, 0, z), mat=coque)
        at.objet("p1_" + nom + "_bord", m_tore("p1_bord", 0.15, 0.012, 64, 10), (0, 0, z + (0.08 if z > 0 else -0.08)),
                 mat=coque)
        at.objet("p1_" + nom + "_trou", m_cyl("p1_trou", 0.126, 0.165, 64), (0, 0, z + (0.004 if z > 0 else -0.004)), mat=dedans)
    # la lampe : un module laser à ailettes, sur sa patte ; son faisceau ; le piège à lumière
    xl = -L / 2 + e + 0.11
    noir_anodise = fini(matiere("p1_lampe_corps", "#2b3446", rug=0.32, metal=0.7), 0.004, 0.3)
    lampe = at.objet("p1_lampe_module", None, (xl - 0.02, 0, zf))
    at.objet("p1_lampe_corps", m_cyl("p1_lampe_corps", 0.075, 0.2, 40), (0, 0, 0), rot=(0, math.pi / 2, 0),
             mat=noir_anodise, parent=lampe)
    for k in range(5):
        at.objet("p1_ailette%d" % k, m_cyl("p1_ailette", 0.1, 0.014, 40), (-0.08 + k * 0.03, 0, 0), rot=(0, math.pi / 2, 0),
                 mat=noir_anodise, parent=lampe)
    at.objet("p1_lampe_nez", m_cyl("p1_lampe_nez", 0.05, 0.05, 32), (0.12, 0, 0), rot=(0, math.pi / 2, 0), mat=acier,
             parent=lampe)
    at.objet("p1_lampe_patte", m_boite("p1_lampe_patte", 0.16, 0.16, 0.2, biseau=0.01), (xl - 0.02, 0, zf - 0.16),
             mat=acier)
    m_lampe = matiere("p1_lampe", "#ffd08a", rug=0.1, emis="#ffd08a", force=0.15)
    at.objet("p1_lampe", m_sphere("p1_lampe", 0.042), (xl + 0.125, 0, zf), mat=m_lampe, ombre=False)
    x0, x1 = xl + 0.15, L / 2 - e - 0.12
    m_fx = matiere("p1_faisceau", "#000000", rug=1.0, emis="#ffd08a", force=5.0, mode='BLENDED')
    m_fx.use_backface_culling = True
    t = m_fx.node_tree
    allume = t.nodes.new("ShaderNodeValue")
    allume.label = "lampe allumée"
    coord = t.nodes.new("ShaderNodeTexCoord")
    sep = t.nodes.new("ShaderNodeSeparateXYZ")
    t.links.new(coord.outputs["Object"], sep.inputs[0])
    long = t.nodes.new("ShaderNodeMapRange")                    # fort près de la lampe, plus faible au bout
    long.inputs["From Min"].default_value, long.inputs["From Max"].default_value = -(x1 - x0) / 2, (x1 - x0) / 2
    long.inputs["To Min"].default_value, long.inputs["To Max"].default_value = 0.4, 0.95
    t.links.new(sep.outputs["Z"], long.inputs["Value"])
    face = t.nodes.new("ShaderNodeLayerWeight")
    face.inputs["Blend"].default_value = 0.35
    bord = t.nodes.new("ShaderNodeMath")                        # doux sur les bords du cylindre
    bord.operation = 'SUBTRACT'
    bord.inputs[0].default_value = 1.0
    t.links.new(face.outputs["Facing"], bord.inputs[1])
    p1x = t.nodes.new("ShaderNodeMath")
    p1x.operation = 'MULTIPLY'
    t.links.new(long.outputs[0], p1x.inputs[0])
    t.links.new(bord.outputs[0], p1x.inputs[1])
    p2x = t.nodes.new("ShaderNodeMath")
    p2x.operation = 'MULTIPLY'
    t.links.new(p1x.outputs[0], p2x.inputs[0])
    t.links.new(allume.outputs[0], p2x.inputs[1])
    t.links.new(p2x.outputs[0], bsdf(m_fx).inputs["Alpha"])
    at.objet("p1_faisceau", m_cyl("p1_faisceau", 0.045, x1 - x0, 32, bouts=False), ((x0 + x1) / 2, 0, zf),
             rot=(0, -math.pi / 2, 0), mat=m_fx, ombre=False)
    piege = fini(matiere("p1_piege", "#0b0f18", rug=0.95), 0.004, 0.2)
    at.objet("p1_piege", m_boite("p1_piege", 0.12, 0.26, 0.3, biseau=0.01), (L / 2 - e - 0.06, 0, zf), mat=piege)
    at.objet("p1_piege_cone", m_cone("p1_piege_cone", 0.0, 0.085, 0.1), (L / 2 - e - 0.13, 0, zf), rot=(0, math.pi / 2, 0),
             mat=piege)
    lueur = bpy.data.lights.new(A.PRE + "p1_lueur", 'POINT')
    lueur.color, lueur.shadow_soft_size = hexa("#ffd08a")[:3], 0.06
    at.objet("p1_lueur", lueur, (xl + 0.22, -0.05, zf))
    force_lampe = bsdf(m_lampe).inputs["Emission Strength"]
    for image, v in ((1, 0.0), (40, 0.0), (52, 1.0)):
        allume.outputs[0].default_value = v
        allume.outputs[0].keyframe_insert("default_value", frame=image)
        force_lampe.default_value = 0.15 + 7.0 * v
        force_lampe.keyframe_insert("default_value", frame=image)
        lueur.energy = 14.0 * v
        lueur.keyframe_insert("energy", frame=image)
    # le capteur, sur le côté, sous le faisceau : un boîtier et sa lentille de verre
    cyan = fini(matiere("p1_capteur", "#61dafb", rug=0.35), 0.008, 0.25)
    at.objet("p1_capteur", m_boite("p1_capteur", 0.42, 0.24, 0.15, biseau=0.02), (0.42, 0, -0.34), mat=cyan)
    at.objet("p1_capteur_bague", m_cyl("p1_capteur_bague", 0.11, 0.03, 40), (0.42, 0, -0.255), mat=acier)
    at.objet("p1_capteur_puce", m_cyl("p1_capteur_puce", 0.075, 0.012, 40), (0.42, 0, -0.245),
             mat=matiere("p1_capteur_puce", "#bfefff", rug=0.2, emis="#61dafb", force=0.8))
    lentille = at.objet("p1_lentille", m_sphere("p1_lentille", 0.095, 32, 16), (0.42, 0, -0.245), mat=A.verre("p1_lentille", "#e9fbff"))
    lentille.scale = (1, 1, 0.45)
    at.objet("p1_capteur_pied", m_boite("p1_capteur_pied", 0.3, 0.16, 0.1, biseau=0.01), (0.42, 0, -0.46), mat=acier)
    # l'air et ses grains : chacun brille, avec un éclat, là où il traverse le faisceau
    at.camera((1.05, -4.15, 1.38), (-0.06, 0, 0.0))

    def allumee(t):
        v = t.nodes.new("ShaderNodeValue")
        v.label = "lampe allumée"
        for image, x in ((1, 0.0), (40, 0.0), (52, 1.0)):
            v.outputs[0].default_value = x
            v.outputs[0].keyframe_insert("default_value", frame=image)
        return v.outputs[0]

    def dans_le_faisceau(t, position):
        """1 quand le point est dans le faisceau, 0 dehors (distance à l'axe du faisceau)."""
        sep = t.nodes.new("ShaderNodeSeparateXYZ")
        t.links.new(position, sep.inputs[0])
        dz = t.nodes.new("ShaderNodeMath")
        dz.operation = 'SUBTRACT'
        dz.inputs[1].default_value = zf
        t.links.new(sep.outputs["Z"], dz.inputs[0])
        comb = t.nodes.new("ShaderNodeCombineXYZ")
        t.links.new(sep.outputs["Y"], comb.inputs["Y"])
        t.links.new(dz.outputs[0], comb.inputs["Z"])
        dist = t.nodes.new("ShaderNodeVectorMath")
        dist.operation = 'LENGTH'
        t.links.new(comb.outputs[0], dist.inputs[0])
        dans = t.nodes.new("ShaderNodeMapRange")
        dans.interpolation_type = 'SMOOTHSTEP'
        dans.inputs["From Min"].default_value, dans.inputs["From Max"].default_value = 0.05, 0.085
        dans.inputs["To Min"].default_value, dans.inputs["To Max"].default_value = 1.0, 0.0
        t.links.new(dist.outputs["Value"], dans.inputs["Value"])
        fois = t.nodes.new("ShaderNodeMath")
        fois.operation = 'MULTIPLY'
        t.links.new(dans.outputs[0], fois.inputs[0])
        t.links.new(allumee(t), fois.inputs[1])
        return fois.outputs[0]

    m_grain = matiere("p1_grain", "#9bbefc", rug=0.6, emis="#fff6d8", force=0.0)
    t = m_grain.node_tree
    geo = t.nodes.new("ShaderNodeNewGeometry")
    force = t.nodes.new("ShaderNodeMath")
    force.operation = 'MULTIPLY_ADD'                            # presque rien dehors, 20 dans le faisceau
    force.inputs[1].default_value, force.inputs[2].default_value = 20.0, 0.05
    t.links.new(dans_le_faisceau(t, geo.outputs["Position"]), force.inputs[0])
    t.links.new(force.outputs[0], bsdf(m_grain).inputs["Emission Strength"])
    m_eclat = matiere("p1_eclat", "#000000", rug=1.0, emis="#ffe9b0", force=9.0, mode='BLENDED')
    t = m_eclat.node_tree
    info = t.nodes.new("ShaderNodeObjectInfo")
    coord = t.nodes.new("ShaderNodeTexCoord")
    rayon = t.nodes.new("ShaderNodeVectorMath")
    rayon.operation = 'LENGTH'
    t.links.new(coord.outputs["Object"], rayon.inputs[0])
    rond = t.nodes.new("ShaderNodeMapRange")                    # plein au centre, rien au bord du disque
    rond.inputs["From Min"].default_value, rond.inputs["From Max"].default_value = 0.0, 0.085
    rond.inputs["To Min"].default_value, rond.inputs["To Max"].default_value = 1.0, 0.0
    t.links.new(rayon.outputs["Value"], rond.inputs["Value"])
    doux = t.nodes.new("ShaderNodeMath")
    doux.operation = 'POWER'
    doux.inputs[1].default_value = 2.2
    t.links.new(rond.outputs[0], doux.inputs[0])
    opaque = t.nodes.new("ShaderNodeMath")
    opaque.operation = 'MULTIPLY'
    t.links.new(doux.outputs[0], opaque.inputs[0])
    t.links.new(dans_le_faisceau(t, info.outputs["Location"]), opaque.inputs[1])
    t.links.new(opaque.outputs[0], bsdf(m_eclat).inputs["Alpha"])
    disque = m_disque("p1_eclat", 0.085, 24)
    disque.materials.append(m_eclat)
    vers_camera = (at.cam.location - Vector((0, 0, zf))).normalized() * 0.03
    alea = random.Random(511)
    haut, bas, pas = 1.6, -1.55, 0.034                          # 0,034 par image : 0,8 unité par seconde
    for i, g in enumerate(at.grains("p1_grain", 60, 0.017, mat=m_grain)):
        g.location.x, g.location.y = alea.uniform(-0.105, 0.105), alea.uniform(-0.1, 0.1)
        phase = alea.uniform(0, haut - bas)
        z = lambda f: haut - ((f * pas + phase) % (haut - bas))
        for f in range(1, FIN + 1):
            saut = f > 1 and z(f) > z(f - 1)
            if f in (1, FIN) or saut or (f < FIN and z(f + 1) > z(f)):
                g.location.z = z(f)
                g.keyframe_insert("location", index=2, frame=f)
        interpoler(g, 'LINEAR')
        e = at.objet("p1_eclat%02d" % i, disque, tuple(vers_camera), parent=g, ombre=False)
        e.rotation_euler = at.cam.rotation_euler
    at.trois_points()
    at.pastille(1, (xl - 0.02, -0.34, zf + 0.33))
    at.pastille(2, (0.46, -0.34, zf + 0.25))
    at.pastille(3, (-0.36, -0.34, -0.22))
    at.pastille(4, (0.72, -0.3, -0.08))
    return (-0.06, 0, 0.0)


# ───────────────────────────── P2 : peser un filtre ─────────────────────────────
def pieds(at, nom, socle_xy, demi, z, mat):
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        at.objet("%s_pied%d" % (nom, i), m_cyl(nom + "_pied", 0.06, 0.05, 32),
                 (socle_xy[0] + sx * (demi[0] - 0.12), socle_xy[1] + sy * (demi[1] - 0.1), z), mat=mat)


def p2(at):
    couche = (0, math.pi / 2, 0)                                # un cylindre couché le long de X
    socle = fini(matiere("p2_socle", "#1d2d4d", rug=0.42, metal=0.35), 0.01, 0.35)
    acier = fini(matiere("p2_acier", "#b3bcc8", rug=0.32, metal=0.85), 0.004, 0.35)
    caoutchouc = matiere("p2_caoutchouc", "#14171c", rug=0.8)
    vert = fini(matiere("p2_vert", "#4fae7a", rug=0.4), 0.004, 0.25)
    at.objet("p2_socle", m_boite("p2_socle", 3.2, 1.0, 0.07, biseau=0.02), (0.15, 0, -0.62), mat=socle)
    pieds(at, "p2", (0.15, 0), (1.6, 0.5), -0.68, caoutchouc)
    A.sol(at, -0.705)
    # deux berceaux qui tiennent le tube, vissés au socle
    for j, x in enumerate((-0.85, 0.75)):
        at.objet("p2_berceau%d" % j, A.m_arc("p2_berceau", 0.36, 0.305, 0.08, math.radians(-70), math.radians(70), 32),
                 (x, 0, 0), rot=couche, mat=acier)
        at.objet("p2_montant%d" % j, m_boite("p2_montant", 0.08, 0.36, 0.3, biseau=0.01), (x, 0, -0.45), mat=acier)
        at.objet("p2_semelle%d" % j, m_boite("p2_semelle", 0.24, 0.5, 0.03, biseau=0.006), (x, 0, -0.57), mat=acier)
        for dy in (-0.18, 0.18):
            vis(at, "p2_vis%d" % j, (x, dy, -0.553), (0, 0, 0), acier, r=0.02)
    # le tube de verre, avec son épaisseur : il réfracte comme un vrai
    x0, x1 = -1.25, 1.1
    at.objet("p2_tube", A.m_anneau("p2_tube", 0.3, 0.282, x1 - x0, 96), ((x0 + x1) / 2, 0, 0), rot=couche,
             mat=A.verre("p2_verre", "#e3f6ec", rug=0.01, ior=1.3), ombre=True)
    for nom, x in (("bride_entree", x0), ("bride_sortie", x1)):
        at.objet("p2_" + nom, A.m_anneau("p2_bride", 0.36, 0.3, 0.06, 64), (x, 0, 0), rot=couche, mat=vert)
        for k in range(6):
            a = k * math.pi / 3 + math.pi / 6
            at.objet("p2_boulon", m_cyl("p2_boulon", 0.018, 0.08, 6), (x, 0.333 * math.cos(a), 0.333 * math.sin(a)),
                     rot=couche, mat=acier)
    # le filtre : blanc au début, gris de poussière à la fin, dans sa cassette
    xf = -0.2
    m_filtre = fini(matiere("p2_filtre", "#f4f6fb", rug=0.9), 0, 0.4)
    at.objet("p2_filtre", m_cyl("p2_filtre", 0.28, 0.03, 64), (xf, 0, 0), rot=couche, mat=m_filtre)
    at.objet("p2_porte_filtre", A.m_anneau("p2_porte_filtre", 0.3, 0.27, 0.06, 64), (xf, 0, 0), rot=couche,
             mat=fini(matiere("p2_porte_filtre", "#22355e", rug=0.45), 0.004, 0.2))
    teinte = bsdf(m_filtre).inputs["Base Color"]
    propre, sale = Vector(hexa("#f4f6fb")), Vector(hexa("#4b5a78"))
    for image, part in ((1, 0.0), (14, 0.0), (100, 0.82)):
        teinte.default_value = propre.lerp(sale, part)
        teinte.keyframe_insert("default_value", frame=image)
    # la pompe : une hélice dans le tube, son moteur à ailettes au bout, son câble
    moteur = fini(matiere("p2_moteur", "#17603a", rug=0.42, metal=0.2), 0.006, 0.3)
    xm = x1 + 0.3
    at.objet("p2_moteur", m_cyl("p2_moteur", 0.3, 0.5, 64), (xm, 0, 0), rot=couche, mat=moteur)
    for k in range(7):
        at.objet("p2_ailette", m_cyl("p2_ailette", 0.34, 0.02, 64), (xm - 0.18 + k * 0.06, 0, 0), rot=couche, mat=moteur)
    at.objet("p2_capot", m_cyl("p2_capot", 0.26, 0.06, 64), (xm + 0.27, 0, 0), rot=couche, mat=acier)
    at.objet("p2_bornier", m_boite("p2_bornier", 0.16, 0.14, 0.1, biseau=0.01), (xm, 0, 0.37), mat=moteur)
    A.tuyau(at, "p2_cable", [(xm, 0.07, 0.39), (xm + 0.25, 0.25, 0.45), (xm + 0.55, 0.45, -0.2), (xm + 0.6, 0.6, -0.6)],
            0.016, caoutchouc)
    xh = 0.72
    at.objet("p2_axe", m_cyl("p2_axe", 0.022, x1 - xh, 16), ((xh + x1) / 2, 0, 0), rot=couche, mat=acier)
    helice = at.objet("p2_helice", None, (xh, 0, 0))
    pale = fini(matiere("p2_pale", "#81fba1", rug=0.35), 0.004, 0.2)
    at.objet("p2_moyeu", m_sphere("p2_moyeu", 0.065), (0, 0, 0), mat=pale, parent=helice)
    for i in range(3):
        a = i * 2 * math.pi / 3
        o = at.objet("p2_pale%d" % i, m_boite("p2_pale", 0.02, 0.1, 0.2, biseau=0.008),
                     (0, -0.15 * math.sin(a), 0.15 * math.cos(a)), rot=(a, 0, 0), mat=pale, parent=helice)
        o.rotation_euler.rotate_axis('Z', math.radians(28))     # des pales inclinées, comme un ventilateur
    cle(helice, "rotation_euler", 1, (0, 0, 0))
    cle(helice, "rotation_euler", FIN, (2 * math.pi * 5, 0, 0))
    interpoler(helice, 'LINEAR')
    # l'air aspiré : chaque grain file vers le filtre et s'y arrête
    alea = random.Random(512)
    pas = 0.046
    for g in at.grains("p2_grain", 44, 0.024):
        r, a = 0.24 * math.sqrt(alea.random()), alea.uniform(0, 2 * math.pi)
        arrivee = alea.uniform(10, 150)
        g.location = (xf - 0.03 - pas * (arrivee - 1), r * math.cos(a), r * math.sin(a))
        g.keyframe_insert("location", index=0, frame=1)
        g.location.x = xf - 0.03
        g.keyframe_insert("location", index=0, frame=arrivee)
        interpoler(g, 'LINEAR')
    at.camera((-2.75, -3.6, 1.2), (0.12, 0, -0.2))
    at.trois_points(k=1.1)
    cle_lum = at.sc.objects.get(A.PRE + "cle")
    if cle_lum is not None:
        cle_lum.visible_glossy = False                          # pas de bande blanche sur le tube : on voit dedans
    at.pastille(1, (x0 - 0.2, -0.4, 0.56))
    at.pastille(2, (xf, -0.4, 0.6))
    at.pastille(3, (xh + 0.1, -0.4, 0.62))
    return (0.12, 0, -0.2)


# ───────────────────────────── P3 : freiner un rayonnement ─────────────────────────────
def trefle(at, nom, loc, rot, r=0.07):
    """Le trèfle du rayonnement : trois secteurs noirs sur un disque jaune, comme sur les vraies sources."""
    plaque = at.objet(nom, m_cyl(nom, r, 0.006, 48), loc, rot=rot, mat=matiere(nom + "_jaune", "#f2c230", rug=0.45))
    noir = matiere(nom + "_noir", "#15171b", rug=0.5)
    at.objet(nom + "_centre", m_cyl(nom + "_centre", r * 0.17, 0.008, 32), (0, 0, 0.002), mat=noir, parent=plaque)
    for k in range(3):
        a = math.radians(270 + k * 120)          # une pale en bas, deux en haut
        at.objet(nom + "_pale%d" % k, A.m_arc(nom + "_pale", r * 0.8, r * 0.27, 0.008, a - math.radians(30),
                                                 a + math.radians(30), 16), (0, 0, 0.002), mat=noir, parent=plaque)
    return plaque


def p3(at):
    socle = fini(matiere("p3_socle", "#1d2d4d", rug=0.42, metal=0.35), 0.01, 0.35)
    alu = fini(matiere("p3_alu", "#b8c0cc", rug=0.3, metal=0.85), 0.006, 0.4)
    caoutchouc = matiere("p3_caoutchouc", "#14171c", rug=0.8)
    at.objet("p3_socle", m_boite("p3_socle", 3.4, 1.2, 0.07, biseau=0.02), (0, 0.1, -1.05), mat=socle)
    pieds(at, "p3", (0, 0.1), (1.7, 0.6), -1.11, caoutchouc)
    A.sol(at, -1.135)
    at.objet("p3_colonne", m_boite("p3_colonne", 0.14, 0.14, 2.2, biseau=0.02), (0, 0.55, 0.05), mat=alu)
    for z in (0.92, -0.74):
        at.objet("p3_bras", m_boite("p3_bras", 0.1, 0.56, 0.08, biseau=0.012), (0, 0.28, z), mat=alu)
    # la source scellée, dans sa capsule de plomb, marquée du trèfle
    plomb = fini(matiere("p3_source", "#4e5563", rug=0.45, metal=0.6), 0.006, 0.4)
    at.objet("p3_source", m_cyl("p3_source", 0.17, 0.34, 48), (0, 0, 0.8), mat=plomb)
    at.objet("p3_source_couvercle", m_cyl("p3_source_couvercle", 0.185, 0.04, 48), (0, 0, 0.99), mat=plomb)
    ambre = matiere("p3_ambre", "#ffb454", rug=0.4, emis="#ffb454", force=0.8)
    for z in (0.64, 0.96):
        at.objet("p3_anneau", m_tore("p3_anneau", 0.172, 0.022, 48), (0, 0, z), mat=ambre)
    vue = Vector((1.7, -5.2, 0)).normalized()
    a = math.atan2(vue.y, vue.x)
    trefle(at, "p3_trefle", (0.176 * math.cos(a), 0.176 * math.sin(a), 0.8), (math.pi / 2, 0, a + math.pi / 2), 0.05)
    # la bande de papier filtre, entre deux rouleaux de caoutchouc à flasques
    at.objet("p3_bande", m_boite("p3_bande", 2.6, 0.46, 0.014, biseau=0), (0, 0, 0),
             mat=fini(matiere("p3_bande", "#e6ecf5", rug=0.95), 0, 0.5))
    rouleau = fini(matiere("p3_rouleau", "#1a2a44", rug=0.6), 0.004, 0.3)
    lisere = matiere("p3_lisere", "#9bbefc", rug=0.45)
    for x in (-1.3, 1.3):
        at.objet("p3_rouleau", m_cyl("p3_rouleau", 0.2, 0.5, 48), (x, 0, -0.207), rot=(math.pi / 2, 0, 0), mat=rouleau)
        for y in (-0.27, 0.27):
            at.objet("p3_flasque", m_cyl("p3_flasque", 0.24, 0.025, 48), (x, y, -0.207), rot=(math.pi / 2, 0, 0), mat=alu)
            at.objet("p3_lisere", m_tore("p3_lisere", 0.24, 0.012, 48), (x, y, -0.207), rot=(math.pi / 2, 0, 0), mat=lisere)
        at.objet("p3_pied", m_boite("p3_pied", 0.1, 0.1, 0.62, biseau=0.012), (x, 0.36, -0.7), mat=alu)
        at.objet("p3_essieu", m_cyl("p3_essieu", 0.03, 0.8, 16), (x, 0.08, -0.207), rot=(math.pi / 2, 0, 0), mat=alu)
    # le compteur, sous la bande, et sa fenêtre
    cyan = fini(matiere("p3_compteur", "#61dafb", rug=0.35), 0.008, 0.25)
    at.objet("p3_compteur", m_boite("p3_compteur", 0.5, 0.42, 0.26, biseau=0.02), (0, 0, -0.72), mat=cyan)
    at.objet("p3_fenetre_bague", m_cyl("p3_fenetre_bague", 0.17, 0.02, 48), (0, 0, -0.588), mat=alu)
    at.objet("p3_fenetre", m_cyl("p3_fenetre", 0.15, 0.02, 48), (0, 0, -0.582),
             mat=matiere("p3_fenetre", "#bfefff", rug=0.15, emis="#61dafb", force=0.5))
    A.tuyau(at, "p3_cable", [(0.25, 0.12, -0.75), (0.5, 0.3, -0.8), (0.75, 0.45, -1.0), (0.9, 0.5, -1.0)], 0.016,
            caoutchouc)
    # l'air arrive par une buse d'inox et dépose sa poussière
    bouche, depart = Vector((-0.3, 0, 0.2)), Vector((-2.3, 0, 1.49))   # le tuyau sort du cadre
    axe = bouche - depart
    cachette = bouche - axe.normalized() * 0.45                 # dans le tuyau, avant de sortir
    inox = fini(matiere("p3_buse", "#c9d2de", rug=0.22, metal=0.95), 0.003, 0.3)
    buse = at.objet("p3_buse", A.m_anneau("p3_buse", 0.075, 0.062, axe.length, 48), (depart + bouche) / 2, mat=inox)
    buse.rotation_euler = axe.to_track_quat('Z', 'Y').to_euler()
    m_tache = matiere("p3_tache", "#4b5a78", rug=0.95, mode='DITHERED')
    tache = at.objet("p3_tache", m_disque("p3_tache", 0.2), (0, 0, 0.0085), mat=m_tache, ombre=False)
    a = bsdf(m_tache).inputs["Alpha"]
    for image, v in ((1, 0.0), (28, 0.0), (100, 0.96)):
        a.default_value = v
        a.keyframe_insert("default_value", frame=image)
    cle(tache, "scale", 28, (0.55, 0.55, 1))
    cle(tache, "scale", 100, (1, 1, 1))
    alea = random.Random(513)
    for i, g in enumerate(at.grains("p3_grain", 26, 0.022)):
        r, ang = 0.15 * math.sqrt(alea.random()), alea.uniform(0, 2 * math.pi)
        depart_f = 24 + i * 3.1
        cle(g, "location", 1, tuple(cachette))
        cle(g, "location", depart_f, tuple(cachette))
        cle(g, "location", depart_f + 6, tuple(bouche))
        cle(g, "location", depart_f + 11, (r * math.cos(ang), r * math.sin(ang), 0.02))
        interpoler(g, 'LINEAR')
    # le rayonnement, dessiné en points : beaucoup traversent au début, peu à la fin
    m_beta = aplat("p3_beta", "#c68ef2")
    cache, pas = (0.001, 0.001, 0.001), 0.055
    for i, g in enumerate(at.grains("p3_beta", 70, 0.028, mat=m_beta)):
        g.visible_shadow = False
        r, ang = 0.085 * math.sqrt(alea.random()), alea.uniform(0, 2 * math.pi)
        x, y = r * math.cos(ang), r * math.sin(ang)
        depart_f = 4 + i * 1.5
        bande_f = depart_f + (0.6 - 0.02) / pas
        chance = 0.92 if bande_f < 34 else max(0.2, 0.92 - 0.72 * (bande_f - 34) / 60)
        passe = (i * 0.618034) % 1.0 < chance
        fin_f = bande_f + (0.57 / pas if passe else 0)
        cle(g, "location", depart_f, (x, y, 0.6))
        cle(g, "location", fin_f, (x, y, -0.57 if passe else 0.02))
        cle(g, "scale", 1, cache)
        cle(g, "scale", depart_f - 1, cache)
        cle(g, "scale", depart_f, (1, 1, 1))
        cle(g, "scale", fin_f, (1, 1, 1))
        cle(g, "scale", fin_f + 1, cache)
        interpoler(g, 'LINEAR', "location")
        interpoler(g, 'CONSTANT', "scale")
    at.camera((1.7, -5.2, 2.5), (0, 0, -0.1))
    at.trois_points(k=0.9)
    at.pastille(1, (0.44, -0.3, 0.92))
    at.pastille(2, (-0.9, -0.36, 0.2))
    at.pastille(3, (0.5, -0.36, 0.16))
    at.pastille(4, (0.52, -0.36, -0.62))
    return (0, 0, -0.1)


APPAREILS = {"p1": p1, "p2": p2, "p3": p3}


# ───────────────────────────── construire, rendre ─────────────────────────────
def construire(cle_appareil, fond="sombre", moteur="cycles", echantillons=ECHANTILLONS):
    at = A.Atelier(cle_appareil, fond)
    vise = APPAREILS[cle_appareil](at)
    if moteur == "cycles":
        A.soigner(at, echantillons, force=0.9 if fond == "sombre" else 0.7)
        A.travelling(at.cam, vise, 0.05)
    at.sc.frame_set(FIN)
    return at.sc


def tout(sortie, appareils=("p1", "p2", "p3"), film=True, moteur="cycles", echantillons=ECHANTILLONS, essai=False):
    os.makedirs(sortie, exist_ok=True)
    A.menage()
    faits = []
    for k in appareils:
        nom = NOMS[k]
        sc = construire(k, "sombre", moteur, echantillons)
        faits.append(A.rendre_image(sc, os.path.join(sortie, nom + "_sombre.png")))
        print("écrit :", faits[-1], flush=True)
        if essai:
            continue
        if film:
            faits.append(A.rendre_film(sc, os.path.join(sortie, nom + "_maitre.mp4")))
            print("écrit :", faits[-1], flush=True)
        faits.append(A.rendre_image(construire(k, "clair", moteur, echantillons), os.path.join(sortie, nom + "_clair.png")))
        print("écrit :", faits[-1], flush=True)
    print("fini", flush=True)
    return faits


if __name__ == "__main__" and "--" in sys.argv:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--sortie", required=True)
    ap.add_argument("--appareils", nargs="+", default=["p1", "p2", "p3"], choices=sorted(APPAREILS))
    ap.add_argument("--sans-film", action="store_true")
    ap.add_argument("--essai", action="store_true", help="la dernière image seulement, fond sombre")
    ap.add_argument("--moteur", choices=("cycles", "eevee"), default="cycles")
    ap.add_argument("--echantillons", type=int, default=ECHANTILLONS)
    args = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
    tout(args.sortie, args.appareils, film=not args.sans_film, moteur=args.moteur, echantillons=args.echantillons,
         essai=args.essai)
