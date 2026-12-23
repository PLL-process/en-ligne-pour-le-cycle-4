"""Contrôle structure/contenu des deux replis, sans exécuter le JS. 
   Un échec avant correction est attendu ; les callbacks sont inchangés."""
from lxml import html
from pathlib import Path
import re,sys
id=sys.argv[1]
src=Path(sys.argv[2]).read_text()
doc=html.fromstring(src)
fig=doc.xpath(f'//*[@id="{id}"]')[0]
n=0;bad=0
def check(label,ok):
 global n,bad
 n+=1
 if not ok: bad+=1;print('FAIL',label)
a=fig.xpath('.//*[@class="ep-sansjs"]')
check('un seul repli',len(a)==1)
if not a:sys.exit(1)
r=a[0]; txt=' '.join(r.text_content().split())
check('repli visible par défaut','hidden' not in r.attrib)
check('consigne papier', 'papier' in txt.lower() and '3.' in txt)
check('deux ressources locales',len(r.xpath('.//*[@class="repli-regles"]/div'))==2)
tt=r.xpath('.//table')
check('tableau autonome',len(tt)==1)
if tt:
 t=tt[0];check('3 lignes de données',len(t.xpath('./tbody/tr'))==3)
 check('en-têtes et légende',len(t.xpath('./thead/tr/th[@scope="col"]'))==(3 if id=='ep-domotique-stores' else 4) and len(t.xpath('./caption'))==1)
 check('réponses élève non remplies',all('……' in v.text_content() for v in t.xpath('./tbody/tr/td')))
else:
 for s in ['3 lignes de données','en-têtes et légende','réponses élève non remplies']:check(s,False)
d=r.xpath('.//details[@class="repli-correction"]')
check('correction séparée et fermée',len(d)==1 and 'open' not in d[0].attrib)
if d:
 c=' '.join(d[0].text_content().split())
 if id=='ep-domotique-stores':
  # Modèle logique : trois températures/vents, et troisième essai programme B corrigé.
  def a(l,v):return 'remonte' if v>50 or l<=800 else 'descend'
  def b(l,v):return 'descend' if l>800 else 'remonte'
  check('calcul 20 km/h',a(900,20)==b(900,20)=='descend' and 'deux descendent' in c)
  check('calcul rafale',a(900,70)=='remonte' and b(900,70)=='descend' and 'A remonte ; B reste baissé' in c)
  check('calcul correction B',a(900,70)==a(900,70)=='remonte' and 'les deux remontent' in c)
 else:
  reserve=100;ans=[]
  for secteur in [True,False,True]:
   source='secteur' if secteur else 'batterie';reserve-=0 if secteur else 3;ans.append((source,reserve))
  for i,(source,reserve) in enumerate(ans,1):
   check(f'calcul essai {i}',f'Essai {i} : {source}, {reserve} %, carte allumée.' in c)
  check('unités de sortie','5 V' in c and 'convertisseur' in c)
else:
 for s in (['calcul 20 km/h','calcul rafale','calcul correction B'] if id=='ep-domotique-stores' else ['calcul essai 1','calcul essai 2','calcul essai 3','unités de sortie']):check(s,False)
check('pas de lien ou dépendance externe dans le repli',not r.xpath('.//a[@href]|.//script|.//img[@src]|.//iframe'))
check('cache CSS du repli actif','.ep-sansjs[hidden]{display:none!important}' in src)
check('question interactive masquée si repli visible',f':has(#{id} .ep-sansjs:not([hidden])) > .ep-question-ecrite' in src)
check('repli natif sans script','<noscript><style>' in src)
check('question interactive intacte',len(doc.xpath(f'//*[@data-ep="{id}" and @class="ep-question-ecrite"]'))==1)
if id=='ep-domotique-stores':
 check('phase 4 accessible sans script','#phase4.hidden{display:block!important}' in src)
 check('SVG vides cachés sans script',f'#{id}:has(.ep-sansjs:not([hidden])) .ep-scene' in src)
else:
 check('synthèse cachée durant le repli',':has(#ep-station-nuit .ep-sansjs:not([hidden])) > #epsnRetenir' in src)
print(id,n-bad,'/',n)
sys.exit(bool(bad))
