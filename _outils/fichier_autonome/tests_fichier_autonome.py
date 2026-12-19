#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de l'outil « fichier autonome » : un petit site piégé, emballé puis ouvert seul dans Chromium (19/12/2026).

    python3 _outils/fichier_autonome/tests_fichier_autonome.py

Le petit site réunit ce que le premier emballage (écrit pour une seule page) avait oublié ou que la tournée des 60 séquences
a fait tomber : une image par largeur d'écran (`srcset`), un lien `download` sans nom, un son dont un script construit le
nom, une adresse de lien réécrite par un script, une phrase rangée dans un attribut `data-…`, un chemin écrit dans un
commentaire, une feuille de style avec `url(…)`, une page dans un cadre, un film en deux formats.
Les sons et le film sont copiés du dépôt (il faut de vrais fichiers pour qu'un navigateur les charge).

CODES DE SORTIE (n°299) : 0 tout passe · 1 un test échoue · 2 le banc n'a pas pu tourner.
"""
import base64
import shutil
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import empaqueter  # noqa: E402

DEPOT = ICI.parent.parent
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAIAAAACCAYAAABytg0kAAAAFElEQVR4nGP8z8Dwn4GBgYGJAQoAHgYCAf0bCqUAAAAASUVORK5CYII=")
SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 20"><rect width="40" height="20" fill="#246"/></svg>'
RESULTATS = []


def test(nom, ok, detail=""):
    RESULTATS.append(bool(ok))
    print(("✅ " if ok else "❌ ") + f"{len(RESULTATS):02d} · {nom}" + (f" — {detail}" if detail and not ok else ""))


def premier(motif):
    for p in sorted(DEPOT.glob(motif)):
        if "_generation" not in p.as_posix() and p.stat().st_size < 2_500_000:
            return p
    return None


PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Page piégée</title>
<link rel="stylesheet" href="style.css"><script src="code.js" defer></script>
<style>.fond{width:20px;height:20px;background:url(Images/fond.png)}</style></head><body><main>
<h1>Page piégée</h1>
<img id="i1" src="Images/a.png" width="2" height="2" alt="image simple">
<picture><source media="(max-width: 600px)" srcset="Images/a_etroite.png"><img id="i2" src="Images/a.png" width="2" height="2" alt="image par largeur"></picture>
<object data="Images/schema.svg" type="image/svg+xml" width="40" height="20"></object>
<div class="fond"></div>
<p><a id="pkt" href="reseau.pkt" download>le réseau</a> <a id="grand" href="Images/schema.svg" target="_blank" rel="noopener">le schéma en grand</a></p>
<p><a id="qcm" href="qcm_test.html">Le QCM</a> <a id="lex" href="lexique_test.html#mot">Le lexique</a> <a id="lex2" href="lexique_test.html">Encore le lexique</a></p>
<p><a id="site" href="../../index.html">Accueil</a> <a id="autre" href="autre.html#partie">Une autre page</a> <a id="ancre" href="sequence_test.html#fin">vers la fin</a></p>
<iframe src="cadre.html" width="200" height="60" title="cadre"></iframe>
<p><button type="button" class="voix-consigne" data-voix="voix/c123">🔊 Écouter</button></p>
VIDEO
<p data-pourquoi="Une phrase longue, rangée dans un attribut : ce n'est pas un chemin, même si elle finit par un point.">Un texte.</p>
<!-- <img src="photos/absente.jpg" alt="photo à venir"> -->
<p id="fin">Fin.</p>
<script>
document.querySelector('.voix-consigne').addEventListener('click',function(){var a=new Audio();a.src=this.getAttribute('data-voix')+(a.canPlayType('audio/ogg')?'.ogg':'.mp3');a.play().catch(function(){});});
document.getElementById('qcm').href='qcm_test.html#depart=court';
</script>
</main></body></html>"""


def site(racine, son, film):
    lot = racine / "theme-test" / "lot"
    for d in ("Images", "voix", "Films"):
        (lot / d).mkdir(parents=True, exist_ok=True)
    (racine / "index.html").write_text("<!doctype html><title>Accueil</title><p>Accueil</p>", encoding="utf-8")
    for n in ("a.png", "a_etroite.png", "fond.png"):
        (lot / "Images" / n).write_bytes(PNG)
    (lot / "Images" / "schema.svg").write_text(SVG, encoding="utf-8")
    (lot / "style.css").write_text("h1{color:#246}.autre{background:url('Images/fond.png')}", encoding="utf-8")
    (lot / "code.js").write_text("window.__codeCharge=true;", encoding="utf-8")
    (lot / "reseau.pkt").write_bytes(b"PKT" * 200)
    for n, t in (("qcm_test.html", "QCM"), ("lexique_test.html", "Lexique"), ("autre.html", "Autre"), ("cadre.html", "Cadre")):
        (lot / n).write_text(f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>{t}</title><p>{t} · <img src="Images/a.png" alt=""> <a href="sequence_test.html">retour</a></p>' + "x" * 300, encoding="utf-8")
    video = ""
    if son:
        shutil.copy2(son, lot / "voix" / "c123.mp3")
        ogg = son.with_suffix(".ogg")
        shutil.copy2(ogg if ogg.is_file() else son, lot / "voix" / "c123.ogg")
    if film:
        shutil.copy2(film, lot / "Films" / "f.mp4")
        webm = film.with_suffix(".webm")
        (lot / "Films" / "f.webm").write_bytes(webm.read_bytes() if webm.is_file() else b"webm")
        video = ('<video controls preload="metadata" width="160"><source src="Films/f.webm" type="video/webm"><source src="Films/f.mp4" type="video/mp4"></video>'
                 # un film qu'un script pose plus tard : son affiche par la propriété, ses sources par du HTML (animation de 5e_C1.1)
                 '<video id="v2" muted playsinline preload="none" width="160"></video>'
                 '<script>(function(){var v=document.getElementById("v2"),a={mp4:"Films/f.mp4",webm:"Films/f.webm",affiche:"Images/a.png"};v.poster=a.affiche;'
                 "v.innerHTML='<source src=\"'+a.mp4+'\" type=\"video/mp4\"><source src=\"'+a.webm+'\" type=\"video/webm\">';})();</script>")
    (lot / "sequence_test.html").write_text(PAGE.replace("VIDEO", video), encoding="utf-8")
    return lot


def main():
    try:
        import banc
        from playwright.sync_api import sync_playwright
    except Exception as e:
        print("⛔ EN PANNE — Playwright (Python) introuvable :", e)
        return 2
    son, film = premier("theme-*/**/voix/*.mp3"), premier("theme-*/**/Films/*.mp4")
    travail = Path(tempfile.mkdtemp(prefix="tests_fichier_autonome_"))
    try:
        racine = travail / "site"
        lot = site(racine, son, film)
        empaqueter.RACINE = racine.resolve()                                # l'outil travaille sur le petit site
        code, fichier = empaqueter.emballer(lot / "sequence_test.html", travail / "sortie")
        h = fichier.read_text(encoding="utf-8")
        sans = __import__("re").sub(r"data:[a-z]+/[a-z0-9.+;=-]+,[A-Za-z0-9+/=]+", "DATA", h)
        test("l'emballage se termine sans chemin oublié (code 0)", code == 0, f"code {code}")
        test("images, image par largeur d'écran (srcset), objet et url() des styles sont dans le fichier",
             all(x not in sans for x in ('src="Images/', 'srcset="Images/', 'data="Images/', "url(Images/", "url('Images/")) and 'srcset="DATA"' in sans)
        test("la feuille de style et le script liés sont recopiés dans la page", "<link" not in sans and 'src="code.js"' not in sans and "window.__codeCharge=true" in sans)
        test("un lien `download` sans nom reçoit le nom du fichier, une seule fois", sans.count('download="reseau.pkt"') == 1 and 'href="reseau.pkt"' not in sans
             and not __import__("re").search(r'download="reseau\.pkt"[^>]*\sdownload[\s>]', sans))
        test("le QCM et le lexique se téléchargent, le lexique n'est emballé qu'une fois",
             sans.count('data-fa-lien="qcm_test.html"') == 1 and sans.count('data-fa-lien="lexique_test.html"') == 2 and sans.count('"lexique_test.html":"DATA"') == 1)
        test("une autre page du site garde une adresse du site publié ; un lien vers la page elle-même devient une ancre",
             'href="' + empaqueter.SITE + 'index.html"' in sans and 'href="' + empaqueter.SITE + 'theme-test/lot/autre.html#partie"' in sans and 'href="#fin"' in sans)
        test("une phrase dans un attribut data-… et un chemin dans un commentaire restent tels quels",
             "ce n'est pas un chemin, même si elle finit par un point." in sans and 'src="photos/absente.jpg"' in sans)
        if son:
            test("le son dont un script construit le nom est dans la table ; l'adresse .ogg mène au MP3", '"voix/c123.mp3":"DATA"' in sans and '"voix/c123.ogg":"voix/c123.mp3"' in sans)
        if film:
            test("le film garde son MP4 seul", "data:video/mp4" in h and "data:video/webm" not in h and 'src="Films/f.webm"' not in sans)
        with sync_playwright() as p:
            nav = p.chromium.launch()
            defauts, resume = banc.jouer(nav, fichier, lot / "sequence_test.html")
            test("ouvert seul, réseau coupé, à 390 et 1 280 px : rien ne manque, les téléchargements ont un nom et un contenu", not defauts, " | ".join(defauts)[:300])
            # la page réécrit l'adresse de son bouton QCM : le clic doit quand même donner le fichier
            ctx = nav.new_context(accept_downloads=True)
            ctx.set_offline(True)
            pg = ctx.new_page()
            pg.goto(fichier.as_uri(), wait_until="load")
            with pg.expect_download(timeout=8000) as dl:
                pg.click("#qcm")
            test("un lien dont un script a réécrit l'adresse télécharge quand même sa page", dl.value.suggested_filename == "qcm_test.html", dl.value.suggested_filename)
            test("le script lié s'exécute dans le fichier", pg.evaluate("window.__codeCharge===true"))
            if film:
                r = pg.evaluate("""async()=>{const v=document.getElementById('v2');v.preload='auto';v.load();for(let i=0;i<25&&v.readyState<1&&!v.error;i++)await new Promise(z=>setTimeout(z,200));
                    return {affiche:v.poster.slice(0,10),sources:[...v.querySelectorAll('source')].map(x=>x.src.slice(0,14)),pret:v.readyState,erreur:v.error?v.error.code:null}}""")
                test("un film posé par un script (affiche par propriété, sources en HTML) se charge depuis le fichier",
                     r["affiche"].startswith("data:image") and r["sources"] == ["data:video/mp4", "data:video/mp4"] and r["pret"] >= 1 and not r["erreur"], str(r))
            ctx.close()
            # le banc doit VOIR un fichier cassé : on en fabrique un
            (lot / "sequence_cassee.html").write_text(PAGE.replace("VIDEO", "").replace('src="Images/a.png" width="2" height="2" alt="image simple"', 'src="Images/absente.png" alt="image absente"'), encoding="utf-8")
            code2, casse = empaqueter.emballer(lot / "sequence_cassee.html", travail / "sortie")
            defauts2, _ = banc.jouer(nav, casse)
            test("une image absente : l'emballage le dit (code 1) et le banc le voit", code2 == 1 and any("image" in d or "appel" in d for d in defauts2), f"code {code2} · {defauts2[:2]}")
            nav.close()
        # 19/12/2026 (soir) — l'outil ne dépend pas de la machine : types écrits dans ses tables, fichier écrit en octets
        import mimetypes
        source = (ICI / "empaqueter.py").read_text(encoding="utf-8")
        e = empaqueter.Emballeur(())
        for nom in ("essai.py", "essai.xyz", "essai.pkt"):
            (lot / nom).write_bytes(b"x = 1\n")
        vrai = mimetypes.guess_type
        mimetypes.guess_type = lambda *a, **k: ("application/x-selon-la-machine", None)   # ce qu'un registre Windows pourrait répondre
        try:
            types = [e.uri(lot / n).split(";")[0] for n in ("essai.py", "essai.xyz", "essai.pkt")]
        finally:
            mimetypes.guess_type = vrai
        test("le type d'un fichier ne vient jamais de la machine : .py connu, extension inconnue en application/octet-stream",
             types == ["data:text/x-python", "data:application/octet-stream", "data:application/octet-stream"] and "import mimetypes" not in source, str(types))
        test("le fichier est écrit en octets (pas de fin de ligne ajoutée selon le système)", "write_bytes(h.encode(" in source and "cible.write_text" not in source
             and fichier.read_bytes() == h.encode("utf-8"))
        test("le niveau se lit dans le dossier de la séquence, sinon dans son nom",
             [empaqueter.niveau(Path(x)) for x in ("/d/theme-2/C4/5e/5e_C4.1/sequence_x.html", "/d/theme-1/C1/sequence_3e_C1.1_y.html", "/d/theme-1/C1/sequence-z.html")]
             == ["5e", "3e", "tous niveaux"])
        a1, a2 = travail / "a.bin", travail / "sous" / "b.bin"
        a2.parent.mkdir(exist_ok=True); a1.write_bytes(b"un"); a2.write_bytes(b"deux")
        a3 = travail / "c.bin"; a3.write_bytes(b"deux ")
        test("l'empreinte d'un lot ne dépend ni de l'ordre ni des dossiers, et change avec un seul octet",
             empaqueter.empreinte([a1, a2]) == empaqueter.empreinte([a2, a1]) != empaqueter.empreinte([a1, a3]))
        # Les fins de ligne du dépôt, quel que soit le dossier de travail (Windows et `core.autocrlf`)
        import subprocess
        test("sans git, un fichier texte est emballé tel qu'il est", empaqueter.gardes_en_crlf() is None)
        depot = travail / "depot"
        (depot / "theme-test").mkdir(parents=True)
        git = ["git", "-C", str(depot), "-c", "user.name=banc", "-c", "user.email=banc@exemple.invalid", "-c", "core.autocrlf=false"]
        try:
            subprocess.run(["git", "init", "-q", str(depot)], check=True, capture_output=True)
            (depot / "theme-test" / "dessin.svg").write_bytes(b"<svg>\n<rect/>\n</svg>\n")
            (depot / "theme-test" / "tableur.csv").write_bytes(b"a;b\r\n1;2\r\n")
            subprocess.run(git + ["add", "-A"], check=True, capture_output=True)
            subprocess.run(git + ["commit", "-q", "-m", "depart"], check=True, capture_output=True)
            (depot / "theme-test" / "dessin.svg").write_bytes(b"<svg>\r\n<rect/>\r\n</svg>\r\n")     # ce que fait un git de Windows à l'extraction
            empaqueter.RACINE, empaqueter._GARDES_EN_CRLF = depot.resolve(), None
            e2 = empaqueter.Emballeur(())
            lu = [base64.b64decode(e2.uri(depot / "theme-test" / n).split(",", 1)[1]) for n in ("dessin.svg", "tableur.csv")]
            test("avec git : un fichier texte extrait en CRLF est emballé avec les LF du dépôt ; un CSV que le dépôt garde en CRLF les garde",
                 lu == [b"<svg>\n<rect/>\n</svg>\n", b"a;b\r\n1;2\r\n"], str(lu))
        except (OSError, subprocess.CalledProcessError) as ex:
            print("ℹ Non joué : les fins de ligne du dépôt (git ne répond pas : %s)." % str(ex)[:80])
        finally:
            empaqueter.RACINE, empaqueter._GARDES_EN_CRLF = racine.resolve(), None
        if not son or not film:
            print("ℹ Non joué : " + ("le son " if not son else "") + ("le film " if not film else "") + "(aucun fichier de ce type trouvé dans le dépôt).")
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print(f"\n{sum(RESULTATS)} / {len(RESULTATS)}")
    return 0 if all(RESULTATS) else 1


if __name__ == "__main__":
    sys.exit(main())
