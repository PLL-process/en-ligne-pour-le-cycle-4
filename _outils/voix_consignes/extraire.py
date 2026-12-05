#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Relève les consignes des pages élèves et tient `voix/consignes.json` à côté de chaque page (règle d'or n°379).

    python3 _outils/voix_consignes/extraire.py                 # toutes les pages élèves du site
    python3 _outils/voix_consignes/extraire.py <page.html>…    # ces pages
    python3 _outils/voix_consignes/extraire.py --verifier      # n'écrit rien : sortie 1 si une fiche n'est plus à jour

Pour chaque page, la fiche dit, consigne par consigne : `id` (empreinte du texte), `texte` (ce que l'élève lit) et
`dit` (ce que Piper prononcera — par défaut le texte ; on le change pour un sigle ou un mot que la voix lit mal, sans
toucher le texte affiché). Une consigne déjà relevée garde son « dit » et l'état de sa prise (`prise` : « à produire »,
« à écouter », « validée à l'oreille » — seule l'écoute de Pascal donne le troisième). Une consigne disparue de la page
quitte la fiche ; son fichier audio éventuel reste, à supprimer à la main.

CODES DE SORTIE (n°299) : 0 fait ou à jour · 1 une fiche n'est pas à jour (--verifier) · 2 aucune page lue.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun  # noqa: E402

RENVOI = re.compile(r"<meta[^>]+http-equiv=[\"']?refresh", re.I)


def releve(page):
    with open(page, encoding="utf-8", errors="replace") as f:
        source = f.read()
    if RENVOI.search(source):
        return None
    return commun.consignes(source)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    verifier = "--verifier" in sys.argv[1:]
    lues = ecrites = perimees = total = 0
    for page in commun.pages(args):
        if not os.path.isfile(page):
            print("Introuvable : " + page, file=sys.stderr)
            continue
        cons = releve(page)
        if cons is None:
            continue
        lues += 1
        fiche = commun.lire_fiche(page)
        nom = os.path.basename(page)
        avant = {c["id"]: c for c in fiche["pages"].get(nom, {}).get("consignes", [])}
        nouvelles, vus = [], set()
        for ident, texte, _ in cons:
            if ident in vus:          # deux consignes au texte identique se partagent la même voix
                continue
            vus.add(ident)
            c = avant.get(ident, {"id": ident, "texte": texte, "dit": texte, "prise": "à produire"})
            c["texte"] = texte
            nouvelles.append(c)
        total += len(nouvelles)
        if not nouvelles and nom not in fiche["pages"]:
            continue
        if fiche["pages"].get(nom, {}).get("consignes") == nouvelles:
            continue
        if verifier:
            perimees += 1
            print("✘ fiche à refaire : %s" % os.path.relpath(page, commun.RACINE))
            continue
        if nouvelles:
            fiche["pages"][nom] = {"consignes": nouvelles}
        else:
            fiche["pages"].pop(nom, None)
        fiche["_lisez_moi"] = ("Voix des consignes (règle d'or n°379). « texte » : ce que l'élève lit ; « dit » : ce que "
                               "Piper prononce (à corriger pour un sigle ou un mot mal lu) ; « prise » : à produire, à "
                               "écouter, validée à l'oreille (seule l'écoute de Pascal la valide). Fiche tenue par "
                               "_outils/voix_consignes/extraire.py.")
        commun.ecrire_fiche(page, fiche)
        ecrites += 1
    if not lues:
        print("Aucune page lue : rien n'a été relevé (n°299).", file=sys.stderr)
        return 2
    if verifier:
        print("%d pages lues, %d consignes ; %d fiche(s) à refaire" % (lues, total, perimees))
        return 1 if perimees else 0
    print("%d pages lues, %d consignes distinctes ; %d fiche(s) écrite(s)" % (lues, total, ecrites))
    return 0


if __name__ == "__main__":
    sys.exit(main())
