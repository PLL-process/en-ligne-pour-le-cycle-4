"""Cibles SVG renforcées pour les quatre diagrammes guidés nommés."""
import re

slots={'bc_5e_e2':('donnees_besoin.py','BAC_LAMPE','bc-l-(?:qui|quoi)',2),
 'cm_5e_e1':('donnees_carte_mentale.py','CM_PROJET_A_REMPLIR','cm-p[1-5]',5),
 'cm_4e_e3':('donnees_carte_mentale.py','CM_ARROSAGE_A_COMPLETER','cm-[ai][12]',4),
 'ex_4e_e2':('donnees_exigences.py','EX_SUIVI','ex-[ab]-(?:nom|texte)',4)}
def cadres(fragment,key):
 rx=slots[key][2]
 if key.startswith(('bc','cm')):
  shape='ellipse' if key.startswith('bc') else 'rect'
  p=re.compile(r'(<'+shape+r'\b[^>]+?)(/>)\s*(<text\b[^>]*\bid="('+rx+r')")')
  frag,n=p.subn(lambda m:m[1]+' id="'+m[4]+'-cadre"'+m[2]+m[3],fragment)
 else:
  p=re.compile(r'<text\b[^>]*\bid="('+rx+r')"')
  def rect(m):
   key=m[1];x=245 if '-a-' in key else 575;v=key.endswith('-nom');y=262.5 if v else 318;h=23 if v else 50   # sous « «requirement» », dans le bandeau du nom (24/12/2026)
   return f'<rect id="{key}-cadre" x="{x-117.5}" y="{y-h/2}" width="235" height="{h}" rx="7" fill="transparent" aria-hidden="true"/>'+m[0]
  frag,n=p.subn(rect,fragment)
 assert n==slots[key][3],(key,n)
 return frag

ajouter_cadres_etiquettes = cadres
