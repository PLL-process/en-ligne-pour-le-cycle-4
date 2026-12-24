#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""controle_relief.py — les mots en relief d'une page élève : peu, courts, codés, définis.

LE CONSTAT
----------
Un relief n'aide que s'il est rare : dans l'étude de Lorch, Lorch et Klusewitz (1995), souligner les phrases
cibles améliore leur rappel, souligner en plus la moitié du reste ramène au niveau d'un texte sans rien.
Mesure du 23/12/2026 sur la séquence modèle (5e_C3.1) : 506 passages en gras, sans qu'aucun dise pourquoi il
l'est (titre de bloc, repère de ligne, notion, libellé d'un logiciel, insistance). Ce contrôle mesure le relief
CODÉ (attribut data-relief) et compte, à part, le gras qui ne l'est pas. Skill : mots-en-relief.

PÉRIMÈTRE (un contrôle déclare ce qu'il regarde — règle n°47 du dépôt en-ligne-pour-le-cycle-4)
-----------------------------------------------------------------------------------------------
Pages lues : celles qu'on lui donne (fichiers, ou dossiers avec --motif). Python 3, bibliothèque standard, aucun
réseau. Texte lu : celui que l'élève peut lire, replié ou non ; ni script, ni style, ni SVG, ni menu déroulant.
Le code (pre, code, kbd, samp) n'est pas compté : il a ses propres couleurs.
Découpage : page → séance (.seance-panel ou role="tabpanel") → écran (section, article, .card, .exercice,
.activite, .mission-ecran, .etape, li d'une ol.etapes) → ligne de lecture (p, li, td, dd, légende, etc. ; un <br> ouvre une nouvelle ligne).
Une zone data-relief-zone="aucun" (évaluation, sujet blanc) n'est pas mesurée : son relief est éteint.

Mesuré, donc établi — un ÉCART :
  R1  relief trop long : plus de 4 mots pour une notion (n) ou une vigilance (v), 3 pour un lien logique (l),
      2 pour une consigne (c) ; ou relief vide.
  R2  trop de reliefs dans une ligne de lecture : plus de 3, ou plus de 2 notions.
  R3  trop de relief dans un écran : plus de 10 % de ses mots (écrans d'au moins 40 mots), plus de 3 notions
      nouvelles, ou plus de 2 vigilances.
  R4  notion sans définition (data-def absent ou vide) : elle a la forme d'un mot qui s'ouvre et ne s'ouvre pas.
      Une notion data-relief-renvoi prend la définition de la même notion ailleurs dans la page (bloc écrit par un
      outil) : écart seulement si aucune ne la définit.
  R5  même notion marquée deux fois dans le même écran — sauf le mot-clé déclaré de la séquence (data-relief-cle :
      le mot du programme, marqué partout où il s'enseigne ; plus de deux mots-clés dans une page : à juger, J5).
  R6  relief mal placé : dans un titre, un bouton, un lien, un résumé de volet, une barre de navigation, une
      proposition de QCM (le relief y soufflerait la réponse), du code, ou dans un autre relief.
  R7  code inconnu : data-relief ne vaut ni n, ni l, ni v, ni c.
  R8  plus de 2 consignes (c) dans une même ligne de lecture : une consigne, un verbe.
  R9  plus de 7 notions nouvelles dans une séance (écart si la page a des séances ; à juger sinon).
  R10 zone de mots cachés (data-relief-cache) sans notion, ou avec plus de 7 notions.
  R11 relief hors code : <u> ou <mark> sans data-relief (un soulignement ou un surlignage que le code ne connaît pas).

Relevé, À JUGER par un humain (jamais un refus) :
  J1  notion jamais reprise dans la page après son premier relief (sert-elle l'objectif ?).
  J2  notion déjà écrite plus haut sans relief (le relief va à la première rencontre).
  J3  gras non codé dans le fil du texte : <b> ou <strong> sans data-relief, hors repère de tête de ligne (dans les
      trois premiers mots, règle n°307), hors titre, bouton, lien, en-tête ou légende. Compté, cité, jamais refusé.
  J4  italiques (<i>, <em> sans classe) : comptés (guide de la British Dyslexia Association : les éviter).

Non mesuré : le choix des mots (indispensable à l'objectif ou non), la justesse d'une définition, le rendu à
l'écran (regarder la page à 390 px et à l'impression), le relief posé par un script.

    python3 controle_relief.py <page.html> […]            # le relevé, page par page
    python3 controle_relief.py <dossier> --motif 'sequence*.html'
    python3 controle_relief.py <page.html> --strict       # code 1 s'il reste un écart (pages d'un lot)
    python3 controle_relief.py <page.html> --json

CODES DE SORTIE (n°299) : 0 mesure faite · 1 écart (avec --strict seulement) · 2 erreur d'usage, ou aucune page lue.
Règle en essai : sans --strict, le script ne refuse rien (n°277 : un contrôle se trompe dans les deux sens).
"""
import argparse
import fnmatch
import html.parser
import json
import os
import re
import sys
import unicodedata

CODES = {"n": "notion", "l": "lien logique", "v": "vigilance", "c": "consigne"}
MOTS_MAX = {"n": 4, "l": 3, "v": 4, "c": 2}
SEUILS = {"part": 10.0, "ligne": 3, "notions_ligne": 2, "notions_ecran": 3, "vigilances_ecran": 2,
          "consignes_ligne": 2, "notions_seance": 7, "cache": 7, "ecran_min": 40}

MUETTES = {"script", "style", "template", "noscript", "svg", "head", "title", "math", "select", "textarea",
           "iframe", "object", "audio", "video", "canvas"}
CODE = {"pre", "code", "kbd", "samp"}
VIDES = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
TITRES = {"h1", "h2", "h3", "h4", "h5", "h6"}
LIGNES = TITRES | {"p", "li", "td", "th", "dd", "dt", "figcaption", "label", "summary", "blockquote", "caption",
                   "legend", "button", "option"}
REPLIS = {"div", "section", "article", "aside", "main", "body", "details", "figure", "nav", "header", "footer",
          "form", "fieldset"}
INTERDITS = TITRES | {"button", "summary", "nav", "label"}
STRUCTURE = INTERDITS | {"th", "dt", "caption", "legend", "figcaption"}
CLASSES_ECRAN = re.compile(r"(?:^|\s)(card|exercice|activite|activité|mission-ecran|etape|étape)(?:\s|$)", re.I)
# Fermetures implicites : <p> ferme le <p> ouvert, <li> le <li> de la même liste, etc.
FERME = {"p": ({"p"}, {"div", "section", "article", "li", "td", "th", "blockquote", "body", "details", "aside",
                       "figure", "dd", "form", "fieldset", "main"}),
         "li": ({"li"}, {"ul", "ol"}), "dt": ({"dt", "dd"}, {"dl"}), "dd": ({"dt", "dd"}, {"dl"}),
         "td": ({"td", "th"}, {"tr", "table"}), "th": ({"td", "th"}, {"tr", "table"}),
         "tr": ({"tr", "td", "th"}, {"table", "tbody", "thead", "tfoot"}), "option": ({"option"}, {"select"})}
MOT = re.compile(r"[0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+(?:[’'\-][0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+)*")
ELISIONS = {"l", "d", "n", "s", "j", "c", "m", "t", "qu", "jusqu", "lorsqu", "puisqu"}


def jetons(texte):
    """Les mots d'un texte, ramenés à une forme comparable : sans accent, sans élision, sans s ni x final."""
    sortie = []
    for mot in MOT.findall(texte):
        for bout in re.split(r"[’']", mot):
            b = "".join(c for c in unicodedata.normalize("NFKD", bout.lower()) if not unicodedata.combining(c))
            b = b.replace("œ", "oe")
            if not b or b in ELISIONS:
                continue
            if len(b) > 3 and b[-1] in "sx":
                b = b[:-1]
            sortie.append(b)
    return sortie


def pl(n, singulier, pluriel=None):
    """« 1 mot », « 3 mots » : le nombre et son nom accordé."""
    return "%d %s" % (n, singulier if n < 2 else (pluriel or singulier + "s"))


def propre(texte, limite=60):
    t = re.sub(r"\s+", " ", texte).strip()
    return t if len(t) <= limite else t[:limite - 1].rstrip() + "…"


class Zone:
    """Une séance, un écran, une ligne de lecture ou une zone de mots cachés."""

    def __init__(self, sorte, balise, ligne, nom=""):
        self.sorte, self.balise, self.ligne, self.nom = sorte, balise, ligne, nom
        self.mots = 0          # mots lus dans la zone
        self.mots_relief = 0   # dont mots en relief
        self.fil = 0           # mots depuis le début de la ligne visible (remis à zéro par <br>)
        self.segment = 0       # numéro de la ligne visible dans le bloc (un <br> en ouvre une nouvelle)
        self.reliefs = []
        self.titre = ""


class Marque:
    """Un relief codé, un gras sans code, ou un relief hors code."""

    def __init__(self, sorte, balise, attrs, ligne, cadre):
        self.sorte, self.balise, self.attrs, self.ligne = sorte, balise, attrs, ligne
        self.code = (attrs.get("data-relief") or "").strip()
        self.texte = ""
        self.nb = 0
        self.unite, self.ecran, self.seance, self.cache = cadre["unite"], cadre["ecran"], cadre["seance"], cadre["cache"]
        self.interdit, self.dans_code, self.imbrique = cadre["interdit"], cadre["code"], cadre["relief"] is not None
        self.structure = cadre["structure"]
        self.avant = cadre["unite"].fil
        self.segment = cadre["unite"].segment
        self.debut = None      # indice du premier jeton dans la page
        self.cle = ()


class Lecteur(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        page = Zone("ecran", "(page)", 0, "hors écran")
        racine = Zone("ligne", "(page)", 0)
        self.pile = [{"balise": "(racine)", "muet": False, "code": False, "eteint": False, "unite": racine,
                      "ecran": page, "seance": None, "cache": None, "relief": None, "gras": None, "sauvage": None,
                      "interdit": None, "structure": False, "titre_de": None, "a_soi": []}]
        self.jetons = []       # [forme, relief n ou None] dans l'ordre de la page
        self.reliefs, self.gras, self.sauvages = [], [], []
        self.ecrans, self.unites, self.seances, self.caches = [page], [racine], [], []
        self.italiques = 0
        self.eteints = 0

    # -- pile ---------------------------------------------------------------------------------------------
    def _fermer_jusqua(self, indice):
        while len(self.pile) > indice:
            cadre = self.pile.pop()
            for marque in cadre["a_soi"]:
                marque.texte = propre(marque.texte, 200)
            if cadre["balise"] in LIGNES and len(self.pile) > 0:
                self.pile[-1]["unite"].fil = 0   # ce qui suit un paragraphe commence une nouvelle ligne

    def _fermeture_implicite(self, balise):
        if balise not in FERME:
            return
        cibles, bornes = FERME[balise]
        for i in range(len(self.pile) - 1, 0, -1):
            b = self.pile[i]["balise"]
            if b in cibles:
                self._fermer_jusqua(i)
                return
            if b in bornes:
                return

    def handle_starttag(self, balise, attrs):
        a = {k: (v or "") for k, v in attrs}
        if balise in VIDES:
            if balise == "br":
                self.pile[-1]["unite"].fil = 0
                self.pile[-1]["unite"].segment += 1
            return
        self._fermeture_implicite(balise)
        parent = self.pile[-1]
        cls = a.get("class", "")
        jetons_cls = set(cls.lower().split())
        ligne = self.getpos()[0]
        cadre = dict(parent)
        cadre.update(balise=balise, a_soi=[])
        cadre["muet"] = parent["muet"] or balise in MUETTES
        cadre["code"] = parent["code"] or balise in CODE
        cadre["eteint"] = parent["eteint"] or a.get("data-relief-zone", "").strip().lower() == "aucun"
        if "seance-panel" in jetons_cls or a.get("role") == "tabpanel":
            cadre["seance"] = Zone("seance", balise, ligne, a.get("aria-label") or a.get("id") or "séance %d" % (len(self.seances) + 1))
            self.seances.append(cadre["seance"])
        etape = balise == "li" and parent["balise"] == "ol" and "etapes" in parent.get("classes", ())
        if balise in ("section", "article") or (balise == "div" and CLASSES_ECRAN.search(cls)) or etape:
            cadre["ecran"] = Zone("ecran", balise, ligne, a.get("aria-label") or a.get("id") or "")
            self.ecrans.append(cadre["ecran"])
        if balise in LIGNES or balise in REPLIS:
            cadre["unite"] = Zone("ligne", balise, ligne)
            self.unites.append(cadre["unite"])
        if "data-relief-cache" in a:
            cadre["cache"] = Zone("cache", balise, ligne)
            self.caches.append(cadre["cache"])
        if balise in TITRES and not cadre["ecran"].titre:
            cadre["titre_de"] = cadre["ecran"]
        cadre["classes"] = jetons_cls
        porte_code = "data-relief" in a
        if not cadre["muet"] and not cadre["eteint"]:
            if porte_code:
                marque = Marque("relief", balise, a, ligne, parent)
                marque.dans_code = cadre["code"]
                marque.cache = cadre["cache"]
                self.reliefs.append(marque)
                cadre["a_soi"].append(marque)
                if parent["relief"] is None:
                    cadre["relief"] = marque
                    marque.unite.reliefs.append(marque)
                    marque.ecran.reliefs.append(marque)
            elif balise in ("b", "strong") and parent["relief"] is None and parent["gras"] is None:
                marque = Marque("gras", balise, a, ligne, parent)
                self.gras.append(marque)
                cadre["a_soi"].append(marque)
                cadre["gras"] = marque
            elif balise in ("u", "mark") and parent["relief"] is None:
                marque = Marque("sauvage", balise, a, ligne, parent)
                self.sauvages.append(marque)
                cadre["a_soi"].append(marque)
                cadre["sauvage"] = marque
            elif balise in ("i", "em") and not cls:
                self.italiques += 1
        elif porte_code and cadre["eteint"] and not cadre["muet"]:
            self.eteints += 1
        # ce qui interdit un relief À L'INTÉRIEUR (le relief lui-même peut être un lien vers le lexique)
        if balise in INTERDITS or (balise == "a" and "href" in a and not porte_code) or "qcm-option" in jetons_cls:
            cadre["interdit"] = {"label": "une proposition ou une étiquette de champ", "nav": "une barre de navigation",
                                 "a": "un lien", "button": "un bouton", "summary": "un résumé de volet"}.get(
                                     balise, "un titre" if balise in TITRES else "une proposition de QCM")
        cadre["structure"] = parent["structure"] or balise in STRUCTURE or (balise == "a" and "href" in a) \
            or bool({"btn", "badge", "etiquette", "pastille"} & jetons_cls)
        self.pile.append(cadre)

    def handle_endtag(self, balise):
        if balise in VIDES:
            return
        for i in range(len(self.pile) - 1, 0, -1):
            if self.pile[i]["balise"] == balise:
                self._fermer_jusqua(i)
                return

    def handle_data(self, data):
        cadre = self.pile[-1]
        if cadre["muet"] or cadre["code"]:
            if cadre["code"] and not cadre["muet"] and cadre["relief"] is not None:
                cadre["relief"].texte += data   # pour citer le relief posé dans du code (R6)
            return
        if cadre["titre_de"] is not None:
            cadre["titre_de"].titre = propre(cadre["titre_de"].titre + " " + data, 50)
        mots = MOT.findall(data)
        relief, gras, sauvage = cadre["relief"], cadre["gras"], cadre["sauvage"]
        for marque in (relief, gras, sauvage):
            if marque is not None:
                marque.texte += data
                marque.nb += len(mots)
        if not mots:
            return
        if relief is not None and relief.debut is None:
            relief.debut = len(self.jetons)
        suivi = relief if (relief is not None and relief.code == "n") else None
        for j in jetons(data):
            self.jetons.append((j, suivi))
        if cadre["eteint"]:
            return
        n = len(mots)
        cadre["unite"].mots += n
        cadre["unite"].fil += n
        cadre["ecran"].mots += n
        if cadre["seance"] is not None:
            cadre["seance"].mots += n
        if relief is not None:
            cadre["ecran"].mots_relief += n

    def close(self):
        super().close()
        self._fermer_jusqua(1)


def occurrences(suite, cle):
    k = len(cle)
    if not k:
        return []
    premier = cle[0]
    return [i for i in range(len(suite) - k + 1) if suite[i] == premier and tuple(suite[i:i + k]) == cle]


def mesurer_html(source, seuils=None, mots_max=None):
    """Le relevé d'une page : dict {reliefs, ecarts, a_juger, notions, gras, …}. Ne lit aucun fichier."""
    s = dict(SEUILS)
    s.update(seuils or {})
    mm = dict(MOTS_MAX)
    mm.update(mots_max or {})
    lecteur = Lecteur()
    lecteur.feed(source)
    lecteur.close()
    ecarts, a_juger = [], []

    def ecart(regle, ligne, message):
        ecarts.append({"regle": regle, "ligne": ligne, "message": message})

    def juger(regle, ligne, message):
        a_juger.append({"regle": regle, "ligne": ligne, "message": message})

    def nom_ecran(z):
        return "« %s »" % (z.titre or z.nom) if (z.titre or z.nom) else "ligne %d" % z.ligne

    reliefs = [m for m in lecteur.reliefs]
    comptes = {c: 0 for c in CODES}
    for m in reliefs:
        cite = "« %s »" % propre(m.texte)
        if m.code not in CODES:
            ecart("R7", m.ligne, "code inconnu data-relief=\"%s\" : %s (n, l, v ou c)" % (m.code, cite))
            continue
        comptes[m.code] += 1
        if m.dans_code:
            ecart("R6", m.ligne, "relief dans du code : %s (le code a ses propres couleurs)" % cite)
            continue
        if m.nb == 0:
            ecart("R1", m.ligne, "relief vide (%s)" % CODES[m.code])
        elif m.nb > mm[m.code]:
            ecart("R1", m.ligne, "%s : %d mots, %d au plus — %s"
                  % ("lien logique trop long" if m.code == "l" else CODES[m.code] + " trop longue", m.nb, mm[m.code], cite))
        if m.imbrique:
            ecart("R6", m.ligne, "relief dans un autre relief : %s" % cite)
        elif m.interdit:
            ecart("R6", m.ligne, "relief dans %s : %s" % (m.interdit, cite))
        if m.code == "n":
            m.cle = tuple(jetons(m.attrs.get("data-terme") or m.texte))

    # R4 — une notion s'ouvre sur une définition : la sienne, ou celle de la même notion ailleurs dans la page (renvoi)
    definies = {m.cle for m in reliefs if m.code == "n" and getattr(m, "cle", None) and m.attrs.get("data-def", "").strip()}
    for m in reliefs:
        if m.code != "n" or not hasattr(m, "cle") or m.attrs.get("data-def", "").strip():
            continue
        cite = "« %s »" % propre(m.texte)
        if "data-relief-renvoi" in m.attrs:
            if m.cle not in definies:
                ecart("R4", m.ligne, "renvoi sans définition dans la page (data-relief-renvoi) : %s — aucune autre notion « %s » n'est définie"
                      % (cite, " ".join(m.cle)))
        else:
            ecart("R4", m.ligne, "notion sans définition (data-def) : %s" % cite)

    valides = [m for m in reliefs if m.code in CODES and not m.imbrique]

    # R2, R8 — par ligne de lecture
    lignes_lues = []
    for u in lecteur.unites:
        par_segment = {}
        for m in u.reliefs:
            if m.code in CODES:
                par_segment.setdefault(m.segment, []).append(m)
        lignes_lues.extend((u, rs) for _, rs in sorted(par_segment.items()))
    for u, rs in lignes_lues:
        if len(rs) > s["ligne"]:
            ecart("R2", rs[0].ligne, "%d reliefs dans une même ligne de lecture (%d au plus) : %s"
                  % (len(rs), s["ligne"], ", ".join("« %s »" % propre(m.texte, 24) for m in rs)))
        notions = [m for m in rs if m.code == "n"]
        if len(notions) > s["notions_ligne"]:
            ecart("R2", rs[0].ligne, "%d notions dans une même ligne de lecture (%d au plus) : %s"
                  % (len(notions), s["notions_ligne"], ", ".join("« %s »" % propre(m.texte, 24) for m in notions)))
        consignes = [m for m in rs if m.code == "c"]
        if len(consignes) > s["consignes_ligne"]:
            ecart("R8", rs[0].ligne, "%d consignes marquées dans une même ligne (%d au plus) : %s"
                  % (len(consignes), s["consignes_ligne"], ", ".join("« %s »" % propre(m.texte, 24) for m in consignes)))

    # notions : première rencontre, reprises
    suite = [j for j, _ in lecteur.jetons]
    notions = {}
    for m in valides:
        if m.code == "n" and m.cle:
            notions.setdefault(m.cle, []).append(m)
    table = []
    for cle, marques in notions.items():
        premiere = marques[0]
        occ = occurrences(suite, cle)
        debut = premiere.debut if premiere.debut is not None else 0
        avant = [i for i in occ if i < debut and lecteur.jetons[i][1] is None]
        apres = [i for i in occ if i >= debut + len(cle)]
        table.append({"notion": propre(premiere.attrs.get("data-terme") or premiere.texte), "ligne": premiere.ligne,
                      "ecran": (premiere.ecran.titre or premiere.ecran.nom), "definie": bool(premiere.attrs.get("data-def", "").strip()),
                      "reliefs": len(marques), "reprises": len(apres), "avant": len(avant)})
        if not apres:
            juger("J1", premiere.ligne, "notion jamais reprise ensuite dans la page : « %s »" % table[-1]["notion"])
        if avant:
            juger("J2", premiere.ligne, "« %s » est écrit %d fois plus haut sans relief : le relief va à la première rencontre"
                  % (table[-1]["notion"], len(avant)))

    # R3, R5 — par écran
    nouvelles_par_ecran, nouvelles_par_seance = {}, {}
    for cle, marques in notions.items():
        p = marques[0]
        nouvelles_par_ecran.setdefault(id(p.ecran), []).append(p)
        nouvelles_par_seance.setdefault(id(p.seance), []).append(p)
    for z in lecteur.ecrans:
        rs = [m for m in z.reliefs if m.code in CODES]
        if not rs:
            continue
        if z.mots >= s["ecran_min"]:
            part = 100.0 * z.mots_relief / z.mots
            if part > s["part"]:
                ecart("R3", z.ligne, "%.0f %% des mots de l'écran %s sont en relief (%d sur %d ; %.0f %% au plus)"
                      % (part, nom_ecran(z), z.mots_relief, z.mots, s["part"]))
        neuves = nouvelles_par_ecran.get(id(z), [])
        if len(neuves) > s["notions_ecran"]:
            ecart("R3", z.ligne, "%d notions nouvelles dans l'écran %s (%d au plus) : %s"
                  % (len(neuves), nom_ecran(z), s["notions_ecran"], ", ".join("« %s »" % propre(m.texte, 24) for m in neuves)))
        vigilances = [m for m in rs if m.code == "v"]
        if len(vigilances) > s["vigilances_ecran"]:
            ecart("R3", z.ligne, "%d vigilances dans l'écran %s (%d au plus) : à force d'alerter, plus rien n'alerte"
                  % (len(vigilances), nom_ecran(z), s["vigilances_ecran"]))
        vues = {}
        for m in rs:
            # le mot-clé déclaré de la séquence (data-relief-cle) se marque partout où il s'enseigne : R5 ne le compte pas
            if m.code == "n" and m.cle and "data-relief-cle" not in m.attrs:
                vues.setdefault(m.cle, []).append(m)
        for cle, ms in vues.items():
            if len(ms) > 1:
                ecart("R5", ms[1].ligne, "« %s » est marqué %d fois dans l'écran %s : une fois suffit"
                      % (propre(ms[0].texte, 30), len(ms), nom_ecran(z)))

    # R9 — par séance
    if lecteur.seances:
        for z in lecteur.seances:
            neuves = nouvelles_par_seance.get(id(z), [])
            if len(neuves) > s["notions_seance"]:
                ecart("R9", z.ligne, "%d notions nouvelles dans la séance « %s » (%d au plus)" % (len(neuves), z.nom, s["notions_seance"]))
    elif len(notions) > s["notions_seance"]:
        juger("R9", 0, "%d notions dans la page (repère : %d par séance ; la page n'a pas de séances)" % (len(notions), s["notions_seance"]))

    # R10 — zones de mots cachés
    for z in lecteur.caches:
        dedans = [m for m in valides if m.code == "n" and m.cache is z]
        if not dedans:
            ecart("R10", z.ligne, "zone de mots cachés sans notion (data-relief=\"n\")")
        elif len(dedans) > s["cache"]:
            ecart("R10", z.ligne, "%d mots à retrouver dans une zone de mots cachés (%d au plus)" % (len(dedans), s["cache"]))

    # R11 — relief hors code
    for m in lecteur.sauvages:
        if m.nb:
            ecart("R11", m.ligne, "<%s> sans code : « %s » — à coder (n, l, v, c) ou à retirer" % (m.balise, propre(m.texte)))

    # J3 — gras non codé
    total = sum(z.mots for z in lecteur.ecrans)
    tete = structure = fil = mots_fil = mots_gras = 0
    exemples = []
    for g in lecteur.gras:
        if not g.nb:
            continue
        mots_gras += g.nb
        if g.structure or g.interdit:
            structure += 1
        elif g.avant < 3:
            tete += 1
        else:
            fil += 1
            mots_fil += g.nb
            if len(exemples) < 8:
                exemples.append("l. %d « %s »" % (g.ligne, propre(g.texte, 32)))
    if fil:
        juger("J3", 0, "%s sans code dans le fil du texte (%s) : %s" % (pl(fil, "gras", "gras"), pl(mots_fil, "mot"), " · ".join(exemples)))
    cles_declarees = {m.cle for m in valides if m.code == "n" and getattr(m, "cle", None) and "data-relief-cle" in m.attrs}
    if len(cles_declarees) > 2:
        juger("J5", 0, "%d mots-clés déclarés (data-relief-cle) : %s — un ou deux par séquence, sinon plus rien n'est particulier"
              % (len(cles_declarees), ", ".join("« %s »" % " ".join(c) for c in sorted(cles_declarees))))
    if lecteur.italiques:
        juger("J4", 0, "%s (<i>, <em>) : à éviter pour les élèves qui lisent mal" % pl(lecteur.italiques, "italique"))

    ecarts.sort(key=lambda e: (e["ligne"], e["regle"]))
    mots_relief = sum(z.mots_relief for z in lecteur.ecrans)
    return {"mots": total, "reliefs": comptes, "nb_reliefs": sum(comptes.values()), "mots_relief": mots_relief,
            "part_relief": round(100.0 * mots_relief / total, 2) if total else 0.0, "eteints": lecteur.eteints,
            "notions": sorted(table, key=lambda t: t["ligne"]), "ecarts": ecarts, "a_juger": a_juger,
            "gras": {"elements": tete + structure + fil, "mots": mots_gras, "tete_de_ligne": tete, "structure": structure,
                     "fil_du_texte": fil, "mots_fil": mots_fil,
                     "part_mots": round(100.0 * mots_gras / total, 2) if total else 0.0},
            "italiques": lecteur.italiques}


def mesurer(chemin, seuils=None, mots_max=None):
    with open(chemin, encoding="utf-8", errors="replace") as f:
        r = mesurer_html(f.read(), seuils, mots_max)
    r["page"] = chemin
    return r


def lisible(r, detail):
    c = r["reliefs"]
    lignes = ["%s" % r["page"],
              "  %s (n %d · l %d · v %d · c %d) pour %s — %s %% du texte en relief"
              % (pl(r["nb_reliefs"], "relief"), c["n"], c["l"], c["v"], c["c"], pl(r["mots"], "mot lu", "mots lus"),
                 ("%.1f" % r["part_relief"]).replace(".", ","))]
    if r["eteints"]:
        lignes.append("  %s dans une zone éteinte (data-relief-zone=\"aucun\"), non mesuré%s"
                      % (pl(r["eteints"], "relief"), "s" if r["eteints"] > 1 else ""))
    for e in r["ecarts"]:
        lignes.append("  ✘ %-3s l. %-5d %s" % (e["regle"], e["ligne"], e["message"]))
    if not r["ecarts"]:
        lignes.append("  ✔ aucun écart" if r["nb_reliefs"] else "  — aucun relief codé dans cette page")
    for j in r["a_juger"]:
        lignes.append("  ? %-3s %s%s" % (j["regle"], ("l. %d " % j["ligne"]) if j["ligne"] else "", j["message"]))
    g = r["gras"]
    if g["elements"]:
        lignes.append("  gras sans code : %s, %s (%s %% du texte) — %d en tête de ligne (repères), %d dans des titres, "
                      "boutons ou légendes, %d dans le fil du texte"
                      % (pl(g["elements"], "passage"), pl(g["mots"], "mot"), ("%.1f" % g["part_mots"]).replace(".", ","),
                         g["tete_de_ligne"], g["structure"], g["fil_du_texte"]))
    if detail and r["notions"]:
        lignes.append("  notions :")
        for t in r["notions"]:
            lignes.append("    l. %-5d %-28s %s · %s%s"
                          % (t["ligne"], t["notion"], "définie" if t["definie"] else "SANS définition",
                             "reprise %d fois" % t["reprises"] if t["reprises"] else "jamais reprise",
                             " · écrite %d fois avant" % t["avant"] if t["avant"] else ""))
    return "\n".join(lignes)


def pages_de(chemins, motif):
    trouvees = []
    for c in chemins:
        if os.path.isdir(c):
            for racine, dossiers, fichiers in os.walk(c):
                dossiers[:] = sorted(d for d in dossiers if not d.startswith((".", "_archive")) and d != "node_modules")
                for f in sorted(fichiers):
                    if f.lower().endswith((".html", ".htm")) and fnmatch.fnmatch(f, motif):
                        trouvees.append(os.path.join(racine, f))
        elif os.path.isfile(c):
            trouvees.append(c)
    return trouvees


def main(argv=None):
    ap = argparse.ArgumentParser(description="Mesure les mots en relief (data-relief) d'une page élève.",
                                 epilog="Codes de sortie : 0 mesure faite · 1 écart (avec --strict) · 2 usage ou aucune page lue.")
    ap.add_argument("chemins", nargs="*", help="pages HTML ou dossiers")
    ap.add_argument("--motif", default="*.html", help="dans un dossier, les pages à lire (défaut : *.html)")
    ap.add_argument("--strict", action="store_true", help="code 1 s'il reste un écart")
    ap.add_argument("--detail", action="store_true", help="la table des notions, page par page")
    ap.add_argument("--muet", action="store_true", help="le résumé seul")
    ap.add_argument("--json", action="store_true", help="le relevé en JSON")
    ap.add_argument("--part", type=float, default=SEUILS["part"], help="part de mots en relief par écran, en %% (défaut 10)")
    ap.add_argument("--mots", type=int, default=MOTS_MAX["n"], help="mots au plus dans une notion ou une vigilance (défaut 4)")
    ap.add_argument("--par-ligne", type=int, default=SEUILS["ligne"], help="reliefs au plus par ligne de lecture (défaut 3)")
    ap.add_argument("--notions-ecran", type=int, default=SEUILS["notions_ecran"], help="notions nouvelles au plus par écran (défaut 3)")
    ap.add_argument("--notions-seance", type=int, default=SEUILS["notions_seance"], help="notions nouvelles au plus par séance (défaut 7)")
    try:
        args = ap.parse_args(argv)
    except SystemExit as e:
        return 0 if e.code == 0 else 2
    if not args.chemins:
        ap.print_usage(sys.stderr)
        return 2
    pages = pages_de(args.chemins, args.motif)
    if not pages:
        print("Aucune page lue.", file=sys.stderr)
        return 2
    seuils = {"part": args.part, "ligne": args.par_ligne, "notions_ecran": args.notions_ecran, "notions_seance": args.notions_seance}
    mots_max = {"n": args.mots, "v": args.mots}
    resultats, illisibles = [], 0
    for p in pages:
        try:
            resultats.append(mesurer(p, seuils, mots_max))
        except OSError as e:
            illisibles += 1
            print("Illisible : %s (%s)" % (p, e), file=sys.stderr)
    if not resultats:
        return 2
    n_ecarts = sum(len(r["ecarts"]) for r in resultats)
    if args.json:
        print(json.dumps(resultats, ensure_ascii=False, indent=1))
    else:
        if not args.muet:
            for r in resultats:
                print(lisible(r, args.detail))
                print()
        codees = [r for r in resultats if r["nb_reliefs"]]
        gras = sum(r["gras"]["elements"] for r in resultats)
        fil = sum(r["gras"]["fil_du_texte"] for r in resultats)
        avec_ecart = sum(1 for r in resultats if r["ecarts"])
        print("Relief — %s, %d avec un relief codé · %s · %s · gras sans code : %s, dont %d dans le fil du texte"
              % (pl(len(resultats), "page lue", "pages lues"), len(codees), pl(sum(r["nb_reliefs"] for r in resultats), "relief"),
                 "%s dans %s" % (pl(n_ecarts, "écart"), pl(avec_ecart, "page")) if n_ecarts else "aucun écart",
                 pl(gras, "passage"), fil))
    return 1 if (args.strict and n_ecarts) else 0


if __name__ == "__main__":
    sys.exit(main())
