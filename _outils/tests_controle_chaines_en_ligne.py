# -*- coding: utf-8 -*-
"""tests_controle_chaines_en_ligne.py — le banc de la règle d'or n°376 : une chaîne se lit de gauche à droite.

Rejoue les cas du 03/12/2026 : une chaîne d'énergie dessinée en colonne (le Book Train, le ventilateur) refusée ; la
même en ligne acceptée ; cinq sources empilées devant un DISTRIBUER (l'indicateur du hall de 5e_C7.4), qui ne sont pas
une colonne ; la batterie en branche sous son régulateur (STOCKER n'entre pas dans le calcul) ; une chaîne écrite en
HTML sans cadre qui défile, ou passée en colonne par une règle CSS ; une géométrie « etroit » déclarée à un moteur ; la
panne quand rien ne porte de chaîne (règle d'or n°299) ; le dépôt réel.

Usage : python3 _outils/tests_controle_chaines_en_ligne.py      Code : 0 tout passe · 1 un cas échoue
"""
import subprocess
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import controle_chaines_en_ligne as C  # noqa: E402

T = lambda x, y, mot: f'<text x="{x}" y="{y}" font-size="23">{mot}</text>'
SVG = lambda corps: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900">{corps}</svg>'
LIGNE = SVG(T(300, 200, "ALIMENTER") + T(650, 200, "DISTRIBUER") + T(1000, 200, "CONVERTIR") + T(1350, 200, "TRANSMETTRE"))
COLONNE = SVG(T(300, 200, "ALIMENTER") + T(300, 360, "DISTRIBUER") + T(300, 520, "CONVERTIR") + T(300, 680, "TRANSMETTRE"))
SOURCES = SVG("".join(T(250, 100 + 150 * i, "ALIMENTER") for i in range(5)) + T(800, 400, "DISTRIBUER") + T(1150, 400, "CONVERTIR"))
BRANCHE = SVG(T(300, 200, "CONVERTIR") + T(650, 200, "ALIMENTER") + T(650, 420, "STOCKER") + T(1000, 200, "DISTRIBUER")
              + T(1350, 200, "CONVERTIR"))
INFO_COLONNE = SVG(T(400, 150, "ACQUÉRIR") + T(400, 300, "TRAITER") + T(400, 450, "COMMUNIQUER"))
res = []


def cas(nom, ok, detail=""):
    res.append(ok)
    print(("✔ " if ok else "✘ ") + nom + (f" — {detail}" if detail and not ok else ""))


cas("une chaîne d'énergie en ligne passe", C.chaines_du_svg(LIGNE) == [])
cas("la même, en colonne (le Book Train, le ventilateur), est refusée", [f[0] for f in C.chaines_du_svg(COLONNE)] == ["énergie"])
cas("cinq sources empilées devant DISTRIBUER (l'indicateur du hall) ne sont pas une colonne", C.chaines_du_svg(SOURCES) == [],
    str(C.chaines_du_svg(SOURCES)))
cas("la batterie en branche sous son régulateur ne fait pas une colonne (STOCKER hors du calcul)", C.chaines_du_svg(BRANCHE) == [])
cas("une chaîne d'information en colonne est refusée aussi", [f[0] for f in C.chaines_du_svg(INFO_COLONNE)] == ["information"])

page = lambda corps, tete="": f"<!DOCTYPE html><html><head>{tete}</head><body>{corps}</body></html>"
cas("une chaîne en colonne écrite dans une page est trouvée, avec sa ligne",
    any("en colonne" in m for m in C.controle_page(None, page("\n\n" + COLONNE))))
cas("une chaîne .fonctions sans cadre qui défile est refusée",
    any(".cel" in m for m in C.controle_page(None, page('<div class="fonctions"><div class="f"><b>ALIMENTER</b></div></div>'))))
cas("une règle CSS qui passe .ce en colonne est refusée",
    any("en colonne" in m for m in C.controle_page(None, page("", "<style>@media (max-width:600px){.ce{flex-direction:column}}</style>"))))
cas("la même règle, seulement pour l'impression, ne compte pas",
    not any("règle CSS" in m for m in C.controle_page(None, page("", "<style>@media print{.ce{flex-direction:column}}</style>"))))
cas("une géométrie « etroit » déclarée au moteur est refusée",
    any("etroit" in m for m in C.controle_page(None, page('<script>window.CAC_DESSINS = {}; window.CAC_DESSINS.x = {large: {vue: [0,0,10,10]}, etroit: {vue: [0,0,5,10]}};</script>'))))

with tempfile.TemporaryDirectory() as tmp:
    (Path(tmp) / "vide.html").write_text(page("<p>Rien ici.</p>"), encoding="utf-8")
    r = subprocess.run([sys.executable, str(ICI / "controle_chaines_en_ligne.py"), str(Path(tmp) / "vide.html")],
                       capture_output=True, text=True)
    cas("rien qui porte une chaîne : panne, code 2 (n°299)", r.returncode == 2, r.stdout + r.stderr)
    (Path(tmp) / "col.svg").write_text(COLONNE, encoding="utf-8")
    r = subprocess.run([sys.executable, str(ICI / "controle_chaines_en_ligne.py"), str(Path(tmp) / "col.svg")],
                       capture_output=True, text=True)
    cas("un fichier en colonne donné en argument : code 1", r.returncode == 1, r.stdout + r.stderr)

r = subprocess.run([sys.executable, str(ICI / "controle_chaines_en_ligne.py")], capture_output=True, text=True, cwd=str(ICI.parent))
cas("le dépôt réel : toutes les chaînes en ligne (code 0)", r.returncode == 0, r.stdout[-600:])

print(f"\n{sum(res)}/{len(res)} cas passent")
sys.exit(0 if all(res) else 1)
