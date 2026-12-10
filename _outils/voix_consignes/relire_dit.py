#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Relit ce que la voix dirait mal (règle d'or n°379, en essai) — avant de produire une prise avec Piper.

    python3 _outils/voix_consignes/relire_dit.py                 # toutes les pages élèves : les totaux, puis le détail
    python3 _outils/voix_consignes/relire_dit.py <page.html>…    # ces pages
    python3 _outils/voix_consignes/relire_dit.py --muet          # les totaux seuls
    python3 _outils/voix_consignes/relire_dit.py --proposer      # écrit un « dit » proposé dans voix/consignes.json
    python3 _outils/voix_consignes/relire_dit.py --strict        # sortie 1 s'il reste une consigne à relire

L'IDÉE (veille du 09/12/2026). Le skill `accessibilite-dys` de `brissonjo-sudo/Skills-accessibilite` (MIT, en français)
tient une règle « lisibilité à voix haute » : un texte qui sera lu par une synthèse vocale ne doit pas perdre son sens
à l'oreille — pas d'emoji qui porte le sens, pas de symbole que la voix saute ou épelle, pas d'abréviation que la voix
lit comme un mot. L'idée est réécrite ici de zéro pour les consignes du dépôt : le champ « dit » de `voix/consignes.json`
(ce que Piper prononce, différent du texte affiché quand il le faut — skill `voix-consignes`) se relit AVANT la prise,
et non à l'oreille après coup. Rien de tiers n'est copié ni exécuté ; Python 3, bibliothèque standard.

CE QU'IL RELÈVE, consigne par consigne (sur le « dit » de la fiche quand elle existe, sinon sur le texte lu)
  P1  un pictogramme ou un emoji qui porte un sens (✔, ✘, →, ⚠, 🔊, 🔑…) : la voix le saute, la consigne « coche ✔ »
      devient « coche » ;
  P2  une unité ou un symbole abrégé que la voix épelle ou lit de travers : « °C », « % », « km/h », « n° », « ≤ », « × »,
      « cm », « ms », « kb/s », « Wh »… — « 20 °C » se dit « vingt degrés Celsius » ;
  P3  un sigle en capitales (LED, USB, TBT, QCM, CRCN, DEL…) : Piper le lit parfois comme un mot (« lède ») ; à écrire
      lettre par lettre dans le « dit » (« L E D ») ou en toutes lettres quand le cours le dit ainsi ;
  P4  une abréviation de l'écrit (« ex. », « etc. », « cf. », « p. », « env. ») ;
  P5  une parenthèse ou un tiret long au milieu de la phrase : la voix ne marque pas la coupure, le sens s'embrouille —
      à juger (⚠, jamais compté dans --strict).
Ce qu'il ne lit pas : un mot technique mal prononcé (seule l'oreille le dit — « validée à l'oreille » reste la prise de
Pascal), un nombre décimal (Piper lit « 3,5 » correctement), les lettres seules (« le port A0 » est lu « A zéro »).

--proposer : pour chaque consigne encore « à produire » dont le « dit » est le texte, écrit un « dit » proposé — les
symboles P2 et abréviations P4 remplacés en toutes lettres, les pictogrammes P1 retirés quand ils ne portent pas la
phrase (un ✔ ou un → au milieu d'une phrase reste signalé, pas remplacé) ; un sigle P3 n'est jamais changé seul (le
dépôt dit « la DEL » ou « L E D » selon le cours) ; une prise déjà faite n'est jamais touchée.

CODES DE SORTIE (n°299) : 0 relu (mesure) · 1 avec --strict, une consigne à produire garde un P1 à P4 · 2 rien lu.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun  # noqa: E402

# P1 — pictogrammes et emojis (plages Unicode : symboles divers, flèches, dingbats, emoji)
PICTO = re.compile("[←-⇿☀-➿⬀-⯿\U0001f300-\U0001faff✅❌✔✘⚠]")
# P2 — unités et symboles que la voix épelle ou lit de travers ; (motif, ce qu'on dit)
UNITES = [
    (r"(?<=\d)\s?°C\b", " degrés Celsius"), (r"(?<=\d)\s?°\b", " degrés"), (r"(?<=\d)\s?%", " pour cent"),
    (r"\bkm/h\b", "kilomètres par heure"), (r"\bkb/s\b", "kilobits par seconde"), (r"\bMb/s\b", "mégabits par seconde"),
    (r"(?<=\d)\s?km\b", " kilomètres"), (r"(?<=\d)\s?cm\b", " centimètres"), (r"(?<=\d)\s?mm\b", " millimètres"),
    (r"(?<=\d)\s?ms\b", " millisecondes"), (r"(?<=\d)\s?min\b", " minutes"), (r"(?<=\d)\s?s\b", " secondes"),
    (r"(?<=\d)\s?Wh\b", " wattheures"), (r"(?<=\d)\s?kWh\b", " kilowattheures"), (r"(?<=\d)\s?W\b", " watts"),
    (r"(?<=\d)\s?mA\b", " milliampères"), (r"(?<=\d)\s?V\b", " volts"), (r"(?<=\d)\s?A\b", " ampères"),
    (r"(?<=\d)\s?Ω\b", " ohms"), (r"(?<=\d)\s?kΩ\b", " kilo-ohms"), (r"(?<=\d)\s?Mo\b", " mégaoctets"),
    (r"(?<=\d)\s?Go\b", " gigaoctets"), (r"(?<=\d)\s?ko\b", " kilo-octets"), (r"(?<=\d)\s?lux\b", " lux"),
    (r"\bn°\s?", "numéro "), (r"\s?≤\s?", " inférieur ou égal à "), (r"\s?≥\s?", " supérieur ou égal à "),
    (r"\s?≠\s?", " différent de "), (r"(?<=\d)\s?×\s?(?=\d)", " fois "), (r"\s?±\s?", " plus ou moins "),
]
# P3 — sigles : deux capitales ou plus, hors nombres romains courts et hors codes du référentiel (C4.1, 5e_C4)
SIGLE = re.compile(r"(?<![\w/])([A-Z]{2,}[0-9]?)(?![\w.])")
ROMAINS = {"II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII"}
# P4 — abréviations de l'écrit ; (motif, ce qu'on dit)
ABREV = [(r"\bex\.\s?:?", "par exemple "), (r"\betc\.", "et cætera"), (r"\bcf\.", "voir"), (r"\bp\.\s?(?=\d)", "page "),
         (r"\benv\.", "environ"), (r"\bmax\.", "maximum"), (r"\bmin\.", "minimum")]
# P5 — parenthèse ou tiret long au milieu d'une phrase
COUPURE = re.compile(r"\w[^.!?]*\([^)]{4,}\)[^.!?]*\w|\s[—–]\s")


def releves(dit):
    """[(code, ce qui est vu)] pour un « dit »."""
    vus = []
    picto = PICTO.findall(dit)
    if picto:
        vus.append(("P1", "pictogramme « %s »" % " ".join(dict.fromkeys(picto))))
    for motif, _ in UNITES:
        m = re.search(motif, dit)
        if m:
            vus.append(("P2", "symbole ou unité « %s »" % m.group(0).strip()))
    sigles = [s for s in SIGLE.findall(dit) if s not in ROMAINS]
    if sigles:
        vus.append(("P3", "sigle « %s »" % " ».« ".join(dict.fromkeys(sigles))))
    for motif, _ in ABREV:
        m = re.search(motif, dit)
        if m:
            vus.append(("P4", "abréviation « %s »" % m.group(0).strip()))
    if COUPURE.search(dit):
        vus.append(("P5", "parenthèse ou tiret au milieu de la phrase (à juger)"))
    return vus


def proposer(dit):
    """Le « dit » proposé : unités et abréviations en toutes lettres, pictogrammes de tête ou de fin retirés."""
    p = dit
    for motif, mot in UNITES:
        p = re.sub(motif, mot, p)
    for motif, mot in ABREV:
        p = re.sub(motif, mot, p)
    p = PICTO.sub(lambda m: "" if m.start() < 3 or m.end() > len(p) - 3 else m.group(0), p)
    p = re.sub(r"\s+", " ", p).replace(" ,", ",").replace(" .", ".").strip()
    return p


def lire(page):
    with open(page, encoding="utf-8", errors="replace") as f:
        source = f.read()
    if re.search(r"<meta[^>]+http-equiv=[\"']?refresh", source, re.I):
        return None
    return commun.consignes(source)


def main(argv):
    muet, strict, ecrire = "--muet" in argv, "--strict" in argv, "--proposer" in argv
    args = [a for a in argv if not a.startswith("--")]
    lues = n_consignes = a_relire = proposees = 0
    par = {c: 0 for c in ("P1", "P2", "P3", "P4", "P5")}
    detail = []
    for page in commun.pages(args):
        if not os.path.isfile(page):
            continue
        cons = lire(page)
        if cons is None:
            continue
        lues += 1
        fiche = commun.lire_fiche(page)
        nom = os.path.basename(page)
        entrees = {c["id"]: c for c in fiche.get("pages", {}).get(nom, {}).get("consignes", [])}
        change = False
        for ident, texte, _ in cons:
            n_consignes += 1
            e = entrees.get(ident)
            dit = e["dit"] if e else texte
            prise = e["prise"] if e else "à produire"
            vus = releves(dit)
            for code, _ in vus:
                par[code] += 1
            durs = [v for v in vus if v[0] != "P5"]
            if durs and prise == "à produire":
                a_relire += 1
            if vus:
                detail.append((os.path.relpath(page, commun.RACINE), ident, prise, dit, vus))
            if ecrire and e and prise == "à produire" and e["dit"] == e["texte"] and durs:
                nouveau = proposer(dit)
                if nouveau != dit:
                    e["dit"] = nouveau
                    proposees += 1
                    change = True
        if change:
            commun.ecrire_fiche(page, fiche)
    if not lues:
        print("✘ rien n'a été lu : aucune page élève trouvée")
        return 2
    if not muet:
        for ou, ident, prise, dit, vus in detail:
            print("  %s %s %s [%s] « %s »\n      %s" % ("✘" if strict and prise == "à produire" and any(v[0] != "P5" for v in vus)
                                                      else "⚠", ou, ident, prise, dit[:90],
                                                      " · ".join("%s %s" % v for v in vus)))
    print("Relecture du « dit » (n°379, en essai) — %d page(s), %d consigne(s) · P1 pictogramme : %d · P2 unité ou "
          "symbole : %d · P3 sigle : %d · P4 abréviation : %d · P5 coupure à juger : %d · consignes à produire encore à "
          "relire : %d" % (lues, n_consignes, par["P1"], par["P2"], par["P3"], par["P4"], par["P5"], a_relire))
    if ecrire:
        print("  %d « dit » proposé(s) écrit(s) dans les fiches (à relire avant la prise)" % proposees)
    if not a_relire:
        print("✅ aucune consigne à produire ne garde un pictogramme, un symbole, un sigle ou une abréviation que la voix "
              "lirait mal")
    return 1 if (strict and a_relire) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
