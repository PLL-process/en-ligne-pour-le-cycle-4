# -*- coding: utf-8 -*-
"""Pose ou met à jour le bloc d'un essai prédit (sa source HTML) dans une page.

    python3 _outils/essai_predit/inserer.py <page.html> <source.html> [--avant "<texte repère>" | --apres "<texte repère>"]

La source est un fichier `_generation/essais_predits/<id>.ep` de la séquence (un fragment HTML ; l’extension .ep évite que les contrôles du site le lisent comme une page). Dans la page, le bloc vit entre
`<!-- ep:<id> : début -->` et `<!-- ep:<id> : fin -->` (<id> = nom du fichier sans .ep). Une page qui le porte déjà
le reçoit à jour, à la même place ; sinon il faut un repère (texte qui figure UNE fois dans la page) : le bloc se pose
juste avant (--avant) ou juste après (--apres). Puis `poser.py` pose le moteur dans la page s'il n'y est pas.
"""
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import poser  # noqa: E402


def main(a):
    if len(a) < 2:
        print(__doc__); return 2
    page, source = pathlib.Path(a[0]), pathlib.Path(a[1])
    ident = source.stem
    debut, fin = "<!-- ep:%s : début -->" % ident, "<!-- ep:%s : fin -->" % ident
    bloc = debut + "\n" + source.read_text(encoding="utf-8").strip() + "\n" + fin
    html = page.read_text(encoding="utf-8")
    motif = re.compile(re.escape(debut) + r".*?" + re.escape(fin), re.S)
    if motif.search(html):
        html2 = motif.sub(lambda _m: bloc, html, count=1)
    else:
        if len(a) < 4 or a[2] not in ("--avant", "--apres"):
            print("  ✘ %s : le bloc %s n'y est pas encore ; donner --avant ou --apres un repère" % (page, ident)); return 1
        rep = a[3]
        if html.count(rep) != 1:
            print("  ✘ %s : le repère figure %d fois (il en faut une)" % (page, html.count(rep))); return 1
        html2 = html.replace(rep, bloc + "\n" + rep, 1) if a[2] == "--avant" else html.replace(rep, rep + "\n" + bloc, 1)
    html2 = poser.poser(html2)
    if html2 != html:
        page.write_text(html2, encoding="utf-8"); print("  ✔ %s — %s posé ou mis à jour" % (page, ident))
    else:
        print("  · %s — %s déjà à jour" % (page, ident))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
