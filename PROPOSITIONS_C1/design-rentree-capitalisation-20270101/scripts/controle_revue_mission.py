#!/usr/bin/env python3
"""Compare deux rapports rendus. Ne remplace pas la lecture du document ni un test d'accessibilité."""
import argparse,json,sys
from pathlib import Path

def load(path): return json.loads(Path(path).read_text(encoding='utf-8'))
def key(r): return (r['viewport'],r['seance'],r['n'])
def check(a,b,titles,captures,offline=None,max_increase=5):
 errors=[];notes=[];counts={'screens':0,'g1':0,'g2':0,'captures':0,'offline':0,'titles':0}
 for name,report in [('référence',a),('candidat',b)]:
  if report.get('errors'):errors.append([name,'erreurs du banc',report['errors']])
  if not report.get('rows'):errors.append([name,'aucun écran mesuré'])
 ar={key(r):r for r in a.get('rows',[])};br={key(r):r for r in b.get('rows',[])}
 if len(ar)!=len(a.get('rows',[])) or len(br)!=len(b.get('rows',[])):errors.append(['écrans','clés en double'])
 if list(ar)!=list(br):errors.append(['écrans','identifiants ou ordre divergents'])
 if {k[0] for k in br}!={390,1280}:errors.append(['largeurs','390 et 1280 requis'])
 for k in ar.keys()&br.keys():
  x,y=ar[k],br[k];counts['screens']+=1
  for field in ('screen','fields','id','legend','docText'):
   if x.get(field)!=y.get(field):errors.append([k,'signature '+field])
  expected=titles.get(f'{k[1]}:{k[2]}')
  if expected:
   counts['titles']+=1
   if not str(y.get('heading','')).startswith(expected):errors.append([k,'titre prévu absent'])
  elif x.get('heading')!=y.get('heading'):errors.append([k,'titre changé sans décision'])
  if y.get('documentWidth',-1)>k[0] or y.get('documentWidth',-1)<0:errors.append([k,'largeur page'])
  for field,counter in [('gap','g1'),('feedback_gap','g2')]:
   v0,v1=x.get(field),y.get(field)
   if isinstance(v0,(int,float)) and not isinstance(v1,(int,float)):errors.append([k,field,'mesure perdue']);continue
   if isinstance(v1,(int,float)):
    counts[counter]+=1
    if v1<0:errors.append([k,field,'chevauchement',v1])
    if isinstance(v0,(int,float)) and v1>v0+max_increase:errors.append([k,field,'dégradation',v0,v1])
    # Grand écart hérité : signal à relire, sans modifier hors mandat.
    if v1>152:notes.append([k,field,'écart élevé à juger',v1])
  if y.get('id') in captures:
   counts['captures']+=1
   if not y.get('capture'):errors.append([k,'capture non constatée'])
   if not y.get('first') or not y.get('foot') or y['first']['bottom']>y['foot']['top']:
    errors.append([k,'premier choix hors pied'])
 for c in ('g1','g2'):
  if counts[c]==0:errors.append([c,'aucune mesure, non concluant'])
 if counts['captures']!=2*len(captures):errors.append(['captures','nombre inattendu',counts['captures']])
 if counts['titles']!=2*len(titles):errors.append(['titres','nombre inattendu',counts['titles']])
 if offline is not None:
  if offline.get('candidate')!=b.get('candidate'):errors.append(['offline','candidat différent'])
  for lot in offline.get('hors_ligne',[]):
   counts['offline']+=1
   if (not lot.get('pass') or lot.get('navigator_online') is not False or lot.get('bad')!=[] or lot.get('state_offline')!='complete' or not lot.get('files')):
    errors.append(['offline',lot.get('lot'),'preuve non complète'])
  if not counts['offline']:errors.append(['offline','aucun lot'])
 else:notes.append(['offline','non fourni'])
 return {'counts':counts,'errors':errors,'notes':notes,'manual':['première vue utile (ne pas suggérer la réponse)','titre vs contenu réel et bouton actif','message après faute ET réussite ; rappel unique','tables, étiquettes, coupures locales et abréviations','rotation, page complète, reprise ; autres tests du lot','arbre final et manifeste complet','matériel, lecteur d’écran, audio et logiciel natif si testés']}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('avant');p.add_argument('apres');p.add_argument('--titles',default='{}',help='JSON séance:écran → titre décidé');p.add_argument('--captures',nargs='*',default=[]);p.add_argument('--offline');p.add_argument('--max-increase',type=float,default=5)
 args=p.parse_args();r=check(load(args.avant),load(args.apres),json.loads(args.titles),set(args.captures),load(args.offline) if args.offline else None,args.max_increase);print(json.dumps(r,ensure_ascii=False,indent=2));sys.exit(1 if r['errors'] else 0)
if __name__=='__main__': main()
