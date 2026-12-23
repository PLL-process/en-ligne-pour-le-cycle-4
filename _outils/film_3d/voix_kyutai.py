# -*- coding: utf-8 -*-
"""La voix des films, dite par le logiciel de Kyutai (laboratoire parisien) : « tts-1.6b-en_fr », poids CC BY 4.0, code MIT.
Le modèle a appris le français de France ; chaque voix vient d'un lecteur bénévole de livres audio (corpus CML-TTS, CC BY 4.0).
Ce fichier tourne sur une machine de GitHub (.github/workflows/films-realistes.yml, travail « voix »), pas sur le poste de travail.
    python3 voix_kyutai.py rendu/voix.json <sortie>
voix.json, essai de voix    : {"essai": 8, "textes": ["…", "…"], "grave": 125}       les 8 voix d'homme les plus graves lisent les mêmes phrases
voix.json, textes des films : {"voix": "cml-tts/fr/….wav", "prises": 4, "textes": {"mbot_0": "…", …}, "lenteur": [0, 0.6]}
Chaque son est écrit en .flac, avec un .json : l'instant de chaque mot, donné par le modèle lui-même (à 0,08 s près)."""
import json, pathlib, subprocess, sys, time
import numpy as np


def hauteur(x, sr):
    """La hauteur médiane d'une voix (en hertz) : autocorrélation sur des fenêtres de 40 ms, les fenêtres sans voix sont laissées."""
    n, pas, l = int(.04 * sr), int(.02 * sr), []; seuil = 0.25 * np.sqrt(np.mean(x ** 2))
    for i in range(0, len(x) - n, pas):
        w = x[i:i + n] * np.hanning(n)
        if np.sqrt(np.mean(w ** 2)) < seuil * .6: continue
        a = np.correlate(w, w, "full")[n - 1:]; a0, a1 = int(sr / 320), int(sr / 62); k = a0 + int(np.argmax(a[a0:a1]))
        if a[k] > .38 * a[0]: l.append(sr / k)
    return float(np.median(l)) if len(l) > 10 else 0.0


def principal():
    import sphn, torch
    from huggingface_hub import HfApi, hf_hub_download
    from moshi.models.loaders import CheckpointInfo
    from moshi.models.tts import DEFAULT_DSM_TTS_REPO, DEFAULT_DSM_TTS_VOICE_REPO, TTSModel
    C = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True); torch.manual_seed(C.get("graine", 7)); fiche = {"modele": DEFAULT_DSM_TTS_REPO, "voix": {}}
    if "essai" in C:
        noms = sorted(f for f in HfApi().list_repo_files(DEFAULT_DSM_TTS_VOICE_REPO) if f.startswith("cml-tts/fr/") and f.endswith("_enhanced.wav")); l = []
        for f in noms:
            x, sr = sphn.read(hf_hub_download(DEFAULT_DSM_TTS_VOICE_REPO, f)); l.append((hauteur(np.asarray(x[0]), sr), f))
        l = sorted(l); print("hauteur de chaque voix :", [(round(h), f.split("/")[-1]) for h, f in l], flush=True); fiche["hauteurs"] = {f: round(h, 1) for h, f in l}
        voix = [f for h, f in l if 60 < h <= C.get("grave", 125)][: C["essai"]]; taches = [("%s" % v.split("/")[-1].split("_")[0], v, C["textes"], b) for v in voix for b in C.get("lenteur", [0.0])]
    else: taches = [("%s__%d" % (k, i), C["voix"], [t], b) for k, t in C["textes"].items() for i in range(C.get("prises", 4)) for b in [C.get("lenteur", [0.0])[i % len(C.get("lenteur", [0.0]))]]]
    part, sur = (int(q) for q in (sys.argv[3].split("/") if len(sys.argv) > 3 else ("0", "1"))); taches = taches[part::sur]
    m = TTSModel.from_checkpoint_info(CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO), n_q=C.get("nq", 32), temp=C.get("temp", 0.6), cfg_coef=C.get("cfg", 2.0), device="cpu", dtype=torch.float32)
    cfg = None
    if m.valid_cfg_conditionings: cfg = m.cfg_coef; m.cfg_coef = 1.0
    IPS, lot = m.mimi.frame_rate, C.get("lot", 4)
    for lenteur in sorted({t[3] for t in taches}):
        m.padding_bonus = lenteur; T = [t for t in taches if t[3] == lenteur]
        for i in range(0, len(T), lot):
            q, t0 = T[i:i + lot], time.time(); textes = [(' <break time="%.1fs"/> ' % C.get("pause", 0.7)).join(t[2]) for t in q]
            r = m.generate([m.prepare_script([x], padding_between=C.get("articule", 1)) for x in textes], [m.make_condition_attributes([m.get_voice_path(t[1])], cfg) for t in q]); son = []
            with torch.no_grad(), m.mimi.streaming(len(q)):
                for f in r.frames[m.delay_steps:]: son.append(m.mimi.decode(f[:, 1:]))
            son = torch.cat(son, dim=-1).cpu().numpy(); sr = m.mimi.sample_rate
            for j, (nom, v, tx, b) in enumerate(q):
                n = son.shape[-1] if r.end_steps[j] is None else int(sr * (r.end_steps[j] + m.final_padding) / IPS); x = np.clip(son[j, 0, :n], -1, 1); w = OUT / (nom + ("" if len({t[3] for t in taches}) < 2 or "essai" not in C else "_l%d" % round(b * 10)) + ".wav"); sphn.write_wav(str(w), x[None], sr)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), "-c:a", "flac", str(w.with_suffix(".flac"))], check=True); w.unlink(); h = hauteur(x, sr); d = {"voix": v, "lenteur": b, "duree": round(n / sr, 2), "hauteur": round(h, 1), "fini": r.end_steps[j] is not None, "mots": [[mot, round(p / IPS, 2)] for mot, p in r.all_transcripts[j]]}; w.with_suffix(".json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8"); fiche["voix"][w.stem] = {k: d[k] for k in ("voix", "duree", "hauteur", "fini")}
            print("» lot de %d : %.0f s de calcul pour %.0f s de voix" % (len(q), time.time() - t0, son.shape[-1] / sr * len(q)), flush=True)
    (OUT / ("fiche%s.json" % ("" if sur == 1 else "_%d" % part))).write_text(json.dumps(fiche, ensure_ascii=False, indent=1), encoding="utf-8"); print("✔", len(taches), "sons")


if __name__ == "__main__": principal()
