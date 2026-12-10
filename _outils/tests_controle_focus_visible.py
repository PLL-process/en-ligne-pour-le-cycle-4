#!/usr/bin/env python3
"""tests_controle_focus_visible.py — banc de `controle_focus_visible.py` (codes 0 / 1 / 2).

Chaque cas est une page minuscule écrite dans un dossier temporaire, et ce que les trois lectures doivent y trouver.
    python3 _outils/tests_controle_focus_visible.py
Sortie 0 : tous les cas verts · 1 : un cas rouge · 2 : le contrôle n'a pas pu être chargé (n°299).
"""
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
try:
    import controle_focus_visible as c
except Exception as e:  # noqa: BLE001
    print("⛔ contrôle non chargé : %s (n°299)" % e)
    sys.exit(2)

PAGE = "<!doctype html><html><head><style>%s</style>%s</head><body>%s</body></html>"
CAS = [
    ("rien d'effacé", PAGE % ("button{color:red}", "", "<button>Ok</button>"), dict(F1=0, F2=0, F3=0)),
    ("F1 : outline:none sans rien", PAGE % ("button:focus{outline:none}", "", "<button>Ok</button>"), dict(F1=1, F2=0, F3=0)),
    ("F1 : outline:0 global", PAGE % ("*:focus{outline:0}", "", ""), dict(F1=1, F2=0, F3=0)),
    ("F1 : outline-style:none", PAGE % (".a:focus{outline-style:none}", "", ""), dict(F1=1, F2=0, F3=0)),
    ("pas F1 : remplaçant dans le bloc", PAGE % (".btn:focus{outline:none;box-shadow:0 0 0 3px #fff}", "", ""), dict(F1=0, F2=0, F3=0)),
    ("pas F1 : motif :focus puis :focus-visible", PAGE % (".o3d:focus{outline:none}.o3d:focus-visible{outline:3px solid #0ff}", "", ""),
     dict(F1=0, F2=0, F3=0)),
    ("pas F1 : outline:none sur l'élément, :focus-visible à côté", PAGE % (".iso{cursor:pointer;outline:none}.iso:focus-visible{outline:1px solid #888}", "", ""),
     dict(F1=0, F2=0, F3=0)),
    ("pas F1 : :focus-visible effacé, le descendant se colore", PAGE % ("[data-n]:focus-visible{outline:none}[data-n]:focus-visible .slot{stroke:#f90;stroke-width:4}", "", ""),
     dict(F1=0, F2=0, F3=0)),
    ("F1 : :focus-visible remis à none sans remplaçant", PAGE % ("a:focus-visible{outline:none}", "", ""), dict(F1=1, F2=0, F3=0)),
    ("pas F1 : dans un @media, remplaçant présent", PAGE % ("@media (max-width:600px){.b:focus{outline:none;border:2px solid red}}", "", ""),
     dict(F1=0, F2=0, F3=0)),
    ("F1 : dans un @media, sans remplaçant", PAGE % ("@media (max-width:600px){.b:focus{outline:none}}", "", ""), dict(F1=1, F2=0, F3=0)),
    ("F1 : liste de sélecteurs, chacun compté", PAGE % ("a:focus, button:focus{outline:none}", "", ""), dict(F1=2, F2=0, F3=0)),
    ("F2 : en ligne", PAGE % ("", "", '<input style="outline:none">'), dict(F1=0, F2=1, F3=0)),
    ("pas F2 : en ligne avec remplaçant", PAGE % ("", "", '<input style="outline:none;box-shadow:0 0 0 2px #000">'), dict(F1=0, F2=0, F3=0)),
    ("F3 : onfocus blur", PAGE % ("", "", '<input onfocus="this.blur()">'), dict(F1=0, F2=0, F3=1)),
    ("commentaire CSS ignoré", PAGE % ("/* a:focus{outline:none} */ a{color:red}", "", ""), dict(F1=0, F2=0, F3=0)),
]


def main():
    rouges = 0
    with tempfile.TemporaryDirectory() as d:
        for i, (nom, html, attendu) in enumerate(CAS):
            p = os.path.join(d, "cas%02d.html" % i)
            open(p, "w", encoding="utf-8").write(html)
            r = c.mesurer_page(p)
            obtenu = {k: len(r[k]) for k in attendu}
            ok = obtenu == attendu
            rouges += not ok
            print("%s %s%s" % ("✔" if ok else "✘", nom, "" if ok else " — attendu %s, obtenu %s" % (attendu, obtenu)))
        # une feuille liée, lue avec la page
        open(os.path.join(d, "feuille.css"), "w", encoding="utf-8").write(".x:focus{outline:none}")
        p = os.path.join(d, "liee.html")
        open(p, "w", encoding="utf-8").write('<html><head><link rel="stylesheet" href="feuille.css"></head><body></body></html>')
        r = c.mesurer_page(p)
        ok = len(r["F1"]) == 1
        rouges += not ok
        print("%s feuille liée lue avec la page" % ("✔" if ok else "✘"))
        # les codes de sortie
        chemin = os.path.join(ICI, "controle_focus_visible.py")
        codes = [subprocess.run([sys.executable, chemin, d, "--muet"], capture_output=True).returncode,
                 subprocess.run([sys.executable, chemin, d, "--muet", "--strict"], capture_output=True).returncode,
                 subprocess.run([sys.executable, chemin, os.path.join(d, "vide"), "--muet"], capture_output=True).returncode]
        ok = codes == [0, 1, 2]
        rouges += not ok
        print("%s codes de sortie 0 / 1 (--strict) / 2 (rien lu) : %s" % ("✔" if ok else "✘", codes))
    total = len(CAS) + 2
    if rouges:
        print("✘ banc_focus_visible : %d cas rouge(s) sur %d" % (rouges, total))
        return 1
    print("✔ banc_focus_visible : %d cas verts" % total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
