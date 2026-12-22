#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Une image de QCM donne les données, jamais le verdict (n°345) : ce contrôle cherche celles qui soufflent.

    python3 _outils/controle_image_qui_souffle.py [<qcm ou dossier>…] [--strict]

Le gabarit affiche l'image AVANT la réponse, sous « 📷 Document à lire pour répondre ». Sur chaque question illustrée
d'une banque `const QUESTIONS` :
  · I1 ⚠ la bonne réponse se lit dans l'image : au moins trois quarts de ses mots pleins (deux au moins) sont dans un
    même passage du SVG ou de sa description, et aucune mauvaise réponse n'y est autant ;
  · I2 ⚠ l'image est un corrigé : son nom ou son texte le dit (« corrigé »).
Sur chaque question, illustrée ou non :
  · I3 ⚠ un mot en CAPITALES (trois lettres et plus) dans la seule bonne réponse, écrit en minuscules dans une autre.

Né de la relecture du thème 1 (21/12/2026) : trente images environ y étaient des corrigés ou portaient la phrase de la
bonne réponse, avec tous les contrôles au vert. Une lecture de document légitime peut sortir en I1 (« quelle est la
masse de S1 ? » se lit sur la fiche) : c'est une mesure à relire, pas un refus. Skill `relecture-ligne-a-ligne`.

NON VU : une image PNG ou JPG au-delà de sa description ; une réponse soufflée avec d'autres mots.
Codes de sortie (n°299) : 0 mesuré · 1 avec --strict, au moins un ⚠ · 2 aucune banque lue.
"""
import glob
import html
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDES = set("dans avec pour sans sous vers chez plus moins mais donc comme elle elles nous vous leur leurs cette cela "
            "celle celui ceux sont etre avoir fait peut tout tous toute toutes quand entre meme aussi tres bien".split())


def net(t):
    t = unicodedata.normalize("NFD", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    return "".join(c for c in t if unicodedata.category(c) != "Mn").lower()


def mots(t):
    return {m for m in re.findall(r"[a-z]{4,}|\d+(?:[.,]\d+)?", net(t)) if m not in VIDES}


def chaines(t):
    """Les chaînes "…" ou '…' d'un morceau de script, échappements compris."""
    return [m.group(2) for m in re.finditer(r"""(["'`])((?:\\.|(?!\1).)*)\1""", t, re.S)]


def questions(source):
    b = re.search(r"QUESTIONS\s*=\s*\[(.*?)\n\s*\]\s*;", source, re.S)
    if not b:
        return
    for bloc in re.split(r"\n\s*(?=\{\s*c\s*:)", "\n" + b.group(1)):
        o = re.search(r"\bo\s*:\s*\[(.*?)\]\s*,\s*r\s*:\s*(\d+)", bloc, re.S)
        q = re.search(r"\bq\s*:\s*([\"'`])((?:\\.|(?!\1).)*)\1", bloc, re.S)
        if not o or not q:
            continue
        img = re.search(r"\bimg\s*:\s*\{\s*src\s*:\s*([\"'`])(.*?)\1(?:\s*,\s*alt\s*:\s*([\"'`])((?:\\.|(?!\3).)*)\3)?", bloc, re.S)
        yield q.group(2), chaines(o.group(1)), int(o.group(2)), (img.group(2), img.group(4) or "") if img else None


def passages(dossier, src, alt):
    p = re.split(r"(?<=[.!?])\s+", alt)
    f = os.path.join(dossier, src)
    if src.endswith(".svg") and os.path.isfile(f):
        s = open(f, encoding="utf-8", errors="replace").read()
        lignes = [re.sub(r"<[^>]+>", " ", t) for t in re.findall(r"<text\b.*?</text>", s, re.S)]
        p += lignes + [a + " " + b for a, b in zip(lignes, lignes[1:])]     # une phrase coupée sur deux lignes
        p += [re.sub(r"<[^>]+>", " ", d) for t in re.findall(r"<(?:title|desc)\b.*?</(?:title|desc)>", s, re.S)
              for d in re.split(r"(?<=[.!?])\s+", t)]
    return p


def juger(dossier, props, r, img):
    if r >= len(props):
        return []
    sortie, bonne = [], mots(props[r])
    if img:
        P = passages(dossier, *img)
        if re.search(r"corrige(?!r)", net(os.path.basename(img[0]))) or any(re.search(r"\bcorriges?\b", net(x)) for x in P):
            sortie.append(("I2", "l'image est un corrigé : " + img[0]))
        if len(bonne) >= 2:
            for x in P:
                part = lambda t: len(mots(t) & mots(x)) / max(1, len(mots(t)))
                if part(props[r]) >= .75 and all(part(o) < part(props[r]) for i, o in enumerate(props) if i != r):
                    sortie.append(("I1", "« %s » se lit dans « %s »" % (props[r][:70], re.sub(r"\s+", " ", x).strip()[:110])))
                    break
    for m in re.findall(r"\b[A-ZÀ-Ý]{3,}\b", props[r]):
        if any(re.search(r"\b%s\b" % re.escape(m.lower()), o) for i, o in enumerate(props) if i != r) and \
                not any(re.search(r"\b%s\b" % re.escape(m), o) for i, o in enumerate(props) if i != r):
            sortie.append(("I3", "« %s » n'est en capitales que dans la bonne réponse" % m))
    return sortie


def main(args):
    strict = "--strict" in args
    cibles = [a for a in args if not a.startswith("--")] or [os.path.join(RACINE, d) for d in sorted(os.listdir(RACINE)) if d.startswith("theme-")]
    pages = []
    for c in cibles:
        pages += sorted(glob.glob(os.path.join(c, "**", "qcm*.html"), recursive=True)) if os.path.isdir(c) else [c]
    banques = lues = illustrees = 0
    compte = {"I1": 0, "I2": 0, "I3": 0}
    for p in pages:
        if not os.path.isfile(p):
            continue
        Q = list(questions(open(p, encoding="utf-8", errors="replace").read()))
        if not Q:
            continue
        banques += 1
        lignes = []
        for n, (q, props, r, img) in enumerate(Q, 1):
            lues += 1
            illustrees += bool(img)
            for code, dit in juger(os.path.dirname(p), props, r, img):
                compte[code] += 1
                lignes.append("   ⚠ %s question %d : %s" % (code, n, dit))
        if lignes:
            print("— %s\n%s" % (os.path.relpath(os.path.abspath(p), RACINE), "\n".join(lignes)))
    if not banques:
        print("Aucune banque lue (n°299).", file=sys.stderr)
        return 2
    print("📏 mesure (en essai) : %d banque(s), %d questions dont %d illustrées · I1 réponse lue dans l'image %d · "
          "I2 image de corrigé %d · I3 capitales %d" % (banques, lues, illustrees, compte["I1"], compte["I2"], compte["I3"]))
    return 1 if strict and any(compte.values()) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
