# -*- coding: utf-8 -*-
"""poser_compteur_sous_liste.py — dans un QCM, le compteur dit la place dans la liste en cours.

POURQUOI (audit externe du 01/12/2026, décision de Pascal du 03/12/2026, « 1a »)
-------------------------------------------------------------------------------
En mode « 10 questions », la page montre dix boutons (1, 4, 7 … 28) et écrit « Question 1 / 30 » : l'élève peut
croire que le mode n'a pas pris. Le compteur disait le numéro de la question dans la BANQUE et le total de la banque,
quel que soit le mode. Il en va de même pour « Entraînement mélangé », « Uniquement mes erreurs », une compétence
ciblée, un piège, les questions marquées.

CE QU'IL FAIT
-------------
Dans chaque `qcm*.html` qui porte le moteur du gabarit, et dans le gabarit des ateliers (`gabarit_qcm.tpl`), il
remplace UNE ligne du moteur — celle qui écrit le compteur — par quelques lignes :

  · parcours complet : « Question 7 / 30 », comme avant ;
  · une liste en cours (dix questions, mélange, erreurs…) : « Question 3 / 10 · n° 7 de la banque » — la place dans
    la liste, sa longueur, et le numéro d'origine, celui des boutons de la grille, pour que l'élève et le professeur
    parlent de la même question.

Le texte « · n° 7 de la banque » est écrit dans un `<span id="qBanque">` que le moteur crée au besoin, après le total.
Le HTML de la page n'est pas touché : `controle_effectifs_qcm.py` y lit toujours le total de la banque.
Une page qui l'a déjà n'est pas touchée (idempotent). Une page sans ce moteur est laissée, et dite.

Usage :
    python3 _outils/poser_compteur_sous_liste.py [chemins…]             # écrit
    python3 _outils/poser_compteur_sous_liste.py --verifier [chemins…]  # n'écrit rien : 1 si une page n'a pas le compteur
Sortie : 0 · 1 (--verifier, au moins une page à poser) · 2 EN PANNE (aucun QCM lu, n°299).
"""
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IGNORES = {".git", "node_modules", "_archive-anciennes-versions", "_outils", "_exports"}
GABARIT = os.path.join(RACINE, "theme-1-objets-systemes-usages-interactions", "ateliers-representations",
                       "_generation", "gabarit_qcm.tpl")
MARQUE = 's.id="qBanque"'          # la ligne du moteur qui crée le texte « · n° 7 de la banque »
ANCIEN = '$("qNum").textContent=i+1; $("qTot").textContent=N;'
NEUF = ('{ /* le compteur dit la place dans la liste en cours (04/12/2026) : « Question 3 / 10 · n° 7 de la banque » */\n'
        '    const l=listeActive(), p=l.indexOf(i), sous=!!etat.sousListe&&p>=0;\n'
        '    $("qNum").textContent=sous?p+1:i+1; $("qTot").textContent=sous?l.length:N;\n'
        '    let s=$("qBanque"); if(!s){ s=document.createElement("span"); s.id="qBanque"; $("qTot").after(s); }\n'
        '    s.textContent=sous?" · n° "+(i+1)+" de la banque":""; }')


def cibles(departs):
    for depart in departs:
        if os.path.isfile(depart):
            yield depart
            continue
        for dossier, sous, noms in os.walk(depart):
            sous[:] = sorted(d for d in sous if d not in IGNORES and not d.startswith("."))
            for nom in sorted(noms):
                if nom.startswith("qcm") and nom.endswith(".html"):
                    yield os.path.join(dossier, nom)
    if departs == [RACINE] and os.path.isfile(GABARIT):
        yield GABARIT


def poser(texte):
    """Rend (texte, statut) — statut : « posé », « déjà », « sans moteur »."""
    if MARQUE in texte:
        return texte, "déjà"
    if texte.count(ANCIEN) != 1 or "function listeActive" not in texte or "etat.sousListe" not in texte:
        return texte, "sans moteur"
    return texte.replace(ANCIEN, NEUF, 1), "posé"


def main(argv):
    verifier = "--verifier" in argv
    departs = [a for a in argv if not a.startswith("--")] or [RACINE]
    compte = {"posé": [], "déjà": [], "sans moteur": [], "à poser": []}
    lus = 0
    for chemin in cibles(departs):
        try:
            texte = open(chemin, encoding="utf-8").read()
        except OSError:
            continue
        lus += 1
        neuf, statut = poser(texte)
        rel = os.path.relpath(chemin, RACINE)
        if verifier and statut == "posé":
            compte["à poser"].append(rel)
            continue
        compte[statut].append(rel)
        if statut == "posé":
            open(chemin, "w", encoding="utf-8").write(neuf)
    if not lus:
        print("⛔ EN PANNE : aucun QCM lu (n°299).")
        return 2
    for rel in compte["sans moteur"]:
        print("· sans le moteur du gabarit (laissé) :", rel)
    for rel in compte["à poser"]:
        print("✘ compteur à poser :", rel)
    print(f"{lus} fichier(s) lus · {len(compte['posé'])} posé(s) · {len(compte['déjà'])} déjà · "
          f"{len(compte['à poser'])} à poser · {len(compte['sans moteur'])} sans moteur")
    return 1 if verifier and compte["à poser"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
