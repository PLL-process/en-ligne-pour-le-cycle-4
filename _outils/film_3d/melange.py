# -*- coding: utf-8 -*-
"""De la lumière brute (realiste.py) à l'image du film : pellicule (courbe AgX), halo des lumières vives, léger vignetage, grain, puis le calque des effets.
    python3 melange.py <rendus .hdr> <calque> <sortie> [--nu] [--expo 1.0] [--garder]
`--nu` : sans texte ni grain (assembler.py les pose ensuite, à la taille finale)."""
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


def developper(hdr, expo=1.0, sature=1.2, contraste=1.12, halo=0.5):
    """La lumière brute devient une image : halo des vraies lumières, courbe de pellicule, coins un peu plus sombres."""
    x = hdr[..., ::-1].astype(np.float32) * expo; h, w = x.shape[:2]
    v = np.minimum(np.maximum(x - 1.0, 0), 12.0)                             # seules les vraies lumières débordent
    if halo and v.max() > 0.05:
        p = cv2.resize(v, (w // 2, h // 2), interpolation=cv2.INTER_AREA); g = sum(k * cv2.GaussianBlur(p, (0, 0), s * h / 676) for s, k in ((2.2, 0.30), (6.5, 0.16), (18, 0.07))); x += halo * cv2.resize(g, (w, h), interpolation=cv2.INTER_LINEAR)
    x = pellicule(x, sature, contraste); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = ((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2); return np.clip(x * (1 - 0.30 * d)[..., None], 0, 1)


def sertir(x, l, d):
    """La loupe : la seconde vue, dans un rond (son bord et son nom sont sur le calque)."""
    h, w = x.shape[:2]; R = max(3.0, d["r"] * w * (0.3 + 0.7 * min(1, d["k"]))); cx, cy = d["x"] * w, d["y"] * h; n = max(2, int(round(2 * R))); l = cv2.resize(l, (n, n), interpolation=cv2.INTER_AREA if n < len(l) else cv2.INTER_CUBIC)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); f = np.zeros_like(x); x0, y0 = int(round(cx - n / 2)), int(round(cy - n / 2)); a0, b0, a1, b1 = max(0, x0), max(0, y0), min(w, x0 + n), min(h, y0 + n); f[b0:b1, a0:a1] = l[b0 - y0:b1 - y0, a0 - x0:a1 - x0]
    m = (np.clip(R - np.hypot(xx + 0.5 - cx, yy + 0.5 - cy), 0, 1) * min(1.0, d["k"] * 1.5))[..., None]; return np.clip(x * (1 - m) + f * m, 0, 1).astype(np.float32)


def habiller(x, calque=None, n=0, grain=0.009):
    """Le grain (très léger, il évite les bandes dans les fonds flous), puis le calque des effets, net, à la taille finale."""
    if calque is not None and calque.shape[:2] != x.shape[:2]: h, w = calque.shape[:2]; x = np.clip(cv2.resize(x, (w, h), interpolation=cv2.INTER_CUBIC), 0, 1); x = np.clip(x + 0.35 * (x - cv2.GaussianBlur(x, (0, 0), 1.1)), 0, 1)
    h, w = x.shape[:2]; r = np.random.default_rng(1000 + n); g = cv2.GaussianBlur(r.standard_normal((h, w)).astype(np.float32), (0, 0), 0.7); x = x + (grain * g * (1 - 0.6 * x.mean(2)))[..., None]
    if calque is not None: al = calque[..., 3:4].astype(np.float32) / 255; x = x * (1 - al) + al * calque[..., 2::-1].astype(np.float32) / 255
    return (np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)[..., ::-1]


REGLAGES = lambda dec: {"expo": float(opt("expo", dec.get("expo", 1.0))), "sature": dec.get("sature", 1.2), "contraste": dec.get("contraste", 1.12), "halo": dec.get("halo", 0.5)}

if __name__ == "__main__":
    IN, CAL, OUT = map(pathlib.Path, a[:3]); OUT.mkdir(parents=True, exist_ok=True); P = CAL.parent / "scene.json"; k = REGLAGES(json.loads(P.read_text(encoding="utf-8")).get("decor", {}) if P.exists() else {})
    for f in sorted(q for q in IN.glob("*.hdr") if not q.stem.endswith("_l")):
        s = OUT / (f.stem + ".jpg")
        if s.exists() and s.stat().st_size > 5000: continue
        im = cv2.imread(str(f), cv2.IMREAD_UNCHANGED)
        if im is None: print("⚠ illisible :", f.name); f.unlink(); continue
        x = developper(im, **k); c = CAL / (f.stem + ".png"); l = IN / (f.stem + "_l.hdr")
        if l.exists(): x = sertir(x, developper(cv2.imread(str(l), cv2.IMREAD_UNCHANGED), **k), json.loads(l.with_suffix(".json").read_text(encoding="utf-8")))
        if "--nu" in a: cv2.imwrite(str(s), (x * 255 + 0.5).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 97, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])      # sans texte ni grain : on pourra changer une étiquette sans tout recalculer
        else: cv2.imwrite(str(s), habiller(x, cv2.imread(str(c), cv2.IMREAD_UNCHANGED) if c.exists() else None, int(f.stem)), [cv2.IMWRITE_JPEG_QUALITY, 95])
        if "--garder" not in a: f.unlink(); l.unlink(missing_ok=True); l.with_suffix(".json").unlink(missing_ok=True)
