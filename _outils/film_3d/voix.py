# -*- coding: utf-8 -*-
"""La voix d'un film 3D : une prise Piper par phrase de film.json, mises bout à bout ; écrit voix.wav, temps.json, le .vtt.
    python3 voix.py <dossier du film> <fr_FR-siwis-medium.onnx> <dossier de sortie>
Le temps du film vient d'ici : chaque phrase a son début et sa fin ; « avant » et « apres » (s) laissent le geste se voir."""
import json, pathlib, sys, wave
import numpy as np
from piper import PiperVoice, SynthesisConfig
F, MODELE, OUT = map(pathlib.Path, sys.argv[1:4]); OUT.mkdir(parents=True, exist_ok=True)
S = json.loads((F / "film.json").read_text(encoding="utf-8")); V = PiperVoice.load(str(MODELE)); R = V.config.sample_rate
t, morceaux, temps, vtt = 0.0, [], [], ["WEBVTT", "Kind: captions", "Language: fr", ""]
def h(x): return "%02d:%02d:%06.3f" % (x // 3600, x % 3600 // 60, x % 60)
def silence(d): morceaux.append(np.zeros(int(d * R), dtype=np.int16))
for i, p in enumerate(S["phrases"]):
    d = p.get("avant", 0.9 if i == 0 else 0.45); silence(d); t += d
    a = np.concatenate([c.audio_int16_array for c in V.synthesize(p["dit"], SynthesisConfig(length_scale=S.get("lenteur", 1.08), noise_scale=0.5, noise_w_scale=0.6))])
    morceaux.append(a); temps.append({"a": round(t, 3), "b": round(t + len(a) / R, 3)}); vtt += [h(t) + " --> " + h(t + len(a) / R), p.get("sous_titre") or p["ecrit"], ""]
    t += len(a) / R; d = p.get("apres", 0.3); silence(d); t += d
silence(S.get("fin", 2.2)); t += S.get("fin", 2.2)
son = np.concatenate(morceaux).astype(np.float32); son *= min(1.0, 29000 / max(1, np.abs(son).max()))
with wave.open(str(OUT / "voix.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(son.astype(np.int16).tobytes())
(OUT / "temps.json").write_text(json.dumps({"duree": round(t, 3), "phrases": temps}, ensure_ascii=False), encoding="utf-8"); (OUT / "film.fr.vtt").write_text("\n".join(vtt), encoding="utf-8"); print("%.1f s" % t, temps)
