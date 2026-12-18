# -*- coding: utf-8 -*-
"""Pose (ou met à jour) l'infobulle des compétences dans les pages qui portent des étiquettes 5e_C4.1…

    python3 _outils/infobulle_competences/poser.py <page.html> […]     # ces pages
    python3 _outils/infobulle_competences/poser.py --tout              # toutes les pages concernées du dépôt

Règle d'or n°388. Le bloc (style, données des codes de la page, script) se place juste avant `</head>`, entre
deux marqueurs. Les données sont ENGENDRÉES ici, à partir de `data_competences.py` (compétence, compétence du
programme dont elle dépend, domaines du socle) : on ne les écrit jamais à la main dans une page.
Une page sans étiquette de compétence ne reçoit rien (et perd un bloc devenu inutile).
"""
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
sys.path.insert(0, str(ICI.parent))
import data_competences as D  # noqa: E402
from controle_competences import SOCLE  # noqa: E402

VERSION = "v1"
DEBUT = ("<!-- infobulle-competences %s : début — infobulle des étiquettes de compétence ; source unique : "
         "_outils/infobulle_competences/ (poser.py). Ne pas le modifier dans la page. -->" % VERSION)
FIN = "<!-- infobulle-competences %s : fin -->" % VERSION
_BLOC = re.compile(r"<!-- infobulle-competences [^ ]+ : début.*?<!-- infobulle-competences [^ ]+ : fin -->\n?", re.S)
# une précision entre parenthèses peut suivre le code : « 3e_C4.2 (appui) », « 4e_C2.2 (rappel, séance 4) » (n°390)
_ETQ = re.compile(r'<[a-zA-Z0-9]+[^>]*\bclass="[^"]*\bbadge\b[^"]*\bcode\b[^"]*"[^>]*>\s*([345]e_C\d\.\d+)(?: \([^()<]*\))?\s*<')
EXCLUS = ("_archive-anciennes-versions", "node_modules", ".git", "_generation")


def connaissances():
    f = ICI / "connaissances.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def donnees(code):
    niv, sous = code.split("_")
    famille = sous.split(".")[0]
    for c, texte, doms in D.COMP_BY_LEVEL[niv][famille]:
        if c == sous:
            pt, _d, theme = D.C_PARENT[famille]
            k = connaissances().get(code)
            if not k:
                return None                      # `construire_connaissances.py --ecrire` n'a pas rattaché ce code
            return {"k": {"e": k["ensemble"], "l": k["etiquette"], "c": k["connaissances"]}, "t": texte, "n": niv, "p": famille, "pt": pt, "th": theme,
                    "s": [[d, SOCLE[d]] for d in [x.strip() for x in doms.split(",")] if d in SOCLE]}
    return None


def codes_de(html):
    return sorted(set(_ETQ.findall(html)))


def bloc(codes):
    d = {c: donnees(c) for c in codes}
    d = {c: v for c, v in d.items() if v}
    if not d:
        return ""
    css = (ICI / "infobulle.css").read_text(encoding="utf-8")
    js = (ICI / "infobulle.js").read_text(encoding="utf-8")
    js_json = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (DEBUT + "\n<style>\n" + css + "</style>\n<script type=\"application/json\" id=\"infobulle-comp-donnees\">"
            + js_json + "</script>\n<script>\n" + js + "</script>\n" + FIN + "\n")


def poser(html):
    b = bloc(codes_de(re.sub(_BLOC, "", html)))
    if len(_BLOC.findall(html)) > 1:
        raise ValueError("plusieurs blocs de l'infobulle dans la page")
    if _BLOC.search(html):
        return _BLOC.sub(lambda _m: b, html, count=1)
    if not b:
        return html
    if html.count("</head>") == 1:
        return html.replace("</head>", b + "</head>", 1)
    if "</head>" not in html and html.count("<body") == 1:      # page engendrée dont l'entête n'est pas refermée
        return html.replace("<body", b + "<body", 1)
    i, j = html.find("</head>"), html.find("<body")
    if 0 <= i < j:   # un second </head> dans une chaîne de script, après <body> (vues « en pièces », 11/12/2026) : la vraie
        return html[:i] + b + html[i:]   # tête est la première, refermée avant <body>
    raise ValueError("pas de </head> unique où poser l'infobulle")


def en_attente():
    f = ICI / "en_attente.json"
    return json.loads(f.read_text(encoding="utf-8")).get("prefixes", []) if f.exists() else []


def pages_concernees():
    att = en_attente()
    for p in sorted(RACINE.rglob("*.html")):
        if any(x in p.parts for x in EXCLUS) or any(str(p.relative_to(RACINE)).startswith(x) for x in att):
            continue
        t = p.read_text(encoding="utf-8", errors="replace")
        if codes_de(t) or _BLOC.search(t):
            yield p


def main(args):
    if not args:
        print(__doc__); return 2
    pages = list(pages_concernees()) if args == ["--tout"] else [pathlib.Path(a) for a in args]
    code = n = 0
    for p in pages:
        avant = p.read_text(encoding="utf-8")
        try:
            apres = poser(avant)
        except ValueError as e:
            print("  ✘ %s — %s" % (p, e)); code = 1; continue
        if apres != avant:
            p.write_text(apres, encoding="utf-8"); n += 1
    print("%d page(s) lue(s), %d modifiée(s)" % (len(pages), n))
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
