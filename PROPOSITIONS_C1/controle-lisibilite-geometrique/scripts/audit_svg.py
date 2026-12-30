#!/usr/bin/env python3
"""Audit de lisibilité, sans modification du document source. Inkscape 1.x requis.
Convention : id=card-N, badge-N, title-N pour les cartes numérotées. Pour chaque
SVG, les mesures portent sur les glyphes réellement rendus par Inkscape.
Ce contrôle n'est pas un substitut à l'inspection visuelle mobile / navigateur.
"""
import argparse, csv, io, json, math, re, subprocess, sys, tempfile
from pathlib import Path
import xml.etree.ElementTree as ET
NS='http://www.w3.org/2000/svg'
def tag(e):return e.tag.rsplit('}',1)[-1]
def edges(b):x,y,w,h=b;return (x,y,x+w,y+h)
def inside(a,b,m=0):ax,ay,ar,ab=edges(a);bx,by,br,bb=edges(b);return ax>=bx+m-0.01 and ay>=by+m-0.01 and ar<=br-m+0.01 and ab<=bb-m+0.01
def overlap(a,b):ax,ay,ar,ab=edges(a);bx,by,br,bb=edges(b);return min(ar,br)-max(ax,bx)>0.01 and min(ab,bb)-max(ay,by)>0.01
def query(path):
 p=subprocess.run(['inkscape',str(path),'--query-all'],text=True,capture_output=True,check=True,timeout=30)
 return {r[0]:tuple(map(float,r[1:5])) for r in csv.reader(io.StringIO(p.stdout)) if len(r)==5}
def audit_connectors(root):
 errors=[];warnings=[];total=0
 # Définition d'une pointe de flèche / masque / motif : ce n'est pas une
 # liaison du schéma principal. Une transformation non triviale exige une
 # mesure locale ou une revue, jamais une certification en coordonnées brutes.
 def walk(e,skip=False,uncertain=False):
  nonlocal total
  k=tag(e);skip=skip or k in ('defs','marker','clipPath','mask','pattern','symbol')
  if skip:return
  t=e.get('transform','');uncertain=uncertain or bool(re.search(r'rotate|skew|matrix',t)) or bool(e.get('style') and re.search(r'transform\s*:',e.get('style','')))
  if k in ('line','polyline') and e.get('data-connecteur')!='non':
   name=e.get('id',k)
   if uncertain:warnings.append(f'{name} : transformation non triviale, contrôle visuel des liaisons requis')
   else:
    try:
     if k=='line':pts=[(float(e.get('x1','0')),float(e.get('y1','0'))),(float(e.get('x2','0')),float(e.get('y2','0')))]
     else:
      values=[float(q) for q in re.split(r'[ ,]+',e.get('points','').strip()) if q]
      if len(values)<4 or len(values)%2:raise ValueError('points incomplets')
      pts=list(zip(values[::2],values[1::2]))
     if not all(math.isfinite(z) for pt in pts for z in pt):raise ValueError('coordonnée non finie')
     for l,r in zip(pts,pts[1:]):
      total+=1
      if abs(l[0]-r[0])>0.01 and abs(l[1]-r[1])>0.01:errors.append(f'{name} : segment oblique {l} → {r}')
    except ValueError:warnings.append(f'{name} : coordonnées non numériques simples ; revue requise')
  if k=='path' and e.get('data-connecteur')!='non':warnings.append(f'{e.get("id","path")} : path visible complexe ou non balisé ; revue H/V requise (pictogramme possible).')
  for c in e:walk(c,skip,uncertain)
 walk(root)
 return total,errors,warnings

def check(path,without_cards=False,orthogonal=False):
 r=ET.parse(path);root=r.getroot();errors=[];warnings=[]; ids=set();texts=[]
 for e in root.iter():
  k=e.get('id');
  if k:
   if k in ids:errors.append(f'ID dupliqué : {k}')
   ids.add(k)
 # Mesure en pixels rendus. Coins d'image garantis seulement pour un viewBox
 # d'origine (0,0) et un viewport de même taille ; les autres demandent une
 # normalisation explicite, jamais une réussite silencieuse.
 v=list(map(float,re.split(r'[ ,]+',root.get('viewBox','').strip()))) if root.get('viewBox') else []
 if len(v)!=4 or v[0]!=0 or v[1]!=0 or not all(math.isfinite(x) for x in v) or v[2]<=0 or v[3]<=0:
  errors.append('viewBox attendu 0 0 largeur hauteur ; normaliser avant audit');return {'path':str(path),'errors':errors,'warnings':warnings,'pairs':[]}
 for k,expected in [('width',v[2]),('height',v[3])]:
  val=root.get(k)
  if val is not None:
   if not re.fullmatch(r'\d+(?:\.\d+)?(?:px)?',val) or abs(float(val.rstrip('px'))-expected)>0.01:errors.append(f'{k} différent du viewBox : normaliser avant mesure')
 if any(tag(e) in ('use','clipPath','mask','foreignObject') for e in root.iter()):warnings.append('Clonage/masque/découpe détecté : rendre ET examiner chaque fenêtre, ce contrôle ne certifie pas l’absence de rognage.')
 # Pas d'IDs forcés sur les tspan, ni de géométrie modifiée ; instrumente
 # uniquement les text sans ID dans un fichier temporaire.
 ET.register_namespace('',NS); counter=0
 for e in root.iter():
  if tag(e)=='text':
   k=e.get('id')
   if not k:
    counter+=1;k=f'audit-texte-{counter}'
    while k in ids:counter+=1;k=f'audit-texte-{counter}'
    e.set('id',k);ids.add(k)
   texts.append(k)
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/'instrumente.svg';r.write(p,encoding='unicode');b=query(p)
 page=(0.,0.,v[2],v[3]);pairs=[];cases=sorted({m.group(1) for i in ids if (m:=re.fullmatch(r'(?:card|badge|title)-(.+)',i))})
 if not cases and not without_cards:errors.append('Aucune carte balisée : identifier card-N/badge-N/title-N ou utiliser --schema-sans-cartes pour un schéma sans badges.')
 for n in cases:
  names=[f'card-{n}',f'badge-{n}',f'title-{n}']
  if any(k not in b for k in names):errors.append(f'Carte {n} : boîte rendue manquante');continue
  c,bd,t=(b[k] for k in names); left=edges(t)[0]-edges(bd)[2]; required=12*c[2]/352 # 12 unités pour carte de 350 nominales (+ contour)
  pairs.append({'card':n,'gap':round(left,3),'minimum':round(required,3),'title_width':round(t[2],3),'card_width':round(c[2],3)})
  if left+0.01<required:errors.append(f'Carte {n} : marge badge-titre {left:.2f} < {required:.2f}')
  if overlap(bd,t):errors.append(f'Carte {n} : collision des boîtes badge/titre')
  if not inside(t,c,required):errors.append(f'Carte {n} : titre hors zone de sécurité')
  if not inside(bd,c,required*.7):errors.append(f'Carte {n} : badge hors zone de sécurité')
  if not inside(c,page):errors.append(f'Carte {n} : bord coupé par le viewBox')
 for k in texts:
  if k in b and not inside(b[k],page):errors.append(f'{k} déborde du viewBox')
  if k not in b:warnings.append(f'{k} sans géométrie rendue (masqué ou vide) : inspection si visible prévue')
 # Toutes les superpositions de boîtes de texte sont suspectes, hors deux
 # éléments visuellement cachés ou volontairement superposés à justifier.
 visible=[k for k in texts if k in b and b[k][2]>0 and b[k][3]>0]
 for i,k in enumerate(visible):
  for j in visible[i+1:]:
   if overlap(b[k],b[j]):errors.append(f'Boîtes de texte en collision : {k} / {j}')
 if orthogonal:
  segments,errs,warns=audit_connectors(root);errors.extend(errs);warnings.extend(warns)
 else:segments=None
 return {'path':str(path),'pairs':pairs,'texts_measured':len(visible),'connector_segments_measured':segments,'errors':errors,'warnings':warnings,'status':'RED' if errors else ('REVIEW' if warnings else 'GREEN')}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('svg',nargs='+',type=Path);p.add_argument('--schema-sans-cartes',action='store_true',help='Autoriser un schéma fonctionnel sans cartes ni badges.');p.add_argument('--liaisons-orthogonales',action='store_true',help='Contrôler les segments line/polyline et signaler les path à revoir.');args=p.parse_args();out=[check(x,args.schema_sans_cartes,args.liaisons_orthogonales) for x in args.svg];print(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(1 if any(x['errors'] for x in out) else 2 if any(x['warnings'] for x in out) else 0)
