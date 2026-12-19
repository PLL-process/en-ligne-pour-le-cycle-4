"""Generate public and local variants without changing shared source files."""
import argparse, base64, json, mimetypes, re
from pathlib import Path
NAME='sequence_5e_C4.1-C4.8_lampadaire_intelligent.html'
OFF='5e_C4.1-C4.8_Lampadaire_Intelligent_ULTRA_PREMIUM_OFFLINE.html'
THEME='theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/'
ROOT_URL='https://pll-process.github.io/en-ligne-pour-le-cycle-4/'
def once(s, before, after):
    if s.count(before)!=1: raise ValueError(before)
    return s.replace(before,after,1)
def uri(p, mime=None):
    if not p.is_file(): raise FileNotFoundError(p)
    return 'data:'+(mime or mimetypes.guess_type(p.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(p.read_bytes()).decode()
def script(s):
    return '<script>'+re.sub(r'</script',r'<\\/script',s,flags=re.I)+'</script>'
def offline(h, folder, parts):
    h=h.replace('<main id="principal">','<main id="principal"><p class="saved-note">Version autonome · PIX, VittaScience, et liens du site sont facultatifs et demandent Internet. Le fichier Packet Tracer est inclus mais son logiciel n’est pas requis. Copie tes résultats avec l’export JSON.</p>')
    assets={}
    for path in list((folder/'voix').glob('*.mp3'))+list((folder/'voix').glob('*.ogg'))+list((folder/'Audio').glob('*.mp3'))+list((folder/'Audio').glob('*.ogg')):
        if path.name.startswith('film_'): continue
        assets[path.relative_to(folder).as_posix()]=uri(path)
    h=once(h,'lecteur.src = o.voix + i + "." + ext;', 'lecteur.src = window.__scAudio[o.voix + i + "." + ext];')
    h=once(h,'a.src = base + (opus ? ".ogg" : ".mp3");','a.src = window.__scAudio[base + (opus ? ".ogg" : ".mp3")];')
    h=once(h,'a.src = base + ".mp3";','a.src = window.__scAudio[base + ".mp3"];')
    h=once(h,'</head>',script('window.__scAudio='+json.dumps(assets,separators=(',',':')))+'\n</head>')
    for x in ('objet3d.css','objet3d-amorce.js','objet3d.js'):
        path=(folder/('../../../../_ressources-communes/objet3d/'+x)).resolve()
        src='../../../../_ressources-communes/objet3d/'+x
        if x.endswith('.css'):
            h=once(h,'<link rel="stylesheet" href="'+src+'">','<style>'+path.read_text()+'</style>')
        elif x.endswith('amorce.js'):
            h=once(h,'<script src="'+src+'" defer></script>',script(path.read_text()))
        else: h=once(h,'data-o3d-moteur="'+src+'"','data-o3d-moteur="'+uri(path,'text/javascript')+'"')
    h=re.sub(r'data-o3d-modele="([^"]+)"',lambda m:'data-o3d-modele="'+uri(folder/m[1],'text/javascript')+'"',h)
    # Copy the local illustration iframe's original HTML as an opaque, offline subdocument.
    p=folder/'lampadaire_en_pieces.html'
    child=p.read_text()
    def media(s, in_sub=False):
        def replace(m):
            attr, path=m[1],m[2]
            if path.startswith(('data:','#','https:','http:','mailto:','blob:','javascript:')): return m[0]
            base, sep, frag=path.partition('#')
            if base.endswith('.html'):
                if attr=='src' and base=='lampadaire_en_pieces.html': return 'src="'+child_uri+'"'
                if path=='smart-city-lab-evaluation.html': return 'download="Evaluation_lampadaire_5e.html" href="'+uri((parts/'evaluation.html' if (parts/'evaluation.html').is_file() else folder/'smart-city-lab-evaluation.html'),'text/html;charset=utf-8')+'"'
                if not in_sub and base in ('qcm_5e_C4.1-C4.8_lampadaire_intelligent.html','lexique_5e_C4.1.html'):
                    body=media((folder/base).read_text(),True)
                    packed='data:text/html;charset=utf-8;base64,'+base64.b64encode(body.encode()).decode()
                    return 'download="'+base+'" href="'+packed+'"'
                if base==NAME and frag: return 'href="#'+frag+'"'
                return attr+'="'+(ROOT_URL+'index.html' if base.endswith('index.html') else ROOT_URL+THEME+path)+'"'
            f=(folder/base).resolve()
            if f.is_file() and f.suffix.lower() in ('.png','.jpg','.webp','.svg','.webm','.mp4','.vtt','.pkt','.pdf'):
                if f.suffix=='.vtt' and attr=='src': return 'src="'+uri(f,'text/vtt;charset=utf-8')+'"'
                return attr+'="'+uri(f)+'"'
            return m[0]
        return re.sub(r'(?<![\w-])(src|data|href|poster)="([^"\s]+)"',replace,s)
    child=media(child,True)
    child_uri='data:text/html;charset=utf-8;base64,'+base64.b64encode(child.encode()).decode()
    h=media(h)
    h=h.replace("Ouvrir le QCM d'entraînement","Télécharger le QCM hors ligne puis l’ouvrir")
    # Data URLs cannot serve as documents in a normal top-level navigation.
    h=re.sub(r'(href="data:image/[^"]+")',r'download="document-lampadaire" \1',h)
    return h
def main():
    cli=argparse.ArgumentParser(description="Assembler la séquence lampadaire en un seul HTML hors ligne.")
    cli.add_argument("--out",type=Path,default=Path.cwd())
    cli.add_argument("--folder",type=Path,default=Path(__file__).parent)
    args=cli.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    (args.out/OFF).write_text(offline((args.folder/NAME).read_text(),args.folder,args.folder))
if __name__=="__main__":main()
