# -*- coding: utf-8 -*-
"""Les images nues, le calque et la voix deviennent le film.
    python3 assembler.py <dossier du film rendu> <images nues>
Le dossier contient pont/calque, temps.json, sons.json, voix.wav. Écrit film.mp4, film.webm, film.jpg (dernière image), planche.jpg (douze images, pour juger d'un coup d'œil)."""
import json, pathlib, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from melange import habiller
D, NU = map(pathlib.Path, sys.argv[1:3]); S = json.loads((D / "pont/scene.json").read_text(encoding="utf-8")); IPS, N, W, H = S["ips"], S["n"], S["w"], S["h"]
ff = lambda *x, **k: subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, x)], check=True, **k)
manque = [i for i in range(N) if not (NU / ("%05d.jpg" % i)).exists()]
if manque: raise SystemExit("✘ il manque %d images : %s…" % (len(manque), manque[:12]))
# une image isolée, bien plus floue que ses deux voisines, et différente des deux : le flou de bougé a traversé une coupe. On montre la suivante à sa place, sous son propre calque.
petit = [cv2.resize(cv2.imread(str(NU / ("%05d.jpg" % i)), cv2.IMREAD_GRAYSCALE), (300, 211)) for i in range(N)]; net = [cv2.Laplacian(q, cv2.CV_64F).var() for q in petit]; loin = lambda i, j: np.abs(petit[i].astype(int) - petit[j]).mean()
remplace = {i: i + 1 for i in range(1, N - 1) if net[i] < 0.45 * min(net[i - 1], net[i + 1]) and loin(i, i - 1) > 12 and loin(i, i + 1) > 12}
if remplace: print("» coupe(s) nettoyée(s) :", ", ".join("%.2f s" % (i / IPS) for i in remplace))
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H), "-r", str(IPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "10", "-pix_fmt", "yuv420p", str(D / "maitre.mkv")], stdin=subprocess.PIPE)
mosaique, garde = [], {round((j + 0.5) * N / 12) for j in range(12)}
for i in range(N):
    x = cv2.imread(str(NU / ("%05d.jpg" % remplace.get(i, i)))).astype(np.float32)[..., ::-1] / 255; c = cv2.imread(str(D / "pont/calque" / ("%05d.png" % i)), cv2.IMREAD_UNCHANGED); im = habiller(x, c, i); p.stdin.write(im.tobytes())
    if i in garde: mosaique.append(cv2.resize(im, (640, 640 * H // W), interpolation=cv2.INTER_AREA))
p.stdin.close(); assert p.wait() == 0
cv2.imwrite(str(D / "film.jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 92]); cv2.imwrite(str(D / "planche.jpg"), np.vstack([np.hstack(mosaique[j:j + 3]) for j in range(0, 12, 3)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parent / "bruitage.py"), str(D)], check=True)
E = ["-i", D / "maitre.mkv", "-i", D / "son.wav", "-map", "0:v", "-map", "1:a", "-shortest"]
ff(*E, "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-g", 2 * IPS, "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "96k", D / "film.mp4")
ff(*E, "-c:v", "libvpx-vp9", "-crf", "35", "-b:v", "0", "-g", 2 * IPS, "-row-mt", "1", "-cpu-used", "3", "-pix_fmt", "yuv420p", "-c:a", "libopus", "-b:a", "56k", D / "film.webm")
print("✔ %d images · %s" % (N, " · ".join("%s %.1f Mo" % (f, (D / f).stat().st_size / 1e6) for f in ("film.mp4", "film.webm"))))
