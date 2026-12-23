"""Contrôle du repli sans JS et cohérence des données papier.
Usage : python banc_repli_papier.py identifiant fichier.ep (ou page HTML).
Le comportement navigateur est couvert séparément par le banc sandbox.
"""
from pathlib import Path
from lxml import html
import sys
ident,filename=sys.argv[1:]
src=Path(filename).read_text()
doc=html.fromstring(src)
fig=doc.xpath(f'//*[@id="{ident}"]')[0]
r=fig.xpath('.//*[@class="ep-sansjs"]')[0]
count=bad=0
def check(label,ok):
 global count,bad
 count+=1
 if not ok: bad+=1;print("FAIL",label)
def norm(el):return " ".join(el.text_content().split())
def rows(t):return [[norm(x) for x in tr.xpath('./th|./td')] for tr in t.xpath('./tbody/tr')]
tables=r.xpath('.//table')
check('repli visible par défaut','hidden' not in r.attrib)
check('consigne papier','version papier' in norm(r).lower())
check('données sources et réponses séparées',len(tables)==2)
check('tableaux légendés et en-têtes accessibles',len(tables)==2 and all(t.xpath('./caption') and all(x.get('scope')=='col' for x in t.xpath('./thead/tr/th')) for t in tables))
check('réponses élève non remplies',len(tables)==2 and all('……' in norm(x) for x in tables[1].xpath('./tbody/tr/td')))
corr=r.xpath('.//details[@class="repli-correction"]')
check('correction séparée et fermée',len(corr)==1 and 'open' not in corr[0].attrib)
ct=norm(corr[0]) if corr else ''
if ident=='ep-chengdu-tri':
 origin=[('Lundi','9 h','22'),('Mercredi','11 h','68'),('Vendredi','16 h','31')]
 check('données initiales non triées',len(tables)>0 and rows(tables[0])==[list(x) for x in origin])
 vals=sorted([x[2] for x in origin],key=int);first=[(*x[:2],v) for x,v in zip(origin,vals)]
 second=sorted(origin,key=lambda x:int(x[2]))
 check('tri colonne seule correct',first[-1]==('Vendredi','16 h','68') and 'vendredi à 16 h' in ct)
 check('tri lignes entières correct',second[-1]==('Mercredi','11 h','68') and 'mercredi à 11 h' in ct)
 check('deux essais à compléter',len(tables)==2 and len(rows(tables[1]))==2)
 check('scène finale masquée si repli',f'#{ident}:has(.ep-sansjs:not([hidden])) .ep-scene' in src)
else:
 check('deux demandes, ID seulement premier essai',len(tables)>0 and rows(tables[0])==[['1','12','4F7-208'],['2','12','(vide)']])
 check('règle du serveur explicite','identifiant reconnu' in norm(r).lower())
 check('deux essais à compléter',len(tables)==2 and len(rows(tables[1]))==2)
 a=[('autorisé','libre') if x else ('refusé','fermé') for x in ['4F7-208','']]
 check('résultats du modèle',a==[('autorisé','libre'),('refusé','fermé')] and all(x in ct for x in ('autorisé','libre','refusé','fermé')))
 check('distinction donnée/objet','famille des données' in ct and 'autres objets' in ct)
check('pas de dépendance externe',not r.xpath('.//a[@href]|.//script|.//img[@src]|.//iframe'))
check('cache CSS du repli actif','.ep-sansjs[hidden]{display:none!important}' in src)
check('question interactive masquée en repli',f':has(#{ident} .ep-sansjs:not([hidden])) > .ep-question-ecrite' in src)
check('repli natif sans script','<noscript><style>' in src)
check('question interactive intacte',len(doc.xpath(f'//*[@data-ep="{ident}" and @class="ep-question-ecrite"]'))==1)
panel='s2' if ident=='ep-chengdu-tri' else 's3'
check('séance visible sans JS',f'#{panel}.seance-panel{{display:block!important}}' in src)
print(ident,count-bad,'/',count)
sys.exit(bool(bad))
