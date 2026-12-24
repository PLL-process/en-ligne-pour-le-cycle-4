#!/usr/bin/env python3
"""Suite de tests du vélo-cargo en 3D (5e_C3.1) — modèle, affiches, vue que l'élève fait tourner.

    python3 tests_objet3d_velo_cargo.py

Ce qui est propre à ce lot : la place du volet (après le dessin animé et sa prédiction, avant la question suivante) ; les
mots de la légende, pris dans le schéma de la chaîne d'énergie (n°120). Le reste — le modèle, les affiches, la page
ouverte en file:// réseau coupé, le glisser, le clavier, l'impression, sans WebGL, et les trois gestes (s'approcher,
zoomer, « Interroge-moi ») — est au banc commun, _outils/objet3d/banc_vue.py.
La source du modèle est _outils/objet3d/objets/velo_cargo/objet.js ; la page en porte le seul exemplaire.
Ce qu'elle NE vérifie PAS : que la vue soit fluide sur les vieux postes du collège (ici, rendu logiciel SwiftShader), ni
sur tablette ; ni qu'un élève y retrouve les pièces (cela se regarde en classe).
Code de sortie : 0 tout passe · 1 un test échoue · 2 la suite n'a pas pu tourner (règle n°299).
"""
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
DEPOT = next(p for p in ICI.parents if (p / "_outils/objet3d/banc_vue.py").is_file())
sys.path.insert(0, str(DEPOT / "_outils/objet3d"))
from banc_vue import Banc

PAGE = ICI / "sequence_5e_C3.1-C3.4_shanghai.html"

if __name__ == "__main__":
    b = Banc()
    s = PAGE.read_text(encoding="utf-8")
    i_fixe, i_3d, i_q5 = s.find('id="vppFixe"'), s.find('id="vc3dVolet"'), s.find('id="a1_5"')
    b.t("le volet 3D vient après le dessin animé (et sa prédiction), avant la question suivante", 0 < i_fixe < i_3d < i_q5)
    svg = (ICI / "Images" / "chaine_energie_velo_cargo.svg").read_text(encoding="utf-8")
    textes = " ".join(re.findall(r">([^<>]+)</text>", svg))
    legende = s[i_3d:s.find("</ol>", i_3d)]
    mots = ["ALIMENTER", "DISTRIBUER", "CONVERTIR", "Contrôleur", "de puissance", "Moteur dans", "le moyeu arrière",
            "Énergie", "chimique", "électrique", "cinétique"]
    b.t("les mots de la légende sont ceux du schéma de la chaîne (n°120)",
        all(w in textes for w in mots) and all(w.lower() in legende.lower() for w in mots),
        str([w for w in mots if w.lower() not in legende.lower() or w not in textes]))
    b.modele(None, ["batterie", "controleur", "moteur", "cadre"], PAGE, "vc3d")
    b.vue(PAGE, "vc3d", "vc3dVolet", 4)
    sys.exit(b.fin())
