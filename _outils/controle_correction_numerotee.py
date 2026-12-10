# -*- coding: utf-8 -*-
"""Une question retrouve sa correction tout de suite, par son numéro (clé de voûte n°386, point 4 ; Pascal, 10/12/2026).

    python3 _outils/controle_correction_numerotee.py [--strict] [racine | page.html …]

Pour chaque activité d'une page (`.activite`, `.act`, `section.exercice`) qui pose au moins deux questions à choix
(`fieldset.qcm-groupe`, hors grilles et positionnement) et porte une correction repliée (`details.correction`) :
  · chaque question porte un numéro en tête de sa légende (« 1. », « 2) », « ① », « a) », « Q3 ») ;
  · la correction cite chacun de ces numéros.
Sans numéros, l'élève qui ouvre la correction cherche quelle ligne répond à quelle question : c'est ce que Pascal a vu
sur le lampadaire (« des questions qui ne trouvent pas immédiatement leur correction »).
Les cases d'un schéma à compléter (`.cac` des chaînes, `.sac` des FAST et algorigrammes) ne comptent pas : la case se
désigne par sa place dans le dessin, et sa correction est le même dessin complété.

Sortie 0 : rien à signaler (ou mesure seule, sans --strict). Sortie 1 (--strict) : une activité à reprendre.
Sortie 2 : aucune activité lue (n°299).
"""
import pathlib
import re
import sys

from bs4 import BeautifulSoup

ICI = pathlib.Path(__file__).resolve().parent
EXCLUS = ("_archive-anciennes-versions", "node_modules", "_outils", "docs/", "Synthèses", "lexique_", "qcm_")
MARQUE = re.compile(r"^\s*(?:Q\s?(\d+)|(\d+)\s*[.)°]|\((\d+)\)|([①-⑳])|([a-h])\s*\))", re.I)


def marque(legende):
    m = MARQUE.match(legende)
    if not m:
        return None
    return next(g for g in m.groups() if g)


def cite(correction, m):
    if m.isdigit():
        return re.search(r"(?:^|[^\d])(?:Q\s?)?%s\s*[.)°:—–-]" % m, correction) is not None
    if len(m) == 1 and m.isalpha():
        return re.search(r"(?:^|\W)%s\s*\)" % re.escape(m), correction, re.I) is not None
    return m in correction


def pages(args):
    args = [a for a in args if not a.startswith("--")]
    if args and all(a.endswith(".html") for a in args):
        return [pathlib.Path(a) for a in args]
    racine = pathlib.Path(args[0] if args else ICI.parent)
    return [p for p in sorted(racine.rglob("*.html")) if not any(x in str(p) for x in EXCLUS)]


def main(argv):
    strict = "--strict" in argv
    lues, ecarts = 0, []
    for p in pages(argv):
        t = p.read_text(encoding="utf-8", errors="replace")
        if "qcm-groupe" not in t or "correction" not in t:
            continue
        soup = BeautifulSoup(t, "html.parser")
        for a in soup.select(".activite, .act, section.exercice"):
            if a.find_parent(class_=["activite", "act"]) and "exercice" not in (a.get("class") or []):
                continue
            qs = [f for f in a.select("fieldset.qcm-groupe")
                  if not set(f.get("class") or []) & {"qcm-grille", "positionnement", "qcm-rangee"}
                  and f.find_parent(["section"], class_="exercice") in (None, a if a.name == "section" else None)
                  and not f.find_parent(class_=["cac", "sac"])]          # une case d'un schéma : sa place la désigne, et sa
                                                                          # correction est le même schéma complété (n°336, n°386)
            cors = [c for c in a.select("details.correction, details.corrige")
                    if c.find_parent("section", class_="exercice") in (None, a if a.name == "section" else None)
                    and not ((c.find_parent(class_="atelier-incruste") is not None)
                             and a.find_parent(class_="atelier-incruste") is None)]
            cor = cors[-1] if cors else None             # la correction de l'activité, pas celle d'un exercice incrusté
            if len(qs) < 2 or not cor:
                continue
            lues += 1
            leg = [(f.legend.get_text(" ", strip=True) if f.legend else "") for f in qs]
            ms = [marque(x) for x in leg]
            titre = (a.find(["h2", "h3", "h4", "h5"]) or a).get_text(" ", strip=True)[:70]
            if not all(ms):
                ecarts.append("%s — « %s » : %d question(s) sur %d sans numéro" % (p, titre, ms.count(None), len(ms)))
                continue
            texte = cor.get_text("\n", strip=True)
            manquent = [m for m in ms if not cite(texte, m)]
            if manquent:
                ecarts.append("%s — « %s » : la correction ne cite pas %s" % (p, titre, ", ".join(manquent)))
    if not lues:
        print("✘ aucune activité à plusieurs questions et correction lue (n°299)")
        return 2
    for e in ecarts:
        print("· " + e)
    print("%s %d activité(s) lue(s) ; %d où une question ne retrouve pas sa correction par son numéro (n°386, point 4)"
          % ("✔" if not ecarts else "⚠", lues, len(ecarts)))
    return 1 if (strict and ecarts) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
