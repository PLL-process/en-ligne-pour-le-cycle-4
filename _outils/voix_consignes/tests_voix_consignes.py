#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `_outils/voix_consignes/` (n°379) : relever, poser, retirer, sur des pages fabriquées — sans Piper (les
fichiers audio sont des leurres). La production par Piper se vérifie sur le poste de Pascal (`generer.py`).

    python3 _outils/voix_consignes/tests_voix_consignes.py

Codes de sortie (n°299) : 0 tout est vert · 1 un cas a échoué · 2 le banc n'a pas pu tourner.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
OUTILS = os.path.dirname(ICI)
PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>t</title></head><body>
<p class="consigne">Observe le lampadaire&nbsp;: note ses <b>deux</b> capteurs.</p>
<div class="consigne-grille"><p>Complète la grille.</p><pre>code = 1</pre></div>
<ul class="consignes"><li>Relis la question.</li><li>Choisis ta réponse.</li></ul>
<p class="consigne">Observe le lampadaire&nbsp;: note ses <b>deux</b> capteurs.</p>
<p>Texte qui n'est pas une consigne.</p>
</body></html>"""


def lancer(script, *args):
    p = subprocess.run([sys.executable, "-I", os.path.join(ICI, script), *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    for s in ("extraire.py", "poser.py", "commun.py", "lecteur.js", "lecteur.css"):
        if not os.path.isfile(os.path.join(ICI, s)):
            print("Fichier introuvable : " + s)
            return 2
    echecs = []
    with tempfile.TemporaryDirectory() as d:
        page = os.path.join(d, "sequence_essai.html")
        open(page, "w", encoding="utf-8").write(PAGE)
        code, out = lancer("extraire.py", page)
        fiche = os.path.join(d, "voix", "consignes.json")
        if code != 0 or not os.path.isfile(fiche):
            print("Le banc n'a pas pu relever les consignes :", out.strip())
            return 2
        cons = json.load(open(fiche, encoding="utf-8"))["pages"]["sequence_essai.html"]["consignes"]
        textes = [c["texte"] for c in cons]
        if textes != ["Observe le lampadaire : note ses deux capteurs.", "Complète la grille.",
                      "Relis la question. Choisis ta réponse."]:
            echecs.append("textes relevés : %s (le listing <pre> ne se lit pas ; deux consignes identiques = une voix)" % textes)
        if any(c["prise"] != "à produire" or c["dit"] != c["texte"] for c in cons):
            echecs.append("une consigne neuve n'est pas « à produire » avec « dit » = texte")
        # « dit » corrigé à la main : gardé à la relève suivante
        donnees = json.load(open(fiche, encoding="utf-8"))
        donnees["pages"]["sequence_essai.html"]["consignes"][1]["dit"] = "Complète la grille, s'il te plaît."
        json.dump(donnees, open(fiche, "w", encoding="utf-8"), ensure_ascii=False)
        lancer("extraire.py", page)
        if json.load(open(fiche, encoding="utf-8"))["pages"]["sequence_essai.html"]["consignes"][1]["dit"] != \
                "Complète la grille, s'il te plaît.":
            echecs.append("un « dit » corrigé à la main a été écrasé")
        code, out = lancer("extraire.py", "--verifier", page)
        if code != 0:
            echecs.append("--verifier dit périmée une fiche à jour (code %d)" % code)

        # Sans fichier audio : poser ne change rien.
        avant = open(page, encoding="utf-8").read()
        lancer("poser.py", page)
        if open(page, encoding="utf-8").read() != avant:
            echecs.append("poser a changé la page alors qu'aucune voix n'existe")

        # Deux leurres audio : la première consigne (.ogg) et la liste (.mp3).
        open(os.path.join(d, "voix", cons[0]["id"] + ".ogg"), "wb").write(b"OggS")
        open(os.path.join(d, "voix", cons[2]["id"] + ".mp3"), "wb").write(b"ID3")
        code, out = lancer("poser.py", page)
        apres = open(page, encoding="utf-8").read()
        if apres.count('class="voix-consigne"') != 3:   # la consigne répétée a aussi son bouton
            echecs.append("boutons posés : attendu 3, obtenu %d" % apres.count('class="voix-consigne"'))
        if apres.count('class="voix-lent"') != 1 or "voix-consignes v1 : début" not in apres:
            echecs.append("le « Plus lent » unique ou le lecteur manquent")
        if '<button type="button" class="voix-consigne" data-voix="voix/%s"' % cons[2]["id"] not in apres.split('<ul class="consignes">')[0]:
            echecs.append("le bouton d'une consigne-liste n'est pas posé juste avant elle")
        lancer("poser.py", page)
        if open(page, encoding="utf-8").read() != apres:
            echecs.append("poser n'est pas rejouable (deuxième passage différent)")
        code, out = lancer("poser.py", "--verifier", page)
        if code != 0:
            echecs.append("--verifier dit pas à jour une page à jour (code %d)" % code)

        # 21/12/2026 : un autre poseur ajoute son bloc APRÈS celui des voix — le bloc des voix reste à sa place, la page
        # est à jour ; un lecteur périmé est remplacé sur place, sans passer derrière le bloc voisin.
        suivi = apres.replace("</head>", "\n<!-- autre-bloc : début --><style>.x{}</style><!-- autre-bloc : fin -->\n</head>", 1)
        open(page, "w", encoding="utf-8").write(suivi)
        code, out = lancer("poser.py", "--verifier", page)
        if code != 0:
            echecs.append("--verifier dit pas à jour une page dont le bloc n'est plus le dernier de l'en-tête")
        perime = suivi.replace("<style>\n/* Voix des consignes", "<style>\n/* vieux */\n/* Voix des consignes", 1)
        open(page, "w", encoding="utf-8").write(perime)
        code, out = lancer("poser.py", "--verifier", page)
        if code != 1 or perime == suivi:
            echecs.append("--verifier ne voit pas un lecteur périmé (code %d)" % code)
        lancer("poser.py", page)
        if open(page, encoding="utf-8").read() != suivi:
            echecs.append("un lecteur périmé n'est pas remplacé sur place")
        open(page, "w", encoding="utf-8").write(apres)

        # Le contrôle de la n°379 lit la page posée : 3 consignes sur 4 s'écoutent, aucun bouton sans fichier.
        p = subprocess.run([sys.executable, "-I", os.path.join(OUTILS, "controle_voix_consignes.py"), page, "--strict",
                            "--json", os.path.join(d, "r.json")], capture_output=True, text=True)
        r = json.load(open(os.path.join(d, "r.json"), encoding="utf-8"))[0]
        if p.returncode != 0 or (r["consignes"], r["consignes_avec_voix"], r["V"]) != (4, 3, []):
            echecs.append("contrôle n°379 après pose : code %d, %s" % (p.returncode, (r["consignes"], r["consignes_avec_voix"], r["V"])))

        # La consigne-grille n'a pas de voix : pas de bouton ; le texte de la page n'a pas bougé hors boutons et lecteur.
        lancer("poser.py", "--retirer", page)
        if open(page, encoding="utf-8").read() != avant:
            echecs.append("--retirer ne rend pas la page d'origine")

    if echecs:
        print("✘ tests_voix_consignes : %d échec(s)" % len(echecs))
        for e in echecs:
            print("  - " + e)
        return 1
    print("✔ tests_voix_consignes : 12 cas verts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
