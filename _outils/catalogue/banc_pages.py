#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""banc_pages.py — le banc de la carte des compétences et du tableau de bord qualité (audit Copilot du 11/12/2026,
EPIC-02 et EPIC-03).

    python3 _outils/catalogue/banc_pages.py              # tout, navigateur compris si Playwright est là
    python3 _outils/catalogue/banc_pages.py --sans-navigateur

Ce qu'il vérifie, sur les pages ENGENDRÉES telles qu'elles sont dans le dépôt (il ne les réécrit pas) :
  G1  les deux pages sont à jour : le module, relancé sur le catalogue du dépôt, rend les mêmes octets ;
  G2  l'index les lie (sous la recherche) et la marche depuis l'index les atteint (n°272) ;
  G3  elles portent la mention de licence (n°321) et le bloc hors ligne (n°384) ; aucune adresse extérieure ;
  K1  la carte : 114 tuiles, 114 fiches aux identifiants uniques, chaque tuile ouvre sa fiche, le nombre affiché sur
      une tuile = les ressources du catalogue qui travaillent ce repère ; toute adresse d'une fiche existe ;
  K2  la couverture de la carte = les statuts de audit_couverture.csv ;
  T1  le tableau : ses chiffres clés sont ceux que `mesures_tableau` compte dans le dépôt ;
  T2  une page orpheline y est nommée, jamais liée (sinon elle deviendrait « atteignable » et le contrôle n°272 ne la
      verrait plus) ;
  N1… dans Chromium (file://) : rien ne déborde à 390 ni à 1 280 px, aucune erreur JavaScript, aucune requête vers un
      autre site ; une tuile ouvre sa fiche (aria-expanded), « Fermer » la referme ; le filtre « 4e » ne montre que la
      4e ; l'adresse #fiche-… ouvre la fiche.

Codes de sortie (règle n°299) : 0 tout est vert · 1 au moins un ✘ · 2 rien n'a pu être lu.
"""
import csv
import importlib.util
import json
import os
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
sys.path.insert(0, str(RACINE / "_outils"))
resultats = []


def t(nom, ok, detail=""):
    resultats.append(bool(ok))
    print(("✔ " if ok else "✘ ") + nom + (("  — " + str(detail)) if detail and not ok else ("  · " + str(detail) if detail else "")))


def charger(nom, chemin):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    sans_nav = "--sans-navigateur" in sys.argv
    pages = charger("catalogue_pages", ICI / "pages.py")
    carte_p, tab_p = RACINE / pages.CARTE, RACINE / pages.TABLEAU
    cat_p = RACINE / "catalogue_ressources.json"
    if not (carte_p.is_file() and tab_p.is_file() and cat_p.is_file()):
        print("✘ pages ou catalogue absents : lancer python3 _outils/make_index.py")
        return 2
    carte, tab = carte_p.read_text(encoding="utf-8"), tab_p.read_text(encoding="utf-8")
    cat = json.loads(cat_p.read_text(encoding="utf-8"))
    # Le fichier lisible nomme `url` et `ancres_par_code` ce que le module reçoit en mémoire sous `chemin` et `ancres`.
    ressources = [dict(r, chemin=r["url"], ancres=r.get("ancres_par_code", {})) for r in cat["ressources"]]
    from data_competences import COMP_BY_LEVEL, C_PARENT, THEME_TITLES
    from licence_cc import MENTION
    hl = charger("hors_ligne_poser", RACINE / "_outils" / "hors_ligne" / "poser.py")
    statuts = {}
    with open(RACINE / "audit_couverture.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter=";"):
            statuts[r["code"]] = r["statut"]

    # G1 — à jour : rendu en mémoire, comparé aux octets du dépôt
    rendu = {}
    pages._ecrire = lambda chemin, texte: rendu.__setitem__(os.path.basename(chemin), texte)
    pages.ecrire_carte(ressources, COMP_BY_LEVEL, C_PARENT, THEME_TITLES, statuts, str(RACINE), hl.poser, MENTION)
    m = pages.ecrire_tableau(ressources, COMP_BY_LEVEL, C_PARENT, THEME_TITLES, statuts, str(RACINE), hl.poser, MENTION)
    t("G1 la carte est à jour (le module rend les mêmes octets)", rendu.get(pages.CARTE) == carte,
      "relancer python3 _outils/make_index.py")
    t("G1 le tableau est à jour (le module rend les mêmes octets)", rendu.get(pages.TABLEAU) == tab,
      "relancer python3 _outils/make_index.py")

    # G2 — liées depuis l'index, atteintes
    index = (RACINE / "index.html").read_text(encoding="utf-8")
    t("G2 l'index lie la carte et le tableau", f'href="{pages.CARTE}"' in index and f'href="{pages.TABLEAU}"' in index)
    att = charger("controle_atteignabilite", RACINE / "_outils" / "controle_atteignabilite.py")
    vues = att.marcher(str(RACINE))
    t("G2 la marche depuis l'index atteint les deux pages", pages.CARTE in vues and pages.TABLEAU in vues)

    # G3 — licence, hors ligne, rien d'extérieur
    for nom, src in ((pages.CARTE, carte), (pages.TABLEAU, tab)):
        t(f"G3 {nom} : mention de licence (n°321)", 'data-licence="cc-by-nc-sa"' in src)
        t(f"G3 {nom} : bloc hors ligne (n°384)", "<!-- hors-ligne " in src)
        ext = re.findall(r'(?:src|href)="(https?:[^"]+)"', src)
        ext = [u for u in ext if "creativecommons.org" not in u]
        t(f"G3 {nom} : aucune ressource chargée d'un autre site", not ext, ext[:3])

    # K1 — la carte
    tuiles = re.findall(r'<a class="tuile" href="#(fiche-[^"]+)" aria-controls="([^"]+)"[^>]*>.*?<span>[^<]*?(\d+)</span>', carte)
    fiches = re.findall(r'<section class="fiche [^"]*" id="([^"]+)"', carte)
    t("K1 114 tuiles", len(tuiles) == 114, len(tuiles))
    t("K1 114 fiches aux identifiants uniques", len(fiches) == 114 and len(set(fiches)) == 114, len(set(fiches)))
    t("K1 chaque tuile ouvre sa fiche", all(a == b and a in set(fiches) for a, b, _n in tuiles))
    par = pages.par_code(ressources)
    faux = [(a, n, len(par.get(a[6:], []))) for a, _b, n in tuiles if int(n) != len(par.get(a[6:], []))]
    t("K1 le nombre d'une tuile = ses ressources au catalogue", not faux, faux[:3])
    adresses = set(re.findall(r'<li>[^<]*<a href="([^"#]+)(?:#[^"]*)?">', carte))
    manquantes = [a for a in adresses if not (RACINE / a).exists()]
    t("K1 toute adresse d'une fiche existe", not manquantes and adresses, f"{len(adresses)} adresses ; manquantes : {manquantes[:3]}")

    # K2 — la couverture
    for niv in pages.NIVEAUX:
        codes = [c for c in statuts if c.startswith(niv + "_")]
        comp = sum(1 for c in codes if statuts[c] == "COMPLET ET VALIDABLE")
        bloc = re.search(rf'<h3 style="color:[^"]+">{niv} — (\d+) repères</h3>.*?</ul>', carte, re.S)
        ok = bloc and int(bloc.group(1)) == len(codes) and (comp == 0 or f"✅ <b>{comp}</b>" in bloc.group(0))
        t(f"K2 couverture {niv} = audit_couverture.csv", ok, f"{len(codes)} repères, {comp} complets")

    # T1 — les chiffres clés
    kpis = re.findall(r'<div class="kpi[^"]*"><span class="v">([^<]+)</span><span class="l">([^<]+)</span>', tab)
    attendus = {"ressources au catalogue": str(m["ressources"]), "pages HTML du site": str(m["pages"]),
                "page(s) orpheline(s)": str(len(m["orphelines"]))}
    lus = {l: v for v, l in kpis}
    t("T1 les chiffres clés = ceux comptés dans le dépôt", all(lus.get(k) == v for k, v in attendus.items()),
      {k: (lus.get(k), v) for k, v in attendus.items()})
    t("T1 ressources au catalogue = taille du catalogue", m["ressources"] == len(ressources))

    # T2 — orphelines nommées, jamais liées
    liees = [p for p in m["orphelines"] if f'href="{p}"' in tab]
    t("T2 aucune page orpheline n'est liée par le tableau", not liees, liees)
    t("T2 chaque orpheline est nommée", all(p.rsplit("/", 1)[-1] in tab for p in m["orphelines"]),
      f"{len(m['orphelines'])} orpheline(s)")

    # N — navigateur
    if not sans_nav:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            sync_playwright = None
            print("· navigateur non joué : Playwright absent (--sans-navigateur pour le dire)")
        if sync_playwright:
            with sync_playwright() as p:
                b = p.chromium.launch()
                for nom in (pages.CARTE, pages.TABLEAU):
                    for w in (390, 1280):
                        ctx = b.new_context(viewport={"width": w, "height": 900})
                        pg = ctx.new_page()
                        errs, ext = [], []
                        pg.on("pageerror", lambda e: errs.append(str(e)))
                        pg.on("request", lambda r: ext.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
                        pg.goto((RACINE / nom).as_uri())
                        pg.wait_for_timeout(300)
                        sw = pg.evaluate("document.documentElement.scrollWidth")
                        t(f"N1 {nom} à {w} px : rien ne déborde", sw <= w, sw)
                        if nom == pages.CARTE:
                            tu = pg.locator('.tuile[aria-controls="fiche-5e_C4.1"]')
                            tu.click()
                            pg.wait_for_timeout(200)
                            t(f"N2 à {w} px : la tuile 5e_C4.1 ouvre sa fiche",
                              tu.get_attribute("aria-expanded") == "true" and pg.locator("[id=\"fiche-5e_C4.1\"]").is_visible())
                            pg.locator("[id=\"fiche-5e_C4.1\"] .fermer").click()
                            t(f"N2 à {w} px : « Fermer » la referme", not pg.locator("[id=\"fiche-5e_C4.1\"]").is_visible()
                              and tu.get_attribute("aria-expanded") == "false")
                            pg.locator('.filtre-niv button[data-niveau="4e"]').click()
                            vis = pg.evaluate("""() => ['5e','4e','3e'].map(n => [...document.querySelectorAll('.niv-cellule.niv-'+n)]
                                                  .some(x => x.offsetParent !== null))""")
                            t(f"N3 à {w} px : le filtre « 4e » ne montre que la 4e", vis == [False, True, False], vis)
                            pg.locator('.filtre-niv button[data-niveau=""]').click()
                        t(f"N4 {nom} à {w} px : aucune erreur JavaScript", not errs, errs[:2])
                        t(f"N4 {nom} à {w} px : aucune requête vers un autre site", not ext, ext[:2])
                        ctx.close()
                ctx = b.new_context(viewport={"width": 390, "height": 900})
                pg = ctx.new_page()
                pg.goto((RACINE / pages.CARTE).as_uri() + "#fiche-3e_C6.2")
                pg.wait_for_timeout(300)
                t("N5 l'adresse #fiche-3e_C6.2 ouvre la fiche", pg.locator("[id=\"fiche-3e_C6.2\"]").is_visible())
                ctx.close()
                b.close()

    ok = sum(resultats)
    print(f"\n{ok}/{len(resultats)} vérifications vertes")
    return 0 if all(resultats) else 1


if __name__ == "__main__":
    sys.exit(main())
