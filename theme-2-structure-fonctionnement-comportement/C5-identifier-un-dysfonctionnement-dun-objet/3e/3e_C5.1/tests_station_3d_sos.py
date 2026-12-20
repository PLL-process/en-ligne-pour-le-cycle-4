#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc du film de la station dans « SOS station » (3e_C5.1, activité 1, bloc #station-3d) — posé le 03/12/2026.

    python3 tests_station_3d_sos.py

Le film est celui de 3e_C4.3, sans copie (comme la figure « pièce par pièce ») : son banc à lui,
`3e_C4.3/tests_station_3d.py`, vérifie les fichiers, leurs mesures et leur fabrication. Celui-ci vérifie la pose :
les adresses mènent aux fichiers de 3e_C4.3 ; la légende est celle de 3e_C4.3, numéro pour numéro et mot pour mot ;
le texte dit que le film montre la station avant le cyclone, quand tout marche (le relevé dit ce qu'on constate
après) ; le bloc est posé après le relevé des symptômes et avant la figure ; le lecteur est muet, sans boucle ni
lecture automatique, `preload="none"` ; dans Chromium : rien de demandé ni joué à l'ouverture, un film joué une fois
jusqu'à son image complète, aucun débordement à 390 et 1 280 px, le « mouvement réduit », le mode mission, l'épinglé
qui ne copie pas le film, aucune ressource distante, zéro erreur JavaScript ; à l'impression : le bloc caché, et pas
une page de plus qu'avant le bloc (quatre).
Ce qu'il NE vérifie PAS : que la comparaison aide l'élève (cela se regarde, en classe) ; la lecture du film sur les
postes du collège, sous Safari ou sur tablette (seul Chromium tourne ici).
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (Playwright).
"""
import html as H
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
C43 = ICI.parents[2] / "C4-decrire-et-caracteriser-lorganisation" / "3e" / "3e_C4.3"
PAGE = ICI / "sequence_3e_C5.1-C5.4_sos_station_reparer.html"
PAGE_C43 = C43 / "sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html"
R = "../../../C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/"
PAGES_AVANT = 4                          # pages A4 de la séquence imprimée, mesurées sur main avant le bloc (03/12/2026)
res = []

try:
    from playwright.sync_api import sync_playwright
except ImportError as e:
    print("outil manquant :", e)
    sys.exit(2)


def t(nom, ok, detail=""):
    res.append((nom, bool(ok)))
    print(("✔" if ok else "✘"), nom, "" if ok else detail)


def bloc_de(texte):
    d = texte.find('<section class="s3d" id="station-3d"')
    return d, texte[d:texte.find("</section>", d)] if d >= 0 else ""


# 1 · la page, lue comme un texte
html = PAGE.read_text(encoding="utf-8")
debut, bloc = bloc_de(html)
_, bloc43 = bloc_de(PAGE_C43.read_text(encoding="utf-8"))
t("un seul bloc #station-3d", html.count('id="station-3d"') == 1 and debut > 0)
t("posé après le relevé des symptômes et avant la figure à manipuler",
  html.find('data="Images/station_en_panne_symptomes.svg"') < debut < html.find('id="a1-figure-station"'))
v = (re.search(r"<video[^>]*>", bloc) or re.search("", "")).group(0)
t("le lecteur : controls, playsinline, preload=\"none\", l'affiche de 3e_C4.3 ; ni muet, ni autoplay, ni loop (le film parle)",
  " muted" not in v and all(m in v for m in (" controls", " playsinline", 'preload="none"', 'poster="%sImages/station-alerte_3d.jpg"' % R))
  and "autoplay" not in bloc and " loop" not in bloc, v)
sources = re.findall(r'<source src="([^"]+)" type="video/(mp4|webm)">', bloc)
t("deux sources, .mp4 puis .webm, vers les fichiers de 3e_C4.3, qui existent",
  [s for s, _ in sources][:2] == [R + "Films/station-alerte_3d_narre.mp4", R + "Films/station-alerte_3d_narre.webm"]
  and all((ICI / s).resolve().exists() for s, _ in sources), str(sources))
legende = re.findall(r'<li value="(\d+)">([^<]+)</li>', bloc)
t("la légende est celle de 3e_C4.3, numéro pour numéro et mot pour mot (n°348)",
  len(legende) == 16 and legende == re.findall(r'<li value="(\d+)">([^<]+)</li>', bloc43), str(legende))
texte = H.unescape(re.sub(r"<[^>]+>", " ", bloc))
t("le texte dit : avant le cyclone, quand tout marche ; et il fait comparer avec le relevé",
  "avant le cyclone, quand tout marche" in texte and "Compare" in texte and "relevé" in texte, texte[:300])
t("le film est décrit (aria-label), et le texte ne dit pas quelle pièce est en panne",
  re.search(r'aria-label="Film de 28 secondes[^"]{200,}"', v)
  and not re.search(r"en panne|cass|coupé|fondu|grill", texte, re.I), texte[:300])

# 2 · dans Chromium
ETAT = """() => { const v = document.getElementById('s3dFilm'), b = document.getElementById('s3dJouer');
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
    return [u.rsplit("/", 1)[-1] for u in demandes if "/Films/" in u and not u.endswith(".vtt")]


with sync_playwright() as p:
    b = p.chromium.launch()
    ctx, pg, demandes, erreurs = ouvrir(b)
    e = pg.evaluate(ETAT)
    t("à l'ouverture : aucun film demandé, rien ne joue", not films(demandes) and e["enPause"] and e["temps"] == 0)
    t("à 390 px : le bouton fait 44 px de haut au moins ; aucun débordement", e["haut"] >= 44 and e["deborde"] <= 0, str(e))
    pg.locator("#station-3d").scroll_into_view_if_needed()
    pg.click("#s3dJouer")
    pg.wait_for_timeout(29300)
    e = pg.evaluate(ETAT)
    t("« Lancer avec le son » : il se joue une fois, sans boucle, et s'arrête sur sa dernière image (28,3 s ; chantier « animations uniformes », 20/12/2026)",
      e["fini"] and not e["boucle"] and abs(e["temps"] - 28.29) < 0.3 and e["bouton"].startswith("↻"), str(e))
    t("seul le .mp4 est demandé, celui de 3e_C4.3",
      [u for u in demandes if "/Films/" in u] and all("/3e_C4.3/Films/station-alerte_3d_narre.mp4" in u
                                                      for u in demandes if "/Films/" in u and not u.endswith(".vtt")), str(films(demandes)))
    copie = pg.evaluate("""() => { const d = document.querySelector('#act1 details.epingle');
      if (!d) return -1; d.open = true; return d.querySelectorAll('video, #station-3d, .s3d').length }""")
    t("l'épinglé du contexte (n°375) ne copie pas le film", copie <= 0, str(copie))
    t("aucune ressource distante, aucune erreur JavaScript",
      not [u for u in demandes if u.startswith(("http://", "https://"))] and not erreurs, str(erreurs)[:300])
    ctx.close()

    ctx, pg, demandes, erreurs = ouvrir(b, largeur=1280)
    e = pg.evaluate(ETAT)
    t("à 1 280 px : aucun débordement, rien ne joue", e["deborde"] <= 0 and e["enPause"] and not films(demandes))
    pg.emulate_media(media="print")
    pg.wait_for_timeout(400)
    t("à l'impression : le bloc est caché (le relevé des symptômes suffit)",
      pg.evaluate("getComputedStyle(document.getElementById('station-3d')).display") == "none")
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
        for _ in range(20):
            vu = pg.evaluate("() => { const r = document.getElementById('station-3d').getBoundingClientRect(); return r.height > 200 }")
            if vu or not pg.locator("#msSuiv").count():
                break
            pg.click("#msSuiv")
            pg.wait_for_timeout(250)
        ou = pg.evaluate("() => (document.getElementById('msOu') || {}).textContent || ''")
    t("mode mission : le bloc se montre avec l'activité 1, sans erreur", vu and not erreurs, ou)
    ctx.close()
    b.close()

ok = sum(1 for _, v in res if v)
print("\n%d / %d tests passés" % (ok, len(res)))
sys.exit(0 if ok == len(res) else 1)
