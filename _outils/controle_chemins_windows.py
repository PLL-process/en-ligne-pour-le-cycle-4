# -*- coding: utf-8 -*-
"""controle_chemins_windows.py — un outil du dépôt tourne aussi sur le poste de Pascal (règle d'or n°382).

Pourquoi
────────
Le 05/12/2026, SimuLab, installé sur le poste de Pascal (Windows), refusait de construire une page :
`new URL('..', import.meta.url).pathname` rend « /C:/Users/… », que `path.resolve` change en
« C:\\C:\\Users\\… ». Le même idiome avait été compté le 19/09/2026 dans le dépôt (12 fichiers, « faux sous
Windows »), sans contrôle : il était revenu, à 14 fichiers, dont trois dans `_outils/` (règle n°95 : une règle
n'existe que mesurée). Pascal lance les outils sur son poste ; un outil qui ne marche que dans une session Linux
le laisse seul devant une erreur.

Ce qui est refusé (dans le code, pas dans les commentaires)
───────────────────────────────────────────────────────────
  W1  un chemin tiré de `import.meta.url` par `.pathname` — écrire `fileURLToPath(import.meta.url)`
      ou `fileURLToPath(new URL('..', import.meta.url))` (module `node:url`) ;
  W2  la garde de lancement `import.meta.url === `file://${process.argv[1]}`` — vraie sous Linux, fausse
      sous Windows : écrire `pathToFileURL(process.argv[1]).href`.

Lu : les `.mjs`, `.js`, `.cjs` de `_outils/`, des trois thèmes et de `.claude/` (hors `node_modules`, archives,
`_exports`). NON LU : les scripts Python (leurs racines se tirent de `__file__`, juste partout au 19/09/2026),
les PowerShell, et un chemin bâti à la main avec « / » (Node l'accepte sous Windows).

Sortie : 0 rien à signaler · 1 au moins un refus, nommé · 2 aucun fichier lu (le contrôle n'a rien vérifié, n°299).
Usage : python3 _outils/controle_chemins_windows.py [racine]
"""
import os
import re
import sys

EXCLUS = {"node_modules", "_archive-anciennes-versions", ".git", "__pycache__", "_exports"}
W1 = re.compile(r"import\.meta\.url\s*\)\s*\.pathname")
W2 = re.compile(r"file://\$\{\s*process\.argv\[1\]\s*\}")


def fichiers(racine):
    for depart in ["_outils", ".claude"] + sorted(d for d in os.listdir(racine) if d.startswith("theme-")):
        base = os.path.join(racine, depart)
        if not os.path.isdir(base):
            continue
        for dossier, sous, noms in os.walk(base):
            sous[:] = [s for s in sous if s not in EXCLUS and not s.startswith(".banc")]
            for n in noms:
                if n.endswith((".mjs", ".js", ".cjs")):
                    yield os.path.join(dossier, n)


def code_seul(ligne):
    s = ligne.strip()
    return not (s.startswith("//") or s.startswith("*") or s.startswith("/*"))


def main(racine="."):
    lus, refus = 0, []
    for f in fichiers(racine):
        lus += 1
        try:
            lignes = open(f, encoding="utf-8", errors="ignore").read().split("\n")
        except OSError:
            continue
        for i, l in enumerate(lignes, 1):
            if not code_seul(l):
                continue
            if W1.search(l):
                refus.append((f, i, "W1", "chemin tiré de import.meta.url par .pathname → fileURLToPath(…)"))
            if W2.search(l) and "import.meta.url" in l:
                refus.append((f, i, "W2", "garde file://${process.argv[1]} → pathToFileURL(process.argv[1]).href"))
    if not lus:
        print("⛔ EN PANNE : aucun script lu sous %s — le contrôle n'a rien vérifié (n°299)." % os.path.abspath(racine))
        return 2
    print("%d script(s) lus (_outils, thèmes, .claude)" % lus)
    print("     NON LU : les scripts Python et PowerShell ; un chemin écrit à la main avec « / ».")
    if refus:
        for f, i, code, quoi in refus:
            print("  ✘ %s %s:%d — %s" % (code, os.path.relpath(f, racine), i, quoi))
        print("⛔ %d chemin(s) faux sous Windows (règle d'or n°382 : un outil du dépôt tourne aussi sur le poste de Pascal)" % len(refus))
        return 1
    print("✅ aucun chemin faux sous Windows : chaque outil tire ses chemins de fileURLToPath (n°382)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")))
