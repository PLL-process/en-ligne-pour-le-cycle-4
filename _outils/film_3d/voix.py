# -*- coding: utf-8 -*-
"""La voix d'un film 3D : une prise Piper par phrase de film.json ; écrit voix.wav, temps.json et film.fr.vtt.
    python3 voix.py <dossier du film> <fr_FR-siwis-medium.onnx> <dossier de sortie> [--prises 6 --oreille <dossier whisper>]
    pip install piper-tts onnx sherpa-onnx          (l'oreille : modèle « sherpa-onnx-whisper-small », facultative)

Dans film.json, `dit` s'écrit normalement (c'est aussi le sous-titre) ; `prononciation.json` donne les phonèmes des mots que la voix lit mal.
Piper rend la durée de chaque phonème : chaque MOT a donc son début et sa fin (le texte de la page s'éclaire mot à mot).
Une phrase sans `creneau` se pose à la suite (« avant » et « apres », en secondes, laissent le geste se voir) et le film se cale sur elle.
Une phrase avec `creneau` [a, b] garde la place que le film lui donne ; `cale` ["mot", t] fait tomber ce mot à l'instant t du film.
`tempo` (0,9 par exemple) : le film se joue plus lentement que son horloge ; les créneaux restent écrits dans le temps du film.
`accroche` : la question du début, dite sur un extrait du film au ralenti, avant l'instant 0 du film.
Avec l'oreille, chaque phrase est dite plusieurs fois, réécoutée par une machine qui transcrit, et la prise la mieux comprise est gardée."""
import difflib, json, pathlib, re, sys, unicodedata, wave
import numpy as np
from piper_tts import PiperVoice, SynthesisConfig
ICI = pathlib.Path(__file__).resolve().parent
PRON = {k: v for k, v in json.loads((ICI / "prononciation.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}
RESPIRE = {",": 0.14, ";": 0.2, ":": 0.2, "…": 0.3, ".": 0.3, "!": 0.3, "?": 0.3}                    # un narrateur respire : silence ajouté après le signe, dans la phrase
PONCT = re.compile(r"^[\s:;!?.,…«»\"'()–—-]+$")
SEUL = re.compile(r"^[\s.,!?:;…^$_]$")                                                        # un phonème qui sépare deux mots


def nu(m):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", m.lower()))


def mots_ecrits(texte):
    """« Trop près ! » → ["Trop", "près !"] : la ponctuation isolée reste avec le mot d'avant (« avec celui d'après)."""
    out, tete = [], ""
    for m in texte.split():
        if m == "«": tete = "« "
        elif PONCT.match(m) and out: out[-1] += "\u00a0" + m
        else: out.append(tete + m); tete = ""
    return out


def pour_piper(texte):
    for k, v in PRON.items(): texte = re.sub(r"(?<!\w)%s(?!\w)([,;:.!?]?)" % re.escape(k), lambda m: "[[%s%s]]" % (v, m.group(1)), texte)
    return texte


def son_nu(p):
    return re.sub(r"[\s.,!?:;…^$_ˈˌ\-\u0303ʲ]", "", "".join(p))


def dire(V, texte, conf):
    """(son, mots) : le son d'une phrase et [mot, début, fin] de chacun de ses mots, en secondes."""
    R, sons, groupes, base, du = V.config.sample_rate, [], [], 0, 0                                  # base : où commence ce morceau ; du : la pause à placer, en échantillons
    for c in V.synthesize(pour_piper(texte), conf, include_alignments=True):
        son, ouvert, brut, ajout, coupes = np.asarray(c.audio_float_array, dtype=np.float32), None, 0, 0, []
        for al in c.phoneme_alignments:
            seul = SEUL.match(al.phoneme)
            if du and not seul: coupes.append((min(brut, len(son)), du)); ajout += du; du = 0                 # la pause tombe juste avant le mot suivant
            u = base + brut + ajout
            if al.phoneme in RESPIRE: du = max(du, int(RESPIRE[al.phoneme] * R))
            if seul:
                if ouvert: groupes.append(ouvert); ouvert = None
            else: ouvert = [ouvert[0], u + al.num_samples, ouvert[2] + al.phoneme] if ouvert else [u, u + al.num_samples, al.phoneme]
            brut += al.num_samples
        if ouvert: groupes.append(ouvert)
        x0, f = 0, R * 6 // 1000
        for x, n in coupes + [(len(son), 0)]:                                                          # on coupe là où la voix se tait, avec un fondu de 6 ms
            m = son[x0:x].copy(); k = min(f, len(m))
            if x < len(son) and k: m[-k:] *= np.linspace(1, 0, k, dtype=np.float32)
            if x0 and k: m[:k] *= np.linspace(0, 1, k, dtype=np.float32)
            sons += [m, np.zeros(n, dtype=np.float32)]; x0 = x
        base += len(son) + ajout
    mots = mots_ecrits(texte); att = [son_nu(sum(V.phonemize(pour_piper(m)), [])) or "x" for m in mots]; g = [son_nu(x[2]) for x in groupes]
    # Piper lie parfois deux mots (« parce que ») ou en coupe un : on apparie au plus ressemblant
    n, k, C = len(mots), len(g), {(0, 0): (0.0, None)}
    for i in range(n + 1):
        for j in range(k + 1):
            if (i, j) not in C: continue
            for di, dj in ((1, 1), (2, 1), (3, 1), (1, 2), (1, 3)):
                if i + di > n or j + dj > k: continue
                c = C[(i, j)][0] + (1 - difflib.SequenceMatcher(None, "".join(att[i:i + di]), "".join(g[j:j + dj])).ratio()) + 0.02 * (di + dj - 2)
                if (i + di, j + dj) not in C or c < C[(i + di, j + dj)][0]: C[(i + di, j + dj)] = (c, (i, j))
    if (n, k) not in C: raise SystemExit("mots et sons impossibles à apparier : " + texte)
    pas, x = [], (n, k)
    while x != (0, 0): y = C[x][1]; pas.append((y, x)); x = y
    times = []
    for (i0, j0), (i1, j1) in reversed(pas):
        a, b = groupes[j0][0], groupes[j1 - 1][1]; lg = np.cumsum([0] + [len(att[i]) for i in range(i0, i1)]) / sum(len(att[i]) for i in range(i0, i1))
        times += [[a + (b - a) * lg[q], a + (b - a) * lg[q + 1]] for q in range(i1 - i0)]
    return np.concatenate(sons), [[m, float(a) / R, float(b) / R] for m, (a, b) in zip(mots, times)]


class Oreille:
    def __init__(self, dossier):
        import sherpa_onnx
        D = pathlib.Path(dossier); f = lambda x: str(next(D.glob("*" + x)))
        self.r = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f("encoder.int8.onnx"), decoder=f("decoder.int8.onnx"), tokens=f("tokens.txt"), language="fr", task="transcribe", num_threads=2)

    def entend(self, son, R):
        s = self.r.create_stream(); z = np.zeros(R // 4, dtype=np.float32); s.accept_waveform(R, np.concatenate([z, son.astype(np.float32), z])); self.r.decode_stream(s); return s.result.text.strip()


def meilleure(V, texte, conf, prises, oreille):
    if not oreille or prises < 2: return (*dire(V, texte, conf), None, None)
    essais = []
    for _ in range(prises):
        son, mots = dire(V, texte, conf); e = oreille.entend(son, V.config.sample_rate); essais.append([difflib.SequenceMatcher(None, nu(texte), nu(e)).ratio(), len(son), son, mots, e])
    top = max(x[0] for x in essais); bons = [x for x in essais if x[0] > top - 0.015]; med = np.median([x[1] for x in bons]); x = min(bons, key=lambda x: abs(x[1] - med)); return x[2], x[3], x[0], x[4]


def principal():
    a = sys.argv[1:]; opt = lambda n, d=None: a[a.index("--" + n) + 1] if "--" + n in a else d
    F, MODELE, OUT = map(pathlib.Path, a[:3]); OUT.mkdir(parents=True, exist_ok=True); prises = int(opt("prises", 1)); oreille = Oreille(opt("oreille")) if opt("oreille") else None
    S = json.loads((F / "film.json").read_text(encoding="utf-8")); V = PiperVoice.load(str(MODELE), include_alignments=True); R = V.config.sample_rate
    conf = SynthesisConfig(length_scale=S.get("lenteur", 1.18), noise_scale=0.667, noise_w_scale=0.8); K = S.get("tempo", 1.0)      # réglages des voix validées par Pascal
    poses, creneaux, voix, D0, t, notes = [], [], [], 0.0, 0.0, []                                   # poses : (son, début dans la vidéo)
    acc = S.get("accroche")
    if acc:
        son, mots, note, ent = meilleure(V, acc["dit"], conf, prises, oreille); d = acc.get("avant", 0.55); D0 = round(d + len(son) / R + acc.get("apres", 0.55), 3); notes.append((note, ent))
        poses.append((son, d)); voix.append({"dit": acc["dit"], "a": d, "b": d + len(son) / R, "mots": [[m, x + d, y + d] for m, x, y in mots]})
    fin_avant = -9.0
    for i, p in enumerate(S["phrases"]):
        son, mots, note, ent = meilleure(V, p["dit"], conf, prises, oreille); L = len(son) / R; notes.append((note, ent))
        if "creneau" in p:
            c0, c1 = (x / K for x in p["creneau"]); debut = c0
            if "cale" in p:
                w, quand = p["cale"]; debut = quand / K - next(x for m, x, y in mots if nu(w) in nu(m))
            if debut < fin_avant + 0.2: print("   ⚠ phrase %d : avancée sur la précédente, décalée de %.2f s" % (i, fin_avant + 0.2 - debut)); debut = fin_avant + 0.2
            if debut + L > c1 + 0.45: print("   ⚠ phrase %d : déborde son créneau de %.2f s" % (i, debut + L - c1))
            t = c1 + p.get("apres", 0.3)
        else:
            t += p.get("avant", 0.9 if i == 0 else 0.45); c0 = debut = t; c1 = c0 + L; t = c1 + p.get("apres", 0.3)
        fin_avant = debut + L; creneaux.append({"a": round(c0 * K, 3), "b": round(c1 * K, 3)}); poses.append((son, D0 + debut))
        voix.append({"dit": p["dit"], "a": D0 + debut, "b": D0 + debut + L, "mots": [[m, x + D0 + debut, y + D0 + debut] for m, x, y in mots]})
    duree = S["duree"] / K if "duree" in S else t + S.get("fin", 2.2)                                # ici, tout est en secondes de la vidéo ; `phrases` et `duree` de temps.json sont en temps du film
    piste = np.zeros(int((D0 + duree) * R) + 1, dtype=np.float32)
    for son, d in poses: k = int(d * R); son = son[: len(piste) - k]; piste[k:k + len(son)] += son
    piste *= min(1.0, 0.885 / max(1e-6, float(np.abs(piste).max())))
    with wave.open(str(OUT / "voix.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((piste * 32767).astype(np.int16).tobytes())
    r3 = lambda o: {k: (round(v, 3) if isinstance(v, float) else [[m, round(x, 2), round(y, 2)] for m, x, y in v] if k == "mots" else v) for k, v in o.items()}
    (OUT / "temps.json").write_text(json.dumps({"duree": round(duree * K, 3), "tempo": K, "video": round(D0 + duree, 3), "accroche": D0, "phrases": creneaux, "voix": [r3(v) for v in voix]}, ensure_ascii=False, indent=1), encoding="utf-8")
    h = lambda x: "%02d:%02d:%06.3f" % (x // 3600, x % 3600 // 60, x % 60)
    (OUT / "film.fr.vtt").write_text("\n".join(["WEBVTT", "Kind: captions", "Language: fr", ""] + sum(([h(v["a"]) + " --> " + h(v["b"]), v["dit"], ""] for v in voix), [])), encoding="utf-8")
    print("%s : %.1f s (accroche %.1f s)" % (S["objet"], D0 + duree, D0))
    for v, (note, ent) in zip(voix, notes): print("   %6.2f → %6.2f  %s%s" % (v["a"] - D0, v["b"] - D0, v["dit"], "" if note is None else "\n        entendu (%.2f) : %s" % (note, ent)))


if __name__ == "__main__":
    principal()
