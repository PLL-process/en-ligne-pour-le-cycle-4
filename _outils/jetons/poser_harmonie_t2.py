#!/usr/bin/env python3
"""Harmonisation n°381 du thème 2 : profil explicite sur pages sombres de la charte.
Ne s'applique pas aux pages blanches, aux preuves, aux pages non indiquées, ni au code/aux états.
Le générateur du pilote robot demeure strictement inchangé.
"""
import argparse,json,re,pathlib
ICI=pathlib.Path(__file__).resolve().parent
DEBUT='<!-- harmonie-381-t2 : début — source _outils/jetons/poser_harmonie_t2.py -->'
FIN='<!-- harmonie-381-t2 : fin -->'
BLOC=re.compile(re.escape(DEBUT)+r'.*?'+re.escape(FIN),re.S)
def generer(chemin,role,niveau,html=""):
 p=json.loads((chemin/'palette.json').read_text())['identite_thematique_2027']
 vals=p['couleurs']['t2'].copy()
 vals['--f27-niveau']=p['niveaux'][niveau]
 for k,v in zip(('bg','border','text'),('fond','bordure','texte')):vals['--f27-crcn-'+k]=p['crcn'][v]
 css=(chemin/'harmonie_t2.css').read_text()
 # Les couleurs dans un sélecteur d'attribut identifient un document clair déjà existant, jamais une valeur à peindre.
 css_sans_chaines=re.sub(r'"[^"]*"', '', css)
 assert not re.search(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?\b',css_sans_chaines),'Couleur littérale'
 # Chacune des règles est activée seulement sur le profil annoncé.
 sections=re.split(r'/\* (COMMUN|SEQUENCE|QCM|SYNTHESE|LEXIQUE|CRCN) \*/',css)
 commun=sections[2]; active=dict(zip(sections[1::2],sections[2::2])).get(role.upper(),'')
 if role=='support':
  commun='';support=(chemin/'harmonie_supports.css').read_text().split('/* SCRATCH_TOULOUSE */');active=support[0]
  if 'id="scratch-principal-toulouse"' in html:active+=support[1]
 if role=='crcn':
  commun='';active=active.rsplit('}',1)[0]
 if role=='qcm':active=dict(zip(sections[1::2],sections[2::2]))['SEQUENCE']+active
 # Les deux finitions typographiques sont opt-in selon la structure réelle,
 # pour ne pas déplacer des couleurs sur les pages qui n'en ont pas besoin.
 original=BLOC.sub('',html)
 f=(chemin/'harmonie_t2_finitions.css').read_text()
 parts=re.split(r'/\* (TABLE|CODE|CRCN_BOUTON) \*/',f);fin=dict(zip(parts[1::2],parts[2::2]))
 if role=='sequence' and re.search(r'<table\b[^>]*class=[\"\'][^\"\']*\bbs-table\b[^\"\']*[\"\'][^>]*>.*?<th\b[^>]*>[^<]*(?:<[^>]+>[^<]*)*?<small\b',original,re.S):active+=fin['TABLE']
 if role=='sequence' and re.search(r'<(?:div|p)\b[^>]*class=[\"\'][^\"\']*\bcritere\b[^\"\']*[\"\'][^>]*>(?:(?!</(?:div|p)>).)*?<(?:code|pre)\b',original,re.S):active+=fin['CODE']
 if role=='sequence' and re.search(r'class=[\"\'][^\"\']*\bcartouche-crcn\b|href=[\"\'][^\"\']*atelier_pix_crcn',original,re.I):active+=fin['CRCN_BOUTON']
 if role!='support':
  surface=(chemin/'harmonie_surfaces.css').read_text()
  if re.search(r'<pre\b[^>]*class=[\"\'][^\"\']*\bprogramme\b',original):surface=surface.replace('.programme,','.programme:not(pre):not(code),')
  active+=surface
 if role=='sequence':
  finitions=(chemin/'harmonie_surfaces_finitions.css').read_text().split('/* RESSOURCE_QR */')
  active+=finitions[0]
  if 'class="ressource-verif"' in original:active+=finitions[1]
 if role=='sequence' and not re.search(r':root\s*\{[^}]*--bg\s*:',original,re.S) and re.search(r'body\s*\{[^}]*background\s*:\s*#050f24',original,re.I):vals['--bg']=json.loads((chemin/'palette.json').read_text())['jetons']['--bg']['valeur']
 tokens='@media screen {\n:root {\n'+''.join(f'  {k}:{v};\n' for k,v in vals.items())+'}\n'+commun+active+'\n}\n'
 return DEBUT+'\n<style id="harmonie-381-t2">\n'+tokens+'</style>\n'+FIN
def poser(html,bloc):
 if len(BLOC.findall(html))>1:raise ValueError('Deux blocs')
 if BLOC.search(html):return BLOC.sub(lambda _:bloc,html)
 # Supprimer les seules anciennes déclarations F27 qui concordent exactement
 # avec la palette ; elles ne doivent pas redevenir une deuxième source.
 ref=json.loads((ICI/'palette.json').read_text())['identite_thematique_2027']['couleurs']
 def harmoniser(m):
  def retire(n):
   vals=dict(re.findall(r'(--f27-[\w-]+):\s*(#[0-9A-Fa-f]{6})',n[2]))
   reste=re.sub(r'(--f27-[\w-]+):\s*#[0-9A-Fa-f]{6}\s*;?', '', n[2]).strip()
   if vals and not reste and all(ref[n[1]].get(k)==v for k,v in vals.items()):return ''
   return n[0]
  return re.sub(r'html\[data-fraicheur-theme="(t[123])"\]\s*\{([^}]+)\}',retire,m[0])
 html=re.sub(r'<style id="fraicheur-2027-(?:c1|harmonie)">.*?</style>',harmoniser,html,flags=re.S)
 # Ne pas changer les décisions scientifiques ou les valeurs historiques : seulement le cadre.
 pos=html.lower().rfind('</body>')
 if pos<0:raise ValueError('Pas de fermeture body')
 return html[:pos]+bloc+'\n'+html[pos:]
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--role',required=True,choices=('sequence','qcm','synthese','lexique','crcn','support'));a.add_argument('--niveau',required=True,choices=('5e','4e','3e'));a.add_argument('--verifier',action='store_true');a.add_argument('pages',nargs='+',type=pathlib.Path);args=a.parse_args();n=0
 for p in args.pages:
  orig=p.read_bytes().decode('utf-8');b=generer(ICI,args.role,args.niveau,orig);new=poser(orig,b)
  if args.verifier:
   if new!=orig:print('Périmé',p);n+=1
  else:p.write_bytes(new.encode('utf-8'))
 return int(bool(n))
if __name__=='__main__':raise SystemExit(main())
