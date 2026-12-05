#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `_outils/controle_jetons_couleurs.py` (n°381, en essai) : des pages fabriquées dont on connaît le relevé.

    python3 _outils/tests_controle_jetons_couleurs.py

Codes de sortie (n°299) : 0 tout est vert · 1 un cas a échoué · 2 le banc n'a pas pu tourner.
"""
import json
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
OUTIL = os.path.join(ICI, "controle_jetons_couleurs.py")
PALETTE = {"jetons": {"--bg": {"valeur": "#050f24"}, "--ok": {"valeur": "#81fba1"}, "--energie": {"valeur": "#ffb454"}}}

# Conforme : la palette, deux couleurs en dur (dont une égale à un jeton), et un @media print qui ne compte pas.
CONFORME = """<html><head><style>:root{--bg:#050f24;--ok:#81FBA1;--perso:#123456}
.a{color:#ffb454}.b{border-color:#abc}
@media print{.a{color:#000}.b{background:#fff}}</style></head><body></body></html>"""
# Écart : --ok n'a pas la valeur de la palette (J1), écrit en notation courte.
ECART = """<html><head><style>:root{--bg:#050f24;--ok:#2a6}</style></head><body></body></html>"""
# Variante claire (synthèse papier) : pas un J1.
CLAIRE = """<html><head><style>:root{--bg:#f4f7fb;--ok:#176b45}</style></head><body></body></html>"""
# Sans palette (J2).
SANS = """<html><head><style>body{background:#000;color:#abc}</style></head><body></body></html>"""


def lancer(*args):
    p = subprocess.run([sys.executable, "-I", OUTIL, *args], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def main():
    if not os.path.isfile(OUTIL):
        print("Outil introuvable : " + OUTIL)
        return 2
    echecs = []
    with tempfile.TemporaryDirectory() as d:
        palette = os.path.join(d, "palette.json")
        json.dump(PALETTE, open(palette, "w", encoding="utf-8"))
        chemins = {}
        for nom, contenu in (("conforme", CONFORME), ("ecart", ECART), ("claire", CLAIRE), ("sans", SANS)):
            chemins[nom] = os.path.join(d, nom + ".html")
            open(chemins[nom], "w", encoding="utf-8").write(contenu)
        sortie = os.path.join(d, "releve.json")
        code, out, err = lancer(*chemins.values(), "--palette", palette, "--json", sortie)
        if code != 0:
            print("Le banc n'a pas pu lire le relevé :", err.strip() or out.strip())
            return 2
        r = {os.path.basename(x["fichier"]): x for x in json.load(open(sortie, encoding="utf-8"))}
        c = r["conforme.html"]
        if c["J1"] or not c["palette_commune"] or c["couleurs_en_dur"] != 2 or c["egales_a_un_jeton"] != ["#ffb454"]:
            echecs.append("page conforme : J1 %s, palette %s, en dur %s, égales %s (attendu [], True, 2, ['#ffb454'] ; "
                          "le @media print ne compte pas)" % (c["J1"], c["palette_commune"], c["couleurs_en_dur"],
                                                              c["egales_a_un_jeton"]))
        if r["ecart.html"]["J1"] != [["--ok", "#22aa66", "#81fba1"]]:
            echecs.append("écart : attendu --ok #22aa66 (palette #81fba1), obtenu %s" % r["ecart.html"]["J1"])
        if r["claire.html"]["J1"] or not r["claire.html"]["variante_claire"]:
            echecs.append("une synthèse claire est comptée comme un écart")
        if r["sans.html"]["palette_commune"]:
            echecs.append("une page sans :root passe pour avoir la palette")
        if not out.strip().split("\n")[-1].startswith("Bilan n°381"):
            echecs.append("la dernière ligne n'est pas le bilan n°381 (celle que garde l'audit hebdomadaire)")

        code, _, _ = lancer(chemins["ecart"], "--palette", palette, "--strict")
        if code != 1:
            echecs.append("--strict laisse passer un J1 (code %d)" % code)
        code, _, _ = lancer(chemins["claire"], chemins["sans"], "--palette", palette, "--strict")
        if code != 0:
            echecs.append("--strict refuse une variante claire ou une page sans palette (code %d)" % code)
        code, _, _ = lancer(chemins["conforme"], "--palette", os.path.join(d, "absente.json"))
        if code != 2:
            echecs.append("une palette illisible ne rend pas le code 2 (code %d)" % code)

    if echecs:
        print("✘ tests_controle_jetons_couleurs : %d échec(s)" % len(echecs))
        for e in echecs:
            print("  - " + e)
        return 1
    print("✔ tests_controle_jetons_couleurs : 8 cas verts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
