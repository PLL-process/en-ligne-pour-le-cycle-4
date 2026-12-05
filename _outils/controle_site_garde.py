#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""controle_site_garde.py — règle d'or n°384 : le site se garde hors ligne.

    python3 _outils/controle_site_garde.py

Vérifie, sans rien écrire : chaque page vivante porte le bloc « réseau » de `_outils/hors_ligne/` à jour (sauf les
pages de `en_attente.txt`, comptées), `fichiers.json` est à jour, `hors-ligne.html` est ce que `page_secours.py`
écrit, et `sw.js` et `manifeste.webmanifest` sont à la racine. Le banc navigateur est `hors_ligne/banc_hors_ligne.py`.

Sortie (n°299) : 0 tout est à jour · 1 au moins un écart (relancer `hors_ligne/poser.py --tout`) · 2 rien lu.
"""
import importlib.util
import json
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent


def charger(nom):
    spec = importlib.util.spec_from_file_location("hl_" + nom, ICI / "hors_ligne" / (nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    code = 0
    for f in ("sw.js", "manifeste.webmanifest", "hors-ligne.html"):
        if not (RACINE / f).exists():
            print("✘ %s absent de la racine" % f)
            code = 1
    try:
        man = json.loads((RACINE / "manifeste.webmanifest").read_text(encoding="utf-8"))
        for i in man.get("icons", []):
            if not (RACINE / i["src"]).exists():
                print("✘ icône du manifeste absente : %s" % i["src"])
                code = 1
    except (OSError, ValueError) as e:
        print("✘ manifeste illisible : %s" % e)
        code = 1
    if charger("page_secours").main(["--verifier"]):
        code = 1
    r = charger("poser").main(["--verifier", "--tout"])
    if r == 2:
        return 2
    return max(code, r)


if __name__ == "__main__":
    sys.exit(main())
