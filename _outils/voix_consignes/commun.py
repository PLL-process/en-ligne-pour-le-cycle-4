# -*- coding: utf-8 -*-
"""Voix des consignes (règle d'or n°379, en essai depuis le 05/12/2026) — ce que partagent `extraire.py`, `generer.py`
et `poser.py`. Python 3, bibliothèque standard seulement.

Une consigne est un élément dont un jeton de classe est `consigne`, commence par `consigne` ou finit par `-consigne`
(comme `controle_voix_consignes.py` et `controle_consignes_a_la_ligne.py`) ; une consigne rangée dans une autre ne
compte qu'une fois. Son identifiant est l'empreinte de son texte : « c » + les 10 premiers caractères du SHA-1 du texte
lu (balises ôtées, espaces réduits). Une consigne qui change de texte change donc d'identifiant : sa voix ancienne ne
peut plus être jouée par erreur, et la nouvelle reste à produire.
"""
import hashlib
import html
import html.parser
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
OUTILS = os.path.dirname(ICI)
RACINE = os.path.dirname(OUTILS)
sys.path.insert(0, OUTILS)
import controle_voix_consignes as controle  # noqa: E402  (même sélection de pages, même définition d'une consigne)

DOSSIER_VOIX = "voix"
FICHE = "consignes.json"
EXTENSIONS = (".ogg", ".mp3")
MUETTES = {"script", "style", "template", "noscript", "svg", "pre", "textarea", "button", "select", "option"}
VIDES = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
COUPURES = {"p", "li", "br", "div", "td", "th", "h2", "h3", "h4", "h5", "dt", "dd", "label", "legend", "tr"}


def propre(texte):
    texte = html.unescape(texte).replace(" ", " ").replace(" ", " ")
    return re.sub(r"\s+", " ", texte).strip()


def identifiant(texte):
    return "c" + hashlib.sha1(propre(texte).encode("utf-8")).hexdigest()[:10]


class Releveur(html.parser.HTMLParser):
    """Relève chaque consigne de premier niveau : son texte lu et la position de la fin de sa balise ouvrante (là où se
    pose le bouton)."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.source = source
        self.lignes = [0]
        for m in re.finditer("\n", source):
            self.lignes.append(m.end())
        self.pile = []          # (balise, rang de la consigne ouverte ou None, muet)
        self.consignes = []     # {"texte": [...], "apres": position}

    def _pos_fin_ouvrante(self):
        ligne, col = self.getpos()
        debut = self.lignes[ligne - 1] + col
        texte = self.get_starttag_text() or ""
        return debut + len(texte)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").lower().split()
        ouverte = self.pile[-1][1] if self.pile else None
        muet = (self.pile[-1][2] if self.pile else False) or tag in MUETTES or a.get("aria-hidden") == "true" \
            or "voix-consigne" in classes
        if ouverte is None and controle.est_consigne(classes) and tag not in VIDES:
            apres = self._pos_fin_ouvrante()
            self.consignes.append({"texte": [], "apres": apres, "debut": apres - len(self.get_starttag_text() or ""),
                                   "balise": tag})
            ouverte = len(self.consignes) - 1
        if ouverte is not None and tag in COUPURES:
            self.consignes[ouverte]["texte"].append(" ")
        if tag not in VIDES:
            self.pile.append((tag, ouverte, muet))

    def handle_endtag(self, tag):
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                break

    def handle_data(self, data):
        if self.pile and self.pile[-1][1] is not None and not self.pile[-1][2]:
            self.consignes[self.pile[-1][1]]["texte"].append(data)


# Une consigne qui est une liste, un tableau ou un groupe de champs reçoit son bouton juste AVANT elle (un bouton
# n'a pas sa place entre deux <li> ni devant la <legend> d'un <fieldset>) ; les autres, en tête, dedans.
AVANT = {"ol", "ul", "table", "thead", "tbody", "tr", "dl", "fieldset", "select", "details", "summary"}


def consignes(source):
    """[(id, texte, position du bouton)] dans l'ordre de la page ; les consignes vides sont ignorées."""
    r = Releveur(source)
    r.feed(source)
    sortie = []
    for c in r.consignes:
        texte = propre("".join(c["texte"]))
        if len(texte.split()) >= 2:
            sortie.append((identifiant(texte), texte, c["debut"] if c["balise"] in AVANT else c["apres"]))
    return sortie


def fiche_de(page):
    return os.path.join(os.path.dirname(page), DOSSIER_VOIX, FICHE)


def lire_fiche(page):
    f = fiche_de(page)
    if not os.path.isfile(f):
        return {"pages": {}}
    with open(f, encoding="utf-8") as h:
        return json.load(h)


def ecrire_fiche(page, donnees):
    f = fiche_de(page)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as h:
        json.dump(donnees, h, ensure_ascii=False, indent=1)
        h.write("\n")


def fichiers_audio(page, ident):
    base = os.path.join(os.path.dirname(page), DOSSIER_VOIX, ident)
    return [base + e for e in EXTENSIONS if os.path.isfile(base + e)]


def pages(args):
    """Les pages nommées, ou toutes les pages élèves du site (même sélection que le contrôle)."""
    if args:
        return [os.path.abspath(p) for p in args]
    return list(controle.pages_du_site())
