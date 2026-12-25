#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Engendre les QUATRE pages de la séquence à partir de la page tout-en-un.

    python3 generer_les_quatre_pages.py        (depuis ce dossier)

Règle d'or n°116 : une séquence trop dense se découpe en pages reliées, SANS RIEN
PERDRE. Ce script est ce qui garantit le « sans rien perdre » : les quatre pages
ne sont pas maintenues à la main, elles sont ENGENDRÉES depuis un seul fichier
source, `sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html`.

Conséquence pratique, à ne jamais oublier : **on ne modifie jamais les quatre
pages directement.** On modifie la page tout-en-un, puis on relance ce script.
Toute retouche faite dans une page découpée sera écrasée à la prochaine
exécution — et, pire, aura divergé silencieusement en attendant.

Séances de 55 min (décision de Pascal du 24/10/2026) : la page tout-en-un compte
HUIT séances (onglets s1 à s8). Les quatre pages gardent leurs noms de fichier —
aucun lien du dépôt ne casse — et deviennent une page par GRANDE ÉTAPE, chacune
portant deux séances de 55 min, annoncées en tête de page et séparées par un
en-tête « Séance N » et un bouton qui mène à la séance suivante (règle n°101) :

    page 1 · besoin et algorithme       séances 1 et 2  (activités 1, 2)
    page 2 · programmer par paliers     séances 3 et 4  (activité 3, en deux parties)
    page 3 · l'humain dans la boucle    séances 5 et 6  (activités 4, 5)
    page 4 · protocole et recette       séances 7 et 8  (activités 6, 7, clôture)

Le découpage est vérifié par la suite `tests_3e_C9.2-C8.3.mjs` : union des champs
identique à la page source, et persistance croisée dans les deux sens.

Réparé le 24/10/2026 (le script ne tournait plus sur la source) : le Bonus est
passé AVANT le bilan (règle n°301) et la clôture comme l'échauffement
Vittascience vivent DANS leur panneau de séance — on prend donc les panneaux
entiers, sans recoller ces blocs une seconde fois ; la situation s'arrête avant
le banc d'essai, qui n'est pas sur la page 1.

Règle d'or n°311 (31/10/2026, vague du thème 3) : dans la page tout-en-un, la barre
d'outils remonte sous la mission et l'ouverture se replie, à partir de la séance 2,
dans le volet `<details class="rappel-ouverture">` (fermé par la ligne marquée
`<!-- /rappel-ouverture -->`) ; la progression vient après le volet. Les quatre pages
restent hors de la règle (pas d'onglets) : on y recolle les MÊMES blocs qu'avant. La barre
d'outils se reconstitue donc ligne à ligne (la note du mode essentiel est dans le volet),
la situation s'arrête avant la fermeture du volet, et tout ce qui est propre au volet (sa
feuille de style, posée hors de la première `<style>`, et son script, posé DANS le bloc
« Onglets séances » que `corriger_script` remplace) n'atteint pas les quatre pages :
relancé, le script les redonne à l'octet près.

Règle n°311, D6 obligatoire (04/11/2026) : `controle_squelette` refuse une séquence sans onglets, sauf si elle le
déclare. Chaque page porte donc `<meta name="sequence-sans-onglets" content="…">`, qui dit qu'elle est engendrée
depuis la page tout-en-un.
"""
import io, re, sys, json, pathlib

LOT = pathlib.Path(next((a for a in sys.argv[1:] if not a.startswith("--")), "."))
REFUSEES = []

# La fiche papier (impression en fiche d'élève, décision de Pascal du 25/10/2026) se pose par SA source unique,
# `_outils/impression_papier/poser.py` : une page engendrée la reçoit à jour, exactement comme la pose à la main.
import importlib.util
_racine = next((d for d in pathlib.Path(__file__).resolve().parents if (d / "_outils" / "impression_papier" / "poser.py").is_file()), None)
if _racine is None:
    raise SystemExit("_outils/impression_papier/poser.py introuvable au-dessus de ce script : la fiche papier ne peut pas être posée")
_spec = importlib.util.spec_from_file_location("poser_papier", _racine / "_outils" / "impression_papier" / "poser.py")
FICHE_PAPIER = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(FICHE_PAPIER)
# Le mode mission (« un exercice à la fois », décision de Pascal du 11/11/2026 : « le mode mission doit être partout »)
# se pose de la même façon, par SA source unique, `_outils/mode_mission/poser.py`. Dans une page sans onglets, il ne
# montre qu'une séance à la fois (`.seance-bloc`) et mène de l'une à l'autre.
_spec_m = importlib.util.spec_from_file_location("poser_mission", _racine / "_outils" / "mode_mission" / "poser.py")
MODE_MISSION = importlib.util.module_from_spec(_spec_m)
_spec_m.loader.exec_module(MODE_MISSION)
import importlib.util as _iu_lis  # la lisibilité à l'écran, source unique `_outils/lisibilite_ecran/` : posée ici,
_spec_lis = _iu_lis.spec_from_file_location("poser_lisibilite", next(d / "_outils" / "lisibilite_ecran" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "lisibilite_ecran" / "poser.py").is_file()))
LISIBILITE = _iu_lis.module_from_spec(_spec_lis); _spec_lis.loader.exec_module(LISIBILITE)  # une régénération ne l'efface pas (n°283)
# la voix des consignes (n°379, #1373 du 20/12/2026), source unique `_outils/voix_consignes/` : posée ici, après tout le
# reste, pour qu'une régénération ne retire pas les boutons 🔊 ni le lecteur (audit du 20/12/2026 : 28 fichiers de dérive)
_spec_voix = _iu_lis.spec_from_file_location("poser_voix", _racine / "_outils" / "voix_consignes" / "poser.py")
VOIX = _iu_lis.module_from_spec(_spec_voix); _spec_voix.loader.exec_module(VOIX)
# l'épinglé du contexte (n°375, 28/11/2026), source unique `_outils/epingle_contexte/` : posé en dernier, comme sur les
# pages écrites à la main ; une régénération ne l'efface pas (n°283)
_spec_ep = _iu_lis.spec_from_file_location("poser_epingle", _racine / "_outils" / "epingle_contexte" / "poser.py")
EPINGLE = _iu_lis.module_from_spec(_spec_ep); _spec_ep.loader.exec_module(EPINGLE)
# la bulle des compétences (n°388, 11/12/2026), source unique `_outils/infobulle_competences/` : posée ici, une
# régénération ne l'efface pas (n°283) — le </head> n'est écrit qu'à la fin : le poseur la place avant <body>
_spec_ib = _iu_lis.spec_from_file_location("poser_infobulle", _racine / "_outils" / "infobulle_competences" / "poser.py")
INFOBULLE = _iu_lis.module_from_spec(_spec_ib); _spec_ib.loader.exec_module(INFOBULLE)
# Les sigles (n°44, décision de Pascal du 22/11/2026) : chaque page s'explique elle-même, QCM en clair, les autres en
# infobulle ; posé ici, une régénération ne l'efface pas (n°283)
sys.path.append(str(_racine / "_outils"))
from expliquer_sigles import infobuller  # noqa: E402
import couches_posees  # noqa: E402
# Poser la réserve autonome uniquement sur la page qui contient un exercice éligible.
_generation_representations = _racine / "theme-1-objets-systemes-usages-interactions" / "ateliers-representations" / "_generation"
_spec_reserve = importlib.util.spec_from_file_location("reserve_choix", _generation_representations / "reserve_choix.py")
RESERVE = importlib.util.module_from_spec(_spec_reserve)
_spec_reserve.loader.exec_module(RESERVE)
# Le retour numérique est purement local et doit suivre le champ dans la page engendrée.
_spec_num = importlib.util.spec_from_file_location("verification_numerique", _racine / "_outils" / "verification_numerique" / "poser.py")
NOMBRE = importlib.util.module_from_spec(_spec_num)
_spec_num.loader.exec_module(NOMBRE)

# la feuille des démonstrations (n°394) et le bloc des mots en relief (n°398) : la page entière les porte loin de sa première
# feuille de style, et la découpe ne les prenait pas ; posés ici par leur source unique (24/12/2026)
_spec_dm = importlib.util.spec_from_file_location("poser_demonstration", _racine / "_outils" / "demonstration" / "poser.py")
DEMONSTRATION = importlib.util.module_from_spec(_spec_dm); _spec_dm.loader.exec_module(DEMONSTRATION)
_spec_rl = importlib.util.spec_from_file_location("poser_relief", _racine / "_outils" / "relief" / "poser_relief.py")
RELIEF = importlib.util.module_from_spec(_spec_rl); _spec_rl.loader.exec_module(RELIEF)


def poser_relief(page):
    """Le bloc des mots en relief, avant <body> : les quatre pages ne reçoivent leur </head> qu'à la fin."""
    if not RELIEF.PORTE_UN_RELIEF.search(RELIEF.HORS_TEXTE.sub("", page)):
        return page
    return page.replace("<body>", RELIEF.fabriquer_bloc(*RELIEF.trouver_sources()) + "<body>", 1)


SRC = LOT / "sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html"
L = io.open(SRC, encoding="utf-8").read().split("\n")


# Règle d'or n°364 (22/11/2026) — ce qui défile est caché : la feuille avait été posée à la main sur la page 3 (la seule
# des quatre qui porte des listings) ; une régénération l'effaçait (audit du 22/11/2026, dérive des générateurs).
N364 = ("<style>\n/* Ce qui défile est caché (règle d'or n°364, 22/11/2026) : sur un téléphone, un listing à lire revient à la ligne\n"
        "   au lieu de défiler. Aucun caractère n'est changé : le code copié reste le même. Le calque coloré d'un éditeur\n"
        "   (aria-hidden, .editeur-py-couleurs) défile avec sa zone de saisie : il garde ses lignes. */\n"
        "@media (max-width:600px){pre:not([aria-hidden=\"true\"]):not(.editeur-py-couleurs){white-space:pre-wrap;overflow-wrap:anywhere}}\n"
        "</style>\n")


def poser_n364(page):
    if "<pre" not in page or "règle d'or n°364" in page:
        return page
    i = page.find("<style>\n  :root{")
    if i < 0:
        i = page.find("</head>")
    return page[:i] + N364 + page[i:]

def seg(a, b):                      # lignes 1-indexées, inclusives
    return "\n".join(L[a-1:b])

def ligne(marque, depuis=0):
    """Numéro (1-indexé) de la première ligne contenant `marque`."""
    for i in range(depuis, len(L)):
        if marque in L[i]:
            return i + 1
    raise SystemExit("repère introuvable : " + marque)

def ferme(depuis, balise):
    """Première ligne qui est EXACTEMENT la balise fermante, sans indentation.
    Comparer après strip() attraperait la première fermeture imbriquée et
    tronquerait le bloc en silence."""
    for i in range(depuis, len(L)):
        if L[i] == balise:      # colonne 0 : on ignore les balises imbriquées
            return i + 1
    raise SystemExit("fermeture introuvable : " + balise)

# Les bornes se cherchent par repères, jamais par numéros figés : la source
# est éditée sans cesse (seuils, figures, corrections) et des numéros en dur
# se décalent en silence.
NB_SEANCES = 8
_style1   = ligne("</style>")
_navcss   = ligne('<style id="navharm-css">')
_rappel   = ligne('<section class="card rappel-spiralaire"')
# n°337 (17/11/2026) : la carte « 🎯 Avant de commencer : trois choses à lire » ouvre la séquence. Elle est posée dans
# la page tout-en-un par `_outils/trois_lignes.py` ; ce script la recopie en tête de la page 1, et seulement là.
_trois    = next((i + 1 for i, l in enumerate(L) if l.startswith('<section class="card trois-lignes"')), None)
_billet   = ligne('aria-labelledby="billet-titre"')
_badges   = ligne('<div class="badges">')
_identite = ligne('<div class="identite"')
_toolbar  = ligne('<div class="toolbar">')
_progress = ligne('<div class="progress-wrap">')
_situ     = ligne("<h2>📖 Situation déclenchante</h2>") - 1
_tabs     = ligne('<div class="seance-tabs"')
_taches   = ligne('id="tachesBandeau"')
_banc     = ligne('id="bancCard"')
_s        = {n: ligne(f'id="s{n}" role="tabpanel"') for n in range(1, NB_SEANCES + 1)}
_footer   = ligne("<footer>")
_script   = ligne("<script>", _footer)
_loupe    = ligne("loupe-images-v2") - 1
# n°311 : les lignes de la barre d'outils, et la fin du volet « Rappel » (la situation s'arrête juste avant)
_pnote    = ligne('id="parcoursNote"', _toolbar)
_savednote = ligne('id="savedNote"', _toolbar)
_essentiel = ligne('Le <b>mode essentiel</b> masque')
_volet_fin = next((i + 1 for i, l in enumerate(L) if "<!-- /rappel-ouverture -->" in l), None)

assert _situ < _banc < _tabs, "la situation, le banc puis les onglets : l'ordre de la source a changé"
assert _volet_fin is None or _situ < _volet_fin < _banc, "le volet « Rappel » doit se fermer après la situation, avant le banc"

HEAD        = seg(1, _style1)
NAVCSS      = seg(_navcss, ferme(_navcss, "</style>"))
NAV         = seg(ligne('<nav id="navharm"'), ligne('<nav id="navharm"'))   # la barre tient sur une ligne
# « Aller au contenu » : le premier lien du corps de la page, avant la barre (_outils/controle_tactile.py, 06/11/2026)
SAUT        = seg(ligne('class="skip-link"'), ligne('class="skip-link"'))
# Le titre est la ligne qui COMMENCE par <h1> : depuis le 20/12/2026 (#1373), `mission.js` porte un commentaire qui
# contient « <h1> » avant le vrai titre, et `ligne("<h1>")` prenait ce bout de commentaire pour le titre (audit du 20/12).
_h1         = next(i + 1 for i, l in enumerate(L) if l.startswith("<h1>"))
H1          = seg(_h1, _h1)
RAPPEL      = seg(_rappel, ferme(_rappel, "</section>"))
TROIS       = [seg(_trois, ferme(_trois, "</section>"))] if _trois else []
BILLET      = seg(_billet - 1, ferme(_billet, "</section>"))
BADGES      = seg(_badges, ferme(_badges, "</div>"))
IDENTITE    = seg(_identite, ferme(_identite, "</div>"))
# la barre d'outils des quatre pages : barre, sélecteur de parcours, ses deux notes et celle du mode essentiel
# (dans la source, cette dernière est repliée dans le volet n°311 : on la reprend à sa place)
TOOLBAR     = "\n".join([seg(_toolbar, _pnote), seg(_essentiel, _essentiel), seg(_savednote, _savednote)])
PROGRESS    = seg(_progress, ferme(_progress, "</div>"))
SITUATION   = seg(_situ, (_volet_fin or _banc) - 1)   # le banc a sa place à part (pages 2 à 4) ; le volet n°311 se ferme avant
TACHES      = seg(_taches, _taches)
BANC        = seg(_banc, ferme(_banc, "</section>"))
# Le panneau entier : l'échauffement Vittascience est dans s3, la clôture
# (synthèse → Bonus → bilan → QCM) dans s8.
S           = {n: seg(_s[n] + 1, ferme(_s[n], "</div>") - 1) for n in _s}
FOOTER      = seg(_footer, ferme(_footer, "</footer>"))
SCRIPT      = seg(_script, ferme(_script, "</script>"))
LOUPE       = seg(_loupe, len(L))

# Le nom de chaque séance, tel que la source l'écrit sur son bouton « séance
# suivante » (règle n°101) : une seule écriture, aucune divergence possible.
NOM_SEANCE = {}
for n in range(2, NB_SEANCES + 1):
    m = re.search(rf'<button class="btn vers-seance" data-vers="s{n}">(.*?)</button>', S[n - 1])
    if not m:
        raise SystemExit(f"bouton vers la séance {n} introuvable dans le panneau s{n-1}")
    NOM_SEANCE[n] = m.group(1)

# ─────────────────────────── les quatre pages ───────────────────────────
PAGES = [
    dict(n=1, fichier="sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html",
         titre="Besoin et algorithme", seances=(1, 2),
         but="Comprendre ce que la mairie demande, et écrire l'algorithme AVANT de programmer.",
         avant=TROIS + [RAPPEL, BILLET, SITUATION, "TABS", TACHES],
         ici=('tu élabores l’algorithme des quatre niveaux d’alerte à partir du courrier de la mairie, puis tu le lis sous forme d’algorigramme normalisé.',
              'tu choisis ta façon de vivre la séquence — Vittascience en ligne avec son simulateur, ou le montage Arduino du labo — selon le matériel dont tu disposes.')),
    dict(n=2, fichier="sequence_3e_C9.2-C8.3_station_2_programmer.html",
         titre="Programmer par paliers", seances=(3, 4),
         but="Traduire l'algorithme en blocs sur Vittascience, palier par palier.",
         avant=["TABS", TACHES, BANC],
         ici=('tu programmes la station en blocs dans Vittascience, palier par palier : lire le vent, décider du niveau, alerter, puis vérifier.',
              'tu ouvres la bonne interface de Vittascience — Arduino, mode blocs —, te connectes au compte de la classe, simules, puis téléverses si tu as la carte.')),
    dict(n=3, fichier="sequence_3e_C9.2-C8.3_station_3_interaction.html",
         titre="L'humain dans la boucle", seances=(5, 6),
         but="Programmer l'acquittement, lire le code généré, diagnostiquer une panne.",
         avant=["TABS", TACHES, BANC],
         ici=('tu programmes l’acquittement de l’alarme — un événement, une mémoire —, puis tu retrouves dans le C++ généré les structures construites en blocs.',
              'tu ouvres le moniteur série pour voir ce que calcule la carte pendant qu’elle tourne, et tu t’en sers pour mettre le programme au point.')),
    dict(n=4, fichier="sequence_3e_C9.2-C8.3_station_4_recette.html",
         titre="Protocole et recette", seances=(7, 8),
         but="Rédiger le protocole de test, l'exécuter, signer le procès-verbal.",
         avant=["TABS", TACHES, BANC],
         ici=('tu rédiges le protocole de test du programme — cas nominaux, cas limites, performance, interaction —, puis tu l’exécutes et prononces la recette.',
              'tu exécutes ta recette au banc d’essai de la page ou dans le simulateur de Vittascience, et tu consignes ce que tu observes.')),
]
assert sorted(s for p in PAGES for s in p["seances"]) == list(range(1, NB_SEANCES + 1)), \
    "chaque séance doit figurer sur une page, et une seule"

def les_seances(p):
    a, b = p["seances"]
    return f"séances {a} et {b}"

def tabs(courante):
    """Les onglets deviennent des liens entre pages, coches ✔ conservées."""
    lignes = ['<nav class="seance-tabs" id="seances" aria-label="Les quatre pages de la séquence">']
    for p in PAGES:
        actif = " active" if p["n"] == courante else ""
        aria = ' aria-current="page"' if p["n"] == courante else ""
        lignes.append(
            f'  <a class="seance-tab{actif}" href="{p["fichier"]}" data-page="{p["n"]}"{aria}>'
            f'Page {p["n"]}<br><small>{p["titre"]} · {les_seances(p)}</small>'
            f'<span class="done" id="done-p{p["n"]}"></span></a>')
    lignes.append("</nav>")
    return "\n".join(lignes)

TOUT_EN_UN = "sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html"

REPLI = (
    '<p class="repli-tout-en-un">📄 Réseau capricieux, ou besoin de tout avoir sous la main ? '
    f'<a href="{TOUT_EN_UN}">La séquence entière en une seule page</a> — '
    'mêmes activités, mêmes réponses enregistrées, aucun chargement entre les séances.</p>')
# n°311 (31/10/2026) : à partir de la page 2, le lien vers l'autre page n'est plus du décor visible, il se replie
REPLI_PLIE = (
    '<details class="repli-tout-en-un repli-volet"><summary>📄 La séquence entière en une seule page</summary>'
    '<p>Réseau capricieux, ou besoin de tout avoir sous la main ? '
    f'<a href="{TOUT_EN_UN}">La séquence entière en une seule page</a> — '
    'mêmes activités, mêmes réponses enregistrées, aucun chargement entre les séances.</p></details>')

BOUTON = re.compile(r'<button class="btn vers-seance" data-vers="s(\d+)">(.*?)</button>')

def boutons_de_seance(bloc, page):
    """Le bouton « séance suivante » de la page tout-en-un bascule un ONGLET.
    Dans une page découpée, il devient un LIEN vers l'en-tête de la séance
    suivante quand celle-ci est sur la même page ; sinon on le retire, car le
    lien de bas de page (« Page N+1 ») mène déjà à la suite — et un bouton
    viserait un onglet qui n'existe pas."""
    out = []
    for l in bloc.split("\n"):
        m = BOUTON.search(l)
        if not m:
            out.append(l)
            continue
        cible = int(m.group(1))
        if cible in page["seances"]:
            out.append(BOUTON.sub(
                lambda mm: f'<a class="btn lien-seance" href="#seance-{mm.group(1)}">{mm.group(2)}</a>', l))
    return "\n".join(out)

def bloc_seance(n, page):
    """Une séance de 55 min dans sa page : un conteneur ancré (#seance-N), son
    contenu, et — si la suivante est sur la même page — le lien qui y mène."""
    return (f'<div class="seance-bloc" id="seance-{n}">\n'
            + boutons_de_seance(S[n], page)
            + "\n</div>")

def suivant(n):
    """Règle d'or n°101 — chaque page mène explicitement à la suivante."""
    if n == len(PAGES):
        return ""
    p = PAGES[n]      # PAGES[n] = page n+1 (liste 0-indexée)
    return (f'\n<p class="page-suivante">'
            f'<a class="btn" href="{p["fichier"]}">Page {p["n"]} → {p["titre"]}, {les_seances(p)} ›</a></p>\n')

CSS_SUP = """
<style id="quatre-pages-css">
/* Découpage en quatre pages (règle d'or n°116), deux séances de 55 min par page */
.seance-tabs a.seance-tab{text-decoration:none;display:block}
.seance-tabs a.seance-tab:focus-visible{outline:3px solid #ffb300;outline-offset:2px}
.repli-tout-en-un{max-width:940px;margin:0 auto 14px;padding:8px 12px;border-left:3px solid var(--sub);
  background:rgba(155,190,252,.06);border-radius:0 8px 8px 0;font-size:.9em;color:var(--sub)}
.repli-tout-en-un a{color:var(--hl)}
details.repli-volet{padding:0}
details.repli-volet>summary{cursor:pointer;min-height:44px;display:flex;align-items:center;padding:8px 12px;color:var(--hl);font-weight:600;list-style:none}
details.repli-volet>summary::before{content:"▸ ";margin-right:6px}
details.repli-volet[open]>summary::before{content:"▾ "}
details.repli-volet>summary:focus-visible{outline:3px solid #ffb300;outline-offset:2px}
details.repli-volet>p{margin:0;padding:0 12px 10px}
@media print{details.repli-volet{display:none}}
.page-suivante{max-width:940px;margin:22px auto 8px;text-align:right}
.page-suivante .btn{text-decoration:none;display:inline-block}
.seance-bloc{scroll-margin-top:56px}
@media print{.page-suivante{display:none}}
</style>
"""

# ───────────────────── corrections du script commun ─────────────────────
def une_fois(js, ancien, nouveau, partout=False):
    """Une correction qui ne trouve plus sa ligne le dit : le 22/12/2026, `simSetVent(v)` est devenue `simSetVent(v, mesureEleve)`
    dans la page entière, le remplacement ne faisait plus rien, et la page 1, sans banc, aurait levé une erreur (24/12/2026)."""
    if js.count(ancien) != 1 and not (partout and ancien in js):
        raise SystemExit("corriger_script : %d fois « %s » dans la page entière, une seule attendue" % (js.count(ancien), ancien[:70]))
    return js.replace(ancien, nouveau)


def corriger_script(js, page):
    # 1) collect() FUSIONNE au lieu de remplacer : sans cela, sauvegarder en
    #    page 2 effacerait les réponses de la page 1 (perte silencieuse).
    ancien = """function collect(){
  const o = {inputs:{}, radios:{}, valid: window.__valid || {}, exp: window.__exp || {}};"""
    nouveau = """function collect(){
  /* Découpage en quatre pages : chaque page ne voit QUE ses propres champs.
     On repart donc de ce qui est déjà stocké et on le complète — sinon la
     sauvegarde d'une page effacerait en silence les réponses des autres. */
  let d = {};
  try{ d = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; }catch(e){ d = {}; }
  const o = {inputs: Object.assign({}, d.inputs||{}),
             radios: Object.assign({}, d.radios||{}),
             valid:  Object.assign({}, d.valid||{},  window.__valid || {}),
             exp:    Object.assign({}, d.exp||{},    window.__exp   || {})};"""
    assert js.count(ancien) == 1, "collect() introuvable"
    js = js.replace(ancien, nouveau)

    # 2) window.__valid doit repartir du stockage, pas d'un objet vide
    js = une_fois(js, 'window.__exp = window.__exp || {};',
                  'window.__exp = window.__exp || {};\nwindow.__valid = window.__valid || {};', partout=True)

    # 3) le billet d'entrée n'existe qu'en page 1
    js = une_fois(js, '$("btnBillet").addEventListener("click", ()=>{',
                  'if($("btnBillet")) $("btnBillet").addEventListener("click", ()=>{')

    # 4) les onglets sont devenus des liens : plus de bascule de panneaux
    ancien_tabs = js[js.index('/* ══════ Onglets séances ══════ */'):js.index("/* ══════ Le banc d'essai de la station ══════")]
    js = js.replace(ancien_tabs, """/* ══════ Onglets = liens entre les quatre pages ══════ */
/* Plus de bascule de panneaux : chaque page est un document autonome. */

""")

    # 5) majTaches : les tâches de la page sont celles de SES deux séances
    a, b = page["seances"]
    titre = json.dumps(f"Séances {a} et {b} — {page['titre']}", ensure_ascii=False)
    ancien_bloc = ('const onglet = document.querySelector(".seance-tab.active");\n'
                   '  const bloc = TACHES[onglet ? onglet.dataset.panel : ""];')
    assert js.count(ancien_bloc) == 1, "majTaches() introuvable"
    js = js.replace(ancien_bloc,
                    f'const bloc = {{titre: {titre}, taches: [].concat(TACHES["s{a}"].taches, TACHES["s{b}"].taches)}};')
    js = re.sub(r'document\.querySelectorAll\("\.seance-tab"\)\.forEach\(t =>\s*\n\s*t\.addEventListener\("click", \(\) ?=> ?setTimeout\(majTaches, 0\)\)\);', '', js)

    # 6) le banc n'est pas sur toutes les pages : ses fonctions et ses
    #    branchements ne touchent le DOM que s'il est là.
    for tete in ("function simSetVent(v, mesureEleve){", "function simTick(){"):
        js = une_fois(js, tete, tete + "\n  if(!$(\"simVent\")) return;   /* page sans banc d'essai */")
    js = re.sub(r'^\$\("(simVent|simVentNum|btnAcquit|btnChrono)"\)\.addEventListener',
                lambda m: 'if($("%s")) $("%s").addEventListener' % (m.group(1), m.group(1)),
                js, flags=re.M)

    # 7) l'hypothèse est saisie en page 1 et rappelée au bilan, en page 4 :
    #    quand le champ est absent, on la relit dans la sauvegarde partagée.
    js = une_fois(js, """function majHyp(){
  const h = $("hyp1").value.trim();""",
                    """function majHyp(){
  /* Le champ vit en page 1, le rappel en page 4 : quand le champ est absent,
     on relit l'hypothèse dans la sauvegarde partagée. */
  let h = "";
  if($("hyp1")){ h = $("hyp1").value.trim(); }
  else { try{ h = ((JSON.parse(localStorage.getItem(KEY)||"{}")||{}).inputs||{}).hyp1 || ""; }catch(e){ h = ""; } h = h.trim(); }
  if(!$("rappelHyp")) return;""")
    js = une_fois(js, '$("hyp1").addEventListener("input", majHyp);',
                  'if($("hyp1")) $("hyp1").addEventListener("input", majHyp);')
    return js

def selecteur_parcours_utile(toolbar, corps_assemble):
    """Règle d'or n°136 — un sélecteur ne vaut que par ce qu'il sélectionne.

    Les pages 3 et 4 ne portent AUCUN bloc `data-parcours` : le sélecteur
    🅰/🅱/🅲 s'y affichait, changeait la classe du body, écrivait sa note — et
    ne masquait rien. Mécanisme complet, branché sur rien, exactement ce que
    la règle n°136 décrit. On le retire donc des pages qui n'ont rien à
    filtrer, en disant à l'élève où son choix a été fait et qu'il est retenu.
    """
    if "data-parcours" in corps_assemble:
        return toolbar
    lignes, dedans, out = toolbar.split("\n"), False, []
    for l in lignes:
        if "choix-parcours-boutons" in l:
            dedans = True
            continue
        if dedans:
            if "</div>" in l:
                dedans = False
            continue
        if 'id="parcoursNote"' in l:
            # id DIFFÉRENT de « parcoursNote » : le script commun réécrit cette
            # note à chaque affichage (« Parcours affiché : … »). Lui laisser le
            # même identifiant, c'est voir notre phrase remplacée au chargement —
            # trouvé par le test, pas par la relecture.
            out.append('<p class="saved-note" id="parcoursRappel" role="status" style="text-align:center">'
                       'Ton parcours 🅰/🅱/🅲 se choisit en <b>page 1</b> : il est retenu pour toute la '
                       'séquence. Cette page-ci ne contient aucun bloc propre à un parcours.</p>')
            continue
        out.append(l)
    return "\n".join(out)


def badges_de(page):
    """Les badges de la source, avec les deux « Ici : » du badge CRCN propres à la page (règle n°314) : la source
    décrit toute la séquence, chaque page ne montre que ce que l'élève y fait."""
    m = re.search(r'<span class="badge crcn" title="([^"]*)"', BADGES)
    if not m:
        raise SystemExit("badge CRCN introuvable dans les badges de la source")
    titre = m.group(1)
    morceaux = re.split(r"(?<=Ici : )(.*?)(?=&#10;|$)", titre)
    if len(morceaux) != 5:
        raise SystemExit("le badge CRCN de la source doit avoir deux « Ici : » (CRCN 3.4 et CRCN 5.2)")
    morceaux[1], morceaux[3] = page["ici"]
    return BADGES.replace(titre, "".join(morceaux), 1)


# ─────────────────────────────── écriture ───────────────────────────────
for p in PAGES:
    corps = [tabs(p["n"]) if bloc == "TABS" else bloc for bloc in p["avant"]]
    corps += [bloc_seance(n, p) for n in p["seances"]]
    corps_assemble = "\n".join(corps)
    toolbar = selecteur_parcours_utile(TOOLBAR, corps_assemble)
    js = corriger_script(SCRIPT, p)
    h1 = H1.replace("</h1>", f" — {p['titre']}</h1>")
    a, b = p["seances"]
    sous = (f'<p class="subtitle">🎯 Page {p["n"]} sur {len(PAGES)} · {les_seances(p)} '
            f'(2 séances de 55 min) — {p["but"]}</p>')
    # Règle n°311, D6 obligatoire (04/11/2026) : une page sans onglets le déclare, et dit pourquoi.
    sans_onglets = (f'<meta name="sequence-sans-onglets" content="page {p["n"]} sur {len(PAGES)} de la station, engendrée '
                    f'depuis la page tout-en-un, qui a ses onglets de séance et son volet « Rappel »">')
    if HEAD.count('<meta charset="UTF-8">') != 1:
        raise SystemExit("HEAD : la ligne <meta charset=\"UTF-8\"> est introuvable ou en double")
    page = "\n".join([
        HEAD.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n' + sans_onglets, 1), "<body>", SAUT, NAVCSS, CSS_SUP, NAV,
        # le contenu principal, comme dans la page tout-en-un (audit du jardin, 19/11/2026 : `<main>` posé sur 49 pages).
        # Les quatre pages l'avaient reçu à la main ; le générateur l'ignorait, et une régénération le retirait (20/11/2026).
        '<main id="principal">', h1, sous, REPLI if p["n"] == 1 else REPLI_PLIE,
        badges_de(p), IDENTITE, toolbar, PROGRESS,
        corps_assemble,
        suivant(p["n"]),
        "</main>", FOOTER, js, LOUPE,
    ])
    page = FICHE_PAPIER.poser(page)     # la fiche papier, source unique (_outils/impression_papier/)
    if 'data-reserve-rappel-station' not in page:
        page = re.sub(r"  // ancre-rappel : début\n.*?  // ancre-rappel : fin\n", "", page, flags=re.S)
    else:
        # Le gabarit court n’a pas d’onglets. Ouvrir la séance de l’ancre avant l’initialisation
        # de Mission, qui sélectionne ensuite l’écran précis sans modifier les réponses.
        amorce = """<script>
document.addEventListener("DOMContentLoaded", () => {
  if (location.hash !== "#rappel-algorigramme") return;
  const rappel = document.getElementById("rappel-algorigramme");
  const seance = rappel.closest(".seance-bloc");
  if (seance) seance.classList.add("ms-ici");
});
</script>
"""
        page = page.replace("<body>", amorce + "<body>", 1)
    page = MODE_MISSION.poser(page)     # le mode mission, source unique (_outils/mode_mission/)
    page = LISIBILITE.poser_page(page, LOT / p["fichier"])   # la lisibilité à l'écran, en dernier (n°283)
    page = poser_n364(page)         # n°364, ce qui défile est caché (22/11/2026)
    page = infobuller(page)         # n°44, chaque sigle s'explique (22/11/2026)
    page = EPINGLE.poser(page)      # n°375, le contexte épinglé pendant les questions (28/11/2026)
    page = INFOBULLE.poser(page)    # n°388, chaque étiquette de compétence ouvre sa bulle (11/12/2026)
    page, _ = VOIX.poser(page, str(LOT / p["fichier"]))   # n°379, chaque consigne s'écoute (20/12/2026)
    page = RESERVE.poser(page)
    page = NOMBRE.poser(page)
    if 'class="demo' in page or 'class="methode"' in page:
        page = DEMONSTRATION.poser_style(page)   # n°394, les réponses et les méthodes ont leur feuille (24/12/2026)
    page = poser_relief(page)                    # n°398, les mots en relief ouvrent leur définition (24/12/2026)
    # la balise est facultative pour un navigateur ; sans elle, un outil qui lit la page la croit toute en en-tête
    # (`controle_relief.py` y comptait 0 mot, 24/12/2026)
    page = page.replace("<body>", "</head>\n<body>", 1)
    # une page retouchée depuis (voix, reliefs, démonstrations) n'est pas réécrite en silence (24/12/2026)
    if couches_posees.refuser(LOT / p["fichier"], page, forcer="--perdre-les-couches" in sys.argv):
        REFUSEES.append(p["fichier"])
        continue
    io.open(LOT / p["fichier"], "w", encoding="utf-8").write(page)
    print("écrit :", p["fichier"], len(page) // 1024, "Ko")
if REFUSEES:
    raise SystemExit("⛔ %d page(s) pas écrite(s) : voir plus haut" % len(REFUSEES))
