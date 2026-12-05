#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de la passe n°378 sur « Programmer le lampadaire » (5e_C6.1) — 05/12/2026.

    python3 tests_cle378_5e_C6.1.py

La séance 3 annonçait 55 minutes sans le bilan : elle est découpée en deux (n°378, carte blanche du 05/12/2026). Ce banc vérifie,
dans Chromium à 390 px :
- quatre onglets ; la séance 3 porte les paramètres au simulateur, et rien de la clôture ; la séance 4 porte sa reprise, l'arrosage
  du jardin, le billet de sortie, le Bonus, le bilan et le QCM ; le bouton de fin de séance 3 ouvre la séance 4 ;
- la reprise de la séance 4 : deux questions de mémoire (la DURÉE et son compromis, séance 3 ; RÉPÉTER, séance 2) ; une réponse juste le dit, une réponse fausse dit pourquoi et
  renvoie à l'activité à relire ;
- l'activité 4 validée coche la séance 4, et pas la séance 3 ;
- les trois « ⚠ Pièges classiques » sont dans des volets titrés, fermés, qui s'ouvrent à l'impression ;
- aucune séance au-delà de 1 200 mots visibles ; aucune erreur JavaScript.
Ce qu'il NE vérifie PAS : la séance 4 en classe ; la voix des consignes (n°379, sur le poste de Pascal).
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (Playwright).
"""
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
PAGE = ICI / "sequence_5e_C6.1-C6.3_programmer_lampadaire.html"
res = []

try:
    from playwright.sync_api import sync_playwright
except ImportError as e:
    print("outil manquant :", e)
    sys.exit(2)


def t(nom, ok, detail=""):
    res.append((nom, bool(ok)))
    print(("✔" if ok else "✘"), nom, "" if ok else detail)


MOTS = """() => { const p = document.querySelector('.seance-panel.active');
  return (p.innerText || '').replace(/\\s+/g, ' ').trim().split(' ').filter(m => /\\w/.test(m)).length; }"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 390, "height": 844})
    erreurs = []
    pg.on("pageerror", lambda e: erreurs.append(str(e)))
    pg.goto(PAGE.as_uri())
    pg.wait_for_timeout(600)
    pg.evaluate("() => localStorage.clear()")
    pg.reload()
    pg.wait_for_timeout(600)
    s = pg.evaluate("""() => {
      const dans = (sel, pan) => { const e = document.querySelector(sel); return !!e && e.closest('.seance-panel').id === pan; };
      return { onglets: [...document.querySelectorAll('.seance-tab')].map(o => o.dataset.panel).join(),
        s3: ['#repriseS3', '#act3', '#lampadaire-3d'].every(x => dans(x, 's3')),
        s3SansCloture: !document.querySelector('#s3 #billetSortie, #s3 #bilan, #s3 .bonus-replie, #s3 a.btn.qcm'),
        s4: ['#repriseS4', '#act4', '#billetSortie', '#bilan', 'details.bonus-replie', 'a.btn.qcm'].every(x => dans(x, 's4')),
        vers: (document.querySelector('#s3 .vers-seance') || {}).dataset?.vers,
        duree: /4 séances de 55 min/.test(document.querySelector('.badge.duree').textContent) };
    }""")
    t("quatre onglets (s1 à s4)", s["onglets"] == "s1,s2,s3,s4", s["onglets"])
    t("séance 3 : reprise, paramètres au simulateur, film — et rien de la clôture", s["s3"] and s["s3SansCloture"], str(s))
    t("séance 4 : reprise, arrosage du jardin, billet, Bonus, bilan, QCM", s["s4"], str(s))
    t("le bouton de fin de séance 3 mène à la séance 4 ; la page annonce 4 séances", s["vers"] == "s4" and s["duree"], str(s))

    pg.click('.seance-tab[data-panel="s4"]')
    pg.wait_for_timeout(300)
    pg.check("#rp4_1__1")          # faux : plus lumineux
    pg.check("#rp4_2__3")          # juste : recommencer sans fin
    pg.click('[data-reprise-verif="S4"]')
    pg.wait_for_timeout(300)
    fb = pg.inner_text("#fbRepriseS4")
    lien = pg.evaluate("() => [...document.querySelectorAll('#fbRepriseS4 a')].map(a => a.getAttribute('href')).join()")
    t("reprise S4 : une réponse fausse dit pourquoi et renvoie à l'activité 3", "compromis" in fb and "#act3" in lien, fb[:200] + " | " + lien)
    pg.check("#rp4_1__2")
    pg.click('[data-reprise-verif="S4"]')
    pg.wait_for_timeout(300)
    fb2 = pg.inner_text("#fbRepriseS4")
    t("reprise S4 : deux réponses justes le disent", "2 / 2" in fb2, fb2[:200])

    coche = pg.evaluate("""() => { window.__valid = window.__valid || {}; window.__valid[4] = true;
      if (typeof majProgress === 'function') majProgress();
      return { s3: document.getElementById('done-s3').textContent.trim(), s4: document.getElementById('done-s4').textContent.trim() }; }""")
    t("l'activité 4 validée coche la séance 4, pas la séance 3", coche["s4"] == "✔" and coche["s3"] == "", str(coche))

    v = pg.evaluate("""() => { const d = [...document.querySelectorAll('details.erreurs-repliees')];
      return { n: d.length, fermes: d.filter(x => !x.open).length, titres: d.filter(x => /Pièges classiques/.test(x.querySelector('summary').textContent)).length,
        visibles: [...document.querySelectorAll('div.erreurs')].filter(x => !x.closest('details.erreurs-repliees')).length }; }""")
    t("les trois « Pièges classiques » sont dans un volet titré, fermé", v["n"] == 3 and v["fermes"] == 3 and v["titres"] == 3 and v["visibles"] == 0, str(v))

    mots = {}
    for s_ in ("s1", "s2", "s3", "s4"):
        pg.click('.seance-tab[data-panel="%s"]' % s_)
        pg.wait_for_timeout(250)
        mots[s_] = pg.evaluate(MOTS)
    t("aucune séance au-delà de 1 200 mots visibles (n°377)", max(mots.values()) <= 1200, str(mots))

    pg.emulate_media(media="print")
    pg.wait_for_timeout(400)
    t("à l'impression, les volets s'ouvrent",
      pg.evaluate("() => [...document.querySelectorAll('details.erreurs-repliees')].every(d => d.open)"))
    t("aucune erreur JavaScript", not erreurs, str(erreurs)[:300])
    b.close()

ok = sum(1 for _, v in res if v)
print("\n%d / %d tests passés" % (ok, len(res)))
sys.exit(0 if ok == len(res) else 1)
