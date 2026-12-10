#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `relire_dit.py` (n°379, en essai) : un outil se prouve par ce qu'il relève, par ce qu'il laisse passer, et
par ce qu'il n'écrase jamais.

    python3 _outils/voix_consignes/tests_relire_dit.py

Codes de sortie (n°299) : 0 tout est vert · 1 un cas a échoué · 2 le banc n'a pas pu tourner.
"""
import json
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>t</title></head><body>
<p class="consigne">Règle le seuil à 20 °C, puis coche ✔ la ligne.</p>
<p class="consigne">Branche la LED sur le port A0 (le port analogique de gauche) avant d'allumer.</p>
<p class="consigne">Observe le lampadaire, puis note ses deux capteurs.</p>
<p class="consigne">Note la mesure, ex. 3,5 V au repos.</p>
<p>Texte qui n'est pas une consigne.</p>
</body></html>"""


def lancer(*args):
    p = subprocess.run([sys.executable, "-I", os.path.join(ICI, "relire_dit.py"), *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    if not os.path.isfile(os.path.join(ICI, "relire_dit.py")):
        print("Fichier introuvable : relire_dit.py")
        return 2
    import relire_dit as R
    echecs = []
    # 1. ce qui se relève, et ce qui passe
    codes = {c for c, _ in R.releves("Règle le seuil à 20 °C, puis coche ✔ la ligne.")}
    if codes != {"P1", "P2"}:
        echecs.append("« 20 °C … coche ✔ » devait relever P1 et P2, relève %s" % sorted(codes))
    codes = {c for c, _ in R.releves("Branche la LED sur le port A0 (le port analogique de gauche) avant d'allumer.")}
    if codes != {"P3", "P5"}:
        echecs.append("« la LED … (…) » devait relever P3 et P5, relève %s" % sorted(codes))
    if R.releves("Observe le lampadaire, puis note ses deux capteurs."):
        echecs.append("une consigne propre a été signalée")
    if R.releves("Le port A0 lit 3,5 au repos."):
        echecs.append("« A0 » ou « 3,5 » a été pris pour un sigle ou un symbole")
    if {c for c, _ in R.releves("Note la mesure, ex. 3,5 V au repos.")} != {"P2", "P4"}:
        echecs.append("« ex. » et « 3,5 V » devaient relever P4 et P2")
    if "III" in str(R.releves("Lis la partie III du dossier.")):
        echecs.append("un nombre romain a été pris pour un sigle")
    # 2. la proposition
    p = R.proposer("Règle le seuil à 20 °C, puis attends 5 min, ex. jusqu'à 60 %.")
    if p != "Règle le seuil à 20 degrés Celsius, puis attends 5 minutes, par exemple jusqu'à 60 pour cent.":
        echecs.append("proposition inattendue : « %s »" % p)
    p = R.proposer("🔊 Écoute la consigne, puis coche ✔ la ligne.")
    if not p.startswith("Écoute") or "✔" not in p:
        echecs.append("le pictogramme de tête devait partir et celui du milieu rester : « %s »" % p)
    if R.proposer("Branche la LED sur le port A0.") != "Branche la LED sur le port A0.":
        echecs.append("un sigle a été changé seul")
    # 3. sur une page : mesure, --strict, --proposer, et rien d'écrasé
    with tempfile.TemporaryDirectory() as d:
        page = os.path.join(d, "sequence_essai.html")
        with open(page, "w", encoding="utf-8") as f:
            f.write(PAGE)
        code, sortie = lancer(page, "--muet")
        if code != 0 or "4 consigne(s)" not in sortie:
            echecs.append("mesure : code %d, sortie « %s »" % (code, sortie.strip()[-120:]))
        code, _ = lancer(page, "--strict", "--muet")
        if code != 1:
            echecs.append("--strict devait sortir 1 (consignes à relire), sort %d" % code)
        # fiche : une consigne déjà validée à l'oreille, une à produire avec son « dit » corrigé à la main
        cons = R.lire(page)
        fiche = {"pages": {"sequence_essai.html": {"consignes": [
            {"id": cons[0][0], "texte": cons[0][1], "dit": cons[0][1], "prise": "validée à l'oreille"},
            {"id": cons[1][0], "texte": cons[1][1], "dit": "Branche la L E D sur le port A zéro.", "prise": "à produire"},
            {"id": cons[3][0], "texte": cons[3][1], "dit": cons[3][1], "prise": "à produire"}]}}}
        os.makedirs(os.path.join(d, "voix"))
        with open(os.path.join(d, "voix", "consignes.json"), "w", encoding="utf-8") as f:
            json.dump(fiche, f, ensure_ascii=False)
        code, sortie = lancer(page, "--proposer", "--muet")
        apres = json.load(open(os.path.join(d, "voix", "consignes.json"), encoding="utf-8"))["pages"]["sequence_essai.html"]["consignes"]
        if apres[0]["dit"] != cons[0][1]:
            echecs.append("une prise validée à l'oreille a été réécrite")
        if apres[1]["dit"] != "Branche la L E D sur le port A zéro.":
            echecs.append("un « dit » corrigé à la main a été écrasé")
        if apres[2]["dit"] != "Note la mesure, par exemple 3,5 volts au repos.":
            echecs.append("le « dit » proposé est inattendu : « %s »" % apres[2]["dit"])
        if "1 « dit » proposé(s)" not in sortie:
            echecs.append("--proposer devait annoncer 1 proposition : « %s »" % sortie.strip()[-160:])
        code, _ = lancer(os.path.join(d, "absente.html"), "--muet")
        if code != 2:
            echecs.append("rien lu devait sortir 2, sort %d" % code)
    if echecs:
        print("✘ tests_relire_dit :\n  - " + "\n  - ".join(echecs))
        return 1
    print("✔ tests_relire_dit : 14 cas verts (relevés, propositions, fiche jamais écrasée, codes 0/1/2)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
