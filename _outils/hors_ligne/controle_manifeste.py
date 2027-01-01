#!/usr/bin/env python3
"""Le manifeste « Garder une séance » dit-il la vérité ?

`_ressources-communes/hors-ligne/seances.json` porte, pour chaque fichier d'une séance, son empreinte git (`sha`) et sa
taille. Si un fichier change sans que le manifeste suive, `sw.js` refuse ce fichier et la séance reste « incomplète »
chez l'élève (constaté sur les cinq séquences de la rentrée le 31/12/2026).

    python3 _outils/hors_ligne/controle_manifeste.py              # le commit HEAD
    python3 _outils/hors_ligne/controle_manifeste.py --ref origin/main
    python3 _outils/hors_ligne/controle_manifeste.py --index      # ce qui est dans « git add »
    python3 _outils/hors_ligne/controle_manifeste.py --ecrire     # recalcule depuis « git add », puis refaire git add

Sortie 0 : tout concorde. 1 : au moins un écart. 2 : le contrôle n'a pas pu se faire.
Limite : il ne voit pas un fichier utilisé par la page mais absent du manifeste. Seul l'essai réseau coupé le montre.
Lecture seule, sauf `--ecrire`, qui ne touche que `sha` et `size` des entrées déjà présentes.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

MANIFESTE = "_ressources-communes/hors-ligne/seances.json"


def git(racine, *args):
    r = subprocess.run(["git", "-C", str(racine), "-c", "core.quotePath=false", *args], capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode("utf-8", "replace").strip() or "git a échoué")
    return r.stdout.decode("utf-8")


def arbre(racine, ref):
    """{chemin: (empreinte, taille)} de tous les fichiers de l'arbre."""
    d = {}
    for ligne in git(racine, "ls-tree", "-r", "-l", "-z", ref).split("\0"):
        if ligne:
            tete, chemin = ligne.split("\t", 1)
            _mode, genre, sha, taille = tete.split()
            if genre == "blob":
                d[chemin] = (sha, int(taille))
    return d


def entrees(manifeste):
    for page, seances in manifeste.get("pages", {}).items():
        for seance, lot in seances.items():
            for f in lot.get("files", []):
                yield page, seance, f


def comparer(manifeste, fichiers):
    """(nombre d'entrées, {chemin: (motif, [séances])})"""
    n, ecarts = 0, {}
    for page, seance, f in entrees(manifeste):
        n += 1
        vrai = fichiers.get(f.get("path"))
        if vrai == (f.get("sha"), f.get("size")):
            continue
        motif = "absent du dépôt" if vrai is None else "périmé"
        ecarts.setdefault(f.get("path"), (motif, []))[1].append(f"{Path(page).name} · {seance}")
    return n, ecarts


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--racine", default=str(Path(__file__).resolve().parents[2]))
    g = p.add_mutually_exclusive_group()
    g.add_argument("--ref", default="HEAD")
    g.add_argument("--index", action="store_true")
    g.add_argument("--ecrire", action="store_true")
    a = p.parse_args()
    racine = Path(a.racine)
    try:
        ref = git(racine, "write-tree").strip() if a.index or a.ecrire else a.ref
        fichiers = arbre(racine, ref)
        source = git(racine, "show", f"{ref}:{MANIFESTE}")
        manifeste = json.loads(source)
        n, ecarts = comparer(manifeste, fichiers)
    except (RuntimeError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"✘ contrôle impossible : {e}", file=sys.stderr)
        return 2
    if not n:
        print("✘ contrôle impossible : le manifeste ne cite aucun fichier", file=sys.stderr)
        return 2

    if a.ecrire:
        # la mise en forme du fichier est reconnue puis gardée : seules les valeurs changent
        for _p, _s, f in entrees(manifeste):
            if f.get("path") in fichiers:
                f["sha"], f["size"] = fichiers[f["path"]]
        mises_en_forme = [{"separators": (",", ":")}, {}, {"indent": 1}, {"indent": 2}]
        fin = source[len(source.rstrip()):]
        forme = next((m for m in mises_en_forme
                      if json.dumps(json.loads(source), ensure_ascii=False, **m) == source.rstrip()), None)
        if forme is None:
            print("✘ mise en forme du manifeste inconnue : rien n'est écrit", file=sys.stderr)
            return 2
        (racine / MANIFESTE).write_bytes(
            (json.dumps(manifeste, ensure_ascii=False, **forme) + fin).encode("utf-8"))
        perdus = [c for c, (m, _l) in ecarts.items() if m == "absent du dépôt"]
        print(f"✔ {len(ecarts) - len(perdus)} fichier(s) recalculé(s) dans {MANIFESTE} ; faire « git add » dessus")
        for c in perdus:
            print(f"  ✘ absent du dépôt, à retirer ou à corriger : {c}")
        return 1 if perdus else 0

    for chemin, (motif, ou) in ecarts.items():
        print(f"✘ {motif} : {chemin}\n    {' ; '.join(ou)}")
    print(f"{'✘' if ecarts else '✔'} {n} entrées, {len(ecarts)} fichier(s) en écart")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main())
