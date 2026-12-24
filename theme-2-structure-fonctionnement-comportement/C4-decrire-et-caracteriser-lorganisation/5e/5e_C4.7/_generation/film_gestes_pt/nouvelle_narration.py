#!/usr/bin/env python3
"""Narration française du film des quatre gestes ; captures originales conservées.
Usage : python narration.py <modèle SIWIS .onnx> <dossier construire.py> <dossier export>.
"""
from pathlib import Path
import importlib.util
import subprocess as sp
import sys
import tempfile
import wave
from array import array
from piper import PiperVoice, SynthesisConfig
SCRIPT = [
    ("Ouvre Packet Tracer. Choisis File → New (Fichier → Nouveau).",
     "Ouvre [[ˈpakɛt ˈtʁejsœʁ]]. Dans le menu Fichier, choisis Nouveau."),
    ("Dès le début, choisis File → Save As… (Enregistrer sous).",
     "Dès le début, choisis Enregistrer sous. Tu retrouveras ton travail plus facilement."),
    ("Suis le modèle donné en classe, puis clique sur Enregistrer.",
     "Pour le nom du fichier, suis le modèle donné en classe. Puis clique sur Enregistrer."),
    ("À chaque étape importante, sauvegarde avec Ctrl + S.",
     "Sauvegarde régulièrement. Maintiens la touche Contrôle et appuie sur la lettre S."),
    ("Rends ton fichier .pkt (« point P, K, T »).",
     "Quand tu as fini, rends ton fichier. Son nom se termine par : point, pé, ka, té."),
]
def run(*a, **k):
    return sp.run(a,check=True,**k)
def stamp(x):
    ms=round(x*1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}.{ms%1000:03}"
# Référence validée par Pascal le 23/12 : une seconde au point, pas aux virgules.
def joindre_phrases(pcm, taux, cible=1.0, seuil=368):
    """Complète les silences naturels en bord de phrase sans couper/accélérer la voix.
    Les données PCM mono 16 bits restent intactes ; 368 ≈ -39 dBFS.
    Une pause déjà suffisante est conservée.
    """
    def bords(data):
        valeurs = array("h")
        valeurs.frombytes(data)
        if sys.byteorder != "little":
            valeurs.byteswap()
        debut = next((i for i, v in enumerate(valeurs) if abs(v) >= seuil), len(valeurs))
        fin = next((i for i, v in enumerate(reversed(valeurs)) if abs(v) >= seuil), len(valeurs))
        if debut == len(valeurs):
            raise ValueError("Phrase sans signal audible")
        return debut, fin
    if not pcm:
        return b""
    sortie = bytearray(pcm[0])
    for precedent, suivant in zip(pcm, pcm[1:]):
        _, fin = bords(precedent)
        debut, _ = bords(suivant)
        manque = max(0, round(taux*cible)-fin-debut)
        sortie.extend(bytes(manque*2))
        sortie.extend(suivant)
    return bytes(sortie)

def main(model,sourcedir,out):
    out.mkdir(parents=True,exist_ok=True)
    spec=importlib.util.spec_from_file_location('original',sourcedir/'construire.py')
    original=importlib.util.module_from_spec(spec);spec.loader.exec_module(original)
    voice=PiperVoice.load(model)
    phonemes=''.join(voice.phonemize(SCRIPT[0][1])[0])
    assert 'tʁejsœʁ' in phonemes and 'tʁas' not in phonemes, phonemes
    print("Phonèmes du nom :",phonemes)
    for symbol in 'tʁejsœ':
        assert symbol in voice.config.phoneme_id_map,symbol
    syn=SynthesisConfig(length_scale=1.13,noise_scale=.55,noise_w_scale=.65)
    with tempfile.TemporaryDirectory() as d:
        tmp=Path(d); total=0.; pistes=[]; audio_pcm=[]; vtt=["WEBVTT","Kind: captions","Language: fr",""]
        for i,(cap,dit) in enumerate(SCRIPT):
            pict=tmp/f"{i}.png"
            original.planche(i,cap).save(pict)
            raw=tmp/f"a{i}.wav"; net=tmp/f"n{i}.wav"
            segments = dit.split(". ")
            pcm = []
            for segment in segments:
                morceau_audio=tmp/'phrase.wav'
                with wave.open(str(morceau_audio),'wb') as f:
                    voice.synthesize_wav(segment.rstrip('.')+'.',f,syn_config=syn)
                with wave.open(str(morceau_audio),'rb') as f:
                    taux = f.getframerate()
                    assert f.getnchannels()==1 and f.getsampwidth()==2
                    pcm.append(f.readframes(f.getnframes()))
            with wave.open(str(raw),'wb') as f:
                f.setnchannels(1); f.setsampwidth(2); f.setframerate(taux)
                f.writeframes(joindre_phrases(pcm, taux))
            run('ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(raw),'-af',
                'silenceremove=start_periods=1:start_duration=0.02:start_threshold=-52dB,areverse,silenceremove=start_periods=1:start_duration=0.02:start_threshold=-52dB,areverse,highpass=f=65,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000',
                '-ac','1',str(net))
            with wave.open(str(net),'rb') as f: parole=f.getnframes()/f.getframerate()
            assert 2<parole<14,parole
            length=round((.20+parole+[1.35,1.45,1.95,1.45,1.75][i])*24)/24
            morceau=tmp/f"s{i}.mp4";pistes.append(morceau)
            with wave.open(str(net),'rb') as voix:
                assert voix.getframerate()==48000 and voix.getsampwidth()==2 and voix.getnchannels()==1
                echantillons=voix.readframes(voix.getnframes())
            debut=bytes(9600*2)  # 200 ms devant
            trame=debut+echantillons
            taille=round(length*48000)*2
            assert len(trame)<taille
            audio_pcm.append(trame+bytes(taille-len(trame)))
            run('ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-i',str(pict),
                '-frames:v',str(round(length*24)),'-r','24','-an','-threads','2','-c:v','libx264','-preset','veryfast','-crf','27',
                '-pix_fmt','yuv420p',str(morceau))
            # Verbatim de la narration intelligible en sous-titres ;
            # les libellés anglais exacts restent imprimés sur l'image.
            vrai=dit.replace('[[ˈpakɛt ˈtʁejsœʁ]]','Packet Tracer').replace('point, pé, ka, té','.pkt')
            vtt += [f'{stamp(total+.16)} --> {stamp(total+.2+parole+.12)}',vrai,'']
            print(i+1,round(parole,2),round(length,2),vrai)
            total+=length
        liste=tmp/'liste.txt';liste.write_text(''.join(f"file '{p}'\n" for p in pistes))
        mix=tmp/'piste.wav'
        with wave.open(str(mix),'wb') as sortie:
            sortie.setparams((1,2,48000,0,'NONE','not compressed')); sortie.writeframes(b''.join(audio_pcm))
        dest=out/'gestes_packet_tracer.mp4'
        run('ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(liste),'-i',str(mix),
            '-c:v','copy','-c:a','aac','-b:a','80k','-movflags','+faststart',str(dest))
        run('ffmpeg','-hide_banner','-loglevel','error','-y','-i', str(dest),'-threads','2','-c:v','libvpx-vp9','-crf','42','-b:v','0','-row-mt','1','-cpu-used','4','-c:a','libopus','-b:a','48k',str(out/'gestes_packet_tracer.webm'))
        (out/'gestes_packet_tracer.fr.vtt').write_text('\n'.join(vtt),encoding='utf-8')
        print('Durée cible',round(total,1),'secondes')
if __name__=='__main__':main(*(Path(x).resolve() for x in sys.argv[1:]))
