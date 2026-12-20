# -*- coding: utf-8 -*-
"""Un film qui parle, à partir d'un film muet et de ses phrases (chantier « animations uniformes », 20/12/2026).

    python3 _outils/film_narre/narrer.py --source <film.mp4> [--rev <commit>] --facteur 3.5 \
        --voix <Audio/prefixe> --debuts 0.4,4.6,11.6,17.9 --textes <animation.json> --sortie <Films/nom_narre> \
        [--tenue 2] [--crf 24] [--crfw 37] [--fixe]

  · le film est ralenti `--facteur` fois avec interpolation de mouvement (24 images/s gardées) ;
  · ses deux dernières images sont remplacées par la dernière image d'ORIGINE, tenue `--tenue` secondes (règle n°176 :
    le film finit sur son affiche ; l'image interpolée s'en écarte) — `--fixe` : un film déjà au bon rythme (Manim),
    seulement mis à 960 × 676, sans ralenti ni tenue ;
  · la phrase n (fichier `<prefixe>n.ogg`) commence à l'instant n de `--debuts` ;
  · écrit `<sortie>.mp4` (H.264 + AAC 64 k), `<sortie>.webm` (VP9 + Opus 48 k) et `<sortie>.fr.vtt` (sous-titres : les
    phrases de `animation.json`, `scenes[].p`), puis affiche la durée, les poids et l'écart de la dernière image.
`--rev` lit la source dans un commit (le rendu d'origine, avant le ralenti ×1,3 de #1348).
Sortie 0 fait · 1 un fichier manque · 2 ffmpeg absent.
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def duree(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True).stdout)


def images(f):
    return int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries",
                               "stream=nb_read_frames", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)


def vtt(textes, debuts, durees):
    h = lambda t: "%02d:%02d:%06.3f" % (t // 3600, (t % 3600) // 60, t % 60)
    return "WEBVTT\nKind: captions\nLanguage: fr\n\n" + "\n".join(
        "%s --> %s\n%s\n" % (h(a), h(a + d), t) for a, d, t in zip(debuts, durees, textes))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source", required=True); p.add_argument("--rev")
    p.add_argument("--facteur", type=float, default=1.0); p.add_argument("--voix", required=True)
    p.add_argument("--debuts", required=True); p.add_argument("--textes", required=True)
    p.add_argument("--sortie", required=True); p.add_argument("--tenue", type=float, default=2.0)
    p.add_argument("--crf", default="24"); p.add_argument("--crfw", default="37"); p.add_argument("--fixe", action="store_true")
    a = p.parse_args()
    if not shutil.which("ffmpeg"):
        print("ffmpeg absent"); return 2
    debuts = [float(x) for x in a.debuts.split(",")]
    voix = [pathlib.Path("%s%d.ogg" % (a.voix, i + 1)) for i in range(len(debuts))]
    textes = [s["p"] for s in json.loads(pathlib.Path(a.textes).read_text(encoding="utf-8"))["scenes"]]
    if any(not v.exists() for v in voix) or len(textes) != len(debuts):
        print("voix ou textes manquants :", [str(v) for v in voix if not v.exists()], len(textes), len(debuts)); return 1
    T = pathlib.Path(tempfile.mkdtemp())
    src = T / "src.mp4"
    if a.rev:
        src.write_bytes(subprocess.run(["git", "show", "%s:%s" % (a.rev, a.source)], capture_output=True, check=True).stdout)
    else:
        shutil.copy(a.source, src)
    sortie = pathlib.Path(a.sortie)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    entrees, filtre = [], []
    if a.fixe:
        entrees = ["-i", str(src)]
        filtre.append("[0:v]scale=960:676:flags=lanczos,format=yuv420p[v]")
        n0 = 1
    else:
        N = images(src)
        ff("-i", str(src), "-vf", "select=eq(n\\,%d)" % (N - 1), "-frames:v", "1", str(T / "fin.png"))
        ff("-i", str(src), "-vf", "setpts=%s*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" % a.facteur,
           "-c:v", "ffv1", str(T / "lent.mkv"))
        M = images(T / "lent.mkv")
        k = int(round(a.tenue * 24)) + 2
        entrees = ["-i", str(T / "lent.mkv"), "-loop", "1", "-framerate", "24", "-t", str(a.tenue + 1), "-i", str(T / "fin.png")]
        filtre += ["[0:v]trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p[x]" % (M - 2),
                   "[1:v]fps=24,trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p[y]" % k, "[x][y]concat=n=2:v=1[v]"]
        n0 = 2
    for i, v in enumerate(voix):
        entrees += ["-i", str(v)]
        ms = int(debuts[i] * 1000)
        filtre.append("[%d:a]adelay=%d|%d[a%d]" % (n0 + i, ms, ms, i))
    filtre.append("".join("[a%d]" % i for i in range(len(voix))) +
                  "amix=inputs=%d:normalize=0:duration=longest,aformat=channel_layouts=mono[au]" % len(voix))
    ff(*entrees, "-filter_complex", ";".join(filtre), "-map", "[v]", "-map", "[au]", "-r", "24" if not a.fixe else "30",
       "-c:v", "libx264", "-preset", "slow", "-crf", a.crf, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ar", "48000",
       "-movflags", "+faststart", *(["-t", "%.3f" % duree(src)] if a.fixe else []), str(sortie.with_suffix(".mp4")))
    ff("-i", str(sortie.with_suffix(".mp4")), "-c:v", "libvpx-vp9", "-crf", a.crfw, "-b:v", "0", "-row-mt", "1", "-deadline", "good",
       "-cpu-used", "4", "-c:a", "libopus", "-b:a", "48k", str(sortie.with_suffix(".webm")))
    durees = [duree(v) for v in voix]
    pathlib.Path(str(sortie) + ".fr.vtt").write_text(vtt(textes, debuts, durees), encoding="utf-8")
    print("%s : %.2f s · mp4 %d Ko · webm %d Ko · voix %s" % (sortie.name, duree(sortie.with_suffix(".mp4")),
          sortie.with_suffix(".mp4").stat().st_size // 1024, sortie.with_suffix(".webm").stat().st_size // 1024,
          ", ".join("%.1f→%.1f" % (d, d + l) for d, l in zip(debuts, durees))))
    shutil.rmtree(T)
    return 0


if __name__ == "__main__":
    sys.exit(main())
