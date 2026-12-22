# -*- coding: utf-8 -*-
"""Les documents de 3e_C4.1 (règles d'or n°233 et n°345, 28/11/2026).

« Dimensionner la batterie » est lu dans la séquence elle-même. Les cinq autres (22/12/2026) sont écrits ici : ils
remplacent, devant les questions, deux planches qui donnaient la réponse (`contraintes_site_cyclonique.svg` et
`materiaux_procedes_abaque.svg`, gardées dans les corrections). Ils donnent les données, jamais le choix.

Ce script LIT dans l'activité 2 (« Dimensionner pour tenir 72 h ») la ligne des ressources — la consommation de la
station, la tension de la batterie, les deux relations — et les batteries du catalogue proposées au choix. Le document
« Dimensionner la batterie » les montre sans aucun résultat de calcul : faire le calcul, c'est la question.

    python3 documents_qcm.py             écrit documents_qcm_3e_C4.1.json
    python3 documents_qcm.py --verifier  sortie 0 s'il est à jour, 1 sinon
    puis : python3 ../../../../_outils/document_qcm.py documents_qcm_3e_C4.1.json
"""
import html
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "documents_qcm_3e_C4.1.json")
SEQ = open(os.path.join(ICI, "sequence_3e_C4.1-C4.2_energie_station.html"), encoding="utf-8").read()


def clair(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip()


_a = SEQ[SEQ.index("Dimensionner pour tenir 72 h"):]
_a = _a[:_a.index("Le crash-test cyclone")]
RES = clair(re.search(r"<b>Ressources\s*:</b>(.*?)</div>", _a, re.S).group(1))
CONSO = re.search(r"conso de la station : (\d+) W en continu", RES).group(1)
TENSION = re.search(r"batterie (\d+) V", RES).group(1)
DUREE = re.search(r"tenir (\d+) h", SEQ[SEQ.index("Dimensionner pour tenir"):][:40]).group(1)
assert "énergie (Wh) = puissance (W) × durée (h)" in RES and "capacité (Ah) = énergie (Wh) ÷ tension (V)" in RES, RES
CATALOGUE = [re.match(r"(\d+) Ah", v).group(1) for v in re.findall(r'name="d2_3" id="d2_3__\d" value="([^"]+)"', _a)
             if re.match(r"\d+ Ah", v)]
CATALOGUE = sorted(set(CATALOGUE), key=int)
assert (CONSO, TENSION, DUREE, CATALOGUE) == ("6", "12", "72", ["20", "40", "100"]), (CONSO, TENSION, DUREE, CATALOGUE)


def fiches(*cartes):
    return {"fiches": [{"titre": t, "lignes": list(l)} for t, *l in cartes]}


SERIE = "en série"
DOCUMENTS_ECRITS = {
    # activité 3 et question 17 : ce que le lieu fait subir, sans dire ce qu'il faut choisir
    "doc_contraintes_site": {
        "titre": "Ce que le lieu fait subir à la station",
        "sous_titre": "Bord de mer, à la Martinique.",
        "desc": "Ce que le lieu fait subir à la station, en bord de mer, à la Martinique. Vent : jusqu'à 230 km/h (kilomètres par heure) pendant un cyclone ; il pousse et secoue toutes les pièces. Embruns : le vent porte de l'eau de mer salée jusqu'à la station, toute l'année. Soleil : des rayons UV (ultraviolets) très forts, toute l'année. Chaleur et humidité : l'air est chaud et humide, les pluies sont fortes, et l'électronique chauffe aussi. Environnement : fabriquer, transporter et jeter une pièce pollue. Le document ne dit pas quel matériau choisir.",
        "blocs": [fiches(
            ("Vent", "Jusqu'à 230 km/h pendant un cyclone.", "Il pousse et secoue toutes les pièces."),
            ("Embruns", "Le vent porte de l'eau de mer salée jusqu'à la station, toute l'année."),
            ("Soleil", "Des rayons UV très forts, toute l'année."),
            ("Chaleur et humidité", "Air chaud et humide, fortes pluies.", "L'électronique chauffe aussi."),
            ("Environnement", "Fabriquer, transporter et jeter une pièce pollue."))],
        "note": "km/h : kilomètres par heure · UV : ultraviolets.",
    },
    # activité 4 : trois documents à croiser
    "doc_pieces_station": {
        "titre": "Les quatre pièces à fabriquer",
        "desc": "Les quatre pièces à fabriquer. Mât : un long tube, il porte tout et prend le vent, fabriqué en série. "
                "Coffret : une forme complexe avec des aérations, il protège l'électronique, fabriqué en série. Support "
                "du panneau : une longue barre de même forme partout, en haut du mât, elle doit être légère, fabriquée "
                "en série. Carénage de l'anémomètre : une petite forme sur mesure, un seul exemplaire.",
        "blocs": [fiches(
            ("Mât", "Un long tube. Il porte tout et prend le vent.", "Fabriqué en série."),
            ("Coffret", "Forme complexe, avec des aérations.", "Il protège l'électronique.", "Fabriqué en série."),
            ("Support du panneau", "Longue barre, de même forme partout.", "En haut du mât : il doit être léger.", "Fabriqué en série."),
            ("Carénage de l'anémomètre", "Petite forme sur mesure.", "Un seul exemplaire."))],
    },
    "doc_materiaux_station": {
        "titre": "Les matériaux",
        "desc": "Les matériaux du bureau d'études. Acier brut : très solide et lourd, rouille avec le sel, se recycle. "
                "Acier galvanisé à chaud : très solide et lourd, une couche de zinc le couvre, se recycle. Aluminium : "
                "léger, ne rouille pas, se recycle. PVC ordinaire : plastique bon marché, casse au soleil. ABS : "
                "plastique pour l'impression 3D, à vernir contre les UV. Polycarbonate traité anti-UV : plastique "
                "résistant aux chocs, isolant.",
        "blocs": [fiches(
            ("Acier brut", "Très solide, lourd. Rouille avec le sel.", "Se recycle."),
            ("Acier galvanisé à chaud", "Très solide, lourd. Couvert de zinc.", "Se recycle."),
            ("Aluminium", "Léger. Ne rouille pas. Se recycle."),
            ("PVC ordinaire", "Plastique bon marché. Casse au soleil."),
            ("ABS", "Plastique pour l'impression 3D.", "À vernir contre les UV."),
            ("Polycarbonate traité anti-UV", "Plastique résistant aux chocs. Isolant."))],
        "note": "UV : rayons ultraviolets du soleil.",
    },
    "doc_procedes_station": {
        "titre": "Les procédés",
        "desc": "Les procédés de mise en forme. Laminage + soudure : des rouleaux étirent le métal, on obtient des tubes "
                "et des tôles. Extrusion : la matière sort par une ouverture, on obtient des barres de même forme "
                "partout. Moulage par injection : du plastique fondu remplit un moule, pour des formes complexes ; le "
                "moule coûte très cher, chaque pièce ensuite très peu. Impression 3D : du plastique déposé couche par "
                "couche, sans moule ; chaque pièce prend des heures.",
        "blocs": [fiches(
            ("Laminage + soudure", "Des rouleaux étirent le métal : tubes et tôles."),
            ("Extrusion", "La matière sort par une ouverture : barres de même forme partout."),
            ("Moulage par injection", "Du plastique fondu remplit un moule : formes complexes.", "Le moule coûte très cher, chaque pièce très peu."),
            ("Impression 3D", "Du plastique déposé couche par couche, sans moule.", "Chaque pièce prend des heures."))],
    },
    # question 20 : quatre pièces et leur procédé ; la couleur est la même partout
    "doc_pieces_et_procedes": {
        "titre": "Quatre pièces et leur fabrication",
        "desc": 'Quatre pièces de la station et leur fabrication. Mât : long tube ; en série ; gris ; laminage + soudure. Coffret : forme complexe ; en série ; gris ; moulage par injection. Support du panneau : longue barre ; en série ; gris ; extrusion. Carénage : forme sur mesure ; un seul ; gris ; impression 3D. Le document ne dit pas ce qui a fait choisir le procédé.',
        "blocs": [{"fiches": [
            {"titre": t, "lignes": ["Forme : %s · nombre : %s" % (f, n), "Couleur : gris", "Procédé : " + p]} for t, f, n, p in (
                ("Mât", "long tube", SERIE, "laminage + soudure"),
                ("Coffret", "complexe", SERIE, "moulage par injection"),
                ("Support du panneau", "longue barre", SERIE, "extrusion"),
                ("Carénage", "sur mesure", "un seul", "impression 3D"))]}],
        "note": "Le document ne dit pas ce qui a fait choisir le procédé : c'est la question.",
    },
}


def donnees():
    return {
        "qcm": ["qcm_3e_C4.1-C4.2_energie_station.html"],
        "documents": {
            "doc_dimensionner_batterie": {
                "titre": "Dimensionner la batterie",
                "sous_titre": "W : watts · Wh : wattheures · Ah : ampères-heures · V : volts · h : heures.",
                "desc": "Les données pour dimensionner la batterie de la station. Le besoin : la station consomme %s W "
                        "(watts) en continu ; elle doit tenir %s h (heures) sans réseau, pendant un cyclone ; sa batterie "
                        "est sous %s V (volts). Les deux relations : énergie (Wh, wattheures) = puissance (W) × durée "
                        "(h) ; capacité (Ah, ampères-heures) = énergie (Wh) ÷ tension (V). Le catalogue propose des "
                        "batteries de %s Ah. Le document ne donne aucun résultat de calcul."
                        % (CONSO, DUREE, TENSION, ", ".join(CATALOGUE[:-1]) + " et " + CATALOGUE[-1]),
                "blocs": [
                    {"fiches": [{"titre": "Le besoin", "paires": [["Consommation", CONSO + " W en continu"],
                                                                  ["Autonomie exigée", DUREE + " h"],
                                                                  ["Tension", TENSION + " V"]]}]},
                    {"fiches": [{"titre": "Les deux relations",
                                 "lignes": ["énergie = puissance × durée", "   en Wh = W × h",
                                            "capacité = énergie ÷ tension", "   en Ah = Wh ÷ V"]}]},
                    {"fiches": [{"titre": "Le catalogue", "lignes": ["Batteries de " + " · ".join(c + " Ah" for c in CATALOGUE)]}]},
                ],
                "note": "Le document ne donne aucun résultat de calcul : c'est la question.",
            },
            **DOCUMENTS_ECRITS,
        },
    }


def texte():
    return json.dumps(donnees(), ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    neuf = texte()
    if "--verifier" in sys.argv:
        ok = os.path.exists(SORTIE) and open(SORTIE, encoding="utf-8").read() == neuf
        print("✅ documents_qcm_3e_C4.1.json est à jour de la séquence" if ok
              else "✘ documents_qcm_3e_C4.1.json n'est pas à jour : relancer sans --verifier")
        sys.exit(0 if ok else 1)
    open(SORTIE, "w", encoding="utf-8").write(neuf)
    print("écrit :", os.path.relpath(SORTIE, ICI))
