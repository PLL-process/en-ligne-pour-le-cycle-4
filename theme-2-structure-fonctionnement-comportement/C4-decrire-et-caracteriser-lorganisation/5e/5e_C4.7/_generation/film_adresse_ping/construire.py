# -*- coding: utf-8 -*-
"""Film narré « donner une adresse IP, puis faire un ping » (5e_C4.7) : vraies captures de Packet Tracer 8.2 déjà dans Images/,
cadre jaune posé par-dessus (n°380), rien n'est redessiné (n°389). Voix : Piper, SIWIS medium.
    python3 construire.py <dossier de la séquence 5e_C4.7> <fr_FR-siwis-medium.onnx> <dossier de sortie>"""
import pathlib, subprocess as sp, sys, tempfile, wave
from PIL import Image, ImageDraw, ImageFont
from piper import PiperVoice, SynthesisConfig
LOT, MODELE, OUT = map(pathlib.Path, sys.argv[1:4]); I = LOT / "Images"
W, H = 1280, 720
FOND, PANNEAU, JAUNE, TEXTE, TITRE = "#050f24", "#0d2347", "#ffd66b", "#e4eaf5", "#81aaff"
P = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
PLAN, ONG, IPC, PING = "reseau_salle_techno_packet_tracer.png", "pt_onglets_appareil_packet_tracer.png", "pt_ip_configuration_pc0_packet_tracer.png", "pt_ping_pc1_cable_packet_tracer.png"
pg = "[[ˈpiŋɡ]]"
# image, zone montrée (en %), cadres (en % de l'image entière), étiquette, texte écrit, texte dit
SC = [
 (PLAN, (0, 0, 100, 100), [(18, 30.5, 10, 12.5)], "Étape 1 · Choisir l'appareil", "Clique une fois sur PC0. Sa fenêtre s'ouvre.",
  "Clique une fois sur l'ordinateur P C zéro. Sa fenêtre s'ouvre."),
 (ONG, (0, 0, 100, 100), [(34, 12, 16.5, 66)], "Étape 2 · Ouvrir le réglage", "Onglet Desktop (le bureau), puis icône IP Configuration.",
  "Clique sur l'onglet [[ˈdɛsktɔp]]. C'est le bureau de l'appareil. Puis ouvre I P Configuration."),
 (IPC, (0, 0, 100, 100), [(63.5, 36, 11, 12), (64.5, 48.5, 19, 12.5)], "Étape 3 · Donner l'adresse", "Coche Static. Puis tape l'adresse : 192.168.10.10",
  "Coche Statique : l'adresse ne changera pas toute seule. Puis tape l'adresse de ton tableau, avec des points."),
 (IPC, (0, 0, 100, 100), [(64.5, 61.5, 19, 12.5)], "Étape 4 · Le masque", "Clique dans la case du dessous : le masque s'écrit tout seul. Ferme avec la croix.",
  "Clique dans la case du dessous. Le masque s'écrit tout seul. Ferme la fenêtre avec la croix, puis règle l'autre ordinateur."),
 (PING, (0, 0, 100, 46), [(0.3, 4.5, 35, 8.5)], "Étape 5 · Faire un ping", "Desktop, puis Command Prompt. Tape : ping 192.168.10.20, puis Entrée.",
  "Retourne sur [[ˈdɛsktɔp]], et ouvre [[kɔˈmɑ̃nd ˈpʁɔmpt]]. Tape "+pg+", un espace, puis l'adresse de l'autre ordinateur. Appuie sur Entrée."),
 (PING, (0, 0, 100, 100), [(0.3, 31.5, 79, 29.5), (3, 72, 82, 7.5)], "Étape 6 · Lire la réponse", "Quatre lignes Reply, 0 perdu : les deux ordinateurs se parlent.",
  "Quatre lignes [[ʁiˈplaj]] : l'autre ordinateur a répondu quatre fois. Aucun message perdu. Les deux se parlent."),
 (IPC, (0, 0, 100, 100), [(64.5, 48.5, 19, 12.5)], "Si ça bloque", "« Request timed out » : relis les deux adresses. Le début doit être le même.",
  "Pas de réponse ? Relis les deux adresses. Le début doit être le même sur les deux ordinateurs."),
]
def ecrire(d, t, b, k):
    f = ImageFont.truetype(P % "", k); L, c = [], ""
    for m in t.split():
        e = (c + " " + m).strip()
        if d.textlength(e, font=f) <= b[2] - b[0]: c = e
        else: L.append(c); c = m
    L.append(c); y = b[1] + ((b[3] - b[1]) - k * 1.3 * len(L)) / 2
    for l in L: d.text(((b[0] + b[2] - d.textlength(l, font=f)) / 2, y), l, fill=TEXTE, font=f); y += k * 1.3
def planche(s, cadres):
    im0 = Image.open(I / s[0]).convert("RGB"); w, h = im0.size; z = s[1]; ox, oy = w * z[0] / 100, h * z[1] / 100
    cap = im0.crop((int(ox), int(oy), int(ox + w * z[2] / 100), int(oy + h * z[3] / 100)))
    k = min((W - 80) / cap.width, 482 / cap.height, 2.6); cw, ch = int(cap.width * k), int(cap.height * k); cap = cap.resize((cw, ch), Image.LANCZOS)
    im = Image.new("RGB", (W, H), FOND); d = ImageDraw.Draw(im); X, Y = (W - cw) // 2, 78 + (482 - ch) // 2
    d.rounded_rectangle((X - 8, Y - 8, X + cw + 8, Y + ch + 8), 12, fill=PANNEAU); im.paste(cap, (X, Y))
    if cadres:
        for a, b, c, e in s[2]: d.rounded_rectangle((X + (w * a / 100 - ox) * k - 4, Y + (h * b / 100 - oy) * k - 4, X + (w * (a + c) / 100 - ox) * k + 4, Y + (h * (b + e) / 100 - oy) * k + 4), 8, outline=JAUNE, width=6)
    g = ImageFont.truetype(P % "-Bold", 30); d.rounded_rectangle((40, 18, 64 + d.textlength(s[3], font=g), 64), 22, fill=PANNEAU, outline=TITRE, width=2); d.text((52, 23), s[3], fill=TITRE, font=g)
    d.rounded_rectangle((40, 578, W - 40, 704), 14, fill=PANNEAU); ecrire(d, s[4], (64, 584, W - 64, 698), 30); return im
R = lambda *a: sp.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *map(str, a)], check=True)
T = lambda x: "%02d:%02d:%06.3f" % (x // 3600, x % 3600 // 60, x % 60)
OUT.mkdir(parents=True, exist_ok=True); v = PiperVoice.load(str(MODELE)); syn = SynthesisConfig(length_scale=1.13, noise_scale=.55, noise_w_scale=.65)
import re
with tempfile.TemporaryDirectory() as D:
    D = pathlib.Path(D); t = 0.; morceaux = []; vtt = ["WEBVTT", ""]
    for i, s in enumerate(SC):
        pcm = []
        for seg in re.split(r"(?<=[.?!]) ", s[5]):
            with wave.open(str(D / "p.wav"), "wb") as f: v.synthesize_wav(seg, f, syn_config=syn)
            with wave.open(str(D / "p.wav"), "rb") as f: taux = f.getframerate(); pcm.append(f.readframes(f.getnframes()))
        with wave.open(str(D / "r.wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(taux); f.writeframes(bytes(round(taux * .35) * 2).join(pcm))
        R("-i", D / "r.wav", "-af", "highpass=f=65,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,adelay=350", "-ac", 1, D / ("a%d.wav" % i))
        with wave.open(str(D / ("a%d.wav" % i))) as f: L = f.getnframes() / f.getframerate()
        dur = round((L + 1.1) * 24) / 24
        planche(s, False).save(D / "n.png"); planche(s, True).save(D / "c.png"); planche(s, True).save(OUT / ("vue_%d.png" % (i + 1)))
        R("-loop", 1, "-t", 0.7, "-i", D / "n.png", "-loop", 1, "-t", dur - 0.7, "-i", D / "c.png", "-i", D / ("a%d.wav" % i), "-filter_complex",
          "[0:v]fps=24,format=yuv420p[a0];[1:v]fps=24,format=yuv420p[a1];[a0][a1]concat=n=2:v=1[v];[2:a]apad,atrim=0:%.3f[a]" % dur, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", 20, "-c:a", "pcm_s16le", D / ("m%d.mkv" % i))
        morceaux.append("file '%s'" % (D / ("m%d.mkv" % i))); vtt += ["%s --> %s" % (T(t + .3), T(t + L + .1)), s[4], ""]; t += dur
    (D / "l.txt").write_text("\n".join(morceaux)); n = OUT / "adresse_ip_puis_ping"
    R("-f", "concat", "-safe", 0, "-i", D / "l.txt", "-c:v", "libx264", "-crf", 28, "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "64k", "-ac", 1, "%s.mp4" % n)
    pathlib.Path("%s.fr.vtt" % n).write_text("\n".join(vtt), encoding="utf-8"); print("%.1f s" % t)
