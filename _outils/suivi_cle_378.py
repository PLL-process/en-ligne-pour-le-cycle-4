#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tableau de suivi de la clé de voûte n°378 (« Moins à lire, plus à voir et à entendre », en essai depuis le
05/12/2026), séquence par séquence, pour les trois thèmes — la mise en œuvre décidée par Pascal le 05/12/2026.

    python3 _outils/suivi_cle_378.py            # affiche le tableau (rien n'est écrit)
    python3 _outils/suivi_cle_378.py --ecrire   # écrit docs/chantiers/SUIVI_CLE_378.md

Il rejoue les trois mesures et les range par séquence (pages `sequence*.html` des trois thèmes, hors archive) :
  · n°377 : mots visibles de la séance la plus lourde, séances au-delà de 1 200 mots (`audit_densite_lecture.py`) ;
  · n°380 : blocs de 60 mots et plus sans visuel visible, sur le nombre de ces blocs (même outil) ;
  · n°379 : consignes qui s'écoutent sur le nombre de consignes ; ⚠ si la seule voix est celle du navigateur
    (`controle_voix_consignes.py`) ;
  · n°381 : écarts à la palette commune (`controle_jetons_couleurs.py`).
La colonne « État » est celle du fichier déjà écrit (la passe la met à « fait <date> ») : le script la garde. Les
lignes sont rangées de la séance la plus lourde à la plus légère — l'ordre des vagues (skill `moins-lire-voir-entendre`).

CODES DE SORTIE (n°299) : 0 tableau fait · 2 aucune séquence lue.
"""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import audit_densite_lecture as densite  # noqa: E402
import controle_jetons_couleurs as couleurs  # noqa: E402
import controle_voix_consignes as voix  # noqa: E402

RACINE = os.path.dirname(ICI)
SORTIE = os.path.join(RACINE, "docs", "chantiers", "SUIVI_CLE_378.md")
ENTETE = "| Thème | Séquence | Séance la plus lourde (mots) | Séances > 1 200 | Blocs muets (n°380) | Consignes 🔊 (n°379) | Palette (n°381) | État |"


def etats_connus():
    etats = {}
    if os.path.isfile(SORTIE):
        for ligne in open(SORTIE, encoding="utf-8"):
            m = re.match(r"\|\s*\d\s*\|\s*`([^`]+)`.*\|\s*([^|]*?)\s*\|\s*$", ligne)
            if m:
                etats[m.group(1)] = m.group(2)
    return etats


def main():
    ecrire = "--ecrire" in sys.argv[1:]
    try:
        palette = {n: couleurs.norme(x["valeur"]) for n, x in
                   json.load(open(couleurs.PALETTE, encoding="utf-8"))["jetons"].items()}
    except (OSError, ValueError, KeyError) as e:
        print("Palette illisible : %s" % e, file=sys.stderr)
        return 2
    pages = []
    for i, t in enumerate(densite.THEMES, 1):
        for d, _, fs in os.walk(os.path.join(RACINE, t)):
            if "_archive" in d or "_generation" in d:
                continue
            pages += [(i, os.path.join(d, f)) for f in sorted(fs) if f.startswith("sequence") and f.endswith(".html")]
    etats = etats_connus()
    lignes = []
    for theme, p in pages:
        try:
            dn = densite.mesurer(p)
            vx = voix.lire(p)
            co = couleurs.lire(p, palette)
        except (OSError, ValueError) as e:
            print("Lecture impossible : %s (%s)" % (p, e), file=sys.stderr)
            continue
        if vx["renvoi"] or co is None:
            continue
        seances = [s["mots"] for k, s in dn["seances"].items() if k != "hors séance"] or [dn["visible"]["mots"]]
        grands = [b for b in dn["blocs"] if b["mots"] >= densite.SEUIL_VISUEL]
        muets = sum(1 for b in grands if not b["visuels"])
        nom = os.path.basename(p)
        lignes.append((max(seances), theme, nom, sum(x > densite.REPERE_SEANCE for x in seances), len(seances),
                       muets, len(grands), vx["consignes_avec_voix"], vx["consignes"], vx["N"], len(co["J1"]),
                       etats.get(nom, "à faire")))
    if not lignes:
        print("Aucune séquence lue : rien n'a été mesuré (n°299).", file=sys.stderr)
        return 2
    lignes.sort(key=lambda x: (-x[0], x[2]))
    corps = []
    for lourde, theme, nom, trop, n_s, muets, grands, avec, cons, nav, j1, etat in lignes:
        corps.append("| %d | `%s` | %d | %d / %d | %d / %d | %d / %d%s | %s | %s |"
                     % (theme, nom, lourde, trop, n_s, muets, grands, avec, cons, " ⚠ navigateur seul" if nav else "",
                        "✔" if not j1 else "%d écart(s)" % j1, etat))
    faits = sum(1 for x in lignes if x[-1].startswith("fait"))
    texte = "\n".join([
        "# Suivi de la clé de voûte n°378 — « Moins à lire, plus à voir et à entendre »",
        "",
        "Mise en œuvre décidée par Pascal le 05/12/2026 : **les trois thèmes, toutes les séquences**. Une séquence par PR,",
        "selon le skill `moins-lire-voir-entendre`, de la séance la plus lourde à la plus légère. Fichier engendré par",
        "`python3 _outils/suivi_cle_378.py --ecrire` : ne pas éditer les chiffres à la main ; seule la colonne « État » se",
        "garde d'une génération à l'autre.",
        "",
        "Repères : séance ≤ 1 200 mots visibles (≈ 9 min de lecture pure à 128 mots/min) ; écran ≤ 150 mots (n°377) ;",
        "un bloc de 60 mots et plus montre ce dont il parle (n°380) ; chaque consigne s'écoute (n°379) ; palette commune",
        "(n°381, `_outils/jetons/palette.json`).",
        "",
        "**%d séquences — %d faites, %d à faire.**" % (len(lignes), faits, len(lignes) - faits),
        "",
        ENTETE,
        "|---|---|---|---|---|---|---|---|",
    ] + corps) + "\n"
    if ecrire:
        os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
        open(SORTIE, "w", encoding="utf-8").write(texte)
        print("Écrit : %s (%d séquences, %d faites)" % (os.path.relpath(SORTIE, RACINE), len(lignes), faits))
    else:
        print(texte)
    return 0


if __name__ == "__main__":
    sys.exit(main())
