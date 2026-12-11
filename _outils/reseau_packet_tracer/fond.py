# -*- coding: utf-8 -*-
"""fond.py — l'arrière-plan d'un réseau dans Packet Tracer : les lieux de la séance, éclaircis et nommés (n°389, point 7).

Pascal, le 11/12/2026 : « Il est impératif pour des raisons cognitives et pédagogiques que dans ces captures d'écran avec
Packet Tracer il y ait un arrière-plan ultra premium avec Canva ou mieux afin de matérialiser, représenter la situation. »

L'illustration (générée par Canva, sans texte ni appareil) est voilée de blanc pour que les noms et les adresses de
Packet Tracer restent lisibles par-dessus, puis chaque lieu reçoit son nom, en capitales sombres sur un cartouche clair.
L'image produite se pose dans Packet Tracer (Set Background Image › Use Original Image) : la capture du réseau reste une
capture du logiciel, le fond en fait partie.

Usage :
  python3 _outils/reseau_packet_tracer/fond.py illustration.png fond.png --largeur 1300 --voile 0.45 \\
      --zone "SALLE DE TECHNO@0.30,0.12" --zone "CDI@0.22,0.55" …
  --zone   « NOM@x,y » : le nom du lieu et la position de son cartouche, en fraction de la largeur et de la hauteur ;
  --voile  part de blanc mêlée à l'image (0 : rien ; 1 : tout blanc) ;
  --largeur  largeur de l'image produite, en pixels de l'espace de Packet Tracer (son zoom 100 %).
Sortie : 0 écrit · 2 illustration illisible.
"""
import argparse, os, sys

from PIL import Image, ImageDraw, ImageFont

POLICES = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
           "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]


def police(taille):
    for p in POLICES:
        if os.path.isfile(p):
            return ImageFont.truetype(p, taille)
    return ImageFont.load_default()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("illustration"); ap.add_argument("sortie")
    ap.add_argument("--largeur", type=int, default=1300)
    ap.add_argument("--voile", type=float, default=0.45)
    ap.add_argument("--zone", action="append", default=[])
    ap.add_argument("--taille", type=int, default=0, help="taille des noms (par défaut : 2,2 %% de la largeur)")
    a = ap.parse_args(argv)
    try:
        im = Image.open(a.illustration).convert("RGB")
    except OSError as e:
        print("illustration illisible : %s" % e, file=sys.stderr)
        return 2
    im = im.resize((a.largeur, round(im.height * a.largeur / im.width)), Image.LANCZOS)
    im = Image.blend(im, Image.new("RGB", im.size, (255, 255, 255)), a.voile)
    d = ImageDraw.Draw(im)
    f = police(a.taille or max(14, round(a.largeur * 0.022)))
    for z in a.zone:
        nom, pos = z.rsplit("@", 1)
        fx, fy = (float(v) for v in pos.split(","))
        x, y = fx * im.width, fy * im.height
        b = d.textbbox((0, 0), nom, font=f)
        w, h = b[2] - b[0], b[3] - b[1]
        m = round(h * 0.45)
        d.rounded_rectangle((x - w / 2 - m, y - h / 2 - m, x + w / 2 + m, y + h / 2 + m), radius=m,
                            fill=(255, 255, 255), outline=(30, 64, 110), width=2)
        d.text((x - w / 2 - b[0], y - h / 2 - b[1]), nom, font=f, fill=(20, 45, 80))
    im.save(a.sortie, optimize=True)
    print("%s  %d × %d" % (a.sortie, im.width, im.height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
