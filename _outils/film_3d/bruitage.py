# -*- coding: utf-8 -*-
"""Les bruits d'un film 3D : tous fabriqués ici, par le calcul (aucun son enregistré, aucun droit d'auteur), puis mêlés à la voix.
    python3 bruitage.py <sortie>        lit voix.wav, temps.json, sons.json ; écrit son.wav (stéréo, 44,1 kHz)
`sons.json` vient du film (`construire()` rend `sons: [{ t, nom, d, force, pan, … }]`, t en secondes du film).
La voix passe avant tout : les bruits sont bas, et baissent encore quand elle parle ; rien ne claque fort dans un casque."""
import json, pathlib, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
R = 44100
H = np.random.default_rng(20261223)
db = lambda x: 10 ** (x / 20)
T = lambda d: np.arange(max(1, int(d * R))) / R


def filtre(x, bas=None, haut=None, o=2):
    if bas and haut: s = butter(o, [bas, haut], "bandpass", fs=R, output="sos")
    elif haut: s = butter(o, haut, "lowpass", fs=R, output="sos")
    else: s = butter(o, bas, "highpass", fs=R, output="sos")
    return sosfilt(s, x)


def env(d, a=0.05, r=0.1):
    """monte en a, tient, redescend en r (secondes), sans angle"""
    t = T(d); e = np.minimum(1, t / max(1e-4, a)) * np.minimum(1, (t[-1] - t) / max(1e-4, r) + 1e-9); return 0.5 - 0.5 * np.cos(np.pi * np.clip(e, 0, 1))


def bruit(d): return H.standard_normal(len(T(d))) * 0.33


def lent(d, f=1.5, bas=0.5, haut=1.0):
    """une modulation lente et irrégulière, entre bas et haut"""
    n = len(T(d)); p = max(2, int(d * f) + 3); y = np.interp(np.linspace(0, p - 1, n), np.arange(p), H.random(p)); k = max(3, int(R / f / 3)); y = np.convolve(np.pad(y, k, "edge"), np.hanning(k) / np.hanning(k).sum(), "same")[k:-k]; return bas + (haut - bas) * y


def modes(liste, d=0.25, attaque=0.0006):
    """un petit objet frappé : (fréquence, force, durée) de chaque résonance"""
    t = T(d); x = sum(f_ * np.sin(2 * np.pi * f * t + H.random() * 6) * np.exp(-t / tau) for f, f_, tau in liste); return x * np.minimum(1, t / attaque)


def balaye(d, f0, f1, q=1.2):
    """un souffle dont la hauteur glisse : bruit découpé en bandes, chacune forte quand le glissement passe"""
    t = T(d) / d; b = bruit(d); fs = np.geomspace(120, 9000, 14); f = f0 * (f1 / f0) ** t; return sum(filtre(b, x / 1.25, x * 1.25) * np.exp(-0.5 * (np.log2(f / x) * q) ** 2) for x in fs)


# ── les bruits : chacun rend un signal d'environ 1 en crête ; le niveau est réglé plus bas ──
def souffle(d=0.7, f0=350, f1=2600, **_): x = balaye(d, f0, f1); return x * np.sin(np.pi * T(d) / d) ** 1.6
def clac(**_): x = modes([(1750, 1, .009), (3150, .8, .006), (5200, .5, .004), (190, .9, .022)], 0.16); y = np.concatenate([np.zeros(int(.011 * R)), modes([(2300, .5, .006), (4100, .35, .004)], 0.1)]); n = max(len(x), len(y)); return np.pad(x, (0, n - len(x))) + np.pad(y, (0, n - len(y)))
def verrou(d=0.5, **_): g = filtre(bruit(d), 700, 3200) * env(d, d * .5, .03) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 46 * T(d)))); c = modes([(430, 1, .05), (960, .8, .035), (1720, .6, .02), (2750, .4, .012), (110, .8, .05)], 0.35) * 1.3; return np.concatenate([g * .55, c])
def moteur(d=2, f=105, montee=0.3, descente=0.4, doux=1.0, **_):
    t = T(d); k = np.minimum(1, t / montee) * np.minimum(1, (d - t) / descente); k = np.clip(k, 0, 1) ** .6; ph = 2 * np.pi * np.cumsum(f * (0.45 + 0.55 * k) * (1 + 0.004 * np.sin(2 * np.pi * 5.3 * t))) / R; x = sum(np.sin(n * ph + n) / n ** (1.5 * doux) for n in (1, 2, 3, 4, 6)) * .6 + filtre(bruit(d), 300, 1500) * .3 * (1 + .4 * np.sin(ph)) + .10 * np.sin(11 * ph); return filtre(x, 60, 1500) * k * lent(d, 3, .88, 1)
def pompe(d=2, **_): t = T(d); return moteur(d, 72, .5, .5) * .8 + filtre(bruit(d), 180, 900) * (.5 + .5 * np.sin(2 * np.pi * 9 * t)) * env(d, .5, .5)
def bulles(d, n, f0=420, f1=1300, court=1.0):
    """de petites bulles d'air qui montent : chacune est une note brève dont la hauteur grimpe"""
    x = np.zeros(len(T(d)))
    for _ in range(int(d * n)):
        a = H.random() * max(.01, d - .1); du = (.008 + .05 * H.random() ** 2) * court; u = T(du); f = f0 * (f1 / f0) ** H.random(); b = np.sin(2 * np.pi * (f * u + f * 2.2 * u * u) + H.random() * 6) * np.exp(-u / (du * .28)) * (.12 + .88 * H.random() ** 3); i = int(a * R); b = b[: len(x) - i]; x[i:i + len(b)] += b
    return x
def eau(d=2, **_): return (bulles(d, 420, 380, 3400) * .55 + bulles(d, 26, 260, 700, 2.2) * .8 + filtre(bruit(d), 900, 4200) * lent(d, 9, .3, 1) * .22) * lent(d, 4, .7, 1) * env(d, .35, .5)
def goutte(**_): u = T(.13); return np.sin(2 * np.pi * (720 * u + 5200 * u * u)) * np.exp(-u / .028)
def bip(f=1850, d=0.1, **_): t = T(d); return (np.sin(2 * np.pi * f * t) + .18 * np.sin(4 * np.pi * f * t)) * env(d, .006, .03)
def bon(**_): return np.concatenate([bip(1180, .1), np.zeros(int(.03 * R)), bip(1570, .17)])
def ping(f=2300, d=0.7, **_): t = T(d); return np.sin(2 * np.pi * f * t) * np.exp(-t / .13) * np.minimum(1, t / .004)
def vent(d=5, **_): b = bruit(d); g = lent(d, .55, .2, 1); return (filtre(b, 70, 330) * 1.5 + filtre(filtre(b, 240, 620), 330, 480, 1) * g * 1.6 + filtre(b, 500, 2200) * g ** 2 * .3) * (.35 + .65 * g) * env(d, .9, .9)
def pluie(d=4, **_):
    x = np.zeros(len(T(d))); n = int(d * 900)
    for a, f in zip(H.random(n) * (d - .02), H.random(n)): u = T(.004); c = (H.standard_normal(len(u)) * .6 + np.sin(2 * np.pi * (2500 + 5500 * f) * u)) * np.exp(-u / .0009) * f ** 4; i = int(a * R); x[i:i + len(c)] += c[: len(x) - i]
    return (x + filtre(bruit(d), 1500, 9500) * .16 + bulles(d, 14, 700, 1800) * .25) * env(d, .5, .6)
def imprime(d=2, **_):
    """la tête thermique avance ligne après ligne : de petits « zip » serrés, avec un souffle entre deux paquets de lignes"""
    x = np.zeros(len(T(d))); a = 0.0
    while a < d - .06:
        for q in range(5): u = T(.021); c = (filtre(bruit(.021), 1800, 6500) * 1.6 + .45 * np.sin(2 * np.pi * 1240 * u) + .3 * np.sign(np.sin(2 * np.pi * 620 * u))) * np.sin(np.pi * u / .021) ** .5; i = int((a + q * .024) * R); c = c[: max(0, len(x) - i)]; x[i:i + len(c)] += c
        a += .15
    return x * env(d, .02, .05)
def papier(d=0.6, **_): return filtre(bruit(d), 1700, 8200) * lent(d, 22, 0, 1) ** 2.2 * env(d, .06, .2) * 1.6
def choc(f=150, **_): return modes([(f, 1, .05), (f * 1.9, .5, .03), (f * 3.7, .22, .012), (2100, .1, .004)], .3, .0015)
def tic(**_): return modes([(2600, 1, .003), (4300, .5, .002), (900, .4, .005)], .06)
def roule(d=2, f=6, **_): t = T(d); return (filtre(bruit(d), 60, 420) * 1.5 + filtre(bruit(d), 800, 2600) * .12) * (.72 + .28 * np.sin(2 * np.pi * f * t)) * env(d, .5, .5)
def chaine(d=2, f=13, **_):
    x = np.zeros(len(T(d))); a = 0.0
    while a < d - .05: c = modes([(3300, .8, .003), (5600, .5, .002), (1500, .4, .004)], .03) * (.5 + .5 * H.random()); i = int(a * R); c = c[: len(x) - i]; x[i:i + len(c)] += c; a += (1 + .12 * (H.random() - .5)) / f
    return x * env(d, .2, .3)
def trace(d=2, n=8, **_):
    """un crayon qui trace n traits"""
    t = T(d); u = (t / d * n) % 1; return filtre(bruit(d), 1400, 5200) * np.sin(np.pi * np.clip(u / .82, 0, 1)) ** .7 * lent(d, 40, .4, 1) * env(d, .05, .1)
def frotte(d=3, **_):
    """deux pièces qui frottent : un souffle râpeux au rythme de la roue, qui ralentit, et un léger chant à la fin"""
    t = T(d); v = np.clip(1 - t / d, 0, 1) ** .8; ph = 2 * np.pi * np.cumsum(1.1 * v) / R; r = filtre(bruit(d), 480, 2600) * (.62 + .38 * np.sin(ph)) * (.35 + .65 * v); f = 640 + 120 * v; c = np.sin(2 * np.pi * np.cumsum(f) / R) * np.clip((t / d - .45) / .3, 0, 1) * v * .22; return (r + c * lent(d, 7, .3, 1)) * env(d, .25, .12)
def pas(**_): x = modes([(95, 1, .035), (210, .35, .018)], .16, .002); g = filtre(bruit(.06), 900, 3500) * np.exp(-T(.06) / .012) * .5; x[: len(g)] += g; return x
def allume(d=1.1, **_): t = T(d); return (np.sin(2 * np.pi * 784 * t) + .6 * np.sin(2 * np.pi * 1176 * t) + .3 * np.sin(2 * np.pi * 1568 * t)) * np.exp(-t / .35) * np.minimum(1, t / .06) * .5 + np.pad(tic(), (0, max(0, len(t) - len(tic()))))[: len(t)] * .5
def nuit(d=5, **_):
    t = T(d); x = np.zeros(len(t)); a = .2
    while a < d - .4:
        for q in range(3): u = T(.032); c = np.sin(2 * np.pi * (4150 + 60 * H.random()) * u) * np.sin(np.pi * u / .032); i = int((a + q * .046) * R); c = c[: max(0, len(x) - i)]; x[i:i + len(c)] += c
        a += .62 + .5 * H.random()
    return x * env(d, .8, .8)
def grave(d=3, **_): t = T(d); return (np.sin(2 * np.pi * 55 * t) + .55 * np.sin(2 * np.pi * 82.5 * t + 1) + .25 * np.sin(2 * np.pi * 165 * t) + filtre(bruit(d), 60, 260) * .8) * np.sin(np.pi * t / d) ** .8
def info(d=1.5, f=11, **_):
    g = [1047, 1175, 1319, 1568, 1760, 2093]; x = np.zeros(len(T(d))); a = 0.0
    while a < d - .07: c = bip(g[H.integers(6)], .05) * (.4 + .6 * H.random()); i = int(a * R); c = c[: len(x) - i]; x[i:i + len(c)] += c; a += 1 / f
    return x * env(d, .15, .25)
def energie(d=1.5, **_): t = T(d); return (np.sin(2 * np.pi * 100 * t) + .6 * np.sin(2 * np.pi * 200 * t + .4) + .35 * np.sin(2 * np.pi * 300 * t) + .2 * np.sin(2 * np.pi * 600 * t)) * env(d, .3, .4) * lent(d, 6, .8, 1)
def oiseaux(d=4, **_):
    x = np.zeros(len(T(d))); a = .25
    while a < d - .5:
        f = 3000 + 1500 * H.random(); m = 2 + H.integers(4)
        for q in range(m): du = .05 + .06 * H.random(); u = T(du); c = np.sin(2 * np.pi * f * u + 5 * np.sin(2 * np.pi * (24 + 14 * H.random()) * u) + 2 * np.pi * (H.random() - .35) * 15000 * u * u) * np.sin(np.pi * u / du) ** 1.3 * (.5 + .5 * H.random()); i = int((a + q * .115) * R); c = c[: max(0, len(x) - i)]; x[i:i + len(c)] += c
        a += .8 + 1.1 * H.random()
    return x
def sirene(d=8, f0=150, f1=430, montee=1.2, periode=4.4, creux=0.7, recul=99, reste=0.35, descente=1.8, **_):
    """une sirène à moteur, basse : la hauteur monte avec la vitesse, ondule, puis retombe ; après `recul` secondes, on s'en éloigne (il en reste `reste`)"""
    t = T(d); k = 1 - np.exp(-3.2 * np.clip(t / montee, 0, None)); onde = 1 - (1 - creux) * (.5 - .5 * np.cos(2 * np.pi * np.clip(t - montee, 0, None) / periode)); chute = np.clip((t - (d - descente)) / descente, 0, 1)
    ph = 2 * np.pi * np.cumsum((f0 + (f1 - f0) * k * onde) * (1 - .55 * chute ** 1.3)) / R; x = sum(np.sin(n * ph + n) / n ** 1.4 for n in (1, 2, 3, 4, 5)); loin = np.clip((t - recul) / 1.2, 0, 1); loin = loin * loin * (3 - 2 * loin)
    return filtre(x, 120, 1500) * np.minimum(1, t / (.7 * montee)) ** 1.2 * (1 - chute) ** 1.2 * (1 - (1 - reste) * loin)
# niveau de chaque bruit (dB, crête) quand force = 1 ; la voix culmine vers -2 dB
NIVEAU = dict(souffle=-21, clac=-13, verrou=-14, moteur=-25, pompe=-25, eau=-22, goutte=-20, bip=-22, bon=-21, ping=-21, vent=-22, pluie=-25, imprime=-23, papier=-22, choc=-17, tic=-20, roule=-25, chaine=-27,
              trace=-25, pas=-24, frotte=-21, allume=-22, nuit=-34, grave=-21, info=-30, energie=-27, oiseaux=-33, sirene=-27)
GAIN = 7                                                                                             # tous les bruits, plus ou moins fort (dB)


def principal(out):
    out = pathlib.Path(out); w = wave.open(str(out / "voix.wav")); v = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768; voix = resample_poly(v, R, w.getframerate()); n = len(voix)
    TPS = json.loads((out / "temps.json").read_text(encoding="utf-8")); D0 = TPS.get("accroche", 0); fx = np.zeros((n, 2)); evs = json.loads((out / "sons.json").read_text(encoding="utf-8"))
    if D0: evs = [{"t": 0, "nom": "grave", "d": D0}, {"t": D0 - .42, "nom": "souffle", "d": .75, "force": 1.1}] + evs
    for e in evs:
        o = {k: x for k, x in e.items() if k not in ("t", "nom", "force", "pan")}; x = np.nan_to_num(globals()[e["nom"]](**o)); m = np.abs(x).max()
        if m < 1e-9: continue
        x = x / m * db(NIVEAU[e["nom"]] + GAIN) * e.get("force", 1); p = np.clip(e.get("pan", 0), -1, 1) * .7; i = int(e["t"] * R)
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, n - i)]; fx[i:i + len(x), 0] += x * np.cos((p + 1) * np.pi / 4) * 1.2; fx[i:i + len(x), 1] += x * np.sin((p + 1) * np.pi / 4) * 1.2
    t = T(.55); salle = np.stack([H.standard_normal(len(t)) * np.exp(-t / .11) for _ in (0, 1)], 1); salle /= np.sqrt((salle ** 2).sum(0)); fx = fx + .16 * np.stack([fftconvolve(fx[:, c], salle[:, c])[:n] for c in (0, 1)], 1)       # une petite salle
    e = np.abs(voix); k = int(.06 * R); e = np.convolve(e, np.ones(k) / k, "same"); parle = np.clip(e / .035, 0, 1); a = np.exp(-1 / (.28 * R)); g = np.empty(n); y = 0.0                                                 # la voix passe devant
    for i, p in enumerate(parle.tolist()): y = p if p > y else y * a + p * (1 - a); g[i] = y
    fx *= (1 - .55 * g)[:, None]; fx = np.tanh(fx / .3) * .3; fin = int(.7 * R); fx[-fin:] *= np.linspace(1, 0, fin)[:, None]
    son = voix[:, None] * .95 + fx; son /= max(1, np.abs(son).max() / .93)
    with wave.open(str(out / "son.wav"), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((son * 32767).astype(np.int16).tobytes())
    rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); q = g > .5
    print("bruits : %d · voix %.1f dB · bruits pendant la voix %.1f dB, hors voix %.1f dB (crête %.1f)" % (len(evs), rms(voix[q]), rms(fx[q]), rms(fx[~q]), 20 * np.log10(np.abs(fx).max() + 1e-9)))


if __name__ == "__main__":
    principal(sys.argv[1])
