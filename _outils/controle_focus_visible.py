#!/usr/bin/env python3
"""controle_focus_visible.py — un focus qu'on efface a toujours un remplaçant visible.

POURQUOI (veille du 10/12/2026)
-------------------------------
L'élève qui navigue au clavier (ou avec un contacteur) ne sait où il est que par le contour de focus. Un
`outline:none` posé « pour faire propre » le rend aveugle : il tape Tab et ne voit plus rien bouger. WCAG 2.4.7
(focus visible) et 2.4.11 (apparence du focus) ; axe-core ne peut pas le voir, il ne lit pas les styles `:focus`.
L'idée vient de la veille du 10/12/2026 (`MotassemJa/accessible-semantic-html`, sans licence : idée seulement —
« le focus est visible, jamais supprimé sans remplaçant ») ; le contrôle est écrit de zéro pour les pages du dépôt.

CE QU'IL LIT
------------
Chaque page HTML des trois thèmes, de `_ressources-communes/` et de la racine : ses blocs `<style>`, ses feuilles
locales (`<link rel="stylesheet">` relatives) et ses `style=""` en ligne. Les scripts ne sont pas lus.

LES TROIS LECTURES
------------------
  F1  outline effacé sans remplaçant — une règle pose `outline:none` (ou `0`, `outline-style:none`,
      `outline-width:0`) et rien ne rend le focus visible : ni dans le même bloc (`box-shadow`, `border`,
      `background`, `text-decoration`, `filter`, `stroke`), ni dans une autre règle du même sélecteur en
      `:focus-visible` ou `:focus` (le motif courant « `:focus{outline:none}` puis `:focus-visible{outline:…}` »
      est juste, et n'est pas compté).
  F2  outline effacé en ligne — un `style="outline:none"` sur une balise : aucune règle ne peut le rattraper.
  F3  focus rendu — un `onfocus` qui appelle `blur()` : l'élément refuse le clavier.

STATUT : MESURE (en essai, règle d'or n°147). Sortie 0 quand la mesure est faite ; avec --strict, 1 dès qu'un F1,
F2 ou F3 est trouvé ; 2 si aucune page n'a pu être lue (règle n°299).

USAGE
    python3 _outils/controle_focus_visible.py              # tout le site
    python3 _outils/controle_focus_visible.py --muet       # le résumé seul
    python3 _outils/controle_focus_visible.py --strict
    python3 _outils/controle_focus_visible.py <page.html ou dossier> [...]
"""
import glob
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EFFACE = re.compile(r"(?:^|;)\s*outline(?:-style|-width)?\s*:\s*(?:none|0)(?:px)?\s*(?:!important)?\s*(?:;|$)", re.I)
REMPLACANT = re.compile(r"(?:^|;)\s*(?:box-shadow|border(?:-[a-z]+)?|background(?:-color)?|text-decoration|filter|stroke(?:-width)?)\s*:", re.I)
OUTLINE_VISIBLE = re.compile(r"(?:^|;)\s*outline\s*:\s*(?!none|0\b)[^;]+", re.I)
BLOC = re.compile(r"([^{}]+)\{([^{}]*)\}")
PSEUDO_FOCUS = re.compile(r":focus(?:-visible|-within)?(?:\([^)]*\))?")


def sans_commentaires(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def regles(css):
    """[(sélecteur, déclarations)] — un élément par sélecteur d'une liste séparée par des virgules."""
    out = []
    for sel, decl in BLOC.findall(sans_commentaires(css)):
        sel = sel.strip()
        if not sel or sel.startswith("@"):
            # un « @media … » ouvrant : BLOC a capturé le bloc intérieur, le sélecteur est après la dernière accolade
            sel = sel.rsplit("{", 1)[-1].strip() if "{" in sel else sel
            if not sel or sel.startswith("@"):
                continue
        for s in sel.split(","):
            s = re.sub(r"\s+", " ", s.strip())
            if s:
                out.append((s, decl))
    return out


def base_de(selecteur):
    return PSEUDO_FOCUS.sub("", selecteur).strip()


def focus_rendu_visible(selecteur, toutes):
    """Une autre règle du même sélecteur (ou d'un descendant) en :focus / :focus-visible rend le focus visible ?"""
    base = base_de(selecteur)
    for s, d in toutes:
        if ":focus" not in s:
            continue
        if base_de(s) == base or s.startswith(selecteur + " ") or s.startswith(base + ":focus"):
            if OUTLINE_VISIBLE.search(d) or REMPLACANT.search(d):
                return True
    return False


def css_de_la_page(chemin, src):
    morceaux = re.findall(r"<style\b[^>]*>(.*?)</style>", src, re.S | re.I)
    for href in re.findall(r"<link\b[^>]*rel=[\"']?stylesheet[\"']?[^>]*href=[\"']([^\"']+)[\"']", src, re.I) + \
            re.findall(r"<link\b[^>]*href=[\"']([^\"']+\.css)[\"'][^>]*rel=[\"']?stylesheet", src, re.I):
        if re.match(r"https?:|//|data:", href):
            continue
        f = os.path.normpath(os.path.join(os.path.dirname(chemin), href.split("?")[0]))
        if os.path.isfile(f):
            try:
                morceaux.append(open(f, encoding="utf-8", errors="ignore").read())
            except OSError:
                pass
    return "\n".join(morceaux)


def mesurer_page(chemin):
    src = open(chemin, encoding="utf-8", errors="ignore").read()
    toutes = regles(css_de_la_page(chemin, src))
    f1, f2, f3 = [], [], []
    for s, d in toutes:
        if not EFFACE.search(d):
            continue
        if REMPLACANT.search(d):
            continue
        if focus_rendu_visible(s, toutes):
            continue
        f1.append(s)
    for m in re.finditer(r"<([a-z][a-z0-9-]*)\b[^>]*\bstyle=[\"']([^\"']*)[\"']", src, re.I):
        if EFFACE.search(m.group(2)) and not REMPLACANT.search(m.group(2)):
            f2.append(m.group(1))
    for m in re.finditer(r"<([a-z][a-z0-9-]*)\b[^>]*\bonfocus=[\"'][^\"']*blur\(\)", src, re.I):
        f3.append(m.group(1))
    return {"F1": f1, "F2": f2, "F3": f3}


def pages_cibles(args):
    if not args:
        racines = sorted(glob.glob(os.path.join(RACINE, "theme-*"))) + [os.path.join(RACINE, "_ressources-communes")]
        pages = [p for r in racines for p in sorted(glob.glob(os.path.join(r, "**", "*.html"), recursive=True))]
        return sorted(glob.glob(os.path.join(RACINE, "*.html"))) + pages
    pages = []
    for a in args:
        if os.path.isdir(a):
            pages += sorted(glob.glob(os.path.join(a, "**", "*.html"), recursive=True))
        elif a.endswith(".html"):
            pages.append(a)
    return pages


def main(argv):
    strict, muet = "--strict" in argv, "--muet" in argv
    pages = pages_cibles([a for a in argv if not a.startswith("--")])
    lues, cumul = 0, {"F1": 0, "F2": 0, "F3": 0}
    touchees = set()
    for p in pages:
        try:
            r = mesurer_page(p)
        except OSError:
            continue
        lues += 1
        if any(r.values()):
            touchees.add(p)
            for k in cumul:
                cumul[k] += len(r[k])
            if not muet:
                print(os.path.relpath(p, RACINE))
                for s in r["F1"]:
                    print("   · F1 `%s` efface le contour de focus, rien ne le remplace" % s)
                for t in r["F2"]:
                    print("   · F2 <%s style=\"outline:none\"> : effacé en ligne" % t)
                for t in r["F3"]:
                    print("   · F3 <%s onfocus=\"…blur()\"> : l'élément refuse le clavier" % t)
    if not lues:
        print("⛔ EN PANNE : aucune page lue (n°299).")
        return 2
    print("%d page(s) lues · %d avec un focus effacé sans remplaçant · F1 règles : %d · F2 en ligne : %d · F3 blur() : %d"
          % (lues, len(touchees), cumul["F1"], cumul["F2"], cumul["F3"]))
    print("ℹ Non vu : un style posé par un script, un remplaçant trop pâle (contraste 3 : 1), le focus d'un élément dessiné dans un canvas.")
    if strict and any(cumul.values()):
        print("✘ un élément perd son contour de focus sans remplaçant visible (WCAG 2.4.7, --strict)")
        return 1
    print("📏 mesure (en essai) : rien n'est refusé sans --strict" if any(cumul.values())
          else "✅ chaque focus effacé a un remplaçant visible")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
