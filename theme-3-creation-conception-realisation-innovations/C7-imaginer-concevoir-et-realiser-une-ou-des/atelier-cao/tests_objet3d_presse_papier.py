#!/usr/bin/env python3
"""Suite de tests du presse-papier en 3D (TP 4e « Le dé sur sa pointe », atelier CAO) — modèle, cotes, affiches, vue, coupe.

    python3 tests_objet3d_presse_papier.py

Ce qui est propre à ce TP : les COTES DU TP lues dans le maillage (89 mm d'un côté plat à l'autre, dessus du socle à 19 mm,
pointe du dé à 19 − penetr ≈ 14,0 mm, dé monté de ≈ 55,8 mm) ; la place du volet (sous l'objet fini), replié ; la légende
parle avec les variables du TP ; la phrase de la coupe nomme l'empreinte et les hachures. Le reste — le modèle, les affiches,
la page ouverte en file:// réseau coupé, le glisser, le clavier, la coupe (le bouton après l'ouverture, l'image change, le
curseur déplace, recoller rend l'objet entier), l'impression, sans WebGL, et les trois gestes — est au banc commun,
_outils/objet3d/banc_vue.py. La source du modèle est _outils/objet3d/objets/presse_papier/objet.js.
Ce qu'elle NE vérifie PAS : la fluidité sur les vieux postes du collège (ici SwiftShader), ni qu'un élève comprenne
l'empreinte en la regardant (cela se voit en classe).
Code de sortie : 0 tout passe · 1 un test échoue · 2 la suite n'a pas pu tourner (règle n°299).
"""
import html
import json
import math
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
DEPOT = next(p for p in ICI.parents if (p / "_outils/objet3d/banc_vue.py").is_file())
sys.path.insert(0, str(DEPOT / "_outils/objet3d"))
from banc_vue import Banc, bornes

PAGE = ICI / "tp_4e_socle_assemblage.html"
PIECES = ["plinthe", "moulure", "de"]
PHI = (1 + 5 ** 0.5) / 2
M, C = 89.0, 89.0 / PHI
PENETR, RDE = 89.0 / PHI ** 6, C / PHI ** 4

if __name__ == "__main__":
    b = Banc()
    g = b.modele(None, PIECES, PAGE, "pp3d")
    pl, mo, de = ([[v * 1000 for v in q] for q in bornes(g, [n])] for n in PIECES)          # m → mm ; Y en haut dans le glTF
    plat = min(pl[1][0] - pl[0][0], pl[1][2] - pl[0][2])
    b.t("la plinthe : 89 mm d'un côté plat à l'autre (#M)", abs(plat - M) < 0.3, f"({plat:.2f} mm)")
    b.t("la plinthe : épaisse de Hsocle ≈ 13 mm, sous le plan", abs(-pl[0][1] - M / PHI ** 4) < 0.1 and abs(pl[1][1]) < 0.05, f"({-pl[0][1]:.2f} mm)")
    b.t("la moulure : dessus à 19 mm, rayon du bas 35 mm", abs(mo[1][1] - 19) < 0.05 and abs((mo[1][0] - mo[0][0]) / 2 - 35) < 0.2,
        f"({mo[1][1]:.2f} mm, r {(mo[1][0] - mo[0][0]) / 2:.2f} mm)")
    b.t("le dé : sa pointe à 19 − penetr ≈ 14,0 mm (elle s'enfonce de 5 mm)", abs(de[0][1] - (19 - PENETR)) < 0.35, f"({de[0][1]:.2f} mm)")
    haut_de = 19 - PENETR + 2 * ((C / 2 - RDE) * math.sqrt(3) + RDE)
    b.t("le dé : sur sa pointe, centré sur l'axe", abs((de[0][0] + de[1][0]) / 2) < 0.3 and abs((de[0][2] + de[1][2]) / 2) < 0.3
        and abs(de[1][1] - haut_de) < 0.6, f"(sommet {de[1][1]:.2f} mm, attendu {haut_de:.2f})")
    s = PAGE.read_text(encoding="utf-8")
    i_fini, i_3d, i_lire = s.find('class="attendu objet-fini"'), s.find('id="pp3dVolet"'), s.find('class="legende-badges"')
    b.t("le volet 3D suit l'objet fini, avant « Comment lire ce TP »", 0 < i_fini < i_3d < i_lire)
    b.t("le volet est replié (n°378)", re.search(r'<details class="o3d-volet" id="pp3dVolet">', s) is not None)
    legende = s[i_3d:s.find("</ol>", i_3d)]
    b.t("la légende parle avec les variables du TP", all(w in legende for w in ("#M", "#Hsocle", "#Rsocle", "#C", "#penetr")))
    aide = json.loads(html.unescape(re.search(r"data-o3d-options='([^']+)'", s[i_3d:]).group(1)))["coupe"]["aide"]
    b.t("la phrase de la coupe nomme l'empreinte et les hachures", "empreinte" in aide and "hachur" in aide, aide)
    b.coupe_traverse(g, PAGE, "pp3d", PIECES)
    b.vue(PAGE, "pp3d", "pp3dVolet", 3)
    sys.exit(b.fin())
