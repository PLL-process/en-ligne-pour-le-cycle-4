# -*- coding: utf-8 -*-
"""Contrôle de la clé de voûte n°392 : les numéros d'un film se touchent (20/12/2026).

    python3 _outils/controle_film_reperes.py

IL REFUSE
  R1  une affiche de film (attribut `poster` d'une <video> d'une page des thèmes) qui porte au moins trois pastilles
      numérotées et qui n'est pas dans `_outils/film_reperes/reperes.json` ; de même l'image fixe d'un objet 3D
      (les deux affiches d'une <figure class="o3d">, 20/12/2026 : « Les numéros des objets en 3D aussi […] Partout ») ;
  R2  une page qui montre un film de `reperes.json` sans le bloc à jour (`_outils/film_reperes/poser.py`) ;
  R3  un repère de `reperes.json` qui ne tombe sur aucune pastille de son affiche (à plus de 12 px de la plus proche) :
      l'affiche a été refaite, les positions sont à relever de nouveau (`detecter.py`).

Sortie : 0 rien à refuser · 1 au moins un refus · 2 aucune affiche lue (règle d'or n°299).
"""
import json
import pathlib
import re
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "_outils" / "film_reperes"))
from detecter import disque, pastilles, pastilles_film3d, pastilles_o3d  # noqa: E402


def main():
    D = json.loads((RACINE / "_outils/film_reperes/reperes.json").read_text(encoding="utf-8"))
    refus, lues, vues = [], 0, set()
    for page in sorted(RACINE.glob("theme-*/**/*.html")):
        if "_archive" in page.parts:
            continue
        html = page.read_text(encoding="utf-8")
        sources = [(m.group(1), pastilles_o3d if m.group(1).endswith("_pieces.jpg") else pastilles_film3d if m.group(1).endswith("_fonctionnement.jpg") else pastilles)
                   for m in re.finditer(r"<video\b[^>]*\bposter=\"([^\"]+)\"", html)]
        for f in re.finditer(r"<figure\b[^>]*data-o3d-modele=.*?</figure>", html, re.S):
            sources += [(s, pastilles_o3d) for s in re.findall(r"(?:src|srcset)=\"([^\"]+\.(?:png|jpe?g|webp))\"", f.group(0))]
        for src, trouver in sources:
            affiche = (page.parent / src).resolve()
            if affiche in vues or not affiche.exists():
                continue
            vues.add(affiche)
            lues += 1
            p = trouver(affiche)
            if len(p) >= 3 and affiche.name not in D:
                refus.append(("R1", affiche, "%d pastilles, absente de reperes.json" % len(p)))
            if affiche.name in D:
                for n, x, y in D[affiche.name]["reperes"]:
                    if n in D[affiche.name].get("estompes", []):
                        continue
                    if (not p or min((x - a) ** 2 + (y - b) ** 2 for a, b in p) > 144) and not disque(affiche, x, y):
                        refus.append(("R3", affiche, "repère %d (%d, %d) hors de toute pastille" % (n, x, y)))
    r = subprocess.run([sys.executable, str(RACINE / "_outils/film_reperes/poser.py"), "--verifier"],
                       capture_output=True, text=True)
    for ligne in r.stdout.splitlines():
        if ligne.startswith("✘"):
            refus.append(("R2", ligne[2:].split(" : ")[0], "bloc absent ou pas à jour (poser.py)"))
    if lues == 0:
        print("⛔ EN PANNE — aucune affiche de film lue : ce contrôle n'a rien vérifié (n°299).")
        return 2
    for code, quoi, pourquoi in refus:
        print("✘ %s  %s\n     %s" % (code, quoi, pourquoi))
    print("%d affiche(s) lue(s) · %d dans reperes.json · %d refus" % (lues, sum(1 for a in vues if a.name in D), len(refus)))
    if refus:
        return 1
    print("✅ chaque film à pastilles numérotées a ses repères à toucher, posés à jour")
    return 0


if __name__ == "__main__":
    sys.exit(main())
