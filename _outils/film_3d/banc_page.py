# -*- coding: utf-8 -*-
"""Un film « Comment ça marche ? » dans SA page : ce que le banc commun (banc_films.mjs) ne peut pas savoir.

    sys.path.insert(0, str(DEPOT / "_outils" / "film_3d")); from banc_page import Banc
    b = Banc(PAGE, "lampadaire-3d", ["lampadaire"])      la page, l'identifiant du bloc qui porte le ou les films, les films
    b.t("un contrôle propre à la page", condition, "détail si ça rate")
    b.commun()                                            le banc commun sur ces films : lecture, question, bande, mots, affiche, papier
    b.dans_la_page(pages_a4=6, au_papier="caché")         Chromium : silence à l'ouverture, 390 et 1 280 px, mouvement réduit, impression,
                                                          mode mission, épinglé du contexte
    b.fin()                                               « N / M tests passés » ; sortie 0 ou 1 (2 si un outil manque)

Ce qu'il ne dit pas : que le film aide l'élève (cela se regarde, en classe) ; sa lecture sur les postes du collège, sous Safari
ou sur tablette (seul Chromium tourne ici)."""
import json
import pathlib
import re
import shutil
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent

try:
    from playwright.sync_api import sync_playwright
except ImportError as e:
    print("outil manquant :", e)
    sys.exit(2)
if not (shutil.which("node") and shutil.which("ffmpeg")):
    print("outil manquant : node et ffmpeg")
    sys.exit(2)


class Banc:
    def __init__(self, page, bloc, films):
        self.page, self.bloc, self.films, self.res = pathlib.Path(page), bloc, list(films), []
        self.html = self.page.read_text(encoding="utf-8")
        self.debut = self.html.find('id="%s"' % bloc)
        self.debut = self.html.rfind("<", 0, self.debut) if self.debut >= 0 else -1
        balise = re.match(r"<(\w+)", self.html[self.debut:]).group(1) if self.debut >= 0 else "section"
        self.fin_bloc = self.html.find("</%s>" % balise, self.debut) if self.debut >= 0 else -1
        self.dedans = self.html[self.debut:self.fin_bloc] if self.debut >= 0 else ""
        self.ids = [json.loads((ICI / "films" / f / "film.json").read_text(encoding="utf-8"))["id"] for f in self.films]

    def t(self, nom, ok, detail=""):
        self.res.append((nom, bool(ok)))
        print(("✔" if ok else "✘"), nom, "" if ok else detail)

    def pose(self, avant=None, apres=None):
        """un seul bloc, un volet par film dans l'ordre, posé après `apres` et avant `avant` (deux morceaux de la page)"""
        h = self.html
        self.t("un seul bloc #%s" % self.bloc, h.count('id="%s"' % self.bloc) == 1 and self.debut >= 0)
        places = [self.dedans.find('id="%s-film-volet"' % i) for i in self.ids]
        self.t("dans ce bloc : %d film(s), dans l'ordre %s" % (len(self.ids), ", ".join(self.films)), all(p > 0 for p in places) and places == sorted(places), str(places))
        if apres is not None:
            self.t("le bloc est posé après « %s »" % apres[:60], 0 <= h.find(apres) < self.debut, "%d / %d" % (h.find(apres), self.debut))
        if avant is not None:
            self.t("le bloc est posé avant « %s »" % avant[:60], 0 < self.debut < h.find(avant, self.debut), "%d / %d" % (self.debut, h.find(avant, self.debut)))

    def commun(self):
        """banc_films.mjs sur ces films ; son compte est repris tel quel"""
        r = subprocess.run(["node", str(ICI / "banc_films.mjs"), *self.films], capture_output=True, text=True)
        derniere = (r.stdout.strip().splitlines() or [r.stderr[:300]])[-1]
        self.t("banc commun des films : " + derniere, r.returncode == 0, "\n".join(l for l in r.stdout.splitlines() if "✘" in l) or r.stderr[:600])

    def dans_la_page(self, pages_a4, au_papier="caché", activite=None, montre_au_papier=None):
        """pages_a4 : le nombre de pages imprimées avant le film, à ne pas dépasser ; au_papier : « caché », « montré » (`montre_au_papier` dit alors
        quel morceau reste, un sélecteur) ou None (le bloc est dans une séance fermée)"""
        volet = "#%s-film-volet" % self.ids[0]

        def films(d):
            return [u for u in d if "/Films/" in u and not u.endswith(".vtt") and not u.startswith("data:")]

        def ouvrir(nav, largeur, calme=False):
            c = nav.new_context(viewport={"width": largeur, "height": 844}, reduced_motion="reduce" if calme else "no-preference")
            p, d, x = c.new_page(), [], []
            p.on("request", lambda r: d.append(r.url))
            p.on("pageerror", lambda e: x.append(str(e)))
            p.goto(self.page.as_uri())
            p.wait_for_timeout(900)
            return c, p, d, x

        joue = "(b) => [...document.querySelectorAll('#' + b + ' video')].some(v => !v.paused || v.currentTime > 0)"
        with sync_playwright() as pw:
            nav = pw.chromium.launch()
            for largeur in (390, 1280):
                c, p, d, x = ouvrir(nav, largeur)
                self.t("à %d px, à l'ouverture : aucun film demandé, rien ne joue, rien ne déborde" % largeur,
                       not films(d) and not p.evaluate(joue, self.bloc) and p.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), str(films(d)))
                self.t("à %d px : aucune ressource distante, aucune erreur JavaScript" % largeur,
                       not [u for u in d if u.startswith(("http://", "https://"))] and not x, str(x)[:300])
                copie = p.evaluate("(v) => [...document.querySelectorAll('details.epingle')].filter(e => { e.open = true; return e.querySelector('video, ' + v) }).length", volet)
                self.t("à %d px : l'épinglé du contexte (n°375) ne copie pas le film" % largeur, copie == 0, str(copie))
                if largeur == 1280:
                    p.emulate_media(media="print")
                    p.wait_for_timeout(400)
                    affiche = p.evaluate("(b) => getComputedStyle(document.getElementById(b)).display", self.bloc)
                    if au_papier is None:
                        pass                                  # le bloc est dans une séance fermée : le papier ne la montre pas
                    elif au_papier == "caché":
                        self.t("à l'impression : le bloc est caché", affiche == "none", affiche)
                    else:
                        reste = p.evaluate("""([b, s]) => { const z = document.getElementById(b), r = [...z.querySelectorAll(s)];
                          return { vus: r.length && r.every(e => e.getBoundingClientRect().height > 0),
                                   lecteurs: [...z.querySelectorAll('video, .f3d-volet button')].filter(e => e.getBoundingClientRect().height > 0).length } }""", [self.bloc, montre_au_papier])
                        self.t("à l'impression : « %s » reste, ni lecteur ni bouton" % montre_au_papier, affiche != "none" and reste["vus"] and not reste["lecteurs"], str(reste))
                    n = len(re.findall(rb"/Type\s*/Page[^s]", p.pdf(format="A4")))
                    self.t("à l'impression : pas une page de plus qu'avant le film (%d)" % pages_a4, 0 < n <= pages_a4, "%d pages" % n)
                c.close()
            c, p, d, x = ouvrir(nav, 390, calme=True)
            self.t("« mouvement réduit » : rien ne part seul, l'affiche (l'image complète) est là",
                   not films(d) and not p.evaluate(joue, self.bloc) and p.evaluate("(b) => [...document.querySelectorAll('#' + b + ' video')].every(v => /_fonctionnement\\.jpg$|_2d\\.jpg$/.test(v.poster))", self.bloc) and not x)
            c.close()
            c, p, d, x = ouvrir(nav, 390)
            bouton, vu, ou = p.get_by_role("button", name=re.compile("Mode mission")), False, ""
            if bouton.count():
                bouton.first.click()
                p.wait_for_timeout(600)
                for _ in range(40):
                    vu = p.evaluate("(b) => document.getElementById(b).getBoundingClientRect().height > 60", self.bloc)
                    if vu or not p.locator("#msSuiv").count():
                        break
                    p.click("#msSuiv")
                    p.wait_for_timeout(250)
                ou = p.evaluate("() => (document.getElementById('msOu') || {}).textContent || ''")
            self.t("mode mission : le bloc se montre%s, sans erreur" % (" avec « %s »" % activite if activite else ""), vu and (not activite or activite in ou) and not x, ou or str(x)[:200])
            c.close()
            nav.close()

    def fin(self):
        ok = sum(1 for _, v in self.res if v)
        print("\n%d / %d tests passés" % (ok, len(self.res)))
        sys.exit(0 if self.res and ok == len(self.res) else 1)
