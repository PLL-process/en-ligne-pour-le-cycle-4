"""Voix Piper des exercices « À toi de décider » du thème 1 (règle n°379 ; Pascal, 21/12/2026 : « Oui pour les prochains
également » — toute voix est une voix Piper, la synthèse du navigateur n'est qu'un secours).

Chaque exercice a deux lectures, celles que son bouton « Écouter » faisait avec la voix du navigateur :
  1. le document 1 et la première question ;
  2. les documents 1 et 2 et la deuxième question.
Les fichiers vont dans le dossier `voix/` de la page : `<id>.ogg` et `<id>.mp3`, `<id>` = « t » + 10 caractères du SHA-1
du texte lu (un texte qui change change de fichier). Le « dit » passe par `_outils/voix_consignes/dire.py`.

Prises du 21/12/2026 (74 fichiers) : écoutées et validées par Pascal le 21/12/2026 à 6 h 23 (« validées »). Une prise
neuve (un cas changé ou ajouté) est à faire écouter.

    python3 voix.py            # produit les fichiers qui manquent, puis rappelle poser.py
    python3 voix.py --liste    # n'écrit rien : les textes et leurs identifiants
"""
import hashlib, json, os, subprocess, sys, tempfile, wave  # Bibliothèque standard, puis Piper au besoin.
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent.parent
sys.path.insert(0, str(RACINE / "_outils" / "voix_consignes"))
sys.path.insert(0, str(RACINE / "_outils" / "animation_scenes"))
import dire  # noqa: E402


def textes(cas):
    """Les deux lectures d'un exercice, dans les mots affichés."""
    un = "Document 1. %s %s" % (cas["depart"], cas["question"])
    deux = "Document 1. %s Document 2, ce qui change. %s %s" % (cas["depart"], cas["changement"], cas["suite"])
    return un, deux


def ident(texte):
    return "t" + hashlib.sha1(" ".join(texte.split()).encode("utf-8")).hexdigest()[:10]


def lectures():
    cas = json.loads((ICI / "cas.json").read_text(encoding="utf-8"))
    for nom, c in cas.items():
        dossier = (ICI.parent / nom).parent / "voix"
        for t in textes(c):
            yield dossier, ident(t), t


def main(argv):
    toutes = list(lectures())
    manque = [(d, i, t) for d, i, t in toutes if not (d / (i + ".ogg")).exists()]
    print("%d lecture(s), %d sans fichier" % (len(toutes), len(manque)))
    if "--liste" in argv:
        for d, i, t in toutes:
            print(i, "·", dire.dire(t)[:110])
        return 0
    if manque:
        from piper import PiperVoice, SynthesisConfig
        import voix as anim  # réglages et modèle vérifiés des films et des consignes
        v = PiperVoice.load(str(anim.modele()))
        config = SynthesisConfig(**anim.REGLAGES)
        with tempfile.TemporaryDirectory() as tmp:
            for d, i, t in manque:
                d.mkdir(exist_ok=True)
                wav = os.path.join(tmp, i + ".wav")
                with wave.open(wav, "wb") as w:
                    v.synthesize_wav(dire.dire(t), w, syn_config=config)
                for ext, opts in (("ogg", ["-ar", "48000", "-c:a", "libopus", "-b:a", "32k", "-application", "voip"]),
                                  ("mp3", ["-ar", "44100", "-c:a", "libmp3lame", "-b:a", "48k", "-id3v2_version", "0",
                                           "-write_xing", "0"])):
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", anim.COUPE, "-ac", "1",
                                    *opts, "-map_metadata", "-1", str(d / (i + "." + ext))], check=True)
                print("  ✔", i, dire.dire(t)[:70])
    return subprocess.run([sys.executable, str(ICI / "poser.py")]).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
