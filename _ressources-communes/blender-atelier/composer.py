#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""composer.py — la vue large, la loupe et les pastilles numérotées, assemblées en un film et deux images.

Commun aux films en 3D du dépôt (né des trois freins de 5e_C1.2, 28/11/2026). Un lot écrit son `habiller.py` :
quelques lignes qui décrivent sa loupe et ses pastilles, puis appellent `composer()`.

Le script Blender du lot rend chaque objet DEUX fois : la vue large (LARG × HAUT) et la loupe (un carré) ; il écrit
aussi, dans `<nom>_reperes.json`, où tombe chaque pièce à la dernière image (fonction `atelier.projeter`). Ici, sans
Blender (Pillow, ffmpeg) :

  · la loupe est posée dans un rond, reliée par un trait au petit rond qui montre d'où elle est prise ;
  · les pastilles sont dessinées en 2D, nettes à 340 px, chacune reliée à sa pièce par un trait ;
  · elles apparaissent à la fin du film, une à une ; elles sont toutes sur l'affiche (règle d'or n°176).

Sorties, pour chaque objet : <nom>_compose.mp4 (presque sans perte), <nom>_complet_sombre.png (l'affiche),
<nom>_complet_clair.png (l'impression). Dépendances : Pillow, ffmpeg.
"""
import json
import math
import os
import subprocess

from PIL import Image, ImageDraw, ImageFont

K = 3                                    # on dessine trois fois plus grand, puis on réduit : traits lisses
ENCRE = {"sombre": dict(trait="#e4eaf5", bord="#0b1b39", fond="#ffffff", chiffre="#0b1b39"),
         "clair": dict(trait="#0b1b39", bord="#ffffff", fond="#0b1b39", chiffre="#ffffff")}


class Cadre:
    """Les mesures d'un film : taille, cadence, loupe, pastilles."""

    def __init__(self, larg=960, haut=676, fps=24, duree=4.5, loupe=(460, 98), cote=480, rayon=232,
                 pastille=32, chiffre=41, debut=3.5, pas=1 / 6, fondu=0.25, sans_loupe=False, loupe_debut=None,
                 loupe_fondu=0.5):
        self.larg, self.haut, self.fps, self.duree = larg, haut, fps, duree
        self.loupe, self.cote, self.rayon = loupe, cote, rayon
        self.centre = (loupe[0] + cote // 2, loupe[1] + cote // 2)
        self.pastille, self.chiffre = pastille, chiffre
        self.debut, self.pas, self.fondu = debut, pas, fondu
        self.sans_loupe = sans_loupe
        self.loupe_debut, self.loupe_fondu = loupe_debut, loupe_fondu   # la loupe peut n'apparaître qu'en cours de film


def police(taille):
    for chemin in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                   "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                   r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf",
                   "/Library/Fonts/Arial Bold.ttf"):
        if os.path.exists(chemin):
            return ImageFont.truetype(chemin, taille)
    raise SystemExit("composer.py : aucune police grasse trouvée (DejaVu Sans Bold, Liberation, Segoe UI, Arial).")


def _toile(c):
    return Image.new("RGBA", (c.larg * K, c.haut * K), (0, 0, 0, 0))


def _reduire(c, im):
    return im.resize((c.larg, c.haut), Image.LANCZOS)


def _trait(d, a, b, encre, epais=3):
    for couleur, e in ((encre["bord"], epais + 3), (encre["trait"], epais)):
        d.line([(a[0] * K, a[1] * K), (b[0] * K, b[1] * K)], fill=couleur, width=e * K)


def _rond(d, c, r, encre, epais=3):
    for couleur, e, rr in ((encre["bord"], epais + 3, r + 1.5), (encre["trait"], epais, r)):
        d.ellipse([(c[0] - rr) * K, (c[1] - rr) * K, (c[0] + rr) * K, (c[1] + rr) * K], outline=couleur,
                  width=int(e * K))


def _vers(a, b, distance):
    n = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
    return (a[0] + (b[0] - a[0]) * distance / n, a[1] + (b[1] - a[1]) * distance / n)


def point(c, reperes, vue, nom):
    x, y = reperes[vue][nom]
    return (x, y) if vue == "large" else (c.loupe[0] + x, c.loupe[1] + y)


def masque(c):
    m = Image.new("L", (c.cote * K, c.cote * K), 0)
    r = c.cote * K / 2
    ImageDraw.Draw(m).ellipse([r - c.rayon * K, r - c.rayon * K, r + c.rayon * K, r + c.rayon * K], fill=255)
    return m.resize((c.cote, c.cote), Image.LANCZOS)


def decor(c, plan, reperes, fond):
    """Le rond de la loupe, le petit rond sur la vue large, et le trait qui les relie."""
    im = _toile(c)
    if c.sans_loupe or not plan.get("zone"):
        return _reduire(c, im)
    encre, d = ENCRE[fond], ImageDraw.Draw(im)
    nom, r = plan["zone"]
    z = point(c, reperes, "large", nom)
    _trait(d, _vers(z, c.centre, r), _vers(c.centre, z, c.rayon), encre)
    _rond(d, z, r, encre)
    _rond(d, c.centre, c.rayon, encre, epais=4)
    return _reduire(c, im)


def pastille(c, reperes, fond, numero, vue, nom, decalage):
    encre, im = ENCRE[fond], _toile(c)
    d = ImageDraw.Draw(im)
    ancre = point(c, reperes, vue, nom)
    centre = (ancre[0] + decalage[0], ancre[1] + decalage[1])
    r = c.pastille * (1.12 if len(str(numero)) > 1 else 1.0)
    if math.hypot(*decalage) > r:                         # la pastille est à côté de la pièce : un trait y mène
        _trait(d, centre, ancre, encre, epais=2)
        d.ellipse([(ancre[0] - 4.5) * K, (ancre[1] - 4.5) * K, (ancre[0] + 4.5) * K, (ancre[1] + 4.5) * K],
                  fill=encre["trait"], outline=encre["bord"], width=K)
    d.ellipse([(centre[0] - r) * K, (centre[1] - r) * K, (centre[0] + r) * K, (centre[1] + r) * K],
              fill=encre["fond"], outline=encre["bord"], width=3 * K)
    taille = c.chiffre if len(str(numero)) == 1 else int(c.chiffre * 0.8)
    d.text((centre[0] * K, centre[1] * K), str(numero), font=police(taille * K), fill=encre["chiffre"], anchor="mm")
    return _reduire(c, im)


def composer(nom, plan, rendus, sortie, c):
    """Assemble l'objet `nom` : `plan` = {"zone": (repère, rayon) ou None, "pastilles": [(n, vue, repère, (dx, dy))]}."""
    with open(os.path.join(rendus, nom + "_reperes.json"), encoding="utf-8") as f:
        reperes = json.load(f)
    rond_loupe = masque(c)
    travail = os.path.join(sortie, "_calques")
    os.makedirs(travail, exist_ok=True)
    calques = {}
    for fond in ("sombre", "clair"):
        couches = [decor(c, plan, reperes, fond)] + [pastille(c, reperes, fond, *p) for p in plan["pastilles"]]
        calques[fond] = couches
        image = Image.open(os.path.join(rendus, "%s_large_%s.png" % (nom, fond))).convert("RGBA")
        if not c.sans_loupe:
            loupe = Image.open(os.path.join(rendus, "%s_loupe_%s.png" % (nom, fond))).convert("RGBA")
            image.paste(loupe, c.loupe, rond_loupe)
        for couche in couches:
            image.alpha_composite(couche)
        image.convert("RGB").save(os.path.join(sortie, "%s_complet_%s.png" % (nom, fond)))
    chemins = []
    rond_loupe.save(os.path.join(travail, nom + "_masque.png"))
    for i, couche in enumerate(calques["sombre"]):
        chemins.append(os.path.join(travail, "%s_calque%d.png" % (nom, i)))
        couche.save(chemins[-1])
    d = str(c.duree)
    entrees = ["-i", os.path.join(rendus, nom + "_large_maitre.mp4")]
    if not c.sans_loupe:
        entrees += ["-i", os.path.join(rendus, nom + "_loupe_maitre.mp4"),
                    "-loop", "1", "-framerate", str(c.fps), "-t", d, "-i", os.path.join(travail, nom + "_masque.png")]
    for ch in chemins:
        entrees += ["-loop", "1", "-framerate", str(c.fps), "-t", d, "-i", ch]
    if c.sans_loupe:
        graphe = ["[0:v][1:v]overlay=0:0[v1]"]
        premier = 2
    else:
        graphe = ["[1:v]format=yuva444p[lv]", "[2:v]format=gray[mk]", "[lv][mk]alphamerge[lp0]"]
        if c.loupe_debut is not None:                   # le rond et son trait arrivent ensemble, en fondu
            f = "fade=t=in:st=%.3f:d=%.3f:alpha=1" % (c.loupe_debut, c.loupe_fondu)
            graphe += ["[lp0]%s[lp]" % f, "[3:v]format=rgba,%s[dc]" % f]
        else:
            graphe += ["[lp0]null[lp]", "[3:v]null[dc]"]
        graphe += ["[0:v][lp]overlay=%d:%d[v0]" % c.loupe, "[v0][dc]overlay=0:0[v1]"]
        premier = 4
    for k in range(1, len(chemins)):
        graphe.append("[%d:v]fade=t=in:st=%.3f:d=%.3f:alpha=1[p%d]" % (premier + k - 1, c.debut + (k - 1) * c.pas,
                                                                       c.fondu, k))
        graphe.append("[v%d][p%d]overlay=0:0[v%d]" % (k, k, k + 1))
    film = os.path.join(sortie, nom + "_compose.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error"] + entrees + [
        "-filter_complex", ";".join(graphe), "-map", "[v%d]" % len(chemins), "-t", d, "-r", str(c.fps),
        "-c:v", "libx264", "-crf", "8", "-preset", "slow", "-pix_fmt", "yuv420p", "-an", film], check=True)
    return film
