# -*- coding: utf-8 -*-
"""Trouve les pastilles numérotées (disques blancs) sur l'affiche d'un film — clé de voûte n°392.

    python3 _outils/film_reperes/detecter.py <affiche.jpg>…            # [x, y] de chaque pastille trouvée
    python3 _outils/film_reperes/detecter.py <affiche.jpg> --planche P  # + une planche des pastilles, à lire à l'œil

Les numéros ne sont pas lus par la machine : on regarde la planche et on écrit [numéro, x, y] dans `reperes.json`.
Une pastille = un disque presque blanc (les trois composantes > 235), chiffres compris, de 40 à 90 px de large,
presque rond. Ce qui y ressemble sans en être une (un pied de poteau clair) se voit sur la planche : on ne le reporte pas.
"""
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage


def pastilles(chemin, seuil=235, mini=40, maxi=90):
    a = np.asarray(Image.open(chemin).convert("RGB")).astype(int)
    blanc = (a[:, :, 0] > seuil) & (a[:, :, 1] > seuil) & (a[:, :, 2] > seuil)
    lab, n = ndimage.label(ndimage.binary_fill_holes(blanc))
    out = []
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(xs) < 300:
            continue
        h, w = ys.max() - ys.min() + 1, xs.max() - xs.min() + 1
        if mini <= w <= maxi and 0.8 < w / h < 1.25 and len(xs) > 0.6 * w * h * 0.785:
            out.append((int(xs.mean()), int(ys.mean())))
    return out


def pastilles_film3d(chemin):
    """Les pastilles d'un film « Comment ça marche ? » (`_outils/film_3d/`) : le même disque blanc, plus petit (29 px sur 960)."""
    return pastilles(chemin, mini=22, maxi=39)


def pastilles_o3d(chemin):
    """Les pastilles d'une affiche d'objet 3D (vue `_ressources-communes/objet3d/`) : disques #e4eaf5, de 16 à 100 px.
    Une pastille estompée (pièce cachée, opacité 0,35) n'est pas vue : `reperes.json` la marque dans « estompes »."""
    a = np.asarray(Image.open(chemin).convert("RGB")).astype(int)
    clair = np.abs(a - np.array([228, 234, 245])).sum(2) < 40
    lab, n = ndimage.label(ndimage.binary_fill_holes(clair))
    out = []
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(xs) < 150:
            continue
        h, w = ys.max() - ys.min() + 1, xs.max() - xs.min() + 1
        if 16 <= w <= 100 and 0.8 < w / h < 1.25 and len(xs) > 0.6 * w * h * 0.785:
            out.append((int(xs.mean()), int(ys.mean())))
    return out


def disque(chemin, x, y, ecart=12):
    """Vrai si (x, y) tombe, à `ecart` px près, au centre d'une pastille : un disque clair, qui porte son chiffre, fermé par un anneau
    sombre. Se lit sur place (24/12/2026) : un trait blanc qui part de la pastille, ou une porte blanche derrière elle, la cachait à la
    recherche par taches ; dix-neuf repères justes étaient refusés."""
    a = np.asarray(Image.open(chemin).convert("RGB")).astype(int)
    H, W = a.shape[:2]
    clair, sombre = a.min(2) > 200, a.sum(2) < 300
    angles = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    cos, sin = np.cos(angles), np.sin(angles)

    def part(masque, cx, cy, r):
        xs, ys = np.rint(cx + r * cos).astype(int), np.rint(cy + r * sin).astype(int)
        dedans = (xs >= 0) & (xs < W) & (ys >= 0) & (ys < H)
        return masque[ys[dedans], xs[dedans]].mean() if dedans.sum() > 40 else 0.0

    for dx in range(-ecart, ecart + 1, 2):
        for dy in range(-ecart, ecart + 1, 2):
            if dx * dx + dy * dy > ecart * ecart:
                continue
            for r in range(9, 52):
                if part(clair, x + dx, y + dy, 0.86 * r) >= 0.9 and max(part(sombre, x + dx, y + dy, r + k) for k in (1, 2, 3)) >= 0.75:
                    return True
    return False


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    planche = argv[argv.index("--planche") + 1] if "--planche" in argv else None
    fichiers = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--planche")]
    tuiles = []
    for f in fichiers:
        p = pastilles(f)
        print("%s : %d pastille(s) %s" % (f, len(p), p))
        im = Image.open(f).convert("RGB")
        for j, (x, y) in enumerate(p):
            t = Image.new("RGB", (72, 90), (40, 40, 40))
            t.paste(im.crop((x - 36, y - 36, x + 36, y + 36)), (0, 18))
            ImageDraw.Draw(t).text((3, 3), "%d (%d,%d)" % (j, x, y), fill=(255, 255, 0))
            tuiles.append(t)
    if planche and tuiles:
        L = 10
        s = Image.new("RGB", (L * 74, ((len(tuiles) + L - 1) // L) * 92))
        for i, t in enumerate(tuiles):
            s.paste(t, ((i % L) * 74, (i // L) * 92))
        s.save(planche)
        print("planche :", planche)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
