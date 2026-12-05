# -*- coding: utf-8 -*-
"""Engendre la voix d'une animation « par scènes » : une voix de synthèse neuronale hors ligne (Piper), jamais une
voix humaine enregistrée. Même voix, mêmes réglages et même chaîne audio que les deux chaînes du lampadaire
(5e_C4.1/_generation/voix_chaines/generer.py) : SIWIS medium, vitesse 1.15, silences coupés puis marges de 200 et
300 ms, volume normalisé à -16 LUFS, Opus mono 32 kb/s (.ogg) et MP3 mono 48 kb/s de secours.

    python3 _outils/animation_scenes/voix.py <dossier de l'animation>              # écrit Audio/<préfixe>1…N (.ogg, .mp3)
    python3 _outils/animation_scenes/voix.py <dossier> --verifier                  # les textes seulement, rien n'est écrit
    python3 _outils/animation_scenes/voix.py <dossier> --scene 4                   # nouvelle prise de la seule étape 4
    python3 _outils/animation_scenes/voix.py <dossier> --phonemes                  # ce que la voix prononcera, étape par étape

CE QUE LE SCRIPT LIT, dans le dossier de l'animation
  · `animation.json` : les phrases affichées (`scenes[].p`) et le préfixe des fichiers (`voix`, depuis la page) ;
  · `voix.json` : pour chaque étape, « dit » (la phrase affichée, balises ôtées) et, quand la voix a besoin d'un autre
    texte, « envoye » (une adresse lue « 192 point 168 », un nombre sans espace, un mot anglais écrit comme il se dit) ;
    au besoin, « pause » : un silence en millisecondes (de 100 à 1 500) entre deux phrases de « envoye ». Piper enchaîne
    les phrases presque sans souffle : une énumération dite d'un trait paraît trop rapide (étape 8 de 3e_C1.5, Pascal,
    05/12/2026 : « Trop rapide »). On coupe alors l'énumération en phrases dans « envoye », et la pause les sépare ;
    les réglages de la voix ne changent pas.

CE QU'IL REFUSE : un « dit » qui n'est plus la phrase de la fiche, mot pour mot. L'élève entendrait autre chose que
ce qu'il lit : on corrige `voix.json`, puis on refait la prise de cette étape (`--scene N`).

CE QU'IL FAUT SUR LE POSTE (rien de tout cela n'est dans le dépôt)
  · `piper-tts` (1.8.0 ici) ;
  · le modèle SIWIS medium : PIPER_MODELE=<fichier .onnx> (son .onnx.json à côté), ou PIPER_MODELES=<dossier> ;
    provenance et empreintes : `voix.json`, « modele_utilise » — le script refuse un modèle d'une autre empreinte ;
  · ffmpeg avec libopus et libmp3lame (variable FFMPEG, défaut : « ffmpeg »).
Ne jamais copier Piper, espeak-ng ni le modèle dans le dépôt.

AVERTISSEMENT — UNE PRISE PRODUITE N'EST PAS UNE PRISE VALIDÉE. Seule l'écoute de Pascal valide une prise ;
`voix.json` « prises » dit ce qui a été écouté. Piper tire du bruit à chaque prise : ce n'est pas reproductible à
l'octet. Les fichiers de Audio/ sont la référence : ne régénérer qu'une étape dont la phrase change.
"""
import argparse
import hashlib
import html
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import wave

REGLAGES = {"length_scale": 1.15, "noise_scale": 0.667, "noise_w_scale": 0.8}
SHA256_ONNX = "b015076c2bedcff22fbedd5da6ffb49b7d0abb2e3bdc51e1a7906e0000e411ed"
# Deux fichiers du même modèle SIWIS medium (même configuration .onnx.json, sha256 39479916…) sont acceptés (05/12/2026) :
#   · l'original de rhasspy/piper-voices, celui du poste de Pascal, choisi à l'oreille le 21/10/2026 (md5 20e876e8…,
#     celui du catalogue voices.json de piper-voices ; 63 201 294 octets) ;
#   · sa redistribution par k2-fsa/sherpa-onnx (métadonnées ajoutées au fichier), employée par les sessions cloud.
# Avant, seul le second passait : `generer.py`, fait pour le poste de Pascal, y refusait le modèle validé.
SHA256_ONNX_ACCEPTES = {
    SHA256_ONNX: "redistribution k2-fsa/sherpa-onnx (sessions cloud)",
    "641d1ab097da2b81128c076810edb052b385decc8be3381814802a64a73baf99": "original rhasspy/piper-voices (poste de Pascal)",
}
COUPE = ("silenceremove=start_periods=1:start_threshold=-45dB:detection=peak,areverse,"
         "silenceremove=start_periods=1:start_threshold=-45dB:detection=peak,areverse,"
         "adelay=200:all=1,apad=pad_dur=0.3,"
         "loudnorm=I=-16:TP=-1.5:LRA=11")


def propre(texte):
    texte = html.unescape(re.sub(r"<[^>]+>", "", texte)).replace(" ", " ").replace(" ", " ")
    return re.sub(r"\s+", " ", texte).strip()


def lire(dossier):
    dossier = pathlib.Path(dossier).resolve()
    fiche = json.loads((dossier / "animation.json").read_text(encoding="utf-8"))
    voix = json.loads((dossier / "voix.json").read_text(encoding="utf-8"))
    return dossier, fiche, voix


def verifier(fiche, voix):
    """Rend la liste (n, dit, envoyé, pause en ms) ; arrête tout si un « dit » n'est plus la phrase de la fiche."""
    lues = [propre(s["p"]) for s in fiche["scenes"]]
    etapes = voix["etapes"]
    if len(etapes) != len(lues):
        sys.exit("La fiche a %d étapes, voix.json en a %d." % (len(lues), len(etapes)))
    ecarts, sortie = [], []
    for n, (e, lue) in enumerate(zip(etapes, lues), 1):
        if e.get("n") != n:
            sys.exit("voix.json : l'étape de rang %d porte le numéro %r." % (n, e.get("n")))
        if propre(e["dit"]) != lue:
            ecarts.append((n, e["dit"], lue))
        pause = e.get("pause", 0)
        if not isinstance(pause, int) or not (pause == 0 or 100 <= pause <= 1500):
            sys.exit("voix.json, étape %d : « pause » est un entier de 100 à 1 500 (millisecondes), pas %r." % (n, pause))
        sortie.append((n, lue, e.get("envoye", lue), pause))
    for n, dit, lue in ecarts:
        print("Étape %d : voix.json dit « %s », la fiche écrit « %s »." % (n, dit, lue))
    if ecarts:
        sys.exit("Les phrases ne sont pas celles de la fiche : rien n'est généré.")
    print("✅ les %d phrases de voix.json sont celles de la fiche, mot pour mot" % len(lues))
    return sortie


def modele():
    direct = os.environ.get("PIPER_MODELE")
    if direct:
        p = pathlib.Path(direct)
    else:
        dossier = pathlib.Path(os.environ.get("PIPER_MODELES", pathlib.Path.home() / "figures-iso-essais" / "voix-velo-cargo" / "modeles"))
        p = next((dossier / n for n in ("fr_FR-siwis-medium.onnx", "fr-siwis-medium.onnx") if (dossier / n).exists()), None)
    if not p or not p.exists():
        sys.exit("Modèle SIWIS medium introuvable : PIPER_MODELE=<fichier .onnx> ou PIPER_MODELES=<dossier> (voir l'en-tête).")
    empreinte = hashlib.sha256(p.read_bytes()).hexdigest()
    if empreinte not in SHA256_ONNX_ACCEPTES:
        sys.exit("Ce modèle n'est pas le SIWIS medium des autres animations (sha256 %s)." % empreinte)
    return p


def main():
    parser = argparse.ArgumentParser(description="Voix d'une animation par scènes : vérifier les textes ou produire une prise à écouter.")
    parser.add_argument("dossier")
    parser.add_argument("--verifier", action="store_true")
    parser.add_argument("--phonemes", action="store_true")
    parser.add_argument("--scene", type=int, help="Ne régénérer que cette étape.")
    args = parser.parse_args()
    dossier, fiche, voix = lire(args.dossier)
    etapes = verifier(fiche, voix)
    if args.verifier:
        return
    try:
        from piper import PiperVoice, SynthesisConfig
    except ImportError:
        sys.exit("Piper est introuvable : pip install piper-tts.")
    v = PiperVoice.load(str(modele()))
    if args.phonemes:
        for n, _dit, envoye, _pause in etapes:
            if args.scene is None or n == args.scene:
                print("%2d  %s\n    %s" % (n, envoye, " | ".join("".join(s) for s in v.phonemize(envoye))))
        return
    if not fiche.get("voix"):
        sys.exit("La fiche n'a pas de « voix » (le préfixe des fichiers, depuis la page : « Audio/… »).")
    base = (dossier / fiche["page"]).resolve().parent / fiche["voix"]
    base.parent.mkdir(exist_ok=True)
    print("ATTENTION : une prise produite n'est pas validée ; elle doit être écoutée (voix.json « prises »).")
    config = SynthesisConfig(**REGLAGES)
    ff = os.environ.get("FFMPEG", "ffmpeg")
    with tempfile.TemporaryDirectory() as tmp:
        for n, _dit, envoye, pause in etapes:
            if args.scene is not None and n != args.scene:
                continue
            wav = pathlib.Path(tmp) / ("s%d.wav" % n)
            with wave.open(str(wav), "wb") as w:
                if not pause:
                    v.synthesize_wav(envoye, w, syn_config=config)
                else:                                   # une phrase, un silence, la phrase suivante
                    for k, morceau in enumerate(v.synthesize(envoye, syn_config=config)):
                        if k == 0:
                            w.setframerate(morceau.sample_rate)
                            w.setsampwidth(morceau.sample_width)
                            w.setnchannels(morceau.sample_channels)
                        else:
                            w.writeframes(b"\0" * (morceau.sample_rate * pause // 1000
                                                     * morceau.sample_width * morceau.sample_channels))
                        w.writeframes(morceau.audio_int16_bytes)
            cible = str(base) + str(n)
            subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(wav), "-af", COUPE, "-ac", "1", "-ar", "48000",
                            "-c:a", "libopus", "-b:a", "32k", "-application", "voip", "-map_metadata", "-1",
                            cible + ".ogg"], check=True)
            subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(wav), "-af", COUPE, "-ac", "1", "-ar", "44100",
                            "-c:a", "libmp3lame", "-b:a", "48k", "-map_metadata", "-1", "-id3v2_version", "0",
                            "-write_xing", "0", cible + ".mp3"], check=True)
            print("étape %2d : %5.1f Ko (.ogg) · %5.1f Ko (.mp3)" % (
                n, os.path.getsize(cible + ".ogg") / 1024, os.path.getsize(cible + ".mp3") / 1024))
    print("✅ écrit dans %s" % base.parent)


if __name__ == "__main__":
    main()
