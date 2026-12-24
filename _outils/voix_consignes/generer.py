#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Produit la voix des consignes (règle d'or n°379) — sur le poste de Pascal, où sont Piper et le modèle SIWIS medium
qu'il a validé à l'oreille, ou dans une session cloud (10/12/2026) : `pip install piper-tts`, puis la redistribution du
même modèle par k2-fsa/sherpa-onnx, publiée sur GitHub (huggingface.co reste fermé aux sessions cloud) :
    curl -L -o siwis.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-fr_FR-siwis-medium.tar.bz2
    tar xjf siwis.tar.bz2 ; PIPER_MODELE=vits-piper-fr_FR-siwis-medium/fr_FR-siwis-medium.onnx python3 …/generer.py <page>
Son empreinte (b015076c…) est dans SHA256_ONNX_ACCEPTES (_outils/animation_scenes/voix.py) ; le modèle n'entre jamais
dans le dépôt.

    python3 _outils/voix_consignes/generer.py --liste           # ce qui manque, sans rien produire (Piper non requis)
    python3 _outils/voix_consignes/generer.py                   # tout le site : relève, produit ce qui manque, pose
    python3 _outils/voix_consignes/generer.py <page.html>…      # ces pages seulement

En une commande : (1) `extraire.py` relève les consignes et tient `voix/consignes.json` ; (2) pour chaque consigne qui
n'a pas encore son fichier, Piper dit le champ « dit » et ffmpeg écrit `voix/<id>.ogg` (Opus mono 32 kb/s) et
`voix/<id>.mp3` (48 kb/s) — même voix, mêmes réglages, même chaîne audio que les animations
(`_outils/animation_scenes/voix.py` : SIWIS medium, vitesse 1,15, silences coupés, -16 LUFS) ; la prise passe à
« à écouter » ; (3) `poser.py` pose les boutons 🔊 des consignes qui ont leur fichier.

UNE SECONDE APRÈS CHAQUE PHRASE (Pascal, 23/12/2026, 17 h 42 : « en une seconde ce serait la référence ») : chaque phrase est
dite à part, puis une seconde de silence, mesurée du dernier son au premier son. Ni après une virgule, ni après le point d'une
abréviation ou d'un nombre (`phrases()`). Les prises d'avant ne changent pas : elles se refont quand leur consigne change.

Puis : écouter (Pascal), passer les prises bonnes à « validée à l'oreille » dans `voix/consignes.json`, commit et PR
(skill `livraison-depot-cycle4`). Une prise produite n'est pas une prise validée.

CE QU'IL FAUT SUR LE POSTE : `pip install piper-tts` ; PIPER_MODELE=<fichier fr_FR-siwis-medium.onnx> (ou PIPER_MODELES=
<dossier>) — le script refuse un modèle d'une autre empreinte ; ffmpeg avec libopus et libmp3lame (variable FFMPEG).

CODES DE SORTIE (n°299) : 0 fait (ou rien à faire) · 1 une prise a échoué · 2 Piper, le modèle ou ffmpeg introuvable,
ou aucune page lue.
"""
import array
import os
import re
import subprocess
import sys
import tempfile
import wave

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(os.path.dirname(ICI), "animation_scenes"))
import commun  # noqa: E402


def a_produire(pages):
    manque = []
    for page in pages:
        fiche = commun.lire_fiche(page).get("pages", {}).get(os.path.basename(page), {})
        for c in fiche.get("consignes", []):
            if not commun.fichiers_audio(page, c["id"]):
                manque.append((page, c))
    return manque


SILENCE = 1.0      # secondes entre deux phrases, du dernier son au premier son
ABREGE = re.compile(r"(?:^|[\s(«'’])(?:fig|act|ex|p|n|cf|env|max|min|etc|M|Mme|Mlle|Dr|vol|art|réf|no|nos)\.$", re.I)


def phrases(texte):
    """Les phrases d'une consigne : on coupe après . ! ? … suivi d'une majuscule, d'un guillemet, d'un chiffre, ou d'un
    numéro d'étape dit en lettres (« deux : », écrit par dire.py)."""
    sortie, debut = [], 0
    for m in re.finditer(r"[.!?…]+[\s\u00a0]*[»)]?[\s\u00a0]+(?=[«(\s\u00a0]*[A-ZÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŒ0-9]|(?:un|deux|trois|quatre|cinq|six|sept|huit|neuf|dix)[\s\u00a0]:)", texte):
        avant = texte[debut:m.end()].strip()
        if ABREGE.search(avant) or (m.group(0)[0] == "." and re.search(r"\d\.$", avant) and texte[m.end():m.end() + 1].isdigit()):
            continue
        sortie.append(avant)
        debut = m.end()
    return [x for x in sortie + [texte[debut:].strip()] if x]


def nu(son, cadence):
    """La phrase sans le silence que Piper laisse avant et après ; 40 ms gardées de chaque côté, pour ne manger aucune consonne."""
    seuil, marge = max(60, max(abs(min(son)), max(son)) // 250), cadence * 40 // 1000
    a = next((i for i, x in enumerate(son) if abs(x) > seuil), 0)
    b = next((i for i in range(len(son) - 1, -1, -1) if abs(son[i]) > seuil), len(son) - 1)
    return son[max(0, a - marge):b + 1 + marge]


def dire(v, texte, w, config):
    """Dit chaque phrase à part et pose une seconde de silence entre deux phrases."""
    for k, ph in enumerate(phrases(texte)):
        morceaux = list(v.synthesize(ph, syn_config=config))
        c = morceaux[0].sample_rate
        if morceaux[0].sample_width != 2 or morceaux[0].sample_channels != 1:
            raise OSError("son inattendu : %d octets, %d voie(s)" % (morceaux[0].sample_width, morceaux[0].sample_channels))
        if k == 0:
            w.setframerate(c)
            w.setsampwidth(2)
            w.setnchannels(1)
        else:
            w.writeframes(b"\0\0" * int(c * (SILENCE - 0.08)))      # les deux marges de 40 ms comptent dans la seconde
        son = array.array("h")
        for m in morceaux:
            son.frombytes(m.audio_int16_bytes)
        w.writeframes(nu(son, c).tobytes())


def main():
    drapeaux = {a for a in sys.argv[1:] if a.startswith("--")}
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    py = sys.executable
    code = subprocess.run([py, os.path.join(ICI, "extraire.py")] + args).returncode
    if code == 2:
        return 2
    pages = [p for p in commun.pages(args) if os.path.isfile(p)]
    manque = a_produire(pages)
    echecs = 0
    print("%d consigne(s) sans voix dans %d page(s)" % (len(manque), len({p for p, _ in manque})))
    if "--liste" in drapeaux:
        for page, c in manque[:40]:
            print("  %s  %s  « %s »" % (c["id"], os.path.relpath(page, commun.RACINE), c["dit"][:70]))
        return 0
    if manque:
        try:
            from piper import PiperVoice, SynthesisConfig
            import voix as anim  # _outils/animation_scenes/voix.py : modèle vérifié, réglages, chaîne audio
        except ImportError as e:
            print("Piper introuvable (%s) : pip install piper-tts — à lancer sur le poste de Pascal." % e, file=sys.stderr)
            return 2
        try:
            modele = anim.modele()
        except SystemExit as e:
            print(e, file=sys.stderr)
            return 2
        v = PiperVoice.load(str(modele))
        config = SynthesisConfig(**anim.REGLAGES)
        ff = os.environ.get("FFMPEG", "ffmpeg")
        fiches = {}
        with tempfile.TemporaryDirectory() as tmp:
            for page, c in manque:
                base = os.path.join(os.path.dirname(page), commun.DOSSIER_VOIX, c["id"])
                wav = os.path.join(tmp, c["id"] + ".wav")
                try:
                    with wave.open(wav, "wb") as w:
                        dire(v, c["dit"], w, config)
                    subprocess.run([ff, "-y", "-loglevel", "error", "-i", wav, "-af", anim.COUPE, "-ac", "1", "-ar",
                                    "48000", "-c:a", "libopus", "-b:a", "32k", "-application", "voip", "-map_metadata",
                                    "-1", base + ".ogg"], check=True)
                    subprocess.run([ff, "-y", "-loglevel", "error", "-i", wav, "-af", anim.COUPE, "-ac", "1", "-ar",
                                    "44100", "-c:a", "libmp3lame", "-b:a", "48k", "-map_metadata", "-1",
                                    "-id3v2_version", "0", "-write_xing", "0", base + ".mp3"], check=True)
                except (OSError, subprocess.CalledProcessError) as e:
                    echecs += 1
                    print("✘ %s (%s) : %s" % (c["id"], os.path.relpath(page, commun.RACINE), e), file=sys.stderr)
                    continue
                f = fiches.setdefault(page, commun.lire_fiche(page))
                for x in f["pages"][os.path.basename(page)]["consignes"]:
                    if x["id"] == c["id"]:
                        x["prise"] = "à écouter"
                print("  ✔ %s  %s" % (c["id"], c["dit"][:60]))
        for page, f in fiches.items():
            commun.ecrire_fiche(page, f)
        if echecs:
            print("%d prise(s) en échec : rien n'est posé pour elles." % echecs, file=sys.stderr)
    code_pose = subprocess.run([py, os.path.join(ICI, "poser.py")] + args).returncode
    print("ATTENTION : une prise produite n'est pas validée ; elle doit être écoutée (voix/consignes.json, « prise »).")
    return 1 if echecs or code_pose else 0


if __name__ == "__main__":
    sys.exit(main())
