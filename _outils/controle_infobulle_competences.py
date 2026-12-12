# -*- coding: utf-8 -*-
"""Règles d'or n°388 et n°390 : une étiquette de compétence (5e_C4.1…) se lit en toutes lettres au survol, au clavier,
au toucher ; et la ligne des compétences s'affiche au premier écran de chaque page.

    python3 _outils/controle_infobulle_competences.py [racine]

Pour chaque page qui porte une étiquette `badge code` d'un code connu :
  · elle porte le bloc de `_outils/infobulle_competences/` À JOUR (identique à ce que poser.py écrirait) ;
  · aucune étiquette ne garde un `title` seul : il ne s'affiche pas au doigt, ni sur Chrome de tablette.
Pour chaque page qui porte une ligne `<div class="badges">` avec un code (n°390, `infobulle_competences/premier_ecran.py`) :
  · une étiquette `badge code` par code (« 4e_C7.1 · C7.2 », « 5e_C9.1 → C9.3 » n'ont pas de bulle) ;
  · dans une page à volet d'ouverture (#ouverture, n°311), la ligne est le premier bloc du volet.
Toute page d'élève d'un thème porte une ligne de compétences (n°390, « partout », Pascal, 11/12/2026) : séquences,
QCM, TP, ateliers et leurs cahiers, synthèses élève, lexiques, activités, entraînements, vues « en pièces ». Hors
champ : les pages de renvoi (http-equiv refresh), les pages d'images (`Images/`, cadres d'une séquence), les synthèses
professeur et fiches de l'enseignant, et les pages nommées dans SANS_LIGNE (une carte qui ne sert aucune compétence).
Sortie 1 : une page sans bloc, avec un bloc périmé, ou une étiquette dont le code n'a pas de données.
Sortie 2 : aucune étiquette lue (règle n°299 : un contrôle qui n'a rien vérifié est en panne, pas vert).
Les pages de `en_attente.json` (réservées par une autre session) sont comptées à part, jamais cachées.
Le banc au navigateur est `_outils/infobulle_competences/banc_infobulle.py`.
"""
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI / "infobulle_competences"))
import poser as P  # noqa: E402
import premier_ecran as PE  # noqa: E402

PAGES_ELEVES = re.compile(r"^(sequence|qcm_|tp_|atelier|cahier_|synthese_eleve|lexique_|activite|entrainement|miniquiz)"
                          r"|_en_pieces\.html$")
SANS_LIGNE = {
    # le modèle d'un TP de CAO, pour l'enseignant qui en écrit un autre ; aucune compétence propre
    "tp_modele_demonstration.html",
}


def controler(racine):
    racine = pathlib.Path(racine).resolve()
    att = []
    f = ICI / "infobulle_competences" / "en_attente.json"
    if f.exists():
        att = json.loads(f.read_text(encoding="utf-8")).get("prefixes", [])
    err, attente, ok, etiquettes = [], [], 0, 0
    for p in sorted(racine.rglob("*.html")):
        if any(x in p.parts for x in P.EXCLUS):
            continue
        t = p.read_text(encoding="utf-8", errors="replace")
        rel = str(p.relative_to(racine))
        n390 = PE.defauts(t)
        if (PAGES_ELEVES.search(p.name) and p.name not in SANS_LIGNE and "Images" not in p.parts
                and 'http-equiv="refresh"' not in t and not PE.LIGNE.search(t)):
            n390 = n390 + ["page d'élève sans ligne de compétences (ligne_page.py --depuis / --codes)"]
        if n390:
            (attente if any(rel.startswith(x) for x in att) else err).extend(
                "✘ %s : n°390 — %s" % (rel, d) for d in n390)
        codes = P.codes_de(re.sub(P._BLOC, "", t))
        if not codes:
            continue
        etiquettes += len(codes)
        inconnus = [c for c in codes if not P.donnees(c)]
        if inconnus:
            err.append("✘ %s : code sans données : %s" % (rel, ", ".join(inconnus)))
            continue
        try:
            a_jour = P.poser(t) == t
        except ValueError as e:
            err.append("✘ %s : %s" % (rel, e)); continue
        if a_jour:
            ok += 1
        elif any(rel.startswith(x) for x in att):
            attente.append(rel)
        else:
            err.append("✘ %s : infobulle absente ou périmée (poser.py)" % rel)
    return err, attente, ok, etiquettes


def main(argv):
    racine = argv[0] if argv else ICI.parent
    err, attente, ok, etiquettes = controler(racine)
    if etiquettes == 0:
        print("✘ aucune étiquette de compétence lue : rien n'a été vérifié (règle n°299)")
        return 2
    for e in err:
        print(e)
    for a in attente:
        print("… en attente (page réservée par une autre session) : %s" % a)
    print("%d page(s) à jour · %d en attente · %d en défaut" % (ok, len(attente), len(err)))
    if not err:
        print("✅ n°388 et n°390 : toute étiquette de compétence se lit en toutes lettres, et la ligne est au premier écran"
              + (" (sauf les pages en attente)" if attente else ""))
    return 1 if err else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
