#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""controle_cle_reponses.py — la clé des réponses ne dessine pas de motif (mesure, en essai depuis le 09/12/2026).

L'IDÉE (veille du 09/12/2026). Le skill `no-answer-patterns` de `kal-eficia/ai-teaching-skills` (MIT, écrit par un
enseignant) part d'un constat de classe : les élèves apprennent la FORME de la clé plus vite que le cours — après
« B, C, D », ils cochent A. Il écrit la suite des bonnes réponses comme un mot (« CADBDACB ») et y cherche des motifs
(série, escalier, alternance, bloc répété, lettre majoritaire). L'idée est réécrite ici de zéro, pour les deux endroits
où le dépôt fixe l'ordre des propositions : les banques des QCM du gabarit maison (`const QUESTIONS`, champ `r`,
propositions affichées dans l'ordre A-B-C-D) et les groupes de boutons radio des séquences (`const att`, n°300).
Rien de tiers n'est copié ni exécuté ; Python 3, bibliothèque standard.

CE QUE LE DÉPÔT MESURAIT DÉJÀ — et pourquoi ceci est différent
  · n°137 et `mesures_qcm.mjs` : dans un QCM, la bonne réponse est RÉPARTIE entre les positions offertes ;
  · n°144 et `controle_longueurs.py` : la bonne réponse n'est pas la plus longue ;
  · `controle_ordre_propositions.py` : dans une séquence, une même POSITION ne porte pas plus de 60 % des bonnes réponses ;
  · n°360 (`eleve-qui-ne-lit-pas`) : l'élève qui coche toujours la même place ne valide rien.
  Aucun ne lit la SUITE : « A, B, C, D, A, B, C, D » répartit parfaitement les positions et se devine pourtant.
  Et une suite inhérente à l'exercice (six étapes à remettre dans l'ordre, dont chaque groupe attend la suivante)
  dessine un escalier légitime : un ⚠ se lit sur la page avant d'être corrigé (ex. : 4e_C5.1 le 09/12/2026).

LE REPÈRE DU HASARD (pourquoi les seuils ne sont pas ceux du skill d'origine). Le skill refuse dès deux lettres
identiques de suite ; sur trente questions à quatre propositions, le hasard seul en donne sept. Mesuré ici : une clé
tirée au sort porte en moyenne 1,3 motif « fort » (série de 4, escalier de 4, alternance de 5, bloc de 3 répété), et
69 % des clés en portent au moins un. Le contrôle ne compte donc que les motifs forts, les compare au repère du hasard
qu'il recalcule (tirage à graine fixe, même longueur, même nombre de propositions), et ne signale ⚠ qu'une clé qui
porte plus de motifs que 95 % des clés tirées au sort — une habitude d'écriture, pas un hasard.

CE QU'IL MESURE, clé par clé (une clé = la suite des positions de la bonne réponse, en lettres)
  M1  une série : la même lettre quatre fois de suite ou plus (« BBBB ») ;
  M2  un escalier : quatre lettres qui montent ou descendent d'un cran (« ABCD », « DCBA ») ;
  M3  une alternance : deux lettres qui se relaient sur cinq (« ACACA ») ;
  M4  un bloc répété : trois lettres reprises aussitôt (« ACB ACB ») ;
  M5  une lettre majoritaire : une position porte plus de la moitié des bonnes réponses.
  Une page de séquence qui mélange ses propositions au chargement n'a pas de clé fixe : elle n'est pas lue.
  Un groupe de deux propositions compte (sa clé est A ou B) ; la longueur et le nombre de propositions de chaque clé
  servent au repère du hasard.

Usage : python3 _outils/controle_cle_reponses.py [--racine .] [--muet] [--detail] [--strict] [chemin…]
  --detail  chaque clé, avec ses motifs ;  --strict  sortie 1 si une clé est signalée ⚠.
Sortie : 0 (mesure) · 1 avec --strict, au moins une clé signalée · 2 aucune clé lue (n°299).
"""
import collections
import html
import os
import random
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, ICI)
import controle_ordre_propositions as COP  # noqa: E402  (mêmes groupes, mêmes tables attendues, même mélange)

LETTRES = "ABCDEFGH"
EXCLUS = {"_archive", "_exports", "_generation", "node_modules", ".git"}
QUESTIONS = re.compile(r"const QUESTIONS\s*=\s*\[(.*?)\n\];", re.S)
REPONSE = re.compile(r"[,{\s]r:\s*(\d)")
OPTIONS = re.compile(r"\bo:\s*\[(.*?)\],\s*r:", re.S)
CHAINE = re.compile(r'"(?:[^"\\]|\\.)*"')
TIRAGES = 400


def motifs(cle):
    """{code: nombre} des motifs forts d'une clé (lettres)."""
    m = collections.Counter()
    m["M1"] = len(re.findall(r"(?=(.)\1\1\1)", cle))
    for i in range(len(cle) - 3):
        for d in (1, -1):
            if all(ord(cle[i + j + 1]) - ord(cle[i + j]) == d for j in range(3)):
                m["M2"] += 1
    m["M3"] = len(re.findall(r"(?=(.)(?!\1)(.)\1\2\1)", cle))
    m["M4"] = len(re.findall(r"(?=(.{3})\1)", cle))
    if cle and collections.Counter(cle).most_common(1)[0][1] > len(cle) / 2:
        m["M5"] = 1
    return m


def repere_hasard(tailles, graine=9):
    """Pour une clé dont chaque question a `tailles[i]` propositions : (moyenne, seuil à 95 %) du nombre de motifs
    forts d'une clé tirée au sort."""
    rng = random.Random(graine)
    tot = []
    for _ in range(TIRAGES):
        cle = "".join(LETTRES[rng.randrange(max(2, t))] for t in tailles)
        tot.append(sum(motifs(cle).values()))
    tot.sort()
    return sum(tot) / len(tot), tot[int(0.95 * len(tot))]


def cle_qcm(src):
    """(clé, tailles) d'une banque du gabarit maison, ou None."""
    b = QUESTIONS.search(src)
    if not b:
        return None
    cle, tailles = [], []
    for m in OPTIONS.finditer(b.group(1)):
        n = len(CHAINE.findall(m.group(1)))
        rep = REPONSE.match(b.group(1)[m.end() - 3:])
        if not rep or n < 2:
            continue
        i = int(rep.group(1))
        if i >= n:
            continue
        cle.append(LETTRES[i])
        tailles.append(n)
    return ("".join(cle), tailles) if cle else None


def cle_sequence(src):
    """(clé, tailles) des groupes de boutons radio appariés d'une séquence, dans l'ordre de la page ; None si la page
    mélange au chargement ou n'a pas de groupe apparié."""
    scripts = " ".join(re.findall(r"<script[^>]*>(.*?)</script>", src, re.S))
    if COP.MELANGE.search(scripts):
        return None
    att = COP.attendus(src)
    cle, tailles = [], []
    for m in COP.FIELDSET.finditer(src):
        fid = m.group(2)
        vals = [html.unescape(v) for v in COP.VALEUR.findall(m.group(4))]
        if fid in att and att[fid] in vals and len(vals) >= 2:
            cle.append(LETTRES[vals.index(att[fid])])
            tailles.append(len(vals))
    return ("".join(cle), tailles) if cle else None


def pages(racine, chemins):
    if chemins:
        for c in chemins:
            yield os.path.abspath(c)
        return
    for dossier, sous, fichiers in os.walk(racine):
        sous[:] = [s for s in sous if s not in EXCLUS and not s.startswith(".")]
        if not os.path.relpath(dossier, racine).startswith("theme-"):
            continue
        for f in sorted(fichiers):
            if f.endswith(".html") and "synthese" not in f.lower():
                yield os.path.join(dossier, f)


def main(argv):
    muet, detail, strict = "--muet" in argv, "--detail" in argv, "--strict" in argv
    racine = os.path.abspath(argv[argv.index("--racine") + 1]) if "--racine" in argv else RACINE
    chemins = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--racine")]
    cles = []      # (type, chemin relatif, clé, motifs, moyenne hasard, seuil 95 %)
    for p in pages(racine, chemins):
        try:
            src = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        nom = os.path.basename(p).lower()
        r = cle_qcm(src) if nom.startswith("qcm") else cle_sequence(src)
        if not r or len(r[0]) < 6:
            continue
        cle, tailles = r
        moy, seuil = repere_hasard(tailles)
        cles.append(("QCM" if nom.startswith("qcm") else "séquence", os.path.relpath(p, racine), cle, motifs(cle), moy, seuil))
    if not cles:
        print("✘ rien n'a été lu : aucune clé de six réponses ou plus (QCM du gabarit maison, séquence à boutons radio)")
        return 2
    par = collections.Counter()
    signalees = []
    for typ, rel, cle, m, moy, seuil in cles:
        for c, n in m.items():
            par[c] += n
        if sum(m.values()) > seuil:
            signalees.append((typ, rel, cle, m, moy, seuil))
    if detail and not muet:
        for typ, rel, cle, m, moy, seuil in cles:
            print("  %s %s %s  %s  (%s ; hasard %.1f, seuil %d)" % ("⚠" if sum(m.values()) > seuil else "·", typ, rel, cle,
                                                                   " ".join("%s×%d" % (c, n) for c, n in sorted(m.items()) if n) or "aucun motif",
                                                                   moy, seuil))
    elif not muet:
        for typ, rel, cle, m, moy, seuil in signalees:
            print("  ⚠ %s %s %s  %s  (%d motif(s) ; le hasard en donne %.1f, 95 %% des clés au sort en ont %d au plus)"
                  % (typ, rel, cle, " ".join("%s×%d" % (c, n) for c, n in sorted(m.items()) if n), sum(m.values()), moy, seuil))
    nq = sum(1 for c in cles if c[0] == "QCM")
    moy_site = sum(sum(c[3].values()) for c in cles) / len(cles)
    moy_hasard = sum(c[4] for c in cles) / len(cles)
    print("%d clé(s) lues (%d QCM, %d séquence(s)) · M1 série : %d · M2 escalier : %d · M3 alternance : %d · M4 bloc répété : %d"
          " · M5 lettre majoritaire : %d · motifs forts par clé : %.2f (le hasard : %.2f) · clés signalées ⚠ : %d"
          % (len(cles), nq, len(cles) - nq, par["M1"], par["M2"], par["M3"], par["M4"], par["M5"], moy_site, moy_hasard,
             len(signalees)))
    print("📏 mesure (en essai) : aucune clé n'est refusée ; un ⚠ désigne une habitude d'écriture à relire, pas un hasard")
    if not signalees:
        print("✅ aucune clé de réponses ne dessine plus de motifs que le hasard")
    return 1 if (strict and signalees) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
