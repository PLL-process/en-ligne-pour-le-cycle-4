#!/usr/bin/env python3
"""Retouche réversible du film des quatre gestes de Packet Tracer, sans refaire la diction.
Partir du MP4 et du VTT publiés au commit edcf385e, identifiés par leurs SHA Git.
Usage : python ponctuer.py <MP4 original> <VTT original> <dossier sortie>.
Les cinq intervalles sont les fins de phrases identifiées dans les cinq sous-titres ;
les virgules et l'extension .pkt ne sont pas modifiées. L'image se fige au même instant.
"""
from pathlib import Path
import math,sys,subprocess as sp,tempfile,wave,re,hashlib,json
RATE,FPS=48000,24
FIN_PHRASES=[(1.512917,2.071729),(8.176833,8.699458),(15.279146,15.815937),(21.102,21.752417),(28.032729,28.757417)]
TARGET=1.0
MP4_SHA="44624dc5211aed770808639ec0ca4be14bda8df4"
VTT_SHA="bedc79022e0cfc34c8ff3fb3821882f91febc014"
def run(*a):sp.run(a,check=True)
def blob(p):
 b=p.read_bytes()
 return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def stamp(x):
 ms=round(x*1000)
 return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}.{ms%1000:03}'
def seconds(s):
 h,m,sec=s.split(':');return int(h)*3600+int(m)*60+float(sec)
def main(video,vtt,out):
 out.mkdir(parents=True,exist_ok=True)
 assert blob(video)==MP4_SHA and blob(vtt)==VTT_SHA,'La source doit être la version initiale exacte approuvée.'
 original_frames=804
 # L'arrêt se fait au milieu du silence, à une limite de trame vidéo.
 pauses=[(round((a+b)/2*FPS),math.ceil((TARGET-(b-a))*FPS)) for a,b in FIN_PHRASES]
 assert all(a<k/FPS<b and n>0 for (a,b),(k,n) in zip(FIN_PHRASES,pauses))
 with tempfile.TemporaryDirectory() as d:
  tmp=Path(d); raw=tmp/'origine.wav';wav=tmp/'pauses.wav'
  run('ffmpeg','-v','error','-y','-i',str(video),'-vn','-ac','1','-ar',str(RATE),'-c:a','pcm_s16le',str(raw))
  with wave.open(str(raw),'rb') as f:
   assert f.getframerate()==RATE and f.getsampwidth()==2 and f.getnchannels()==1
   original=f.readframes(original_frames*RATE//FPS)
  assert len(original)==original_frames*RATE//FPS*2
  edited=bytearray();last=0;offset=0;insertions=[]
  for k,n in pauses:
   pos=k*RATE//FPS; add=n*RATE//FPS
   edited.extend(original[2*last:2*pos]);edited.extend(bytes(add*2))
   insertions.append((pos+offset,add));last=pos;offset+=add
  edited.extend(original[2*last:])
  back=bytearray(edited)
  for pos,add in reversed(insertions): del back[2*pos:2*(pos+add)]
  assert back==original,'Conserver exactement le signal décodé avant encodage.'
  with wave.open(str(wav),'wb') as f:
   f.setparams((1,2,RATE,0,'NONE','not compressed'));f.writeframes(edited)
  expr=[];start=0;names=[]
  expr.append('[0:v]split='+str(len(pauses)+1)+''.join(f'[s{i}]' for i in range(len(pauses)+1)))
  for i,(k,n) in enumerate(pauses+[(original_frames,0)]):
   name=f'v{i}';names.append(f'[{name}]')
   expr.append(f'[s{i}]trim=start_frame={start}:end_frame={k},setpts=PTS-STARTPTS'+(f',tpad=stop_mode=clone:stop={n}' if n else '')+f',setpts=N/({FPS}*TB)[{name}]')
   start=k
  expr.append(''.join(names)+f'concat=n={len(names)}:v=1:a=0,setpts=N/({FPS}*TB)[v]')
  mp4=out/'gestes_packet_tracer.mp4'
  run('ffmpeg','-v','error','-y','-i',str(video),'-i',str(wav),'-filter_complex_threads','1','-filter_complex',';'.join(expr),'-map','[v]','-map','1:a','-r',str(FPS),'-fps_mode','cfr','-c:v','libx264','-preset','veryfast','-crf','22','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','80k','-movflags','+faststart',str(mp4))
  run('ffmpeg','-v','error','-y','-i',str(mp4),'-threads','2','-c:v','libvpx-vp9','-crf','37','-b:v','0','-row-mt','1','-deadline','good','-cpu-used','4','-c:a','libopus','-b:a','48k',str(out/'gestes_packet_tracer.webm'))
 def shifted(t):return t+sum(n/FPS for k,n in pauses if k/FPS<t)
 text=re.sub(r'\d\d:\d\d:\d\d\.\d{3}',lambda m: stamp(shifted(seconds(m.group()))),vtt.read_text())
 (out/'gestes_packet_tracer.fr.vtt').write_text(text)
 print(json.dumps({'freeze_frames':pauses,'duration':(original_frames+sum(n for _,n in pauses))/FPS,'PCM_original_intact':True}))
if __name__=='__main__':main(*(Path(x).resolve() for x in sys.argv[1:]))
