#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc du film du lampadaire dans « Programmer le lampadaire » (5e_C6.1, activité 3, bloc #lampadaire-3d) — posé le 04/12/2026.

    python3 tests_lampadaire_3d_programme.py

Le film est celui de 5e_C4.1, dans sa version SANS NUMÉROS, sans copie : ici, les numéros de la figure « pièce par
pièce » n'ont pas cours (la séquence parle du programme, de ses entrées et de ses sorties) ; son banc à lui, `5e_C4.1/tests_lampadaire_3d.py`, vérifie la fabrication.
Celui-ci vérifie la pose : les adresses mènent aux fichiers de 5e_C4.1 ; le bloc ne porte aucune légende numérotée ;
le texte dit le vrai lampadaire, avec ses réglages d'origine, que le simulateur fait varier ; le bloc est posé avant le document « paramètres et effets » ; le lecteur est muet, sans boucle ni lecture
automatique, `preload="none"` ; dans Chromium : rien de demandé ni joué à l'ouverture, un film joué une fois jusqu'à
son image complète, aucun débordement à 390 et 1 280 px, le « mouvement réduit », le mode mission, l'épinglé qui ne
copie pas le film, aucune ressource distante, zéro erreur JavaScript ; à l'impression : le bloc caché, et pas une page
de plus qu'avant le bloc (3).
Ce qu'il NE vérifie PAS : que le film aide l'élève (cela se regarde, en classe) ; la lecture du film sur les postes du
collège, sous Safari ou sur tablette (seul Chromium tourne ici).
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (Playwright).
"""
import html as H
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
PAGE = ICI / "sequence_5e_C6.1-C6.3_programmer_lampadaire.html"
R = "../../../C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/"
PAGES_AVANT = 3                          # pages A4 imprimées, mesurées sur main avant le bloc (04/12/2026)
res = []

try:
    from playwright.sync_api import sync_playwright
except ImportError as e:
    print("outil manquant :", e)
    sys.exit(2)


def t(nom, ok, detail=""):
    res.append((nom, bool(ok)))
    print(("✔" if ok else "✘"), nom, "" if ok else detail)


html = PAGE.read_text(encoding="utf-8")
debut = html.find('<section class="s3d" id="lampadaire-3d"')
bloc = html[debut:html.find("</section>", debut)] if debut >= 0 else ""
t("un seul bloc #lampadaire-3d, dans l'activité 3",
  html.count('id="lampadaire-3d"') == 1 and html.find('id="act3"') < debut < html.find('id="act4"'))
t("posé juste avant le document « paramètres et effets »", 0 < debut < html.find('data="Images/parametres_et_effets.svg"') and html.find('data="Images/parametres_et_effets.svg"') - debut < 6000)
v = (re.search(r"<video[^>]*>", bloc) or re.search("", "")).group(0)
t("le lecteur : controls, playsinline, preload=\"none\", l'affiche sans numéros de 5e_C4.1 ; ni muet, ni autoplay, ni loop (le film parle ; chantier « animations uniformes », 20/12/2026)",
  " muted" not in v and all(m in v for m in (" controls", " playsinline", 'preload="none"', 'poster="%sImages/lampadaire_3d_sans_numeros.jpg"' % R))
  and "autoplay" not in bloc and " loop" not in bloc, v)
sources = re.findall(r'<source src="([^"]+)" type="video/(mp4|webm)">', bloc)
t("deux sources, .mp4 puis .webm, vers les fichiers sans numéros de 5e_C4.1, qui existent",
  [s for s, _ in sources] == [R + "Films/lampadaire_3d_sans_numeros_narre.mp4", R + "Films/lampadaire_3d_sans_numeros_narre.webm"]
  and all((ICI / s).resolve().exists() for s, _ in sources), str(sources))
texte = H.unescape(re.sub(r"<[^>]+>", " ", bloc))
t("aucune légende numérotée (les numéros de la figure n'ont pas cours ici)", "<li value=" not in bloc and "<ol" not in bloc)
t("le texte : le vrai lampadaire, avec ses réglages d'origine, que le simulateur fait varier ; et ce que le modèle simplifie",
  all(m in texte for m in ('vrai lampadaire', "réglages d'origine", 'simulateur')) and "Modèle simplifié" in texte, texte[:300])
t("le film est décrit (aria-label), sans nommer de fonction ni de panne",
  re.search(r'aria-label="Film de 28 secondes[^"]{200,}"', v)
  and not re.search(r"capte|stocke|convertit|transforme|en panne|cass|grill", v, re.I), v[:200])

ETAT = """() => { const v = document.getElementById('l3dFilm'), b = document.getElementById('l3dJouer');
  const r = b.getBoundingClientRect();
  return { enPause: v.paused, temps: v.currentTime, fini: v.ended, boucle: v.loop, bouton: b.textContent, haut: r.height,
           deborde: document.documentElement.scrollWidth - document.documentElement.clientWidth } }"""


def ouvrir(b, largeur=390, calme=False):
    ctx = b.new_context(viewport={"width": largeur, "height": 844}, reduced_motion="reduce" if calme else "no-preference")
    pg = ctx.new_page()
    demandes, erreurs = [], []
    pg.on("request", lambda r: demandes.append(r.url))
    pg.on("pageerror", lambda e: erreurs.append(str(e)))
    pg.goto(PAGE.as_uri())
    pg.wait_for_timeout(900)
    return ctx, pg, demandes, erreurs


def films(demandes):
    return [u for u in demandes if "/Films/" in u and not u.endswith(".vtt")]


with sync_playwright() as p:
    b = p.chromium.launch()
    ctx, pg, demandes, erreurs = ouvrir(b)
    e = pg.evaluate(ETAT)
    t("à l'ouverture : aucun film demandé, rien ne joue", not films(demandes) and e["enPause"] and e["temps"] == 0)
    pg.evaluate("() => { const s = document.getElementById('lampadaire-3d'); const p = s.closest('.seance-panel, [role=tabpanel]'); "
                "if (p && getComputedStyle(p).display === 'none') { const t = document.querySelector("
                "'[data-panel=\"' + p.id + '\"], [aria-controls=\"' + p.id + '\"]'); if (t) t.click(); } }")
    pg.wait_for_timeout(300)
    pg.locator("#lampadaire-3d").scroll_into_view_if_needed()
    pg.wait_for_timeout(300)
    e = pg.evaluate(ETAT)
    t("à 390 px, dans sa séance : le bouton fait 44 px de haut au moins ; aucun débordement",
      e["haut"] >= 44 and e["deborde"] <= 0, str(e))
    pg.click("#l3dJouer")
    pg.wait_for_timeout(28600)
    e = pg.evaluate(ETAT)
    t("« Lancer avec le son » : il se joue une fois, sans boucle, et s'arrête sur sa dernière image (27,6 s)",
      e["fini"] and not e["boucle"] and abs(e["temps"] - 27.62) < 0.3 and e["bouton"].startswith("↻"), str(e))
    t("seul le .mp4 sans numéros est demandé, celui de 5e_C4.1",
      films(demandes) and all("/5e_C4.1/Films/lampadaire_3d_sans_numeros_narre.mp4" in u for u in films(demandes)), str(films(demandes)))
    copie = pg.evaluate("""() => { const d = document.querySelector('#act3 details.epingle');
      if (!d) return -1; d.open = true; return d.querySelectorAll('video, #lampadaire-3d, .s3d').length }""")
    t("l'épinglé du contexte (n°375) ne copie pas le film", copie <= 0, str(copie))
    t("aucune ressource distante, aucune erreur JavaScript",
      not [u for u in demandes if u.startswith(("http://", "https://"))] and not erreurs, str(erreurs)[:300])
    ctx.close()

    ctx, pg, demandes, erreurs = ouvrir(b, largeur=1280)
    e = pg.evaluate(ETAT)
    t("à 1 280 px : aucun débordement, rien ne joue", e["deborde"] <= 0 and e["enPause"] and not films(demandes))
    pg.emulate_media(media="print")
    pg.wait_for_timeout(400)
    t("à l'impression : le bloc est caché", pg.evaluate("getComputedStyle(document.getElementById('lampadaire-3d')).display") == "none")
    pdf = pg.pdf(format="A4")
    pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf))
    t("à l'impression : pas une page de plus qu'avant le bloc (%d)" % PAGES_AVANT, 0 < pages <= PAGES_AVANT, "%d pages" % pages)
    ctx.close()

    ctx, pg, demandes, erreurs = ouvrir(b, calme=True)
    e = pg.evaluate(ETAT)
    t("« mouvement réduit » : l'affiche (l'image complète) est montrée, aucun film ne part seul",
      e["enPause"] and not films(demandes) and not erreurs)
    ctx.close()

    ctx, pg, demandes, erreurs = ouvrir(b)
    bouton = pg.get_by_role("button", name=re.compile("Mode mission"))
    vu, ou = False, ""
    if bouton.count():
        bouton.first.click()
        pg.wait_for_timeout(600)
        for _ in range(30):
            vu = pg.evaluate("() => { const r = document.getElementById('lampadaire-3d').getBoundingClientRect(); return r.height > 200 }")
            if vu or not pg.locator("#msSuiv").count():
                break
            pg.click("#msSuiv")
            pg.wait_for_timeout(250)
        ou = pg.evaluate("() => (document.getElementById('msOu') || {}).textContent || ''")
    t("mode mission : le bloc se montre avec l'activité 3, sans erreur", vu and not erreurs, ou)
    ctx.close()
    b.close()

ok = sum(1 for _, v in res if v)
print("\n%d / %d tests passés" % (ok, len(res)))
sys.exit(0 if ok == len(res) else 1)
