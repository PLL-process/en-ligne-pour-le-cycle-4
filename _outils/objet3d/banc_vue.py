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

Un objet au rendu réaliste (`"rendu": "realiste"`, 24/12/2026) n'a pas de .glb à part : `b.modele(None, …)` lit celui de la
page (le .js), sa source est `_outils/objet3d/objets/<nom>/objet.js`. Les bornes changent (2,5 Mo, 130 000 triangles, 60 dessins
par image ; un métal y est du métal), le reste non ; et les trois gestes de la vue sont essayés : s'approcher (un numéro, sa ligne
dans la légende, le clavier) et revenir, zoomer sans entrer dans une pièce, « 🎯 Interroge-moi » d'un bout à l'autre.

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
PLAFOND_REALISTE = 2_621_440                                # 2,5 Mo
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
        dx, ech = nd.get("translation", [0, 0, 0]), nd.get("scale", [1, 1, 1])
        for pr in gltf["meshes"][nd["mesh"]]["primitives"]:
            a = gltf["accessors"][pr["attributes"]["POSITION"]]
            q = [e / 65535 for e in ech] if a.get("normalized") else ech                      # un modèle réaliste range ses positions sur 16 bits
            lo = [min(lo[i], a["min"][i] * q[i] + dx[i]) for i in range(3)]
            hi = [max(hi[i], a["max"][i] * q[i] + dx[i]) for i in range(3)]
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
        f = _figure(page, ident)
        realiste = bool(f) and f["options"].get("rendu") == "realiste"
        copie = None
        if f and f["modele"] and f["global"]:
            js = (page.parent / f["modele"]).read_text(encoding="utf-8")
            m = re.search(r'window\.' + re.escape(f["global"]) + r' = "([A-Za-z0-9+/=]+)";', js)
            copie = base64.b64decode(m.group(1)) if m else None
        if realiste:                                       # la page porte le seul exemplaire du modèle ; sa source est objets/<nom>/objet.js
            octets, plafond = copie or b"", PLAFOND_REALISTE
            if not self.t(f"{Path(f['modele']).name} : un .glb entier en base64, dans window.{f['global']}",
                          octets[:4] == b"glTF" and struct.unpack("<I", octets[8:12])[0] == len(octets)):
                return {"nodes": [], "materials": []}
        else:
            octets = Path(glb).read_bytes()
        n = struct.unpack("<I", octets[12:16])[0]
        gltf = json.loads(octets[20:20 + n])
        noms = {nd.get("name") for nd in gltf["nodes"]}
        self.t(f"modèle .glb de moins de {plafond // 1000} Ko", len(octets) < plafond, f"({len(octets)} octets)")
        self.t("les pièces de la légende sont des objets nommés", all(p in noms for p in pieces),
               str([p for p in pieces if p not in noms]))
        if not self.t(f"la figure #{ident} est dans la page, avec modèle, variable, options et deux affiches",
                      f and all(f.values())):
            return gltf
        etq = [e["piece"] for e in f["options"].get("etiquettes", [])]
        self.t("chaque pastille a sa pièce et son repère dans le modèle",
               etq and all(p in noms and "repere_" + p in noms for p in etq),
               str([p for p in etq if p not in noms or "repere_" + p not in noms]))
        if realiste:
            prims = [(gltf["materials"][pr["material"]], gltf["accessors"][pr["indices"]]["count"] // 3)
                     for me in gltf["meshes"] if not me.get("name", "").startswith("_solide_") for pr in me["primitives"]]
            tri, dess = sum(k for _, k in prims), sum(3 if (m.get("extras") or {}).get("eau") else 1 for m, _ in prims)      # l'eau se dessine en trois fois
            self.t("au plus 130 000 triangles et 60 dessins par image", tri <= 130_000 and dess <= 60, f"({tri} triangles, {dess} dessins)")
            scene = (gltf["scenes"][gltf.get("scene", 0)].get("extras") or {})
            metaux = [m for m in gltf["materials"] if m.get("pbrMetallicRoughness", {}).get("metallicFactor", 1) != 0
                      and not (m.get("extras") or {}).get("sol")]                                         # l'ombre au sol n'est pas une matière
            self.t("la lumière est calculée d'avance, et tout métal est un vrai métal (la vue a son studio : il ne sort pas noir)",
                   scene.get("realiste") == 1 and all((m.get("extras") or {}).get("base") == "metal" for m in metaux),
                   str([m.get("name") for m in metaux if (m.get("extras") or {}).get("base") != "metal"]))
            grandes = [i.get("name") for i in gltf.get("images", []) if i.get("mimeType") not in ("image/webp", "image/jpeg")]
            self.t("images en WebP ou JPEG, dans le modèle", not grandes and not any("uri" in i for i in gltf.get("images", [])), str(grandes))
        else:
            self.t("aucune matière métallique (elle sortirait noire)",
                   all(m.get("pbrMetallicRoughness", {}).get("metallicFactor", 1) == 0 for m in gltf.get("materials", [])))
            self.t(f"{Path(f['modele']).name} = le .glb en base64, octet pour octet", copie == octets)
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

        def image(loc):                                    # rendu réaliste : l'image s'affine quand la main s'arrête ; on compare des images finies
            loc.page.wait_for_function("(i) => { const v = document.getElementById(i).objet3d; return !v || !v.etat || v.etat().affine; }", arg=ident, timeout=60000)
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
                    try:   # la toile arrive d'abord, le modèle et ses pastilles ensuite : on attend l'état, pas un délai (24/12/2026)
                        pg.wait_for_function("([id, n]) => document.querySelectorAll('#' + id + ' .o3d-pastille').length >= n"
                                             " && (document.activeElement || {}).id === id", arg=[ident, pastilles], timeout=30000)
                    except Exception:
                        pass   # la ligne suivante dira ce qui manque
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
                    if f["options"].get("rendu") == "realiste":
                        self._gestes(pg, ident, volet, largeur, depart, image, ecart)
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
                if f["options"].get("rendu") == "realiste":
                    self._calme(nav, page, ident, volet)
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

    # 3 · les gestes du rendu réaliste (gestes.src.js) : `figure.objet3d` est la vue, telle que le moteur la rend
    def _gestes(self, pg, ident, volet, largeur, depart, image, ecart):
        t, fig = self.t, pg.locator("#" + ident)
        v = f"document.getElementById({json.dumps(ident)})"
        ici = lambda: pg.evaluate(v + ".objet3d.gestes.ici()")
        loin = lambda: pg.evaluate(v + ".objet3d.controles.getDistance()")
        bulle = lambda: pg.evaluate(f"""(() => {{ const b = {v}.querySelector(':scope > .fr-bulle');
            return b && getComputedStyle(b).display !== 'none' ? b.textContent : ''; }})()""")
        ou = lambda n: pg.evaluate(f"""(n) => {{ const p = [...{v}.querySelectorAll('.o3d-pastille')].find(q => q.textContent == n);
            const r = p.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }}""", n)
        noms = {int(a): b for a, b in pg.evaluate("(v) => [...document.querySelectorAll('#' + v + ' .o3d-voir')].map(b => "
                "[1 + [...b.closest('ol').children].filter(x => x.tagName === 'LI').indexOf(b.closest('li')), b.getAttribute('aria-label').split(' : ')[1]])", volet)}
        self.t(f"[{largeur}] la vue ouverte, chaque numéro a sa ligne touchable dans la légende (44 px)", len(noms) == pg.locator(f"#{ident} .o3d-pastille").count()
               and all(x >= 44 for x in pg.evaluate("(v) => [...document.querySelectorAll('#' + v + ' .o3d-voir')].map(b => b.getBoundingClientRect().height)", volet)), str(noms))
        fig.scroll_into_view_if_needed()
        d0, n = loin(), sorted(noms)[-1]

        def toucher(k):
            pg.mouse.click(*ou(k)); pg.wait_for_timeout(1100)
        toucher(n)
        pres, dit = image(fig), bulle()
        t(f"[{largeur}] toucher le numéro {n} : la vue s'approche, son nom s'affiche", ici() == n and loin() < 0.7 * d0 and ecart(depart, pres) > 0.05
          and dit.startswith(str(n)), f"({loin() / d0:.2f} du départ, « {dit} »)")
        toucher(n)
        e = ecart(depart, image(fig))
        t(f"[{largeur}] le toucher encore ramène la vue de départ, le nom se ferme", ici() is None and e < 0.005 and not bulle(), f"({e:.4f})")
        rate = []
        for k in sorted(noms):
            toucher(k)
            if ici() != k or not loin() < 0.7 * d0:
                rate.append((k, ici(), round(loin() / d0, 2)))
            pg.locator(f'.o3d-btn[aria-controls="{ident}"]').click(); pg.wait_for_timeout(1000)
        e = ecart(depart, image(fig))
        t(f"[{largeur}] chaque numéro mène à sa pièce, le bouton ramène", not rate and e < 0.005, f"{rate} ({e:.4f})")
        ligne = pg.locator(f"#{volet} .o3d-ligne").first
        ligne.click(position={"x": 40, "y": 20}); pg.wait_for_timeout(1100)
        a = ici()
        pg.locator(f"#{volet} .o3d-voir").nth(1).focus(); pg.keyboard.press("Enter"); pg.wait_for_timeout(1100)
        b, dit = ici(), bulle()
        fig.focus(); pg.keyboard.press("0"); pg.wait_for_timeout(1000)
        e = ecart(depart, image(fig))
        t(f"[{largeur}] une ligne de la légende vaut son numéro, au doigt et au clavier ; « 0 » ramène",
          a == sorted(noms)[0] and b == sorted(noms)[1] and dit.startswith(str(b)) and ici() is None and e < 0.005, f"({a}, {b}, « {dit} », {e:.4f})")
        # la molette, sur une pièce : tout près, jamais dedans
        fig.scroll_into_view_if_needed()
        x, y = next(p for p in (pg.evaluate(v + f".objet3d.gestes.ouEst({k})") for k in sorted(noms, reverse=True)) if p)      # une pièce cachée au départ (dans une borne) n'en a pas
        pg.mouse.move(x, y)
        for _ in range(45):
            pg.mouse.wheel(0, -240); pg.wait_for_timeout(30)
        pg.wait_for_timeout(500)
        prox, devant = loin() / d0, pg.evaluate(v + f".objet3d.gestes.devant({x}, {y})")
        t(f"[{largeur}] la molette mène tout près de la pièce, sans y entrer", prox < 0.09 and devant is not None and devant > 0.02 * d0,
          f"({prox:.3f} du départ ; la surface est à {(devant or 0) / d0:.3f})")
        for _ in range(70):
            pg.mouse.wheel(0, 240); pg.wait_for_timeout(20)
        fig.focus(); pg.keyboard.press("0"); pg.wait_for_timeout(900)
        e = ecart(depart, image(fig))
        t(f"[{largeur}] reculer puis « 0 » : la vue de départ", e < 0.005, f"({e:.4f})")

        # « Interroge-moi »
        jeu, panneau = pg.locator(f"#{volet} .o3d-jeu .o3d-btn"), pg.locator(f"#{volet} .o3d-panneau")
        texte = lambda: " ".join(panneau.inner_text().split())
        demande = lambda: next(k for k, x in noms.items() if x == pg.locator(f"#{volet} .o3d-demande b").inner_text())
        legende = pg.locator(f"#{volet} .o3d-noms-caches")
        t(f"[{largeur}] un bouton « 🎯 Interroge-moi », 44 px", jeu.count() == 1 and "Interroge-moi" in jeu.inner_text() and jeu.bounding_box()["height"] >= 44)
        jeu.click(); pg.wait_for_timeout(500)
        total, k = len(noms), demande()
        etiq = pg.evaluate(f"[...{v}.querySelectorAll('.o3d-pastille')].map(p => p.getAttribute('aria-label') || '')")
        t(f"[{largeur}] l'interrogation cache les noms : la légende, les étiquettes lues, la bulle", legende.count() == 1
          and pg.evaluate("(v) => getComputedStyle(document.querySelector('#' + v + ' .o3d-ligne')).visibility", volet) == "hidden"
          and etiq == [f"Numéro {i}" for i in sorted(noms)] and texte().startswith("Touche :"), f"({texte()[:60]} · {etiq[:2]})")
        faux = next(i for i in noms if i != k)
        toucher(faux)
        t(f"[{largeur}] un autre numéro : « Non, c'est … Cherche encore. », sans souffler, et la vue ne bouge pas",
          f"Non, c’est {noms[faux]}. Cherche encore." in texte() and demande() == k and not bulle() and ici() is None, f"({texte()[:90]})")
        toucher(k)
        t(f"[{largeur}] le bon numéro : « ✔ Oui », la pièce s'éclaire", f"✔ Oui, c’est {noms[k]}." in texte() and ecart(depart, image(fig)) > 0.0008,
          f"({ecart(depart, image(fig)):.4f})")
        pieces, clavier = [], False
        for i in range(1, total):
            k = demande()
            p = pg.evaluate(v + f".objet3d.gestes.ouEst({k})")
            if i == 1:                                                                          # au clavier : le numéro a le focus, Entrée répond
                pg.evaluate(f"(n) => [...{v}.querySelectorAll('.o3d-pastille')].find(q => q.textContent == n).focus()", k)
                pg.keyboard.press("Enter"); pg.wait_for_timeout(900); clavier = f"Oui, c’est {noms[k]}." in texte()
            elif p:                                                                             # la pièce elle-même
                pg.mouse.click(*p); pg.wait_for_timeout(900)
                pieces.append((k, f"Oui, c’est {noms[k]}." in texte()))
                if not pieces[-1][1]:
                    toucher(k)
            else:
                toucher(k)
        t(f"[{largeur}] on répond aussi au clavier, et en touchant la pièce elle-même", clavier and pieces and all(b for _, b in pieces), f"({clavier}, {pieces})")
        t(f"[{largeur}] à la fin : « {total - 1} sur {total} du premier coup », et les noms reviennent", f"{total - 1} sur {total} du premier coup" in texte()
          and legende.count() == 0 and pg.evaluate(f"{v}.querySelector('.o3d-pastille').getAttribute('aria-label') || ''") != "Numéro 1", f"({texte()[:120]})")
        jeu.click(); pg.wait_for_timeout(400)
        a = legende.count()
        fig.focus(); pg.keyboard.press("Escape"); pg.wait_for_timeout(400)
        b = legende.count()
        jeu.click(); pg.wait_for_timeout(400); arret = panneau.locator(".o3d-btn")
        haut = arret.bounding_box()["height"]; arret.click(); pg.wait_for_timeout(700)
        e = ecart(depart, image(fig))
        t(f"[{largeur}] l'interrogation se quitte à tout moment (Échap, « ✕ Arrêter » de 44 px), rien ne reste", a == 1 and b == 0 and legende.count() == 0
          and haut >= 44 and panneau.is_hidden() and e < 0.005, f"({e:.4f})")
        t(f"[{largeur}] rien n'est enregistré par la vue", not pg.evaluate("Object.keys(localStorage).concat(Object.keys(sessionStorage)).filter(k => /o3d|objet3d|interroge/i.test(k))"))

    def _calme(self, nav, page, ident, volet):
        """« Moins de mouvement » : la vue s'approche d'un coup, sans glisser."""
        pg = nav.new_page(viewport={"width": 800, "height": 700}, reduced_motion="reduce")
        pg.route("http*://**", lambda r: r.abort()); pg.goto(page.as_uri())
        pg.evaluate(f"""(() => {{ let e = document.getElementById({json.dumps(volet)});
            while (e) {{ if (e.tagName === 'DETAILS') e.open = true; e = e.parentElement; }} }})()""")
        pg.locator(f'.o3d-btn[aria-controls="{ident}"]').click(); pg.wait_for_selector(f"#{ident}.o3d-ouvert", timeout=60000); pg.wait_for_timeout(500)
        v = f"document.getElementById({json.dumps(ident)}).objet3d"
        r = pg.evaluate(f"""() => {{ const c = {v}.controles, d = [c.getDistance()]; {v}.gestes.toucher(1); d.push(c.getDistance());
            return new Promise(ok => setTimeout(() => ok(d.concat(c.getDistance())), 700)); }}""")
        self.t("« moins de mouvement » : la vue s'approche d'un coup", r[1] < 0.7 * r[0] and abs(r[1] - r[2]) < 1e-6, f"({[round(x, 2) for x in r]})")
        pg.close()

    def fin(self):
        ok = sum(1 for _, r in self.res if r)
        print(f"\n{ok}/{len(self.res)} tests passent" + (" — PANNE du navigateur" if self.panne else ""))
        if self.panne:
            return 2
        return 0 if ok == len(self.res) else 1
