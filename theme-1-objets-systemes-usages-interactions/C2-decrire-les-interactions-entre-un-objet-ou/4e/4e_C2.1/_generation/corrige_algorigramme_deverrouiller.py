#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le corrigé dessiné de l'activité 3 (4e_C2.1) : l'algorigramme de l'étape « déverrouiller », reprise et sortie d'échec comprises.

    python3 corrige_algorigramme_deverrouiller.py        (depuis n'importe où ; écrit Images/corrige_algorigramme_deverrouiller.svg)

Règle d'or n°43 : un dessin demandé se corrige par un dessin. La correction l'écrivait en six lignes ; l'élève ne pouvait pas
comparer ses formes ni ses flèches. Formes : norme ISO 5807 (n°393), les mêmes couleurs que « Les quatre formes ».
Les textes sont ceux de la correction écrite, abrégés ; aucune donnée nouvelle.
"""
import pathlib

SORTIE = pathlib.Path(__file__).resolve().parent.parent / "Images" / "corrige_algorigramme_deverrouiller.svg"
FL, TX, DOUX = "#8fb8ff", "#e8eefc", "#9bbefc"
C = 190                      # l'axe des formes
corps = []


def texte(x, y, s, t=15, coul=TX, gras=False, ancre="middle"):
    corps.append('<text x="%g" y="%g" font-size="%g" fill="%s"%s text-anchor="%s">%s</text>' % (x, y, t, coul, ' font-weight="700"' if gras else "", ancre, s))


def lignes(x, y, l, **o):
    for i, s in enumerate(l):
        texte(x, y + 5 + (i - (len(l) - 1) / 2) * 19, s, **o)


def ovale(x, y, w, h, l):
    corps.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="#173666" stroke="#7fb0ff" stroke-width="2"/>' % (x - w / 2, y - h / 2, w, h, h / 2))
    lignes(x, y, l)


def para(x, y, w, h, l):
    p = 9
    corps.append('<polygon points="%g,%g %g,%g %g,%g %g,%g" fill="#0d3320" stroke="#4fae7a" stroke-width="2"/>'
                 % (x - w / 2 + p, y - h / 2, x + w / 2 + p, y - h / 2, x + w / 2 - p, y + h / 2, x - w / 2 - p, y + h / 2))
    lignes(x, y, l)


def losange(x, y, w, h, l):
    corps.append('<polygon points="%g,%g %g,%g %g,%g %g,%g" fill="#2b1a3f" stroke="#a077d8" stroke-width="2"/>' % (x, y - h / 2, x + w / 2, y, x, y + h / 2, x - w / 2, y))
    lignes(x, y, l)


def fleche(d):
    corps.append('<path d="%s" fill="none" stroke="%s" stroke-width="2.2" stroke-linejoin="round" marker-end="url(#cad-p)"/>' % (d, FL))


ovale(C, 38, 220, 44, ["DÉBUT : vélo choisi"])
fleche("M%d 60V94" % C)
para(C, 126, 250, 60, ["Commander l'ouverture,", "afficher le temps restant"])
fleche("M%d 156V188" % C)
losange(C, 256, 230, 132, ["L'ancrage s'est-il", "ouvert en moins", "de 5 s ?"])
fleche("M305 256H338")
texte(321, 246, "oui", 14, DOUX)
ovale(387, 256, 92, 56, ["FIN", "(réussite)"])
fleche("M%d 322V358" % C)
texte(C + 10, 345, "non", 14, DOUX, ancre="start")
para(C, 390, 250, 60, ["Annoncer ce qui bloque,", "proposer de réessayer"])
fleche("M%d 420V452" % C)
losange(C, 512, 220, 116, ["Troisième", "tentative ?"])
fleche("M80 512H24V126H51")
texte(66, 502, "non", 14, DOUX)
corps.append('<text x="16" y="320" font-size="14" fill="%s" text-anchor="middle" transform="rotate(-90 16 320)">reprise</text>' % DOUX)
fleche("M%d 570V606" % C)
texte(C + 10, 593, "oui", 14, DOUX, ancre="start")
para(C, 638, 250, 60, ["Proposer un autre vélo,", "signaler l'ancrage"])
fleche("M%d 668V700" % C)
ovale(C, 724, 220, 44, ["FIN (échec)"])

DESC = ("De haut en bas. Ovale : DÉBUT, vélo choisi. Parallélogramme : commander l'ouverture, afficher le temps restant. Losange : l'ancrage "
        "s'est-il ouvert en moins de 5 s ? Oui, à droite : ovale FIN, réussite. Non, vers le bas : parallélogramme, annoncer ce qui bloque, "
        "proposer de réessayer. Losange : troisième tentative ? Non, à gauche : la flèche remonte jusqu'à « commander l'ouverture » ; c'est la "
        "reprise. Oui, vers le bas : parallélogramme, proposer un autre vélo, signaler l'ancrage. Ovale : FIN, échec.")
SORTIE.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 760" width="440" height="760" role="img" aria-labelledby="cad-t cad-d" '
                  'font-family="Segoe UI, system-ui, sans-serif"><title id="cad-t">Corrigé : l\'algorigramme de l\'étape déverrouiller</title>'
                  '<desc id="cad-d">%s</desc><defs><marker id="cad-p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" '
                  'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="%s"/></marker></defs>'
                  '<rect width="440" height="760" rx="14" fill="#0a1b3d"/>%s</svg>\n' % (DESC, FL, "".join(corps)), encoding="utf-8")
print("écrit :", SORTIE.name)
