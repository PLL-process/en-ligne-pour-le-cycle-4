#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""controle_propositions_jumelles.py — deux propositions d'une même question ne disent pas la même chose (mesure, en essai depuis le 20/12/2026).

L'IDÉE (veille du 20/12/2026). Le cadre ReQUESTA (article arXiv de 2025 sur la fabrication de QCM à plusieurs niveaux
de lecture, vu par le skill `cognitively-diverse-multiple-choice-question` de `ndpvt-web/arxiv-claude-skills`, dont la
licence n'est pas déclarée : l'idée seule est reprise) nomme un défaut que son évaluateur renvoie au générateur :
l'« effondrement des distracteurs » — deux mauvaises réponses qui disent la même chose avec d'autres mots. L'élève
les élimine toutes les deux sans rien savoir (si deux propositions sont équivalentes, aucune n'est la bonne), et la
question n'a plus que deux propositions réelles. Rien de tiers n'est copié ni exécuté ; Python 3, bibliothèque standard.

CE QUE LE DÉPÔT MESURAIT DÉJÀ — et pourquoi ceci est différent
  · `controle_longueurs.py` (n°144) : la bonne réponse n'est pas la plus longue ;
  · `controle_indices_qcm.mjs` : les mots absolus, le fourre-tout, l'écho de l'énoncé ;
  · `controle_cle_reponses.py` : la suite des bonnes réponses sans motif ;
  · `controle_question_seule.py` : la question se comprend sans la page ;
  · `qcm-aides-et-pieges` et `propositions-sans-indice` (skills) : chaque leurre porte une idée fausse précise.
  Aucun ne compare les propositions ENTRE ELLES : un leurre recopié, une proposition en double, deux questions qui
  posent la même chose, passent tous les contrôles.

CE QU'IL MESURE, banque par banque (`const QUESTIONS`, champ `o`, gabarit maison des QCM)
  J1 ✘  deux propositions d'une même question identiques une fois normalisées (casse, accents, ponctuation, espaces,
        point final, « l' » et « d' » devant un mot) : une proposition en double ;
  J2 ⚠  deux propositions d'une même question qui ne diffèrent que par un mot sur quatre ou plus (même phrase à un mot
        près) — à lire : « 20 Ah » contre « 40 Ah » est un vrai choix, « un capteur qui mesure la lumière » contre
        « un capteur qui mesure la luminosité » n'en est pas un. Une paire qui s'ouvre sur un couple contraire (oui/non,
        vrai/faux, plus/moins, toujours/jamais, avant/après, dedans/dehors, avec/sans) est un vrai choix et n'est pas comptée ;
  J3 ⚠  deux questions d'une même banque dont l'énoncé (`q`) est identique une fois normalisé : une question en double.

Usage : python3 _outils/controle_propositions_jumelles.py [--racine .] [--muet] [--detail] [--strict] [chemin…]
  --detail  chaque paire signalée, avec sa page et sa question ;  --strict  sortie 1 si un J1 est trouvé.
Sortie : 0 (mesure) · 1 avec --strict, au moins un J1 · 2 aucune banque lue (n°299).
"""
import html
import json
import os
import re
import sys
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, ".."))

CONTRAIRES = [
    ("oui", "non"), ("vrai", "faux"), ("plus", "moins"), ("toujours", "jamais"), ("avant", "apres"),
    ("dedans", "dehors"), ("avec", "sans"), ("monte", "descend"), ("augmente", "diminue"), ("ouvert", "ferme"),
    ("allume", "eteint"), ("serie", "parallele"), ("entree", "sortie"), ("haut", "bas"), ("gauche", "droite"),
]
MOTS_MIN_J2 = 4


def banques(racine):
    for dossier, _, fichiers in os.walk(racine):
        if "_archive" in dossier or "node_modules" in dossier or os.sep + "." in dossier:
            continue
        for f in sorted(fichiers):
            if re.match(r"qcm.*\.html$", f, re.I):
                yield os.path.join(dossier, f)


def normaliser(s):
    """Casse, accents, balises, espaces, ponctuation finale et élisions effacées ; les symboles d'un code (< > = % { } : ( ))
    restent : « humidité < 30 % » et « humidité > 30 % » sont deux propositions différentes."""
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.lower().replace("’", "'").replace("«", " ").replace("»", " ")
    s = re.sub(r"\b([ldjmnst]|qu)'", " ", s)
    s = re.sub(r"[,;…\"]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s.rstrip(".!?: ").strip()


def mots(s):
    return normaliser(s).split()


def valeur(mot):
    """Un mot qui porte un chiffre ou un symbole est une valeur : deux valeurs différentes font un vrai choix."""
    return bool(re.search(r"[0-9<>=%{}()+*/|&^~#@]", mot))


def contraires(a, b):
    """Les deux listes de mots s'ouvrent-elles sur un couple contraire, ou en diffèrent-elles par un ?"""
    diff = [(x, y) for x, y in zip(a, b) if x != y]
    tetes = {(a[0], b[0])} if a and b else set()
    for x, y in list(diff) + list(tetes):
        for p, q in CONTRAIRES:
            if {x, y} == {p, q}:
                return True
    return False


def _chaine(texte, i):
    """Lit un littéral JS (" ou ') qui commence à i ; rend (valeur, position après)."""
    guillemet = texte[i]
    j, out = i + 1, []
    while j < len(texte):
        c = texte[j]
        if c == "\\" and j + 1 < len(texte):
            out.append(texte[j:j + 2])
            j += 2
            continue
        if c == guillemet:
            brut = "".join(out)
            try:
                return json.loads('"' + brut.replace('\\\'', "'").replace('"', '\\"') + '"'), j + 1
            except ValueError:
                return brut, j + 1
        out.append(c)
        j += 1
    return "".join(out), j


def _tableau(texte, i):
    """Lit un tableau JS de chaînes qui commence à i (un « [ ») ; rend (liste, position après)."""
    j, items = i + 1, []
    while j < len(texte):
        c = texte[j]
        if c in "\"'":
            val, j = _chaine(texte, j)
            items.append(val)
            continue
        if c == "]":
            return items, j + 1
        if c == "[":
            return None, j + 1
        j += 1
    return None, j


def questions(texte):
    """Les questions d'une banque : (énoncé, propositions). Lues au plus près du gabarit maison."""
    m = re.search(r"const QUESTIONS\s*=\s*\[", texte)
    if not m:
        return []
    seg = texte[m.end():]
    out = []
    for mq in re.finditer(r"\bq:\s*([\"'])", seg):
        q, fin = _chaine(seg, mq.start(1))
        mo = re.compile(r"\bo:\s*\[").search(seg, fin)
        if not mo:
            break
        o, _ = _tableau(seg, mo.end() - 1)
        if o and len(o) >= 2 and all(isinstance(x, str) for x in o):
            out.append((q, o))
    return out


def mesurer(chemin):
    with open(chemin, encoding="utf-8", errors="ignore") as fh:
        texte = fh.read()
    qs = questions(texte)
    if not qs:
        return None
    j1, j2, j3 = [], [], []
    vus = {}
    for num, (q, o) in enumerate(qs, 1):
        normes = [normaliser(x) for x in o]
        for i in range(len(o)):
            for k in range(i + 1, len(o)):
                if not normes[i]:
                    continue
                if normes[i] == normes[k]:
                    j1.append((num, q, o[i], o[k]))
                    continue
                a, b = normes[i].split(), normes[k].split()
                diff = [(x, y) for x, y in zip(a, b) if x != y]
                if (len(a) == len(b) >= MOTS_MIN_J2 and len(diff) == 1 and not contraires(a, b)
                        and not (valeur(diff[0][0]) or valeur(diff[0][1]))):
                    j2.append((num, q, o[i], o[k]))
        nq = normaliser(q)
        if nq in vus:
            j3.append((num, q, vus[nq]))
        else:
            vus[nq] = num
    return dict(fichier=os.path.relpath(chemin, RACINE), questions=len(qs), j1=j1, j2=j2, j3=j3)


def main(argv):
    muet, detail, strict = "--muet" in argv, "--detail" in argv, "--strict" in argv
    racine = os.path.abspath(argv[argv.index("--racine") + 1]) if "--racine" in argv else RACINE
    chemins = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--racine")]
    fichiers = []
    for c in chemins or [racine]:
        c = os.path.abspath(c)
        fichiers.extend(banques(c) if os.path.isdir(c) else [c])
    mesures = [m for m in (mesurer(f) for f in fichiers) if m]
    if not mesures:
        print("✘ aucune banque de QCM lue (règle n°299)")
        return 2
    nq = sum(m["questions"] for m in mesures)
    t1 = sum(len(m["j1"]) for m in mesures)
    t2 = sum(len(m["j2"]) for m in mesures)
    t3 = sum(len(m["j3"]) for m in mesures)
    pages = sorted({m["fichier"] for m in mesures if m["j1"] or m["j2"] or m["j3"]})
    if not muet:
        for m in mesures:
            if not (m["j1"] or m["j2"] or m["j3"]):
                continue
            print(f"— {m['fichier']} ({m['questions']} questions)")
            for num, q, a, b in m["j1"]:
                print(f"   ✘ J1 question {num} : deux propositions identiques — « {a} » / « {b} »")
            for num, q, a, b in m["j2"]:
                print(f"   ⚠ J2 question {num} : à un mot près — « {a} » / « {b} »")
            for num, q, autre in m["j3"]:
                print(f"   ⚠ J3 question {num} : même énoncé que la question {autre} — « {q[:80]} »")
            if detail:
                for num, q, a, b in m["j1"] + m["j2"]:
                    print(f"      q{num} : {q}")
    print(f"📏 mesure (en essai) : {len(mesures)} banque(s), {nq} questions · J1 proposition en double {t1} ·"
          f" J2 à un mot près {t2} · J3 énoncé en double {t3} · {len(pages)} page(s) concernée(s)")
    if t1:
        print("   ✘ Deux propositions qui disent la même chose s'éliminent ensemble : l'élève n'a plus que deux choix."
              if strict else "   Un J1 se corrige dans la banque : remplacer le double par un leurre qui porte une autre idée fausse.")
    return 1 if (strict and t1) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
