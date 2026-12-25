# -*- coding: utf-8 -*-
"""Les essais prédits : le moteur commun, à jour, et un essai qui demande sa prévision avant de s'ouvrir.

    python3 _outils/controle_essai_predit.py [racine]

Sortie 0 : chaque page qui appelle `EssaiPredit(` porte le bloc du moteur une fois, identique à la source
           `_outils/essai_predit/` ; chaque figure `.ep` a son dessin (`.ep-scene`), son repli sans script
           (`.ep-sansjs`), son champ de mémoire (`data-ep-memoire` sur un input ou un textarea caché, avec un id, que la sauvegarde de la page
           ramasse), et une question écrite après elle (`.ep-question-ecrite` : une zone de réponse, une aide,
           une version étayée, une correction) — l'animation prépare la réponse, elle ne la donne pas (n°177),
           et l'écrit garde sa version étayée (n°31). Depuis le 24/12/2026, chaque essai dit dans la page ce que dit
           sa source `.ep` (la voix, les reliefs, un film posés ensuite ne comptent pas) : quatre avaient divergé.
Sortie 1 : une page refusée, nommée, avec la raison.
Sortie 2 : aucune page lue (règle n°299).

Exception : une figure posée dans un TP de prise en main porte `data-ep-tp="<raison>"` (n°81 : aucune question de
cours dans un TP) ; ses prévisions portent sur ce que fera le logiciel, et le geste qui suit tient lieu de réponse.

Ce qu'il NE vérifie PAS : que les essais se jouent (banc `_outils/essai_predit/banc_essai_predit.mjs`, au
navigateur), ni la justesse des phrases et des dessins. Les archives ne sont pas lues.
"""
import importlib.util
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("poser_ep", ICI / "essai_predit" / "poser.py")
poser = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(poser)
_spec_i = importlib.util.spec_from_file_location("inserer_ep", ICI / "essai_predit" / "inserer.py")
inserer = importlib.util.module_from_spec(_spec_i)
_spec_i.loader.exec_module(inserer)

FIGURE = re.compile(r'<figure\b[^>]*class="[^"]*\bep\b[^"]*"[^>]*\bid="([^"]+)"[^>]*>(.*?)</figure>', re.S)


def defauts(html):
    d = []
    blocs = poser.blocs_de(html)
    sans_bloc = html
    for b in blocs:
        sans_bloc = sans_bloc.replace(b, "")
    appelle = "EssaiPredit(" in sans_bloc
    if len(blocs) > 1:
        d.append("%d blocs du moteur" % len(blocs))
    if blocs and blocs[0] != poser.bloc():
        d.append("bloc du moteur différent de la source (relancer _outils/essai_predit/poser.py)")
    if appelle and not blocs:
        d.append("appelle EssaiPredit sans porter le moteur")
    figures = FIGURE.findall(sans_bloc)
    for ident, corps in figures:
        if 'class="ep-scene' not in corps:
            d.append("#%s : pas de dessin .ep-scene" % ident)
        if 'ep-sansjs' not in corps:
            d.append("#%s : pas de repli sans script .ep-sansjs" % ident)
        m = re.search(r'<(?:input|textarea)\b[^>]*data-ep-memoire[^>]*>', corps)
        if not m or not re.search(r'\bid="[^"]+"', m.group(0)) or not re.search(r'type="hidden"|\bhidden\b(?!=)', m.group(0).replace('data-ep-memoire', '')):
            d.append("#%s : pas de champ caché data-ep-memoire avec un id" % ident)
        # un TP de prise en main ne pose aucune question de cours (n°81) : sa figure le dit (data-ep-tp="raison"), et
        # c'est le geste dans le logiciel, juste après, qui répond — pas de question écrite exigée
        tete = re.search(r'<figure\b[^>]*\bid="%s"[^>]*>' % re.escape(ident), sans_bloc).group(0)
        if re.search(r'data-ep-tp="[^"]{20,}"', tete):
            continue
        apres = sans_bloc.split('id="%s"' % ident, 1)[1]
        q = re.search(r'class="[^"]*\bep-question-ecrite\b[^"]*"[^>]*data-ep="%s"' % re.escape(ident), apres)
        if not q:
            d.append("#%s : pas de question écrite .ep-question-ecrite[data-ep] après les essais (n°177)" % ident)
        else:
            suite = apres[q.start():q.start() + 12000]
            fin = suite.find("<!-- /ep-question-ecrite -->")
            bloc_q = suite[:fin] if fin > 0 else suite
            if "<textarea" not in bloc_q:
                d.append("#%s : la question écrite n'a pas de zone de réponse" % ident)
            if 'class="aide' not in bloc_q:
                d.append("#%s : la question écrite n'a pas d'aide (n°367)" % ident)
            if 'class="etayage' not in bloc_q:
                d.append("#%s : la question écrite n'a pas de version étayée (n°31)" % ident)
            if 'class="correction' not in bloc_q:
                d.append("#%s : la question écrite n'a pas de correction" % ident)
    return d, bool(blocs) or appelle, len(figures)


def main(racine="."):
    pages = [p for p in sorted(pathlib.Path(racine).rglob("*.html"))
             if "_archive-anciennes-versions" not in p.parts and ".git" not in p.parts and "node_modules" not in p.parts]
    if not pages:
        print("⛔ aucune page lue sous %s : rien n'a été vérifié" % racine)
        return 2
    refus, concernees, n_fig = [], 0, 0
    for p in pages:
        d, concernee, nf = defauts(p.read_text(encoding="utf-8", errors="replace"))
        concernees += concernee
        n_fig += nf
        if d:
            refus.append((p, d))
    lus, hors = inserer.ecarts(pathlib.Path(racine).resolve())
    for p, ident, raison in hors:
        refus.append((p, ["#%s : %s" % (ident, raison)]))
    print("%d page(s) lues · %d avec le moteur des essais prédits · %d figure(s) · %d comparée(s) à leur source" % (len(pages), concernees, n_fig, lus))
    for p, d in refus:
        print("  ✘ %s" % p)
        for x in d:
            print("      — %s" % x)
    if refus:
        print("⛔ %d page(s) refusée(s)" % len(refus))
        return 1
    print("✅ moteur commun à jour, chaque essai prédit a sa question écrite (ou, dans un TP de prise en main, dit pourquoi il s'en passe)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:2]))
