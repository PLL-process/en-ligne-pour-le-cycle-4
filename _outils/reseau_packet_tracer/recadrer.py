# -*- coding: utf-8 -*-
"""recadrer.py — d'une capture de fenêtre de Packet Tracer à l'image de la page (clé de voûte n°389).

Recadre sur le réseau (la boîte des pixels non blancs de la zone de travail, plus une marge), réduit à 1 100 px de
large au plus, puis enregistre en PNG à 128 couleurs (une capture de Packet Tracer est faite d'aplats : 60 à 70 Ko au
lieu de 350). Rien d'autre n'est modifié : ni trait, ni numéro, ni flèche posés sur l'image — les légendes vont à côté,
dans la page (l'interface reste celle de Cisco, reproduite telle quelle).

Usage :
  python3 _outils/reseau_packet_tracer/recadrer.py capture.png sortie.png [--zone x0,y0,x1,y1] [--boite x0,y0,x1,y1]
      [--marge 40] [--largeur 1100]
  --zone   où chercher le réseau dans la capture (par défaut : toute l'image) ; donner la zone de travail logique
           pour écarter barres d'outils et panneaux ;
  --boite  le cadrage exact, quand plusieurs captures d'une même scène doivent garder le même cadre (le pas 1 et le
           pas 2 du mode Simulation) : la boîte que la première a imprimée.
Sortie : 0 écrit · 2 rien à recadrer (zone toute blanche).
"""
import argparse, os, sys

from PIL import Image
import numpy as np


def boite_reseau(im, zone, seuil=60):
    a = np.asarray(im.convert("RGB")).astype(int)
    x0, y0, x1, y1 = zone
    sous = a[y0:y1, x0:x1]
    ys, xs = np.where(np.abs(sous - 255).sum(axis=2) > seuil)
    if not len(xs):
        return None
    return (x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("capture"); ap.add_argument("sortie")
    ap.add_argument("--zone"); ap.add_argument("--boite")
    ap.add_argument("--marge", type=int, default=40); ap.add_argument("--largeur", type=int, default=1100)
    ap.add_argument("--couleurs", type=int, default=128)
    a = ap.parse_args(argv)
    im = Image.open(a.capture)
    if a.boite:
        b = tuple(int(v) for v in a.boite.split(","))
    else:
        zone = tuple(int(v) for v in a.zone.split(",")) if a.zone else (0, 0, im.width, im.height)
        b = boite_reseau(im, zone)
        if b is None:
            print("rien à recadrer : la zone est toute blanche", file=sys.stderr)
            return 2
        m = a.marge
        b = (max(0, b[0] - m), max(0, b[1] - m), min(im.width, b[2] + m), min(im.height, b[3] + m))
    im = im.crop(b)
    if im.width > a.largeur:
        im = im.resize((a.largeur, round(im.height * a.largeur / im.width)), Image.LANCZOS)
    im = im.convert("RGB").quantize(colors=a.couleurs, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    im.save(a.sortie, optimize=True)
    print("%s  %d × %d  %d Ko  (boîte %s)" % (a.sortie, im.width, im.height, os.path.getsize(a.sortie) // 1024,
                                             ",".join(str(v) for v in b)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
