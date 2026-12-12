# -*- coding: utf-8 -*-
"""Règle d'or n°390 — la ligne des compétences s'affiche au premier écran de chaque page, chaque étiquette avec sa bulle.

    python3 _outils/infobulle_competences/premier_ecran.py <page.html> […]      # range ces pages
    python3 _outils/infobulle_competences/premier_ecran.py --tout                # toutes les pages concernées du dépôt
    python3 _outils/infobulle_competences/premier_ecran.py --verifier [--tout | <page.html> …]   # dit, ne change rien

Pascal, le 11/12/2026, sur la page entière de 3e_C9.2 (ligne d'étiquettes sous le billet d'entrée, à 2 600 px du
haut) : « Partout elles doivent être impérativement à la première page comme sur la capture d'écran. Ici elles sont
manquantes. » La capture est celle de 5e_C4.1 (règle n°388) : la ligne d'étiquettes juste sous le titre et la barre
d'outils, avant « 🎯 Avant de commencer : trois choses à lire ».

Deux gestes, sur la ligne `<div class="badges">` seulement (rien d'autre de la page ne bouge) :
  1. UNE ÉTIQUETTE = UN CODE. « 4e_C7.1 · C7.2 · C7.3 », « 5e_C9.1 → C9.3 », « 3e_C7.1 · 3e_C7.2 · 3e_C8.1 »
     deviennent une étiquette `badge code` par code (les codes sont lus par `_outils/intituler_codes.py`, qui sait
     les plages et la transmission du niveau). Une étiquette de code sans la classe `code` la reçoit. Une précision
     reste entre parenthèses après le code : « 3e_C4.2 (appui) », « 4e_C2.2 (rappel, séance 4) ». Sans cela,
     `poser.py` ne reconnaît pas l'étiquette et elle n'a pas de bulle (n°388).
  2. EN TÊTE DE L'OUVERTURE. Dans une page qui a le volet d'ouverture `#ouverture` (n°311), la ligne passe juste
     après son bouton (`<summary>`) : c'est le premier bloc de la séance 1, et le premier écran du mode mission, qui
     s'ouvre sur ce volet. Une page sans volet (QCM, TP, pages engendrées de 3e_C9.2) garde sa place : la ligne y est
     déjà sous le titre (mesuré au navigateur le 11/12/2026 : 84 pages sur 84).

Dès la séance 2, le volet se replie (n°311 : « l'élève voit sa séance, pas le décor ») : la ligne se replie avec lui,
comme avant.

Sortie : 0 rien à faire (ou fait) · 1 (--verifier) une page à ranger · 2 rien lu, ou une ligne illisible.
"""
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
sys.path.insert(0, str(ICI.parent))
import intituler_codes as I  # noqa: E402
import importlib.util as _iu  # noqa: E402  (chargé par son chemin : pas de module « poser » inscrit dans sys.modules)
_spec = _iu.spec_from_file_location("infobulle_competences_poser", ICI / "poser.py")
_P = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_P)
en_attente = _P.en_attente  # les pages réservées par une autre session attendent sa fin

EXCLUS = ("_archive-anciennes-versions", "node_modules", ".git", "_generation")
LIGNE = re.compile(r'<div class="badges(?: [^"]*)?"[^>]*>(.*?)</div>[ \t]*\n?', re.S)   # « badges ms-entete » (lexiques) compris
OUVERTURE = re.compile(r'<details class="rappel-ouverture" id="ouverture"[^>]*>\s*<summary>.*?</summary>[ \t]*\n?', re.S)
ETQ = re.compile(r'<span(\s[^>]*)?>(.*?)</span>', re.S)
UN_CODE = re.compile(r'^([345]e_C\d\.\d+)(?: \(([^()]*)\))?$')
A_UN_CODE = re.compile(r'[345]e_C\d')


def _classes(attrs):
    m = re.search(r'\bclass="([^"]*)"', attrs or "")
    return m.group(1).split() if m else []


def _texte(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


def _precision(texte, code_ecrit):
    """Ce qui reste d'une étiquette à un seul code, une fois le code retiré : « (appui) » → « appui »."""
    reste = texte.replace(code_ecrit, " ")
    reste = re.sub(r"[+()·]", " ", reste)
    reste = re.sub(r"\s+", " ", reste).strip()
    reste = re.sub(r"^rappel séance (\d+)$", r"rappel, séance \1", reste)
    return reste


def etiquette(code, classes, precision="", attrs_titre=""):
    cls = [c for c in classes if c != "code"]
    if "badge" not in cls:
        cls.insert(0, "badge")
    cls.insert(cls.index("badge") + 1, "code")
    txt = code + (" (%s)" % precision if precision else "")
    return '<span class="%s"%s>%s</span>' % (" ".join(cls), attrs_titre, txt)


def normaliser_ligne(contenu):
    """Le contenu d'une ligne `.badges`, avec une étiquette `badge code` par code. Renvoie (contenu, changé)."""
    def un(m):
        attrs, inner = m.group(1) or "", m.group(2)
        texte = _texte(inner)
        if not A_UN_CODE.search(texte):
            return m.group(0)
        classes = _classes(attrs)
        mc = UN_CODE.match(texte)
        if mc and "code" in classes and "<" not in inner:
            return m.group(0)                                    # déjà une étiquette d'un seul code
        codes = ["%se_C%s.%s" % c for c in I.codes_de(texte)]
        if not codes:
            raise ValueError("étiquette illisible : « %s »" % texte)
        titre = re.search(r'\stitle="[^"]*"', attrs)
        if len(codes) == 1:
            ecrit = re.search(r"[345]e_C\d\.\d+", texte)
            prec = _precision(texte, ecrit.group(0)) if ecrit else ""
            return etiquette(codes[0], classes, prec, titre.group(0) if titre else "")
        return " ".join(etiquette(c, classes) for c in codes)   # plusieurs codes : la bulle de chacun dira le sien
    neuf = ETQ.sub(un, contenu)
    return neuf, neuf != contenu


def ranger(html):
    """La page avec sa ligne de compétences normalisée et, si la page a un volet d'ouverture, en tête de ce volet."""
    m = LIGNE.search(html)
    if not m:
        return html
    if "<div" in m.group(1):
        raise ValueError("une ligne d'étiquettes contient un bloc : la ranger à la main")
    contenu, _ = normaliser_ligne(m.group(1))
    bloc = m.group(0).replace(m.group(1), contenu, 1)
    if not bloc.endswith("\n"):
        bloc += "\n"
    o = OUVERTURE.search(html)
    if not o or o.end() > m.start():
        # sans volet, ou la ligne est déjà avant lui : elle garde sa place
        return html[:m.start()] + bloc + html[m.end():] if bloc != m.group(0) else html
    if re.fullmatch(r"\s*", html[o.end():m.start()]):
        return html[:m.start()] + bloc + html[m.end():] if bloc != m.group(0) else html
    debut, fin = m.start(), m.end()
    while debut > 0 and html[debut - 1] in " \t":
        debut -= 1
    sans = html[:debut] + html[fin:]
    o = OUVERTURE.search(sans)
    return sans[:o.end()] + bloc + sans[o.end():]


def defauts(html):
    """Ce qui manque à la page pour la n°390 (liste vide : rien)."""
    m = LIGNE.search(html)
    if not m:
        return []
    out = []
    for e in ETQ.finditer(m.group(1)):
        texte = _texte(e.group(2))
        if A_UN_CODE.search(texte) and not (UN_CODE.match(texte) and "code" in _classes(e.group(1))):
            out.append("étiquette « %s » : une étiquette `badge code` par code" % texte)
    o = OUVERTURE.search(html)
    if o and o.end() <= m.start() and not re.fullmatch(r"\s*", html[o.end():m.start()]):
        out.append("la ligne des compétences n'est pas en tête de l'ouverture (#ouverture)")
    return out


def pages_concernees(racine=RACINE):
    att = en_attente()
    for p in sorted(pathlib.Path(racine).rglob("*.html")):
        if any(x in p.parts for x in EXCLUS) or any(str(p.relative_to(racine)).startswith(x) for x in att):
            continue
        t = p.read_text(encoding="utf-8", errors="replace")
        m = LIGNE.search(t)
        if m and A_UN_CODE.search(_texte(m.group(1))):
            yield p


def main(args):
    verifier = "--verifier" in args
    args = [a for a in args if a != "--verifier"]
    if not args:
        print(__doc__)
        return 2
    pages = list(pages_concernees()) if args == ["--tout"] else [pathlib.Path(a) for a in args]
    if not pages:
        print("✘ aucune page lue")
        return 2
    code = n = 0
    for p in pages:
        t = p.read_text(encoding="utf-8")
        try:
            if verifier:
                d = defauts(t)
                for x in d:
                    print("  ✘ %s — %s" % (p, x))
                n += bool(d)
                continue
            neuf = ranger(t)
        except ValueError as e:
            print("  ✘ %s — %s" % (p, e))
            code = 2
            continue
        if neuf != t:
            p.write_text(neuf, encoding="utf-8")
            n += 1
    if verifier:
        print("%d page(s) lue(s), %d à ranger" % (len(pages), n))
        return code or (1 if n else 0)
    print("%d page(s) lue(s), %d rangée(s)" % (len(pages), n))
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
