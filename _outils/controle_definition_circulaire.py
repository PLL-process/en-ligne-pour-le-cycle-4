#!/usr/bin/env python3
"""controle_definition_circulaire.py — une définition du lexique n'emploie pas le mot qu'elle définit.

POURQUOI (veille du 03/12/2026, installée le 10/12/2026)
---------------------------------------------------------
Le skill `lexique-sequence` dit depuis le 23/09/2026 : « jamais de définition circulaire ». Rien ne le mesurait.
L'idée de le mesurer vient de la veille du 03/12/2026 (`dmccreary/claude-skills`, CC BY-NC-SA : idées seulement ;
son `glossary-generator` tient ses définitions à la norme ISO/IEC 11179-4 — précise, concise, **non circulaire**,
sans règle de gestion). Ce contrôle est écrit de zéro, en français, pour les fichiers du dépôt.

Un élève qui lit mal ouvre le lexique parce qu'un mot l'a arrêté. Si la définition lui rend le même mot
(« Un capteur est un composant qui capte… »), il n'a rien gagné ; s'il va voir « composant » et que « composant »
renvoie à « capteur », il tourne en rond. C'est ce que le contrôle lit.

CE QU'IL LIT
------------
Les `vocabulaire_<lot>.json` des trois thèmes et `_outils/vocabulaire_commun.json` — c'est-à-dire **les définitions
que `generer_lexique.py` écrit** dans les pages `lexique_<lot>.html`. Les notions des QCM (`n` / `ret`) ne sont pas
lues : ce sont des phrases-repères (« Ce que veut dire « modifier » »), pas des mots à définir.

Seule la **définition proprement dite** est lue : la première phrase, arrêtée au premier point, deux-points ou
point-virgule. Ce qui suit est l'exemple (« Qui ne vaut plus : un savoir-faire caduc ne sert plus. », « Ici, H garde
l'humidité mesurée. ») — et l'exemple a le droit de nommer le mot, c'est son rôle. Un sujet qui répète le mot en tête
(« Une innovation est une nouveauté… », « Le guet, c'est… ») est retiré avant la lecture : la forme scolaire
« X est un… » n'est pas circulaire, c'est le prédicat qui définit. Depuis le 25/12/2026, le verbe peut être un autre
que « être » (« Une évolution technologique améliore ce qui existe déjà. », « APTE veut dire… », « Un matériau = une
matière… ») : le sujet en tête est retiré **une fois**, et le mot redit dans le prédicat reste compté (« Un réseau
relie les machines d'un réseau. »).

LES QUATRE LECTURES
-------------------
  D1  le mot dans sa définition — la définition emploie le mot défini ou l'une de ses formes (mot entier, accents et
      casse ignorés). Circulaire au sens d'ISO 11179 : à réécrire.
  D2  la même racine — un mot de la définition commence par les 5 premières lettres du mot défini (« capteur » /
      « capte », « programme » / « programmer »). ⚠ à juger : « varie » dans la définition de « variable » peut
      être voulu, « capte » dans celle de « capteur » ne définit rien.
  D3  le renvoi circulaire — la définition de A emploie le mot B du même lexique, et celle de B emploie A : les deux
      définitions s'appuient l'une sur l'autre. Compté par paire, ⚠ à juger : « rayonnement : de l'énergie en ondes,
      comme la lumière ou l'infrarouge » cite l'autre mot en exemple, pas en définition.
  D4  la définition par la négative — la première phrase ne dit que ce que la chose N'EST PAS (« Ce n'est pas… »,
      « Pas un… »). ⚠ à juger : une définition dit d'abord ce qu'est la chose.

STATUT : MESURE (en essai, règle d'or n°147). Sortie 0 quand la mesure est faite ; avec --strict, 1 dès qu'un D1
est trouvé ; 2 si aucun vocabulaire n'a pu être lu (règle n°299 : on ne déclare que ce qui a tourné).

USAGE
    python3 _outils/controle_definition_circulaire.py            # tout le dépôt
    python3 _outils/controle_definition_circulaire.py --muet     # le résumé seul
    python3 _outils/controle_definition_circulaire.py --strict   # refuse dès un D1
    python3 _outils/controle_definition_circulaire.py <dossier ou fichier .json> [...]
"""
import glob
import json
import os
import re
import sys
import unicodedata

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMUN = os.path.join(RACINE, "_outils", "vocabulaire_commun.json")
LONGUEUR_RACINE = 5
MOTS_VIDES = {"le", "la", "les", "un", "une", "des", "de", "du", "et", "ou", "en", "qui", "que", "pour", "par", "dans",
              "sur", "avec", "sans", "est", "sont", "ce", "cet", "cette", "ces", "il", "elle", "on", "ne", "pas", "plus",
              "se", "sa", "son", "ses", "au", "aux", "d", "l", "qu", "n", "s", "c", "y", "a", "ici", "entre", "comme"}


def pli(t):
    """Minuscules, sans accents, apostrophes et tirets ramenés à des espaces."""
    t = unicodedata.normalize("NFKD", str(t or ""))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[’'\-‑]", " ", t)


def mots(t):
    return re.findall(r"[a-z0-9]+", pli(t))


def premiere_phrase(definition):
    """La définition proprement dite : jusqu'au premier point, deux-points, point-virgule, « ! » ou « ? »."""
    m = re.match(r"\s*(.+?)(?:[.;:!?](?:\s|$)|$)", definition, re.S)
    return (m.group(1) if m else definition).strip()


def sans_exemple(definition, formes=()):
    """La première phrase, débarrassée d'un sujet qui répète le mot en tête, quel que soit le verbe qui suit
    (« Une innovation est… », « Le guet, c'est… », « Une évolution technologique améliore… », « APTE veut dire… »)."""
    corps = premiere_phrase(definition)
    plie = pli(corps)
    for f in sorted((pli(x).strip() for x in formes), key=len, reverse=True):
        if not f:
            continue
        m = re.match(r"\s*(?:(?:un|une|le|la|les|l|des|du)\s+)?%s(?![a-z0-9])\s*,?\s*(?:(?:est|sont|designe|designent|c est|ce sont|:|=)\s+)?"
                     % re.escape(f), plie)
        if m and plie[m.end():].strip():          # il reste un prédicat : c'est lui qui définit
            return plie[m.end():]
    return plie


def contient_forme(texte_plie, forme_pliee):
    return bool(re.search(r"(?<![a-z0-9])%s(?![a-z0-9])" % re.escape(forme_pliee.strip()), texte_plie))


def lire_fichier(chemin):
    """Rend la liste [(mot, formes, definition)] d'un vocabulaire ; les entrées « commun » prennent la définition commune."""
    try:
        entrees = json.load(open(chemin, encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(entrees, list):
        return None
    commun = None
    resultat = []
    for e in entrees:
        if not isinstance(e, dict) or not str(e.get("mot") or "").strip():
            continue
        mot = str(e["mot"]).strip()
        formes = [str(f) for f in (e.get("formes") or [mot])]
        definition = str(e.get("definition") or "")
        if e.get("commun") and not definition:
            if commun is None:
                commun = {pli(c.get("mot")): c for c in (lire_json(COMMUN) or []) if isinstance(c, dict)}
            c = commun.get(pli(mot))
            if c is None:
                continue
            definition = str(c.get("definition") or "")
            formes = [str(f) for f in (c.get("formes") or formes)]
        resultat.append((mot, formes, definition))
    return resultat


def lire_json(chemin):
    try:
        return json.load(open(chemin, encoding="utf-8"))
    except (OSError, ValueError):
        return None


def mesurer(entrees):
    """Les quatre lectures sur une liste [(mot, formes, definition)] ; rend un dict de listes."""
    d1, d2, d3, d4 = [], [], [], set()
    formes_par_mot = {mot: [pli(f) for f in formes if pli(f).strip()] for mot, formes, _ in entrees}
    defs_pliees = {mot: sans_exemple(definition, formes) for mot, formes, definition in entrees}
    for mot, formes, definition in entrees:
        corps = corps_plie = defs_pliees[mot]
        # D1
        for f in formes_par_mot[mot]:
            if contient_forme(corps_plie, f):
                d1.append((mot, f))
                break
        else:
            # D2 (seulement si D1 n'a pas déjà parlé)
            racine = pli(mot).strip().split(" ")[0]
            if len(racine) >= LONGUEUR_RACINE + 1:
                racine = racine[:LONGUEUR_RACINE]
                for w in mots(corps):
                    if w.startswith(racine) and w not in MOTS_VIDES:
                        d2.append((mot, w))
                        break
        # D4
        p = pli(premiere_phrase(definition))
        if re.match(r"\s*(ce n est pas|ce ne sont pas|pas (un|une|le|la|les|des|d)\b|non pas|ni\b)", p):
            d4.add(mot)
    # D3 : A cite B et B cite A
    noms = list(formes_par_mot)
    for i, a in enumerate(noms):
        for b in noms[i + 1:]:
            if a == b:
                continue
            a_cite_b = any(contient_forme(defs_pliees[a], f) for f in formes_par_mot[b])
            b_cite_a = any(contient_forme(defs_pliees[b], f) for f in formes_par_mot[a])
            if a_cite_b and b_cite_a:
                d3.append((a, b))
    return {"D1": d1, "D2": d2, "D3": d3, "D4": sorted(d4)}


def fichiers_cibles(args):
    cibles = []
    for a in args:
        if os.path.isdir(a):
            cibles += sorted(glob.glob(os.path.join(a, "**", "vocabulaire_*.json"), recursive=True))
        elif a.endswith(".json"):
            cibles.append(a)
    if not args:
        for theme in sorted(glob.glob(os.path.join(RACINE, "theme-*"))):
            cibles += sorted(glob.glob(os.path.join(theme, "**", "vocabulaire_*.json"), recursive=True))
        if os.path.isfile(COMMUN):
            cibles.append(COMMUN)
    return cibles


def main(argv):
    strict = "--strict" in argv
    muet = "--muet" in argv
    args = [a for a in argv if not a.startswith("--")]
    cibles = fichiers_cibles(args)
    lus, total = 0, 0
    cumul = {"D1": 0, "D2": 0, "D3": 0, "D4": 0}
    for chemin in cibles:
        entrees = lire_fichier(chemin)
        if entrees is None:
            if not muet:
                print("⚠ %s — illisible, non mesuré" % os.path.relpath(chemin, RACINE))
            continue
        lus += 1
        total += len(entrees)
        r = mesurer(entrees)
        for k in cumul:
            cumul[k] += len(r[k])
        if not muet and any(r.values()):
            print(os.path.relpath(chemin, RACINE))
            for mot, f in r["D1"]:
                print("   · D1 « %s » : sa définition emploie « %s »" % (mot, f))
            for mot, w in r["D2"]:
                print("   · D2 ⚠ « %s » : « %s » dans sa définition, même racine (à juger)" % (mot, w))
            for a, b in r["D3"]:
                print("   · D3 ⚠ « %s » ↔ « %s » : chaque définition s'appuie sur l'autre (à juger)" % (a, b))
            for mot in r["D4"]:
                print("   · D4 ⚠ « %s » : la première phrase dit ce que ce n'est pas (à juger)" % mot)
    if not lus:
        print("⛔ EN PANNE : aucun vocabulaire lu (n°299).")
        return 2
    print("%d vocabulaire(s) lus · %d définition(s) · D1 mot dans sa définition : %d · D2 même racine (⚠) : %d · "
          "D3 renvoi circulaire (paires, ⚠) : %d · D4 par la négative (⚠) : %d"
          % (lus, total, cumul["D1"], cumul["D2"], cumul["D3"], cumul["D4"]))
    print("ℹ Non vu : une définition qui tourne en rond en trois mots ou plus ; les notions des QCM (phrases-repères).")
    if strict and cumul["D1"]:
        print("✘ une définition du lexique renvoie au mot qu'elle définit (skill lexique-sequence, --strict)")
        return 1
    print("📏 mesure (en essai) : rien n'est refusé sans --strict" if cumul["D1"]
          else "✅ aucune définition du lexique ne renvoie au mot qu'elle définit")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
