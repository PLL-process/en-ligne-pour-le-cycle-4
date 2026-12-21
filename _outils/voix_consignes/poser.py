#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose dans les pages élèves le bouton « 🔊 Écouter » de chaque consigne dont la voix existe (règle d'or n°379).

    python3 _outils/voix_consignes/poser.py                  # toutes les pages élèves du site
    python3 _outils/voix_consignes/poser.py <page.html>…     # ces pages
    python3 _outils/voix_consignes/poser.py --verifier       # n'écrit rien : sortie 1 si une page n'est pas à jour
    python3 _outils/voix_consignes/poser.py --retirer <page> # retire boutons et lecteur

Rejouable : il retire d'abord ce qu'il a posé, puis repose. Un bouton n'est posé QUE si `voix/<id>.ogg` ou `.mp3`
existe à côté de la page : tant que Piper n'a pas tourné, la page ne change pas. Le lecteur (`lecteur.css`,
`lecteur.js`, ce dossier) se pose avant `</head>` entre deux marqueurs, comme le mode mission — la page reste un seul
fichier qui marche hors ligne (n°305). Le premier bouton de la page est suivi d'un « 🐢 Plus lent » (×0,85).

CODES DE SORTIE (n°299) : 0 fait ou à jour · 1 une page n'est pas à jour (--verifier) · 2 aucune page lue.
Banc : `python3 _outils/voix_consignes/tests_voix_consignes.py`.
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import commun  # noqa: E402

VERSION = "v1"
DEBUT = ("<!-- voix-consignes %s : début — source unique : _outils/voix_consignes/ (poser.py). "
         "Ne pas le modifier dans la page. -->" % VERSION)
FIN = "<!-- voix-consignes : fin -->"
BLOC_RE = re.compile(r"\n?<!-- voix-consignes [^ ]+ : début.*?<!-- voix-consignes : fin -->", re.S)
BOUTON_RE = re.compile(r'<button type="button" class="(?:voix-consigne|voix-lent)"[^>]*>.*?</button>', re.S)
RENVOI = re.compile(r"<meta[^>]+http-equiv=[\"']?refresh", re.I)


def bouton(ident):
    return ('<button type="button" class="voix-consigne" data-voix="%s/%s" aria-pressed="false" '
            'aria-label="Écouter la consigne">🔊 <span class="vc-txt">Écouter</span></button>' % (commun.DOSSIER_VOIX, ident))


# 19/12/2026 : le nom accessible COMMENCE par le texte visible (« Plus lent »). « Voix plus lente » ne le contenait pas :
# une commande vocale qui dit ce qu'elle lit ne trouvait pas le bouton (WCAG 2.5.3 ; axe `label-content-name-mismatch`).
LENT = ('<button type="button" class="voix-lent" aria-pressed="false" aria-label="Plus lent : la voix lit moins vite">'
        '🐢 <span>Plus lent</span></button>')


def bloc():
    lire = lambda n: open(os.path.join(ICI, n), encoding="utf-8").read()
    return "%s\n<style>\n%s</style>\n<script>\n%s</script>\n%s" % (DEBUT, lire("lecteur.css"), lire("lecteur.js"), FIN)


def retirer(source):
    return BOUTON_RE.sub("", BLOC_RE.sub("", source))


REPERE = "<!--\x00voix-consignes : ici\x00-->"   # tient la place du bloc pendant qu'on repose les boutons


def poser(source, page):
    # 21/12/2026 : une page qui porte déjà le bloc le garde À SA PLACE. Avant, il était retiré puis reposé juste avant
    # </head> : dès qu'un autre poseur ajoutait son bloc après lui, --verifier disait la page « pas à jour » (54 pages le
    # 21/12) pour 140 lignes simplement déplacées. Une page neuve le reçoit toujours avant </head>.
    m = BLOC_RE.search(source)
    if m:
        source = source[:m.start()] + REPERE + source[m.end():]
    nu = retirer(source)
    poses = [(pos, ident) for ident, _t, pos in commun.consignes(nu.replace(REPERE, "")) if commun.fichiers_audio(page, ident)]
    if not poses:
        return nu.replace(REPERE, ""), 0
    if m:   # les positions des consignes sont comptées sans le repère : on les décale s'il est avant elles
        r = nu.index(REPERE)
        poses = [(pos + len(REPERE) if pos >= r else pos, ident) for pos, ident in poses]
    sortie = nu
    premier = min(p for p, _ in poses)
    for pos, ident in sorted(poses, reverse=True):
        ajout = bouton(ident) + (LENT if pos == premier else "")
        sortie = sortie[:pos] + ajout + sortie[pos:]
    if m:
        return sortie.replace(REPERE, "\n" + bloc(), 1), len(poses)
    i = sortie.lower().rfind("</head>")
    if i < 0:   # les quatre pages engendrées de 3e_C9.2 n'ont pas de </head> : le bloc se pose avant <body> (20/12/2026)
        m = re.search(r"<body\b", sortie, re.I)
        if not m:
            raise ValueError("ni </head> ni <body>")
        i = m.start()
    sortie = sortie[:i] + "\n" + bloc() + sortie[i:]   # BLOC_RE retire « \n » + bloc : rejouable à l'octet
    return sortie, len(poses)


def main():
    drapeaux = {a for a in sys.argv[1:] if a.startswith("--")}
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lues = changees = boutons = 0
    a_jour = True
    for page in commun.pages(args):
        if not os.path.isfile(page):
            print("Introuvable : " + page, file=sys.stderr)
            continue
        with open(page, encoding="utf-8", errors="replace") as f:
            source = f.read()
        if RENVOI.search(source):
            continue
        lues += 1
        try:
            neuf, n = (retirer(source), 0) if "--retirer" in drapeaux else poser(source, page)
        except ValueError as e:
            print("✘ %s : %s" % (page, e), file=sys.stderr)
            continue
        boutons += n
        if neuf == source:
            continue
        changees += 1
        if "--verifier" in drapeaux:
            a_jour = False
            print("✘ pas à jour : %s" % os.path.relpath(page, commun.RACINE))
            continue
        with open(page, "w", encoding="utf-8") as f:
            f.write(neuf)
    if not lues:
        print("Aucune page lue (n°299).", file=sys.stderr)
        return 2
    print("%d pages lues ; %d bouton(s) 🔊 ; %d page(s) %s" % (
        lues, boutons, changees, "à mettre à jour" if "--verifier" in drapeaux else "écrite(s)"))
    return 0 if a_jour else 1


if __name__ == "__main__":
    sys.exit(main())
