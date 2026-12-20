#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `controle_propositions_jumelles.py` (veille du 20/12/2026). Sortie : 0 tout passe · 1 un cas échoue · 2 banc impossible."""
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
OUTIL = os.path.join(ICI, "controle_propositions_jumelles.py")
sys.path.insert(0, ICI)
import controle_propositions_jumelles as c  # noqa: E402

GABARIT = """<!doctype html><html lang="fr"><body><script>
const QUESTIONS = [
%s
];
</script></body></html>"""


def banque(*questions):
    return GABARIT % ",\n".join(questions)


def q(enonce, props, r=0):
    import json
    return '{c:"5e_C1.1",n:"x",q:%s,\n o:%s,r:%d,\n expl:"e"}' % (json.dumps(enonce, ensure_ascii=False), json.dumps(props, ensure_ascii=False), r)


CAS = [
    ("J1 : deux propositions identiques à la casse et à l'accent près",
     banque(q("Un capteur sert à…", ["Mesurer une grandeur.", "mesurer une grandeur", "la stocker", "la transmettre"])),
     dict(j1=1, j2=0, j3=0)),
    ("J1 : identiques malgré une élision et une balise",
     banque(q("Que fait l'actionneur ?", ["<b>l'actionneur</b> agit sur la matière", "L'actionneur agit sur la matière", "il mesure", "il compte"])),
     dict(j1=1, j2=0, j3=0)),
    ("Pas J1 : les symboles d'un code comptent (< et >)",
     banque(q("Quel test ?", ["SI humidité < 30 % ALORS arroser", "SI humidité > 30 % ALORS arroser", "SI pluie ALORS arroser", "jamais"])),
     dict(j1=0, j2=0, j3=0)),
    ("Pas J1 : « def arroser(): » et « def: arroser() » diffèrent",
     banque(q("La bonne ligne ?", ["<code>def arroser():</code>", "<code>def: arroser()</code>", "<code>arroser def():</code>", "<code>arroser():</code>"])),
     dict(j1=0, j2=0, j3=0)),
    ("J2 : même phrase à un mot près (lumière / luminosité)",
     banque(q("Quel capteur ?", ["un capteur qui mesure la lumière du jour", "un capteur qui mesure la luminosité du jour", "un capteur de pluie", "un moteur"])),
     dict(j1=0, j2=1, j3=0)),
    ("Pas J2 : la paire s'ouvre sur un couple contraire (oui / non)",
     banque(q("La pluie est-elle un acteur ?", ["Oui : elle agit sur la borne sans but", "Non : elle agit sur la borne sans but", "Oui, toujours", "Non, jamais"])),
     dict(j1=0, j2=0, j3=0)),
    ("Pas J2 : le mot qui change est une valeur (20 Ah / 40 Ah)",
     banque(q("Quelle batterie ?", ["une batterie de 20 Ah pour la nuit", "une batterie de 40 Ah pour la nuit", "aucune batterie", "une pile"])),
     dict(j1=0, j2=0, j3=0)),
    ("Pas J2 : phrases trop courtes (moins de quatre mots)",
     banque(q("Quel bloc ?", ["bloc capteur", "bloc moteur", "bloc pile", "bloc fil"])),
     dict(j1=0, j2=0, j3=0)),
    ("J3 : deux questions au même énoncé",
     banque(q("Que vaut 17 % 5 ?", ["2", "3", "5", "17"]), q("Que vaut  17 % 5 ?", ["2", "3", "5", "17"], 1)),
     dict(j1=0, j2=0, j3=1)),
    ("Pas J3 : « 17 % 5 » et « 17 // 5 » sont deux questions",
     banque(q("Que vaut <code>17 % 5</code> ?", ["2", "3", "5", "17"]), q("Que vaut <code>17 // 5</code> ?", ["2", "3", "5", "17"], 1)),
     dict(j1=0, j2=0, j3=0)),
]


def main():
    echecs = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i, (titre, src, attendu) in enumerate(CAS, 1):
            chemin = os.path.join(tmp, f"qcm_cas_{i}.html")
            with open(chemin, "w", encoding="utf-8") as fh:
                fh.write(src)
            m = c.mesurer(chemin)
            obtenu = dict(j1=len(m["j1"]), j2=len(m["j2"]), j3=len(m["j3"])) if m else None
            ok = obtenu == attendu
            echecs += not ok
            print(("✅" if ok else "✘"), titre, "" if ok else f"— attendu {attendu}, obtenu {obtenu}")
        # Les codes de sortie, par l'outil lui-même.
        r = subprocess.run([sys.executable, OUTIL, "--racine", tmp, "--muet"], capture_output=True, text=True)
        ok = r.returncode == 0
        echecs += not ok
        print(("✅" if ok else "✘"), "sortie 0 en mesure, même avec un J1", "" if ok else r.stdout[-300:])
        r = subprocess.run([sys.executable, OUTIL, "--racine", tmp, "--muet", "--strict"], capture_output=True, text=True)
        ok = r.returncode == 1
        echecs += not ok
        print(("✅" if ok else "✘"), "sortie 1 avec --strict quand un J1 existe", "" if ok else r.stdout[-300:])
        vide = os.path.join(tmp, "vide")
        os.makedirs(vide)
        r = subprocess.run([sys.executable, OUTIL, "--racine", vide, "--muet"], capture_output=True, text=True)
        ok = r.returncode == 2
        echecs += not ok
        print(("✅" if ok else "✘"), "sortie 2 sans banque lue (n°299)", "" if ok else r.stdout[-300:])
    total = len(CAS) + 3
    print(f"{'✅' if not echecs else '✘'} banc : {total - echecs} / {total} cas")
    return 1 if echecs else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # noqa: BLE001
        print("✘ banc impossible :", e)
        sys.exit(2)
