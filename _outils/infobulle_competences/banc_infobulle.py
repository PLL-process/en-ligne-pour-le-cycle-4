# -*- coding: utf-8 -*-
"""Banc au navigateur de l'infobulle des compétences (n°388) : python3 _outils/infobulle_competences/banc_infobulle.py

Sur une page de chaque niveau, à 1 280 px (souris) puis à 390 px (écran tactile), il vérifie que l'étiquette
- n'a plus de `title` (sinon deux bulles) et se laisse atteindre au clavier ;
- ouvre une bulle au survol / au focus / au toucher, qui dit la compétence, celle du programme dont elle dépend,
  les domaines du socle et les connaissances associées ;
- reste DANS la fenêtre ; se ferme à Échap et au toucher ailleurs ; zéro erreur JavaScript.
Sortie 0 vert, 1 défaut, 2 rien n'a été vérifié.
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

RACINE = pathlib.Path(__file__).resolve().parents[2]
PAGES = ["theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/sequence_5e_C4.1-C4.8_lampadaire_intelligent.html",
         "theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/5e/5e_C2.1/sequence_5e_C2_shenzhen_station_velos.html"]
ECHECS, FAIT = [], [0]


def verifier(nom, ok):
    FAIT[0] += 1
    print(("✅ " if ok else "❌ ") + nom)
    if not ok:
        ECHECS.append(nom)


def dans_fenetre(pg, sel):
    r = pg.evaluate("(s)=>{const b=document.querySelector(s).getBoundingClientRect();return [b.left,b.top,b.right,b.bottom,innerWidth,innerHeight]}", sel)
    return r[0] >= 0 and r[2] <= r[4] and r[1] >= 0 and r[3] <= r[5]


def essai(b, page, tactile):
    ctx = b.new_context(viewport={"width": 390 if tactile else 1280, "height": 800}, has_touch=tactile, is_mobile=tactile)
    pg = ctx.new_page()
    erreurs = []
    pg.on("pageerror", lambda e: erreurs.append(str(e)))
    pg.goto((RACINE / page).as_uri())
    mode = "toucher 390 px" if tactile else "souris 1280 px"
    et = pg.locator(".badge.code[data-comp]").first
    verifier("%s · %s : étiquette branchée, sans title" % (page.split("/")[-1][:28], mode),
             et.count() == 1 and et.get_attribute("title") is None and et.get_attribute("tabindex") == "0")
    et.scroll_into_view_if_needed()
    if tactile:
        et.tap()
    else:
        et.hover()
    pg.wait_for_timeout(150)
    ouverte = pg.locator("#infobulle-comp.ib-ouverte")
    txt = ouverte.inner_text() if ouverte.count() else ""
    verifier("  bulle ouverte : compétence + « fait partie de » + socle + connaissances", "fait partie de" in txt.lower() and "domaines du socle" in txt.lower() and "connaissances" in txt.lower() and len(txt) > 200)
    verifier("  bulle entièrement dans la fenêtre", ouverte.count() == 1 and dans_fenetre(pg, "#infobulle-comp"))
    pg.keyboard.press("Escape"); pg.wait_for_timeout(100)
    verifier("  Échap ferme la bulle", pg.locator("#infobulle-comp.ib-ouverte").count() == 0)
    if not tactile:
        et.focus(); pg.wait_for_timeout(100)
        verifier("  le focus clavier ouvre la bulle", pg.locator("#infobulle-comp.ib-ouverte").count() == 1)
        pg.keyboard.press("Escape")
    else:
        et.tap(); pg.wait_for_timeout(100)
        pg.mouse.click(5, 400); pg.wait_for_timeout(100)
        verifier("  un toucher ailleurs ferme la bulle", pg.locator("#infobulle-comp.ib-ouverte").count() == 0)
    verifier("  aucune erreur JavaScript", not erreurs)
    ctx.close()


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        for page in PAGES:
            if not (RACINE / page).exists():
                continue
            for tactile in (False, True):
                essai(b, page, tactile)
        b.close()
    if FAIT[0] == 0:
        print("✘ rien n'a été vérifié"); return 2
    print("\n%s" % ("✅ banc vert (%d contrôles)" % FAIT[0] if not ECHECS else "❌ %d défaut(s)" % len(ECHECS)))
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main())
