# -*- coding: utf-8 -*-
"""Banc de la règle d'or n°384 — le site se garde. Joué dans Chromium, comme sur GitHub Pages.

    python3 _outils/hors_ligne/banc_hors_ligne.py            # tous les cas
    python3 _outils/hors_ligne/banc_hors_ligne.py --captures # et les captures de la revue d'écran (390 et 1 280 px)

Un petit serveur sert le dépôt sous `/en-ligne-pour-le-cycle-4/`, comme Pages. « Couper le réseau », c'est à la fois
`context.set_offline(True)` (le navigateur se sait hors ligne) et ARRÊTER le serveur (une requête qui partirait
quand même échoue) : le service worker ne peut rien tricher. La séquence d'essai est le jardin programmé (4e_C9.1) :
cinq activités en ligne (Vittascience), des voix dont la page construit le nom en JavaScript, un lexique et un QCM
reliés.

Sortie (n°299) : 0 tous les cas passent · 1 au moins un échoue · 2 le banc n'a pas pu tourner.
"""
import http.server
import pathlib
import sys
import threading
import time
import urllib.parse

ICI = pathlib.Path(__file__).resolve().parent
DEPOT = ICI.parent.parent
PREFIXE = "/en-ligne-pour-le-cycle-4/"
PORT = 8766
BASE = "http://127.0.0.1:%d%s" % (PORT, PREFIXE)
SEQ = "theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1/"
PAGE = SEQ + "sequence_4e_C9_jardin-programme.html"
LEXIQUE = SEQ + "lexique_4e_C9.1.html"
AILLEURS = ("theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/"
            "sequence_3e_C4.3-C4.4_station_meteo.html")
CAPTURES = ICI / "captures_2026-12-05"

REGLAGES = {"retard_html": 0.0, "remplacer": {}}


class Gestion(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(DEPOT), **k)

    def log_message(self, *a):
        pass

    def translate_path(self, path):
        p = urllib.parse.urlsplit(path).path
        if not p.startswith(PREFIXE):
            return str(DEPOT / "__introuvable__")
        return super().translate_path("/" + p[len(PREFIXE):])

    def do_GET(self):
        p = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)
        rel = p[len(PREFIXE):] if p.startswith(PREFIXE) else None
        if rel is not None and rel.endswith(".html") and REGLAGES["retard_html"]:
            time.sleep(REGLAGES["retard_html"])
        if rel in REGLAGES["remplacer"]:
            corps = REGLAGES["remplacer"][rel].encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
            return
        return super().do_GET()


class Serveur:
    def __init__(self):
        self.srv = None

    def demarrer(self):
        http.server.ThreadingHTTPServer.allow_reuse_address = True
        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Gestion)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def arreter(self):
        if self.srv:
            self.srv.shutdown()
            self.srv.server_close()
            self.srv = None


RESULTATS = []


def cas(nom, ok, detail=""):
    RESULTATS.append((nom, bool(ok), detail))
    print(("  ✅ " if ok else "  ❌ ") + nom + (" — " + detail if detail else ""))


def main(args):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright (Python) absent : NON VÉRIFIÉ.")
        return 2
    captures = "--captures" in args
    if captures:
        CAPTURES.mkdir(exist_ok=True)
    srv = Serveur()
    srv.demarrer()
    erreurs = []
    try:
        with sync_playwright() as pw:
            nav = pw.chromium.launch()
            ctx = nav.new_context(viewport={"width": 1280, "height": 900}, service_workers="allow")
            pg = ctx.new_page()
            pg.on("pageerror", lambda e: erreurs.append(str(e)))
            pg.on("console", lambda m: erreurs.append(m.text) if m.type == "error" else None)

            # 1. le bloc, une fois, avec la bonne racine
            html = (DEPOT / PAGE).read_text(encoding="utf-8")
            cas("la page porte un seul bloc « hors-ligne »", html.count("<!-- hors-ligne v1 : début") == 1)
            cas("data-racine mène à la racine", 'data-racine="../../../../"' in html)

            # 2. en ligne : le service worker s'inscrit et prend la page
            pg.goto(BASE + PAGE)
            pg.evaluate("navigator.serviceWorker.ready")
            pg.reload()
            pg.wait_for_function("navigator.serviceWorker.controller !== null", timeout=15000)
            cas("en ligne, le service worker contrôle la page", True)
            cas("en ligne, le bandeau du réseau est caché", pg.locator(".hl-bandeau").is_hidden())
            bouton = pg.locator(".hl-garder .hl-bouton")
            cas("le bouton « garder » est dans le pied de page", pg.locator("footer .hl-garder").count() == 1)
            cas("il parle de la séquence (la page relie lexique et QCM)", "séquence" in (bouton.text_content() or ""))
            haut = bouton.bounding_box()
            cas("cible tactile de 44 px au moins", haut and haut["height"] >= 44, "%.0f px" % (haut["height"] if haut else 0))

            # 3. garder la séquence
            bouton.click()
            pg.wait_for_function("document.querySelector('.hl-garder .hl-etat').textContent.indexOf('Gardée') >= 0", timeout=120000)
            etiq = pg.locator(".hl-garder .hl-etat").text_content()
            cas("la copie se fait et le dit", "✅" in etiq, etiq.strip())
            cles = pg.evaluate("caches.open('cycle4-pages').then(c => c.keys()).then(k => k.map(r => decodeURI(r.url)))")
            cas("le lexique et le QCM sont gardés", any(k.endswith("lexique_4e_C9.1.html") for k in cles)
                and any(k.endswith("qcm_4e_C9_jardin-programme.html") for k in cles))
            cas("les voix dont le nom est construit en JavaScript sont gardées",
                any(k.endswith("Audio/pompe_etape3.mp3") for k in cles), "%d entrées" % len(cles))
            pg.reload()
            pg.wait_for_function("document.querySelector('.hl-garder .hl-etat').textContent.length > 0", timeout=10000)
            cas("rouverte, la page dit qu'elle est gardée", "Gardée" in pg.locator(".hl-garder .hl-etat").text_content())
            if captures:
                for l in (390, 1280):
                    pg.set_viewport_size({"width": l, "height": 900})
                    pg.locator("footer").scroll_into_view_if_needed()
                    pg.screenshot(path=str(CAPTURES / ("1_en_ligne_pied_%d.png" % l)))
                pg.set_viewport_size({"width": 1280, "height": 900})

            # 4. le réseau coupé
            ctx.set_offline(True)
            srv.arreter()
            pg.reload()
            titre = pg.title()
            cas("sans réseau, la page se rouvre", "jardin" in titre.lower(), titre)
            pg.wait_for_selector(".hl-bandeau:not([hidden])", timeout=8000)
            texte = pg.locator(".hl-bandeau").text_content()
            cas("le bandeau dit « pas de réseau » et la date de la copie", "Pas de réseau" in texte and " le " in texte, texte.strip()[:90])
            n_act = pg.locator(".activite-en-ligne").count()
            n_mar = pg.locator(".hl-sans-reseau").count()
            cas("chaque activité en ligne est marquée", n_act > 0 and n_act == n_mar, "%d / %d" % (n_mar, n_act))
            cas("le bouton « garder » se cache sans réseau", pg.locator(".hl-garder .hl-bouton").is_hidden())
            imgs = pg.evaluate("""Promise.all([...new Set([...document.images].map(i => i.currentSrc || i.src))]
                                   .filter(u => u.startsWith(location.origin)).map(u => fetch(u).then(r => r.status).catch(() => 0)))""")
            cas("toutes les images de la page viennent de la copie", imgs and all(s == 200 for s in imgs), "%d images" % len(imgs))
            morceau = pg.evaluate("""fetch('Audio/pompe_etape2.mp3', {headers: {Range: 'bytes=0-99'}})
                                     .then(async r => [r.status, (await r.arrayBuffer()).byteLength]).catch(() => [0, 0])""")
            cas("un son se lit par morceaux sans réseau (206)", morceau == [206, 100], str(morceau))
            if captures:
                for l in (390, 1280):
                    pg.set_viewport_size({"width": l, "height": 900})
                    pg.evaluate("window.scrollTo(0, 0)")
                    pg.screenshot(path=str(CAPTURES / ("2_hors_ligne_haut_%d.png" % l)))
                    # l'activité en ligne est dans une séance qui n'est pas la première : ouvrir son onglet
                    pg.evaluate("""(() => { const m = document.querySelector('.hl-sans-reseau');
                        const p = m && m.closest('[role=tabpanel]'); const t = p && document.querySelector('[aria-controls="' + p.id + '"]');
                        if (t) t.click(); })()""")
                    vis = pg.locator(".hl-sans-reseau:visible")
                    if vis.count():
                        vis.first.scroll_into_view_if_needed()
                        pg.screenshot(path=str(CAPTURES / ("3_hors_ligne_activite_%d.png" % l)))
                pg.set_viewport_size({"width": 1280, "height": 900})

            pg.goto(BASE + LEXIQUE)
            cas("sans réseau, le lexique relié s'ouvre", "lexique" in pg.title().lower(), pg.title())
            pg.goto(BASE + AILLEURS)
            corps = pg.locator("body").text_content()
            cas("une page jamais ouverte mène à la page de secours", "Sans réseau" in corps and "n’est pas gardée" in corps)
            pg.wait_for_function("document.querySelectorAll('#gardees a').length > 0", timeout=8000)
            cas("la page de secours liste la séquence gardée", "jardin" in pg.locator("#gardees").text_content().lower())
            liens_ok = pg.evaluate("[...document.querySelectorAll('#gardees a, #vues a, #accueil a')].every(a => a.href.startsWith(location.origin + '/en-ligne-pour-le-cycle-4/'))")
            cas("ses liens sont des adresses entières, justes à n'importe quelle adresse", liens_ok)
            if captures:
                for l in (390, 1280):
                    pg.set_viewport_size({"width": l, "height": 900})
                    pg.screenshot(path=str(CAPTURES / ("4_page_de_secours_%d.png" % l)), full_page=True)
                pg.set_viewport_size({"width": 1280, "height": 900})

            # 5. le réseau revient. `goto` peut être servi par le cache HTTP du navigateur (le service worker y passe
            #    aussi) : c'est alors une page « fraîche », et le bandeau se contente de disparaître au retour du réseau.
            #    `reload` revalide : sans réseau, c'est la copie, et au retour la page propose la dernière version.
            pg.goto(BASE + PAGE)
            pg.reload()
            srv.demarrer()
            ctx.set_offline(False)
            pg.wait_for_function("document.querySelector('.hl-bandeau').textContent.indexOf('revenu') >= 0", timeout=8000)
            cas("le réseau revenu, la page propose la dernière version",
                pg.locator(".hl-bandeau button").text_content().strip().startswith("🔄"))

            # 6. en ligne, on lit toujours la dernière version
            neuf = (DEPOT / PAGE).read_text(encoding="utf-8").replace("<title>", "<title>VERSION NEUVE — ", 1)
            REGLAGES["remplacer"][PAGE] = neuf
            pg.reload()
            cas("en ligne, la page vient du réseau (version neuve)", pg.title().startswith("VERSION NEUVE"), pg.title()[:40])
            REGLAGES["remplacer"].clear()
            pg.reload()

            # 7. un réseau trop lent : la copie au bout de 8 s, et la page le dit
            REGLAGES["retard_html"] = 12
            t0 = time.time()
            pg.reload(timeout=30000)
            duree = time.time() - t0
            pg.wait_for_selector(".hl-bandeau:not([hidden])", timeout=5000)
            cas("réseau trop lent : la copie au bout de 8 s, dite", 7 < duree < 11 and "assez vite" in pg.locator(".hl-bandeau").text_content(),
                "%.1f s" % duree)
            REGLAGES["retard_html"] = 0

            # 8. dans un cadre, le bloc se tait
            REGLAGES["remplacer"]["__cadre__.html"] = '<!doctype html><title>cadre</title><iframe id="f" src="%s" width="600" height="400"></iframe>' % PAGE
            pg.goto(BASE + "__cadre__.html")
            fr = pg.frame_locator("#f")
            fr.locator("body").wait_for()
            time.sleep(1)
            cas("une page montrée dans un cadre n'ajoute ni bandeau ni bouton",
                fr.locator(".hl-bandeau").count() == 0 and fr.locator(".hl-garder").count() == 0)
            REGLAGES["remplacer"].clear()

            # 9. à l'impression
            pg.goto(BASE + PAGE)
            pg.emulate_media(media="print")
            cas("à l'impression, ni bandeau ni bouton", pg.evaluate(
                "getComputedStyle(document.querySelector('.hl-garder')).display") == "none")
            pg.emulate_media(media="screen")

            # 10. l'accueil : manifeste, icône, inscription
            pg.goto(BASE + "index.html")
            cas("l'accueil porte le manifeste", pg.locator('link[rel="manifest"]').count() == 1)
            man = pg.evaluate("fetch('manifeste.webmanifest').then(r => r.json())")
            cas("le manifeste a ses deux icônes", len(man.get("icons", [])) == 2 and man.get("start_url") == "./index.html")
            cas("aucune erreur dans la console (en ligne)", not [e for e in erreurs if "ERR_INTERNET_DISCONNECTED" not in e
                                                                 and "Failed to load resource" not in e], "; ".join(erreurs[:3]))
            ctx.close()

            # 11. le kit, ouvert depuis un fichier
            ctx2 = nav.new_context()
            pg2 = ctx2.new_page()
            err2 = []
            pg2.on("pageerror", lambda e: err2.append(str(e)))
            pg2.goto((DEPOT / PAGE).as_uri())
            time.sleep(0.5)
            cas("ouverte depuis un fichier : pas de bouton « garder »", pg2.locator(".hl-garder").count() == 0)
            cas("ouverte depuis un fichier : aucune erreur du bloc", not err2, "; ".join(err2[:2]))
            ctx2.set_offline(True)
            pg2.evaluate("window.dispatchEvent(new Event('offline'))")
            cas("ouverte depuis un fichier, sans réseau : activités marquées, pas de bandeau",
                pg2.locator(".hl-sans-reseau").count() > 0 and pg2.locator(".hl-bandeau").is_hidden())
            ctx2.close()
            nav.close()
    finally:
        srv.arreter()
    rates = [r for r in RESULTATS if not r[1]]
    print("\nBanc n°384 : %d / %d" % (len(RESULTATS) - len(rates), len(RESULTATS)))
    return 1 if rates else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
