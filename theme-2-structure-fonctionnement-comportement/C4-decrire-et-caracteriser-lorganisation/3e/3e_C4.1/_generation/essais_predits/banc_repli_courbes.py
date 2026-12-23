"""Contrôle structure/contenu des replis papier des deux courbes."""
from pathlib import Path
from lxml import html
import sys
ident,filename=sys.argv[1:]
src=Path(filename).read_text();doc=html.fromstring(src)
fig=doc.xpath(f'//*[@id="{ident}"]')[0]
r=fig.xpath('.//*[@class="ep-sansjs"]')[0]
n=bad=0
def check(label,ok):
 global n,bad
 n+=1
 if not ok: bad+=1;print("FAIL",label)
def norm(el):return " ".join(el.text_content().split())
t=r.xpath('.//table')
check('repli visible par défaut','hidden' not in r.attrib)
check('consigne papier','version papier' in norm(r).lower())
check('tableau vierge avec en-têtes',len(t)==1 and t[0].xpath('./caption') and all(x.get('scope')=='col' for x in t[0].xpath('./thead/tr/th')) and all('……' in norm(x) for x in t[0].xpath('./tbody/tr/td')))
corr=r.xpath('.//details[@class="repli-correction"]')
check('correction séparée et fermée',len(corr)==1 and 'open' not in corr[0].attrib)
ct=norm(corr[0]) if corr else ''
check('courbe statique conservée',len(fig.xpath('.//*[local-name()="svg"]'))==1)
if ident=='ep-station-batteries':
 check('tableau de 2 instants',len(t)==1 and [norm(x) for x in t[0].xpath('./tbody/tr/th')]==['1 h','2 h'])
 check('cartes finales masquées en repli',f'#{ident}:has(.ep-sansjs:not([hidden])) .epsb-cartes' in src)
 check('horloge finale masquée en repli',f'#{ident}:has(.ep-sansjs:not([hidden])) .epsb-horloge' in src)
 v=[(6*h,12*min(h,1)) for h in [1,2]]
 check('énergies exactes',v==[(6,12),(12,12)] and '1 h : A = 6 Wh, B = 12 Wh' in ct and '2 h : A = 12 Wh, B = 12 Wh' in ct)
 check('limites puissance aux arrêts','0 W' in ct and 'capacité' in ct and 'charge restante' in ct)
 check('séance visible sans JS','#s2.seance-panel{display:block!important}' in src)
else:
 check('échantillonnage 7 instants',len(t)==1 and [norm(x) for x in t[0].xpath('./tbody/tr/th')]==[f'{i} s' for i in range(0,61,10)])
 def wind(t):
  return 40 if t<=18 or t>=42 else 40+70*(t-18)/6 if t<24 else 110 if t<=36 else 110-70*(t-36)/6
 check('seuil strict et correction exacte',[int(t) for t in range(0,61,10) if wind(t)>90]==[30] and '30 s : 110 km/h' in ct and '63 km/h' in ct)
 check('pas de certitude sur toutes les rafales','plus brève' in ct and 'entre deux mesures' in ct)
check('pas de dépendance externe',not r.xpath('.//a[@href]|.//script|.//img[@src]|.//iframe'))
check('cache CSS du repli actif','.ep-sansjs[hidden]{display:none!important}' in src)
check('question interactive masquée en repli',f':has(#{ident} .ep-sansjs:not([hidden])) > .ep-question-ecrite' in src)
check('repli natif sans script','<noscript><style>' in src)
check('question interactive intacte',len(doc.xpath(f'//*[@data-ep="{ident}" and @class="ep-question-ecrite"]'))==1)
print(ident,n-bad,'/',n)
sys.exit(bool(bad))
