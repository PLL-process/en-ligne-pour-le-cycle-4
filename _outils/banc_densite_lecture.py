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
# n°380 : trois blocs de 70 mots. A montre une image ; B n'a qu'une icône de 24 et une image repliée (aucune ne
# compte), mais son voisin A en a une ; C ouvre la séance 2 sans rien montrer ; D est un schéma dessiné par script.
SEPT = "texte " * 70
# Panneaux de séance qui ne sont pas des div : une section `.seance-panel` et un `role="tabpanel"` (Book Train).
PANNEAUX = ("<html><body><section class='seance-panel'><section><p>" + SEPT + "</p></section></section>"
            "<div role='tabpanel'><section><p>" + SEPT + "</p></section></div></body></html>")
VISUELS = ("<html><body><div class='seance-panel'>"
           "<section><p>" + SEPT + "</p><img src='a.png' alt='Le lampadaire et ses deux capteurs'></section>"
           "<section><p>" + SEPT + "</p><svg viewBox='0 0 24 24'><path d='M0 0'/></svg>"
           "<details><summary>Voir</summary><img src='b.png' alt='capture'></details></section></div>"
           "<div class='seance-panel'><section><p>" + SEPT + "</p></section>"
           "<section><p>" + SEPT + "</p><div class='schema' id='chaine'></div></section></div></body></html>")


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
        visuels = os.path.join(d, "visuels.html")
        open(page, "w", encoding="utf-8").write(PAGE)
        open(longue, "w", encoding="utf-8").write(LONGUE)
        open(visuels, "w", encoding="utf-8").write(VISUELS)
        panneaux = os.path.join(d, "panneaux.html")
        open(panneaux, "w", encoding="utf-8").write(PANNEAUX)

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
        elif not out.strip().split("\n")[-1].startswith("Bilan n°378"):
            echecs.append("la dernière ligne du résumé n'est pas le bilan n°378 (celle que garde l'audit hebdomadaire)")

        # n°378 : minutes de lecture pure à 128 mots par minute (180 mots → 1,4 min).
        code, out, _ = lancer(longue, "--json")
        r = json.loads(out)[0]
        if r["seances"]["séance 1"]["minutes"] != 1.4:
            echecs.append("minutes : attendu 1.4 pour 180 mots, obtenu %s" % r["seances"]["séance 1"]["minutes"])

        # n°380 : visuels par bloc (A 1, B 0 avec un voisin qui en a, C 0 seul, D 1 par le conteneur de schéma).
        code, out, _ = lancer(visuels, "--json")
        blocs = {b["bloc"]: b for b in json.loads(out)[0]["blocs"]}
        obtenu = [(blocs[k]["visuels"], blocs[k]["visuel_avant"]) for k in ("bloc 1", "bloc 2", "bloc 3", "bloc 4")]
        if obtenu != [(1, 0), (0, 1), (0, 0), (1, 0)]:
            echecs.append("visuels par bloc : attendu [(1, 0), (0, 1), (0, 0), (1, 0)], obtenu %s" % obtenu)

        code, out, _ = lancer(panneaux, "--json")
        n = sorted(json.loads(out)[0]["seances"])
        if n != ["séance 1", "séance 2"]:
            echecs.append("panneaux de séance (section, role=tabpanel) : attendu deux séances, obtenu %s" % n)

    if echecs:
        print("✘ banc_densite_lecture : %d échec(s)" % len(echecs))
        for e in echecs:
            print("  - " + e)
        return 1
    print("✔ banc_densite_lecture : 10 cas verts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
