# -*- coding: utf-8 -*-
"""Les documents du QCM de 5e_C7.1, lus dans la séquence elle-même (règles d'or n°233 et n°345, 27/11/2026).

Ce lot n'a pas de fichier de modèle : ses nombres sont ceux de la page. Ce script les y LIT (la situation de M. Alvarez,
le planning de l'activité 1a, celui de l'atelier de planification), si bien qu'un nombre changé dans la séquence change le document du QCM — et que
`--verifier` le dit.

    python3 documents_qcm.py             écrit documents_qcm_5e_C7.1.json
    python3 documents_qcm.py --verifier  sortie 0 s'il est à jour, 1 sinon
    puis : python3 ../../../../_outils/document_qcm.py documents_qcm_5e_C7.1.json
"""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "documents_qcm_5e_C7.1.json")
SEQ = open(os.path.join(ICI, "sequence_5e_C7_mini-projet-objet.html"), encoding="utf-8").read()

# la situation : les nombres que M. Alvarez a relevés
assert "Deux cents élèves entrent en\nhuit minutes" in SEQ and "vingt casiers ouverts" in SEQ
assert "<b>trois chutes en un mois</b>" in SEQ
# le planning de l'activité 1a : celui de l'atelier de planification (projet de 5e), LU dans son corrigé calculé —
# un seul planning pour la séquence, l'atelier, la synthèse et le QCM (audit du 10/12/2026 : la séquence en avait un
# autre, de quatre tâches en minutes). La séquence doit porter exactement ces lignes : `--verifier` le dit.
CORRIGE = json.load(open(os.path.join(ICI, "..", "..", "atelier-planification", "_corrige_calcule.json"),
                         encoding="utf-8"))["indicateur-rangement-hall"]


def prevue(i):
    t0, d = CORRIGE["debut_au_plus_tot"][i], CORRIGE["duree_tache"][i]
    if d == 0:
        return "fin de la séance %d" % t0
    return "séance %d" % (t0 + 1) if d == 1 else "séances %d à %d" % (t0 + 1, t0 + d)


def seance_courte(i):
    """La séance du document du QCM, sans le mot « séance » (il est dans l'en-tête) : à 350 unités de large,
    « séances 3 à 4 » sortait du cadre (audit de couverture du 18/12/2026)."""
    t0, d = CORRIGE["debut_au_plus_tot"][i], CORRIGE["duree_tache"][i]
    if d == 0:
        return "fin %d" % t0
    return "%d" % (t0 + 1) if d == 1 else "%d à %d" % (t0 + 1, t0 + d)


def lignes_1a():
    """Les lignes du tableau de l'activité 1a, telles que la séquence doit les porter."""
    out = []
    for i in sorted(CORRIGE["libelle"]):
        jal = " ◆&nbsp;jalon" if CORRIGE["nature"][i] == "jalon" else ""
        d = CORRIGE["duree_tache"][i]
        duree = "" if CORRIGE["nature"][i] == "jalon" else " <i>(%d&nbsp;séance%s)</i>" % (d, "" if d == 1 else "s")
        # trois colonnes, la durée dans la première : à 390 px, une quatrième sortait de l'écran
        out.append('<tr data-tache="%s"><td><b>%s</b>&nbsp;· %s%s%s</td><td>%s</td><td>%s</td></tr>'
                   % (i, i, CORRIGE["libelle"][i], duree, jal,
                      ", ".join(CORRIGE["anteriorite"][i]) or "—", prevue(i)))
    return out


_dans_seq = re.findall(r'<tr data-tache="[A-Z]">.*?</tr>', SEQ)
if _dans_seq and _dans_seq != lignes_1a():
    sys.exit("✘ le tableau de l'activité 1a n'est plus celui du corrigé calculé de l'atelier : le recopier depuis "
             "documents_qcm.py (lignes_1a)")
# les noms courts du document du QCM (un téléphone n'a pas la place des libellés complets)
COURT = {"A": "Observer le hall", "B": "Choisir le signal", "C": "Dessiner le support",
         "D": "Choisir le matériau", "E": "Fabriquer le support", "F": "Installer dans le hall",
         "G": "En service ◆ jalon"}
assert sorted(COURT) == sorted(CORRIGE["libelle"])


def donnees():
    lignes = [["%s · %s" % (i, COURT[i]), str(CORRIGE["duree_tache"][i]),
               ", ".join(CORRIGE["anteriorite"][i]) or "—", seance_courte(i)] for i in sorted(CORRIGE["libelle"])]
    def phrase(i):
        d, att, p = CORRIGE["duree_tache"][i], CORRIGE["anteriorite"][i], prevue(i)
        nom = COURT[i].replace(" ◆ jalon", "").lower()
        if CORRIGE["nature"][i] == "jalon":
            return "%s, %s : un jalon, sans durée, qui attend %s, à la %s." % (i, nom, " et ".join(att), p)
        return "%s, %s : %d séance%s, %s, prévue en %s." % (
            i, nom, d, "" if d == 1 else "s",
            ("attend " + " et ".join(att)) if att else "n'attend rien", p)
    dire = " ".join(phrase(i) for i in sorted(CORRIGE["libelle"]))
    return {
        "qcm": ["qcm_5e_C7_mini-projet.html"],
        "documents": {
            "doc_releve_hall": {
                "titre": "Ce que M. Alvarez a relevé",
                "sous_titre": "Le hall de la Brooklyn Middle School, le matin, avant la sonnerie.",
                "desc": "Ce que M. Alvarez, qui s'occupe du bâtiment, a relevé dans le hall : deux cents élèves entrent "
                        "en huit minutes ; vingt casiers ouverts, sans porte, contre le mur ; trois chutes en un mois, "
                        "sur des sacs posés par terre ; le hall est un grand espace ouvert.",
                "blocs": [{"fiches": [
                    {"titre": "Les élèves", "lignes": ["200 élèves entrent en 8 minutes."]},
                    {"titre": "Les casiers", "lignes": ["20 casiers ouverts, sans porte, contre le mur."]},
                    {"titre": "Les sacs", "lignes": ["3 chutes en un mois, sur des sacs posés par terre."]},
                    {"titre": "Le hall", "lignes": ["Un grand espace ouvert."]},
                ]}],
                "note": "Relevé tel que M. Alvarez le donne : chaque ligne est un fait, aucune n'est un avis.",
            },
            "doc_planning_equipe": {
                "titre": "Le planning de l'équipe",
                "sous_titre": "L'indicateur du hall : les tâches, leur durée, ce qu'elles attendent.",
                "desc": "Le planning de l'équipe pour l'indicateur du hall, une ligne par tâche, avec sa durée en "
                        "séances, la tâche qu'elle attend et la séance où elle est prévue. " + dire,
                "blocs": [{"tableau": {"colonnes": ["Tâche", "Durée", "Attend", "Séance"],
                                       "largeurs": [170, 46, 50, 56], "lignes": lignes}}],
                "note": "Durée en séances · « Attend » : la tâche qui doit être finie avant de commencer · "
                        "Séance : celle où la tâche est prévue (« fin 7 » : à la fin de la séance 7) · "
                        "◆ jalon : un point de contrôle, sans durée.",
            },
        },
    }


def texte():
    return json.dumps(donnees(), ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    neuf = texte()
    if "--verifier" in sys.argv:
        ok = os.path.exists(SORTIE) and open(SORTIE, encoding="utf-8").read() == neuf
        print("✅ documents_qcm_5e_C7.1.json est à jour de la séquence" if ok
              else "✘ documents_qcm_5e_C7.1.json n'est pas à jour : relancer sans --verifier")
        sys.exit(0 if ok else 1)
    open(SORTIE, "w", encoding="utf-8").write(neuf)
    print("écrit :", os.path.relpath(SORTIE, ICI))
