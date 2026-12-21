# -*- coding: utf-8 -*-
"""Film narré « les quatre gestes de Packet Tracer » (5e_C4.7, repris par 4e_C4.7 et 3e_C4.8).

Suite de l'audit du Thème 2 (20/12/2026) : Pascal, 14 h 14 — « Fais-le avec une autre voix que la mienne ».
Les images sont de VRAIES captures de Packet Tracer 8.2.0 (poste de Pascal, 20/12/2026, dossier captures/) :
clé de voûte n°389. Rien n'est redessiné ; on encadre en jaune ce que l'élève doit regarder (n°380), et le chemin
du dossier de Pascal est retiré de la barre de titre (scène 5) : seul le nom du fichier reste.
La voix : Piper SIWIS medium, écrite par `_outils/animation_scenes/voix.py` dans ../../Audio/gestes_pt_N (.ogg).

    python3 construire.py --modele <fr_FR-siwis-medium.onnx>  # rend la narration et les deux formats publiés
"""
import json, pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

ICI = pathlib.Path(__file__).resolve().parent
LOT = ICI.parent.parent
CAP = ICI / "captures"
SORTIE = LOT / "Films"
W, H = 1280, 720
FOND, PANNEAU, JAUNE, TEXTE, TITRE = "#050f24", "#0d2347", "#ffd66b", "#e4eaf5", "#81aaff"
POLICE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
POLICE_G = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MARGE = 0.7  # secondes de silence après chaque phrase

def titre_sans_chemin():
    """Barre de titre : « Cisco Packet Tracer - …\\5E-RESEAU-PRENOM-NOM.pkt » (le chemin du poste est ôté)."""
    im = Image.open(CAP / "4_titre_zoom.jpg").convert("RGB").crop((0, 0, 633, 21))
    g, d = im.crop((0, 0, 134, im.height)), im.crop((363, 0, im.width, im.height))
    f = ImageFont.truetype(POLICE, 14)
    insert = Image.new("RGB", (18, im.height), im.getpixel((300, 3)))
    ImageDraw.Draw(insert).text((2, 2), "…", fill="#222222", font=f)
    out = Image.new("RGB", (g.width + insert.width + d.width, im.height), "white")
    out.paste(g, (0, 0)); out.paste(insert, (g.width, 0)); out.paste(d, (g.width + insert.width, 0))
    return out

# Chaque scène : l'image, puis les rectangles à encadrer (coordonnées DE CETTE IMAGE), et l'étiquette du geste.
SCENES = [
    (lambda: Image.open(CAP / "2_menu.jpg").crop((0, 0, 560, 315)), [(0, 17, 25, 33), (24, 34, 218, 51)], "Geste 1 · Ouvrir"),
    (lambda: Image.open(CAP / "2_menu_zoom.jpg"), [(0, 18, 28, 42), (28, 154, 288, 177)], "Geste 2 · Nommer"),
    (lambda: Image.open(CAP / "3_nom_zoom.jpg"), [(194, 13, 1078, 50), (790, 174, 926, 212)], "Geste 2 · Nommer"),
    (lambda: Image.open(CAP / "2_menu_zoom.jpg"), [(28, 132, 288, 155)], "Geste 3 · Enregistrer souvent"),
    (titre_sans_chemin, [(297, 1, 320, 20)], "Geste 4 · Rendre le fichier .pkt"),
]

def ecrire(draw, texte, boite, taille):
    x0, y0, x1, y1 = boite
    f = ImageFont.truetype(POLICE, taille)
    mots, lignes, cour = texte.split(), [], ""
    for m in mots:
        essai = (cour + " " + m).strip()
        if draw.textlength(essai, font=f) <= x1 - x0: cour = essai
        else: lignes.append(cour); cour = m
    lignes.append(cour)
    h = taille * 1.3
    y = y0 + ((y1 - y0) - h * len(lignes)) / 2
    for l in lignes:
        draw.text(((x0 + x1 - draw.textlength(l, font=f)) / 2, y), l, fill=TEXTE, font=f); y += h

def planche(i, phrase):
    fab, cadres, etiquette = SCENES[i]
    cap = fab().convert("RGB")
    zone = (40, 78, W - 40, 560)
    k = min((zone[2] - zone[0]) / cap.width, (zone[3] - zone[1]) / cap.height)
    cw, ch = int(cap.width * k), int(cap.height * k)
    cap = cap.resize((cw, ch), Image.LANCZOS)
    im = Image.new("RGB", (W, H), FOND)
    d = ImageDraw.Draw(im)
    ox, oy = (W - cw) // 2, zone[1] + ((zone[3] - zone[1]) - ch) // 2
    d.rounded_rectangle((ox - 8, oy - 8, ox + cw + 8, oy + ch + 8), 12, fill=PANNEAU)
    im.paste(cap, (ox, oy))
    for (a, b, c, e) in cadres:
        d.rounded_rectangle((ox + a * k - 4, oy + b * k - 4, ox + c * k + 4, oy + e * k + 4), 8, outline=JAUNE, width=5)
    fg = ImageFont.truetype(POLICE_G, 30)
    d.rounded_rectangle((40, 18, 60 + d.textlength(etiquette, font=fg), 64), 22, fill=PANNEAU, outline=TITRE, width=2)
    d.text((50, 23), etiquette, fill=TITRE, font=fg)
    d.rounded_rectangle((40, 578, W - 40, 704), 14, fill=PANNEAU)
    ecrire(d, phrase, (64, 584, W - 64, 698), 28)
    return im

def duree(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True, check=True).stdout)

def vtt_t(s):
    return "%02d:%02d:%06.3f" % (s // 3600, s % 3600 // 60, s % 60)

def main():
    fiche = json.load(open(ICI / "animation.json"))
    phrases = [s["p"] for s in fiche["scenes"]]
    SORTIE.mkdir(exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    morceaux, t, vtt = [], 0.0, ["WEBVTT", ""]
    for i, p in enumerate(phrases):
        img = tmp / ("s%d.png" % i); planche(i, p).save(img)
        if i == 0: planche(i, p).convert("RGB").save(SORTIE / "gestes_packet_tracer.jpg", quality=86)
        voix = LOT / ("Audio/gestes_pt_%d.ogg" % (i + 1))
        dv = duree(voix); ds = dv + MARGE
        out = tmp / ("s%d.mp4" % i)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", str(img), "-i", str(voix),
                        "-filter_complex",
                        "[0:v]fps=24,format=yuv420p[v];"   # image fixe : l'œil reste sur le cadre jaune, et le film reste léger
                        "[1:a]apad,atrim=0:%.3f,aresample=48000[a]" % ds,
                        "-map", "[v]", "-map", "[a]", "-t", "%.3f" % ds, "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", str(out)], check=True)
        morceaux.append(out)
        vtt += ["%s --> %s" % (vtt_t(t + 0.1), vtt_t(t + dv)), p, ""]
        t += ds
    liste = tmp / "l.txt"; liste.write_text("".join("file '%s'\n" % m for m in morceaux))
    brut = tmp / "brut.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(liste), "-c", "copy", str(brut)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(brut), "-c:v", "libx264", "-preset", "veryfast", "-crf", "30",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "48k", "-ac", "1",
                    str(SORTIE / "gestes_packet_tracer.mp4")], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(brut), "-c:v", "libvpx-vp9", "-crf", "42", "-b:v", "0",
                    "-row-mt", "1", "-deadline", "good", "-cpu-used", "4", "-c:a", "libopus", "-b:a", "32k", "-ac", "1",
                    str(SORTIE / "gestes_packet_tracer.webm")], check=True)
    (SORTIE / "gestes_packet_tracer.fr.vtt").write_text("\n".join(vtt) + "\n", encoding="utf-8")
    print("✅ %.1f s · %s" % (t, ", ".join("%s %d Ko" % (f.suffix, f.stat().st_size // 1024)
                                       for f in sorted(SORTIE.glob("gestes_packet_tracer.*")))))

if __name__ == "__main__":
    import argparse
    from nouvelle_narration import main as rendre_nouvelle_narration
    arguments = argparse.ArgumentParser(description="Assembler la narration française du film des quatre gestes.")
    arguments.add_argument("--modele", type=pathlib.Path, required=True, help="fichier ONNX Piper fr_FR-siwis-medium")
    rendre_nouvelle_narration(arguments.parse_args().modele.resolve(), ICI, SORTIE)
