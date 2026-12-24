# -*- coding: utf-8 -*-
"""Pose sur les films une voix enregistrée d'un seul tenant (deux narrateurs, un son .mp3), choisie par Pascal le 23/12/2026 : Nicolas et Victoria.
    python3 voix_dialogue.py decouper <son.mp3> <tours.json> <dossier des prises>      coupe le son phrase par phrase
    python3 voix_dialogue.py poser <dossier du film> <dossier des prises> <sortie>     écrit voix.wav, temps.json et film.fr.vtt
    python3 voix_dialogue.py caler <dossier du film> <dossier des prises> <sortie>     film neuf : écrit dans film.json les créneaux que demande la vraie voix, puis `poser` ; l'image se fait ensuite, sur ces instants
    python3 voix_dialogue.py doubler <dossier du film> <dossier des prises> <film calculé> <sortie>     la voix sur un film déjà calculé : film.mp4, film.webm (l'image ne change pas)
tours.json : [{"film": "mbot", "i": 0, "voix": "Nicolas", "dit": "le texte de la page", "lu": "le texte donné à la voix"}, …] ; i = -1 : l'accroche.
Les prises gardées au dépôt : `prises/` (les sons reçus de vidIQ et leur texte). L'image ne change pas : chaque phrase se pose dans le créneau que le film lui donne (temps.json déjà écrit), son mot calé sur le geste.
L'instant de chaque mot vient d'un modèle qui écrit ce qu'il entend (CTC, français), comparé au texte ; il coupe aussi les phrases dans les silences.
    pip install sherpa-onnx soundfile · modèle : sherpa-onnx-nemo-fast-conformer-ctc-en-de-es-fr-14288-int8 (CC BY 4.0), dossier dans la variable CTC"""
import difflib, glob, json, os, pathlib, re, subprocess, sys, unicodedata
import numpy as np, soundfile as sf
LENT = 1.09                                                                                       # les deux voix, ralenties un peu : un documentaire ne se presse pas
SILENCE = 1.0                                                                                     # après un point, un « ! », un « ? » au milieu d'une phrase du film : une seconde (repère de Pascal, 23/12/2026), si le créneau le permet
nu = lambda m: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", m.lower().replace("œ", "oe")))
PONCT = re.compile(r"^[\s:;!?.,…«»\"'()–—-]+$")


def mots_ecrits(texte):
    out, tete = [], ""
    for m in texte.split():
        if m == "«": tete = "« "
        elif PONCT.match(m) and out: out[-1] += "\u00a0" + m
        else: out.append(tete + m); tete = ""
    return out


class Aligneur:
    def __init__(self):
        import sherpa_onnx
        D = pathlib.Path(os.environ["CTC"]); self.r = sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=str(next(D.glob("*.onnx"))), tokens=str(D / "tokens.txt"), num_threads=2)

    def lettres(self, x, sr):
        s = self.r.create_stream(); z = np.zeros(int(sr * .3), dtype=np.float32); s.accept_waveform(sr, np.concatenate([z, x.astype(np.float32), z])); self.r.decode_stream(s); L, T = "", []
        for t, u in zip(s.result.tokens, s.result.timestamps):
            for ch in nu(t.replace("▁", "")): L += ch; T.append(u - .3)
        return s.result.text, L, T

    def instants(self, attendu, x, sr):
        """l'instant de chaque lettre du texte attendu (nan si la machine ne l'a pas entendue)"""
        texte, L, T = self.lettres(x, sr); P = np.full(len(attendu), np.nan)
        for b in difflib.SequenceMatcher(None, attendu, L, autojunk=False).get_matching_blocks():
            for k in range(b.size): P[b.a + k] = T[b.b + k]
        return texte, P


def decouper(son, tours, out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True); T = json.loads(pathlib.Path(tours).read_text(encoding="utf-8")); w = out / "_tout.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(son), "-ac", "1", str(w)], check=True); x, sr = sf.read(str(w), dtype="float32"); A = Aligneur()
    att = [nu(t.get("lu", t["dit"])) for t in T]; bornes = np.cumsum([0] + [len(a) for a in att])
    # le son est long : on l'écoute par morceaux coupés dans des silences, puis on recolle les lettres
    e = np.sqrt(np.convolve(x ** 2, np.ones(int(.03 * sr)) / int(.03 * sr), "same") + 1e-12); pas, L, U, a = int(.01 * sr), "", [], 0
    while a < len(x):
        b = min(len(x), a + 22 * sr)
        if b < len(x): z = e[a + 14 * sr:b:pas]; b = a + 14 * sr + int(np.argmin(np.convolve(z, np.ones(20) / 20, "same"))) * pas
        _, l, u = A.lettres(x[a:b], sr); L += l; U += [v + a / sr for v in u]; a = b
    P = np.full(bornes[-1], np.nan)
    for b in difflib.SequenceMatcher(None, "".join(att), L, autojunk=False).get_matching_blocks():
        for k in range(b.size): P[b.a + k] = U[b.b + k]
    deb = [np.nanmin(P[bornes[i]:bornes[i + 1]]) for i in range(len(T))]; fin = [np.nanmax(P[bornes[i]:bornes[i + 1]]) for i in range(len(T))]; coupes = [0.0]
    for i in range(len(T) - 1):                                                                     # la coupe : le point le plus silencieux entre la dernière lettre d'une phrase et la première de la suivante
        i0, i1 = int((fin[i] + .06) * sr), int((deb[i + 1] + .03) * sr); z = np.convolve(e[i0:max(i0 + pas * 3, i1):pas], np.ones(5) / 5, "same"); coupes.append((i0 + int(np.argmin(z)) * pas) / sr)
    coupes.append(len(x) / sr)
    for i, t in enumerate(T):
        y = x[int(coupes[i] * sr):int(coupes[i + 1] * sr)].copy(); q = np.where(np.sqrt(np.convolve(y ** 2, np.ones(int(.01 * sr)) / int(.01 * sr), "same")) > 0.006)[0]; y = y[max(0, q[0] - int(.035 * sr)):min(len(y), q[-1] + int(.09 * sr))]; f = int(.012 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
        ent, R = A.instants(att[i], y, sr); note = float(np.mean(~np.isnan(R))); n = "%s_%02d" % (t["film"], t["i"] + 1); sf.write(str(out / (n + ".wav")), y, sr); (out / (n + ".json")).write_text(json.dumps({**t, "entendu": ent, "note": round(note, 3), "duree": round(len(y) / sr, 3)}, ensure_ascii=False), encoding="utf-8")
        print("%-18s %4.2f s  %.2f  %s" % (n, len(y) / sr, note, ent), flush=True)


def etirer(x, sr, k):
    if abs(k - 1) < .01: return x
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", "rubberband=tempo=%.4f:formant=preserved:transients=smooth:detector=soft:phase=laminar:pitchq=quality" % (1 / k), "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True); return np.frombuffer(p.stdout, dtype=np.float32).copy()


def respirer(x, sr, mots, place):
    """une seconde de silence après chaque fin de phrase, sans dépasser `place` secondes ; les mots qui suivent se décalent d'autant"""
    e = np.sqrt(np.convolve(x ** 2, np.ones(int(.012 * sr)) / int(.012 * sr), "same") + 1e-12); C = []
    for i in range(len(mots) - 1):
        if not re.search(r"[.!?…]$", mots[i][0]): continue
        a, b = int(max(mots[i][1] + .1, mots[i + 1][1] - .55) * sr), int((mots[i + 1][1] + .1) * sr); q = np.convolve(e[a:b], np.ones(int(.02 * sr)) / int(.02 * sr), "same"); c = a + int(np.argmin(q)); g = d = c
        while g > a and e[g] < .014: g -= 1
        while d < b and e[d] < .014: d += 1
        C.append((i, (g + d) // 2, max(0.0, SILENCE - (d - g) / sr)))
    besoin = sum(c[2] for c in C); f = min(1.0, max(0.0, place - len(x) / sr) / besoin) if besoin > 0 else 0; son, x0, dec, m, k = [], 0, 0.0, [list(q) for q in mots], int(.01 * sr)
    for i, c, n in C:
        y = x[x0:c].copy(); y[-k:] *= np.linspace(1, 0, k)
        if x0: y[:k] *= np.linspace(0, 1, k)
        son += [y, np.zeros(int(n * f * sr), dtype=np.float32)]; x0 = c; dec += int(n * f * sr) / sr; m[i][2] = min(m[i][2], c / sr) + dec - int(n * f * sr) / sr
        for j in range(i + 1, len(m)): m[j][1] = mots[j][1] + dec; m[j][2] = mots[j][2] + dec
    y = x[x0:].copy()
    if x0: y[:k] *= np.linspace(0, 1, k)
    return np.concatenate(son + [y]), m


def poser(film, prises, out):
    F, D, OUT = map(pathlib.Path, (film, prises, out)); OUT.mkdir(parents=True, exist_ok=True); S = json.loads((F / "film.json").read_text(encoding="utf-8")); T0 = json.loads((OUT / "temps.json").read_text(encoding="utf-8")); K, D0, V, A = T0.get("tempo", 1.0), T0["accroche"], T0["video"], Aligneur(); nom = F.name
    def prendre(i, place):
        x, sr = sf.read(str(D / ("%s_%02d.wav" % (nom, i + 1))), dtype="float32"); f = json.loads((D / ("%s_%02d.json" % (nom, i + 1))).read_text(encoding="utf-8")); x = x / max(1e-6, float(np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))) * .185; arrets = len(re.findall(r"[.!?…]\s", f["dit"])); k = min(LENT, max(1.0, (place - .62 * arrets) / (len(x) / sr))); x = etirer(x, sr, k)       # la seconde de silence passe avant le ralenti
        lu, ecrits = mots_ecrits(f.get("lu", f["dit"])), mots_ecrits(f["dit"]); lus = [nu(m) for m in lu]; att = "".join(lus); _, P = A.instants(att, x, sr); ok = np.where(~np.isnan(P))[0]; Y = np.interp(np.arange(len(att)), ok, P[ok]) if len(ok) else np.linspace(0, len(x) / sr, len(att)); b = np.cumsum([0] + [len(m) for m in lus]); deb = [float(Y[min(b[j], len(att) - 1)]) for j in range(len(lus))]
        if len(lu) != len(ecrits):                                                                   # un nom écrit autrement pour la voix (« Cyber Paille » pour CyberPi) : on rapproche les deux textes
            m = difflib.SequenceMatcher(None, "".join(nu(q) for q in ecrits), att, autojunk=False); be = np.cumsum([0] + [len(nu(q)) for q in ecrits]); Z = np.full(be[-1], np.nan)
            for bl in m.get_matching_blocks():
                for q in range(bl.size): Z[bl.a + q] = Y[bl.b + q]
            o2 = np.where(~np.isnan(Z))[0]; Z = np.interp(np.arange(len(Z)), o2, Z[o2]); deb = [float(Z[min(be[j], len(Z) - 1)]) for j in range(len(ecrits))]
        deb = [max(0.0, q - .04) for q in deb]; mots = [[m, deb[j], deb[j + 1] if j + 1 < len(deb) else len(x) / sr - .05] for j, m in enumerate(ecrits)]; x, mots = respirer(x, sr, mots, place); return x, sr, mots, k, f
    poses, voix, avant = [], [], -9.0
    if S.get("accroche"): x, sr, mots, k, f = prendre(-1, D0 - .7); d = max(.35, (D0 - len(x) / sr) / 2); poses.append((x, d)); voix.append((S["accroche"]["dit"], d, len(x) / sr, mots, k, 0))
    for i, p in enumerate(S["phrases"]):
        c0, c1 = T0["phrases"][i]["a"] / K, T0["phrases"][i]["b"] / K; suite = T0["phrases"][i + 1]["a"] / K if i + 1 < len(S["phrases"]) else V - D0 - .8; place, d = max(min(suite - SILENCE, c1 + .3), min(suite - .35, c1)) - c0, c0
        for tour in (0, 1):                                                                           # au second tour, la seconde de silence avant la phrase suivante passe avant le ralenti
            x, sr, mots, k, f = prendre(i, place); L = len(x) / sr; d = c0
            if "cale" in p: w, quand = p["cale"]; d = quand / K - next(q[1] for q in mots if nu(w) in nu(q[0])); d = min(max(d, c0 - .5), max(c0, suite - .3 - L))
            if d < avant + .25: d = avant + .25
            if d + L <= suite - SILENCE + .1: break
            place = suite - SILENCE + .1 - d
        if d + L > suite - .1: print("   ⚠ %s, phrase %d : touche la suivante (%.2f s)" % (nom, i, d + L - suite))
        avant = d + L; poses.append((x, D0 + d)); voix.append((p["dit"], D0 + d, L, mots, k, c1 - c0))
    piste = np.zeros(int(V * sr) + 1, dtype=np.float32)
    for x, d in poses: a = int(d * sr); x = x[: len(piste) - a]; piste[a:a + len(x)] += x
    piste *= min(1.0, .885 / max(1e-6, float(np.abs(piste).max()))); sf.write(str(OUT / "voix.wav"), piste, sr, subtype="PCM_16")
    T0["voix"] = [{"dit": t, "a": round(d, 3), "b": round(d + L, 3), "mots": [[m, round(d + a, 2), round(d + b, 2)] for m, a, b in mots]} for t, d, L, mots, k, c in voix]; T0["narrateur"] = f["voix"]; (OUT / "temps.json").write_text(json.dumps(T0, ensure_ascii=False, indent=1), encoding="utf-8")
    h = lambda q: "%02d:%02d:%06.3f" % (q // 3600, q % 3600 // 60, q % 60); (OUT / "film.fr.vtt").write_text("\n".join(["WEBVTT", "Kind: captions", "Language: fr", ""] + sum(([h(v["a"]) + " --> " + h(v["b"]), v["dit"], ""] for v in T0["voix"]), [])), encoding="utf-8")
    print(nom, "·", f["voix"]); [print("   %6.2f → %6.2f  ×%.2f  créneau %.1f s  %s" % (d, d + L, k, c, t)) for t, d, L, mots, k, c in voix]


def caler(film, prises, out):
    """Un film neuf part de la vraie voix : chaque phrase reçoit la place qu'elle demande, une seconde après chaque point. `avant` et `apres` (film.json, en secondes) laissent du temps à l'image ; `fin` : la dernière image."""
    F, OUT = pathlib.Path(film), pathlib.Path(out); OUT.mkdir(parents=True, exist_ok=True); S = json.loads((F / "film.json").read_text(encoding="utf-8")); n = len(S["phrases"])
    if S.get("accroche") or S.get("tempo", 1) != 1 or any("cale" in p for p in S["phrases"]): raise SystemExit("caler : pour un film sans accroche, ni tempo, ni mot calé (l'image se fait sur la voix)")
    ecrire = lambda c, d: (OUT / "temps.json").write_text(json.dumps({"duree": round(d, 3), "tempo": 1, "video": round(d, 3), "accroche": 0, "phrases": [{"a": round(a, 3), "b": round(b, 3)} for a, b in c], "voix": []}), encoding="utf-8")
    ecrire([(1 + 30 * i, 26 + 30 * i) for i in range(n)], 30 * n + 5); poser(film, prises, out); V = json.loads((OUT / "temps.json").read_text(encoding="utf-8"))["voix"]; t, C = 0.0, []
    for i, (p, v) in enumerate(zip(S["phrases"], V)): t += p.get("avant", .9 if i == 0 else 0); L = v["b"] - v["a"]; C.append((t, t + L)); p["creneau"] = [round(t, 3), round(t + L, 3)]; t += L + SILENCE + p.get("apres", 0)
    S["duree"] = round(t - SILENCE + S.get("fin", 3.0), 3); (F / "film.json").write_text(json.dumps(S, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); ecrire(C, S["duree"]); poser(film, prises, out)


def doubler(film, prises, calcule, out):
    """calcule : film.mp4, film.webm, film.jpg, temps.json, sons.json, pastilles.json (ce que rend le calcul). Un bruit de l'accroche calé sur un mot suit la nouvelle voix."""
    C, OUT, S = pathlib.Path(calcule), pathlib.Path(out), json.loads((pathlib.Path(film) / "film.json").read_text(encoding="utf-8")); OUT.mkdir(parents=True, exist_ok=True)
    for f in ("temps.json", "film.jpg", "pastilles.json"): (OUT / f).write_bytes((C / f).read_bytes())
    poser(film, prises, out); T, sons = (json.loads(q.read_text(encoding="utf-8")) for q in (OUT / "temps.json", C / "sons.json"))
    for a, q in zip((S.get("accroche") or {}).get("sons", []), sons):
        if "mot" in a: q["t"] = round(next(m[2] for m in T["voix"][0]["mots"] if nu(a["mot"]) in nu(m[0])) + a.get("t", .04), 3)
    (OUT / "sons.json").write_text(json.dumps(sons, ensure_ascii=False), encoding="utf-8"); subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parent / "bruitage.py"), str(OUT)], check=True)
    for ext, x in (("mp4", ["-c:v", "libx264", "-preset", "slow", "-crf", "28", "-g", "48", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "112k"]), ("webm", ["-c:v", "copy", "-c:a", "libopus", "-b:a", "72k"])):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(C / ("film." + ext)), "-i", str(OUT / "son.wav"), "-map", "0:v", "-map", "1:a", *x, "-shortest", str(OUT / ("film." + ext))], check=True)
    print("✔ %s : %s" % (OUT, ", ".join("%s %.1f Mo" % (e, (OUT / ("film." + e)).stat().st_size / 1e6) for e in ("mp4", "webm"))))


if __name__ == "__main__": {"decouper": decouper, "poser": poser, "caler": caler, "doubler": doubler}[sys.argv[1]](*sys.argv[2:6])
