#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc du lampadaire en 3D (5e_C4.1, activité 1, bloc #lampadaire-3d) — film, affiche, page, impression.

    python3 tests_lampadaire_3d.py

Ce qu'il vérifie : les trois fichiers (film .mp4 et .webm, affiche), leur forme et leur poids ;
que le film fait 8 s, 960 × 676, 24 images/s, sans son ; que sa dernière image est son affiche (règle d'or n°176) ;
les scripts de fabrication ; que les numéros des pastilles et de la légende sont ceux de la figure « pièce par pièce »,
avec ses mots (n°348) ; dans la page : le bloc posé après le schéma annoté et avant la figure, le lecteur (muet, sans
boucle ni lecture automatique, `preload="none"`) ; dans Chromium : rien de demandé ni joué à l'ouverture, un film joué
une fois jusqu'à son image complète, aucun débordement à 390 px, le mode mission, le « mouvement réduit », aucune
ressource distante, zéro erreur JavaScript ; à l'impression : le bloc caché, et pas une page de plus qu'avant
le bloc (six).
Ce qu'il NE vérifie PAS : que le film soit juste et clair pour un élève (cela se regarde, en classe) ; sa lecture sur
les postes du collège, sous Safari ou sur tablette (seul Chromium tourne ici) ; l'impression hors Chromium.
Codes de sortie : 0 tout passe, 1 un contrôle échoue, 2 un outil manque (ffmpeg, ffprobe, Pillow, Playwright).
"""
import base64
import ast
import html as H
import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ICI = pathlib.Path(__file__).resolve().parent
DEPOT = ICI.parents[3]
GEN = ICI / "_generation" / "film_lampadaire"
COMMUN = DEPOT / "_ressources-communes" / "blender-atelier"
PAGE = ICI / "sequence_5e_C4.1-C4.8_lampadaire_intelligent.html"
FIGURE = ICI / "lampadaire_en_pieces.html"
MP4, WEBM = ICI / "Films" / "lampadaire_3d.mp4", ICI / "Films" / "lampadaire_3d.webm"
JPG = ICI / "Images" / "lampadaire_3d.jpg"
PAGES_AVANT = 6                          # pages A4 de la séquence imprimée, mesurées sur main avant le bloc (03/12/2026)
res = []

try:
    from PIL import Image, ImageChops, ImageStat
    from playwright.sync_api import sync_playwright
except ImportError as e:
    print("outil manquant :", e)
    sys.exit(2)
if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
    print("outil manquant : ffmpeg et ffprobe")
    sys.exit(2)


def t(nom, ok, detail=""):
    res.append((nom, bool(ok)))
    print(("✔" if ok else "✘"), nom, "" if ok else detail)


# 1 · les fichiers
presents = all(p.exists() for p in (MP4, WEBM, JPG))
t("film .mp4 et .webm et affiche présents, de bonne forme",
  presents and MP4.read_bytes()[4:8] == b"ftyp" and WEBM.read_bytes()[:4] == b"\x1a\x45\xdf\xa3"
  and JPG.read_bytes()[:2] == b"\xff\xd8")
if presents:
    t("moins de 600 Ko par film, 100 Ko pour l'affiche",
      MP4.stat().st_size < 600_000 and WEBM.stat().st_size < 600_000 and JPG.stat().st_size < 100_000,
      "%d %d %d" % tuple(p.stat().st_size for p in (MP4, WEBM, JPG)))
    for chemin, codec in ((MP4, "h264"), (WEBM, "vp9")):
        r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                            "stream=codec_type,codec_name,width,height,pix_fmt,r_frame_rate,nb_read_frames", "-of", "json",
                            str(chemin)], capture_output=True, text=True)
        flux = json.loads(r.stdout or "{}").get("streams", [])
        v = [s for s in flux if s.get("codec_type") == "video"]
        t("%s : %s, 960 × 676, 24 images/s, 248 images (10,3 s), sans son" % (chemin.suffix, codec),
          len(flux) == 1 and v and v[0]["codec_name"] == codec and (v[0]["width"], v[0]["height"]) == (960, 676)
          and v[0]["pix_fmt"] == "yuv420p" and v[0]["r_frame_rate"] == "24/1" and v[0].get("nb_read_frames") == "248",
          str(flux))
    with tempfile.TemporaryDirectory() as tmp:
        fin = pathlib.Path(tmp) / "fin.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MP4), "-vf", "select=eq(n\\,247)", "-frames:v", "1", str(fin)])
        ecart = 255.0
        if fin.exists():
            a, b = Image.open(fin).convert("RGB"), Image.open(JPG).convert("RGB")
            ecart = sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3 if a.size == b.size else 255.0
        t("la dernière image du film est son affiche (n°176)", ecart < 4.0, "écart moyen %.1f" % ecart)

# 2 · les scripts de fabrication
for p in (GEN / "generer.py", GEN / "habiller.py", COMMUN / "atelier.py", COMMUN / "composer.py"):
    try:
        ast.parse(p.read_text(encoding="utf-8"))
        ok = True
    except (OSError, SyntaxError):
        ok = False
    t("script %s présent et lisible par Python" % p.name, ok)
t("assembler.sh présent, il encode les trois fichiers de la page",
  (GEN / "assembler.sh").exists() and all(m in (GEN / "assembler.sh").read_text(encoding="utf-8")
                                          for m in ("libx264", "libvpx-vp9", "lampadaire_3d.jpg")))
r = subprocess.run([sys.executable, str(GEN / "habiller.py")], capture_output=True, text=True)
t("habiller.py sans argument : sa notice et le code 2", r.returncode == 2 and "habiller.py" in r.stdout)
_spec = importlib.util.spec_from_file_location("habiller_lampadaire", GEN / "habiller.py")
habiller = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(habiller)
numeros = [p[0] for p in habiller.PLAN["pastilles"]]

# 3 · les numéros et les mots de la figure (n°348)
mots_figure = dict((int(n), H.unescape(m).strip()) for n, m in
                   re.findall(r"<li><b>(\d{1,2})</b> <span><strong>([^<]+)</strong>", FIGURE.read_text(encoding="utf-8")))
html = PAGE.read_text(encoding="utf-8")
debut = html.find('<section class="s3d" id="lampadaire-3d"')
bloc = html[debut:html.find("</section>", debut)]
legende = [(int(n), H.unescape(re.sub(r"<[^>]+>", "", m))) for n, m in re.findall(r'<li value="(\d+)">(.+?)</li>', bloc)]
t("légende de la page : les numéros des pastilles, rangés dans l'ordre", [n for n, _ in legende] == sorted(numeros),
  "%s / %s" % ([n for n, _ in legende], sorted(numeros)))
def _norm(m):
    return re.sub(r"^(l'|le |la |les )", "", m.lower()).split(" (")[0].strip()
t("chaque numéro dit le même mot que la figure « pièce par pièce »",
  len(mots_figure) >= 13 and len(legende) == 13 and all(_norm(mots_figure.get(n, "?"))[:9] == _norm(m)[:9] for n, m in legende),
  str([(n, m, mots_figure.get(n)) for n, m in legende if _norm(mots_figure.get(n, "?"))[:9] != _norm(m)[:9]]))

# 4 · la page, lue comme un texte
t("un seul bloc #lampadaire-3d", html.count('id="lampadaire-3d"') == 1 and debut > 0)
t("posé après le schéma annoté et avant la figure à manipuler",
  html.find('data="Images/lampadaire_fonctions_solutions.svg"') < debut < html.find('id="a1-figure-lampadaire"'))
v = (re.search(r"<video[^>]*>", bloc) or re.search("", "")).group(0)
t("le lecteur : controls, playsinline, preload=\"none\", une affiche ; ni muet, ni autoplay, ni loop (le film parle, n°387)",
  all(m in v for m in (" controls", " playsinline", 'preload="none"', 'poster="Images/lampadaire_3d.jpg"'))
  and " muted" not in v and "autoplay" not in bloc and " loop" not in bloc, v)
t("deux sources écrites en entier : .mp4 puis .webm, et elles existent",
  re.search(r'<source src="Films/lampadaire_3d_narre\.mp4" type="video/mp4">\s*<source src="Films/lampadaire_3d_narre\.webm" '
            r'type="video/webm">', bloc) and (ICI / "Films" / "lampadaire_3d_narre.mp4").exists()
  and (ICI / "Films" / "lampadaire_3d_narre.webm").exists())
# 19/12/2026 : depuis la livraison du Smart City Lab (a2338d73), la piste est écrite DANS la page (`data:text/vtt`), pour que
# les sous-titres s'affichent aussi quand la page s'ouvre depuis un dossier (Chromium refuse une piste `file://`). Le banc
# attendait le chemin du fichier et disait 29 / 30. Il accepte les deux écritures ; la piste écrite dans la page doit être,
# au caractère près, le fichier `Films/lampadaire_3d_narre.fr.vtt`, qui reste la source (sinon les deux textes divergent).
VTT = (ICI / "Films" / "lampadaire_3d_narre.fr.vtt").read_text(encoding="utf-8")
_piste = re.search(r'<track kind="captions" src="([^"]+)" srclang="fr"', bloc)
_src = _piste.group(1) if _piste else ""
_dans_la_page = _src.startswith("data:text/vtt;charset=utf-8;base64,") and base64.b64decode(_src.split(",", 1)[1]).decode("utf-8") == VTT
t("sous-titres WebVTT français posés sur le film (le fichier, ou sa copie exacte écrite dans la page), et la piste son existe dans le .mp4 et le .webm",
  (_src == "Films/lampadaire_3d_narre.fr.vtt" or _dans_la_page)
  and VTT.startswith("WEBVTT")
  and all("audio" in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0",
          str(ICI / "Films" / ("lampadaire_3d_narre." + e))], capture_output=True, text=True).stdout for e in ("mp4", "webm")))
t("le film est décrit (aria-label) : ce qu'on y voit, sans dire à quoi sert chaque pièce",
  re.search(r'aria-label="Film de 28 secondes[^"]{200,}"', v) and not re.search(r"capte|stocke|convertit|transforme|alimente|acqu|traite", v, re.I), v[:200])

# 5 · dans Chromium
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
    return [u.rsplit("/", 1)[-1] for u in demandes if "/Films/" in u and not u.endswith(".vtt")]   # les sous-titres (quelques octets) ne sont pas un film


with sync_playwright() as p:
    b = p.chromium.launch()
    ctx, pg, demandes, erreurs = ouvrir(b)
    e = pg.evaluate(ETAT)
    t("à l'ouverture : aucun film demandé, rien ne joue", not films(demandes) and e["enPause"] and e["temps"] == 0)
    t("à 390 px : le bouton fait 44 px de haut au moins ; aucun débordement", e["haut"] >= 44 and e["deborde"] <= 0, str(e))
    pg.locator("#lampadaire-3d").scroll_into_view_if_needed()
    pg.click("#l3dJouer")
    pg.wait_for_timeout(28800)
    e = pg.evaluate(ETAT)
    t("« Lancer avec le son » : il se joue une fois, sans boucle, et s'arrête sur sa dernière image (27,9 s)",
      e["fini"] and not e["boucle"] and abs(e["temps"] - 27.9) < 0.3 and e["bouton"].startswith("↻"), str(e))
    t("seul le .mp4 est demandé", set(films(demandes)) == {"lampadaire_3d_narre.mp4"}, str(films(demandes)))
    pg.click("#l3dJouer")
    pg.wait_for_timeout(700)
    e = pg.evaluate(ETAT)
    t("« Revoir le film » le relance depuis le début", not e["enPause"] and 0 < e["temps"] < 2, str(e))
    t("aucune ressource distante, aucune erreur JavaScript",
      not [u for u in demandes if u.startswith(("http://", "https://"))] and not erreurs, str(erreurs)[:300])
    ctx.close()

    ctx, pg, demandes, erreurs = ouvrir(b, largeur=1280)
    e = pg.evaluate(ETAT)
    t("à 1 280 px : aucun débordement, rien ne joue", e["deborde"] <= 0 and e["enPause"] and not films(demandes))
    pg.emulate_media(media="print")
    pg.wait_for_timeout(400)
    t("à l'impression : le bloc est caché (le schéma annoté et la fiche A4 de la figure suffisent)",
      pg.evaluate("getComputedStyle(document.getElementById('lampadaire-3d')).display") == "none")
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
            vu = pg.evaluate("() => { const r = document.getElementById('lampadaire-3d').getBoundingClientRect(); return r.height > 200 }")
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
