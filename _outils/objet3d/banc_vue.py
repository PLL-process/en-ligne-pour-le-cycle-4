# -*- coding: utf-8 -*-
"""banc_vue.py — le banc commun d'un objet 3D posé dans une page (skill threejs-objet-3d-pedagogique).

Chaque objet garde son banc à lui (`tests_objet3d_<objet>.py`, dans son lot) : ce qu'il a de propre (les mots de la
légende pris dans le schéma, la place du volet, des cotes) ; le reste — ce que toute vue 3D du site doit tenir — est
ici, écrit une fois (généralisé des bancs du vélo-cargo et du presse-papier) :

    sys.path.insert(0, str(DEPOT / "_outils" / "objet3d"))
    from banc_vue import Banc
    b = Banc()
    g = b.modele(GLB, ["bac", "sonde"], PAGE, "jd3d")   # le modèle, sa copie en base64, les deux affiches
    b.couleurs(g, {"sonde": "#61dafb"})                   # la couleur de la fonction (n°120)
    b.coupe_traverse(g, PAGE, "jd3d", ["sonde"])          # la coupe de départ tranche ce qu'elle doit montrer
    b.t("ma vérification propre", condition, "détail")
    b.vue(PAGE, "jd3d", "jd3dVolet", pastilles=6)         # la page dans Chromium, en file://, réseau coupé
    sys.exit(b.fin())

Ce qu'il vérifie : modèle de moins de 300 Ko, pièces nommées, un repère par pastille, aucune matière métallique,
copie base64 octet pour octet, affiches 1 600 × 1 200 et 720 × 540 à fond transparent ; à 1 280 et 390 px : rien de
la 3D chargé à l'ouverture, aucune requête réseau, bouton de 44 px, le clic ouvre la vue (affiche cachée, pastilles,
focus), glisser et flèches tournent, « 0 » et le bouton ramènent, pas de défilement de côté, l'affiche à
l'impression, zéro erreur JavaScript ; la coupe si la figure en a une (bouton après l'ouverture seulement, l'image
change, le curseur déplace, recoller rend l'objet entier) ; sans WebGL : l'affiche et la phrase.
Ce qu'il NE vérifie PAS : la fluidité sur les vieux postes du collège (rendu logiciel ici), ni qu'un élève retrouve
les pièces (cela se regarde en classe).
Codes de sortie (b.fin()) : 0 tout passe · 1 un test échoue · 2 le navigateur n'a pas pu tourner (règle n°299).
"""
import base64
import html
import io
import json
import re
import struct
import sys
from pathlib import Path

DEPOT = Path(__file__).resolve().parents[2]
AIDE_SANS_WEBGL = "Ce poste n'affiche pas la 3D"
SANS_WEBGL = """HTMLCanvasElement.prototype.getContext = (function(f){ return function(t){
  return /webgl/.test(t) ? null : f.apply(this, arguments); }; })(HTMLCanvasElement.prototype.getContext);"""


def _figure(page, ident):
    s = page.read_text(encoding="utf-8")
    m = re.search(r'<figure class="o3d" id="' + re.escape(ident) + r'"(.*?)</figure>', s, re.S)
    if not m:
        return None
    bloc = m.group(1)

    def attr(nom, motif=r'="([^"]*)"'):
        a = re.search(nom + motif, bloc)
        return html.unescape(a.group(1)) if a else None
    return {"modele": attr("data-o3d-modele"), "global": attr("data-o3d-global"),
            "options": json.loads(attr("data-o3d-options", r"='([^']*)'") or "{}"),
            "large": attr(r"<img[^>]*?\bsrc"), "etroite": attr(r"<source[^>]*?\bsrcset")}


def bornes(gltf, noms=None):
    """Boîte (min, max) des maillages du modèle, ou des pièces `noms` — lue dans les accesseurs POSITION ; les pièces de
    l'établi n'ont pas de transformation (leurs sommets sont déjà à leur place)."""
    lo, hi = [1e9] * 3, [-1e9] * 3
    for nd in gltf["nodes"]:
        if "mesh" not in nd or (noms and nd.get("name") not in noms):
            continue
        dx = nd.get("translation", [0, 0, 0])
        for pr in gltf["meshes"][nd["mesh"]]["primitives"]:
            a = gltf["accessors"][pr["attributes"]["POSITION"]]
            lo = [min(lo[i], a["min"][i] + dx[i]) for i in range(3)]
            hi = [max(hi[i], a["max"][i] + dx[i]) for i in range(3)]
    return lo, hi


def _etendue(lo, hi, n):
    v = [sum(c * k for c, k in zip((x, y, z), n)) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    return min(v), max(v)


def _hexa(lin):
    s = [12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055 for c in lin[:3]]
    return "#" + "".join(f"{round(max(0, min(1, c)) * 255):02x}" for c in s)


class Banc:
    def __init__(self):
        self.res = []
        self.panne = False

    def t(self, nom, ok, detail=""):
        self.res.append((nom, bool(ok)))
        print(("✔" if ok else "✘"), nom, detail)
        return bool(ok)

    # 1 · le modèle et ses copies
    def modele(self, glb, pieces, page, ident, plafond=300_000):
        octets = Path(glb).read_bytes()
        n = struct.unpack("<I", octets[12:16])[0]
        gltf = json.loads(octets[20:20 + n])
        noms = {nd.get("name") for nd in gltf["nodes"]}
        self.t(f"modèle .glb de moins de {plafond // 1000} Ko", len(octets) < plafond, f"({len(octets)} octets)")
        self.t("les pièces de la légende sont des objets nommés", all(p in noms for p in pieces),
               str([p for p in pieces if p not in noms]))
        f = _figure(page, ident)
        if not self.t(f"la figure #{ident} est dans la page, avec modèle, variable, options et deux affiches",
                      f and all(f.values())):
            return gltf
        etq = [e["piece"] for e in f["options"].get("etiquettes", [])]
        self.t("chaque pastille a sa pièce et son repère dans le modèle",
               etq and all(p in noms and "repere_" + p in noms for p in etq),
               str([p for p in etq if p not in noms or "repere_" + p not in noms]))
        self.t("aucune matière métallique (elle sortirait noire)",
               all(m.get("pbrMetallicRoughness", {}).get("metallicFactor", 1) == 0 for m in gltf.get("materials", [])))
        js = (page.parent / f["modele"]).read_text(encoding="utf-8")
        m = re.search(r'window\.' + re.escape(f["global"]) + r' = "([A-Za-z0-9+/=]+)";', js)
        self.t(f"{Path(f['modele']).name} = le .glb en base64, octet pour octet",
               bool(m) and base64.b64decode(m.group(1)) == octets)
        from PIL import Image
        for rel, taille in ((f["large"], (1600, 1200)), (f["etroite"], (720, 540))):
            im = Image.open(page.parent / rel)
            self.t(f"affiche {Path(rel).name} : {taille[0]} × {taille[1]}, fond transparent",
                   im.size == taille and (im.mode == "RGBA" or (im.mode == "P" and "transparency" in im.info)),
                   f"({im.size}, {im.mode})")
        moteur = (DEPOT / "_ressources-communes" / "objet3d" / "objet3d.js").read_text(encoding="utf-8")
        self.t("objet3d.js : un script classique, licence MIT de three.js en fin de fichier",
               "MIT" in moteur[-3000:] and not re.search(r"^\s*(import|export)\s", moteur, re.M))
        s = page.read_text(encoding="utf-8")
        self.t("la page charge la feuille et l'amorce communes (pas la vue : elle vient au clic)",
               "objet3d/objet3d.css" in s and "objet3d/objet3d-amorce.js" in s and 'src="' not in
               "".join(re.findall(r'<script[^>]*objet3d/objet3d\.js[^>]*>', s)))
        return gltf

    def couleurs(self, gltf, attendu):
        """Chaque pièce porte la couleur de sa fonction dans le schéma (n°120, palette n°381) : {pièce: "#rrggbb"}."""
        mats = gltf.get("materials", [])
        faux = []
        for piece, hexa in attendu.items():
            nd = next((n for n in gltf["nodes"] if n.get("name") == piece and "mesh" in n), None)
            vues = set()
            if nd:
                for pr in gltf["meshes"][nd["mesh"]]["primitives"]:
                    if "material" in pr:
                        vues.add(_hexa(mats[pr["material"]].get("pbrMetallicRoughness", {}).get("baseColorFactor", [1, 1, 1])))
            proche = any(all(abs(int(v[i:i + 2], 16) - int(hexa[i:i + 2], 16)) <= 2 for i in (1, 3, 5)) for v in vues)
            if not proche:
                faux.append((piece, hexa, sorted(vues)))
        self.t("chaque pièce porte la couleur de sa fonction dans le schéma (n°120)", not faux, str(faux))

    def coupe_traverse(self, gltf, page, ident, pieces):
        """La coupe de départ (curseur au milieu) tranche bien les pièces qu'elle doit montrer."""
        f = _figure(page, ident)
        n = (f or {}).get("options", {}).get("coupe", {}).get("normale")
        if not self.t("la figure a une coupe", n):
            return
        bas, haut = _etendue(*bornes(gltf), n)
        plan = (bas + haut) / 2
        rates = []
        for p in pieces:
            a, b = _etendue(*bornes(gltf, [p]), n)
            if not a < plan < b:
                rates.append((p, round(a, 3), round(b, 3)))
        self.t(f"la coupe de départ (plan à {plan:.3f}) tranche {', '.join(pieces)}", not rates, str(rates))

    # 2 · la vue, dans Chromium
    def vue(self, page, ident, volet, pastilles, largeurs=(1280, 390)):
        try:
            from PIL import Image, ImageChops
            from playwright.sync_api import sync_playwright
        except ImportError as e:
            print("PANNE —", e)
            self.panne = True
            return

        def image(loc):
            return Image.open(io.BytesIO(loc.screenshot())).convert("RGB")

        def ecart(a, b):
            d = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0)
            return sum(d.histogram()[255:]) / (a.size[0] * a.size[1])

        f = _figure(page, ident) or {"options": {}}
        coupe = "coupe" in f["options"]
        t = self.t
        try:
            with sync_playwright() as p:
                nav = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
                for largeur in largeurs:
                    pg = nav.new_page(viewport={"width": largeur, "height": 900})
                    erreurs, demandes = [], []
                    pg.on("pageerror", lambda e: erreurs.append(str(e)))
                    pg.on("console", lambda c: erreurs.append(c.text) if c.type == "error" else None)
                    pg.on("request", lambda r: demandes.append(r.url))
                    pg.route("http*://**", lambda r: r.abort())
                    pg.goto(page.as_uri())
                    pg.wait_for_timeout(500)
                    t(f"[{largeur}] rien de la 3D chargé à l'ouverture (ni la vue, ni le modèle)",
                      not any(("objet3d.js" in u and "amorce" not in u) or "_3d_modele.js" in u for u in demandes))
                    pg.evaluate(f"""(() => {{ let e = document.getElementById({json.dumps(volet)});
                        while (e) {{ if (e.tagName === 'DETAILS') e.open = true; e = e.parentElement; }} }})()""")
                    pg.locator("#" + volet).scroll_into_view_if_needed()
                    btn = pg.locator(f'.o3d-btn[aria-controls="{ident}"]')
                    t(f"[{largeur}] le bouton « Tourner » s'affiche (WebGL présent), 44 px de haut au moins",
                      btn.is_visible() and btn.bounding_box()["height"] >= 44)
                    if coupe:
                        t(f"[{largeur}] pas de bouton de coupe avant l'ouverture de la vue",
                          pg.locator(f"#{volet} .o3d-coupe").count() == 0)
                    btn.click()
                    pg.wait_for_selector(f"#{ident} canvas", timeout=30000)
                    pg.wait_for_timeout(800)
                    fig = pg.locator("#" + ident)
                    n = pg.locator(f"#{ident} .o3d-pastille").count()
                    t(f"[{largeur}] la vue s'ouvre : affiche cachée, {pastilles} pastilles, focus sur la vue",
                      pg.locator(f"#{ident} img").is_hidden() and n == pastilles
                      and pg.evaluate("document.activeElement && document.activeElement.id") == ident, f"({n})")
                    depart = image(fig)
                    b = fig.bounding_box()
                    cx, cy = b["x"] + b["width"] / 2, b["y"] + b["height"] / 2
                    pg.mouse.move(cx, cy); pg.mouse.down(); pg.mouse.move(cx + b["width"] * 0.25, cy, steps=8); pg.mouse.up()
                    pg.wait_for_timeout(900)
                    e1 = ecart(depart, image(fig))
                    t(f"[{largeur}] un glisser tourne l'objet", e1 > 0.01, f"({e1:.3f})")
                    pg.keyboard.press("0"); pg.wait_for_timeout(900)
                    e2 = ecart(depart, image(fig))
                    t(f"[{largeur}] « 0 » ramène la vue de départ", e2 < 0.005, f"({e2:.4f})")
                    pg.keyboard.press("ArrowLeft"); pg.keyboard.press("ArrowLeft"); pg.wait_for_timeout(900)
                    e3 = ecart(depart, image(fig))
                    t(f"[{largeur}] les flèches du clavier tournent l'objet", e3 > 0.01, f"({e3:.3f})")
                    t(f"[{largeur}] le bouton reste, et dit maintenant « Revenir à la vue de départ »",
                      btn.is_visible() and "Revenir" in btn.inner_text())
                    btn.click(); pg.wait_for_timeout(900)
                    e4 = ecart(depart, image(fig))
                    t(f"[{largeur}] le bouton ramène la vue de départ", e4 < 0.005, f"({e4:.4f})")
                    if coupe:
                        bc = pg.locator(f"#{volet} .o3d-coupe .o3d-btn")
                        t(f"[{largeur}] la vue ouverte, le bouton « Voir en coupe » apparaît (44 px)",
                          bc.count() == 1 and bc.is_visible() and bc.bounding_box()["height"] >= 44)
                        bc.click(); pg.wait_for_timeout(900)
                        cp = image(fig)
                        e5 = ecart(depart, cp)
                        t(f"[{largeur}] couper change l'image (la moitié avant s'en va)", e5 > 0.02, f"({e5:.3f})")
                        curseur = pg.locator(f"#{volet} .o3d-curseur input")
                        curseur.fill("30"); curseur.dispatch_event("input"); pg.wait_for_timeout(700)
                        e6 = ecart(cp, image(fig))
                        t(f"[{largeur}] le curseur déplace la coupe", e6 > 0.005, f"({e6:.3f})")
                        bc.click(); pg.wait_for_timeout(900)
                        e7 = ecart(depart, image(fig))
                        t(f"[{largeur}] recoller rend l'objet entier", e7 < 0.005 and
                          bc.get_attribute("aria-pressed") == "false", f"({e7:.4f})")
                    t(f"[{largeur}] pas de défilement de côté",
                      pg.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                    pg.emulate_media(media="print")
                    t(f"[{largeur}] à l'impression : l'affiche, pas le canevas",
                      pg.evaluate(f"getComputedStyle(document.querySelector('#{ident} img')).display") != "none"
                      and pg.evaluate(f"getComputedStyle(document.querySelector('#{ident} canvas')).display") == "none")
                    pg.emulate_media(media="screen")
                    t(f"[{largeur}] aucune requête vers le réseau", not any(u.startswith("http") for u in demandes),
                      str([u for u in demandes if u.startswith("http")][:3]))
                    t(f"[{largeur}] zéro erreur JavaScript", not erreurs, str(erreurs[:3]))
                    pg.close()
                pg = nav.new_page(viewport={"width": 1280, "height": 900})
                pg.add_init_script(SANS_WEBGL)
                pg.route("http*://**", lambda r: r.abort())
                pg.goto(page.as_uri())
                pg.evaluate(f"""(() => {{ let e = document.getElementById({json.dumps(volet)});
                    while (e) {{ if (e.tagName === 'DETAILS') e.open = true; e = e.parentElement; }} }})()""")
                aide = pg.evaluate(f"""(() => {{ const f = document.getElementById({json.dumps(ident)});
                    const a = document.getElementById(f.dataset.o3dAide || ''); return a ? a.innerText : ''; }})()""")
                t("sans WebGL : pas de bouton, l'affiche visible, la phrase qui le dit",
                  pg.locator(f'.o3d-btn[aria-controls="{ident}"]').is_hidden()
                  and pg.locator(f"#{ident} img").is_visible() and AIDE_SANS_WEBGL in aide)
                pg.close()
                nav.close()
        except Exception as e:  # le navigateur n'a pas pu tourner : une panne, pas un échec de la page
            print("PANNE —", type(e).__name__, str(e)[:300], "— la partie navigateur n'a pas tourné (code 2)")
            self.panne = True

    def fin(self):
        ok = sum(1 for _, r in self.res if r)
        print(f"\n{ok}/{len(self.res)} tests passent" + (" — PANNE du navigateur" if self.panne else ""))
        if self.panne:
            return 2
        return 0 if ok == len(self.res) else 1
