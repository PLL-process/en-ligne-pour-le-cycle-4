# -*- coding: utf-8 -*-
"""generer.py — le presse-papier « dé sur sa pointe » du TP 4e (atelier CAO) en 3D, pour la vue que l'élève fait
tourner et COUPE (skill threejs-objet-3d-pedagogique, option « coupe » de la vue commune).

    python3 generer.py          # Blender en module Python (pip install bpy) : écrit presse_papier.glb ici
    (ou, dans Blender : SORTIE = <dossier> ; exec(open(<ce fichier>).read()) ; print(construire()) ; menage())

Les cotes sont CELLES DU TP, calculées comme le Variable Studio de l'élève (scénario tp_4e_socle_assemblage.json) :
  φ = (1 + √5) / 2 · M = 89 mm · C = M/φ ≈ 55,0 mm (arête du dé) · Hsocle = M/φ⁴ ≈ 13,0 mm (épaisseur de la plinthe)
  Rsocle = Hsocle/φ² ≈ 5,0 mm (congé des huit arêtes verticales) · Rde = C/φ⁴ ≈ 8,0 mm (arêtes du dé arrondies)
  penetr = M/φ⁶ ≈ 5,0 mm (la pointe s'enfonce dans le dessus du socle) · jeu de l'empreinte : 0,25 mm.
  La plinthe : octogone régulier, 89 mm d'un côté plat à l'autre (cercle INSCRIT de diamètre M), sous le plan.
  La moulure : le profil du palier « Le profil de la moulure » — 35 à droite, monte de 5, quart de rond bombé R 5,
  monte de 3, quart de rond creux R 3, monte de 3, revient à l'axe à la hauteur 19 —, tourné autour de l'axe.
  Le dé : celui de de_55_calottes.py (21 points en calottes, faces opposées sommant à 7), dressé sur une pointe et
  monté de 19 − penetr + (C/2 − Rde)·√3 + Rde ≈ 55,8 mm.

Un modèle simplifié pour la page (n°1 : aucun modèle tiers), une pièce = un objet nommé (plinthe, moulure, de), des
matières NON métalliques (un métal sort noir dans three.js sans carte d'environnement). Couleurs de l'objet fini du
TP : socle couleur pierre, dé doré, points d'un or plus sombre. Les pastilles se posent sur des objets vides
« repere_<pièce> ». Unités : le millimètre de Blender devient le mètre du glTF ÷ 1000 (échelle réelle).
"""
import math
import os

import bpy  # en premier : le module bpy rend bmesh et mathutils importables
import bmesh
from mathutils import Matrix, Vector

SCENE = "tp_presse_papier_3d"
SORTIE = globals().get("SORTIE") or os.path.dirname(os.path.abspath(globals().get("__file__", ".")))

PHI = (1 + 5 ** 0.5) / 2
M = 89.0
C = M / PHI
HSOCLE = M / PHI ** 4
RSOCLE = HSOCLE / PHI ** 2
RDE = C / PHI ** 4
PENETR = M / PHI ** 6
JEU = 0.25
HAUT_SOCLE = 19.0
D_POINT, P_POINT, G_POINT = C / PHI ** 4, C / PHI ** 7, C / PHI ** 3
R_CALOTTE = (D_POINT ** 2 / 4 + P_POINT ** 2) / (2 * P_POINT)
U_CALOTTE = R_CALOTTE - P_POINT
MM = 0.001

COULEURS = {"pierre": "#cfc5b2", "or": "#e0b040", "point": "#8a5a12"}

# faces du dé (normale, axes u et v, points) — de_55_calottes.py : +Z 1 · −Z 6 · +X 2 · −X 5 · +Y 3 · −Y 4
G = G_POINT
FACES = [
    ((0, 0, 1), (1, 0, 0), (0, 1, 0), [(0, 0)]),
    ((0, 0, -1), (1, 0, 0), (0, 1, 0), [(-G, -G), (-G, 0), (-G, G), (G, -G), (G, 0), (G, G)]),
    ((1, 0, 0), (0, 1, 0), (0, 0, 1), [(-G, -G), (G, G)]),
    ((-1, 0, 0), (0, 1, 0), (0, 0, 1), [(-G, -G), (-G, G), (G, -G), (G, G), (0, 0)]),
    ((0, 1, 0), (1, 0, 0), (0, 0, 1), [(-G, -G), (0, 0), (G, G)]),
    ((0, -1, 0), (1, 0, 0), (0, 0, 1), [(-G, -G), (-G, G), (G, -G), (G, G)]),
]


def lineaire(hexa):
    c = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1.0]


def matiere(nom, rugosite=0.6):
    m = bpy.data.materials.get("tp_" + nom) or bpy.data.materials.new("tp_" + nom)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = lineaire(COULEURS[nom])
    p.inputs["Metallic"].default_value = 0.0
    p.inputs["Roughness"].default_value = rugosite
    return m


def objet(nom, bm, sc, mat=None):
    me = bpy.data.meshes.new("tp_" + nom)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nom, me)
    sc.collection.objects.link(o)
    if mat:
        me.materials.append(mat)
    return o


def appliquer(o, mod):
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.modifier_apply(modifier=mod.name)
    o.select_set(False)


def plinthe(sc):
    """Octogone régulier, cercle inscrit de diamètre M, de z = −Hsocle à 0 ; congé Rsocle sur les huit arêtes verticales."""
    bm = bmesh.new()
    r = (M / 2) / math.cos(math.pi / 8)
    bas = [bm.verts.new((r * math.cos(math.pi / 8 + k * math.pi / 4), r * math.sin(math.pi / 8 + k * math.pi / 4), -HSOCLE)) for k in range(8)]
    haut = [bm.verts.new((v.co.x, v.co.y, 0.0)) for v in bas]
    bm.faces.new(list(reversed(bas)))
    bm.faces.new(haut)
    for k in range(8):
        bm.faces.new((bas[k], bas[(k + 1) % 8], haut[(k + 1) % 8], haut[k]))
    bm.normal_update()
    verticales = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 1e-6]
    bmesh.ops.bevel(bm, geom=verticales, offset=RSOCLE, offset_type="OFFSET", segments=6, affect="EDGES", profile=0.5)
    return objet("plinthe", bm, sc, matiere("pierre"))


def profil_moulure():
    pts = [(0.0, 0.0), (35.0, 0.0), (35.0, 5.0)]
    for i in range(1, 13):                       # quart de rond bombé, centre (30, 5)
        t = i / 12 * math.pi / 2
        pts.append((30 + 5 * math.cos(t), 5 + 5 * math.sin(t)))
    pts.append((30.0, 13.0))
    for i in range(1, 13):                       # quart de rond creux, centre (30, 16)
        t = -math.pi / 2 - i / 12 * math.pi / 2
        pts.append((30 + 3 * math.cos(t), 16 + 3 * math.sin(t)))
    pts += [(27.0, 19.0), (0.0, 19.0)]
    return pts


def moulure(sc):
    """Le profil tourné autour de l'axe (geste « Pivoter » du TP)."""
    pts = profil_moulure()
    n = 96
    bm = bmesh.new()
    anneaux = []
    for k in range(n):
        a = 2 * math.pi * k / n
        anneaux.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) if r > 0 else None for (r, z) in pts])
    axe_bas = bm.verts.new((0, 0, pts[0][1]))
    axe_haut = bm.verts.new((0, 0, pts[-1][1]))
    for k in range(n):
        A, B = anneaux[k], anneaux[(k + 1) % n]
        for j in range(1, len(pts) - 2):
            bm.faces.new((A[j], B[j], B[j + 1], A[j + 1]))
        bm.faces.new((axe_bas, B[1], A[1]))
        bm.faces.new((axe_haut, A[-2], B[-2]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return objet("moulure", bm, sc, matiere("pierre"))


def de(sc):
    """Le dé de 55 mm : arêtes arrondies Rde, 21 calottes ; centré sur l'origine."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=C)
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=RDE, offset_type="OFFSET", segments=8, affect="EDGES", profile=0.5)
    o = objet("de", bm, sc, matiere("or", 0.35))
    # les calottes : des sphères à soustraire, portant la matière « point » (transférée aux faces creusées)
    sph = bmesh.new()
    for (n, u, v, pts) in FACES:
        n, u, v = Vector(n), Vector(u), Vector(v)
        for (pu, pv) in pts:
            centre = n * (C / 2 + U_CALOTTE) + u * pu + v * pv
            bmesh.ops.create_uvsphere(sph, u_segments=24, v_segments=12, radius=R_CALOTTE,
                                      matrix=Matrix.Translation(centre))
    outils = objet("tp_calottes", sph, sc, matiere("point", 0.5))
    b = o.modifiers.new("calottes", "BOOLEAN")
    b.operation, b.solver, b.object = "DIFFERENCE", "EXACT", outils
    b.material_mode = "TRANSFER"
    appliquer(o, b)
    bpy.data.objects.remove(outils, do_unlink=True)
    return o


def construire():
    # Dans Blender (le connecteur) : une scène à soi, celle de Pascal n'est jamais touchée. En module Python (bpy, sans
    # fenêtre) : la scène vide du module, nettoyée.
    precedente = bpy.context.window.scene if bpy.context.window else None
    if precedente:
        sc = bpy.data.scenes.get(SCENE) or bpy.data.scenes.new(SCENE)
        bpy.context.window.scene = sc
    else:
        sc = bpy.context.scene
    for o in list(sc.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    p = plinthe(sc)
    mo = moulure(sc)
    d = de(sc)
    # sur sa pointe : 45° autour de Z (la face devient un losange), puis la grande diagonale à la verticale
    d.matrix_world = Matrix.Rotation(math.atan(math.sqrt(2)), 4, "Y") @ Matrix.Rotation(math.radians(45), 4, "Z")
    monte = HAUT_SOCLE - PENETR + (C / 2 - RDE) * math.sqrt(3) + RDE
    d.matrix_world = Matrix.Translation((0, 0, monte)) @ d.matrix_world
    # l'empreinte : le socle se creuse à la forme de la pointe, 0,25 mm plus large tout autour
    bpy.context.view_layer.update()
    gabarit = d.copy()
    gabarit.data = d.data.copy()
    sc.collection.objects.link(gabarit)
    k = (C + 2 * JEU) / C
    gabarit.matrix_world = Matrix.Translation((0, 0, monte)) @ Matrix.Scale(k, 4) @ Matrix.Translation((0, 0, -monte)) @ d.matrix_world
    b = mo.modifiers.new("empreinte", "BOOLEAN")
    b.operation, b.solver, b.object = "DIFFERENCE", "EXACT", gabarit
    b.material_mode = "INDEX"
    appliquer(mo, b)
    while len(mo.data.materials) > 1:
        mo.data.materials.pop()
    for f in mo.data.polygons:
        f.material_index = 0
    me_g = gabarit.data
    bpy.data.objects.remove(gabarit, do_unlink=True)
    bpy.data.meshes.remove(me_g)
    # repères des pastilles, sur des faces que la vue de départ montre (côté −Y de Blender, face à la caméra)
    for nom, pos in (("plinthe", (0, -(M / 2), -HSOCLE / 2)), ("moulure", (0, -32.5, 10.0)),
                     ("de", (0, -C * 0.45, monte + C * 0.15))):
        e = bpy.data.objects.new("repere_" + nom, None)
        e.location = pos
        sc.collection.objects.link(e)
    # lisse, sauf aux arêtes vives (plus de 35°) : des sommets partagés, un fichier trois fois plus léger qu'en facettes
    for o in sc.objects:
        if o.type == "MESH":
            o.data.shade_smooth()
            o.data.set_sharp_from_angle(angle=math.radians(35))
    # du millimètre de Blender au mètre du glTF — après une mise à jour : la matrice d'un objet vide qu'on vient de
    # placer par `location` n'est pas encore calculée (les trois repères tombaient au même point)
    bpy.context.view_layer.update()
    for o in sc.objects:
        o.matrix_world = Matrix.Scale(MM, 4) @ o.matrix_world
    bpy.context.view_layer.update()
    for o in sc.objects:
        o.select_set(o.type == "MESH")
    chemin = os.path.join(SORTIE, "presse_papier.glb")
    bpy.ops.export_scene.gltf(filepath=chemin, export_format="GLB", use_active_scene=True, export_apply=True,
                              export_yup=True, export_materials="EXPORT", export_cameras=False, export_lights=False,
                              export_texcoords=False)
    noms = sorted(o.name for o in sc.objects)
    triangles = 0
    for o in sc.objects:
        if o.type == "MESH":
            o.data.calc_loop_triangles()
            triangles += len(o.data.loop_triangles)
    mesures = {"C": round(C, 3), "Hsocle": round(HSOCLE, 3), "Rsocle": round(RSOCLE, 3), "Rde": round(RDE, 3),
               "penetr": round(PENETR, 3), "monte": round(monte, 3), "triangles": triangles}
    if precedente:
        bpy.context.window.scene = precedente
    return chemin, os.path.getsize(chemin), noms, mesures


def menage():
    sc = bpy.data.scenes.get(SCENE)
    if sc:
        for o in list(sc.objects):
            bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.scenes.remove(sc)
    for m in list(bpy.data.materials):
        if m.name.startswith("tp_") and m.users == 0:
            bpy.data.materials.remove(m)


if __name__ == "__main__":
    print(construire())
