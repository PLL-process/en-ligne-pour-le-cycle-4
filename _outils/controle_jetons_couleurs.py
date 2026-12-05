#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Règle d'or n°381 (en essai depuis le 05/12/2026) : une couleur dit la même chose sur toutes les pages.

Sous la clé de voûte n°378. Pascal l'a dit des chaînes (« si on leur montre des chaînes horizontales, verticales…
ils ne sauront plus quoi faire ») : une convention qui change d'une page à l'autre se réapprend à chaque page. La
palette commune est `_outils/jetons/palette.json` — les valeurs que portaient déjà 326 pages sur 336, gelées le
05/12/2026 sur la carte blanche de Pascal. Skill `identite-visuelle-commune`.

CE QUI EST LU : les `<style>` de toute page `.html` sous `theme-*`, hors archive et `_generation/` (pages de renvoi
exclues). Les déclarations `--nom: valeur` des règles `:root` ; les couleurs écrites en dur ailleurs dans le CSS
(#rgb, #rrggbb), hors `@media print` (le papier est en noir sur blanc, n°358).

CE QUI EST RELEVÉ
  J1 ✘ un nom de la palette défini avec une autre valeur (« --input-bg: #0b1b39 » au lieu de #173666) ; une page dont
       le fond est clair (une synthèse pensée pour le papier) est comptée à part, en « variante claire », pas en J1 ;
  J2 ⚠ une page sans la palette commune (aucun `:root` qui définisse `--bg`) ;
  et, en mesure : couleurs écrites en dur par page (médiane), couleurs distinctes du site, couleurs « isolées »
  (présentes dans deux pages au plus : inventées pour une page), couleurs en dur égales à un jeton (elles pourraient
  s'écrire `var(--nom)`).

    python3 _outils/controle_jetons_couleurs.py                  # tout le site : les totaux et les J1
    python3 _outils/controle_jetons_couleurs.py --detail         # et les J2, page par page
    python3 _outils/controle_jetons_couleurs.py <page.html>…     # ces pages
    python3 _outils/controle_jetons_couleurs.py --strict <page>… # sortie 1 s'il reste un J1
    python3 _outils/controle_jetons_couleurs.py --palette <f.json> --json <sortie.json>

CODES DE SORTIE (n°299) : 0 mesure faite · 1 un J1, avec --strict seulement · 2 aucune page lue, palette illisible.
Règle en essai : sans --strict, le script ne refuse rien. Banc : `python3 _outils/tests_controle_jetons_couleurs.py`.
"""
import argparse
import collections
import json
import os
import re
import statistics
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PALETTE = os.path.join(RACINE, "_outils", "jetons", "palette.json")
THEMES = ("theme-1-objets-systemes-usages-interactions", "theme-2-structure-fonctionnement-comportement",
          "theme-3-creation-conception-realisation-innovations")
STYLE = re.compile(r"<style[^>]*>(.*?)</style>", re.S | re.I)
RACINE_CSS = re.compile(r":root[^{]*\{([^}]*)\}")
DECL = re.compile(r"(--[\w-]+)\s*:\s*([^;}]+)")
HEX = re.compile(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?\b")
RENVOI = re.compile(r"<meta[^>]+http-equiv=[\"']?refresh", re.I)


def norme(v):
    v = v.strip().lower().replace(" ", "")
    if re.fullmatch(r"#[0-9a-f]{3}", v):
        v = "#" + "".join(c * 2 for c in v[1:])
    return v


def clair(v):
    """Un fond clair (luminance relative > 0,5) : la variante papier d'une synthèse, pas un écart de la palette."""
    m = re.fullmatch(r"#([0-9a-f]{6})", v or "")
    if not m:
        return False
    r, g, b = (int(m.group(1)[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.5


def sans_impression(css):
    """Retire les blocs @media print (accolades équilibrées)."""
    sortie, i = [], 0
    for m in re.finditer(r"@media\s+print[^{]*\{", css):
        if m.start() < i:
            continue
        sortie.append(css[i:m.start()])
        prof, j = 1, m.end()
        while j < len(css) and prof:
            prof += {"{": 1, "}": -1}.get(css[j], 0)
            j += 1
        i = j
    sortie.append(css[i:])
    return "".join(sortie)


def lire(chemin, palette):
    with open(chemin, encoding="utf-8", errors="replace") as f:
        source = f.read()
    if RENVOI.search(source):
        return None
    css = re.sub(r"/\*.*?\*/", "", "\n".join(STYLE.findall(source)), flags=re.S)
    css = sans_impression(css)
    jetons = {}   # la DERNIÈRE déclaration gagne, comme dans la cascade CSS (un bloc posé plus bas, ex. un atelier
    for bloc in RACINE_CSS.findall(css):   # embarqué, redéfinit les jetons de toute la page)
        for nom, val in DECL.findall(bloc):
            jetons[nom] = norme(val)
    variante_claire = clair(jetons.get("--bg"))
    ecarts = [] if variante_claire else [(n, v, palette[n]) for n, v in sorted(jetons.items())
                                        if n in palette and v.startswith("#") and v != palette[n]]
    dur = [norme(h) for h in HEX.findall(RACINE_CSS.sub("", css))]
    return {
        "fichier": os.path.relpath(chemin, RACINE) if os.path.abspath(chemin).startswith(RACINE) else chemin,
        "palette_commune": "--bg" in jetons,
        "variante_claire": variante_claire,
        "J1": ecarts,
        "couleurs_en_dur": len(dur),
        "distinctes": sorted(set(dur)),
    }


def pages_du_site():
    for t in THEMES:
        for d, _, fs in os.walk(os.path.join(RACINE, t)):
            if "_archive" in d or "_generation" in d or ".git" in d:
                continue
            for f in sorted(fs):
                if f.endswith(".html"):
                    yield os.path.join(d, f)


def main():
    ap = argparse.ArgumentParser(description="n°381 (en essai) : une couleur dit la même chose sur toutes les pages.")
    ap.add_argument("pages", nargs="*")
    ap.add_argument("--palette", default=PALETTE, help="palette de référence (défaut : _outils/jetons/palette.json)")
    ap.add_argument("--detail", action="store_true")
    ap.add_argument("--strict", action="store_true", help="sortie 1 s'il reste un J1")
    ap.add_argument("--json", metavar="FICHIER")
    a = ap.parse_args()
    try:
        palette = {n: norme(x["valeur"]) for n, x in json.load(open(a.palette, encoding="utf-8"))["jetons"].items()}
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("Palette illisible (%s) : %s" % (a.palette, e), file=sys.stderr)
        return 2

    chemins = [os.path.abspath(p) for p in a.pages] if a.pages else list(pages_du_site())
    releves = []
    for c in chemins:
        try:
            r = lire(c, palette)
        except OSError as e:
            print("Lecture impossible : %s (%s)" % (c, e), file=sys.stderr)
            continue
        if r:
            releves.append(r)
    if not releves:
        print("Aucune page lue : le contrôle n'a rien vérifié (n°299).", file=sys.stderr)
        return 2

    valeurs_jetons = set(palette.values())
    usage = collections.Counter(h for r in releves for h in r["distinctes"])
    isolees = {h for h, n in usage.items() if n <= 2}
    n_j1 = 0
    for r in releves:
        if r["J1"]:
            n_j1 += len(r["J1"])
            print("✘ J1 %s : %s" % (r["fichier"], ", ".join("%s %s (palette %s)" % e for e in r["J1"])))
        if a.detail and not r["palette_commune"]:
            print("⚠ J2 %s : pas de palette commune" % r["fichier"])
        r["isolees"] = sorted(isolees & set(r["distinctes"]))
        r["egales_a_un_jeton"] = sorted(valeurs_jetons & set(r["distinctes"]))
    sans = sum(not r["palette_commune"] for r in releves)
    claires = sum(r["variante_claire"] for r in releves)
    pages_j1 = sum(bool(r["J1"]) for r in releves)
    med = statistics.median(r["couleurs_en_dur"] for r in releves)
    pages_isolees = sum(bool(r["isolees"]) for r in releves)
    print("Couleurs (n°381, en essai) — %d pages : %d avec la palette commune (dont %d en variante claire, papier), %d "
          "sans (J2) ; %d écart(s) de valeur dans %d page(s) (J1)"
          % (len(releves), len(releves) - sans, claires, sans, n_j1, pages_j1))
    print("  couleurs écrites en dur hors :root et hors impression : médiane %s par page ; %d couleurs distinctes sur le "
          "site, dont %d isolées (deux pages au plus) qui touchent %d pages" % (med, len(usage), len(isolees), pages_isolees))
    print("Bilan n°381 (en essai) : J1 %d dans %d pages · sans palette %d · couleurs distinctes %d · isolées %d"
          % (n_j1, pages_j1, sans, len(usage), len(isolees)))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(releves, f, ensure_ascii=False, indent=1)
    return 1 if (a.strict and n_j1) else 0


if __name__ == "__main__":
    sys.exit(main())
