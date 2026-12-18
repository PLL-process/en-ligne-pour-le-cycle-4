#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""banc_parcours.py — le banc du parcours de révision personnalisé (audit Copilot du 11/12/2026, EPIC-04).

    python3 _outils/catalogue/banc_parcours.py              # tout, navigateur compris si Playwright est là
    python3 _outils/catalogue/banc_parcours.py --sans-navigateur

Ce qu'il vérifie, sur les fichiers ENGENDRÉS tels qu'ils sont dans le dépôt (il ne les réécrit pas) :
  B1  la banque est à jour : `banque_parcours.mjs --verifier` sort 0 (les QCM n'ont pas changé depuis) ;
  B2  chaque QCM de niveau qui porte `const QUESTIONS` est dans la banque de son niveau, sous la clé que la page
      utilise pour garder ses réponses (`const KEY`) ; les clés sont uniques ;
  B3  chaque question se tient : une bonne réponse parmi ses propositions, une raison par proposition (`d`), une
      explication et un « à retenir » (correction complète), son image sur le disque, un repère valide (le sien ou
      ceux de sa page) ;
  G1  la page est à jour (le module rend les mêmes octets), liée depuis l'index, atteinte (n°272), sous licence
      (n°321), avec son bloc hors ligne (n°384) ; aucune ressource d'un autre site ;
  N1… dans Chromium (file://, à 390 et 1 280 px) : le niveau se choisit ; les réponses qu'un QCM a gardées dans le
      navigateur comptent dans « où tu en es » ; l'auto-positionnement est gardé ; la compétence fragile est
      recommandée, avec des liens qui existent ; la révision annonce et donne 7 questions au plus, les questions ratées
      d'abord ; « Vérifier » attend un choix ; la correction donne la bonne réponse, le pourquoi de la réponse choisie,
      l'explication et l'« à retenir » ; une balise inconnue du texte s'affiche telle quelle ; le bilan compte juste ;
      une question réussie ne revient pas ; tout tient après rechargement ; « Effacer mon parcours » efface ; rien ne
      déborde ; aucune erreur JavaScript ; aucune requête vers un autre site.

Codes de sortie (règle n°299) : 0 tout est vert · 1 au moins un ✘ · 2 rien n'a pu être lu (fichier absent, node absent).
"""
import importlib.util
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
sys.path.insert(0, str(RACINE / "_outils"))
NIVEAUX = ["5e", "4e", "3e"]
resultats = []


def t(nom, ok, detail=""):
    resultats.append(bool(ok))
    print(("✔ " if ok else "✘ ") + nom + (("  — " + str(detail)) if detail and not ok else ("  · " + str(detail) if detail else "")))


def charger(nom, chemin):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lire_banque(niv):
    src = (RACINE / "_ressources-communes" / "parcours" / f"banque_{niv}.js").read_text(encoding="utf-8")
    m = re.search(r'window\.PARCOURS_BANQUE\["%s"\]=(.*);\s*$' % niv, src, re.S)
    return json.loads(m.group(1))


def main():
    sans_nav = "--sans-navigateur" in sys.argv
    pages = charger("catalogue_pages", ICI / "pages.py")
    page_p = RACINE / pages.PARCOURS
    if not page_p.is_file() or not shutil.which("node"):
        print("✘ page absente ou node absent : lancer python3 _outils/make_index.py")
        return 2
    page = page_p.read_text(encoding="utf-8")

    # B1 — à jour
    r = subprocess.run(["node", str(ICI / "banque_parcours.mjs"), "--verifier"], capture_output=True, text=True, encoding="utf-8")
    t("B1 la banque est à jour (banque_parcours.mjs --verifier)", r.returncode == 0, (r.stderr or r.stdout).strip()[-300:])
    banques = {n: lire_banque(n) for n in NIVEAUX}

    # B2 — chaque QCM de niveau y est, sous sa clé
    attendus = {n: [] for n in NIVEAUX}
    for dossier, _, fichiers in os.walk(RACINE):
        rel = os.path.relpath(dossier, RACINE).replace(os.sep, "/")
        if not rel.startswith("theme-") or "_archive" in rel:
            continue
        m = re.search(r"/([345]e)(/|$)", "/" + rel + "/")
        if not m:
            continue
        for f in fichiers:
            if re.match(r"qcm.*\.html$", f, re.I):
                src = open(os.path.join(dossier, f), encoding="utf-8", errors="ignore").read()
                if re.search(r"const QUESTIONS\s*=", src):
                    cle = re.search(r'const KEY\s*=\s*["\']([^"\']+)', src)
                    attendus[m.group(1)].append((f"{rel}/{f}", cle.group(1) if cle else None))
    for n in NIVEAUX:
        dans = {(q["u"], q["k"]) for q in banques[n]["qcm"]}
        manquants = [a for a in attendus[n] if a not in dans]
        t(f"B2 {n} : les {len(attendus[n])} QCM du niveau sont dans la banque, sous leur clé", not manquants, manquants[:3])
    toutes_cles = [q["k"] for n in NIVEAUX for q in banques[n]["qcm"]]
    t("B2 une clé par QCM (aucune partagée)", len(toutes_cles) == len(set(toutes_cles)))

    # B3 — chaque question se tient
    total, defauts = 0, []
    for n in NIVEAUX:
        B = banques[n]
        for q in B["q"]:
            total += 1
            o, d = q.get("o", []), q.get("d", [])
            ou = f'{B["qcm"][q["i"]]["u"]} q{q["j"] + 1}'
            codes = [q["c"]] if q.get("c") else B["qcm"][q["i"]].get("c", [])
            if not (isinstance(q.get("r"), int) and 0 <= q["r"] < len(o) and len(o) >= 2):
                defauts.append(ou + " : bonne réponse hors des propositions")
            if len(d) != len(o):
                defauts.append(ou + " : une raison par proposition manque")
            if not q.get("expl") or not q.get("ret"):
                defauts.append(ou + " : explication ou « à retenir » absent")
            if q.get("img") and not (RACINE / q["img"]["src"]).is_file():
                defauts.append(ou + " : image absente")
            if not codes or not all(re.match(r"^%s_C\d+\.\d+$" % n, c) for c in codes):
                defauts.append(ou + f" : repère {codes}")
    t(f"B3 les {total} questions se tiennent (réponse, raisons, explication, à retenir, image, repère)", not defauts,
      f"{len(defauts)} défaut(s) : {defauts[:4]}")

    # G1 — la page
    from data_competences import COMP_BY_LEVEL, C_PARENT
    from licence_cc import MENTION
    hl = charger("hors_ligne_poser", RACINE / "_outils" / "hors_ligne" / "poser.py")
    rendu = {}
    pages._ecrire = lambda chemin, texte: rendu.__setitem__(os.path.basename(chemin), texte)
    pages.banque = lambda racine: True     # la banque est jugée par B1, sans la réécrire
    pages.ecrire_parcours(COMP_BY_LEVEL, C_PARENT, str(RACINE), hl.poser, MENTION)
    t("G1 la page est à jour (le module rend les mêmes octets)", rendu.get(pages.PARCOURS) == page, "relancer make_index.py")
    index = (RACINE / "index.html").read_text(encoding="utf-8")
    t("G1 l'index lie la page", f'href="{pages.PARCOURS}"' in index)
    att = charger("controle_atteignabilite", RACINE / "_outils" / "controle_atteignabilite.py")
    t("G1 la marche depuis l'index l'atteint (n°272)", pages.PARCOURS in att.marcher(str(RACINE)))
    t("G1 mention de licence (n°321) et bloc hors ligne (n°384)", 'data-licence="cc-by-nc-sa"' in page and "<!-- hors-ligne " in page)
    ext = [u for u in re.findall(r'(?:src|href)="(https?:[^"]+)"', page) if "creativecommons.org" not in u]
    t("G1 aucune ressource chargée d'un autre site", not ext, ext[:3])
    t("G1 chaque banque est annoncée à la page (data-banque, pour « garder » la page hors ligne)",
      all(f'data-banque="_ressources-communes/parcours/banque_{n}.js"' in page for n in NIVEAUX))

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
                for w in (390, 1280):
                    jouer(b, w)
                b.close()

    print(f"\n{sum(resultats)}/{len(resultats)} vérifications vertes")
    return 0 if all(resultats) else 1


def jouer(b, w):
    ctx = b.new_context(viewport={"width": w, "height": 900})
    pg = ctx.new_page()
    errs, ext = [], []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console : " + m.text) if m.type == "error" else None)
    pg.on("request", lambda r: ext.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    url = (RACINE / "parcours-revision.html").as_uri()
    pg.goto(url)
    pg.wait_for_timeout(300)
    t(f"N1 {w} px : avant le niveau, seules les sections ① et 🔒 se voient",
      pg.locator("#pr-point").is_hidden() and pg.locator("#pr-revision").is_hidden())
    pg.click('.pr-niveaux button[data-niveau="5e"]')
    pg.wait_for_function("() => window.PARCOURS_BANQUE && window.PARCOURS_BANQUE['5e']")
    # un QCM fait sur cet appareil : le premier QCM de 5e, ses 10 premières questions, une sur deux ratée
    sim = pg.evaluate("""() => { const B = window.PARCOURS_BANQUE['5e'], Q = B.qcm[0];
        const qs = B.q.filter(q => q.i === 0).slice(0, 10), rep = Array(Q.n).fill(null), val = Array(Q.n).fill(false);
        qs.forEach((q, k) => { rep[q.j] = k % 2 ? q.r : (q.r + 1) % q.o.length; val[q.j] = true; });
        localStorage.setItem(Q.k, JSON.stringify({reponses: rep, validees: val}));
        const comp = (q) => (q.c || Q.c[0]).match(/_(C\\d+)\\./)[1];
        return {comp: comp(qs[0]), rate: qs[0].q, n: qs.length}; }""")
    pg.reload()
    pg.wait_for_timeout(700)
    t(f"N2 {w} px : le niveau choisi est gardé après rechargement",
      pg.get_attribute('.pr-niveaux button[data-niveau="5e"]', "aria-pressed") == "true")
    preuve = pg.inner_text(f'.pr-comp-liste[data-niveau="5e"] .pr-comp[data-comp="{sim["comp"]}"] .pr-preuve')
    t(f"N2 {w} px : les réponses du QCM comptent dans « où tu en es »", "5 justes sur 10" in preuve, preuve)
    pg.check('.pr-comp-liste[data-niveau="5e"] input[data-comp="C4"][value="2"]', force=True)
    pg.wait_for_timeout(200)
    st = json.loads(pg.evaluate("localStorage.getItem('parcours-revision:v1')") or "{}")
    t(f"N3 {w} px : l'auto-positionnement est gardé", st.get("auto", {}).get("5e", {}).get("C4") == 2, st.get("auto"))
    cons = pg.inner_text("#pr-conseils-liste")
    t(f"N3 {w} px : la compétence fragile ({sim['comp']}) et celle dite « un peu » (C4) sont recommandées",
      sim["comp"] in cons and "C4" in cons, cons[:200])
    hrefs = pg.eval_on_selector_all("#pr-conseils-liste a", "as => as.map(a => a.getAttribute('href'))")
    manquants = [h for h in hrefs if not (RACINE / h.split("#")[0]).is_file()]
    t(f"N3 {w} px : les liens recommandés existent", hrefs and not manquants, manquants[:3])
    t(f"N4 {w} px : la révision annonce 7 questions au plus", "7 questions au plus" in pg.inner_text("#pr-commencer"))
    pg.click("#pr-commencer")
    pg.wait_for_timeout(200)
    meta = pg.inner_text(".pr-q-meta")
    t(f"N4 {w} px : 7 questions, la première ratée au QCM vient en tête",
      "sur 7" in meta and sim["rate"][:30] in pg.inner_text("#pr-q-texte"), meta)
    t(f"N5 {w} px : « Vérifier » attend un choix", pg.is_disabled("#pr-verifier"))
    # une balise inconnue dans le texte (« <masque> ») s'afficherait telle quelle
    juste = pg.evaluate("""() => { const B = window.PARCOURS_BANQUE['5e']; const t = document.getElementById('pr-q-texte').textContent;
        const q = B.q.find(x => t.indexOf(x.q.replace(/<[^>]+>/g, '').slice(0, 25)) >= 0); return q ? q.r : -1; }""")
    faux = (juste + 1) % 4 if juste >= 0 else 0
    pg.locator(".pr-option input").nth(faux).check(force=True)
    t(f"N5 {w} px : un choix active « Vérifier »", pg.is_enabled("#pr-verifier"))
    pg.click("#pr-verifier")
    pg.wait_for_timeout(150)
    cor = pg.inner_text("#pr-retour")
    t(f"N6 {w} px : la correction est complète (bonne réponse, ta réponse, pourquoi, à retenir)",
      all(x in cor for x in ("La bonne réponse", "Ta réponse", "Pourquoi", "À retenir")), cor[:160])
    t(f"N6 {w} px : la question reste lisible pendant la correction (n°300)", pg.locator("#pr-q-texte").is_visible())
    t(f"N6 {w} px : les propositions se verrouillent après « Vérifier »", pg.locator(".pr-option input").first.is_disabled())
    # le reste du tour : la bonne réponse à chaque fois
    n = 1
    while pg.locator("#pr-suivant").count():
        fin = pg.inner_text("#pr-suivant").startswith("Voir")
        pg.click("#pr-suivant")
        pg.wait_for_timeout(100)
        if fin:
            break
        n += 1
        r = pg.evaluate("""() => { const B = window.PARCOURS_BANQUE['5e']; const t = document.getElementById('pr-q-texte').textContent;
            const q = B.q.find(x => t.indexOf(x.q.replace(/<[^>]+>/g, '').slice(0, 25)) >= 0); return q ? q.r : 0; }""")
        pg.locator(".pr-option input").nth(r).check(force=True)
        pg.click("#pr-verifier")
        pg.wait_for_timeout(80)
    bil = pg.inner_text(".pr-bilan")
    t(f"N7 {w} px : 7 questions jouées, bilan « 6 justes sur 7 »", n == 7 and "6 justes sur 7" in bil, (n, bil[:80]))
    st = json.loads(pg.evaluate("localStorage.getItem('parcours-revision:v1')") or "{}")
    reussies = {k for k, v in st.get("revisions", {}).get("5e", {}).items() if v.get("ok")}
    pg.click("#pr-encore")
    pg.wait_for_timeout(150)
    premiere = pg.evaluate("""() => { const B = window.PARCOURS_BANQUE['5e']; const t = document.getElementById('pr-q-texte').textContent;
        const q = B.q.find(x => t.indexOf(x.q.replace(/<[^>]+>/g, '').slice(0, 25)) >= 0); return q ? B.qcm[q.i].k + '#' + q.j : ''; }""")
    t(f"N8 {w} px : une question réussie ne revient pas", premiere and premiere not in reussies, premiere)
    # le texte : une balise inconnue s'affiche telle quelle (riche())
    rendu = pg.evaluate("""() => window.PARCOURS.riche('a <masque> <b>b</b> <script>x</script> <1 ms')""")
    t(f"N9 {w} px : une balise inconnue s'affiche telle quelle, la mise en forme des QCM passe",
      rendu == "a &lt;masque&gt; <b>b</b> &lt;script&gt;x&lt;/script&gt; &lt;1 ms", rendu)
    sw = pg.evaluate("document.documentElement.scrollWidth")
    t(f"N10 {w} px : rien ne déborde", sw <= w, sw)
    pg.click("#pr-effacer")
    pg.wait_for_timeout(100)
    t(f"N11 {w} px : « Effacer mon parcours » efface", pg.evaluate("localStorage.getItem('parcours-revision:v1')") is None
      and pg.locator("#pr-point").is_hidden())
    t(f"N12 {w} px : aucune erreur JavaScript", not errs, errs[:2])
    t(f"N12 {w} px : aucune requête vers un autre site", not ext, ext[:2])
    ctx.close()


if __name__ == "__main__":
    sys.exit(main())
