#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `_outils/controle_voix_consignes.py` (n°379, en essai) : des pages fabriquées dont on connaît le relevé.

    python3 _outils/tests_controle_voix_consignes.py

Codes de sortie (n°299) : 0 tout est vert · 1 un cas a échoué · 2 le banc n'a pas pu tourner.
"""
import json
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
OUTIL = os.path.join(ICI, "controle_voix_consignes.py")

# Trois consignes : la première a son bouton et son fichier, la deuxième un bouton sans fichier (V), la troisième
# rien ; une consigne rangée dans une autre ne compte pas deux fois.
PAGE = """<!doctype html><html lang="fr"><body>
<div class="consigne"><button type="button" class="voix-consigne" data-voix="voix/c1">🔊 Écouter</button>
  <p>Observe le lampadaire.</p><span class="consigne-grille">Complète la grille.</span></div>
<p class="verif-consigne"><button type="button" class="voix-consigne" data-voix="voix/c2">🔊 Écouter</button> Relis.</p>
<ol class="consignes"><li>Note les deux capteurs.</li></ol>
</body></html>"""
AUTO = """<html><body><p class="consigne">Écoute.</p><audio src="voix/c1.opus" autoplay></audio></body></html>"""
NAVIGATEUR = """<html><body><p class="consigne">Lis.</p><script>speechSynthesis.speak(new SpeechSynthesisUtterance("x"))</script></body></html>"""
# Un lecteur pas à pas qui écrit le début du nom : la voix est naturelle, le navigateur n'est qu'un secours.
PREFIXE = """<html><body><script>var o = {voix: "Audio/film_scene"}; if (!o) speechSynthesis.cancel();</script></body></html>"""
# 21/12/2026 : une page qui a des fichiers audio, mais dont un lecteur d'exercice ne parle qu'avec le navigateur.
WIDGET = """<html><body><p class="consigne">Consigne <button class="voix-consigne" data-voix="voix/c1">🔊</button></p>
<script>b.onclick=()=>speechSynthesis.speak(new SpeechSynthesisUtterance(t));</script></body></html>"""
RENVOI = """<html><head><meta http-equiv="refresh" content="0; url=autre.html"></head><body><p class="consigne">x</p></body></html>"""


def lancer(*args):
    p = subprocess.run([sys.executable, "-I", OUTIL, *args], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def main():
    if not os.path.isfile(OUTIL):
        print("Outil introuvable : " + OUTIL)
        return 2
    echecs = []
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "voix"))
        os.makedirs(os.path.join(d, "Audio"))
        open(os.path.join(d, "voix", "c1.opus"), "wb").write(b"OggS")
        open(os.path.join(d, "Audio", "film_scene1.mp3"), "wb").write(b"ID3")
        chemins = {}
        for nom, contenu in (("page", PAGE), ("auto", AUTO), ("navigateur", NAVIGATEUR), ("prefixe", PREFIXE),
                             ("renvoi", RENVOI), ("widget", WIDGET)):
            chemins[nom] = os.path.join(d, nom + ".html")
            open(chemins[nom], "w", encoding="utf-8").write(contenu)
        sortie = os.path.join(d, "releve.json")

        code, out, err = lancer(*[chemins[k] for k in ("page", "auto", "navigateur", "prefixe", "renvoi")],
                                "--json", sortie)
        if code != 0:
            print("Le banc n'a pas pu lire le relevé :", err.strip() or out.strip())
            return 2
        r = {os.path.basename(x["fichier"]): x for x in json.load(open(sortie, encoding="utf-8"))}
        attendu = {"page.html": (3, 1, ["voix/c2"], 0, False), "auto.html": (1, 0, [], 1, False),
                   "navigateur.html": (1, 0, [], 0, True), "prefixe.html": (0, 0, [], 0, False)}
        for f, (cons, avec, v, auto, n) in attendu.items():
            x = r.get(f)
            if x is None:
                echecs.append("%s : absent du relevé" % f)
                continue
            obtenu = (x["consignes"], x["consignes_avec_voix"], x["V"], x["A"], x["N"])
            if obtenu != (cons, avec, v, auto, n):
                echecs.append("%s : attendu %s, obtenu %s" % (f, (cons, avec, v, auto, n), obtenu))
        if "renvoi.html" in r:
            echecs.append("une page de renvoi a été lue")
        if r.get("prefixe.html") and not r["prefixe.html"]["voix_naturelle"]:
            echecs.append("la voix écrite par son début de nom n'a pas été reconnue")
        if not out.strip().split("\n")[-1].startswith("Bilan n°379"):
            echecs.append("la dernière ligne n'est pas le bilan n°379 (celle que garde l'audit hebdomadaire)")

        code, _, _ = lancer(chemins["page"], "--strict")
        if code != 1:
            echecs.append("--strict laisse passer un bouton sans fichier (code %d)" % code)
        code, _, _ = lancer(chemins["widget"], "--strict")
        if code != 1:
            echecs.append("--strict laisse passer un lecteur qui ne parle qu'avec le navigateur dans une page à fichiers audio (code %d)" % code)
        code, _, _ = lancer(chemins["navigateur"], "--strict")
        if code != 1:   # depuis le 21/12/2026 (Pascal) : la seule synthèse du navigateur est un refus
            echecs.append("--strict laisse passer une page qui ne parle qu'avec la synthèse du navigateur (code %d)" % code)
        code, _, _ = lancer(os.path.join(d, "absente.html"))
        if code != 2:
            echecs.append("aucune page lue ne rend pas le code 2 (code %d)" % code)

    if echecs:
        print("✘ tests_controle_voix_consignes : %d échec(s)" % len(echecs))
        for e in echecs:
            print("  - " + e)
        return 1
    print("✔ tests_controle_voix_consignes : 8 cas verts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
