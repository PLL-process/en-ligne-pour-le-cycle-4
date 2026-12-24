#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""affiches.py — les deux affiches d'un objet 3D réaliste : la vue de départ, pastilles comprises, au meilleur rendu.
    python3 affiches.py --page <page.html> --figure <id>
Même travail que la seconde moitié de ../assembler.py (tout est LU dans la figure de la page : modèle, options, noms des affiches), avec
deux différences : la vue est forcée en « finesse haute » (sur une machine sans carte graphique, elle passerait en mode poste lent) et on
attend que l'image se soit affinée ; une affiche nommée .webp garde des ombres douces, là où un .png de 256 couleurs fait des paliers.
Fond transparent : la feuille de style pose le studio clair derrière à l'écran, et rien à l'impression.
Écrit <img src> (800 × 600, ×2) et <source srcset> (360 × 270, ×2) ; affiche la place des numéros, pour _outils/film_reperes/reperes.json."""
import argparse, io, json, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembler import COMMUN, figure

ap = argparse.ArgumentParser(description=__doc__.split("\n")[0]); ap.add_argument("--page", required=True, type=Path); ap.add_argument("--figure", required=True); a = ap.parse_args()
page = a.page.resolve(); f = figure(page, a.figure); o = json.loads(f["options"]); modele = (page.parent / f["modele"]).resolve()
if o.get("rendu") != "realiste": sys.exit("cette figure n'a pas « rendu : realiste » : prendre ../assembler.py")


def estomper(im):
    """L'ombre au sol s'efface avant le bord de l'affiche : dans une figure plus large qu'elle, elle s'arrêterait net. L'objet, lui, ne bouge pas."""
    t = np.asarray(im).astype(np.float32); h, w = t.shape[:2]; d = np.minimum(np.minimum(np.arange(w)[None], np.arange(w)[None, ::-1]) / (0.10 * w), np.minimum(np.arange(h)[:, None], np.arange(h)[::-1, None]) / (0.10 * h)); d = np.clip(d, 0, 1)
    ombre = (t[..., 3] < 250) & (np.abs(t[..., :3] - np.array([5, 11, 24])).max(-1) < 14 + 1500 / np.maximum(t[..., 3], 1)); k = np.where(ombre, d * d * (3 - 2 * d), 1); t[..., 3] *= k; return Image.fromarray(np.round(t).astype(np.uint8), "RGBA")


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); reperes = {}
    for l, h, rel in ((800, 600, f["large"]), (360, 270, f["etroite"])):
        essai = Path(tmp) / "affiche.html"; essai.write_text(f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="{(COMMUN / 'objet3d.css').as_uri()}">
<style>html,body{{margin:0;background:transparent;font-family:"Segoe UI",system-ui,-apple-system,sans-serif}}.o3d{{width:{l}px;height:{h}px;border:0;border-radius:0;background:transparent;margin:0;max-height:none}}</style></head>
<body><figure class="o3d"></figure><script src="{(COMMUN / 'objet3d.js').as_uri()}"></script><script src="{modele.as_uri()}"></script></body></html>""", encoding="utf-8")
        pg = b.new_page(viewport={"width": l, "height": h}, device_scale_factor=2, reduced_motion="reduce"); pg.route("http*://**", lambda r: r.abort()); pg.goto(essai.as_uri())
        pg.evaluate("([o, nom]) => Objet3D.monter(document.querySelector('.o3d'), {...o, finesse: 'haute', modele: window[nom]}).then(v => { window.VUE = v; })", [o, f["global"]])
        pg.wait_for_function("window.VUE && VUE.etat().affine", timeout=600000, polling=250); pg.wait_for_timeout(200)
        im = Image.open(io.BytesIO(pg.locator(".o3d").screenshot(omit_background=True))).convert("RGBA"); im = estomper(im); cible = (page.parent / rel).resolve(); cible.parent.mkdir(parents=True, exist_ok=True)
        if cible.suffix == ".webp": im.save(cible, quality=80, alpha_quality=92, method=6)
        else: im.quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(cible, optimize=True)
        n = pg.evaluate("[...document.querySelectorAll('.o3d-pastille')].map(q => { const r = q.getBoundingClientRect(); return [+q.textContent, Math.round(2 * (r.x + r.width / 2)), Math.round(2 * (r.y + r.height / 2)), !!q.closest('.o3d-cachee')]; })")
        reperes[cible.name] = {"taille": list(im.size), "reperes": [q[:3] for q in n], **({"estompes": [q[0] for q in n if q[3]]} if any(q[3] for q in n) else {})}; print("✔", cible.name, im.size, cible.stat().st_size // 1024, "Ko", flush=True); pg.close()
    b.close()
print(json.dumps(reperes, ensure_ascii=False))
