#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""proposer_relief.py — l'audit du gras d'une page, des propositions de relief, et leur application.

POURQUOI (24/12/2026)
---------------------
Mesure du 23/12/2026 : dans les 60 séquences, un mot sur dix est en gras, et le même gras sert à cinq choses.
Le skill mots-en-relief donne une fonction à chaque relief (n notion, l lien logique, v vigilance, c consigne).
Reprendre une page, c'est donc TRIER son gras : celui qui structure reste, celui qui porte une des quatre
fonctions reçoit son code, celui qui insiste seulement redevient du texte. Ce script prépare ce tri ; il ne le
fait pas à la place de l'auteur (n°277 : une heuristique se trompe dans les deux sens).

QUATRE GESTES
  audit      compte le gras de chaque page : structure, repère de tête de ligne, fil du texte ; où il se trouve
             (consigne, à retenir, piège, correction, aide, geste d'un logiciel…) ; ce qui est dans un bloc posé
             par un outil (à ne pas reprendre à la main) ; les écrans où plus de 10 % des mots sont en gras.
  proposer   liste, numéroté, chaque gras du fil du texte qu'on peut reprendre à la main, avec son contexte et
             une proposition : n, v, c, « = » garder, « - » retirer le gras (le mot reste), « ? » à juger.
  appliquer  réécrit la page d'après les décisions : la proposition, corrigée par --changer "12=n 13=- 40==",
             --cacher L3367 (mots cachés d'un « À retenir »), --legende-apres L3003 (l'emplacement de la légende),
             et --envelopper "L1234:donc#2=l" pour coder un mot qui n'était pas en gras (un lien logique, le verbe
             d'une consigne, la première rencontre d'une notion ; #2 = le deuxième « donc » lu sur la ligne). AUCUN MOT DU TEXTE NE CHANGE : seules des balises b, strong, span et
             l'attribut data-relief bougent ; le script le vérifie et refuse d'écrire sinon.

  vague      pour reprendre beaucoup de pages : applique SEULEMENT ce qui est sûr — le verbe en tête d'une ligne de
             consigne, un mot du vocabulaire du lot dans un « À retenir » ou déjà en gras à sa première rencontre, une
             négation courte, un connecteur sans ambiguïté — dans les repères du skill, pose le bloc et les définitions,
             vérifie au contrôle et écarte ce qui dépasse. Ne retire aucun gras : une insistance se juge à la main.
             Une page déjà triée à la main n'est pas reprise.

PÉRIMÈTRE (n°47)
  Texte lu : celui du contrôle (controle_relief.py, même lecteur). Un gras est « dans un bloc d'outil » quand il
  est entre deux marqueurs « <!-- nom : début … --> » et « <!-- nom : fin --> » : ce bloc vient d'une source
  (questions.py, poser.py, un générateur) et se corrige à la source, pas dans la page.
  Non mesuré : le choix des mots. Une proposition « n » veut dire « ce gras est un mot du vocabulaire du lot, à sa
  première rencontre » ; savoir s'il sert l'objectif de l'écran reste un jugement.

    python3 _outils/relief/proposer_relief.py audit <pages ou dossiers…> [--motif 'sequence*.html'] [--json f] [--md f] [--suivi f]
    python3 _outils/relief/proposer_relief.py proposer <page.html> [--vocabulaire v.json] [--tsv f]
    python3 _outils/relief/proposer_relief.py appliquer <page.html> [--changer "…"] [--envelopper "…"] [--coder "…"] [--tsv f] [--essai]
    python3 _outils/relief/proposer_relief.py vague <page.html> [--json bilan.json]

CODES DE SORTIE (n°299) : 0 fait · 1 refus (le texte changerait, une décision ne trouve pas son mot) · 2 erreur
d'usage ou aucune page lue.
"""
import argparse
import collections
import glob
import hashlib
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from controle_relief import Lecteur, MOT, SEUILS, jetons, mesurer_html, pages_de, propre  # noqa: E402
from poser_relief import lire_vocabulaire, vocabulaire_commun_de     # noqa: E402

BLOC_OUTIL = re.compile(r"<!--\s*([^\s:>][^:>]*?)\s*:\s*début\b.*?-->", re.S)
FIN_BLOC = re.compile(r"<!--\s*([^\s:>][^:>]*?)\s*:\s*fin\s*-->")

#: du plus précis au plus général : la première famille dont une classe d'un ancêtre porte le motif nomme la zone
ZONES = [
    ("prof", r"^(prof|professeur|enseignant|approfondissement)$"),
    ("piège", r"^(piege|pieges|erreurs?|danger|attention|vigilance)"),
    ("ouverture", r"^(trois-lignes|trois-lignes-liste|rappel-ouverture)"),
    ("à retenir", r"^(retenir|a-retenir)$"),
    ("correction", r"^(correction|corrige|corr-|correction-|answer|reponse|solution|demo-pq|demo-verif|demo-cherche|demo$|demo-etapes)"),
    ("aide", r"^(aide\d?|etayage|indice|coup-de-pouce|palier)"),
    ("consigne", r"^(consigne|faire|tache|ep-question-ecrite|declencheur)"),
    ("geste", r"^(gestes?-|geste$|methode|pt-pas-a-pas|recette|guide-replie)"),
    ("fiche", r"^(fiche-activite|meta|meta-grid|referentiel|rappel-cdc|critere|mots-reference|refs|roles|saved-note|legende-badges)"),
    ("question", r"^(qcm|assoc|dm-q|dm-questions|exo$|exercice$)"),
    ("cours", r"^(cours|cours-corps|bloc|carte)$"),
]
ZONES = [(nom, re.compile(motif)) for nom, motif in ZONES]

NEGATION = re.compile(r"(?:\bn(?:e\b|['’])|(?<!à )\bpas\b(?! à pas)|\bjamais\b|\baucune?\b|\bni\b|\bsans\b|\bnon\b|\bseulement\b|\binterdit|\battention\b)", re.I)
VERBES_CONSIGNE = set("""observe regarde lis relis compare classe range trie relie associe complète complete coche choisis
entoure souligne écris ecris note rédige redige explique justifie décris decris nomme cite repère repere identifie
calcule mesure relève releve vérifie verifie teste essaie lance ouvre clique touche glisse place déplace deplace
dessine trace schématise schematise construis modifie corrige ajoute supprime remplace enregistre télécharge telecharge
imprime prévois prevois prédis predis réponds reponds présente presente propose recopie reformule résume resume
branche câble cable simule démarre demarre appuie sélectionne selectionne saisis tape copie colle
trouve cherche exécute execute reporte tranche prouve indique donne retrouve remets remplis entre""".split())
CONNECTEURS = ["donc", "car", "parce que", "parce qu", "alors", "sinon", "mais", "pourtant", "c'est pourquoi",
               "c’est pourquoi", "puisque", "puisqu", "si"]
CONNECTEUR = re.compile(r"(?<![\wÀ-ÿ’'-])(%s)(?![\wÀ-ÿ-])" % "|".join(re.escape(c) for c in sorted(CONNECTEURS, key=len, reverse=True)), re.I)
LOGICIEL = re.compile(r"(Ctrl|Alt|Maj|Entrée|Échap|\.\w{2,4}\b|→|›|>|Fichier|Édition|Enregistrer|Exécuter|Vérifier|"
                      r"Télécharger|Ouvrir|Importer|Exporter|Valider|OK\b|Annuler|menu|onglet|bouton)", re.I)
NOMBRE = re.compile(r"\d")
#: un gras écrit par un poseur sans marqueurs : il se reprend dans la source du poseur, pas dans la page
POSES_AILLEURS = {"exactement le même": "_outils/poser_versions_etayees.py"}
#: un bloc sans marqueurs, écrit par un outil d'après un fichier de données : son --verifier compare la page à ce
#: qu'il poserait, à l'octet (24/12/2026 : la carte « Avant de commencer » de 3e_C9.1 sortait « à reposer »)
CLASSES_POSEES = {"trois-lignes": "trois_lignes.py (données trois_lignes_<lot>.json)"}
RETENIR = re.compile(r"^(retenir|a-retenir)$")
RETENIR_OU_PIEGE = re.compile(r"^(retenir|a-retenir|piege|pieges)$")
#: « n'est pas », « ne change jamais », « ne le décide pas » : la négation et ce qu'elle nie, quatre mots au plus
NEGATION_GROUPE = re.compile(r"(?<![\wÀ-ÿ])(?:[nN]['’]|[nN]e\s+)(?:[\wÀ-ÿ'’-]+\s+){0,2}?[\wÀ-ÿ'’-]+\s+(?:pas|plus|jamais)(?![\wÀ-ÿ])")
LIENS_SURS = {"donc", "car", "parce que", "parce qu", "puisque", "puisqu", "c'est pourquoi", "c’est pourquoi", "sinon"}
#: une négation partielle : « ne correspondent pas TOUS », « n'est pas TOUJOURS ». Marquer « ne … pas » seul dirait le
#: contraire de la phrase : le mot qui limite entre dans le relief, ou il n'y a pas de relief (vague du 24/12/2026)
LIMITE_DE_NEGATION = re.compile(r"\s+(tous|toutes|tout|toujours|forcément|forcement|seulement|uniquement|encore|vraiment)(?![\wÀ-ÿ])", re.I)
#: un mot du lexique pris dans une locution n'est pas la notion : « un interacteur n'a pas BESOIN d'être visible »
#: (5e_C2.1, relevé à la relecture de la vague du 24/12/2026), « au besoin », « si besoin ». Clé : le mot du lexique ;
#: valeur : ce qui le précède dans la phrase quand il n'est pas la notion
# Les formes se comparent sans accent : « programmés » se lit comme « programmes ». Un participe n'est la notion que si
# le mot du vocabulaire est lui-même un participe (« galvanisé »), un nom en -é (« sécurité ») ou un verbe (« justifier »).
PARTICIPE = re.compile(r"ée?s?$")
PARTICIPE_OU_VERBE = re.compile(r"(ée?s?|er)$")          # seul un verbe en -er donne un participe en -é
LOCUTIONS = {"besoin": re.compile(
    r"(?:(?<![\wÀ-ÿ])(?:avoir|ai|as|a|avons|avez|ont|avais|avait|avaient|aura|auront|eu|ayant)\s+"
    r"(?:(?:pas|plus|jamais|vraiment|toujours|encore|aussi|souvent|donc)\s+)*"
    r"|(?<![\wÀ-ÿ])(?:au|si|sans|en cas de)\s+)$", re.I)}
#: un encadré « retenir » qui parle de la page elle-même (« Le sélecteur en haut de page masque seulement ce qui ne te
#: concerne pas ») est un mode d'emploi, pas un savoir : la vague n'y pose ni vigilance ni lien
MODE_D_EMPLOI = re.compile(r"sélecteur|en haut de (?:la |cette )?page|mode mission|\bcette page\b", re.I)
TITRE_PAR_CLASSE = re.compile(r"(?:^|-)(titre|title|legende|chapeau|badge|etiquette|pastille|num)(?:-|$)")
LIBELLE = re.compile(r"^\s*(?:[«\"“]|[^\w\sÀ-ÿ(])")   # commence par un guillemet, un pictogramme, un symbole
CAPITALES = re.compile(r"(?<![\wÀ-ÿ])[A-ZÀ-ÖØ-Þ]{4,}(?![\wÀ-ÿ])")
SIGLES_CONNUS = set("""FAST CRCN SADT RFID DHCP HTTP HTTPS WIFI WLAN JSON HTML RGPD CNIL USBC UART GPIO GANT GANTT ASCII
BLOC NORD SUD EST OUEST VRAI FAUX TRUE FALSE NULL NONE PETG VITTA MBOT""".split())


class LecteurSource(Lecteur):
    """Le lecteur du contrôle, qui note en plus où chaque gras commence et finit dans la source, et sous quoi il vit."""

    def __init__(self, source):
        super().__init__()
        self.source = source
        debuts, n = [0], 0
        for ligne in source.splitlines(keepends=True):
            n += len(ligne)
            debuts.append(n)
        self._debuts = debuts
        self.flux = []          # (texte, gras ou None, unité, position dans la source ou None, ancêtres, cadre, n° de ligne visible)
        self.pile[0]["anc"] = ()

    def _abs(self):
        ligne, colonne = self.getpos()
        return self._debuts[ligne - 1] + colonne

    def handle_starttag(self, balise, attrs):
        avant = len(self.pile)
        nb_gras = len(self.gras)
        super().handle_starttag(balise, attrs)
        if len(self.pile) <= 1 or self.pile[-1]["balise"] != balise or len(self.pile) == avant and balise in ("br",):
            return
        cadre = self.pile[-1]
        a = {k: (v or "") for k, v in attrs}
        parent = self.pile[-2]
        cadre["anc"] = parent.get("anc", ()) + ((balise, tuple(a.get("class", "").lower().split()), a.get("id", ""), self.getpos()[0]),)
        if len(self.gras) > nb_gras:
            g = self.gras[-1]
            brut = self.get_starttag_text() or ""
            g.src_debut = (self._abs(), len(brut))
            g.src_fin = None
            g.nu = not a          # <b> sans attribut : on peut le retirer sans rien perdre
            g.anc = parent.get("anc", ())

    def handle_endtag(self, balise):
        for i in range(len(self.pile) - 1, 0, -1):
            if self.pile[i]["balise"] == balise:
                for m in self.pile[i]["a_soi"]:
                    if m.sorte == "gras":
                        debut = self._abs()
                        fin = self.source.find(">", debut)
                        if fin != -1 and self.source[debut:debut + 2] == "</":
                            m.src_fin = (debut, fin + 1 - debut)
                break
        super().handle_endtag(balise)

    def handle_data(self, data):
        cadre = self.pile[-1]
        if not (cadre["muet"] or cadre["code"]) and data.strip():
            pos = self._abs()
            fin = self.source.find("<", pos)
            brut = self.source[pos:fin if fin != -1 else len(self.source)]
            exact = pos if html.unescape(brut) == data else None
            self.flux.append((data, cadre["gras"], cadre["unite"], exact, cadre.get("anc", ()), cadre, cadre["unite"].segment))
        super().handle_data(data)


def blocs_outil(source):
    """[(début, fin, nom)] des blocs posés par un outil, entre « nom : début » et « nom : fin »."""
    blocs, pos = [], 0
    while True:
        m = BLOC_OUTIL.search(source, pos)
        if not m:
            break
        nom = re.sub(r"\s+v?\d[\w.]*$", "", m.group(1).split("«")[0].strip())
        fin, cherche = None, m.end()
        while True:
            f = FIN_BLOC.search(source, cherche)
            if not f:
                break
            if f.group(1).split("«")[0].strip().split()[0] == nom.split()[0]:
                fin = f
                break
            cherche = f.end()
        if fin is None:
            pos = m.end()
            continue
        blocs.append((m.start(), fin.end(), nom))
        pos = m.end()   # un bloc peut en contenir un autre
    return blocs


def classe_posee(anc):
    return next((CLASSES_POSEES[c] for a in anc for c in a[1] if c in CLASSES_POSEES), "")


def ligne_du_bloc(anc, motif):
    """La ligne où s'ouvre l'ancêtre le plus proche dont une classe porte le motif (0 s'il n'y en a pas)."""
    return next((a[3] for a in reversed(anc) if any(motif.search(c) for c in a[1])), 0)


def zone_de(anc):
    for balise, classes in ((a[0], a[1]) for a in reversed(anc)):
        for nom, motif in ZONES:
            if any(motif.search(c) for c in classes):
                return nom
        if balise == "details" and not classes:
            return "volet"
    return "texte"


def adresse(source, pos, mot):
    """« L1234:mot#2 » : la ligne de la source, le mot, et son rang parmi les mêmes mots lus dans le texte de la ligne."""
    debut = source.rfind("\n", 0, pos) + 1
    rang = sum(1 for x in places_du_mot(source, debut, pos + len(mot), mot))
    return "L%d:%s#%d" % (source.count("\n", 0, pos) + 1, mot, rang)


def places_du_mot(source, a, b, mot):
    """Les positions de « mot » dans le TEXTE (hors balises) de source[a:b]."""
    for x in re.finditer(r"(?<![\wÀ-ÿ])%s(?![\wÀ-ÿ])" % re.escape(mot), source[a:b]):
        p = a + x.start()
        if source.rfind("<", a, p) <= source.rfind(">", a, p):
            yield p


def mots_bruts(brut):
    """[(forme comparable, début, fin)] des mots d'un morceau de source, l'élision laissée dehors (l'|entier)."""
    sortie = []
    for m in MOT.finditer(brut):
        mot, d = m.group(0), m.start()
        coupe = max(mot.rfind("'"), mot.rfind("’"))
        if coupe != -1 and jetons(mot[:coupe + 1]) == []:
            d, mot = d + coupe + 1, mot[coupe + 1:]
        j = jetons(mot)
        if len(j) == 1:
            sortie.append((j[0], d, m.end()))
        elif j:
            sortie.append((" ".join(j), d, m.end()))
    return sortie


def lire(source, index=None):
    """Tout ce que le script sait d'une page : ses gras (position, zone, proposition), ses candidats, ses comptes."""
    lecteur = LecteurSource(source)
    lecteur.feed(source)
    lecteur.close()
    blocs = blocs_outil(source)
    index = index or {}
    seances = {id(z): i + 1 for i, z in enumerate(lecteur.seances)}

    def dans_bloc(pos):
        return next((nom for d, f, nom in blocs if pos is not None and d <= pos < f), "")

    par_unite = collections.defaultdict(list)
    premier, dernier = {}, {}
    for k, (texte, g, unite, _, _, _, _) in enumerate(lecteur.flux):
        par_unite[id(unite)].append(k)
        if g is not None:
            premier.setdefault(id(g), k)
            dernier[id(g)] = k

    def contexte(g):
        ks = par_unite.get(id(g.unite), [])
        a, b = premier.get(id(g)), dernier.get(id(g))
        if a is None:
            return "", ""
        avant = "".join(lecteur.flux[k][0] for k in ks if k < a)
        apres = "".join(lecteur.flux[k][0] for k in ks if k > b)
        return re.sub(r"\s+", " ", avant)[-70:], re.sub(r"\s+", " ", apres)[:60]

    gras, deja_n, deja_retenir = [], set(), set()
    gras_ecran, fil_ecran = collections.Counter(), collections.Counter()
    for g in lecteur.gras:
        if not g.nb:
            continue
        anc = getattr(g, "anc", ())
        debut = getattr(g, "src_debut", (None, 0))[0]
        titre = any(TITRE_PAR_CLASSE.search(c) for a in anc[-2:] for c in a[1])
        position = "structure" if (g.structure or g.interdit or titre) else ("tête" if g.avant < 3 else "fil")
        e = {"ligne": g.ligne, "texte": re.sub(r"\s+", " ", g.texte).strip(), "mots": g.nb, "position": position,
             "zone": zone_de(anc), "bloc": dans_bloc(debut) or classe_posee(anc), "seance": seances.get(id(g.seance), 0),
             "ecran": g.ecran.titre or g.ecran.nom, "debut": getattr(g, "src_debut", None),
             "fin": getattr(g, "src_fin", None), "nu": getattr(g, "nu", False), "balise": g.balise,
             "proposition": "=", "raison": "", "ecran_ligne": g.ecran.ligne,
             "seance_ligne": g.seance.ligne if g.seance is not None else 0, "visible": (id(g.unite), g.segment),
             "retenir_ligne": ligne_du_bloc(anc, RETENIR), "bloc_ligne": ligne_du_bloc(anc, RETENIR_OU_PIEGE),
             "attributs": not getattr(g, "nu", False)}
        e["avant"], e["apres"] = contexte(g)
        if position != "structure":
            gras_ecran[id(g.ecran)] += g.nb
        e["phrase_en_tete"] = position == "tête" and g.nb > 4   # un repère fait trois mots (n°307) : au-delà, c'est une phrase
        if position == "fil":
            fil_ecran[id(g.ecran)] += g.nb
            proposer(e, index, deja_n, deja_retenir)
        elif e["phrase_en_tete"]:
            proposer(e, {}, set(), set())
            if e["proposition"] in ("?", "v"):
                e["proposition"], e["raison"] = "?", "phrase de %d mots en gras en tête de ligne : un repère en fait trois (n°307)" % g.nb
        gras.append(e)

    # écrans chargés (au moins 40 mots) : plus de 10 % des mots en gras — repères compris, puis fil du texte seul
    charges, charges_fil = [], []
    for z in lecteur.ecrans:
        if z.mots < 40:
            continue
        for compte, liste in ((gras_ecran, charges), (fil_ecran, charges_fil)):
            part = 100.0 * compte[id(z)] / z.mots
            if part > 10.0:
                liste.append({"ligne": z.ligne, "ecran": z.titre or z.nom or "ligne %d" % z.ligne, "part": round(part, 1), "mots": z.mots})

    # candidats en texte ordinaire : verbe d'une consigne (c), mot du vocabulaire (n), lien logique d'un « À retenir » (l)
    verbes, notions, liens, vigilances, capitales = [], [], [], [], 0
    blocs_vus = set()
    vues_page = set(deja_n)
    debut_de_ligne = {}
    for texte, g, unite, pos, anc, cadre, segment in lecteur.flux:
        capitales += sum(1 for m in CAPITALES.finditer(texte) if m.group(0) not in SIGLES_CONNUS)
        cle_ligne = (id(unite), segment)
        tete = cle_ligne not in debut_de_ligne
        if g is None or g.avant >= 3:
            debut_de_ligne[cle_ligne] = True
        if g is not None or pos is None or cadre["relief"] is not None or cadre["interdit"] or cadre["structure"] or dans_bloc(pos) or classe_posee(anc):
            continue
        zone = zone_de(anc)
        fin = source.find("<", pos)
        brut = source[pos:fin if fin != -1 else len(source)]
        ligne = source.count("\n", 0, pos) + 1
        lieu = {"ecran_ligne": cadre["ecran"].ligne, "seance_ligne": cadre["seance"].ligne if cadre["seance"] is not None else 0,
                "visible": (id(unite), segment), "retenir_ligne": ligne_du_bloc(anc, RETENIR),
                "bloc_ligne": ligne_du_bloc(anc, RETENIR_OU_PIEGE), "zone": zone}
        mode_d_emploi = zone == "à retenir" and bool(MODE_D_EMPLOI.search(texte) or MODE_D_EMPLOI.search(brut))
        if zone in ("à retenir", "piège") and lieu["bloc_ligne"] not in blocs_vus and not mode_d_emploi:
            m = NEGATION_GROUPE.search(brut)
            groupe = m.group(0) if m else ""
            limite = LIMITE_DE_NEGATION.match(brut, m.end()) if m else None
            if limite:
                groupe = brut[m.start():limite.end()]
            if m and "&" not in groupe and "\n" not in groupe:
                if len(MOT.findall(groupe)) <= 4:
                    blocs_vus.add(lieu["bloc_ligne"])   # une vigilance par encadré : la première
                    vigilances.append(dict(lieu, pos=pos + m.start(), adresse=adresse(source, pos + m.start(), groupe), texte=groupe,
                                           ligne=source.count("\n", 0, pos + m.start()) + 1, contexte=propre(texte, 70)))
                elif limite:
                    blocs_vus.add(lieu["bloc_ligne"])   # négation partielle de plus de 4 mots : elle se juge à la main, rien n'est posé ici
        if zone == "consigne" and tete:
            m = re.match(r"\s*(?:[①-⑳]|\d+[.)])?\s*([A-Za-zÀ-ÿ]+)", brut)
            if m and m.group(1).lower() in VERBES_CONSIGNE:
                verbes.append(dict(lieu, pos=pos + m.start(1), adresse=adresse(source, pos + m.start(1), m.group(1)), texte=m.group(1),
                                   ligne=source.count("\n", 0, pos + m.start(1)) + 1, contexte=propre(texte, 70)))
        if zone in ("à retenir", "ouverture", "cours", "texte", "consigne", "volet", "piège") and index:
            mots = mots_bruts(brut)
            i = 0
            while i < len(mots):
                trouve = None
                for k in (4, 3, 2, 1):
                    if i + k > len(mots):
                        continue
                    d, f = mots[i][1], mots[i + k - 1][2]
                    if " ".join(jetons(brut[d:f])) != " ".join(x[0] for x in mots[i:i + k]):
                        continue
                    entree = index.get(" ".join(x[0] for x in mots[i:i + k]))
                    if entree:
                        trouve = (entree[0], d, f, k)
                        break
                if not trouve:
                    i += 1
                    continue
                mot, d, f, k = trouve
                if brut[max(0, d - 1):d] == "_" or brut[f:f + 1] == "_":
                    i += k          # « batterie_pct » : un nom de colonne ou de variable, pas le mot « batterie » (5e_C4.1, 24/12/2026)
                    continue
                if PARTICIPE.search(brut[d:f].lower()) and not PARTICIPE_OU_VERBE.search(mot.lower()):
                    i += k          # « les objets programmés » : le participe, pas la notion « programme » (5e_C6.1, 24/12/2026)
                    continue
                locution = LOCUTIONS.get(mot.lower())
                if locution and locution.search(brut[:d]):
                    i += k          # « n'a pas besoin de » : la locution, pas la notion — et elle ne compte pas comme rencontre
                    continue
                if (zone == "à retenir" or mot not in vues_page) and "\n" not in brut[d:f]:
                    notions.append(dict(lieu, pos=pos + d, adresse=adresse(source, pos + d, brut[d:f]), mot=mot, texte=brut[d:f],
                                        ligne=source.count("\n", 0, pos + d) + 1, premiere=mot not in vues_page,
                                        seance=seances.get(id(cadre["seance"]), 0), contexte=propre(texte, 70)))
                vues_page.add(mot)
                i += k
        if zone == "à retenir" and not mode_d_emploi:
            for m in CONNECTEUR.finditer(brut):
                if m.group(1).lower() in ("si", "alors") and not re.search(r"\bsi\b.*\balors\b", brut, re.I):
                    continue
                liens.append(dict(lieu, pos=pos + m.start(1), adresse=adresse(source, pos + m.start(1), m.group(1)), texte=m.group(1),
                                  ligne=source.count("\n", 0, pos + m.start(1)) + 1, contexte=propre(texte, 70)))
    total = sum(z.mots for z in lecteur.ecrans)
    return {"source": source, "mots": total, "gras": gras, "charges": charges, "charges_fil": charges_fil, "liens": liens,
            "verbes": verbes, "notions": notions, "vigilances": vigilances, "capitales": capitales, "seances": len(lecteur.seances),
            "ecrans": sum(1 for z in lecteur.ecrans if z.mots >= 40), "blocs": blocs}


def proposer(e, index, deja_n, deja_retenir):
    """Écrit e['proposition'] et e['raison'] pour un gras du fil du texte. Une proposition, pas une décision."""
    texte, zone = e["texte"], e["zone"]
    if e["bloc"]:
        e["proposition"], e["raison"] = "·", "bloc « %s » : se reprend à la source" % e["bloc"]
        return
    if e["fin"] is None or e["debut"] is None:
        e["proposition"], e["raison"] = "·", "balise mal fermée : à reprendre à la main"
        return
    if texte.lower() in POSES_AILLEURS:
        e["proposition"], e["raison"] = "·", "posé par %s : se reprend à la source" % POSES_AILLEURS[texte.lower()]
        return
    if zone in ("prof", "question", "fiche", "geste"):
        e["raison"] = {"prof": "volet du professeur", "question": "dans une question : un relief soufflerait",
                       "fiche": "fiche ou référentiel : libellé", "geste": "geste d'un logiciel : libellé"}[zone]
        return
    if LIBELLE.search(texte):
        e["raison"] = "libellé ou citation (commence par un guillemet ou un pictogramme)"
        return
    cle = " ".join(jetons(texte))
    sans_article = re.sub(r"^(le|la|les|un|une|des|du|de|au|aux|ce|cette|ces|son|sa|ses) ", "", cle)
    entree = index.get(cle) or index.get(sans_article)
    if entree and e["mots"] <= 4:
        mot = entree[0]
        if zone in ("correction", "aide"):
            e["raison"] = "mot du vocabulaire, mais dans une %s : pas le lieu de sa première rencontre" % zone
            return
        if zone == "à retenir" and mot not in deja_retenir:
            deja_retenir.add(mot)
            deja_n.add(mot)
            e["proposition"], e["raison"] = "n", "vocabulaire du lot, dans « À retenir »"
            return
        if mot not in deja_n:
            deja_n.add(mot)
            e["proposition"], e["raison"] = "n", "vocabulaire du lot, première rencontre en gras"
            return
        e["proposition"], e["raison"] = "-", "notion déjà marquée plus haut : une fois suffit"
        return
    if NEGATION.search(texte) and zone in ("correction", "aide"):
        e["raison"] = "négation dans une %s : c'est une réponse ou un indice, pas un piège signalé" % zone
        return
    if NEGATION.search(texte):
        if e["mots"] <= 4:
            e["proposition"], e["raison"] = "v", "négation ou restriction courte"
        else:
            e["proposition"], e["raison"] = "?", "vigilance probable, mais %d mots : réduire aux mots du piège" % e["mots"]
        return
    premier = (MOT.findall(texte) or [""])[0].lower()
    if zone == "consigne" and e["mots"] <= 2 and premier in VERBES_CONSIGNE:
        e["proposition"], e["raison"] = "c", "verbe d'action d'une consigne"
        return
    if LOGICIEL.search(texte):
        e["raison"] = "libellé d'un logiciel ou d'une touche"
        return
    if zone == "correction":
        e["raison"] = "dans une correction : la réponse reste en gras"
        return
    if NOMBRE.search(texte):
        e["raison"] = "valeur ou donnée"
        return
    if e["mots"] > 4:
        e["proposition"], e["raison"] = "?", "%d mots en gras : une phrase ne se met pas en relief" % e["mots"]
        return
    e["proposition"], e["raison"] = "?", "insistance ? (ni vocabulaire, ni négation, ni consigne)"


def vocabulaire_pour(page, fichiers=None):
    if not fichiers:
        fichiers = sorted(glob.glob(os.path.join(glob.escape(os.path.dirname(os.path.abspath(page))), "vocabulaire_*.json")))
    try:
        return lire_vocabulaire(fichiers, vocabulaire_commun_de(page)), fichiers
    except (OSError, ValueError):
        return {}, fichiers


def resume(page, r):
    """Les comptes d'une page, pour l'audit."""
    g = r["gras"]
    fil = [e for e in g if e["position"] == "fil"]
    main = [e for e in fil if not e["bloc"]]
    par_zone = collections.Counter(e["zone"] for e in main)
    par_prop = collections.Counter(e["proposition"] for e in main)
    repetes = collections.Counter(e["texte"].lower() for e in main)
    return {"page": page, "mots": r["mots"], "seances": r["seances"], "ecrans": r["ecrans"],
            "gras": len(g), "mots_gras": sum(e["mots"] for e in g),
            "structure": sum(1 for e in g if e["position"] == "structure"),
            "tete": sum(1 for e in g if e["position"] == "tête"), "fil": len(fil),
            "phrases_en_tete": sum(1 for e in g if e["phrase_en_tete"] and not e["bloc"]),
            "fil_outil": len(fil) - len(main), "fil_main": len(main), "zones": dict(par_zone),
            "propositions": dict(par_prop), "longs": sum(1 for e in main if e["mots"] > 4),
            "ecrans_charges": len(r["charges"]), "ecrans_charges_fil": len(r["charges_fil"]),
            "pire_ecran": max([c["part"] for c in r["charges"]] or [0]),
            "repetes": [(t, n) for t, n in repetes.most_common(5) if n >= 4], "liens": len(r["liens"]),
            "verbes": len(r["verbes"]), "notions_texte": len(r["notions"]), "capitales": r["capitales"],
            "blocs_outil": len(r["blocs"])}


def nom_lot(page):
    m = re.search(r"(?:^|/)([345]e_C\d+\.\d+[^/]*)/", page.replace(os.sep, "/"))
    return m.group(1) if m else os.path.basename(os.path.dirname(page))


# ---------------------------------------------------------------------------------------------------------- gestes
def geste_audit(args):
    pages = pages_de(args.chemins, args.motif)
    if not pages:
        print("Aucune page lue.", file=sys.stderr)
        return 2
    lignes = []
    for page in pages:
        with open(page, encoding="utf-8", errors="replace") as f:
            source = f.read()
        index, fichiers = vocabulaire_pour(page)
        s = resume(page, lire(source, index))
        s["vocabulaire"] = len({v[0] for v in index.values()}) if fichiers else 0
        m = mesurer_html(source)
        s["reliefs"], s["nb_reliefs"], s["ecarts"] = m["reliefs"], m["nb_reliefs"], len(m["ecarts"])
        s["lot"] = nom_lot(page)
        lignes.append(s)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(lignes, f, ensure_ascii=False, indent=1)
    if args.md:
        with open(args.md, "w", encoding="utf-8") as f:
            f.write(tables_md(lignes))
    if args.suivi:
        ecrire_suivi(args.suivi, lignes)
    tot = collections.Counter()
    for s in lignes:
        for k in ("gras", "structure", "tete", "fil", "fil_outil", "fil_main", "longs", "ecrans_charges",
                  "ecrans_charges_fil", "ecrans", "mots", "mots_gras", "capitales", "verbes", "phrases_en_tete"):
            tot[k] += s[k]
        p = s["propositions"]
        print("%-22s gras %4d · fil %3d (%3d à la main) · n %2d v %2d c %2d − %2d ? %3d · écrans chargés %2d/%2d (fil seul %2d) · capitales %3d"
              % (s["lot"][:22], s["gras"], s["fil"], s["fil_main"], p.get("n", 0), p.get("v", 0), p.get("c", 0),
                 p.get("-", 0), p.get("?", 0), s["ecrans_charges"], s["ecrans"], s["ecrans_charges_fil"], s["capitales"]))
    print("\n%d page(s) lue(s) · %d gras sans code (%.1f %% des %d mots) : %d de structure, %d repères de tête de ligne, "
          "%d dans le fil du texte (%d dans un bloc d'outil, %d à reprendre à la main, dont %d de plus de 4 mots) · "
          "%d écran(s) sur %d où plus de 10 %% des mots sont en gras (%d en ne comptant que le fil du texte) · "
          "%d phrase(s) de plus de 4 mots en gras en tête de ligne · "
          "%d mot(s) en capitales hors sigles · %d ligne(s) de consigne qui commencent par un verbe d'action."
          % (len(lignes), tot["gras"], 100.0 * tot["mots_gras"] / max(1, tot["mots"]), tot["mots"], tot["structure"],
             tot["tete"], tot["fil"], tot["fil_outil"], tot["fil_main"], tot["longs"], tot["ecrans_charges"],
             tot["ecrans"], tot["ecrans_charges_fil"], tot["phrases_en_tete"], tot["capitales"], tot["verbes"]))
    return 0


def tables_md(lignes):
    """Les tableaux de l'audit, un par thème, et les totaux par zone. Engendré : ne pas corriger à la main."""
    sortie = []
    themes = collections.OrderedDict()
    for s in lignes:
        m = re.search(r"(theme-\d)", s["page"].replace(os.sep, "/"))
        themes.setdefault(m.group(1) if m else "autres", []).append(s)
    for theme, pages in themes.items():
        sortie.append("\n### %s — %d séquence(s)\n" % (theme.replace("theme-", "Thème "), len(pages)))
        sortie.append("| Séquence | Mots | Gras | dont repères | dont fil du texte | à trier à la main | n · v · c proposés | à juger | phrases en tête | capitales | écrans chargés | vocabulaire |")
        sortie.append("|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|")
        for s in sorted(pages, key=lambda x: (x["lot"], x["page"])):
            p = s["propositions"]
            nom = s["lot"] + (" · " + re.sub(r"^sequence[_-]|\.html$", "", os.path.basename(s["page"]))[-22:] if sum(1 for x in pages if x["lot"] == s["lot"]) > 1 else "")
            sortie.append("| %s | %d | %d | %d | %d | %d | %d · %d · %d | %d | %d | %d | %d / %d | %s |" % (
                nom, s["mots"], s["gras"], s["tete"], s["fil"], s["fil_main"], p.get("n", 0), p.get("v", 0), p.get("c", 0),
                p.get("?", 0), s["phrases_en_tete"], s["capitales"], s["ecrans_charges_fil"], s["ecrans"],
                s["vocabulaire"] or "—"))
        t = collections.Counter()
        for s in pages:
            for k in ("mots", "gras", "tete", "fil", "fil_main", "phrases_en_tete", "capitales", "ecrans_charges_fil", "ecrans"):
                t[k] += s[k]
        sortie.append("| **Total** | %d | %d | %d | %d | %d | | | %d | %d | %d / %d | %d lot(s) |" % (
            t["mots"], t["gras"], t["tete"], t["fil"], t["fil_main"], t["phrases_en_tete"], t["capitales"],
            t["ecrans_charges_fil"], t["ecrans"], sum(1 for s in pages if s["vocabulaire"])))
    zones, props = collections.Counter(), collections.Counter()
    for s in lignes:
        zones.update(s["zones"])
        props.update(s["propositions"])
    sortie.append("\n### Où vit le gras du fil du texte (hors blocs d'outil)\n")
    sortie.append("| Zone | Passages |\n|---|---:|")
    for z, n in zones.most_common():
        sortie.append("| %s | %d |" % (z, n))
    sortie.append("\n### Ce que l'outil propose pour ce gras (une proposition, pas une décision)\n")
    sortie.append("| Proposition | Passages |\n|---|---:|")
    noms = {"n": "n — mot du vocabulaire du lot, à sa première rencontre", "v": "v — négation ou restriction courte",
            "c": "c — verbe d'une consigne", "-": "retirer — notion déjà marquée plus haut",
            "=": "garder — libellé, réponse d'une correction, valeur, fiche, question",
            "?": "à juger — insistance, phrase entière", "·": "à la source — posé par un outil"}
    for k, n in props.most_common():
        sortie.append("| %s | %d |" % (noms.get(k, k), n))
    return "\n".join(sortie) + "\n"


ENTETE_SUIVI = """# Suivi des mots en relief — règle d'or n°398 (en essai)

Skill `mots-en-relief`, validé par Pascal le 24/12/2026 : peu de mots, quatre fonctions, une forme par fonction
(n notion · l lien logique · v vigilance · c consigne). Une séquence par PR ; la séquence garde son texte, mot pour mot.
Fichier engendré par `python3 _outils/relief/proposer_relief.py audit <les trois thèmes> --suivi docs/chantiers/SUIVI_RELIEF.md` :
ne pas corriger les chiffres à la main ; seule la colonne « État » se garde d'une génération à l'autre.

Lire une ligne : « à trier » = les gras du fil du texte qu'on peut reprendre à la main ; « à juger » = ceux pour qui
l'outil n'a pas de proposition (insistance, phrase entière) ; « reliefs » = ce qui est codé aujourd'hui dans la page.
Une séquence sans vocabulaire (`vocabulaire_<lot>.json`) attend le skill `lexique-sequence` : une notion ne s'ouvre
que sur une définition du lot.

"""


def ecrire_suivi(chemin, lignes):
    etats = {}
    if os.path.isfile(chemin):
        with open(chemin, encoding="utf-8") as f:
            for ligne in f:
                c = [x.strip() for x in ligne.strip().strip("|").split("|")]
                if len(c) >= 9 and c[1].startswith("`"):
                    etats[c[1].strip("`")] = c[-1]
    faites = 0
    corps = []
    for s in sorted(lignes, key=lambda x: (x["page"].split(os.sep)[0], not x["vocabulaire"], x["lot"], x["page"])):
        nom = os.path.basename(s["page"])
        p, r = s["propositions"], s["reliefs"]
        if s["nb_reliefs"]:
            defaut = "fait"
        elif not s["gras"]:
            defaut = "page engendrée : se reprend à la source"
        elif not s["vocabulaire"]:
            defaut = "attend son vocabulaire (`lexique-sequence`)"
        else:
            defaut = "à faire"
        etat = etats.get(nom, defaut)
        if s["nb_reliefs"] and etat in ("à faire", "attend son vocabulaire (`lexique-sequence`)"):
            etat = "fait"
        faites += 1 if s["nb_reliefs"] else 0
        m = re.search(r"theme-(\d)", s["page"])
        corps.append("| %s | `%s` | %d | %d | %d | %s | %s | %d | %s |" % (
            m.group(1) if m else "?", nom, s["fil_main"], p.get("?", 0), s["verbes"], s["vocabulaire"] or "—",
            ("n %d · l %d · v %d · c %d" % (r["n"], r["l"], r["v"], r["c"])) if s["nb_reliefs"] else "—", s["ecarts"], etat))
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(ENTETE_SUIVI)
        f.write("**%d séquences — %d avec un relief codé, %d sans.**\n\n" % (len(lignes), faites, len(lignes) - faites))
        f.write("| Thème | Séquence | À trier | dont à juger | Verbes de consigne | Vocabulaire (mots) | Reliefs codés | Écarts | État |\n")
        f.write("|---|---|---:|---:|---:|---:|---|---:|---|\n")
        f.write("\n".join(corps) + "\n")


def lister(page, source, index):
    r = lire(source, index)
    return r, [e for e in r["gras"] if (e["position"] == "fil" or e["phrase_en_tete"]) and not e["bloc"] and e["proposition"] != "·"]


def geste_proposer(args):
    page = args.page
    if not os.path.isfile(page):
        print("Page introuvable : %s" % page, file=sys.stderr)
        return 2
    with open(page, encoding="utf-8") as f:
        source = f.read()
    index, fichiers = vocabulaire_pour(page, args.vocabulaire)
    r, liste = lister(page, source, index)
    print("# %s — %d gras du fil du texte à trier (vocabulaire : %d mots)" % (os.path.basename(page), len(liste), len({v[0] for v in index.values()})))
    seance = None
    for i, e in enumerate(liste, 1):
        if e["seance"] != seance:
            seance = e["seance"]
            print("\n## séance %s" % (seance or "—"))
        if args.seulement and e["proposition"] not in args.seulement:
            continue
        print("%3d %s L%-5d %-10s …%s【%s】%s… — %s" % (i, e["proposition"], e["ligne"], e["zone"], e["avant"][-45:], e["texte"], e["apres"][:35], e["raison"]))
    for cle_, titre, code in (("verbes", "verbes de consigne", "c"), ("notions", "mots du vocabulaire en texte ordinaire", "n"),
                              ("liens", "liens logiques dans « À retenir »", "l")):
        if r[cle_]:
            print("\n## %s — à coder par --envelopper \"<adresse>=%s\"" % (titre, code))
            for c in r[cle_]:
                plus = ("  [%s%s, s%s]" % (c["zone"], ", 1re rencontre" if c["premiere"] else "", c["seance"] or "—")) if cle_ == "notions" else ""
                print("    %-34s %s%s" % (c["adresse"], c["contexte"], plus))
    if args.tsv:
        ecrire_tsv(args.tsv, liste)
    return 0


def ecrire_tsv(chemin, liste, decisions=None):
    with open(chemin, "w", encoding="utf-8") as f:
        f.write("n°\tdécision\tligne\tséance\tzone\ttexte\traison\n")
        for i, e in enumerate(liste, 1):
            d = (decisions or {}).get(i, e["proposition"])
            f.write("%d\t%s\t%d\t%s\t%s\t%s\t%s\n" % (i, d, e["ligne"], e["seance"] or "", e["zone"], e["texte"], e["raison"]))


def texte_nu(source):
    """Le texte de la page, sans balise ni espace : ce qui ne doit pas changer."""
    sans = re.sub(r"<script\b.*?</script\s*>|<style\b.*?</style\s*>|<!--.*?-->", "", source, flags=re.S | re.I)
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", sans)))


BALISE_DE = {"n": "b", "v": "strong", "c": "b", "l": "span"}


def geste_appliquer(args):
    page = args.page
    with open(page, encoding="utf-8") as f:
        source = f.read()
    index, _ = vocabulaire_pour(page, args.vocabulaire)
    tout, liste = lister(page, source, index)
    decisions = {i: ("=" if e["proposition"] == "?" else e["proposition"]) for i, e in enumerate(liste, 1)}
    if (args.changer or "").strip() == "rien":   # ne rien changer aux gras listés : seules les adresses données agissent
        decisions = {i: "=" for i in decisions}
        args.changer = ""
    for bout in (args.changer or "").replace(",", " ").split():
        m = re.fullmatch(r"(\d+)(?:-(\d+))?=([nvc=\-])", bout)
        if not m:
            print("Décision illisible : « %s » (attendu 12=n, 13=-, 14==, 20-25=-)" % bout, file=sys.stderr)
            return 2
        for i in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1):
            if i not in decisions:
                print("Décision n°%d : ce gras n'existe pas (1 à %d)." % (i, len(liste)), file=sys.stderr)
                return 2
            decisions[i] = m.group(3)
    edits = []   # (position, longueur, remplacement)
    for i, e in enumerate(liste, 1):
        d = decisions[i]
        (d0, l0), (d1, l1) = e["debut"], e["fin"]
        ouvrante = source[d0:d0 + l0]
        if d == "=":
            continue
        if d == "-":
            if not e["nu"]:
                print("  n°%d « %s » : la balise porte un attribut, le gras reste." % (i, propre(e["texte"], 30)))
                decisions[i] = "="
                continue
            edits += [(d0, l0, ""), (d1, l1, "")]
        else:
            if "data-relief" in ouvrante:
                continue
            edits.append((d0, l0, ouvrante[:-1].rstrip() + ' data-relief="%s">' % d))
    # envelopper un mot qui n'était pas en gras : L<ligne>:<mot>=<code>
    debuts, n = [0], 0
    for ligne in source.splitlines(keepends=True):
        n += len(ligne)
        debuts.append(n)
    for bout in args.envelopper or []:
        m = re.fullmatch(r"L(\d+):(.+?)(?:#(\d+))?=([nlvc])", bout.strip())
        if not m or not (1 <= int(m.group(1)) < len(debuts)):
            print("Enveloppe illisible : « %s » (attendu L1234:donc=l ou L1234:donc#2=l)" % bout, file=sys.stderr)
            return 2
        nl, mot, rang, code = int(m.group(1)), m.group(2), m.group(3), m.group(4)
        a, b = debuts[nl - 1], debuts[nl]
        places = list(places_du_mot(source, a, b, mot))
        if rang is None and len(places) != 1 or rang is not None and not (1 <= int(rang) <= len(places)):
            print("Refus : « %s » se lit %d fois dans le texte de la ligne %d : donner son rang (%s#2) ou le corriger."
                  % (mot, len(places), nl, mot), file=sys.stderr)
            return 1
        place = places[int(rang) - 1 if rang else 0]
        balise = BALISE_DE[code]
        edits.append((place, len(mot), '<%s data-relief="%s">%s</%s>' % (balise, code, mot, balise)))
    # retirer un gras que la liste ne numérote pas (un mot en gras parmi les trois premiers d'une ligne) : L<ligne>:<texte>
    for bout in args.retirer or []:
        m = re.fullmatch(r"L(\d+):(.+?)(?:#(\d+))?", bout.strip())
        if not m:
            print("Retrait illisible : « %s » (attendu L3120:types)" % bout, file=sys.stderr)
            return 2
        nl, mot, rang = int(m.group(1)), m.group(2), int(m.group(3) or 1)
        memes = [e for e in tout["gras"] if e["ligne"] == nl and e["texte"] == mot and e["nu"] and e["debut"] and e["fin"] and not e["bloc"]]
        if len(memes) < rang:
            print("Refus : pas de gras « %s » sans attribut à la ligne %d." % (mot, nl), file=sys.stderr)
            return 1
        e = memes[rang - 1]
        edits += [(e["debut"][0], e["debut"][1], ""), (e["fin"][0], e["fin"][1], "")]
    # coder un gras tel qu'il est, par son adresse (où qu'il soit dans la ligne) : L<ligne>:<texte>=<code>
    for bout in args.coder or []:
        m = re.fullmatch(r"L(\d+):(.+?)(?:#(\d+))?=([nvc])", bout.strip())
        if not m:
            print("Codage illisible : « %s » (attendu L3436:tracer=n)" % bout, file=sys.stderr)
            return 2
        nl, mot, rang, code = int(m.group(1)), m.group(2), int(m.group(3) or 1), m.group(4)
        memes = [e for e in tout["gras"] if e["ligne"] == nl and e["texte"] == mot and e["debut"] and e["fin"] and not e["bloc"]]
        if len(memes) < rang:
            print("Refus : pas de gras « %s » à la ligne %d." % (mot, nl), file=sys.stderr)
            return 1
        (d0, l0) = memes[rang - 1]["debut"]
        ouvrante = source[d0:d0 + l0]
        if "data-relief" not in ouvrante:
            edits.append((d0, l0, ouvrante[:-1].rstrip() + ' data-relief="%s">' % code))
    # mots cachés : l'encadré « À retenir » qui s'ouvre sur cette ligne reçoit data-relief-cache
    for nl in args.cacher or []:
        nl = int(str(nl).lstrip("L"))
        a, b = debuts[nl - 1], debuts[nl]
        m = re.search(r"<(?:div|p|section|aside|li)\b[^<>]*\bclass\s*=\s*[\"'][^\"']*\bretenir\b[^\"']*[\"'][^<>]*>", source[a:b])
        if not m:
            print("Refus : pas d'encadré « À retenir » (class retenir) ouvert à la ligne %d." % nl, file=sys.stderr)
            return 1
        if "data-relief-cache" not in m.group(0):
            edits.append((a + m.end() - 1, 0, " data-relief-cache"))
    # légende : un emplacement vide, après la ligne donnée ; relief.js y écrit la légende repliée
    if args.legende_apres:
        nl = int(str(args.legende_apres).lstrip("L"))
        if "data-relief-legende" not in source:
            edits.append((debuts[nl], 0, "<div data-relief-legende></div>\n"))
    edits.sort(key=lambda t: t[0], reverse=True)
    for k in range(len(edits) - 1):
        if edits[k + 1][0] + edits[k + 1][1] > edits[k][0]:
            print("Refus : deux décisions se chevauchent près du caractère %d." % edits[k][0], file=sys.stderr)
            return 1
    nouvelle = source
    for pos, longueur, remplacement in edits:
        nouvelle = nouvelle[:pos] + remplacement + nouvelle[pos + longueur:]
    if texte_nu(nouvelle) != texte_nu(source):
        print("Refus : le texte de la page changerait. Rien n'est écrit.", file=sys.stderr)
        return 1
    bilan = collections.Counter(decisions.values())
    print("%s : %d gras triés — n %d · v %d · c %d · retirés %d · gardés %d ; %d mot(s) enveloppé(s). Texte inchangé (%s)."
          % (os.path.basename(page), len(liste), bilan["n"], bilan["v"], bilan["c"], bilan["-"] + len(args.retirer or []), bilan["="],
             len(args.envelopper or []), hashlib.sha1(texte_nu(source).encode("utf-8")).hexdigest()[:10]))
    if args.tsv:
        ecrire_tsv(args.tsv, liste, decisions)
    if args.essai:
        print("(--essai : rien n'est écrit)")
        return 0
    with open(page, "w", encoding="utf-8") as f:
        f.write(nouvelle)
    return 0


# ---------------------------------------------------------------------------------------------------------- vague
ZONES_DE_NOTION = ("texte", "cours", "consigne", "ouverture", "volet", "piège")
#: 24/12/2026, essai à blanc sur 57 séquences : hors des « À retenir », une négation en gras est trop souvent un
#: réglage (« aucun »), un terme (« sans fil »), une réassurance (« Aucune note ») ou un récit. Une vigilance ne se pose
#: seule que dans un « À retenir », sur un groupe « ne … pas / plus / jamais ». Le reste se juge à la main.


def choisir(r, index):
    """Les décisions d'une vague : seulement ce qui est sûr, dans les repères du skill. Une liste de candidats retenus.

    Sûr : le verbe en tête d'une ligne de consigne (c) ; un mot du vocabulaire du lot dans un « À retenir », ou déjà
    en gras à sa première rencontre (n) ; une négation courte déjà en gras, ou la première d'un « À retenir » ou d'un
    piège (v) ; un connecteur sans ambiguïté dans un « À retenir » (l). Rien n'est retiré : une insistance se juge."""
    candidats = []
    rang_gras = collections.Counter()
    for e in r["gras"]:
        rang_gras[(e["ligne"], e["texte"])] += 1
        if e["bloc"] or not e["debut"] or not e["fin"] or e["position"] == "structure":
            continue
        base = dict(e, pos=e["debut"][0], fin_pos=e["fin"][0] + e["fin"][1], sorte="gras",
                    adresse="L%d:%s#%d" % (e["ligne"], e["texte"], rang_gras[(e["ligne"], e["texte"])]))
        entree = index.get(" ".join(jetons(e["texte"]))) if e["mots"] <= 4 else None
        if entree and e["zone"] == "à retenir":
            candidats.append(dict(base, code="n", cle=entree[0], priorite=2))
        elif entree and e["position"] == "fil" and e["proposition"] == "n" and e["zone"] in ZONES_DE_NOTION:
            candidats.append(dict(base, code="n", cle=entree[0], priorite=3))
        elif e["zone"] == "à retenir" and e["mots"] <= 4 and NEGATION_GROUPE.search(e["texte"]):
            candidats.append(dict(base, code="v", cle=None, priorite=4))
    for c in r["verbes"]:
        candidats.append(dict(c, code="c", cle=None, priorite=1, sorte="texte", fin_pos=c["pos"] + len(c["texte"])))
    for c in r["notions"]:
        if c["zone"] == "à retenir":
            candidats.append(dict(c, code="n", cle=c["mot"], priorite=2, sorte="texte", fin_pos=c["pos"] + len(c["texte"])))
    for c in r["vigilances"]:
        if c["zone"] != "à retenir":
            continue   # un « piège » est déjà un encadré de vigilance : y choisir les mots du piège est un jugement
        candidats.append(dict(c, code="v", cle=None, priorite=5, sorte="texte", fin_pos=c["pos"] + len(c["texte"])))
    for c in r["liens"]:
        # « SI / SINON / RÉPÉTER » sont des mots d'algorithme, pas des liens du discours : « Sinon, » seulement en tête de phrase
        if c["texte"].lower() == "sinon" and not (c["texte"] == "Sinon" and source_suit(r, c) == ","):
            continue
        if c["texte"].lower() in LIENS_SURS:
            candidats.append(dict(c, code="l", cle=None, priorite=6, sorte="texte", fin_pos=c["pos"] + len(c["texte"])))

    choisis, pris = [], []
    par_ligne, notions_ligne, consignes_ligne, liens_ligne = (collections.Counter() for _ in range(4))
    vigilances_ecran, vigilances_bloc, notions_bloc = collections.Counter(), collections.Counter(), collections.Counter()
    cles_ecran = collections.defaultdict(set)
    for c in sorted(candidats, key=lambda c: (c["priorite"], c["pos"])):
        v, code = c["visible"], c["code"]
        if any(c["pos"] < f and d < c["fin_pos"] for d, f in pris):
            continue                                              # deux reliefs ne se chevauchent pas
        if par_ligne[v] >= SEUILS["ligne"]:
            continue
        if code == "n" and (notions_ligne[v] >= SEUILS["notions_ligne"] or c["cle"] in cles_ecran[c["ecran_ligne"]]
                            or (c["retenir_ligne"] and notions_bloc[c["retenir_ligne"]] >= SEUILS["cache"])):
            continue
        if code == "c" and consignes_ligne[v] >= SEUILS["consignes_ligne"]:
            continue
        if code == "v" and (vigilances_ecran[c["ecran_ligne"]] >= SEUILS["vigilances_ecran"]
                            or (c["bloc_ligne"] and vigilances_bloc[c["bloc_ligne"]] >= 1)):
            continue
        if code == "l" and liens_ligne[v] >= 1:
            continue
        par_ligne[v] += 1
        if code == "n":
            notions_ligne[v] += 1
            cles_ecran[c["ecran_ligne"]].add(c["cle"])
            if c["retenir_ligne"]:
                notions_bloc[c["retenir_ligne"]] += 1
        elif code == "c":
            consignes_ligne[v] += 1
        elif code == "v":
            vigilances_ecran[c["ecran_ligne"]] += 1
            if c["bloc_ligne"]:
                vigilances_bloc[c["bloc_ligne"]] += 1
        else:
            liens_ligne[v] += 1
        pris.append((c["pos"], c["fin_pos"]))
        choisis.append(c)

    # notions NOUVELLES : la première marque de chaque notion dans la page ; 3 par écran, 7 par séance
    while True:
        vues, par_ecran, par_seance = set(), collections.defaultdict(list), collections.defaultdict(list)
        for c in sorted((c for c in choisis if c["code"] == "n"), key=lambda c: c["pos"]):
            if c["cle"] not in vues:
                vues.add(c["cle"])
                par_ecran[c["ecran_ligne"]].append(c)
                if c["seance_ligne"]:
                    par_seance[c["seance_ligne"]].append(c)
        trop = next((cs for cs in par_ecran.values() if len(cs) > SEUILS["notions_ecran"]), None) \
            or next((cs for cs in par_seance.values() if len(cs) > SEUILS["notions_seance"]), None)
        if not trop:
            break
        a_retirer = max(trop, key=lambda c: (c["priorite"], c["pos"]))   # d'abord une première rencontre, la plus tardive
        choisis = [c for c in choisis if not (c["code"] == "n" and c["cle"] == a_retirer["cle"] and c["pos"] >= a_retirer["pos"]
                                              and c["ecran_ligne"] == a_retirer["ecran_ligne"])]
    return sorted(choisis, key=lambda c: c["pos"])


def source_suit(r, c):
    """Le caractère qui suit un candidat dans la source."""
    return r["source"][c["fin_pos"] if "fin_pos" in c else c["pos"] + len(c["texte"])][:1] if r.get("source") else ""


def ligne_de_la_legende(source):
    """La ligne qui ferme la carte « Avant de commencer » : la légende se pose juste après. 0 si la page n'a pas la carte."""
    m = re.search(r"<section\b[^>]*\bclass\s*=\s*[\"'][^\"']*\btrois-lignes\b", source)
    if not m:
        return 0
    f = source.find("</section>", m.end())
    return source.count("\n", 0, f) + 1 if f != -1 else 0


def geste_vague(args):
    import contextlib
    import io
    import poser_relief
    page = args.page
    with open(page, encoding="utf-8") as f:
        source0 = f.read()
    if re.search(r"\bdata-relief\s*=\s*[\"'][nlvc][\"']", re.sub(r"<script\b.*?</script\s*>|<style\b.*?</style\s*>|<!--.*?-->", "", source0, flags=re.S)):
        if not getattr(args, "completer", False):
            print("%s : déjà reprise (elle porte des reliefs) — une vague ne repasse pas sur une page triée à la main." % os.path.basename(page))
            return 0
        deja_reprise = True
    else:
        deja_reprise = False
    index, fichiers = vocabulaire_pour(page, args.vocabulaire)
    avant = mesurer_html(source0)
    deja = {(e["regle"], e["message"]) for e in avant["ecarts"]}
    r = lire(source0, index)
    choisis = choisir(r, index)
    legende = ligne_de_la_legende(source0)
    if deja_reprise:
        # --completer : le vocabulaire du lot vient d'être écrit (lexique-sequence). On ajoute les notions, et elles seules ;
        # les reliefs déjà posés ne bougent pas, la légende non plus.
        choisis = [c for c in choisis if c["code"] == "n"]
        if "data-relief-legende" in source0:
            legende = 0
    ecartes, essais, neufs, sans_cache = [], 0, [], set()
    while True:
        essais += 1
        with open(page, "w", encoding="utf-8") as f:
            f.write(source0)
        if not choisis:
            break
        caches = sorted({c["retenir_ligne"] for c in choisis if c["code"] == "n" and c["retenir_ligne"]} - sans_cache)
        ns = argparse.Namespace(page=page, vocabulaire=args.vocabulaire, changer="rien", retirer=None, tsv=None, essai=False,
                                coder=["%s=%s" % (c["adresse"], c["code"]) for c in choisis if c["sorte"] == "gras"],
                                envelopper=["%s=%s" % (c["adresse"], c["code"]) for c in choisis if c["sorte"] == "texte"],
                                cacher=["L%d" % n for n in caches], legende_apres=("L%d" % legende) if legende else None)
        tampon = io.StringIO()
        with contextlib.redirect_stdout(tampon), contextlib.redirect_stderr(tampon):
            code = geste_appliquer(ns)
            if code == 0:
                poser_relief.main([page, "--definitions"] + [x for v in (args.vocabulaire or []) for x in ("--vocabulaire", v)])
        if code != 0:
            with open(page, "w", encoding="utf-8") as f:
                f.write(source0)
            print("%s : REFUS de l'application — %s" % (os.path.basename(page), tampon.getvalue().strip().splitlines()[-1][:200]), file=sys.stderr)
            return 1
        with open(page, encoding="utf-8") as f:
            ecrite = f.read()
        apres = mesurer_html(ecrite)
        # le contrôle parle des lignes de la page ÉCRITE : le bloc posé dans l'en-tête et la légende les ont décalées
        en_tete = ecrite.count("\n") - source0.count("\n") - (1 if legende else 0)

        def origine(n):
            n -= en_tete
            return n - 1 if legende and n > legende else n
        neufs = [dict(e, ligne=origine(e["ligne"])) for e in apres["ecarts"] if (e["regle"], e["message"]) not in deja]
        if not neufs or essais > 60:
            break
        e = neufs[0]
        if e["regle"] == "R10" and "sans notion" in e["message"] and e["ligne"] not in sans_cache:
            sans_cache.add(e["ligne"])   # deux encadrés sur une même ligne de la source : le bouton irait au mauvais
            continue
        code_vise = "v" if "vigilance" in e["message"] else ("c" if e["regle"] == "R8" else None)
        if e["regle"] == "R3":
            visés = [c for c in choisis if c["ecran_ligne"] == e["ligne"] and c["code"] == (code_vise or "n")]
        elif e["regle"] == "R9":
            visés = [c for c in choisis if c["seance_ligne"] == e["ligne"] and c["code"] == "n"]
        elif e["regle"] == "R10":
            visés = [c for c in choisis if c["retenir_ligne"] == e["ligne"] and c["code"] == "n"]
        else:
            visés = [c for c in choisis if c["ligne"] == e["ligne"] and (code_vise is None or c["code"] == code_vise)] \
                or [c for c in choisis if abs(c["ligne"] - e["ligne"]) <= 3]
        if not visés:
            break
        perdu = max(visés, key=lambda c: (c["priorite"], c["pos"]))
        ecartes.append((perdu["code"], perdu["texte"], e["regle"]))
        choisis = [c for c in choisis if c is not perdu]
    if neufs:
        with open(page, "w", encoding="utf-8") as f:
            f.write(source0)
        print("%s : NON REPRISE — un écart reste que la vague ne sait pas lever : %s l. %d %s"
              % (os.path.basename(page), neufs[0]["regle"], neufs[0]["ligne"], neufs[0]["message"][:160]), file=sys.stderr)
        return 1
    par_code = collections.defaultdict(list)
    for c in choisis:
        par_code[c["code"]].append(c["texte"] if c["code"] != "n" else c["cle"])
    compte = collections.Counter(c["code"] for c in choisis)
    juger_ = sum(1 for e in r["gras"] if e["position"] == "fil" and not e["bloc"] and e["proposition"] == "?")
    bilan = {"page": page, "lot": nom_lot(page), "vocabulaire": len({v[0] for v in index.values()}) if fichiers else 0,
             "n": compte["n"], "l": compte["l"], "v": compte["v"], "c": compte["c"], "notions": sorted(set(par_code["n"])),
             "vigilances": par_code["v"], "liens": par_code["l"], "verbes": sorted(set(x.lower() for x in par_code["c"])),
             "caches": len({c["retenir_ligne"] for c in choisis if c["code"] == "n" and c["retenir_ligne"]} - sans_cache),
             "contextes": [(c["code"], c["zone"], c["priorite"], re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>?", "", source0[max(0, c["pos"] - 70):c["pos"]])))[-55:]
                            + "【" + c["texte"] + "】" + re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>?", "", source0[c["fin_pos"]:c["fin_pos"] + 60])))[:40])
                           for c in choisis if c["code"] != "c"],
             "legende": bool(legende), "ecartes": ecartes, "a_juger": juger_, "essais": essais,
             "ecarts_avant": len(avant["ecarts"]), "modifiee": bool(choisis)}
    print("%s — n %d · l %d · v %d · c %d · %d « À retenir » à mots cachés · légende %s · %d gras restent à juger%s"
          % (bilan["lot"], bilan["n"], bilan["l"], bilan["v"], bilan["c"], bilan["caches"], "posée" if legende else "ABSENTE (pas de carte d'ouverture)",
             juger_, (" · écartés pour tenir les repères : %d" % len(ecartes)) if ecartes else ""))
    for titre, cle_ in (("notions", "notions"), ("vigilances", "vigilances"), ("liens", "liens"), ("verbes", "verbes")):
        if bilan[cle_]:
            print("   %-10s %s" % (titre, " · ".join(bilan[cle_])[:420]))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(bilan, f, ensure_ascii=False, indent=1)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Audit du gras, propositions de relief, application des décisions.")
    sous = ap.add_subparsers(dest="geste")
    a = sous.add_parser("audit")
    a.add_argument("chemins", nargs="+")
    a.add_argument("--motif", default="sequence*.html")
    a.add_argument("--json")
    a.add_argument("--md", help="écrire les tableaux de l'audit (Markdown)")
    a.add_argument("--suivi", help="écrire ou mettre à jour le suivi (la colonne « État » est gardée)")
    p = sous.add_parser("proposer")
    p.add_argument("page")
    p.add_argument("--vocabulaire", action="append")
    p.add_argument("--tsv")
    p.add_argument("--seulement", help="n'afficher que ces propositions, par exemple « nvc? »")
    x = sous.add_parser("appliquer")
    x.add_argument("page")
    x.add_argument("--vocabulaire", action="append")
    x.add_argument("--changer", help='décisions qui corrigent la proposition : "12=n 13=- 14== 20-25=-" ; "rien" garde tous les gras listés')
    x.add_argument("--envelopper", action="append", help='coder un mot qui n\'est pas en gras : "L1234:donc=l"')
    x.add_argument("--retirer", action="append", help='retirer un gras hors liste (parmi les trois premiers mots d\'une ligne) : "L3120:types"')
    x.add_argument("--coder", action="append", help='coder un gras tel qu\'il est, où qu\'il soit dans sa ligne : "L3436:tracer=n"')
    x.add_argument("--cacher", nargs="*", help="lignes des encadrés « À retenir » qui reçoivent les mots cachés : L3367 L3470")
    x.add_argument("--legende-apres", dest="legende_apres", help="poser l'emplacement de la légende après cette ligne : L3003")
    x.add_argument("--tsv", help="écrire le relevé des décisions")
    x.add_argument("--essai", action="store_true", help="tout vérifier, ne rien écrire")
    w = sous.add_parser("vague")
    w.add_argument("page")
    w.add_argument("--vocabulaire", action="append")
    w.add_argument("--json", help="écrire le bilan de la page")
    w.add_argument("--completer", action="store_true",
                   help="sur une page déjà reprise : ajouter les notions d'un vocabulaire neuf, et elles seules")
    args = ap.parse_args(argv)
    if not args.geste:
        ap.print_help(sys.stderr)
        return 2
    try:
        return {"audit": geste_audit, "proposer": geste_proposer, "appliquer": geste_appliquer, "vague": geste_vague}[args.geste](args)
    except OSError as e:
        print("Lecture impossible : %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
