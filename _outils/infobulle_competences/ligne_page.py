# -*- coding: utf-8 -*-
"""Règle d'or n°390 — poser la ligne des compétences sous le titre d'une page d'élève qui n'en a pas.

    python3 _outils/infobulle_competences/ligne_page.py --syntheses [--verifier]
    python3 _outils/infobulle_competences/ligne_page.py <page.html> --depuis <page.html qui porte les codes> [--verifier]
    python3 _outils/infobulle_competences/ligne_page.py <page.html> --codes 3e_C7.1 [4e_C7.1 …] [--verifier]

Pascal, 11/12/2026 : « Partout elles doivent être impérativement à la première page », puis, sur la question des
synthèses, des lexiques et des ateliers : « Tu as carte blanche » — oui, partout. Une synthèse élève accompagne une
séquence (ou un TP) : ses compétences sont celles de la ligne d'étiquettes de cette page-là, lue dans le lien
« ← Séquence » de sa barre de navigation (`nav#navharm`). Rien n'est inventé : sans page source lisible, ou sans code
dans sa ligne, la page est refusée et dite.

Ce que fait l'outil, et rien d'autre :
  · la ligne `<div class="badges ligne-comp">` — « Niveau 3e » puis une étiquette `badge code` par code, dans l'ordre
    de la page source — sous le titre `<h1>` et son sous-titre, avant la barre d'outils et la première carte ;
  · son style, une fois, avant `</head>` (`<style id="ligne-comp-css">`) : des pastilles qui prennent la couleur du
    texte de la page (aucune couleur ajoutée, n°381), plus petites à l'impression (deux pages A4, n°316) ;
  · les bulles : `intituler_codes.poser_texte` puis `infobulle_competences/poser.py` (n°388).
Une page qui a déjà une ligne d'étiquettes n'est pas touchée.

Sortie : 0 fait (ou, avec --verifier, rien à faire) · 1 (--verifier) une page sans ligne · 2 une page refusée.
"""
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
if str(ICI.parent) not in sys.path:
    sys.path.append(str(ICI.parent))   # en dernier : un générateur qui charge ce module garde ses propres modules devant
import intituler_codes  # noqa: E402
# Le poseur de la bulle, chargé par son chemin et sous un nom à lui : un `import poser` aurait inscrit « poser » dans
# sys.modules, et le générateur qui charge ce module ne trouvait plus SON `poser` (`build_qcm.py` des ateliers, 11/12/2026).
import importlib.util as _iu  # noqa: E402
_spec = _iu.spec_from_file_location("infobulle_competences_poser", ICI / "poser.py")
INFOBULLE = _iu.module_from_spec(_spec)
_spec.loader.exec_module(INFOBULLE)
en_attente = INFOBULLE.en_attente   # les pages réservées par une autre session attendent sa fin

EXCLUS = ("_archive-anciennes-versions", "node_modules", ".git", "_generation")
LIGNE = re.compile(r'<div class="badges(?: [^"]*)?"[^>]*>(.*?)</div>', re.S)
# l'étiquette entière : le code, et sa précision s'il en a une (« 3e_C3.4 (appui) ») — elle passe telle quelle
ETQ_CODE = re.compile(r'<span[^>]*class="[^"]*\bbadge\b[^"]*\bcode\b[^"]*"[^>]*>\s*([345]e_C\d\.\d+(?: \([^()<]*\))?)\s*<')
NAV = re.compile(r'<nav id="navharm".*?</nav>', re.S)
LIEN_SEQ = re.compile(r'href="([^"#]*(?:^|/)?(?:sequence|tp_)[^"#/]*\.html)')
STYLE = ('<style id="ligne-comp-css">\n'
         "/* La ligne des compétences au premier écran, une étiquette par code, chacune avec sa bulle (règles d'or n°388 et\n"
         "   n°390, 11/12/2026). Elle prend la couleur du texte de la page ; plus petite à l'impression (n°316). */\n"
         ".badges.ligne-comp{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:6px auto 12px}\n"
         ".badges.ligne-comp .badge{display:inline-block;padding:2px 10px;border:1px solid currentColor;border-radius:999px;"
         "font-size:.82em;font-weight:600;line-height:1.4;background:transparent}\n"
         "@media print{.badges.ligne-comp{margin:0 auto 4px;gap:4px}.badges.ligne-comp .badge{font-size:7.5pt;padding:0 6px}}\n"
         "</style>\n")


class Refus(Exception):
    pass


def codes_de_la_page(html):
    m = LIGNE.search(html)
    out = []
    for c in ETQ_CODE.findall(m.group(1) if m else ""):
        if c not in out:
            out.append(c)
    return out


def ligne(codes):
    niveaux = sorted({c[:2] for c in codes}, key=lambda n: -int(n[0]))
    tete = ("Niveau " + niveaux[0]) if len(niveaux) == 1 else " · ".join(niveaux)
    return ('<div class="badges ligne-comp"><span class="badge niveau">%s</span> %s</div>\n'
            % (tete, " ".join('<span class="badge code">%s</span>' % c for c in codes)))


def poser(html, codes):
    """La page avec sa ligne de compétences sous le titre (et son style, et les bulles)."""
    if LIGNE.search(html) and codes_de_la_page(html):
        return html
    if not codes:
        raise Refus("aucun code à poser")
    m = LIGNE.search(html)
    if m:   # une ligne d'étiquettes sans code (niveau, thème…) : les codes y entrent, après le niveau — pas de seconde ligne
        mn = re.search(r'<span[^>]*class="[^"]*\bniveau\b[^"]*"[^>]*>.*?</span>', m.group(1), re.S)
        i = m.start(1) + (mn.end() if mn else 0)
        etq = " ".join('<span class="badge code">%s</span>' % c for c in codes)
        page = html[:i] + (" " if mn else "") + etq + ("" if mn else " ") + html[i:]
        return INFOBULLE.poser(intituler_codes.poser_texte(page))
    i = html.find("</h1>")
    if i < 0:
        raise Refus("pas de titre <h1> sous lequel poser la ligne")
    i += len("</h1>")
    m = re.match(r'\s*<p\b[^>]*>.*?</p>[ \t]*\n?', html[i:], re.S)   # le sous-titre, s'il suit le titre
    if m and m.end() < 900:
        i += m.end()
    else:
        while i < len(html) and html[i] in " \t":
            i += 1
        if html[i:i + 1] == "\n":
            i += 1
    page = html[:i] + ligne(codes) + html[i:]
    if 'id="ligne-comp-css"' not in page:
        j = page.find("</head>")
        if j < 0:
            j = page.find("<body")
        if j < 0:
            raise Refus("ni </head> ni <body> où poser le style")
        page = page[:j] + STYLE + page[j:]
    page = intituler_codes.poser_texte(page)
    return INFOBULLE.poser(page)


def source_des_codes(p, html):
    m = NAV.search(html)
    if not m:
        raise Refus("pas de barre de navigation (nav#navharm) qui mène à la séquence")
    for lien in re.findall(r'href="([^"#]+)"', m.group(0)):
        if re.search(r'(^|/)(sequence|tp_)[^/]*\.html$', lien):
            s = (p.parent / lien).resolve()
            if s.is_file():
                return s
    raise Refus("aucun lien de la navigation ne mène à une séquence ou à un TP lisible")


def syntheses(racine=RACINE):
    att = en_attente()
    for p in sorted(pathlib.Path(racine).rglob("synthese_eleve*.html")):
        if not any(x in p.parts for x in EXCLUS) and not any(str(p.relative_to(racine)).startswith(a) for a in att):
            yield p


def main(args):
    verifier = "--verifier" in args
    args = [a for a in args if a != "--verifier"]
    taches = []
    if args[:1] == ["--syntheses"]:
        taches = [(p, None) for p in syntheses()]
    elif len(args) == 3 and args[1] == "--depuis":
        taches = [(pathlib.Path(args[0]), pathlib.Path(args[2]))]
    elif len(args) >= 3 and args[1] == "--codes" and all(re.fullmatch(r"[345]e_C\d\.\d+", c) for c in args[2:]):
        taches = [(pathlib.Path(args[0]), list(args[2:]))]   # les codes donnés tels quels (page sans séquence lisible)
    else:
        print(__doc__)
        return 2
    code = manquantes = faites = 0
    for p, src in taches:
        html = p.read_text(encoding="utf-8")
        if LIGNE.search(html) and codes_de_la_page(html):
            continue
        try:
            if isinstance(src, list):
                codes, s = src, pathlib.Path("(codes donnés)")
            else:
                s = src or source_des_codes(p, html)
                codes = codes_de_la_page(s.read_text(encoding="utf-8"))
            if not codes:
                raise Refus("la page source %s n'a pas de ligne d'étiquettes de codes" % s.name)
            if verifier:
                manquantes += 1
                print("  ✘ %s — sans ligne de compétences (à poser depuis %s : %s)" % (p, s.name, " ".join(codes)))
                continue
            p.write_text(poser(html, codes), encoding="utf-8")
            faites += 1
        except Refus as e:
            print("  ✘ %s — REFUSÉ : %s" % (p, e))
            code = 2
    if verifier:
        print("%d page(s) lue(s), %d sans ligne" % (len(taches), manquantes))
        return code or (1 if manquantes else 0)
    print("%d page(s) lue(s), %d ligne(s) posée(s)" % (len(taches), faites))
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
