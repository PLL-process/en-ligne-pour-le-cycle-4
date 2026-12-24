#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""poser_relief.py — pose dans une page le bloc des mots en relief, et donne leur définition aux notions.

Une page du dépôt se lit seule et sans Internet : pas de feuille de style externe. Le relief se pose donc comme
le mode mission et la lisibilité à l'écran — UNE source (relief.css, relief.js), un bloc écrit avant </head>
entre deux marqueurs, rejoué par ce script. On ne modifie jamais le bloc dans une page : on modifie la source,
puis on repose. Skill : mots-en-relief.

CE QUE FAIT LE SCRIPT
  · poser : dans chaque page qui porte un relief (data-relief="…", data-relief-legende, data-relief-cache), écrit ou
    met à jour le bloc. Une page sans relief n'est pas touchée (--forcer pour la poser quand même).
  · --definitions : donne à chaque notion (data-relief="n") qui n'en a pas son data-def, pris dans le vocabulaire du
    lot — vocabulaire_*.json à côté de la page ({mot, formes[], definition, exemple}), et le vocabulaire commun
    (_outils/vocabulaire_commun.json, cherché en remontant les dossiers) pour une entrée {"commun": true}.
    Une forme au pluriel (« capteurs ») reçoit aussi data-terme (« capteur ») : la fiche affiche le mot du lexique.
    Le script n'invente aucune définition : une notion sans entrée est nommée, et laissée telle quelle.
  · --verifier : n'écrit rien ; dit si le bloc est là et à jour.

    python3 poser_relief.py <page.html> […]                    # poser ou mettre à jour le bloc
    python3 poser_relief.py <page.html> --definitions           # et remplir les définitions manquantes
    python3 poser_relief.py <pages> --definitions --rafraichir  # après une définition corrigée dans un vocabulaire
    python3 poser_relief.py <pages> --definitions --rafraichir --verifier   # le dire sans rien écrire (code 1)
    python3 poser_relief.py <dossier> --motif 'sequence*.html' --verifier
    python3 poser_relief.py <page.html> --vocabulaire mots.json --definitions

Sources : relief.css et relief.js, cherchés à côté de ce script, puis dans ../assets/ (disposition du skill),
ou donnés par --sources <dossier>.

CODES DE SORTIE (n°299) : 0 fait, ou à jour · 1 une page n'est pas à jour (--verifier), ou une notion reste sans
définition (--definitions avec --strict) · 2 erreur d'usage, source introuvable ou aucune page lue.
"""
import argparse
import glob
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from controle_relief import jetons, pages_de  # noqa: E402  (même dossier : une seule façon de comparer les mots)

VERSION = "3"   # 24/12/2026 : les boutons du relief se lisent aussi là où la page ne nomme pas --btn (v2 : survol, renvoi)
DEBUT = ("<!-- relief v%s : début — engendré par poser_relief.py (skill mots-en-relief). "
         "Ne pas le modifier dans la page. -->" % VERSION)
FIN = "<!-- relief : fin -->"
BLOC = re.compile(r"[ \t]*<!-- relief v[\w.]+ : début.*?<!-- relief : fin -->\n?", re.S)
PORTE_UN_RELIEF = re.compile(r"\bdata-relief\s*=\s*[\"'][a-z][\"']|\bdata-relief-(?:legende|cache)\b")
NOTION = re.compile(r"<([a-zA-Z][\w-]*)\b([^<>]*?\bdata-relief\s*=\s*([\"'])n\3[^<>]*)>(.*?)</\1\s*>", re.S)
HORS_TEXTE = re.compile(r"(<script\b.*?</script\s*>|<style\b.*?</style\s*>|<!--.*?-->)", re.S | re.I)


def trouver_sources(dossier=None):
    ici = os.path.dirname(os.path.abspath(__file__))
    for d in ([dossier] if dossier else [ici, os.path.join(ici, "..", "assets"), os.path.join(ici, "assets")]):
        css, js = os.path.join(d, "relief.css"), os.path.join(d, "relief.js")
        if os.path.isfile(css) and os.path.isfile(js):
            return css, js
    return None


def alleger_css(css):
    """Retire les commentaires et les blancs inutiles : le bloc pèse moins dans chaque page, les règles sont les mêmes."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    return css.replace(";}", "}").strip()


def fabriquer_bloc(chemin_css, chemin_js):
    with open(chemin_css, encoding="utf-8") as f:
        css = alleger_css(f.read())
    with open(chemin_js, encoding="utf-8") as f:
        js = f.read().strip()
    if "</script" in js.lower() or "</style" in css.lower():
        raise ValueError("la source contient une balise fermante : le bloc casserait la page")
    return "%s\n<style>%s</style>\n<script>\n%s\n</script>\n%s\n" % (DEBUT, css, js, FIN)


def poser_bloc(source, bloc, forcer=False):
    """(page mise à jour, état) — état : 'posé', 'mis à jour', 'à jour', 'sans relief', 'sans </head>'."""
    sans_bloc = BLOC.sub("", source)
    if not forcer and not PORTE_UN_RELIEF.search(HORS_TEXTE.sub("", sans_bloc)):
        return source, "sans relief"
    ancien = BLOC.search(source)
    if ancien:
        if ancien.group(0).strip() == bloc.strip():
            return source, "à jour"
        return source[:ancien.start()] + bloc + source[ancien.end():], "mis à jour"
    m = re.search(r"</head\s*>", source, re.I)
    if not m:
        return source, "sans </head>"
    return source[:m.start()] + bloc + source[m.start():], "posé"


def cle(texte):
    return " ".join(jetons(re.sub(r"<[^>]+>", " ", html.unescape(texte))))


def lire_vocabulaire(fichiers, commun=None):
    """{forme comparable: (mot, définition, exemple)} — le premier fichier qui définit une forme l'emporte."""
    base = {}
    if commun and os.path.isfile(commun):
        with open(commun, encoding="utf-8") as f:
            for e in json.load(f):
                if isinstance(e, dict) and e.get("mot") and e.get("definition"):
                    base[cle(e["mot"])] = e
    index = {}
    for fichier in fichiers:
        with open(fichier, encoding="utf-8") as f:
            donnees = json.load(f)
        for e in donnees if isinstance(donnees, list) else []:
            if not isinstance(e, dict) or not e.get("mot"):
                continue
            ref = base.get(cle(e["mot"]), {}) if e.get("commun") else {}
            definition = e.get("definition") or ref.get("definition")
            if not definition:
                continue
            for forme in [e["mot"]] + list(e.get("formes") or ref.get("formes") or []):
                index.setdefault(cle(forme), (e["mot"], definition, e.get("exemple") or ""))
    for k, e in base.items():
        for forme in [e["mot"]] + list(e.get("formes") or []):
            index.setdefault(cle(forme), (e["mot"], e["definition"], e.get("exemple") or ""))
    return index


def vocabulaire_commun_de(page):
    d = os.path.dirname(os.path.abspath(page))
    for _ in range(12):
        c = os.path.join(d, "_outils", "vocabulaire_commun.json")
        if os.path.isfile(c):
            return c
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return None


def remplir_definitions(source, index, rafraichir=False):
    """(page, notions définies ici, notions restées sans définition).

    rafraichir : une définition déjà posée est remise à celle du vocabulaire quand le mot y figure et qu'elle en diffère
    (24/12/2026, 4e_C6.2 : une définition corrigée dans le vocabulaire restait l'ancienne dans la page)."""
    posees, manquantes = [], []

    def une(m):
        balise, attrs, _, dedans = m.groups()
        if re.search(r"\bdata-relief-renvoi\b", attrs):
            return m.group(0)   # « renvoi » : la définition est portée par la même notion ailleurs dans la page
        deja = re.search(r"\bdata-def\s*=\s*([\"'])(?!\s*\1)(.*?)\1", attrs, re.S)
        if deja:
            if not rafraichir:
                return m.group(0)   # déjà définie
            terme = re.search(r"\bdata-terme\s*=\s*([\"'])(.*?)\1", attrs, re.S)
            entree = index.get(cle(terme.group(2) if terme else dedans))
            if not entree or html.unescape(deja.group(2)).strip() == entree[1].strip():
                return m.group(0)   # un mot hors du vocabulaire garde la définition écrite à la main
            attrs = attrs[:deja.start()] + 'data-def="%s"' % html.escape(entree[1], quote=True) + attrs[deja.end():]
            posees.append(entree[0])
            return "<%s%s>%s</%s>" % (balise, attrs, dedans, balise)
        terme = re.search(r"\bdata-terme\s*=\s*([\"'])(.*?)\1", attrs, re.S)
        mot_lu = html.unescape(re.sub(r"<[^>]+>", " ", dedans)).strip()
        entree = index.get(cle(terme.group(2) if terme else dedans))
        if not entree:
            manquantes.append(re.sub(r"\s+", " ", mot_lu))
            return m.group(0)
        mot, definition, exemple = entree
        attrs = re.sub(r"\s*\bdata-def\s*=\s*([\"'])\s*\1", "", attrs)
        ajout = ' data-def="%s"' % html.escape(definition, quote=True)
        if not terme and re.sub(r"\s+", " ", mot_lu).lower() != mot.lower():
            ajout += ' data-terme="%s"' % html.escape(mot, quote=True)
        if exemple and "data-ex" not in attrs:
            ajout += ' data-ex="%s"' % html.escape(exemple, quote=True)
        posees.append(mot)
        return "<%s%s%s>%s</%s>" % (balise, attrs.rstrip(), ajout, dedans, balise)

    morceaux = HORS_TEXTE.split(source)
    for i in range(0, len(morceaux), 2):   # un morceau sur deux est du texte de page, l'autre un script, un style ou un commentaire
        morceaux[i] = NOTION.sub(une, morceaux[i])
    return "".join(morceaux), posees, manquantes


def main(argv=None):
    ap = argparse.ArgumentParser(description="Pose le bloc des mots en relief et les définitions des notions.",
                                 epilog="Codes de sortie : 0 fait ou à jour · 1 pas à jour (--verifier) ou notion sans définition (--strict) · 2 usage.")
    ap.add_argument("chemins", nargs="*", help="pages HTML ou dossiers")
    ap.add_argument("--motif", default="*.html", help="dans un dossier, les pages à lire (défaut : *.html)")
    ap.add_argument("--verifier", action="store_true", help="ne rien écrire : le bloc est-il là et à jour ?")
    ap.add_argument("--definitions", action="store_true", help="remplir les data-def manquants depuis le vocabulaire du lot")
    ap.add_argument("--vocabulaire", action="append", default=[], help="un fichier de vocabulaire de plus (répétable)")
    ap.add_argument("--sources", help="dossier de relief.css et relief.js")
    ap.add_argument("--forcer", action="store_true", help="poser le bloc même dans une page sans relief")
    ap.add_argument("--rafraichir", action="store_true",
                    help="avec --definitions : remettre à celle du vocabulaire une définition déjà posée qui en diffère")
    ap.add_argument("--strict", action="store_true", help="avec --definitions : code 1 si une notion reste sans définition")
    try:
        args = ap.parse_args(argv)
    except SystemExit as e:
        return 0 if e.code == 0 else 2
    if not args.chemins:
        ap.print_usage(sys.stderr)
        return 2
    src = trouver_sources(args.sources)
    if not src:
        print("Sources introuvables : relief.css et relief.js (à côté du script, dans ../assets/, ou --sources).", file=sys.stderr)
        return 2
    try:
        bloc = fabriquer_bloc(*src)
    except (OSError, ValueError) as e:
        print("Bloc non fabriqué : %s" % e, file=sys.stderr)
        return 2
    pages = pages_de(args.chemins, args.motif)
    if not pages:
        print("Aucune page lue.", file=sys.stderr)
        return 2
    pas_a_jour = sans_definition = lues = 0
    for page in pages:
        try:
            with open(page, encoding="utf-8", newline="") as f:   # newline="" : les fins de ligne de la page ne changent pas
                source = f.read()
        except (OSError, UnicodeDecodeError) as e:
            print("Illisible : %s (%s)" % (page, e), file=sys.stderr)
            continue
        lues += 1
        nouvelle, notes = source, []
        if args.definitions:
            fichiers = sorted(glob.glob(os.path.join(glob.escape(os.path.dirname(os.path.abspath(page))), "vocabulaire_*.json")))
            try:
                index = lire_vocabulaire(fichiers + args.vocabulaire, vocabulaire_commun_de(page))
            except (OSError, ValueError) as e:
                print("Vocabulaire illisible pour %s : %s" % (page, e), file=sys.stderr)
                return 2
            nouvelle, posees, manquantes = remplir_definitions(nouvelle, index, args.rafraichir)
            if posees:
                notes.append("%d définition%s %s (%s)" % (len(posees), "s" if len(posees) > 1 else "",
                                                          "à poser ou à remettre à jour" if args.verifier else "posée%s ou remise%s à jour" % (("s", "s") if len(posees) > 1 else ("", "")),
                                                          ", ".join(posees)))
            if manquantes:
                sans_definition += len(manquantes)
                notes.append("SANS définition dans le vocabulaire : %s" % ", ".join("« %s »" % m for m in manquantes))
        nouvelle, etat = poser_bloc(nouvelle, bloc, args.forcer)
        if etat == "sans </head>":
            pas_a_jour += 1
        if args.verifier:
            if nouvelle != source:
                pas_a_jour += 1
                etat = "PAS À JOUR (%s)" % (etat if etat != "à jour" else "définitions à poser")
        elif nouvelle != source:
            with open(page, "w", encoding="utf-8", newline="") as f:
                f.write(nouvelle)
        print("%-12s %s%s" % (etat, page, ("\n             " + "\n             ".join(notes)) if notes else ""))
    if not lues:
        return 2
    if pas_a_jour or (args.strict and sans_definition):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
