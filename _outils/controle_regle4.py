# -*- coding: utf-8 -*-
"""controle_regle4.py — les deux blocs qui closent une séquence.

LA RÈGLE
--------
Règle d'or n°4 §4, énoncée par Pascal le 24/07/2026 : le bloc « 🧠 Prêt·e à
t'entraîner ? » et le bloc « 🎁 Bonus (facultatif — hors parcours obligatoire) »
**closent la séquence : après le bilan, avant le pied de page**. Un seul bouton
QCM dans toute la page.

Pascal l'a redemandée le 31/08/2026 : « la partie bonus et les QCM à la dernière
page ou à la dernière étape ». Ce fichier mesure ce qu'il demande.

CINQ FOIS FAUX AVANT D'ÊTRE JUSTE
---------------------------------
Ce contrôle a accusé **cinq fois** des pages conformes avant de dire vrai, et
chaque garde-fou ci-dessous vient d'une de ces erreurs. Aucune des cinq n'était
un défaut du dépôt : toutes étaient un défaut de la mesure (règle d'or n°270 —
un test qui échoue accuse d'abord la page ; commence par vérifier qu'il sait la
lire).

1. **L'apostrophe.** Il cherchait « t'entraîner » avec l'apostrophe droite ;
   `5e_C1.3` écrit la sienne avec l'apostrophe typographique. Les deux graphies
   sont désormais acceptées.
2. **L'emoji partagé.** Il prenait tout 🎁 pour le bloc Bonus. Les TP de
   l'atelier CAO finissent par un *palier récompense* « 🎁 Ton boîtier, dehors
   pour de bon » qui fait partie du parcours, et n'est pas le bloc.
3. **L'aparté du professeur.** `3e_C9.2` porte un `<details class="prof">` dont
   le résumé reprend mot pour mot « 🎁 Bonus (facultatif — hors parcours
   obligatoire) » pour parler d'ArduBlock au professeur. Un bloc annoncé dans un
   `<summary>` n'est pas le bloc de l'élève.
4. **La fenêtre trop courte.** Il ne cherchait la mention « Page N sur M » que
   dans les 20 000 premiers octets. Les quatre stations de `3e_C9.2` la portent
   à l'octet 20 826 : les trois premières étaient accusées d'un manque qui est
   leur définition même. Il lit maintenant la page entière — c'est possible sans
   risque, la mesure ayant montré que chaque page ne la porte qu'une fois, et
   que la barre de navigation écrit « Page 2 », jamais « Page 2 sur 4 ».
5bis. **Trop indulgent, une fois.** Les cinq erreurs ci-dessus accusaient à tort ;
   celle-ci laissait passer. Il ne comptait que les liens QCM portant `class="btn"`,
   et les quatre TP de l'atelier CAO en portaient un **second**, en texte courant,
   au premier quart de la page. C'est le navigateur qui l'a vu, pas ce fichier. Un
   lien vers un QCM avant la région finale est désormais un écart, quelle que soit
   son apparence — c'est la demande de Pascal, mot pour mot : « à la dernière page
   ou à la dernière étape ». Deux liens **tous deux** dans la région finale ne le
   sont pas : `4e_C2.1` et `4e_C4.1` les portent à 69 % et 73 %, et cela va.
5. **La balise au milieu du titre.** `3e_C1.1` écrit
   `🎁 Bonus <span style="…">(facultatif — …)</span>` : le mot et sa parenthèse
   sont séparés par une balise. Le motif traverse désormais les balises et les
   espaces insécables — et rien d'autre.
6. **Le paramètre après `.html`** (audit du 15/11/2026, #721). Les 18 ateliers
   des représentations (engendrés par `build.py`) portent bien leur bouton
   unique, mais avec le code du niveau en paramètre :
   `href="qcm_fast.html?codes=3e_C7.2"`. Le motif exigeait que l'adresse se
   termine par `.html"` : il ne voyait aucun bouton, et accusait 18 pages
   conformes. Il accepte désormais `?…` ou `#…` après `.html`.

CE QU'IL ÉCARTE, ET POURQUOI
----------------------------
**Les pages-pointeurs** (moins de 6 Ko) : `3e_C7.2/tp_3e_boitier_etanche.html`
et ses semblables renvoient vers le TP réel de l'atelier. Ce sont des panneaux
indicateurs, pas des séquences.

**Les étapes d'une séquence en plusieurs pages** : une page qui déclare
elle-même « Page 2 sur 4 » est une étape. Lui poser le bloc QCM mettrait
l'entraînement avant la fin — exactement ce que Pascal reprochait le 30/08 :
« le QCM est proposé presque sur toutes les pages, alors que toutes les
compétences ne sont pas atteintes ».

**Les panneaux vers un atelier** (15/11/2026, carte blanche de Pascal) : une
page `atelier_*.html` rangée dans le dossier d'un code, hors des ateliers, qui
mène par son bouton à l'atelier des représentations (`atelier_4e_besoin-…html`).
Ce n'est pas une séquence : c'est le panneau qui y conduit. Celui de `5e_C3.3`
fait 4 Ko et passe pour page-pointeur ; ceux de `4e_C1.3`, `3e_C3.1` et
`4e_C3.1` pèsent 80 Ko parce qu'ils portent un rappel incrusté (« 🧠 Avant
l'atelier »), et étaient accusés de ne pas clore. La clôture (« Prêt·e », Bonus,
le bouton QCM) est dans l'atelier, que ce contrôle juge, lui. Garde-fous : la
cible doit exister, et une page qui porte une activité (`class="activite"`)
reste jugée.

**Les panneaux vers un TP** (24/12/2026) : la page `tp_*.html` rangée dans le
dossier d'un code, dont le bouton mène au TP du même nom dans `atelier-cao/`.
Celle de `5e_C7.2` a passé les 6 Ko en gagnant une phrase, et se voyait
reprocher de ne pas clore ; le TP qu'elle ouvre close, lui, et il est jugé.
Même garde-fou : la cible doit exister, sous le même nom.

**Les exceptions nommées**, listées dans TOLEREES avec leur raison.

Usage :
    python3 _outils/controle_regle4.py           # rapport complet
    python3 _outils/controle_regle4.py --muet    # seulement les écarts
Sortie : 0 si toute séquence close par les deux blocs, 1 sinon.
"""

import glob
import os
import re
import sys

DEPOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ECARTES = ("_archive-anciennes-versions",)

#: en dessous, une page qui renvoie ailleurs plutôt qu'une séquence
POINTEUR = 6000

#: la « région finale » d'une page, en pourcentage de sa longueur. Ce n'est pas
#: une mesure fine — c'est un seuil grossier qui sépare « au début, avant d'avoir
#: rien fait » de « à la fin, une fois le parcours accompli ».
FIN = 55

#: Les scripts et les feuilles de style ne se lisent pas : la longueur se mesure
#: sans eux (22/11/2026, audit #867). Les trois ateliers de planification ont reçu
#: le 19/11 le script des onglets au clavier, posé APRÈS leur contenu ; leur bouton
#: QCM, toujours dernier bloc de la page, est passé de 60 % à 53 % des octets et le
#: contrôle les a crus « pas à la fin ». La page n'avait pas bougé pour l'élève.
CODE_NON_LU = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.S | re.I)

#: une page qui déclare elle-même n'être qu'une étape d'une séquence plus longue.
#: On lit la page entière : les quatre stations de `3e_C9.2` portent la mention à
#: l'octet 20 826, et une fenêtre plus courte les accusait toutes les trois.
ETAPE = re.compile(r"Page\s+(\d+)\s+sur\s+(\d+)", re.I)

#: Le TP « algorigrammes de domotique » de 4e_C6.2 y est entré puis sorti le même jour (22/11/2026) : deux
#: sessions ont traité le même écart de l'audit #867, l'une en le tolérant, l'autre en donnant au TP ses deux
#: blocs (PR #881). Le TP les porte : il est jugé comme les autres, et il passe.
TOLEREES = {
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-"
    "une-ou-des/atelier-cao/tp_modele_demonstration.html":
        "modèle de TP destiné à l'enseignant (« Modèle de TP de prise en main ») : "
        "il montre la forme d'un TP, il n'en est pas un, et aucun QCM ne lui correspond.",
    # 18/12/2026 (audit hebdomadaire, carte blanche) : depuis qu'elle porte le mode mission (#1214), la planche est
    # lue comme une page élève close ; c'est un document compagnon de 5e_C4.1, pas une séquence.
    "theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/"
    "atelier_coupes_composants.html":
        "planche d'observation des composants en coupe (DEL, résistance, photorésistance, carte), document "
        "compagnon de la séquence du lampadaire : la séquence close par « Prêt·e » et « Bonus », pas la planche.",
}

#: les DEUX apostrophes, droite et typographique
PRET = re.compile(r"Pr[êe]t(?:·|&middot;|&#183;)?e?\s*(?:&nbsp;|\s)*[àa]\s*t['’]entra", re.I)
#: « Bonus (facultatif » — le titre peut porter une balise entre les deux mots :
#: `3e_C1.1` met sa parenthèse dans un <span>. On traverse balises et espaces,
#: et rien d'autre : un « Bonus » suivi trois paragraphes plus loin d'un
#: « (facultatif » ne serait pas ce titre.
BONUS = re.compile(r"Bonus(?:\s|&nbsp;|<[^>]{0,120}>)*\(facultatif", re.I)
#: `?codes=…` ou `#ancre` après `.html` : c'est toujours le lien vers le QCM (erreur n°6).
LIEN_QCM = re.compile(r'<a\b[^>]*href="[^"]*qcm[^"]*\.html(?:[?#][^"]*)?"[^>]*>', re.I)
NAV = re.compile(r"<nav\b[^>]*>.*?</nav>", re.I | re.S)
#: le bouton d'un panneau vers l'atelier des représentations qu'il annonce
VERS_ATELIER = re.compile(r'<a\b(?=[^>]*\bclass="[^"]*\bbtn\b)[^>]*\bhref="([^"#?]*ateliers-representations/'
                          r'[^"#?]*/atelier_[^"#?/]*\.html)', re.I)
#: le bouton d'un panneau vers le TP du même nom, dans l'atelier de CAO
VERS_TP = re.compile(r'<a\b(?=[^>]*\bclass="[^"]*\bbtn\b)[^>]*\bhref="([^"#?]*atelier-cao/(tp_[^"#?/]*\.html))', re.I)
ACTIVITE = re.compile(r'class="[^"]*\bactivite\b', re.I)
BOUTON = re.compile(r'class="[^"]*\b(btn|button)\b', re.I)


def pages(racine):
    motifs = ("**/sequence*.html", "**/tp_*.html", "**/atelier_*.html")
    vus = set()
    for m in motifs:
        for f in glob.glob(os.path.join(racine, m), recursive=True):
            if any(e in f for e in ECARTES):
                continue
            vus.add(f)
    return sorted(vus)


def bloc_bonus_de_leleve(texte):
    """Le bloc Bonus de la règle n°4 — pas un aparté annoncé dans un <summary>."""
    for m in BONUS.finditer(texte):
        avant = texte.rfind("<", 0, m.start())
        balise = texte[avant:avant + 9].lower() if avant >= 0 else ""
        if balise.startswith("<summary"):
            continue
        return True
    return False


def juger(chemin):
    """(conforme, famille, détail) — `conforme` vaut None si la page est écartée."""
    texte = open(chemin, encoding="utf-8", errors="replace").read()
    rel = os.path.relpath(chemin, DEPOT).replace(os.sep, "/")
    if rel in TOLEREES:
        return None, "tolérée par déclaration", TOLEREES[rel]
    # La taille se mesure SANS les feuilles de style ni les scripts : la vague des infobulles de sigles (n°44,
    # 22/11/2026) a posé une feuille commune sur toutes les pages, et quatre pages-pointeurs ont franchi les 6 000
    # octets sans rien gagner à lire — elles passaient pour des séquences sans Bonus ni QCM.
    utile = len(re.sub(r"<(style|script)\b.*?</\1\s*>", "", texte, flags=re.S | re.I).encode("utf-8"))
    if utile < POINTEUR:
        return None, "page-pointeur", ("%d octets hors style et script : elle renvoie vers la ressource réelle"
                                       % utile)
    if (os.path.basename(rel).startswith("atelier_") and "ateliers-representations/" not in rel
            and not ACTIVITE.search(texte)):
        m = VERS_ATELIER.search(texte)
        if m and os.path.isfile(os.path.normpath(os.path.join(os.path.dirname(chemin), m.group(1)))):
            return None, "panneau vers un atelier", ("il mène à %s, qui close sur les deux blocs"
                                                     % os.path.basename(m.group(1)))
    if os.path.basename(rel).startswith("tp_") and "atelier-cao/" not in rel and not ACTIVITE.search(texte):
        m = VERS_TP.search(texte)
        if m and m.group(2) == os.path.basename(rel) \
                and os.path.isfile(os.path.normpath(os.path.join(os.path.dirname(chemin), m.group(1)))):
            return None, "panneau vers un TP", "il mène au TP du même nom, qui close sur les deux blocs"
    e = ETAPE.search(re.sub(r"<[^>]+>", " ", texte))
    if e and e.group(1) != e.group(2):
        return None, "étape d'une séquence en plusieurs pages", ("elle se déclare « page %s sur "
                                                                 "%s »" % e.groups())
    lu = CODE_NON_LU.sub("", texte)   # ce que l'élève a sous les yeux, sans scripts ni styles
    navs = [(m.start(), m.end()) for m in NAV.finditer(lu)]
    liens = [m for m in LIEN_QCM.finditer(lu)
             if not any(a <= m.start() < b for a, b in navs)]
    boutons = [m for m in liens if BOUTON.search(m.group(0))]
    pos = [round(100 * m.start() / len(lu)) for m in boutons]
    tot = [round(100 * m.start() / len(lu)) for m in liens]
    manques = []
    if not PRET.search(texte):
        manques.append("pas de bloc « Prêt·e à t'entraîner »")
    if not bloc_bonus_de_leleve(texte):
        manques.append("pas de bloc « Bonus » pour l'élève")
    if len(boutons) == 0:
        manques.append("aucun bouton QCM hors de la barre de navigation")
    elif len(boutons) > 1:
        manques.append("%d boutons QCM au lieu d'un seul" % len(boutons))
    elif pos[0] < FIN:
        manques.append("le bouton QCM est à %d %% de la page, pas à la fin" % pos[0])
    tot_avant = [p for p in tot if p < FIN]
    if tot_avant:
        manques.append("%d lien(s) vers un QCM avant la région finale (à %s %% de la page)"
                       % (len(tot_avant), ", ".join(str(p) for p in tot_avant)))
    return (not manques), "", " · ".join(manques)


def main(muet=False):
    conformes, ecartees, ecarts = 0, [], []
    for f in pages(DEPOT):
        verdict, famille, detail = juger(f)
        rel = os.path.relpath(f, DEPOT)
        if verdict is None:
            ecartees.append((rel, famille, detail))
        elif verdict:
            conformes += 1
        else:
            ecarts.append((rel, detail))
    if not muet:
        print("%d page(s) jugées · %d conformes · %d écart(s) · %d écartée(s), chacune pour une "
              "raison écrite" % (conformes + len(ecarts), conformes, len(ecarts), len(ecartees)))
        raisons = {}
        for _, famille, _d in ecartees:
            raisons[famille] = raisons.get(famille, 0) + 1
        for r, n in sorted(raisons.items(), key=lambda x: -x[1]):
            print("     %2d × %s" % (n, r))
        print("     NON LU : ce que le bloc CONTIENT — qu'un défi bonus soit ouvert et sans\n"
              "     vérificateur se lit, se juge, et ne se mesure pas.")
    if ecarts:
        print("\n⛔ %d page(s) ne closent pas sur les deux blocs (règle n°4 §4) :" % len(ecarts))
        for rel, d in ecarts:
            print("  %s\n     %s" % (rel, d))
        return 1
    print("\n✅ toute séquence close par « Prêt·e à t'entraîner » puis « Bonus », un seul bouton QCM")
    return 0


if __name__ == "__main__":
    sys.exit(main("--muet" in sys.argv))

