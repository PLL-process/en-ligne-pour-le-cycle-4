# -*- coding: utf-8 -*-
"""Le document du QCM du Book Train (4e_C4.1), lu dans le lot lui-même (règles d'or n°233 et n°345, 28/11/2026).

Ce script LIT les étapes du trajet du livre dans l'algorigramme corrigé de la séquence
(`Images/algorigramme_book-train_correction.svg`) et les remet dans l'ordre, en texte : sans les symboles, sans les
mots « Entrée » et « Sortie », sans les flèches OUI / NON. Choisir le symbole de chaque étape, et trouver où mène un
NON, c'est la question.

Second document (22/12/2026) : ce que fait chaque constituant, dans le désordre. Il remplace, sur quatre questions, les
deux figures des chaînes, qui portaient le corrigé. Il ne dit ni la fonction, ni l'ordre, ni la chaîne ; le script
vérifie que chaque constituant cité est bien dans la figure des deux chaînes du lot.

    python3 documents_qcm.py             écrit documents_qcm_4e_C4.1_book-train.json
    python3 documents_qcm.py --verifier  sortie 0 s'il est à jour, 1 sinon
    puis : python3 ../../../../_outils/document_qcm.py documents_qcm_4e_C4.1_book-train.json
"""
import html
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "documents_qcm_4e_C4.1_book-train.json")
SVG = open(os.path.join(ICI, "Images", "algorigramme_book-train_correction.svg"), encoding="utf-8").read()
TEXTES = [html.unescape(t).strip() for t in re.findall(r"<text[^>]*>([^<]*)", SVG)]
TEXTES = TEXTES[:TEXTES.index("FIN") + 1]          # après FIN : les étiquettes OUI / NON des flèches


def etapes():
    """Recolle les lignes coupées du dessin : une étape commence par une majuscule, ou par « Entrée : » / « Sortie : »."""
    out = []
    for t in TEXTES:
        if out and (t[:1].islower() or t.startswith("(")):
            out[-1] += " " + t
        else:
            out.append(t)
    propre = []
    for e in out:
        e = re.sub(r"^(Entrée|Sortie) : ", "", e)
        e = {"DÉBUT": "Début", "FIN": "Fin"}.get(e, e)
        propre.append(e[0].upper() + e[1:])
    return propre


ETAPES = etapes()
assert ETAPES[0] == "Début" and ETAPES[-1] == "Fin" and len(ETAPES) == 10, ETAPES
assert any(e.endswith("?") for e in ETAPES)


# Ce que fait chaque constituant, dans le désordre (22/12/2026)
CONSTITUANTS = [
    "Le moteur électrique reçoit du courant et fait tourner le réducteur.",
    "Le terminal de commande reçoit la demande du lecteur.",
    "Le convertisseur change le 480 V (volts) ~ en 24 V ⎓.",
    "L'automate compare la position du wagonnet et la destination, puis envoie « ralentir » à l'armoire.",
    "Le réducteur et les galets font avancer le wagonnet sur le rail.",
    "Un capteur du rail voit passer le wagonnet et prévient l'automate.",
    "L'armoire laisse passer, dose ou coupe le courant du moteur.",
    "L'écran du comptoir affiche « votre livre arrive ».",
    "Le réseau du bâtiment fournit du 480 V ~.",
]
_CH = html.unescape(re.sub(r"<[^>]+>", " ", open(os.path.join(ICI, "Images", "chaines_book-train_question.svg"),
                                                 encoding="utf-8").read())).lower()
for _mot in ("moteur électrique", "terminal de commande", "convertisseur", "automate", "réducteur", "galets", "capteurs du rail",
             "armoire", "écran du comptoir", "réseau du bâtiment"):
    assert _mot in _CH, _mot


def donnees():
    return {
        "qcm": ["qcm_book-train.html"],
        "documents": {
            "doc_trajet_book_train": {
                "titre": "Le trajet du livre, dans l'ordre",
                "sous_titre": "Les étapes du Book Train, de la commande au retour du wagonnet, avant d'être dessinées "
                              "en algorigramme.",
                "desc": "Les dix étapes du trajet du livre dans le Book Train, dans l'ordre : "
                        + " ".join("%d. %s%s" % (k + 1, e, "" if e.endswith("?") else ".") for k, e in enumerate(ETAPES))
                        + " Le document ne dit ni le symbole de chaque étape, ni où mène une réponse NON.",
                "blocs": [{"fiches": [{"titre": "Les étapes",
                                       "lignes": ["%d. %s%s" % (k + 1, e, "" if e.endswith("?") else ".")
                                                  for k, e in enumerate(ETAPES)]}]}],
                "note": "Le document ne dit ni le symbole de chaque étape, ni où mène une réponse NON : c'est la "
                        "question.",
            },
            "doc_constituants_book_train": {
                "titre": "Les constituants du Book Train, dans le désordre",
                "sous_titre": "Ce que fait chacun, quand un livre voyage.",
                "desc": "Neuf constituants du Book Train, dans le désordre, avec ce que fait chacun. "
                        + " ".join(CONSTITUANTS).replace("\u00a0", " ")
                        + " Le document ne dit ni la fonction de chacun, ni sa place, ni sa chaîne.",
                "blocs": [{"fiches": [{"titre": "Ce que fait chaque constituant", "lignes": ["• " + c for c in CONSTITUANTS]}]}],
                "note": "V : volts · ~ : courant alternatif · ⎓ : courant continu.",
            },
        },
    }


def texte():
    return json.dumps(donnees(), ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    neuf = texte()
    if "--verifier" in sys.argv:
        ok = os.path.exists(SORTIE) and open(SORTIE, encoding="utf-8").read() == neuf
        print("✅ documents_qcm_4e_C4.1_book-train.json est à jour du lot" if ok
              else "✘ documents_qcm_4e_C4.1_book-train.json n'est pas à jour : relancer sans --verifier")
        sys.exit(0 if ok else 1)
    open(SORTIE, "w", encoding="utf-8").write(neuf)
    print("écrit :", os.path.relpath(SORTIE, ICI))
