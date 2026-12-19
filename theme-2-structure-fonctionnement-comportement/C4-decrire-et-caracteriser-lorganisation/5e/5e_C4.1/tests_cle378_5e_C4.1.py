#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de la passe n°378 « Moins à lire, plus à voir et à entendre » sur le lampadaire (5e_C4.1) — 05/12/2026.

    python3 tests_cle378_5e_C4.1.py

Ce qu'il vérifie, dans Chromium à 390 px :
- les « ⚠ Erreurs fréquentes » sont dans des volets titrés, fermés à l'ouverture, et aucune ne reste dépliée ;
- la synthèse de la clôture garde son titre visible, son contenu est dans un volet fermé ;
- le positionnement, lui, reste visible à la séance 6 (n°306 : `controle_squelette.mjs`, D2) ;
- les deux dessins (la fontaine du billet de sortie, la sonnette de l'activité de réinvestissement) se chargent, ont
  une description longue, et sont posés avant la première question de leur bloc (n°331, n°380) ;
- à l'impression, les volets s'ouvrent ; aucune erreur JavaScript.
Ce qu'il NE vérifie PAS : que les dessins aident un élève qui lit mal (cela se regarde en classe) ; la voix des
consignes (n°379), qui se fait sur le poste de Pascal.
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (Playwright).
"""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
PAGE = ICI / "sequence_5e_C4.1-C4.8_lampadaire_intelligent.html"
res = []

try:
    from playwright.sync_api import sync_playwright
except ImportError as e:
    print("outil manquant :", e)
    sys.exit(2)


def t(nom, ok, detail=""):
    res.append((nom, bool(ok)))
    print(("✔" if ok else "✘"), nom, "" if ok else detail)


ETAT = """() => {
  const vis = e => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden';
  const err = [...document.querySelectorAll('div.erreurs')];
  const vol = [...document.querySelectorAll('details.erreurs-repliees')];
  const syn = document.querySelector('details.synthese-repliee');
  const h2s = syn ? syn.parentElement.querySelector('h2') : null;
  const fig = id => { const i = document.querySelector('img[src="Images/' + id + '"]'); if (!i) return null;
    const bloc = i.closest('section.card, .activite'); const q = bloc && bloc.querySelector('fieldset, textarea');
    return { charge: i.complete && i.naturalWidth > 0, alt: (i.getAttribute('alt') || '').length,
      avant: !!q && !!(i.compareDocumentPosition(q) & Node.DOCUMENT_POSITION_FOLLOWING), large: i.getBoundingClientRect().width }; };
  return { erreurs: err.length, dansVolet: err.filter(e => e.closest('details.erreurs-repliees')).length,
    volets: vol.length, fermes: vol.filter(d => !d.open).length,
    titres: vol.filter(d => /Erreurs fréquentes/.test(d.querySelector('summary').textContent)).length,
    synthese: !!syn && !syn.open && !!h2s && /Synthèse de la séquence/.test(h2s.textContent)
      && /5 notions/.test(syn.querySelector('summary').textContent) && syn.querySelectorAll('h4').length,
    position: [...document.querySelectorAll('#s6 fieldset.positionnement')].map(vis),
    fontaine: fig('fontaine_de_la_cour.svg'), sonnette: fig('sonnette_du_portail.svg') };
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844})
    pg = ctx.new_page()
    erreurs = []
    pg.on("pageerror", lambda e: erreurs.append(str(e)))
    pg.goto(PAGE.as_uri())
    pg.wait_for_timeout(600)
    pg.evaluate("() => { const o = document.querySelector('.seance-tab[data-panel=\"s6\"]'); if (o) o.click(); }")
    pg.wait_for_timeout(500)
    e = pg.evaluate(ETAT)
    t("les « Erreurs fréquentes » sont toutes dans un volet titré, fermé à l'ouverture (8 depuis l'activité 6 bis, 19/12/2026)",
      e["erreurs"] == 8 and e["dansVolet"] == 8 and e["volets"] == 8 and e["fermes"] == 8 and e["titres"] == 8, str(e)[:300])
    t("la synthèse de la clôture : titre visible, contenu dans un volet fermé (5 notions et le lexique anglais)",
      e["synthese"] == 6, str(e["synthese"]))
    t("le positionnement reste visible à la séance 6 : huit groupes (n°306)",
      len(e["position"]) == 8 and all(e["position"]), str(e["position"]))
    for nom in ("fontaine", "sonnette"):
        f = e[nom] or {}
        t("le dessin de la %s se charge, se décrit (alt ≥ 150 car.), et vient avant la première question" % nom,
          f.get("charge") and f.get("alt", 0) >= 150 and f.get("avant") and f.get("large", 0) >= 240, str(f))
        # le texte du dessin fait au moins 13 px à 390 px (question 12 de cadrage-cles-de-voute) : police 34 sur 760
        # (fontaine), 30 sur 560 (sonnette)
        px = f.get("large", 0) * (34 / 760 if nom == "fontaine" else 30 / 560)
        t("le texte du dessin de la %s fait au moins 13 px à l'écran" % nom, px >= 13, "%.1f px" % px)
    pg.emulate_media(media="print")
    pg.wait_for_timeout(400)
    ouverts = pg.evaluate("() => [...document.querySelectorAll('details.erreurs-repliees, details.synthese-repliee')].every(d => d.open)")
    t("à l'impression, les volets s'ouvrent", ouverts)
    t("aucune erreur JavaScript", not erreurs, str(erreurs)[:300])
    b.close()

ok = sum(1 for _, v in res if v)
print("\n%d / %d tests passés" % (ok, len(res)))
sys.exit(0 if ok == len(res) else 1)
