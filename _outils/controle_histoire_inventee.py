#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Une histoire inventée le dit (règle d'or n°111 : fiction déclarée, chiffre sourcé).

Une séquence s'ouvre sur un récit : une mairie écrit, un technicien téléphone, un parc installe un compteur. Le lieu est
souvent réel, le reste inventé. Sans un mot, l'élève croit que Hangzhou a lancé cet appel d'offres ou que le métro de New
York a eu cette panne. Le 24/12/2026, 40 séquences sur 60 ne le disaient nulle part.

CE QU'IL EXIGE : dans toute page `sequence*.html` qui a une « situation », une mention, une fois, avec des mots simples :
« Histoire inventée pour l'exercice. » (dans la légende de l'image d'ouverture, le plus souvent). Sont reconnues aussi les
tournures déjà en place : « données simulées, construites pour l'exercice », « une équipe fictive », « un service fictif »,
« le scénario de cette séquence »… et un récit qui commence par « Imagine ».

CE QU'IL NE JUGE PAS : si la mention sépare bien le vrai de l'inventé (« le Cyclone de Coney Island existe vraiment »), ni
les chiffres (chacun porte sa source, ou disparaît) ; les TP et les ateliers, qui le disent dans leur pied de page.

    python3 _outils/controle_histoire_inventee.py [dossier ou page…] [--detail]

CODES DE SORTIE (n°299) : 0 toutes le disent · 1 au moins une ne le dit pas · 2 aucune séquence lue.
Banc : `python3 _outils/tests_controle_histoire_inventee.py`.
"""
import os
import re
import sys

from bs4 import BeautifulSoup

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IGNORES = {".git", ".claude", "node_modules", "_archive-anciennes-versions", "_outils", "_generation", "docs"}
TITRE = re.compile(r"situation|déclench", re.I)
DIT = re.compile(
    r"(?<!pas )(?<!pas des données )inventée?s? pour l.exercice|simulée?s ?,? construite?s? pour l.exercice"
    r"|(?:équipe|service|collège|situation|scénario|cahier des charges|entreprise|ville|mission)(?: \w+){0,2} ficti(?:f|ve)s?\b"
    r"|scénario de cette séquence|n'existe pas, [^.]{0,60}inventée?s", re.I)
IMAGINE = re.compile(r"\bimagine(?: que| ?:|,)", re.I)


def texte(noeud):
    return re.sub(r"\s+", " ", noeud.get_text(" ").replace("’", "'")).strip()


def lire(chemin):
    """(a un récit d'ouverture ?, le dit ?, l'extrait trouvé)"""
    with open(chemin, encoding="utf-8") as f:
        page = BeautifulSoup(f.read(), "html.parser")
    for x in page(["script", "style", "svg"]):
        x.decompose()
    titre = next((h for h in page.find_all(["h2", "h3"]) if TITRE.search(h.get_text())), None)
    recit = titre and (titre.find_parent("section") or titre.parent) or page.select_one(".declencheur")
    if not recit:
        return False, False, ""
    m = DIT.search(texte(page)) or IMAGINE.search(texte(recit))
    return True, bool(m), m.group(0) if m else ""


def pages(cibles):
    for c in cibles:
        if os.path.isfile(c):
            yield c
            continue
        for d, sous, fichiers in os.walk(c):
            sous[:] = sorted(s for s in sous if s not in IGNORES)
            for f in sorted(fichiers):
                if re.match(r"sequence.*\.html$", f):
                    yield os.path.join(d, f)


def main(args):
    detail = "--detail" in args
    lues = sans_recit = 0
    muettes = []
    for p in pages([a for a in args if not a.startswith("--")] or [RACINE]):
        lues += 1
        recit, dit, extrait = lire(p)
        nom = os.path.relpath(p, RACINE)
        if not recit:
            sans_recit += 1
        elif not dit:
            muettes.append(nom)
        elif detail:
            print("   %s — « %s »" % (nom, extrait))
    if not lues:
        print("⛔ EN PANNE — aucune séquence lue", file=sys.stderr)
        return 2
    for nom in muettes:
        print("✘ %s — le récit d'ouverture ne dit pas qu'il est inventé" % nom)
    print("Histoire inventée (n°111) — %d séquence(s) lue(s), %d sans récit d'ouverture · %d récit(s) qui ne le dit pas"
          % (lues, sans_recit, len(muettes)))
    return 1 if muettes else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
