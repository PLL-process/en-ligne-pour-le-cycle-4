#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc des mots en relief (règle d'or n°398, en essai) : 5e_C3.1, le vélo-cargo de Shanghai, séquence et synthèse élève.

    python3 tests_mots_en_relief_5e_C3.1.py               # sortie 0 si tout passe, 1 sinon ; dernière ligne « N / M »
    python3 tests_mots_en_relief_5e_C3.1.py --pose        # en plus : aucun mot n'a changé depuis le commit AVANT, pas une page A4 de plus

Ce qu'il joue, dans Chromium, à 390 px au doigt et à 1 280 px à la souris :
  · chaque notion ouvre sa fiche et la referme, au toucher et au clavier, page complète et mode mission (la page s'ouvre
    alors comme chez l'élève : le navigateur ne se dit pas piloté) ; la fiche tient dans la fenêtre, au-dessus des barres ;
  · les mots se cachent et se retrouvent, au toucher et au clavier ; le bouton ne se montre que sur l'écran de son
    encadré, et il se lit ;
  · la légende est là une fois, avec les formes que la page emploie ;
  · aucun relief dans une proposition, un titre, un bouton, du code, un dessin, un bloc engendré ;
  · la fiche d'un mot de la question ne contient aucun mot de la bonne réponse, ni exemple ;
  · avec --pose, le jour où l'on marque des mots : le texte est celui d'avant la pose, et l'impression ne prend pas une page
    A4 de plus. La page d'avant est relue dans git (AVANT). Vert le 24/12/2026 ; ensuite, le texte de la séquence a le droit de vivre.
"""
import html
import json
import pathlib
import re
import subprocess
import sys
import tempfile

from playwright.sync_api import Error as Erreur, sync_playwright

ICI = pathlib.Path(__file__).resolve().parent
SEQ = ICI / "sequence_5e_C3.1-C3.4_shanghai.html"
SYN = ICI / "Synthèses" / "synthese_eleve_5e_C3.1-C3.4.html"
VOCABULAIRE = ICI / "vocabulaire_5e_C3.1.json"
AVANT = "d6dcc9ba4"                       # le dernier commit avant la pose
PAGES_AVANT = {"séance 1": 4, "séance 2": 2, "séance 3": 2, "séance 4": 4, "synthèse": 2}   # A4, mesurées sur ce commit

BLOC = re.compile(r"[ \t]*<!-- relief v[\w.]+ : début.*?<!-- relief : fin -->\n?", re.S)
LEGENDE = re.compile(r"<div data-relief-legende></div>\n?")
ENGENDRES = [r"<!-- ateliers-representations:debut .*?<!-- ateliers-representations:fin ", r"<!-- questions-394 « [^»]+ » : début.*? : fin -->",
             r"<!-- demonstration-394 « [^»]+ » : début.*? : fin -->", r"<!-- film-3d v1 : début.*?<!-- film-3d v1 : fin -->",
             r"<!-- figure_iso_velo_cargo : début.*?<!-- figure_iso_velo_cargo : fin -->", r"<!-- roles: .*?<!-- /roles: ",
             r'<section class="card trois-lignes".*?</section>', r'<details class="referentiel-replie">.*?</details>',
             r'<details class="correction correction-billet">.*?</details>']
res = []


def t(nom, ok, detail=""):
    res.append(bool(ok))
    print("✔" if ok else "✘", nom, ("— " + str(detail)) if detail not in ("", None) and not ok else "")


def lire(p):
    return p.read_text(encoding="utf-8")


def texte(source):
    """Le texte de la page, balises retirées, sans le bloc du relief ni sa légende. Un <br> ne compte pas : c'est une ligne, pas un mot."""
    s = LEGENDE.sub("", BLOC.sub("", source))
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"<script\b.*?</script\s*>|<style\b.*?</style\s*>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def page_avant(p):
    """La page telle qu'elle était au commit AVANT, ou None si git ne la connaît pas ici."""
    r = subprocess.run(["git", "-C", str(ICI), "show", "%s:./%s" % (AVANT, p.relative_to(ICI).as_posix())], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 and r.stdout else None


def premier_ecart(a, b):
    A, B = a.split(), b.split()
    for i, (x, y) in enumerate(zip(A, B)):
        if x != y:
            return "« %s » est devenu « %s »" % (" ".join(A[max(0, i - 4):i + 5]), " ".join(B[max(0, i - 4):i + 5]))
    return "%d mots avant, %d après" % (len(A), len(B))


# ─── Dans la page ───────────────────────────────────────────────────────────────────────────────────────────────────────
VISIBLES = """() => [...document.querySelectorAll('[data-relief="n"][data-def]')].map((e, i) => { e.dataset.banc = i; return e; })
  .filter(e => e.checkVisibility({checkVisibilityCSS: true}) && e.getClientRects().length).map(e => e.dataset.banc)"""
DEPLIER = "() => document.querySelectorAll('details:not(.relief-legende)').forEach(d => { d.open = true; })"
FICHE = """i => { const e = document.querySelector('[data-banc="' + i + '"]'), f = document.getElementById('relief-fiche');
  if (!f || getComputedStyle(f).display === 'none') return {ouverte: false, etat: e.getAttribute('aria-expanded')};
  const r = f.getBoundingClientRect(), c = document.elementFromPoint(r.left + r.width / 2, r.top + 12);
  return {ouverte: true, etat: e.getAttribute('aria-expanded'), dedans: r.left >= 0 && r.top >= 0 && r.right <= innerWidth + .5 && r.bottom <= innerHeight + .5,
          dessus: !!c && f.contains(c), def: f.querySelector('.relief-fiche-def').textContent, attendu: e.dataset.def,
          exemple: !f.querySelector('.relief-fiche-ex').hidden, mot: f.querySelector('.relief-fiche-mot').textContent}; }"""
CONTRASTE = """e => { const l = s => { const m = s.match(/[\\d.]+/g).map(Number).slice(0, 3).map(v => (v /= 255) <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4));
  return .2126 * m[0] + .7152 * m[1] + .0722 * m[2]; }; const c = getComputedStyle(e), a = l(c.color), b = l(c.backgroundColor); return (Math.max(a, b) + .05) / (Math.min(a, b) + .05); }"""


def jouer_fiche(pg, i, doigt):
    """Ouvre et referme une fiche au toucher puis au clavier ; rend la liste de ce qui ne va pas."""
    try:
        return _jouer_fiche(pg, i, doigt)
    except Erreur as e:          # un mot recouvert ou qui disparaît est un défaut à nommer, pas une panne du banc
        return ["ne se touche pas (%s)" % str(e).split("\n")[0][:60]]


def _jouer_fiche(pg, i, doigt):
    mot, maux = pg.locator('[data-banc="%s"]' % i), []
    mot.evaluate("e => e.scrollIntoView({block: 'center'})")
    pg.wait_for_timeout(40)
    toucher = (lambda: mot.tap()) if doigt else (lambda: mot.click())
    toucher(); f = pg.evaluate(FICHE, i)
    if not f["ouverte"] or f["etat"] != "true": return ["ne s'ouvre pas au toucher"]
    if f["def"] != f["attendu"]: maux.append("définition affichée différente")
    if not f["dedans"]: maux.append("sort de la fenêtre")
    if not f["dessus"]: maux.append("passe sous un autre élément")
    toucher()
    if pg.evaluate(FICHE, i)["ouverte"]: maux.append("ne se referme pas au second toucher")
    mot.focus(); pg.keyboard.press("Enter")
    f = pg.evaluate(FICHE, i)
    if not f["ouverte"]: maux.append("ne s'ouvre pas avec Entrée")
    pg.keyboard.press("Escape")
    if pg.evaluate(FICHE, i)["ouverte"]: maux.append("ne se ferme pas avec Échap")
    if not mot.evaluate("e => document.activeElement === e"): maux.append("le clavier perd sa place")
    return maux


def jouer_caches(pg, doigt):
    """Chaque zone visible : cacher, retrouver un mot au toucher, un autre au clavier, tout montrer."""
    maux, zones = [], 0
    for k in range(pg.locator(".relief-cache-barre").count()):
        barre = pg.locator(".relief-cache-barre").nth(k)
        if not barre.is_visible(): continue
        zones += 1
        bouton, zone = barre.locator("button"), barre.locator("xpath=(ancestor::*[@data-relief-cache] | following-sibling::*[@data-relief-cache])[last()]")
        if not zone.is_visible(): maux.append("zone %d : le bouton est là, pas son encadré" % (k + 1)); continue
        mots = zone.locator('[data-relief="n"]'); n = mots.count(); ou = "zone %d : " % (k + 1)
        if not 1 <= n <= 7: maux.append(ou + "%d mots" % n)
        if bouton.evaluate(CONTRASTE) < 4.5: maux.append(ou + "bouton illisible (%.1f : 1)" % bouton.evaluate(CONTRASTE))
        bouton.evaluate("e => e.scrollIntoView({block: 'center'})"); bouton.tap() if doigt else bouton.click()
        cache = lambda j: mots.nth(j).evaluate("e => getComputedStyle(e).color === 'rgba(0, 0, 0, 0)' && e.getAttribute('aria-label') === 'mot caché'")
        if not all(cache(j) for j in range(n)): maux.append(ou + "un mot reste lisible")
        for j in range(n):
            mots.nth(j).evaluate("e => e.scrollIntoView({block: 'center'})")
            if j % 2: mots.nth(j).focus(); pg.keyboard.press("Enter")
            else: mots.nth(j).tap() if doigt else mots.nth(j).click()
            if cache(j): maux.append(ou + "un mot ne se retrouve pas")
        if "Tous les mots sont retrouvés : %d sur %d" % (n, n) not in barre.inner_text(): maux.append(ou + "le compte est faux")
        if pg.evaluate("() => { const f = document.getElementById('relief-fiche'); return !!f && getComputedStyle(f).display !== 'none'; }"): maux.append(ou + "retrouver un mot ouvre sa fiche")
        bouton.click()
        if zone.evaluate("e => e.classList.contains('relief-masque') || !!e.querySelector('.relief-revele, [aria-label=\"mot caché\"]')"): maux.append(ou + "ne revient pas à l'état de départ")
    return zones, maux


def pages_a4(nav, chemin, source, seances, dossier):
    """Pages A4 : la séquence séance par séance (fiche papier), ou la synthèse. `source` : une autre version, servie à la même adresse."""
    pg = nav.new_page(viewport={"width": 1280, "height": 900}); url = chemin.as_uri(); r = {}
    if source is not None: pg.route(lambda u: u.split("#")[0] == url, lambda route: route.fulfill(body=source, content_type="text/html; charset=utf-8"))
    pg.goto(url); pg.wait_for_timeout(500)
    compter = lambda f: int(subprocess.run(["pdfinfo", str(f)], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0])
    pdf = pathlib.Path(dossier) / "page.pdf"
    if seances:
        pg.add_style_tag(content="*,*::before,*::after{transition:none!important}")
        for k in (1, 2, 3, 4):
            pg.emulate_media(media="screen"); pg.click("#tab-s%d" % k); pg.wait_for_timeout(250)
            pg.evaluate("window.dispatchEvent(new Event('beforeprint'))"); pg.emulate_media(media="print")
            pg.pdf(path=str(pdf), format="A4", print_background=True, prefer_css_page_size=True); r["séance %d" % k] = compter(pdf)
            pg.evaluate("window.dispatchEvent(new Event('afterprint'))")
    else:
        # une police aux largeurs d'Arial, comme chez l'élève : la synthèse y tient en deux feuilles
        pg.add_style_tag(content="body{font-family:'Liberation Sans',Arial,sans-serif!important}"); pg.wait_for_timeout(200)
        pg.pdf(path=str(pdf), format="A4", margin={"top": "10mm", "bottom": "10mm", "left": "10mm", "right": "10mm"}); r["synthèse"] = compter(pdf)
    pg.close()
    return r


def main():
    seq, syn = lire(SEQ), lire(SYN)
    pose = "--pose" in sys.argv; notions = lambda x: len(re.findall(r'data-relief="n"[^>]*data-def=', BLOC.sub("", x))); encadres = lambda x: len(re.findall(r"<[a-z]+[^>]*\bdata-relief-cache\b", BLOC.sub("", x)))

    # ─── Le source : le texte, les définitions, ce qui n'a pas le droit de porter un relief ─────────────────────────────
    for nom, chemin, source in (("séquence", SEQ, seq), ("synthèse", SYN, syn)) if pose else ():
        avant = page_avant(chemin)
        t("%s : le texte est celui d'avant la pose" % nom, avant and texte(avant) == texte(source), premier_ecart(texte(avant), texte(source)) if avant else "page d'avant absente ici")
    # un renvoi « commun » (mot défini une fois pour tout le site) prend sa définition au vocabulaire commun, comme generer_lexique.py
    commun = {e["mot"]: e["definition"] for e in json.loads(lire(ICI.parents[3] / "_outils" / "vocabulaire_commun.json"))}
    mots = {e["mot"]: e.get("definition") or commun.get(e["mot"]) for e in json.loads(lire(VOCABULAIRE))}
    for nom, source in (("séquence", seq), ("synthèse", syn)):
        corps, maux = BLOC.sub("", source), []
        for attrs, dedans in re.findall(r'<b((?=[^>]*data-relief="n")[^>]*)>(.*?)</b>', corps, re.S):
            a = dict(re.findall(r'(data-[\w-]+)="([^"]*)"', attrs)); mot = html.unescape(a.get("data-terme") or dedans)
            if mots.get(mot) != html.unescape(a.get("data-def", "")): maux.append(mot)
        t("%s : chaque notion porte la définition du vocabulaire du lot, mot pour mot" % nom, not maux, maux)
        engendres = [m.group(0)[:50] for motif in ENGENDRES for m in re.finditer(motif, corps, re.S) if "data-relief" in m.group(0)]
        t("%s : aucun relief dans un bloc engendré" % nom, not engendres, engendres)

    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        # ─── La page complète ───────────────────────────────────────────────────────────────────────────────────────────
        nav = p.chromium.launch()
        for l, h in ((390, 844), (1280, 900)):
            doigt = l == 390; ctx = nav.new_context(viewport={"width": l, "height": h}, has_touch=doigt); err = []
            pg = ctx.new_page(); pg.set_default_timeout(5000); pg.on("pageerror", lambda e: err.append(str(e)))
            pg.goto(SEQ.as_uri()); pg.wait_for_timeout(500)
            interdits = pg.evaluate("""() => [...document.querySelectorAll('[data-relief]')].filter(e => !e.closest('.relief-legende')
              && e.parentElement.closest('label,.qcm-option,.option,select,h1,h2,h3,h4,h5,button,summary,nav,a[href],pre,code,svg,.dm-questions')).map(e => e.textContent)""")
            t("%d px : aucun relief dans une proposition, un titre, un bouton, du code ou un dessin" % l, not interdits, interdits)
            leg = pg.evaluate("""() => { const l = [...document.querySelectorAll('.relief-legende')]; return {n: l.length, place: l.length === 1 && !!l[0].closest('#ouverture'),
              formes: l.length ? [...l[0].querySelectorAll('[data-relief]')].map(e => e.dataset.relief).join('') : ''}; }""")
            t("%d px : la légende, une fois, à l'ouverture de la séance 1, avec les quatre formes" % l, leg == {"n": 1, "place": True, "formes": "nlvc"}, leg)
            pg.click(".relief-legende > summary"); t("%d px : la légende s'ouvre au toucher" % l, pg.locator(".relief-legende li").first.is_visible())
            pg.evaluate(DEPLIER); vues, maux = set(), []
            for s in ("s1", "s2", "s3", "s4"):
                pg.click("#tab-" + s); pg.wait_for_timeout(250); pg.evaluate(DEPLIER)
                for i in pg.evaluate(VISIBLES):
                    if i not in vues: vues.add(i); maux += ["%s %s : %s" % (s, i, x) for x in jouer_fiche(pg, i, doigt)]
            total = pg.locator('[data-relief="n"][data-def]').count()
            t("%d px, page complète : les %d fiches s'ouvrent et se ferment, au toucher et au clavier, dans la fenêtre" % (l, total), len(vues) == total and not maux, maux or "%d vues" % len(vues))
            zones, maux = 0, []
            for s in ("s1", "s2", "s3", "s4"):
                pg.click("#tab-" + s); pg.wait_for_timeout(200); z, m = jouer_caches(pg, doigt); zones += z; maux += m
            t("%d px, page complète : les mots se cachent et se retrouvent (%d encadrés)" % (l, encadres(seq)), zones == encadres(seq) and not maux, maux or zones)
            # le mot de la question : sa fiche ne souffle pas la réponse
            souffle = pg.evaluate("""() => { const js = [...document.scripts].map(x => x.textContent).join('\\n'), plat = s => s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, '');
              return [...document.querySelectorAll('fieldset.qcm-groupe legend [data-relief="n"]')].map(e => { const id = e.closest('fieldset').id, m = js.match(new RegExp(id + ':"([^"]*)"'));
                const bonne = m ? plat(m[1]).match(/[a-z]{5,}/g) || [] : null, dit = plat(e.dataset.def + ' ' + (e.dataset.ex || ''));
                return {id, lue: !!bonne, souffle: (bonne || []).filter(x => dit.includes(x)), ex: e.dataset.ex || ''}; }); }""")
            if l == 390: t("la fiche d'un mot de la question ne contient ni exemple, ni un mot de la bonne réponse (%d questions)" % len(souffle),
                           len(souffle) == 4 and all(x["lue"] and not x["souffle"] and not x["ex"] for x in souffle), souffle)
            pg.goto(SYN.as_uri()); pg.wait_for_timeout(400)
            leg = pg.evaluate("""() => { const l = [...document.querySelectorAll('.relief-legende')], c = document.querySelector('.carte'); return {n: l.length,
              tete: l.length === 1 && !!(l[0].compareDocumentPosition(c) & 4), formes: l.length ? [...l[0].querySelectorAll('[data-relief]')].map(e => e.dataset.relief).join('') : ''}; }""")
            t("%d px, synthèse : la légende, une fois, en tête, avec les formes de la page" % l, leg == {"n": 1, "tete": True, "formes": "nlv"}, leg)
            maux = [x for i in pg.evaluate(VISIBLES) for x in jouer_fiche(pg, i, doigt)]; n = pg.locator('[data-relief="n"][data-def]').count()
            t("%d px, synthèse : les %d fiches s'ouvrent et se ferment, au toucher et au clavier, dans la fenêtre" % (l, n), n == notions(syn) and not maux, maux or n)
            zones, maux = jouer_caches(pg, doigt)
            t("%d px, synthèse : les mots se cachent et se retrouvent (%d encadrés)" % (l, encadres(syn)), zones == encadres(syn) and not maux, maux or zones)
            t("%d px : aucun défilement de côté, aucune erreur de script" % l, pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1") and not err, err)
            ctx.close()

        # ─── L'impression ───────────────────────────────────────────────────────────────────────────────────────────────
        for nom, chemin, seances in (("séquence", SEQ, True), ("synthèse", SYN, False)) if pose else ():
            vieille = page_avant(chemin)
            avant = pages_a4(nav, chemin, vieille, seances, tmp) if vieille else {k: v for k, v in PAGES_AVANT.items() if (k != "synthèse") == seances}
            apres = pages_a4(nav, chemin, None, seances, tmp)
            t("%s imprimée : pas une page A4 de plus (%s)" % (nom, " · ".join("%s : %d" % x for x in apres.items())), all(apres[k] <= avant[k] for k in avant), "avant %s, après %s" % (avant, apres))
        nav.close()

        # ─── Le mode mission, comme chez l'élève ────────────────────────────────────────────────────────────────────────
        nav = p.chromium.launch(args=["--disable-blink-features=AutomationControlled"])
        for l, h in ((390, 844), (1280, 900)):
            doigt = l == 390; ctx = nav.new_context(viewport={"width": l, "height": h}, has_touch=doigt); err = []
            pg = ctx.new_page(); pg.set_default_timeout(5000); pg.on("pageerror", lambda e: err.append(str(e)))
            for nom, chemin, seances, fiches in (("séquence", SEQ, ("s1", "s2", "s3", "s4"), notions(seq)), ("synthèse", SYN, (None,), notions(syn))):
                pg.goto(chemin.as_uri()); pg.wait_for_timeout(700); vues, maux, egares, zones, ecrans = set(), [], [], 0, 0
                enMission = pg.evaluate("document.body.classList.contains('ms')")
                for s in seances:
                    if s: pg.evaluate("s => document.getElementById('tab-' + s).click()", s); pg.wait_for_timeout(350)
                    n = pg.evaluate("() => { const r = [...document.querySelectorAll('#msRail [data-k]')]; r[0].click(); return r.length; }"); pg.wait_for_timeout(150)
                    for k in range(n):
                        ecrans += 1; pg.evaluate(DEPLIER)
                        seuls = pg.evaluate("""() => [...document.querySelectorAll('.relief-cache-barre')].filter(b => b.checkVisibility() !== (b.closest('[data-relief-cache]') || b.nextElementSibling).checkVisibility()).length""")
                        if seuls: egares.append("%s écran %d" % (s or "", k + 1))
                        for i in pg.evaluate(VISIBLES):
                            if i not in vues: vues.add(i); maux += ["%s écran %d, mot %s : %s" % (s or "", k + 1, i, x) for x in jouer_fiche(pg, i, doigt)]
                        z, m = jouer_caches(pg, doigt); zones += z; maux += m
                        if k < n - 1: pg.click("#msSuiv"); pg.wait_for_timeout(110)
                t("%d px, mode mission, %s : les %d fiches et les mots cachés, écran par écran (%d écrans)" % (l, nom, fiches, ecrans),
                  enMission and len(vues) == fiches and zones == encadres(seq if seances[0] else syn) and not maux, maux[:6] or "%d fiches, %d encadrés" % (len(vues), zones))
                t("%d px, mode mission, %s : le bouton « Cacher les mots » ne se montre qu'avec son encadré" % (l, nom), not egares, egares)
            t("%d px, mode mission : aucune erreur de script" % l, not err, err)
            ctx.close()
        nav.close()

    print("\n%d / %d" % (sum(res), len(res)))
    return 0 if all(res) else 1


if __name__ == "__main__":
    sys.exit(main())
