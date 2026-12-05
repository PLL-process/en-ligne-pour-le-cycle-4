# -*- coding: utf-8 -*-
"""atelier_blender.py — l'établi commun des objets 3D du site (skill threejs-objet-3d-pedagogique).

Né le 05/12/2026 pour la vague des objets 3D de l'audit « Ultra-premium total » (jardin, lampadaire, mBot2, station,
bornes, composants) : chaque objet n'écrit plus que SES pièces ; la matière, les formes simples, les repères des
pastilles, le lissage et l'export glTF sont ici, une fois.

    import sys; sys.path.insert(0, "<dépôt>/_outils/objet3d")
    from atelier_blender import Atelier
    A = Atelier({"bois": "#a0703c", "metal": "#9aa5b1"})       # couleurs = celles du schéma (n°120)
    bac = A.piece("bac")                                         # une pièce = un objet nommé du modèle
    bac.boite((0.6, 0.3, 0.2), (0, 0, 0.1), "bois", arrondi=0.01)
    A.repere("bac", (0, -0.15, 0.15))                            # où se pose la pastille (face vue au départ)
    A.exporter("/chemin/jardin.glb")

Unités : le mètre (celle du glTF). La vue commune estompe une pastille cachée à plus de 3 cm près : un objet minuscule
(un composant) se modélise AGRANDI, et la page le dit. Repère : Z en haut, l'avant de l'objet tourné vers −Y (il
devient +Z dans la vue, la direction de départ `[x, y, 1]` le montre).

Matières non métalliques (Metallic = 0) : un métal sans carte d'environnement sort noir. Chaque pièce est un maillage
FERMÉ (boîtes, cylindres et sphères pleins) : la coupe de la vue commune bouche et hachure la matière coupée.

Lancement : `python3 generer.py` avec le module bpy (`pip install bpy`, Blender 5.x) ; `import bpy` en premier.
"""
import math
import os

import bpy  # en premier : le module bpy rend bmesh et mathutils importables
import bmesh
from mathutils import Matrix, Vector

AXES = {"X": Matrix.Rotation(math.radians(90), 4, "Y"), "Y": Matrix.Rotation(math.radians(-90), 4, "X"),
        "Z": Matrix.Identity(4)}


def lineaire(hexa):
    """#rrggbb (sRGB, comme dans le schéma) → couleur linéaire de Blender."""
    c = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1.0]


def _vers(axe):
    """Matrice qui tourne l'axe Z vers `axe` ("X", "Y", "Z" ou un vecteur)."""
    if isinstance(axe, str):
        return AXES[axe]
    v = Vector(axe).normalized()
    return Vector((0, 0, 1)).rotation_difference(v).to_matrix().to_4x4()


class Piece:
    """Une pièce du modèle : un seul objet nommé, fait de formes simples, une matière par forme."""

    def __init__(self, atelier, nom):
        self.atelier, self.nom = atelier, nom
        self.bm = bmesh.new()
        self.matieres = []          # noms, dans l'ordre des emplacements

    def _index(self, matiere):
        if matiere not in self.matieres:
            self.matieres.append(matiere)
        return self.matieres.index(matiere)

    def _ajout(self, fabrique, matiere):
        self.bm.faces.ensure_lookup_table()
        avant = len(self.bm.faces)
        geo = fabrique()
        self.bm.faces.ensure_lookup_table()
        i = self._index(matiere)
        for f in self.bm.faces[avant:]:
            f.material_index = i
        return geo

    def boite(self, taille, centre, matiere, arrondi=0.0, tourne=None):
        """Pavé de `taille` (x, y, z) centré sur `centre` ; `arrondi` biseaute les arêtes ; `tourne` = (degrés, axe)."""
        def f():
            m = Matrix.Translation(centre)
            if tourne:
                m = m @ Matrix.Rotation(math.radians(tourne[0]), 4, tourne[1])
            m = m @ Matrix.Diagonal((*taille, 1))
            r = bmesh.ops.create_cube(self.bm, size=1.0, matrix=m)
            if arrondi > 0:
                vs = set(r["verts"])
                aretes = [e for e in self.bm.edges if e.verts[0] in vs and e.verts[1] in vs]
                bmesh.ops.bevel(self.bm, geom=aretes, offset=arrondi, segments=2, profile=0.5, affect="EDGES",
                                clamp_overlap=True)
            return r
        return self._ajout(f, matiere)

    def cylindre(self, rayon, hauteur, centre, matiere, axe="Z", segments=24, rayon2=None):
        """Cylindre plein (ou cône tronqué si `rayon2`) d'axe `axe`, centré sur `centre`."""
        def f():
            m = Matrix.Translation(centre) @ _vers(axe)
            return bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=segments, radius1=rayon,
                                         radius2=rayon if rayon2 is None else rayon2, depth=hauteur, matrix=m)
        return self._ajout(f, matiere)

    def sphere(self, rayon, centre, matiere, segments=16, aplati=1.0):
        def f():
            m = Matrix.Translation(centre) @ Matrix.Diagonal((1, 1, aplati, 1))
            return bmesh.ops.create_uvsphere(self.bm, u_segments=segments, v_segments=max(6, segments // 2),
                                             radius=rayon, matrix=m)
        return self._ajout(f, matiere)

    def tour(self, profil, centre, matiere, axe="Z", segments=32):
        """Pièce de révolution (pot, godet, dôme de DEL, coupelle) : le profil fermé [(r, z), …] tourne autour de
        l'axe. Un point sur l'axe (r = 0) ferme le solide ; un profil qui ne touche pas l'axe fait un anneau creux."""
        self.bm.verts.ensure_lookup_table()
        avant_v = len(self.bm.verts)

        def f():
            vs = [self.bm.verts.new((r, 0.0, z)) for r, z in profil]
            es = [self.bm.edges.new((vs[i], vs[(i + 1) % len(vs)])) for i in range(len(vs))]
            r = bmesh.ops.spin(self.bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi,
                               steps=segments, use_merge=True, use_duplicate=False)
            self.bm.verts.ensure_lookup_table()
            bmesh.ops.remove_doubles(self.bm, verts=[v for v in self.bm.verts[avant_v:] if abs(v.co.x) < 1e-7
                                                     and abs(v.co.y) < 1e-7], dist=1e-7)
            return r
        geo = self._ajout(f, matiere)
        self.bm.verts.ensure_lookup_table()
        vs = [v for v in self.bm.verts[avant_v:] if v.is_valid]
        bmesh.ops.transform(self.bm, matrix=Matrix.Translation(centre) @ _vers(axe), verts=vs)
        bmesh.ops.recalc_face_normals(self.bm, faces=list({f for v in vs for f in v.link_faces}))
        return geo

    def tube(self, points, rayon, matiere, segments=8):
        """Câble ou tuyau : un cylindre par tronçon, une sphère à chaque coude (chaque morceau reste fermé)."""
        for a, b in zip(points, points[1:]):
            a, b = Vector(a), Vector(b)
            d = b - a
            if d.length < 1e-6:
                continue
            self.cylindre(rayon, d.length, (a + b) / 2, matiere, axe=d, segments=segments)
        for p in points[1:-1]:
            self.sphere(rayon, p, matiere, segments=segments)

    def finir(self):
        o = self.atelier._objet(self)
        return o


class Atelier:
    def __init__(self, couleurs, rugosite=0.6, scene="objet3d_atelier"):
        self.couleurs, self.rugosite, self.nom_scene = couleurs, rugosite, scene
        self.pieces = []
        # Dans Blender avec fenêtre (le connecteur de Pascal) : une scène à soi, la sienne n'est jamais touchée.
        # En module Python (bpy, sans fenêtre) : la scène vide du module, nettoyée.
        self.precedente = bpy.context.window.scene if bpy.context.window else None
        if self.precedente:
            self.sc = bpy.data.scenes.get(scene) or bpy.data.scenes.new(scene)
            bpy.context.window.scene = self.sc
        else:
            self.sc = bpy.context.scene
        for o in list(self.sc.objects):
            bpy.data.objects.remove(o, do_unlink=True)

    def matiere(self, nom):
        m = bpy.data.materials.get("o3d_" + nom) or bpy.data.materials.new("o3d_" + nom)
        m.use_nodes = True
        p = m.node_tree.nodes.get("Principled BSDF")
        p.inputs["Base Color"].default_value = lineaire(self.couleurs[nom])
        p.inputs["Metallic"].default_value = 0.0
        p.inputs["Roughness"].default_value = self.rugosite
        return m

    def piece(self, nom):
        p = Piece(self, nom)
        self.pieces.append(p)
        return p

    def _objet(self, p):
        me = bpy.data.meshes.new("o3d_" + p.nom)
        p.bm.normal_update()
        p.bm.to_mesh(me)
        p.bm.free()
        o = bpy.data.objects.new(p.nom, me)
        self.sc.collection.objects.link(o)
        for nom in p.matieres:
            me.materials.append(self.matiere(nom))
        return o

    def repere(self, piece, position):
        """L'objet vide `repere_<pièce>` : la pastille s'y pose (sur une face que la vue de départ montre)."""
        e = bpy.data.objects.new("repere_" + piece, None)
        e.location = position
        self.sc.collection.objects.link(e)
        return e

    def exporter(self, chemin, angle_vif=35):
        """Finit les pièces, lisse (sauf arêtes vives), exporte en .glb (Y en haut). Rend un petit bilan."""
        for p in self.pieces:
            if p.bm.is_valid:
                p.finir()
        for o in self.sc.objects:
            if o.type == "MESH":
                o.data.shade_smooth()
                o.data.set_sharp_from_angle(angle=math.radians(angle_vif))
        bpy.context.view_layer.update()     # la matrice d'un objet vide placé par `location` n'est pas encore calculée
        os.makedirs(os.path.dirname(os.path.abspath(chemin)), exist_ok=True)
        bpy.ops.export_scene.gltf(filepath=chemin, export_format="GLB", use_active_scene=True, export_apply=True,
                                  export_yup=True, export_materials="EXPORT", export_cameras=False,
                                  export_lights=False, export_texcoords=False)
        triangles = 0
        for o in self.sc.objects:
            if o.type == "MESH":
                o.data.calc_loop_triangles()
                triangles += len(o.data.loop_triangles)
        bilan = {"fichier": chemin, "octets": os.path.getsize(chemin), "triangles": triangles,
                 "objets": sorted(o.name for o in self.sc.objects)}
        if self.precedente:
            bpy.context.window.scene = self.precedente
        return bilan
