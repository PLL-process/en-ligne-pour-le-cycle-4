# -*- coding: utf-8 -*-
"""Pose ou met à jour le bloc d'un essai prédit (sa source HTML) dans une page.

    python3 _outils/essai_predit/inserer.py <page.html> <source.html> [--avant "<texte repère>" | --apres "<texte repère>"]

La source est un fichier `_generation/essais_predits/<id>.ep` de la séquence (un fragment HTML ; l’extension .ep évite que les contrôles du site le lisent comme une page). Dans la page, le bloc vit entre
`<!-- ep:<id> : début -->` et `<!-- ep:<id> : fin -->` (<id> = nom du fichier sans .ep). Une page qui le porte déjà
le reçoit à jour, à la même place ; sinon il faut un repère (texte qui figure UNE fois dans la page) : le bloc se pose
juste avant (--avant) ou juste après (--apres). Puis `poser.py` pose le moteur dans la page s'il n'y est pas.
Un bloc qui dit la même chose que sa source reste tel quel, avec la voix et les reliefs reçus depuis ; un bloc qui perdrait
ce qu'un autre outil y a posé n'est pas réécrit, sauf avec --perdre-les-couches (24/12/2026, `_outils/couches_posees.py`).

    python3 _outils/essai_predit/inserer.py --verifier      # chaque page dit-elle ce que dit sa source ? (1 si l'une s'écarte)
"""
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI.parent))
import couches_posees  # noqa: E402
import poser  # noqa: E402

RACINE = ICI.parent.parent
BLOC = re.compile(r"<!-- ep:([\w-]+) : début -->\n?(.*?)\n?<!-- ep:\1 : fin -->", re.S)


def nu(bloc):
    """Le texte d'un essai, sans ce que d'autres outils y posent : la voix, les reliefs, les sigles, un film, un objet 3D…"""
    bloc = re.sub(r"<!-- (film-3d|film-reperes|demonstration-394)\b[^>]*début[^>]*-->.*?<!-- \1\b[^>]*fin[^>]*-->", "", bloc, flags=re.S)
    i = bloc.find('<details class="o3d-volet"')
    if i >= 0:
        n = 0
        for m in re.finditer(r"<(/?)details\b[^>]*>", bloc[i:]):
            n += -1 if m.group(1) else 1
            if n == 0:
                bloc = bloc[:i] + bloc[i + m.end():]
                break
    return re.sub(r">\s+<", "><", couches_posees.nu(bloc)).strip()


def ecarts(racine=RACINE):
    """(essais lus dans les pages, [(page, essai, raison)]) : la page et sa source `.ep` disent-elles la même chose ?"""
    sources = {p.stem: p for p in racine.glob("theme-*/**/_generation/essais_predits/*.ep")}
    lus, hors = 0, []
    for page in sorted(racine.glob("theme-*/**/*.html")):
        if "_generation" in page.parts:
            continue
        for ident, bloc in BLOC.findall(page.read_text(encoding="utf-8", errors="replace")):
            lus += 1
            if ident not in sources:
                hors.append((page, ident, "aucune source %s.ep" % ident))
            elif nu(bloc) != nu(sources[ident].read_text(encoding="utf-8")):
                hors.append((page, ident, "la page et sa source ne disent plus la même chose : corriger les deux, avec les mêmes mots"))
    return lus, hors


def verifier():
    lus, hors = ecarts()
    for page, ident, raison in hors:
        print("  ✘ %s — %s : %s" % (page.name, ident, raison))
    print("%d essai(s) prédit(s) lu(s) dans les pages · %d écart(s)" % (lus, len(hors)))
    return 2 if not lus else 1 if hors else 0



def main(a):
    if "--verifier" in a:
        return verifier()
    forcer = "--perdre-les-couches" in a
    a = [x for x in a if x != "--perdre-les-couches"]
    if len(a) < 2:
        print(__doc__); return 2
    page, source = pathlib.Path(a[0]), pathlib.Path(a[1])
    ident = source.stem
    debut, fin = "<!-- ep:%s : début -->" % ident, "<!-- ep:%s : fin -->" % ident
    bloc = debut + "\n" + source.read_text(encoding="utf-8").strip() + "\n" + fin
    html = page.read_text(encoding="utf-8")
    motif = re.compile(re.escape(debut) + r".*?" + re.escape(fin), re.S)
    deja = motif.search(html)
    if deja:
        if nu(deja.group(0)) == nu(bloc):
            bloc = deja.group(0)
        else:
            pertes = couches_posees.a_reposer(deja.group(0), bloc)
            if pertes and not forcer:
                print("  ⛔ %s : %s pas réécrit, il perdrait — %s. Corriger aussi la page, ou --perdre-les-couches puis reposer."
                      % (page, ident, " · ".join(pertes)))
                return 1
            if pertes:
                print("  ⚠ %s : à reposer maintenant — %s" % (ident, " · ".join(pertes)))
        html2 = motif.sub(lambda _m: bloc, html, count=1)
    else:
        if len(a) < 4 or a[2] not in ("--avant", "--apres"):
            print("  ✘ %s : le bloc %s n'y est pas encore ; donner --avant ou --apres un repère" % (page, ident)); return 1
        rep = a[3]
        if html.count(rep) != 1:
            print("  ✘ %s : le repère figure %d fois (il en faut une)" % (page, html.count(rep))); return 1
        html2 = html.replace(rep, bloc + "\n" + rep, 1) if a[2] == "--avant" else html.replace(rep, rep + "\n" + bloc, 1)
    html2 = poser.poser(html2)
    if html2 != html:
        page.write_text(html2, encoding="utf-8"); print("  ✔ %s — %s posé ou mis à jour" % (page, ident))
    else:
        print("  · %s — %s déjà à jour" % (page, ident))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
