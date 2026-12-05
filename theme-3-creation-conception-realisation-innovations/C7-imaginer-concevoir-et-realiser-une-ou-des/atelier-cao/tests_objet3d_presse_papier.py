#!/usr/bin/env python3
"""Suite de tests du presse-papier en 3D (TP 4e « Le dé sur sa pointe », atelier CAO) — modèle, affiches, vue, coupe.

    python3 tests_objet3d_presse_papier.py

Ce qu'elle vérifie : le modèle (pièces nommées, repères, matières non métalliques, poids) et les COTES DU TP lues dans
le maillage (89 mm d'un côté plat à l'autre, dessus du socle à 19 mm, pointe du dé à 19 − penetr ≈ 14,0 mm, dé monté
de ≈ 55,8 mm) ; sa copie en base64 ; les deux affiches ; la place du volet (sous l'objet fini) ; page ouverte en
file://, réseau coupé : rien de la 3D avant le clic ; le clic ouvre la vue (trois pastilles, focus) ; glisser, flèches,
« 0 » ; la COUPE : son bouton n'existe qu'une fois la vue ouverte, il coupe (l'image change, matière hachurée), le
curseur déplace le plan, le second clic recolle (retour à l'image de départ) ; à l'impression, ni vue ni volet ; sans
WebGL, l'affiche et une phrase ; pas de défilement de côté à 390 px ; zéro erreur JavaScript.
Ce qu'elle NE vérifie PAS : la fluidité sur les vieux postes du collège (ici SwiftShader), ni qu'un élève comprenne
l'empreinte en la regardant (cela se voit en classe).
Code de sortie : 0 tout passe · 1 un test échoue · 2 la suite n'a pas pu tourner (règle n°299).
"""
import base64
import io
import json
import math
import pathlib
import re
import struct
import sys

try:
    import numpy as np
    import trimesh
    from PIL import Image, ImageChops
    from playwright.sync_api import sync_playwright
except ImportError as e:
    print("PANNE —", e, "— rien n'a été vérifié (code 2)")
    sys.exit(2)

ICI = pathlib.Path(__file__).resolve().parent
DEPOT = ICI.parents[2]
PAGE = ICI / "tp_4e_socle_assemblage.html"
GEN = ICI / "_generation" / "objet_3d_presse_papier"
PIECES = ["plinthe", "moulure", "de"]
PHI = (1 + 5 ** 0.5) / 2
M, C = 89.0, 89.0 / PHI
PENETR, RDE = 89.0 / PHI ** 6, C / PHI ** 4
res = []


def t(nom, ok, detail=""):
    res.append((nom, bool(ok)))
    print(("✔" if ok else "✘"), nom, detail)


# 1 · le modèle, ses cotes, ses copies
glb = (GEN / "presse_papier.glb").read_bytes()
n = struct.unpack("<I", glb[12:16])[0]
gltf = json.loads(glb[20:20 + n])
noms = {nd.get("name") for nd in gltf["nodes"]}
t("modèle .glb de moins de 300 Ko", len(glb) < 300_000, f"({len(glb)} octets)")
t("les trois pièces de la légende sont des objets nommés", all(p in noms for p in PIECES))
t("chaque pièce a son repère de pastille", all("repere_" + p in noms for p in PIECES))
t("aucune matière métallique (elle sortirait noire)",
  all(m.get("pbrMetallicRoughness", {}).get("metallicFactor", 1) == 0 for m in gltf.get("materials", [])))
scene = trimesh.load(io.BytesIO(glb), file_type="glb")
bornes = {}
for nom in PIECES:
    geos = [scene.geometry[g].copy().apply_transform(scene.graph.get(nd)[0])
            for nd in scene.graph.nodes_geometry for g in [scene.graph[nd][1]] if nd == nom or nd.startswith(nom + "_")]
    pts = np.vstack([g.vertices for g in geos]) * 1000.0           # m → mm ; Y en haut dans le glTF
    bornes[nom] = (pts.min(axis=0), pts.max(axis=0))
pl, mo, de = bornes["plinthe"], bornes["moulure"], bornes["de"]
plat = min(pl[1][0] - pl[0][0], pl[1][2] - pl[0][2])
t("la plinthe : 89 mm d'un côté plat à l'autre (#M)", abs(plat - M) < 0.3, f"({plat:.2f} mm)")
t("la plinthe : épaisse de Hsocle ≈ 13 mm, sous le plan", abs(-pl[0][1] - M / PHI ** 4) < 0.1 and abs(pl[1][1]) < 0.01,
  f"({-pl[0][1]:.2f} mm)")
t("la moulure : dessus à 19 mm, rayon du bas 35 mm", abs(mo[1][1] - 19) < 0.05 and abs((mo[1][0] - mo[0][0]) / 2 - 35) < 0.2,
  f"({mo[1][1]:.2f} mm, r {(mo[1][0] - mo[0][0]) / 2:.2f} mm)")
t("le dé : sa pointe à 19 − penetr ≈ 14,0 mm (elle s'enfonce de 5 mm)", abs(de[0][1] - (19 - PENETR)) < 0.35, f"({de[0][1]:.2f} mm)")
haut_de = 19 - PENETR + 2 * ((C / 2 - RDE) * math.sqrt(3) + RDE)
t("le dé : sur sa pointe, centré sur l'axe", abs((de[0][0] + de[1][0]) / 2) < 0.3 and abs((de[0][2] + de[1][2]) / 2) < 0.3
  and abs(de[1][1] - haut_de) < 0.6, f"(sommet {de[1][1]:.2f} mm, attendu {haut_de:.2f})")
js = (ICI / "Images" / "presse_papier_3d_modele.js").read_text(encoding="utf-8")
m = re.search(r'window\.MODELE_PRESSE_PAPIER = "([A-Za-z0-9+/=]+)";', js)
t("presse_papier_3d_modele.js = le .glb en base64, octet pour octet", bool(m) and base64.b64decode(m.group(1)) == glb)
for nom, taille in (("presse_papier_3d_affiche.png", (1600, 1200)), ("presse_papier_3d_affiche_etroite.png", (720, 540))):
    im = Image.open(ICI / "Images" / nom)
    t(f"affiche {nom} : {taille[0]} × {taille[1]}, fond transparent",
      im.size == taille and (im.mode == "RGBA" or (im.mode == "P" and "transparency" in im.info)), f"({im.size}, {im.mode})")

# 2 · la page, lue comme un fichier
s = PAGE.read_text(encoding="utf-8")
i_fini, i_3d, i_lire = s.find('class="attendu objet-fini"'), s.find('id="pp3dVolet"'), s.find('class="legende-badges"')
t("le volet 3D suit l'objet fini, avant « Comment lire ce TP »", 0 < i_fini < i_3d < i_lire)
t("le volet est replié (n°378)", re.search(r'<details class="o3d-volet" id="pp3dVolet">', s) is not None)
legende = s[i_3d:s.find("</ol>", i_3d)]
t("la légende parle avec les variables du TP", all(w in legende for w in ("#M", "#Hsocle", "#Rsocle", "#C", "#penetr")))

AIDE_SANS_WEBGL = "Ce poste n'affiche pas la 3D"
SANS_WEBGL = """HTMLCanvasElement.prototype.getContext = (function(f){ return function(t){
  return /webgl/.test(t) ? null : f.apply(this, arguments); }; })(HTMLCanvasElement.prototype.getContext);"""


def image(loc):
    return Image.open(io.BytesIO(loc.screenshot())).convert("RGB")


def ecart(a, b):
    d = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0)
    return sum(d.histogram()[255:]) / (a.size[0] * a.size[1])


try:
    with sync_playwright() as p:
        nav = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
        for largeur in (1280, 390):
            pg = nav.new_page(viewport={"width": largeur, "height": 900})
            erreurs, demandes = [], []
            pg.on("pageerror", lambda e: erreurs.append(str(e)))
            pg.on("console", lambda c: erreurs.append(c.text) if c.type == "error" else None)
            pg.on("request", lambda r: demandes.append(r.url))
            pg.route("http*://**", lambda r: r.abort())
            pg.goto(PAGE.as_uri())
            pg.wait_for_timeout(500)
            t(f"[{largeur}] rien de la 3D chargé à l'ouverture (ni la vue, ni le modèle)",
              not any(("objet3d.js" in u and "amorce" not in u) or "modele.js" in u for u in demandes))
            t(f"[{largeur}] pas de bouton de coupe avant l'ouverture de la vue", pg.locator(".o3d-coupe").count() == 0)
            pg.evaluate("document.getElementById('pp3dVolet').open = true")
            pg.locator("#pp3dVolet").scroll_into_view_if_needed()
            btn = pg.locator('.o3d-btn[aria-controls="pp3d"]')
            t(f"[{largeur}] le bouton « Tourner » s'affiche, 44 px de haut au moins",
              btn.is_visible() and btn.bounding_box()["height"] >= 44)
            btn.click()
            pg.wait_for_selector("#pp3d canvas", timeout=20000)
            pg.wait_for_timeout(700)
            fig = pg.locator("#pp3d")
            t(f"[{largeur}] la vue s'ouvre : affiche cachée, trois pastilles, focus sur la vue",
              pg.locator("#pp3d img").is_hidden() and pg.locator("#pp3d .o3d-pastille").count() == 3
              and pg.evaluate("document.activeElement && document.activeElement.id") == "pp3d")
            depart = image(fig)
            b = fig.bounding_box()
            cx, cy = b["x"] + b["width"] / 2, b["y"] + b["height"] / 2
            pg.mouse.move(cx, cy); pg.mouse.down(); pg.mouse.move(cx + b["width"] * 0.25, cy, steps=8); pg.mouse.up()
            pg.wait_for_timeout(900)
            t(f"[{largeur}] un glisser tourne l'objet", ecart(depart, image(fig)) > 0.01)
            pg.keyboard.press("0"); pg.wait_for_timeout(900)
            t(f"[{largeur}] « 0 » ramène la vue de départ", ecart(depart, image(fig)) < 0.005)
            # la coupe
            bc = pg.locator(".o3d-coupe .o3d-btn")
            t(f"[{largeur}] la vue ouverte, le bouton « Voir en coupe » apparaît (44 px)",
              bc.count() == 1 and bc.is_visible() and "coupe" in bc.inner_text() and bc.bounding_box()["height"] >= 44)
            bc.click(); pg.wait_for_timeout(700)
            coupe = image(fig)
            t(f"[{largeur}] couper change l'image (la moitié avant s'en va)", ecart(depart, coupe) > 0.02, f"({ecart(depart, coupe):.3f})")
            t(f"[{largeur}] le bouton dit qu'il est enfoncé et propose de recoller",
              bc.get_attribute("aria-pressed") == "true" and "Recoller" in bc.inner_text())
            t(f"[{largeur}] la phrase de la coupe nomme l'empreinte et les hachures",
              "empreinte" in pg.locator(".o3d-coupe .o3d-aide").inner_text() and "hachur" in pg.locator(".o3d-coupe .o3d-aide").inner_text())
            # les hachures : une matière coupée rayée de traits fins. Mesure : l'« énergie » des contrastes entre pixels
            # voisins en diagonale — l'objet entier, lisse, en a peu ; une coupe hachurée en a beaucoup plus
            def rayures(im):
                a = np.asarray(im.convert("L")).astype(int)
                return int(np.abs(a[1:, 1:] - a[:-1, :-1]).sum())
            avant, apres = rayures(depart), rayures(coupe)
            t(f"[{largeur}] la matière coupée est hachurée (contrastes fins × 1,3 au moins)", apres > 1.3 * avant,
              f"({avant} → {apres})")
            curseur = pg.locator(".o3d-curseur input")
            t(f"[{largeur}] le curseur apparaît", curseur.is_visible())
            curseur.fill("30"); curseur.dispatch_event("input"); pg.wait_for_timeout(600)
            t(f"[{largeur}] le curseur déplace la coupe", ecart(coupe, image(fig)) > 0.01)
            bc.click(); pg.wait_for_timeout(700)
            t(f"[{largeur}] recoller rend l'objet entier (image de départ) et cache le curseur",
              ecart(depart, image(fig)) < 0.005 and curseur.is_hidden() and bc.get_attribute("aria-pressed") == "false",
              f"({ecart(depart, image(fig)):.4f})")
            t(f"[{largeur}] pas de défilement de côté", pg.evaluate("document.documentElement.scrollWidth <= innerWidth"))
            pg.emulate_media(media="print")
            t(f"[{largeur}] à l'impression, ni le volet 3D ni la coupe",
              pg.evaluate("getComputedStyle(document.getElementById('pp3dVolet')).display") == "none")
            pg.emulate_media(media="screen")
            t(f"[{largeur}] aucune requête vers le réseau", not any(u.startswith("http") for u in demandes),
              str([u for u in demandes if u.startswith("http")][:3]))
            t(f"[{largeur}] zéro erreur JavaScript", not erreurs, str(erreurs[:3]))
            pg.close()
        pg = nav.new_page(viewport={"width": 1280, "height": 900})
        pg.add_init_script(SANS_WEBGL)
        pg.route("http*://**", lambda r: r.abort())
        pg.goto(PAGE.as_uri())
        pg.evaluate("document.getElementById('pp3dVolet').open = true")
        pg.wait_for_timeout(400)
        t("sans WebGL : l'affiche reste, pas de bouton, une phrase le dit",
          pg.locator("#pp3d img").is_visible() and pg.locator('.o3d-btn[aria-controls="pp3d"]').is_hidden()
          and AIDE_SANS_WEBGL in pg.locator("#pp3dAide").inner_text())
        nav.close()
except Exception as e:                       # noqa: BLE001
    print("PANNE —", e, "(code 2)")
    sys.exit(2)

ok = sum(1 for _, r in res if r)
print("\n%d / %d" % (ok, len(res)))
sys.exit(0 if ok == len(res) else 1)
