#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""poser.py — l'épinglé du contexte dans la page complète d'une séquence (règle d'or n°375, 28/11/2026).

Pascal : « quand je regarde les questions, je ne me souviens plus du contexte… parce que ce n'est pas dans la même
fenêtre ». Le bloc (style + script de `epingle.css` et `epingle.js`, ce dossier) se pose juste avant `</head>`, entre
deux marqueurs, comme la lisibilité à l'écran et le mode mission. Le script fait le reste, dans la page : pour chaque
série de questions plus haute que la fenêtre, un dépliant collé en haut de l'écran, « 📌 Revoir le document et la
consigne », qui en garde une copie. Rien en mode mission (n°331), rien à l'impression, rien sans JavaScript.

Les ateliers des représentations ont le leur, écrit par leur générateur (`moteur.epingle`, PR #1004) : ce bloc ne
s'y pose pas.

    python3 _outils/epingle_contexte/poser.py <page.html> […]          # poser ou mettre à jour
    python3 _outils/epingle_contexte/poser.py --verifier <page.html> […]  # ne rien écrire : le bloc est-il à jour ?
    python3 _outils/epingle_contexte/poser.py --profil-t1 <page.html> […]  # activer seulement sur les pages Améthyste autorisées
    python3 _outils/epingle_contexte/poser.py --retirer <page.html> […]

Une page engendrée le reçoit de son générateur, qui appelle `poser(html)` (n°283).
Code de sortie (n°299) : 0 fait ou à jour · 1 une page n'est pas à jour (--verifier) · 2 aucune page lue, ou une page
où le bloc ne peut pas se poser.
"""
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
VERSION = "v1"
DEBUT = ("<!-- epingle-contexte %s : début — source unique : _outils/epingle_contexte/ (poser.py). "
         "Ne pas le modifier dans la page. -->" % VERSION)
FIN = "<!-- epingle-contexte : fin -->"
BLOC_RE = re.compile(r"<!-- epingle-contexte [^ ]+ : début.*?<!-- epingle-contexte : fin -->", re.S)


def bloc(html="", activer_t1=False):
    css = (ICI / "epingle.css").read_text(encoding="utf-8")
    js = (ICI / "epingle.js").read_text(encoding="utf-8")
    # Lot Améthyste : les autres sorties du poseur restent exactement identiques.
    if 'id="harmonie-381-t1"' in html and (activer_t1 or 'epingle-fin-t1' in html):
        css += (ICI / "epingle_t1.css").read_text(encoding="utf-8")
        js = profil_t1(js)
    return "%s\n<style>\n%s</style>\n<script>\n%s</script>\n%s" % (DEBUT, css, js, FIN)


def profil_t1(js):
    """Le profil ne modifie que le calcul du cadre, jamais les questions ou réponses."""
    def une(avant, apres):
        nonlocal js
        if js.count(avant) != 1:
            raise ValueError("Ancre du profil T1 introuvable ou multiple")
        js = js.replace(avant, apres, 1)
    une('if (x.closest(".epingle")) return;', 'if (x.closest(".epingle,.re-reserve")) return; // réserve locale, pas une barre du site')
    une("    poses.forEach(caler1);", "    poses.forEach(caler1);\n    positionT1();")
    une("  var ecoute = false;", (ICI / "epingle_t1_position.js").read_text(encoding="utf-8") + "\n  var ecoute = false;")
    une('  function ecouter(){', '  function ecouter(){\n    W.addEventListener("scroll", demanderPositionT1, {passive:true});')
    return js


def retirer(html):
    return BLOC_RE.sub("", html).replace("\n\n</head>", "\n</head>")


def poser(html, activer_t1=False):
    """La page avec son bloc à jour, à la même place s'il y est déjà. Lève ValueError si deux blocs, ou nulle place."""
    trouves = BLOC_RE.findall(html)
    if len(trouves) > 1:
        raise ValueError("%d blocs epingle-contexte dans la page" % len(trouves))
    b = bloc(html, activer_t1)
    if trouves:
        return BLOC_RE.sub(lambda _m: b, html, count=1)
    if html.count("</head>") >= 1:
        return re.sub(r"\s*</head>", lambda _m: "\n" + b + "\n</head>", html, count=1)
    # une page engendrée sans </head> (HTML5 le permet) : juste avant <body>, comme la lisibilité à l'écran
    if re.search(r"<body\b", html):
        return re.sub(r"\s*(<body\b)", lambda m: "\n" + b + "\n" + m.group(1), html, count=1)
    raise ValueError("ni </head> ni <body> : aucune place où poser le bloc")


def main(args):
    verifier, enlever = "--verifier" in args, "--retirer" in args
    activer_t1 = "--profil-t1" in args
    pages = [Path(a) for a in args if not a.startswith("--")]
    if not pages:
        print("⛔ EN PANNE : aucune page donnée (n°299)")
        return 2
    ecart, pannes = 0, 0
    for p in pages:
        if not p.is_file():
            print("⛔ EN PANNE : %s n'existe pas (n°299)" % p)
            pannes += 1
            continue
        avant = p.read_text(encoding="utf-8")
        try:
            apres = retirer(avant) if enlever else poser(avant, activer_t1=activer_t1)
        except ValueError as err:
            print("⛔ %s : %s" % (p, err))
            pannes += 1
            continue
        if apres != avant:
            ecart += 1
            if verifier:
                print("À METTRE À JOUR : %s" % p)
            else:
                p.write_text(apres, encoding="utf-8")
                print("%s : %s" % ("retiré" if enlever else "posé", p))
    print("%d page(s) lue(s), %d %s, %d en panne" % (len(pages), ecart, "à mettre à jour" if verifier else "changée(s)", pannes))
    return 2 if pannes else (1 if verifier and ecart else 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
