# -*- coding: utf-8 -*-
"""Rendre un film 3D en images réalistes : Cycles (le moteur de Blender) suit chaque rayon de lumière.
    python3 realiste.py <pont> <sortie> [--images 12,300 | --de 0 --a 400] [--ech 16] [--w 960 --h 676]
    pip install bpy numpy          (Blender 5.3 ; les décors et matières photographiés : ACTIFS=<dossier>, tous CC0)
<pont> est écrit par pont.mjs : scene.json (formes, matières, décor) et etat.jsonl (une ligne par image : ce qui a bougé).
Sortie : <sortie>/00012.hdr (lumière brute ; melange.py en fait l'image du film). Interrompu ? Relancer : il reprend."""
import base64, json, math, os, pathlib, sys, time, warnings
warnings.filterwarnings("ignore")
import numpy as np
import bpy
from bpy_extras.anim_utils import action_ensure_channelbag_for_slot
from mathutils import Matrix, Vector

ACTIFS = pathlib.Path(os.environ.get("ACTIFS", "/home/claude/f3d/actifs3"))
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]      # « blender -b --python realiste.py -- … » marche aussi
opt = lambda n, d=None: a[a.index("--" + n) + 1] if "--" + n in a else d
PONT, OUT = map(pathlib.Path, a[:2])
OUT.mkdir(parents=True, exist_ok=True)
S = json.loads((PONT / "scene.json").read_text(encoding="utf-8"))
DEC, W, H = S.get("decor", {}), int(opt("w", S["w"])), int(opt("h", S["h"]))
ECH = float(DEC.get("echelle", 1.0))                       # combien d'unités du film pour 5 cm
hexa = lambda h: [((c / 12.92) if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in (int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))]

# ───────────── la scène vide ─────────────
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
racine = bpy.data.objects.new("racine", None)              # three.js a l'axe y vers le haut, Blender l'axe z : on couche toute la scène d'un quart de tour
racine.rotation_euler = (math.pi / 2, 0, 0)
sc.collection.objects.link(racine)


def poser(o):
    sc.collection.objects.link(o)
    o.parent = racine
    return o


def mat4(e):
    return Matrix([[e[0], e[4], e[8], e[12]], [e[1], e[5], e[9], e[13]], [e[2], e[6], e[10], e[14]], [e[3], e[7], e[11], e[15]]])


# ───────────── les matières ─────────────
_img = {}


def image(chemin, srgb=True):
    k = (str(chemin), srgb)
    if k not in _img:
        im = bpy.data.images.load(str(chemin))
        im.colorspace_settings.name = "sRGB" if srgb else "Non-Color"
        _img[k] = im
    return _img[k]


class Arbre:
    """Quelques raccourcis pour tisser une matière."""
    def __init__(s, m):
        m.use_nodes = True
        s.m, s.t = m, m.node_tree
        s.t.nodes.clear()
        s.fin = s.n("ShaderNodeOutputMaterial")
        s.b = s.n("ShaderNodeBsdfPrincipled", name="B")
        s.l(s.b, 0, s.fin, "Surface")
        s.rgb = s.n("ShaderNodeRGB", name="C")
        s.co = s.n("ShaderNodeTexCoord")

    def n(s, genre, **k):
        x = s.t.nodes.new(genre)
        for q, v in k.items():
            setattr(x, q, v)
        return x

    def l(s, x, i, y, j):
        s.t.links.new(x.outputs[i], y.inputs[j])

    def maison(s, nom, taille, coord="Object", etire=None):
        """Une petite texture d'usure (textures_maison.py), répétée sans raccord : `taille` en unités du film."""
        x = s.n("ShaderNodeTexImage", image=image(ACTIFS / "textures/maison" / (nom + ".png"), False))
        x.projection, x.projection_blend = "BOX", 0.15
        mp = s.n("ShaderNodeMapping"); k = 1 / (taille * ECH); mp.inputs["Scale"].default_value = [k * v for v in (etire or (1, 1, 1))]
        s.l(s.co, coord, mp, 0); s.l(mp, 0, x, 0)
        return x

    def bruit(s, echelle, detail=3.0, rug=0.55, coord="Object", etire=None):
        x = s.n("ShaderNodeTexNoise")
        x.inputs["Scale"].default_value = echelle / ECH
        x.inputs["Detail"].default_value = detail
        x.inputs["Roughness"].default_value = rug
        if etire:
            mp = s.n("ShaderNodeMapping")
            mp.inputs["Scale"].default_value = etire
            s.l(s.co, coord, mp, 0); s.l(mp, 0, x, "Vector")
        else:
            s.l(s.co, coord, x, "Vector")
        return x

    def etale(s, x, sortie, bas, haut, d0=0.3, d1=0.7):
        r = s.n("ShaderNodeMapRange")
        for q, v in (("From Min", d0), ("From Max", d1), ("To Min", bas), ("To Max", haut)):
            r.inputs[q].default_value = v
        s.l(x, sortie, r, "Value")
        return r

    def relief(s, x, sortie, force, distance, suite=None):
        r = s.n("ShaderNodeBump")
        r.inputs["Strength"].default_value = force
        r.inputs["Distance"].default_value = distance * ECH
        s.l(x, sortie, r, "Height")
        if suite:
            s.l(suite, 0, r, "Normal")
        return r

    def melange(s, mode="MIX", f=None):
        x = s.n("ShaderNodeMix", data_type="RGBA", blend_type=mode)
        if f is not None:
            x.inputs[0].default_value = f
        return x                                           # entrées 6 et 7, sortie 2

    def photo(s, dossier, taille, normale=0.6, uv=None, tourne=0.0):
        """Une matière photographiée (couleur, rugosité, relief) : `taille` = largeur de la photo, en unités du film."""
        D = ACTIFS / "textures" / dossier
        f = lambda *m: next((x for x in sorted(D.glob("*")) if any(q in x.name.lower() for q in m)), None)
        mp = s.n("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1 / taille,) * 3
        mp.inputs["Rotation"].default_value = (0, 0, tourne)
        s.l(s.co, uv or "Object", mp, 0)
        out = {}
        for q, x, srgb in (("c", f("_color", "_diff", "basecolor"), True), ("r", f("_rough", "roughness"), False), ("n", f("_nor"), False)):
            if x is None:
                continue
            t = s.n("ShaderNodeTexImage", image=image(x, srgb))
            if not uv:
                t.projection, t.projection_blend = "BOX", 0.25
            s.l(mp, 0, t, 0)
            out[q] = t
        if "n" in out:
            nm = s.n("ShaderNodeNormalMap")
            nm.inputs["Strength"].default_value = normale
            s.l(out["n"], 0, nm, "Color")
            out["nm"] = nm
        return out


def moyenne(chemin):
    """La couleur moyenne d'une photo, en lumière (pour la teinter sans l'assombrir)."""
    im = image(chemin)
    px = np.empty(im.size[0] * im.size[1] * 4, dtype=np.float32)
    im.pixels.foreach_get(px)
    c = px.reshape(-1, 4)[::97, :3]
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return c.mean(0)


def tex(A, d, cle, coord="UV"):
    """Une image venue du film (écran, carte dessinée, meuble)."""
    q = d.get("i_" + cle)
    if not q:
        return None
    t = A.n("ShaderNodeTexImage", name="I_" + cle, image=image(PONT / "images" / ("%s_%s.png" % (q["i"], q["v"])), bool(q["srgb"])))
    mp = A.n("ShaderNodeMapping")
    sx, sy = q["r"]
    mp.inputs["Scale"].default_value = (sx, -sy if q["inv"] else sy, 1)
    mp.inputs["Location"].default_value = (q["o"][0], (1 - q["o"][1]) if q["inv"] else q["o"][1], 0)
    A.l(A.co, coord, mp, 0); A.l(mp, 0, t, 0)
    return t


def ombre_claire(A):
    """Un verre laisse passer la lumière : sans cela, ce qu'il contient reste dans le noir (caustiques coupées)."""
    ch, tr, mx = A.n("ShaderNodeLightPath"), A.n("ShaderNodeBsdfTransparent"), A.n("ShaderNodeMixShader")
    tr.inputs[0].default_value = (0.94, 0.95, 0.96, 1)
    A.l(ch, "Is Shadow Ray", mx, 0); A.l(A.b, 0, mx, 1); A.l(tr, 0, mx, 2); A.l(mx, 0, A.fin, "Surface")


def tisser(m, d):
    A, b, g = Arbre(m), None, d["genre"]
    b = A.b
    E = b.inputs
    E["Roughness"].default_value = d["r"]
    E["Metallic"].default_value = d["m"]
    E["IOR"].default_value = 1.47
    carte = tex(A, d, "map")
    couleur = (A.rgb, 0)
    if carte and g not in ("bois", "terre"):
        x = A.melange("MULTIPLY", 1.0)
        A.l(A.rgb, 0, x, 6); A.l(carte, 0, x, 7)
        couleur = (x, 2)
    salir = 0.012 + 0.12 * min(1.0, 2 * float(np.dot(d["c"], (0.2126, 0.7152, 0.0722))))        # la poussière se voit vite sur du noir : très peu
    if d.get("vc"):                                                     # une couleur par sommet (terre qui se mouille, feuilles qui sèchent)
        q, x = A.n("ShaderNodeVertexColor", layer_name="Col"), A.melange("MULTIPLY", 1.0)
        A.l(couleur[0], couleur[1], x, 6); A.l(q, 0, x, 7); couleur = (x, 2)
    grand = lambda: A.maison("usure", 4.0)                              # les grandes taches d'usure, de doigts, de poussière
    if g == "plastique":
        n, f = grand(), A.maison("grain", 0.9)
        A.l(A.etale(n, 0, max(0.06, d["r"] - 0.1), min(1, d["r"] + 0.14)), 0, b, "Roughness")
        x = A.melange("MIX"); A.l(A.etale(n, 0, 0.0, salir), 0, x, 0); A.l(*couleur, x, 6); x.inputs[7].default_value = (0.3, 0.28, 0.26, 1); A.l(x, 2, b, "Base Color")
        A.l(A.relief(f, 0, 0.10, 0.004), 0, b, "Normal")
    elif g in ("metal", "anodise"):
        n, f = grand(), A.maison("sable", 0.55) if g == "anodise" else A.maison("brosse", 1.6)
        E["Metallic"].default_value = 0.88 if g == "anodise" else 1.0
        A.l(A.etale(n, 0, max(0.08, d["r"] - (0.05 if g == "anodise" else 0.03)), min(1, d["r"] + (0.1 if g == "anodise" else 0.05))), 0, b, "Roughness")
        A.l(*couleur, b, "Base Color")
        A.l(A.relief(f, 0, 0.10 if g == "anodise" else 0.035, 0.003), 0, b, "Normal")
    elif g == "peint":
        n, f = grand(), A.maison("grain", 2.2)
        A.l(A.etale(n, 0, max(0.1, d["r"] - 0.08), min(1, d["r"] + 0.16)), 0, b, "Roughness")
        x = A.melange("MIX"); A.l(A.etale(n, 0, 0.0, 0.12), 0, x, 0); A.l(*couleur, x, 6); x.inputs[7].default_value = (0.35, 0.33, 0.3, 1); A.l(x, 2, b, "Base Color")
        A.l(A.relief(f, 0, 0.03, 0.006), 0, b, "Normal"); E["Coat Weight"].default_value = 0.35; E["Coat Roughness"].default_value = 0.2; E["Metallic"].default_value = 0.0
    elif g == "caoutchouc":
        n, f = grand(), A.maison("grain", 1.1)
        haut = A.n("ShaderNodeSeparateXYZ"); geo = A.n("ShaderNodeNewGeometry"); A.l(geo, "Normal", haut, 0)
        p = A.n("ShaderNodeMath", operation="MULTIPLY"); A.l(A.etale(haut, 2, 0.02, 0.11, -0.2, 1.0), 0, p, 0); A.l(A.etale(n, 0, 0.1, 1.0), 0, p, 1)
        x = A.melange("MIX"); A.l(p, 0, x, 0); A.l(*couleur, x, 6); x.inputs[7].default_value = (0.19, 0.17, 0.15, 1); A.l(x, 2, b, "Base Color")
        A.l(A.etale(n, 0, 0.62, 0.9), 0, b, "Roughness"); A.l(A.relief(f, 0, 0.12, 0.006), 0, b, "Normal"); E["Specular IOR Level"].default_value = 0.42
    elif g in ("verre", "coque"):                                       # coque : une paroi mince et creuse (boîtier transparent)
        A.l(*couleur, b, "Base Color"); E["Transmission Weight"].default_value = 1.0; E["Metallic"].default_value = 0
        n = grand(); A.l(A.etale(n, 0, max(0.0, d["r"] - 0.02), d["r"] + 0.05), 0, b, "Roughness")
        E["IOR"].default_value = 1.5
        if g == "coque" or d.get("fin", 1):
            try: E["Thin Wall"].default_value = True
            except Exception: pass
        ombre_claire(A)
    elif g == "eau":                                                    # l'eau n'est presque pas bleue : juste une pointe, pour qu'on la reconnaisse
        x = A.melange("MIX", d.get("teinte", 0.3)); x.inputs[6].default_value = (0.93, 0.97, 1.0, 1); A.l(*couleur, x, 7); A.l(x, 2, b, "Base Color"); E["Transmission Weight"].default_value = 0.92; E["Roughness"].default_value = 0.02; E["IOR"].default_value = 1.33
        f = A.maison("usure", 1.6); A.l(A.relief(f, 0, 0.15, 0.02), 0, b, "Normal"); ombre_claire(A)
    elif g == "asphalte":                                               # le bitume : un grain serré, des plaques un peu plus claires, aucun reflet
        n, f = A.maison("usure", 60.0), A.maison("sable", 1.6); x = A.melange("MULTIPLY", 1.0); A.l(*couleur, x, 6); A.l(A.etale(n, 0, 0.8, 1.2), 0, x, 7); y = A.melange("MULTIPLY", 1.0); A.l(x, 2, y, 6); A.l(A.etale(f, 0, 0.55, 1.5, 0.2, 0.8), 0, y, 7); A.l(y, 2, b, "Base Color")
        E["Roughness"].default_value = 0.88; A.l(A.relief(f, 0, 0.5, 0.05), 0, b, "Normal")
    elif g == "herbe":                                                  # une pelouse photographiée, vue de dessus
        mp = A.n("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (math.pi / 2, 0, 0); mp.inputs["Scale"].default_value = (1 / (32 * ECH),) * 3; A.l(A.co, "Object", mp, 0); D = ACTIFS / "textures/ambientcg512"
        c, r = A.n("ShaderNodeTexImage", image=image(D / "grass-color.jpg")), A.n("ShaderNodeTexImage", image=image(D / "grass-normal.jpg", False)); A.l(mp, 0, c, 0); A.l(mp, 0, r, 0); n = A.maison("usure", 300.0); x = A.melange("MULTIPLY", 1.0); A.l(c, 0, x, 6); A.l(A.etale(n, 0, 0.72, 1.25), 0, x, 7); A.l(x, 2, b, "Base Color"); E["Roughness"].default_value = 0.95; A.l(A.relief(r, 0, 0.8, 0.3), 0, b, "Normal")
    elif g in ("bois", "terre", "carton", "tissu", "beton"):
        doss, t, nf = {"bois": ("Wood027_2K-JPG", 7.0, 0.8), "terre": ("forrest_ground_03_2k_jpg", 9.0, 1.4), "carton": ("ambientcg512", 5.0, 0.35), "tissu": ("Fabric026_2K-JPG", 4.0, 0.8), "beton": ("sandstone_cracks_2k_jpg", 14.0, 0.5)}[g]
        doss, t = d.get("photo", doss), d.get("pas", t)
        if g == "carton":
            D = ACTIFS / "textures/ambientcg512"; mp = A.n("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / (t * ECH),) * 3; A.l(A.co, "Object", mp, 0)
            ph = {}
            for q, f0, srgb in (("c", "paper-color.jpg", True), ("n", "paper-normal.jpg", False)):
                ph[q] = A.n("ShaderNodeTexImage", image=image(D / f0, srgb)); ph[q].projection, ph[q].projection_blend = "BOX", 0.2; A.l(mp, 0, ph[q], 0)
            nm = A.n("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nf; A.l(ph["n"], 0, nm, "Color"); ph["nm"] = nm; moy = moyenne(D / "paper-color.jpg")
            fib = A.maison("brosse", 1.5); cann = A.n("ShaderNodeTexWave", wave_type="BANDS", bands_direction="Z"); cann.inputs["Scale"].default_value = 2.6 / ECH; cann.inputs["Distortion"].default_value = 0.35; A.l(A.co, "Object", cann, "Vector")
            rel = A.relief(cann, 1, 0.10, 0.012, A.relief(fib, 0, 0.10, 0.006, ph["nm"]))
        else:
            ph = A.photo(doss, t * ECH, nf); moy = moyenne(ph["c"].image.filepath_raw); fib = None; rel = ph.get("nm")
        x = A.melange("MULTIPLY", 1.0); A.l(ph["c"], 0, x, 6); A.l(*couleur, x, 7); y = A.melange("DIVIDE", 1.0); A.l(x, 2, y, 6); y.inputs[7].default_value = (*[float(max(v, 0.02)) for v in moy], 1)
        n = grand(); z = A.melange("MULTIPLY", 1.0); A.l(y, 2, z, 6); r = A.etale(n, 0, 0.78, 1.12); A.l(r, 0, z, 7); A.l(z, 2, b, "Base Color")
        if fib:
            q = A.melange("MULTIPLY", 1.0); A.l(z, 2, q, 6); A.l(A.etale(fib, 0, 0.84, 1.1), 0, q, 7); A.l(q, 2, b, "Base Color")
        if "r" in ph: A.l(ph["r"], 0, b, "Roughness")
        else: E["Roughness"].default_value = 0.88
        if rel: A.l(rel, 0, b, "Normal")
    elif g == "ecran":
        E["Roughness"].default_value = 0.12; b.inputs["Base Color"].default_value = (0.004, 0.005, 0.007, 1)
        A.l(*couleur, b, "Emission Color"); E["Emission Strength"].default_value = d.get("gain", 1.5)
    elif g == "lumiere":
        A.l(*couleur, b, "Emission Color"); E["Emission Strength"].default_value = d.get("gain", 1.0); b.inputs["Base Color"].default_value = (0, 0, 0, 1)
    elif g == "pcb":
        n = grand(); A.l(A.etale(n, 0, 0.26, 0.4), 0, b, "Roughness"); A.l(*couleur, b, "Base Color"); E["Coat Weight"].default_value = 0.4
        if carte: A.l(A.relief(carte, 0, 0.12, 0.004), 0, b, "Normal")
    elif g == "feuille":                                                # une nervure claire, des côtés, et la lumière qui la traverse
        uv = A.n("ShaderNodeSeparateXYZ"); A.l(A.co, "UV", uv, 0); v = A.n("ShaderNodeMath", operation="ABSOLUTE"); A.l(uv, 1, v, 0)
        s1 = A.n("ShaderNodeMath", operation="MULTIPLY_ADD"); A.l(v, 0, s1, 0); s1.inputs[1].default_value = -0.16; A.l(uv, 0, s1, 2); s2 = A.n("ShaderNodeMath", operation="MULTIPLY"); A.l(s1, 0, s2, 0); s2.inputs[1].default_value = 7 * 2 * math.pi; s3 = A.n("ShaderNodeMath", operation="SINE"); A.l(s2, 0, s3, 0)
        ner = A.n("ShaderNodeMath", operation="MAXIMUM"); A.l(A.etale(s3, 0, 0.0, 0.5, 0.9, 1.0), 0, ner, 0); A.l(A.etale(v, 0, 1.0, 0.0, 0.02, 0.07), 0, ner, 1)
        n = A.maison("usure", 1.2); x = A.melange("MULTIPLY", 1.0); A.l(*couleur, x, 6); A.l(A.etale(n, 0, 0.72, 1.25), 0, x, 7); y = A.melange("MIX"); q = A.n("ShaderNodeMath", operation="MULTIPLY"); A.l(ner, 0, q, 0); q.inputs[1].default_value = 0.3; A.l(q, 0, y, 0); A.l(x, 2, y, 6); y.inputs[7].default_value = (0.62, 0.72, 0.36, 1); A.l(y, 2, b, "Base Color")
        E["Roughness"].default_value = 0.42; A.l(A.relief(ner, 0, 0.35, 0.01), 0, b, "Normal"); tr, mx = A.n("ShaderNodeBsdfTranslucent"), A.n("ShaderNodeMixShader"); cl = A.melange("MULTIPLY", 1.0); A.l(y, 2, cl, 6); cl.inputs[7].default_value = (1.5, 1.6, 0.7, 1); A.l(cl, 2, tr, 0); mx.inputs[0].default_value = 0.38; A.l(A.b, 0, mx, 1); A.l(tr, 0, mx, 2); A.l(mx, 0, A.fin, "Surface")
    elif g == "peau":                                                   # la lumière entre un peu dans la peau : sans cela, un visage paraît en plastique
        A.l(*couleur, b, "Base Color"); E["Subsurface Weight"].default_value = 0.16; E["Subsurface Radius"].default_value = (1.0, 0.35, 0.2); E["Subsurface Scale"].default_value = 0.25 * ECH; E["Roughness"].default_value = 0.52; E["Specular IOR Level"].default_value = 0.4
    else:                                                               # meuble, objet à images, autocollant, matière simple
        A.l(*couleur, b, "Base Color")
        for q, port, canal in (("rug", "Roughness", 1), ("met", "Metallic", 2)):
            t = tex(A, d, q)
            if t: s_ = A.n("ShaderNodeSeparateColor"); A.l(t, 0, s_, 0); A.l(s_, canal, b, port)
        if g == "mat": f = A.maison("grain", 0.9); A.l(A.relief(f, 0, 0.08, 0.006), 0, b, "Normal")
    t = tex(A, d, "normal")
    if t: nm = A.n("ShaderNodeNormalMap"); A.l(t, 0, nm, "Color"); A.l(nm, 0, b, "Normal")
    if d.get("ta") and carte:                                           # cheveux, cils : la photo dit où c'est transparent
        q = A.n("ShaderNodeMath", operation="MULTIPLY", name="OP"); A.l(carte, 1, q, 0); q.inputs[1].default_value = d["o"]; A.l(q, 0, b, "Alpha")
        if d.get("vc"): s_ = A.n("ShaderNodeMath", operation="MULTIPLY"); v_ = A.n("ShaderNodeVertexColor", layer_name="Col"); A.l(q, 0, s_, 0); A.l(v_, 1, s_, 1); A.l(s_, 0, b, "Alpha")          # la craquelure s'efface quand la terre boit
    if d.get("cul"):                                                    # surface ouverte : on ne la voit que d'un côté
        geo, tr, mx = A.n("ShaderNodeNewGeometry"), A.n("ShaderNodeBsdfTransparent"), A.n("ShaderNodeMixShader"); v = [A.b, tr] if d["cul"] > 0 else [tr, A.b]
        A.l(geo, "Backfacing", mx, 0); A.l(v[0], 0, mx, 1); A.l(v[1], 0, mx, 2); A.l(mx, 0, A.fin, "Surface")
    if d.get("coupe") and carte: s_ = A.n("ShaderNodeMath", operation="GREATER_THAN"); s_.inputs[1].default_value = d["coupe"]; A.l(carte, 1, s_, 0); A.l(s_, 0, b, "Alpha")
    regler(m, d)


def regler(m, d):
    """Ce qui change d'une image à l'autre : couleur, lumière, transparence."""
    t = m.node_tree.nodes
    t["C"].outputs[0].default_value = (*d["c"], 1)
    b = t["B"].inputs
    if not b["Alpha"].is_linked: b["Alpha"].default_value = d["o"] if d["genre"] not in ("verre", "coque", "eau") else d.get("vk", 1.0)
    if "OP" in t: t["OP"].inputs[1].default_value = d["o"]
    if d["genre"] in ("ecran", "lumiere"): return
    e = d.get("e") or [0, 0, 0]
    f = max(e)
    b["Emission Color"].default_value = (*([v / f for v in e] if f > 1e-5 else [0, 0, 0]), 1)
    b["Emission Strength"].default_value = f * d.get("gain", 5.0 if d["genre"] == "lueur" else 1.0)


MATS = {}


def matiere(k, d):
    vieux = MATS.get(k)
    sig = json.dumps({q: v for q, v in d.items() if q not in ("c", "e", "o", "vk")}, sort_keys=True)
    if vieux and vieux[1] == sig:
        regler(vieux[0], d)
        return
    if vieux and "i_map" in d and json.dumps({q: v for q, v in d.items() if q not in ("c", "e", "o", "vk", "i_map")}, sort_keys=True) == vieux[2]:      # l'écran a changé d'image
        q = d["i_map"]; vieux[0].node_tree.nodes["I_map"].image = image(PONT / "images" / ("%s_%s.png" % (q["i"], q["v"])), bool(q["srgb"])); regler(vieux[0], d); vieux[1] = sig
        return
    m = vieux[0] if vieux else bpy.data.materials.new(k)
    tisser(m, d)
    MATS[k] = [m, sig, json.dumps({q: v for q, v in d.items() if q not in ("c", "e", "o", "vk", "i_map")}, sort_keys=True)]


# ───────────── les formes ─────────────
lire = lambda s, t, n=None: None if s is None else (np.frombuffer(base64.b64decode(s), dtype=t) if n is None else np.frombuffer(base64.b64decode(s), dtype=t).reshape(-1, n))
FORMES, OBJ, BRUT, CHAIR, OS, FORMABLE = {}, {}, {}, {}, {}, {}


def maillage(nom, pos, nor, uv, idx, gr=None, col=None):
    me = bpy.data.meshes.new(nom)
    n = len(idx)
    me.vertices.add(len(pos)); me.vertices.foreach_set("co", pos.astype(np.float32).ravel())
    me.loops.add(n * 3); me.loops.foreach_set("vertex_index", idx.astype(np.int32).ravel())
    me.polygons.add(n); me.polygons.foreach_set("loop_start", np.arange(0, n * 3, 3, dtype=np.int32))
    if gr is not None: me.polygons.foreach_set("material_index", gr)
    if uv is not None: me.uv_layers.new(name="UVMap").data.foreach_set("uv", uv[idx.ravel()].astype(np.float32).ravel())
    if col is not None: me.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="POINT").data.foreach_set("color", (col if col.shape[1] == 4 else np.c_[col, np.ones(len(col))]).astype(np.float32).ravel())
    me.update(calc_edges=True)
    if nor is not None and len(nor) == len(pos):
        L = np.linalg.norm(nor, axis=1, keepdims=True); me.normals_split_custom_set_from_vertices((nor / np.maximum(L, 1e-9)).astype(np.float32))
    return me


def forme(k, d):
    pos, nor, uv, col = lire(d["p"], np.float32, 3), lire(d["n"], np.float32, 3), lire(d["u"], np.float32, 2), lire(d.get("c"), np.float32, d.get("cn", 3))
    idx = lire(d["i"], np.uint32, 3) if d["i"] else np.arange(len(pos), dtype=np.uint32).reshape(-1, 3)
    gr = None
    if d.get("gr"):
        gr = np.zeros(len(idx), dtype=np.int32)
        for a0, n, mi in d["gr"]: gr[a0 // 3:(a0 + n) // 3] = mi or 0
    BRUT[k] = (pos, nor, uv, idx, gr, col)
    if d.get("mp"): FORMABLE[k] = [(lire(p_, np.float32, 3) - pos, lire(n_, np.float32, 3) - nor) for p_, n_ in zip(d["mp"], d["mn"])]
    if d.get("si"): CHAIR[k] = (np.c_[pos, np.ones(len(pos), np.float32)], nor, lire(d["si"], np.uint16, 4).astype(np.int64), lire(d["sw"], np.float32, 4))
    vieux = FORMES.get(k)
    FORMES[k] = maillage(k, pos, nor, uv, idx, gr, col)
    for o in OBJ.values():
        if o["f"] == k and not o["inst"]: o["o"].data = FORMES[k]; habiller(o)
    if vieux: bpy.data.meshes.remove(vieux)


def bouger_chair(os_):
    """Une personne : chaque point de la peau et des vêtements suit les os dont il dépend."""
    OS.update({k: lire(v, np.float32).reshape(-1, 4, 4) for k, v in os_.items()})
    for o in OBJ.values():
        if o.get("sk") not in os_ or o["o"] is None or o["o"].hide_render: continue
        P, N, I, W = CHAIR[o["f"]]; M = np.einsum("vj,vjab->vab", W, OS[o["sk"]][I]); me = o["o"].data; me.vertices.foreach_set("co", np.einsum("va,vab->vb", P, M)[:, :3].astype(np.float32).ravel())
        n = np.einsum("va,vab->vb", N, M[:, :3, :3]); me.normals_split_custom_set_from_vertices((n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)).astype(np.float32)); me.update()


def deformer(o, w):
    """Une feuille qui fane : la même forme, plus ou moins poussée vers une autre. Chaque pièce garde la sienne."""
    if not o.get("mo"): o["o"].data = o["o"].data.copy(); habiller(o)
    pos, nor = BRUT[o["f"]][0].copy(), BRUT[o["f"]][1].copy()
    for q, (dp, dn) in zip(w, FORMABLE[o["f"]]): pos += q * dp; nor += q * dn
    me = o["o"].data; me.vertices.foreach_set("co", pos.astype(np.float32).ravel()); me.normals_split_custom_set_from_vertices((nor / np.maximum(np.linalg.norm(nor, axis=1, keepdims=True), 1e-9)).astype(np.float32)); me.update(); o["mo"] = w


def semer(k, im, ic=None):
    """Des centaines d'exemplaires (herbe, feuilles, crampons) : une seule forme, multipliée."""
    pos, nor, uv, idx, gr, col = BRUT[k]
    M = im.reshape(-1, 4, 4); n, v = len(M), len(pos)
    P = np.einsum("vj,njk->nvk", np.c_[pos, np.ones(v)], M)[:, :, :3].reshape(-1, 3)
    N = None if nor is None else np.einsum("vj,njk->nvk", nor, M[:, :3, :3]).reshape(-1, 3)
    return maillage(k + "_semis", P, N, None if uv is None else np.tile(uv, (n, 1)), (idx[None] + (np.arange(n) * v)[:, None, None]).reshape(-1, 3), None if gr is None else np.tile(gr, n), None if col is None and ic is None else (np.ones((n * v, 3)) if col is None else np.tile(col, (n, 1))) * (1 if ic is None else np.repeat(ic.reshape(-1, 3)[:n], v, axis=0)))


def habiller(o):
    me = o["o"].data
    noms = [MATS[k][0] for k in o["m"]]
    if [x for x in me.materials] != noms:
        me.materials.clear(); [me.materials.append(x) for x in noms]; gr = BRUT[o["f"]][4]
        if gr is not None and len(me.polygons) % len(gr) == 0: me.polygons.foreach_set("material_index", np.tile(gr, len(me.polygons) // len(gr)))      # vider la liste remet toutes les faces à la première matière
    for i, x in enumerate(noms):                                        # deux objets peuvent partager une forme sans partager la matière
        o["o"].material_slots[i].link = "OBJECT"; o["o"].material_slots[i].material = x


AVANT, APRES = 1 - 0.275, 1 + 0.275                                     # l'obturateur est ouvert 55 % du temps d'une image


def bouger(o, m0, m1):
    """Deux positions, au début et à la fin de l'ouverture : le flou de mouvement d'une vraie caméra."""
    if m1 is None and "fc" not in o: o["o"].matrix_basis = m0; return
    if "fc" not in o:
        x = o["o"]; x.rotation_mode = "QUATERNION"; act = bpy.data.actions.new(x.name); ad = x.animation_data_create(); ad.action = act
        sl = act.slots.new(id_type="OBJECT", name=x.name) if not act.slots else act.slots[0]; ad.action_slot = sl; cb = action_ensure_channelbag_for_slot(act, sl); o["fc"] = []
        for ch, n in (("location", 3), ("rotation_quaternion", 4), ("scale", 3)):
            for i in range(n):
                f = cb.fcurves.new(ch, index=i); f.keyframe_points.add(2)
                for p in f.keyframe_points: p.interpolation = "LINEAR"
                o["fc"].append(f)
    m1 = m0 if m1 is None else m1
    l0, q0, s0 = m0.decompose(); l1, q1, s1 = m1.decompose()
    if q0.dot(q1) < 0: q1 = -q1
    for f, u, v in zip(o["fc"], (*l0, *q0, *s0), (*l1, *q1, *s1)):
        f.keyframe_points[0].co = (AVANT, u); f.keyframe_points[1].co = (APRES, v); f.update()
    o["o"].matrix_basis = m0.lerp(m1, 0.5); o["o"].animation_data.action.update_tag()


def objet(k, d):
    o = OBJ.get(k)
    if d == 0:
        if o: o["o"].hide_render = True
        return
    if not o: o = OBJ[k] = {"o": None, "f": None, "m": [], "inst": None}
    neuf = o["o"] is None
    if d.get("inst") and not d.get("im") and not o["inst"]: raise SystemExit("✘ %s : une pièce répétée arrive sans la place de ses exemplaires (elle serait dessinée une seule fois, à l'origine)" % k)
    if d.get("im"):
        me = semer(d["f"], lire(d["im"], np.float32), lire(d.get("ic"), np.float32)); vieux = None if neuf else o["o"].data
        if neuf: o["o"] = poser(bpy.data.objects.new(k, me))
        else:
            o["o"].data = me
            if o["inst"]: bpy.data.meshes.remove(vieux)
        o["inst"] = d["inst"]
    elif neuf: o["o"] = poser(bpy.data.objects.new(k, FORMES[d["f"]]))
    elif o["f"] != d["f"] and not o["inst"]: o["o"].data = FORMES[d["f"]]
    if neuf or o["f"] != d["f"] or o["m"] != d["m"] or d.get("im"): o["f"], o["m"] = d["f"], d["m"]; habiller(o)
    if d.get("fl") and not o["o"].data.get("plat"): o["o"].data.shade_flat(); o["o"].data["plat"] = 1
    if d.get("mo") and o.get("mo") != d["mo"]: deformer(o, d["mo"])
    if d.get("sk"):
        if o["o"].hide_render and o.get("sk") in OS: o["o"].hide_render = False; bouger_chair({o["sk"]: base64.b64encode(OS[o["sk"]].tobytes()).decode()})
        o["sk"] = d["sk"]
    o["o"].hide_render = False
    o["o"].visible_shadow = bool(d["om"]); o["m0"], o["m1"] = mat4(d["w"]), mat4(d["w2"]) if d["w2"] else None
    if neuf or "coins" not in o: B = [Vector(c) for c in o["o"].bound_box]; o["coins"] = [B[0], B[6], B[1], B[7]]
    bouger(o, mat4(d["w"]), mat4(d["w2"]) if d["w2"] else None)


LAMPES = {}


def lampe(k, d):
    o = LAMPES.get(k)
    if d == 0:
        if o: o.hide_render = True
        return
    if not o:
        l = bpy.data.lights.new(k, "SPOT" if d["t"] == "spot" else "POINT"); o = LAMPES[k] = poser(bpy.data.objects.new(k, l))
    o.hide_render = False; l = o.data; l.color = [min(1, v) for v in d["c"]]; l.energy = d["f"] * 12.0 * DEC.get("lampes_gain", 1.0); l.shadow_soft_size = d["ray"] or 0.05
    p = Vector((d["w"][12], d["w"][13], d["w"][14])); o.location = p
    if d["t"] == "spot": l.spot_size, l.spot_blend = min(3.1, 2 * d["a"]), max(0.02, d["p"]); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (Vector(d["y"]) - p).to_track_quat("-Z", "Y")


# ───────────── le décor : une vraie pièce, un vrai ciel, un vrai sol (photographiés) ─────────────
mix_ = lambda u, v, k: u + (v - u) * k
CIEL = {"fonds": [], "expo": 1.0}


def ciel(d):
    """Le soleil du film (il tourne, il baisse), la lumière du ciel (`j`), la nuit (`n`)."""
    if CIEL.get("soleil") and CIEL["soleil"][1].get("film"):
        o, s = CIEL["soleil"]; f = max(d["c"]); o.rotation_quaternion = (-Vector(d["d"])).to_track_quat("-Z", "Y"); o.data.energy = f * s.get("gain", 1.0); o.data.color = [v / f for v in d["c"]] if f > 1e-4 else (1, 1, 1); o.hide_render = f < 1e-3
    for x, f in CIEL["fonds"]: x.inputs[1].default_value = f * mix_(d["j"], 1.0, d["n"] if "nuit" in CIEL else 0.0)
    if "nuit" in CIEL: CIEL["nuit"].default_value = d["n"]


def azimut(im):
    """De quel côté de la photo se trouve sa lumière la plus vive (le soleil, une fenêtre) : un angle autour de la verticale."""
    w, h = im.size; px = np.empty(w * h * 4, dtype=np.float32); im.pixels.foreach_get(px); y = px.reshape(h, w, 4)[h // 2:, :, :3].max(2); k = max(1, w // 128); y = y[: y.shape[0] // k * k, : w // k * k].reshape(-1, k, w // k, k).mean((1, 3)); return (0.5 - (np.unravel_index(y.argmax(), y.shape)[1] + 0.5) / y.shape[1]) * 2 * math.pi


def decor():
    w = bpy.data.worlds.new("lieu"); sc.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new
    fin, fond = N("ShaderNodeOutputWorld"), N("ShaderNodeBackground"); L(fond.outputs[0], fin.inputs[0]); fond.inputs[1].default_value = DEC.get("force", 1.0)
    env = DEC.get("env", "colorful_studio_1k.hdr"); co, mp, im = N("ShaderNodeTexCoord"), N("ShaderNodeMapping"), N("ShaderNodeTexEnvironment")
    im.image = bpy.data.images.load(str(ACTIFS / "hdri" / env)); im.interpolation = "Cubic"; ang = DEC.get("tourne", 0)
    if ang == "soleil":                                                                             # le soleil de la photo du lieu, du même côté que celui du film
        d = DEC.get("soleil", {}).get("dir"); d = d if d else json.loads((PONT / "etat.jsonl").open(encoding="utf-8").readline())["ciel"]["d"]; ang = math.degrees(azimut(im.image) - math.atan2(-d[2], d[0]))
    mp.inputs["Rotation"].default_value = (0, 0, math.radians(ang)); L(co.outputs["Generated"], mp.inputs[0]); L(mp.outputs[0], im.inputs[0]); jour = im.outputs[0]
    if DEC.get("plafond"):                                                                          # le soleil de la photo s'efface (il ne bouge pas) : celui du film prend sa place
        q = N("ShaderNodeVectorMath"); q.operation = "MINIMUM"; q.inputs[1].default_value = (DEC["plafond"],) * 3; L(jour, q.inputs[0]); jour = q.outputs[0]
    L(jour, fond.inputs[0])
    if DEC.get("fond", 1.0) != 1.0 or DEC.get("teinte_fond"):                                       # ce que voit la caméra, réglé à part de ce qui éclaire
        f2, ch, mx = N("ShaderNodeBackground"), N("ShaderNodeLightPath"), N("ShaderNodeMixShader"); f2.inputs[1].default_value = DEC.get("force", 1.0) * DEC.get("fond", 1.0); L(jour, f2.inputs[0]); L(ch.outputs["Is Camera Ray"], mx.inputs[0]); L(fond.outputs[0], mx.inputs[1]); L(f2.outputs[0], mx.inputs[2]); L(mx.outputs[0], fin.inputs[0])
    w.cycles.sampling_method = "MANUAL"; w.cycles.sample_map_resolution = 1024
    CIEL["fonds"] = [(x, DEC.get("force", 1.0) * (1.0 if x is fond else DEC.get("fond", 1.0))) for x in t.nodes if x.bl_idname == "ShaderNodeBackground"]
    if DEC.get("env2"):                                                                             # le même lieu, la nuit : on passe de l'un à l'autre
        im2, mx = N("ShaderNodeTexEnvironment"), N("ShaderNodeMixRGB" if hasattr(bpy.types, "ShaderNodeMixRGB") else "ShaderNodeMix"); im2.image = bpy.data.images.load(str(ACTIFS / "hdri" / DEC["env2"])); mp2 = N("ShaderNodeMapping"); mp2.inputs["Rotation"].default_value = (0, 0, math.radians(DEC.get("tourne2", 0))); L(co.outputs["Generated"], mp2.inputs[0]); L(mp2.outputs[0], im2.inputs[0]); g2 = N("ShaderNodeVectorMath"); g2.operation = "SCALE"; g2.inputs["Scale"].default_value = DEC.get("force2", 1.0); L(im2.outputs[0], g2.inputs[0])
        L(jour, mx.inputs[1]); L(g2.outputs[0], mx.inputs[2]); mx.inputs[0].default_value = 0.0; CIEL["nuit"] = mx.inputs[0]
        for x, _ in CIEL["fonds"]: L(mx.outputs[0], x.inputs[0])
    if "soleil" in DEC:
        s = DEC["soleil"]; l = bpy.data.lights.new("soleil", "SUN"); l.energy = s.get("force", 3); l.angle = math.radians(s.get("angle", 1.5)); l.color = hexa(s.get("couleur", "#fff1dd")); o = poser(bpy.data.objects.new("soleil", l)); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (-Vector(s.get("dir", (0.4, 0.8, 0.5)))).to_track_quat("-Z", "Y"); CIEL["soleil"] = (o, s)
    for i, s in enumerate(DEC.get("panneaux", [])):                                                 # un panneau lumineux, comme sur un plateau
        l = bpy.data.lights.new("panneau%d" % i, "AREA"); l.shape = "RECTANGLE"; l.size, l.size_y = s["taille"]; l.energy = s["force"]; l.color = hexa(s.get("couleur", "#ffffff")); o = poser(bpy.data.objects.new("panneau%d" % i, l)); p = Vector(s["pos"]); o.location = p; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (Vector(s["vise"]) - p).to_track_quat("-Z", "Y"); o.visible_camera = False
    if "sol" in DEC:
        s = DEC["sol"]; P = s.get("plan", 90) / 2; y = s.get("y", 0); n = 2; g = np.linspace(-P, P, n); X, Z = np.meshgrid(g, g); pos = np.c_[X.ravel(), np.full(n * n, y), Z.ravel()]; idx = np.array([[0, 2, 1], [1, 2, 3]], dtype=np.uint32)
        me = maillage("sol", pos, None, None, idx); o = poser(bpy.data.objects.new("sol", me)); m = bpy.data.materials.new("sol"); A = Arbre(m); b = A.b; T = s.get("taille", 30.0)
        # à plat dans le plan xz : on tourne les coordonnées pour que la photo soit vue de dessus
        mp0 = A.n("ShaderNodeMapping"); mp0.inputs["Rotation"].default_value = (math.pi / 2, 0, 0); A.l(A.co, "Object", mp0, 0); mp = A.n("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / T,) * 3; mp.inputs["Rotation"].default_value = (0, 0, math.radians(s.get("tourne", 0))); mp.inputs["Location"].default_value = (*s.get("decale", (0, 0)), 0); A.l(mp0, 0, mp, 0)
        D = ACTIFS / "textures" / s["tex"]; pref = s.get("nom", ""); f = lambda *q: next((x for x in sorted(D.glob("*")) if x.name.startswith(pref) and any(z in x.name.lower() for z in q)), None)
        c = A.n("ShaderNodeTexImage", image=image(f("_color", "_diff", "-color", "basecolor"))); A.l(mp, 0, c, 0); r = f("_rough", "roughness"); nn = f("_nor", "-normal", "_normal")
        tache = A.maison("usure", 31.0); tache.projection = "FLAT"; A.t.links.remove(tache.inputs[0].links[0]); mt = A.n("ShaderNodeMapping"); mt.inputs["Scale"].default_value = (1 / 31.0,) * 3; A.l(mp0, 0, mt, 0); A.l(mt, 0, tache, 0); x = A.melange("MULTIPLY", 1.0); A.l(c, 0, x, 6); te = A.melange("MULTIPLY", 1.0); te.inputs[6].default_value = (*[q * s.get("gain", 1.0) for q in hexa(s.get("teinte", "#ffffff"))], 1); A.l(A.etale(tache, 0, 0.82, 1.1), 0, te, 7); A.l(te, 2, x, 7); A.l(x, 2, b, "Base Color")
        bas, haut = s.get("rug", (0.3, 0.75))
        if r: ri = A.n("ShaderNodeTexImage", image=image(r, False)); A.l(mp, 0, ri, 0); q = A.n("ShaderNodeMath", operation="MULTIPLY_ADD"); A.l(A.etale(ri, 0, bas, haut, 0.0, 1.0), 0, q, 0); q.inputs[1].default_value = 1.0; A.l(A.etale(tache, 0, -0.06, 0.1), 0, q, 2); A.l(q, 0, b, "Roughness")
        else: A.l(A.etale(tache, 0, bas, haut), 0, b, "Roughness")
        if nn: ni = A.n("ShaderNodeTexImage", image=image(nn, False)); A.l(mp, 0, ni, 0); nm = A.n("ShaderNodeNormalMap", space="OBJECT" if False else "TANGENT"); nm.inputs["Strength"].default_value = s.get("relief", 0.7); A.l(ni, 0, nm, "Color"); me.uv_layers.new(name="UVMap").data.foreach_set("uv", (np.c_[pos[:, 0], -pos[:, 2]] / T)[idx.ravel()].astype(np.float32).ravel()); A.l(nm, 0, b, "Normal")
        regler(m, {"c": [1, 1, 1], "o": 1, "genre": "sol"}); me.materials.append(m)


decor()
# ───────────── la caméra et le moteur ─────────────
cam = bpy.data.cameras.new("cam"); cam.sensor_fit, cam.sensor_height, cam.sensor_width = "VERTICAL", 240.0, 240.0 * W / H; cam.clip_start, cam.clip_end = 0.02, 2000; CAM = {"o": poser(bpy.data.objects.new("cam", cam))}; sc.camera = CAM["o"]


def camera(d):
    (m0, f0), (m1, f1) = d["a"], d["b"]; bouger(CAM, mat4(m0), mat4(m1) if m0 != m1 else None); cam.lens = 240.0 / (2 * math.tan(math.radians((f0 + f1) / 2) / 2))
    r = d["ouv"] or DEC.get("diaph", 0.03); cam.dof.use_dof = r > 0
    if r > 0: cam.dof.focus_distance = d["d"]; cam.dof.aperture_fstop = max(0.1, cam.lens / 1000.0 / (2 * r)); cam.dof.aperture_blades = 7; cam.dof.aperture_rotation = 0.3


def loupe(d, f):
    """Une seconde vue, carrée, que melange.py pose dans un rond : le détail pendant qu'on regarde l'ensemble."""
    if "l" not in CAM: q = bpy.data.cameras.new("loupe"); q.sensor_fit, q.sensor_height, q.sensor_width = "VERTICAL", 240.0, 240.0; q.clip_start, q.clip_end = 0.02, 2000; CAM["l"] = poser(bpy.data.objects.new("loupe", q))
    caches = [OBJ[k]["o"] for k in d.get("cache", []) if k in OBJ and not OBJ[k]["o"].hide_render]           # ce qui s'ouvre pour laisser voir dedans, dans la loupe seulement
    for q in caches: q.hide_render = True
    o = CAM["l"]; o.matrix_basis = mat4(d["m"]); o.data.lens = 240.0 / (2 * math.tan(math.radians(d["f"]) / 2)); n = max(64, round(2 * d["r"] * W)); sc.camera, r.resolution_x, r.resolution_y = o, n, n; r.filepath = str(f); bpy.ops.render.render(write_still=True)
    for q in caches: q.hide_render = False
    sc.camera, r.resolution_x, r.resolution_y = CAM["o"], W, H; f.with_suffix(".json").write_text(json.dumps(d), encoding="utf-8")


sc.render.engine = "CYCLES"; c = sc.cycles; c.device = "CPU"; c.samples = int(opt("ech", 16)); c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_prefilter = opt("prefiltre", "ACCURATE"); c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 6, 2, 3, 6, 10; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect, c.sample_clamp_direct, c.blur_glossy = 4.0, 30.0, 1.0; c.seed = 7
r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100; r.use_persistent_data = True; r.use_motion_blur = "--net" not in a; r.motion_blur_shutter = 0.55; r.film_transparent = False; r.image_settings.file_format = "HDR"; r.image_settings.color_mode = "RGB"; r.use_file_extension = False; r.use_compositing = r.use_sequencer = False


def vitesse(e):
    """Le plus grand déplacement d'une pièce pendant l'ouverture, en pixels : sous 1,2 pixel, le flou ne se voit pas et coûte un tiers du temps."""
    c0, f = mat4(e["camera"]["a"][0]).inverted(), H / 2 / math.tan(math.radians(e["camera"]["a"][1]) / 2); c1 = mat4(e["camera"]["b"][0]).inverted(); v = 0.0
    for k, o in OBJ.items():
        if o["o"].hide_render: continue
        m0, m1 = o.get("m0"), o.get("m1")
        if m1 is None and c0 == c1: continue
        for p in o["coins"]:
            a0, a1 = c0 @ (m0 @ p), c1 @ ((m1 or m0) @ p)
            if a0.z < -0.05 and a1.z < -0.05 and abs(a0.x / a0.z) < 1.2 and abs(a0.y / a0.z) < 0.9: v = max(v, f * math.hypot(a0.x / a0.z - a1.x / a1.z, a0.y / a0.z - a1.y / a1.z))
    return v


def appliquer(e):
    for k, d in e["formes"].items(): forme(k, d)
    for k, d in e["matieres"].items(): matiere(k, d)
    for k, d in e["objets"].items(): objet(k, d)
    if e.get("os"): bouger_chair(e["os"])
    for k, d in e["lampes"].items(): lampe(k, d)
    if e.get("ciel"): ciel(e["ciel"])
    if "solY" in e and "sol" in bpy.data.objects: bpy.data.objects["sol"].location.y = e["solY"]     # la table descend sous une pile de feuilles
    camera(e["camera"])


lignes = (PONT / "etat.jsonl").open(encoding="utf-8")
liste = {int(x) for x in opt("images").split(",")} if opt("images") else None
voulue = (lambda i: i in liste) if liste else (lambda i: int(opt("de", 0)) <= i < int(opt("a", 10 ** 9)))
fini = lambda i: any((OUT / ("%05d%s" % (i, x))).exists() and (OUT / ("%05d%s" % (i, x))).stat().st_size > 1000 for x in (".hdr", ".jpg"))
VIDE = lambda: {"formes": {}, "matieres": {}, "objets": {}, "lampes": {}, "os": {}}
attente, t0, faites = VIDE(), time.time(), 0
for ligne in lignes:
    e = json.loads(ligne); i = e["n"]
    for q in ("formes", "matieres", "objets", "lampes", "os"):           # chaque ligne ne dit que ce qui a changé : on garde la dernière nouvelle de chaque pièce
        for k, d in e.get(q, {}).items():
            if q == "objets" and d and attente[q].get(k) and "im" in attente[q][k] and "im" not in d and attente[q][k].get("inst") == d.get("inst"): d["im"] = attente[q][k]["im"]
            attente[q][k] = d
    if e.get("ciel"): attente["ciel"] = e["ciel"]
    if "solY" in e: attente["solY"] = e["solY"]
    if not voulue(i) or fini(i): continue
    attente["camera"] = e["camera"]; appliquer(attente); attente = VIDE()
    t1 = time.time(); r.use_motion_blur = "--net" not in a and vitesse(e) > 1.2; sc.frame_set(1)
    if e.get("loupe"): loupe(e["loupe"], OUT / ("%05d_l.hdr" % i))
    r.filepath = str(OUT / ("%05d.hdr" % i)); bpy.ops.render.render(write_still=True); faites += 1
    if faites <= 3 or faites % 20 == 0: print("» image %d : %.1f s (moyenne %.1f s)" % (i, time.time() - t1, (time.time() - t0) / faites), flush=True)
print("✔ %d images, %.0f s" % (faites, time.time() - t0), flush=True)
os._exit(0)
