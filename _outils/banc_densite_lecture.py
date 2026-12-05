#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `_outils/audit_densite_lecture.py` (n°377) : des pages fabriquées dont on connaît les comptes.

    python3 _outils/banc_densite_lecture.py

Codes de sortie (n°299) : 0 tout est vert · 1 un cas a échoué · 2 le banc n'a pas pu tourner.
"""
import json
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
OUTIL = os.path.join(ICI, "audit_densite_lecture.py")

# 19 mots visibles (le titre du volet compris), 18 repliés (la correction et le bloc caché), du code et un SVG
# qui ne comptent pas, trois choix de QCM qui ne doivent pas se coller en une seule phrase ; </head> absent exprès.
PAGE = """<!doctype html><html lang="fr"><head><title>Titre qui ne compte pas</title><style>p{color:red}</style>
<body>
<div class="seance-panel active">
<section class="card exercice"><h2>Activité un</h2>
<p>Observe le schéma du lampadaire. Note ses deux capteurs.</p>
<label>la lampe</label><label>le panneau solaire</label><label>la batterie</label>
<details class="correction"><summary>Correction</summary><p>Le capteur de lumière et le capteur de présence.</p></details>
<div hidden>Texte caché qui ne compte jamais pour la lecture</div>
<textarea>x = lire_luminosite()</textarea><pre>print(x)</pre><svg><text>étiquette</text></svg>
</section>
</div>
</body></html>
"""
LONGUE = "<html><body><div class='seance-panel'><section><p>" + "mot " * 180 + "</p></section></div></body></html>"


def lancer(*args):
    p = subprocess.run([sys.executable, "-I", OUTIL, *args], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def main():
    if not os.path.isfile(OUTIL):
        print("Outil introuvable : " + OUTIL)
        return 2
    echecs = []
    with tempfile.TemporaryDirectory() as d:
        page, longue = os.path.join(d, "page.html"), os.path.join(d, "longue.html")
        open(page, "w", encoding="utf-8").write(PAGE)
        open(longue, "w", encoding="utf-8").write(LONGUE)

        code, out, err = lancer(page, "--json")
        if code != 0:
            print("Le banc n'a pas pu lire la sortie JSON :", err.strip())
            return 2
        r = json.loads(out)[0]
        # Titre (2) + consigne (9) + trois choix (7) + « Correction » du résumé (1) = 19 mots visibles ;
        # la correction (9) + le bloc [hidden] (9) = 18 mots repliés.
        attendu = {"visibles": 19, "replies": 18, "seances": 1}
        obtenu = {"visibles": r["visible"]["mots"], "replies": r["replie"]["mots"], "seances": len(r["seances"])}
        for k, v in attendu.items():
            if obtenu[k] != v:
                echecs.append("%s : attendu %d, obtenu %d" % (k, v, obtenu[k]))
        if r["visible"]["phrases_longues"]:
            echecs.append("les choix de QCM ont été collés en une phrase longue")
        if "lire_luminosite" in out or "étiquette" in out:
            echecs.append("le code ou le SVG a été compté")

        code, _, _ = lancer(page, "--strict")
        if code != 0:
            echecs.append("--strict refuse une page légère (code %d)" % code)
        code, _, _ = lancer(longue, "--strict")
        if code != 1:
            echecs.append("--strict laisse passer un bloc de 180 mots (code %d)" % code)
        code, _, _ = lancer(longue)
        if code != 0:
            echecs.append("sans --strict, la mesure refuse (code %d) : la règle est en essai" % code)
        code, _, _ = lancer(os.path.join(d, "absente.html"))
        if code != 2:
            echecs.append("une page absente ne rend pas le code 2 (code %d)" % code)
        code, out, _ = lancer(d, "--muet")
        if code != 0 or "Densité de lecture" not in out:
            echecs.append("--muet ne donne pas le résumé")

    if echecs:
        print("✘ banc_densite_lecture : %d échec(s)" % len(echecs))
        for e in echecs:
            print("  - " + e)
        return 1
    print("✔ banc_densite_lecture : 6 cas verts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
