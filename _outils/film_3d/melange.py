# -*- coding: utf-8 -*-
"""De la lumière brute (realiste.py) à l'image du film : pellicule (courbe AgX), halo des lumières vives, léger vignetage, grain, puis le calque des effets.
    python3 melange.py <rendus .hdr> <calque> <sortie> [--expo 1.0] [--garder]
Écrit <sortie>/00012.jpg, prêt pour rendre.mjs --mixer."""
import json, os, pathlib, sys
import numpy as np, cv2
a = sys.argv[1:]; opt = lambda n, d=None: a[a.index("--" + n) + 1] if "--" + n in a else d
A = np.array([[0.856627153315983, 0.0951212405381588, 0.0482516061458583], [0.137318972929847, 0.761241990602591, 0.101439036467562], [0.11189821299995, 0.0767994186031903, 0.811302368396859]], np.float32)
Z = np.array([[1.1271005818144368, -0.11060664309660323, -0.016493938717834573], [-0.1413297634984383, 1.157823702216272, -0.016493938717834257], [-0.14132976349843826, -0.11060664309660294, 1.2519364065950405]], np.float32)
V20 = np.array([[0.6274, 0.3293, 0.0433], [0.0691, 0.9195, 0.0113], [0.0164, 0.0880, 0.8956]], np.float32)
D20 = np.array([[1.6605, -0.5876, -0.0728], [-0.1246, 1.1329, -0.0083], [-0.0182, -0.1006, 1.1187]], np.float32)
AZ, ZZ = (A @ V20), D20


def pellicule(x, sature=1.2, contraste=1.12):
    """AgX, la courbe de cinéma de Blender : les hautes lumières se fondent au lieu de brûler."""
    x = np.maximum(x @ AZ.T, 1e-10); x = np.clip((np.log2(x) + 12.47393) / (4.026069 + 12.47393), 0, 1); x2 = x * x; x4 = x2 * x2
    x = 15.5 * x4 * x2 - 40.14 * x4 * x + 31.96 * x4 - 6.868 * x2 * x + 0.4298 * x2 + 0.1191 * x - 0.00232
    x = np.maximum(x, 0) ** contraste; g = x @ np.array([0.2126, 0.7152, 0.0722], np.float32); x = g[..., None] + sature * (x - g[..., None])
    x = np.maximum(x @ Z.T, 0) ** 2.2 @ ZZ.T; x = np.clip(x, 0, 1); return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(np.maximum(x, 1e-8), 1 / 2.4) - 0.055)


def finir(hdr, calque=None, expo=1.0, n=0, sature=1.2, contraste=1.12, halo=0.5):
    x = hdr[..., ::-1].astype(np.float32) * expo; h, w = x.shape[:2]
    v = np.maximum(x - 1.0, 0); v = np.minimum(v, 12.0)                     # seules les vraies lumières débordent
    if halo and v.max() > 0.05:
        p = cv2.resize(v, (w // 2, h // 2), interpolation=cv2.INTER_AREA); g = sum(k * cv2.GaussianBlur(p, (0, 0), s * h / 676) for s, k in ((2.2, 0.30), (6.5, 0.16), (18, 0.07))); x += halo * cv2.resize(g, (w, h), interpolation=cv2.INTER_LINEAR)
    x = pellicule(x, sature, contraste); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = ((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2); x *= (1 - 0.30 * d)[..., None]
    r = np.random.default_rng(1000 + n); grain = cv2.GaussianBlur(r.standard_normal((h, w)).astype(np.float32), (0, 0), 0.7); x += (0.011 * grain * (1 - 0.6 * x.mean(2)))[..., None]
    if calque is not None: al = calque[..., 3:4].astype(np.float32) / 255; x = x * (1 - al) + al * calque[..., 2::-1].astype(np.float32) / 255
    return (np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)[..., ::-1]


if __name__ == "__main__":
    IN, CAL, OUT = map(pathlib.Path, a[:3]); OUT.mkdir(parents=True, exist_ok=True); P = CAL.parent / "scene.json"; dec = json.loads(P.read_text(encoding="utf-8")).get("decor", {}) if P.exists() else {}
    k = {"expo": float(opt("expo", dec.get("expo", 1.0))), "sature": dec.get("sature", 1.2), "contraste": dec.get("contraste", 1.12), "halo": dec.get("halo", 0.5)}
    for f in sorted(IN.glob("*.hdr")):
        s = OUT / (f.stem + ".jpg")
        if s.exists() and s.stat().st_size > 5000: continue
        im = cv2.imread(str(f), cv2.IMREAD_UNCHANGED)
        if im is None: print("⚠ illisible :", f.name); f.unlink(); continue
        c = CAL / (f.stem + ".png"); cv2.imwrite(str(s), finir(im, cv2.imread(str(c), cv2.IMREAD_UNCHANGED) if c.exists() else None, n=int(f.stem), **k), [cv2.IMWRITE_JPEG_QUALITY, 95])
        if "--garder" not in a: f.unlink()
