# -*- coding: utf-8 -*-
"""Fabrique les petites textures d'usure (taches, grain, brossé, cannelures), sans raccord visible : python3 textures_maison.py <dossier>
Tirées de bruits calculés : rien n'est copié. Elles rendent les matières crédibles à peu de frais (une image se lit dix fois plus vite qu'un bruit calculé à chaque rayon)."""
import pathlib, sys
import numpy as np, cv2
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)


def nuage(n, bas, haut, pente, g, etire=1.0):
    """Un bruit périodique : du hasard filtré entre deux tailles de détail."""
    r = np.random.default_rng(g); f = np.fft.fft2(r.standard_normal((n, n))); y, x = np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n, indexing="ij"); k = np.hypot(x, y * etire); k[0, 0] = 1e9
    m = np.where((k >= bas) & (k <= haut), k ** -pente, 0.0); z = np.real(np.fft.ifft2(f * m)); z -= z.mean(); return z / z.std()


sauver = lambda nom, z, a=0.18: cv2.imwrite(str(OUT / nom), (np.clip(0.5 + a * z, 0, 1) * 255).astype(np.uint8))
sauver("usure.png", nuage(1024, 2, 200, 1.35, 1))                          # grandes taches : doigts, poussière
sauver("grain.png", nuage(512, 40, 250, 0.4, 2))                            # grain d'un plastique moulé
sauver("sable.png", nuage(512, 90, 256, 0.0, 3))                            # aluminium sablé puis coloré
sauver("brosse.png", nuage(1024, 4, 500, 0.6, 4, etire=0.02) * 0.9)         # métal brossé
z = nuage(1024, 2, 60, 1.2, 5) * 0.25; r = np.random.default_rng(6); im = (np.clip(0.5 + 0.18 * z, 0, 1) * 255).astype(np.uint8)
for i in range(260):                                                         # fines rayures d'usage
    x, y, a, L = r.random(4) * [1024, 1024, 6.28, 90]; v = int(130 + r.random() * 120); p, q = (int(x), int(y)), (int(x + np.cos(a) * L), int(y + np.sin(a) * L)); [cv2.line(im, (p[0] + dx, p[1] + dy), (q[0] + dx, q[1] + dy), v, 1, cv2.LINE_AA) for dx in (-1024, 0, 1024) for dy in (-1024, 0, 1024)]
cv2.imwrite(str(OUT / "rayures.png"), im)
print("✔", sorted(f.name for f in OUT.glob("*.png")))
