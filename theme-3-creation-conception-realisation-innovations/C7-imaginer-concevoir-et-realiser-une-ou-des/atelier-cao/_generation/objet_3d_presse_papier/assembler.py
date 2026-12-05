# -*- coding: utf-8 -*-
"""assembler.py — du modèle presse_papier.glb (écrit par generer.py, Blender) aux fichiers que lit le TP 4e.

    python3 generer.py && python3 assembler.py && python3 ../build_tp.py ../../scenarios/tp_4e_socle_assemblage.json

1. Images/presse_papier_3d_modele.js : le .glb en base64 dans un script classique (window.MODELE_PRESSE_PAPIER),
   parce qu'une page ouverte en file:// (clé USB, réseau du collège) ne lit pas un .glb par fetch().
2. Les deux affiches (l'image fixe que la page montre avant le clic, à l'impression et sans WebGL) : la vue de départ
   elle-même, rendue par objet3d.js dans Chromium, pastilles comprises, fond transparent. Deux tailles (800 × 600 et
   360 × 270, rendues ×2), palette de 256 couleurs, comme le vélo-cargo (5e_C3.1).

Les options (direction, pastilles, coupe) sont LUES dans le scénario du TP (champ `objet_3d`) : une seule source.
"""
import base64
import html
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent
ATELIER = ICI.parents[1]
DEPOT = ATELIER.parents[2]
SCENARIO = ATELIER / "scenarios" / "tp_4e_socle_assemblage.json"
COMMUN = DEPOT / "_ressources-communes" / "objet3d"


def objet_3d():
    s = json.loads(SCENARIO.read_text(encoding="utf-8"))
    o = s.get("objet_3d")
    if not o:
        print("PANNE — le scénario n'a pas de champ « objet_3d » : rien n'est écrit (code 2)", file=sys.stderr)
        sys.exit(2)
    return o


def ecrire_modele(o):
    glb = (ICI / "presse_papier.glb").read_bytes()
    cible = ATELIER / o["modele"]
    cible.write_text("/* Modèle simplifié du presse-papier « dé sur sa pointe » du TP 4e (_generation/objet_3d_presse_papier/"
                     "generer.py, Blender), cotes du Variable Studio du TP, en base64 : une page en file:// ne lit pas un .glb"
                     " par fetch(). Écrit par assembler.py. */\nwindow.%s = \"%s\";\n" % (o["global"], base64.b64encode(glb).decode()),
                     encoding="utf-8")
    return cible


def ecrire_affiches(o):
    opts = json.dumps(o["options"], ensure_ascii=False)
    sorties = []
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
        for (l, h, cle) in ((800, 600, "affiche"), (360, 270, "affiche_etroite")):
            page = Path(tmp) / "affiche.html"
            page.write_text(f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="{(COMMUN / 'objet3d.css').as_uri()}">
<style>html,body{{margin:0;background:transparent;font-family:"Segoe UI",system-ui,-apple-system,sans-serif}}.o3d{{width:{l}px;height:{h}px;border:0;border-radius:0;background:transparent;margin:0;max-height:none}}</style></head>
<body><figure class="o3d" id="pp3d" data-o3d-moteur="{(COMMUN / 'objet3d.js').as_uri()}"
 data-o3d-modele="{(ATELIER / o['modele']).as_uri()}" data-o3d-global="{o['global']}"
 data-o3d-options='{html.escape(opts, quote=True)}'></figure><button type="button" class="o3d-btn" aria-controls="pp3d" hidden>3D</button>
<script src="{(COMMUN / 'objet3d-amorce.js').as_uri()}"></script></body></html>""", encoding="utf-8")
            pg = b.new_page(viewport={"width": l, "height": h}, device_scale_factor=2)
            pg.route("http*://**", lambda r: r.abort())        # rien ne vient du réseau
            pg.goto(page.as_uri())
            pg.click(".o3d-btn")
            pg.wait_for_selector(".o3d-pastille", timeout=20000)
            pg.wait_for_timeout(600)
            brut = Path(tmp) / (cle + ".png")
            pg.locator("#pp3d").screenshot(path=str(brut), omit_background=True)
            pg.close()
            cible = ATELIER / o[cle]
            Image.open(brut).convert("RGBA").quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(cible, optimize=True)
            sorties.append(cible)
        b.close()
    return sorties


if __name__ == "__main__":
    o = objet_3d()
    for f in [ecrire_modele(o)] + ecrire_affiches(o):
        print(f.relative_to(DEPOT), f.stat().st_size, "octets")
