# -*- coding: utf-8 -*-
"""assembler.py — du modèle .glb aux fichiers que lit la page, pour n'importe quel objet 3D du site.

    python3 _outils/objet3d/assembler.py --page <page.html> --figure <id> --glb <modele.glb> [--titre "…"]

Tout ce qu'il faut est LU dans la figure de la page (une seule source) :
  data-o3d-modele   → où écrire le modèle en base64 (chemin relatif à la page) ;
  data-o3d-global   → le nom de la variable (window.MODELE_…) ;
  data-o3d-options  → direction de départ, pastilles, coupe ;
  <img src>         → l'affiche large (800 × 600, rendue ×2) ;
  <source srcset>   → l'affiche étroite (360 × 270, ×2, écrans de 600 px et moins).

1. Le modèle : le .glb en base64 dans un script classique, parce qu'une page ouverte en file:// (clé USB, réseau du
   collège) ne lit pas un .glb par fetch().
2. Les deux affiches (l'image fixe d'avant le clic, de l'impression et des postes sans WebGL) : la vue de départ
   elle-même, rendue par objet3d.js dans Chromium (rendu logiciel), pastilles comprises, fond transparent, palette de
   256 couleurs.

Généralise les assembleurs du vélo-cargo (5e_C3.1, 28/11/2026) et du presse-papier (atelier CAO, 05/12/2026).
Code de sortie : 0 écrit · 2 figure introuvable ou options illisibles (rien n'est écrit).
"""
import argparse
import base64
import html
import json
import re
import sys
import tempfile
from pathlib import Path

DEPOT = Path(__file__).resolve().parents[2]
COMMUN = DEPOT / "_ressources-communes" / "objet3d"


def figure(page, ident):
    s = page.read_text(encoding="utf-8")
    m = re.search(r'<figure class="o3d" id="' + re.escape(ident) + r'"(.*?)</figure>', s, re.S)
    if not m:
        sys.exit(f"PANNE — figure #{ident} introuvable dans {page.name} : rien n'est écrit (code 2)")
    bloc = m.group(1)

    def attr(nom, motif=r'="([^"]*)"'):
        a = re.search(nom + motif, bloc)
        return html.unescape(a.group(1)) if a else None
    f = {"modele": attr("data-o3d-modele"), "global": attr("data-o3d-global"),
         "options": attr("data-o3d-options", r"='([^']*)'"), "large": attr(r"<img[^>]*?\bsrc"),
         "etroite": attr(r"<source[^>]*?\bsrcset")}
    manque = [k for k, v in f.items() if not v]
    if manque:
        sys.exit(f"PANNE — figure #{ident} : il manque {manque} : rien n'est écrit (code 2)")
    try:
        json.loads(f["options"])
    except ValueError as e:
        sys.exit(f"PANNE — data-o3d-options illisible ({e}) : rien n'est écrit (code 2)")
    return f


def ecrire_modele(page, f, glb, titre):
    cible = (page.parent / f["modele"]).resolve()
    cible.parent.mkdir(parents=True, exist_ok=True)
    cible.write_text(f"/* {titre} — modèle simplifié (Blender, par script), en base64 : une page en file:// ne lit pas"
                     " un .glb par fetch(). Écrit par _outils/objet3d/assembler.py. */\n"
                     f'window.{f["global"]} = "' + base64.b64encode(glb.read_bytes()).decode() + '";\n',
                     encoding="utf-8")
    return cible


def ecrire_affiches(page, ident, f):
    from PIL import Image
    from playwright.sync_api import sync_playwright
    sorties = []
    modele = (page.parent / f["modele"]).resolve()
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
        for (l, h, rel) in ((800, 600, f["large"]), (360, 270, f["etroite"])):
            essai = Path(tmp) / "affiche.html"
            essai.write_text(f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="{(COMMUN / 'objet3d.css').as_uri()}">
<style>html,body{{margin:0;background:transparent;font-family:"Segoe UI",system-ui,-apple-system,sans-serif}}.o3d{{width:{l}px;height:{h}px;border:0;border-radius:0;background:transparent;margin:0;max-height:none}}</style></head>
<body><figure class="o3d" id="{ident}" data-o3d-moteur="{(COMMUN / 'objet3d.js').as_uri()}"
 data-o3d-modele="{modele.as_uri()}" data-o3d-global="{f['global']}"
 data-o3d-options='{html.escape(f["options"], quote=True)}'></figure><button type="button" class="o3d-btn" aria-controls="{ident}" hidden>3D</button>
<script src="{(COMMUN / 'objet3d-amorce.js').as_uri()}"></script></body></html>""", encoding="utf-8")
            pg = b.new_page(viewport={"width": l, "height": h}, device_scale_factor=2)
            pg.route("http*://**", lambda r: r.abort())        # rien ne vient du réseau
            pg.goto(essai.as_uri())
            pg.click(".o3d-btn")
            pg.wait_for_selector(".o3d-pastille", timeout=30000)
            pg.wait_for_timeout(700)
            brut = Path(tmp) / "brut.png"
            pg.locator("#" + ident).screenshot(path=str(brut), omit_background=True)
            pg.close()
            cible = (page.parent / rel).resolve()
            cible.parent.mkdir(parents=True, exist_ok=True)
            Image.open(brut).convert("RGBA").quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(cible, optimize=True)
            sorties.append(cible)
        b.close()
    return sorties


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--page", required=True, type=Path)
    ap.add_argument("--figure", required=True)
    ap.add_argument("--glb", required=True, type=Path)
    ap.add_argument("--titre", default="Objet 3D")
    a = ap.parse_args()
    page = a.page.resolve()
    f = figure(page, a.figure)
    for c in [ecrire_modele(page, f, a.glb, a.titre)] + ecrire_affiches(page, a.figure, f):
        print(c.relative_to(DEPOT), c.stat().st_size, "octets")


if __name__ == "__main__":
    main()
