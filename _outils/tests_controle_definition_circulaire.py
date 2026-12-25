#!/usr/bin/env python3
"""tests_controle_definition_circulaire.py — banc de `controle_definition_circulaire.py` (codes 0 / 1 / 2).

Chaque cas est une petite liste de définitions, écrite ici, et ce que les quatre lectures doivent y trouver.
    python3 _outils/tests_controle_definition_circulaire.py
Sortie 0 : tous les cas verts · 1 : un cas rouge · 2 : le contrôle n'a pas pu être chargé (n°299).
"""
import json
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
try:
    import controle_definition_circulaire as c
except Exception as e:  # noqa: BLE001
    print("⛔ contrôle non chargé : %s (n°299)" % e)
    sys.exit(2)

CAS = [
    # (nom, entrées [(mot, formes, définition)], attendu {D1, D2, D3, D4})
    ("définition propre", [("capteur", ["capteur", "capteurs"],
                            "Un composant qui mesure une grandeur et la transforme en signal.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("D1 : le mot dans sa définition", [("caduc", ["caduc", "caduque"],
                                         "Un savoir-faire caduc est un savoir-faire qui ne sert plus.")],
     dict(D1=1, D2=0, D3=0, D4=0)),
    ("D1 : une autre forme du mot", [("résidentiel", ["résidentiel", "résidentielles"],
                                      "Qui concerne les zones résidentielles.")],
     dict(D1=1, D2=0, D3=0, D4=0)),
    ("pas D1 : l'exemple après le deux-points nomme le mot", [("caduc", ["caduc", "caduque"],
                                                              "Qui ne vaut plus, qui n'a plus cours : un savoir-faire caduc ne sert plus.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("pas D1 : l'exemple « Ici, … » nomme le mot", [("variable", ["variable", "variables"],
                                                     "Une boîte qui garde une valeur. Ici, la variable H garde l'humidité.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("pas D1 : le sujet « Une innovation est… »", [("innovation", ["innovation", "innovations"],
                                                    "Une innovation est une nouveauté mise à la disposition de ceux qui s'en servent.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("pas D1 : le sujet « Le guet, c'est … »", [("guet", ["guet"], "Le guet, c'est le fait de surveiller pour ne pas être surpris.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    # 25/12/2026 — le sujet en tête, quel que soit le verbe (dix D1 du thème 1 relus : aucun n'était circulaire)
    ("pas D1 : le sujet en tête, un autre verbe que « être »", [("Évolution technologique", ["évolution technologique"],
      "Une évolution technologique améliore ce qui existe déjà. Elle fait mieux la même chose.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("pas D1 : le sigle en tête, « veut dire »", [("méthode APTE", ["méthode APTE", "APTE"],
      "APTE veut dire APplication aux Techniques d'Entreprise : la méthode d'où vient la bête à cornes.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("pas D1 : le sujet en tête, le signe « = »", [("matériau", ["matériau", "matériaux"], "Un matériau = une matière, choisie pour des propriétés.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("D1 : le sujet en tête, puis le mot redit dans le prédicat", [("réseau", ["réseau", "réseaux"], "Un réseau relie les machines d'un réseau.")],
     dict(D1=1, D2=0, D3=0, D4=0)),
    ("D1 : « Un capteur est un capteur qui… » — le sujet n'est retiré qu'une fois", [("capteur", ["capteur"], "Un capteur est un capteur qui mesure.")],
     dict(D1=1, D2=0, D3=0, D4=0)),
    ("D1 : le mot seul, sans prédicat", [("capteur", ["capteur"], "Un capteur.")],
     dict(D1=1, D2=0, D3=0, D4=0)),
    ("D1 : le mot en tête n'est pas le sujet d'un autre mot plus long", [("capteur", ["capteur"], "Un composant, ou capteur, qui mesure.")],
     dict(D1=1, D2=0, D3=0, D4=0)),
    ("D2 : le sujet en tête retiré, la même racine reste signalée", [("innovation", ["innovation"], "Une innovation innove toujours.")],
     dict(D1=0, D2=1, D3=0, D4=0)),
    ("D2 : la même racine", [("capteur", ["capteur"], "Un composant qui capte une grandeur.")],
     dict(D1=0, D2=1, D3=0, D4=0)),
    ("pas D2 : mot court, racine non lue", [("type", ["type"], "La sorte de valeur : nombre, texte.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("D3 : deux définitions qui s'appuient l'une sur l'autre",
     [("drone", ["drone", "drones"], "Un aéronef sans pilote à bord."),
      ("aéronef", ["aéronef", "aéronefs"], "Tout ce qui vole, un avion ou un drone.")],
     dict(D1=0, D2=0, D3=1, D4=0)),
    ("pas D3 : un seul sens", [("drone", ["drone"], "Un aéronef sans pilote à bord."),
                              ("aéronef", ["aéronef"], "Un appareil qui vole dans l'air.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("pas D3 : le renvoi n'est que dans l'exemple", [("drone", ["drone"], "Un aéronef sans pilote à bord."),
                                                     ("aéronef", ["aéronef"], "Un appareil qui vole : un avion, un drone.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
    ("D4 : définition par la négative", [("latence", ["latence"], "Ce n'est pas le débit. Le temps que met la réponse à revenir.")],
     dict(D1=0, D2=0, D3=0, D4=1)),
    ("pas D4 : la négation vient après", [("débit", ["débit"], "La quantité de données par seconde. Ce n'est pas la latence.")],
     dict(D1=0, D2=0, D3=0, D4=0)),
]


def main():
    rouges = 0
    for nom, entrees, attendu in CAS:
        r = c.mesurer(entrees)
        obtenu = {k: len(r[k]) for k in attendu}
        ok = obtenu == attendu
        rouges += not ok
        print("%s %s%s" % ("✔" if ok else "✘", nom, "" if ok else " — attendu %s, obtenu %s" % (attendu, obtenu)))
    # Les codes de sortie, sur un vocabulaire écrit dans un dossier temporaire.
    with tempfile.TemporaryDirectory() as d:
        json.dump([{"mot": "caduc", "formes": ["caduc"], "definition": "Un savoir-faire caduc.", "seance": "s1", "source": "TLFi"}],
                  open(os.path.join(d, "vocabulaire_test.json"), "w", encoding="utf-8"), ensure_ascii=False)
        chemin = os.path.join(ICI, "controle_definition_circulaire.py")
        codes = [subprocess.run([sys.executable, chemin, d, "--muet"], capture_output=True).returncode,
                 subprocess.run([sys.executable, chemin, d, "--muet", "--strict"], capture_output=True).returncode,
                 subprocess.run([sys.executable, chemin, os.path.join(d, "vide"), "--muet"], capture_output=True).returncode]
        ok = codes == [0, 1, 2]
        rouges += not ok
        print("%s codes de sortie 0 / 1 (--strict) / 2 (rien lu) : %s" % ("✔" if ok else "✘", codes))
    total = len(CAS) + 1
    if rouges:
        print("✘ banc_definition_circulaire : %d cas rouge(s) sur %d" % (rouges, total))
        return 1
    print("✔ banc_definition_circulaire : %d cas verts" % total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
