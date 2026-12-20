#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Écrit le « dit » des consignes encore sans voix (règle d'or n°379) : ce que Piper prononce, quand le texte affiché
se lirait mal à l'oreille. Le texte affiché ne change jamais.

    python3 _outils/voix_consignes/dire.py              # toutes les fiches voix/consignes.json : les prises « à produire »
    python3 _outils/voix_consignes/dire.py --montrer    # n'écrit rien : texte et « dit » côte à côte

Né le 20/12/2026 (révision des trois thèmes, carte blanche de Pascal) : 426 consignes n'avaient pas de voix, et la
proposition de `relire_dit.py --proposer` laissait des pictogrammes (« ✍️ » devenait un sélecteur de variante isolé),
des unités doublées (« 6 watts (watts) », « 12 volts, en volts »), des heures (« 2 h »), des adresses IP et des sigles
que la voix lit comme un mot. Ce passage les écrit comme ils se disent :
  · pictogrammes et emojis retirés ; ① ② … dits « un : », « deux : » ; une flèche « → » dite « puis » ;
  · unités en toutes lettres (celles de `relire_dit.UNITES`, plus « h », « µg/m³ », « m² », « m³ », « € »), au singulier
    après 1 ; l'unité répétée entre parenthèses retirée ;
  · une adresse IP lue « 192 point 168 point 1 point 10 » ;
  · un sigle épelé lettre par lettre (« Q C M ») — sauf LED, dit « lède » comme Pascal l'a validé le 20/12/2026, et les
    mots français écrits en capitales (OUI, NON, SI, ALORS…), dits comme des mots ;
  · « Packet Tracer » reste « Packet Tracer » (Pascal, 20/12/2026 à 17 h 10 : « Packet Tracer » se dit « Packet
    Tracer » ; « Paquette Traceur » est retiré).
Une consigne déjà produite, écoutée ou validée garde son « dit ».
"""
import glob
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DEPOT = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, ICI)
import relire_dit  # noqa: E402

CERCLES = dict(zip("①②③④⑤⑥⑦⑧⑨⑩", ["un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix"]))
MOTS_CAPITALES = {"OUI", "NON", "SI", "ALORS", "SINON", "TANT", "QUE", "FIN", "ET", "OU", "PAS", "LE", "LA", "LES", "DE",
                  "DU", "DES", "UN", "UNE", "EN", "AU", "AUX", "TON", "TA", "TES", "SON", "SA", "SES", "IL", "ELLE", "QUI",
                  "QUOI", "VRAI", "FAUX", "DEBUT", "DÉBUT", "AVANT", "APRÈS", "APRES", "TOUT", "TOUS", "BIEN", "MAL",
                  "SEUL", "ICI", "LUI", "PLUS", "MOINS", "RIEN", "JAMAIS", "TOUJOURS", "DEUX", "TROIS", "DANS", "SUR",
                  "SOUS", "POUR", "PAR", "AVEC", "SANS", "EST", "SONT", "MAIS", "DONC", "CAR", "NI", "NE", "CE", "CES",
                  "MON", "MA", "MES", "VOS", "NOS", "LEUR", "TOI", "MOI", "NOM", "CODE", "BANC", "PUIS", "PORT", "FOIS", "BAS", "HAUT", "ROUGE", "VERT", "BLEU", "LENT", "FORT", "DUR", "VITE", "OUVERT", "FERMÉ", "MARCHE", "ARRÊT", "ARRET"}
DITS = {"LED": "lède", "LEDs": "lèdes", "FAST": "fast", "SysML": "sise-ème-èle", "Wi-Fi": "ouifi", "WiFi": "ouifi"}
EXTRAS = [
    (r"(?<=\d)\s?µg/m³", " microgrammes par mètre cube"), (r"(?<=\d)\s?µs\b", " microsecondes"), (r"(?<=\d)\s?m²", " mètres carrés"),
    (r"(?<=\d)\s?m³", " mètres cubes"), (r"(?<=\d)\s?€", " euros"), (r"(?<=\d)\s?m/min\b", " mètres par minute"),
    (r"(?<=\d)\s?m/s\b", " mètres par seconde"), (r"(?<=\d)\s?h\b(?!\s?\d)", " heures"),
    (r"(?<=\d)\s?h\s?(?=\d)", " heures "), (r"(?<=\d)\s?m\b", " mètres"), (r"(?<=\d)\s?g\b", " grammes"),
    (r"(?<=\d)\s?kg\b", " kilogrammes"), (r"(?<=\d)\s?L\b", " litres"), (r"(?<=\d)\s?mL\b", " millilitres"),
]


def epeler(mot):
    return " ".join(mot)


def dire(texte):
    t = texte.replace("\ufe0f", "").replace("\u200d", "")
    t = t.replace("🅰", "A").replace("🅱", "B").replace("🅲", "C")
    t = re.sub(r"(?<=\w)·\w+", "", t)            # « sûr·e » se dit « sûr »
    t = re.sub(r"\s*\(°C\)", "", t) if "degrés Celsius" in t else t
    t = re.sub(r"[▶►⏭⏮⏯⊕]", " ", t)
    for c, mot in CERCLES.items():
        t = t.replace(c, " %s : " % mot)
    t = re.sub(r"\s*[→⇒➜]\s*", " puis ", t)
    t = re.sub(r"\b(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})\b", r"\1 point \2 point \3 point \4", t)
    for motif, mot in relire_dit.UNITES + EXTRAS:
        t = re.sub(motif, mot, t)
    for motif, mot in relire_dit.ABREV:
        t = re.sub(motif, mot, t)
    # l'unité répétée en clair à côté de son symbole : « 6 watts (watts) », « 12 volts, en volts », « 12 volts (en volts) »
    t = re.sub(r"\b(\w+s)\s*\((?:en\s+)?\1\)", r"\1", t)
    t = re.sub(r"\b(\w+s),\s*en\s+\1\b", r"\1", t)
    t = re.sub(r"\b1 (minute|seconde|heure|mètre|watt|volt|degré|kilomètre|centimètre|litre|euro)s\b", r"1 \1", t)
    t = relire_dit.PICTO.sub(" ", t)
    for mot, dit in DITS.items():
        t = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(mot), dit, t)

    def sigle(m):
        s = m.group(1)
        if s in MOTS_CAPITALES or s in relire_dit.ROMAINS or len(s.rstrip("0123456789")) > 4:
            return s.lower()   # un mot écrit en capitales pour insister (PROGRAMME, SEUIL) se dit comme un mot
        lettres = re.match(r"([A-Z]+)(\d?)$", s)
        if not lettres:
            return s
        return epeler(lettres.group(1)) + ((" " + lettres.group(2)) if lettres.group(2) else "")
    t = relire_dit.SIGLE.sub(sigle, t)
    t = re.sub(r"(?<![\w-])[A-ZÀ-ÖØ-Þ]{5,}(?![\w-])", lambda m: m.group(0).lower(), t)
    t = re.sub(r"\(\s*([^()]*?)\s*\)", r"(\1)", t)
    t = re.sub(r"\(\)", "", t)
    t = re.sub(r":\s*:", ":", t)
    t = re.sub(r"\s+", " ", t).replace(" ,", ",").replace(" .", ".").replace(" :", " :").strip()
    t = re.sub(r"^[:;,.\s]+", "", t)
    return t


def fiches():
    return sorted(glob.glob(os.path.join(DEPOT, "theme-*", "**", "voix", "consignes.json"), recursive=True))


def main(argv):
    montrer = "--montrer" in argv
    n = 0
    for f in fiches():
        d = json.load(open(f, encoding="utf-8"))
        change = False
        for lst in d.get("pages", {}).values():
            for c in (lst if isinstance(lst, list) else lst.get("consignes", [])):
                if c.get("prise") != "à produire":
                    continue
                nouveau = dire(c["texte"])
                if montrer:
                    print("T:", c["texte"][:200], "\nD:", nouveau[:200], "\n")
                if c.get("dit") != nouveau:
                    c["dit"] = nouveau
                    change = True
                n += 1
        if change and not montrer:
            with open(f, "w", encoding="utf-8") as h:
                json.dump(d, h, ensure_ascii=False, indent=2)
                h.write("\n")
    print("%d consigne(s) « à produire » : « dit » %s" % (n, "montré" if montrer else "écrit"))
    return 0 if n else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
