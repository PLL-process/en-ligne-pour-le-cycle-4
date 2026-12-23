"""Contrôle du repli papier des deux essais T2."""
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
check('deux essais à compléter',len(t)==1 and len(t[0].xpath('./tbody/tr'))==2)
if ident=='ep-pont-retour':
 check('topologie et routes présentes dans la scène',len(fig.xpath('.//*[@class="eppr-tables"]'))==1 and len(fig.xpath('.//*[local-name()="svg"]'))==1)
 check('états finaux masqués',all(f'#{ident}:has(.ep-sansjs:not([hidden])) #{x}' in src for x in ['epprPC','epprSrv','epprCroix']))
 check('règle route locale/distance',all(x in norm(r) for x in ['directement connecté','route','réseau distant']))
 check('aller et retour corrects',all(x in ct for x in ['serveur reçoit','R-NY','délai dépassé','Event List']))
 check('séance visible sans JS','#seance3.seance-panel{display:block!important}' in src)
else:
 check('SVG statique incomplète masquée',f'#{ident}:has(.ep-sansjs:not([hidden])) .ep-scene' in src)
 sv=r.xpath('.//*[local-name()="svg"]')
 check('deux planches originales et accessibles',len(sv)==2 and all(x.get('role')=='img' and x.xpath('./*[local-name()="desc"]') for x in sv))
 check('4 couches à mi-parcours et 8 en fin de parcours',len(r.xpath('.//*[@data-repli-couche="milieu"]'))==4 and len(r.xpath('.//*[@data-repli-couche="fin"]'))==8)
 check('preuve de fabrication dans correction',all(x in ct for x in ['bloc plein','copeaux','ajoute','jamais été percé']))
 check('séance visible sans JS','#s3.seance-panel{display:block!important}' in src)
check('pas de dépendance externe',not r.xpath('.//a[@href]|.//script|.//img[@src]|.//iframe'))
check('cache CSS du repli actif','.ep-sansjs[hidden]{display:none!important}' in src)
check('question interactive masquée en repli',f':has(#{ident} .ep-sansjs:not([hidden])) > .ep-question-ecrite' in src)
check('repli natif sans script','<noscript><style>' in src)
check('question interactive intacte',len(doc.xpath(f'//*[@data-ep="{ident}" and @class="ep-question-ecrite"]'))==1)
print(ident,n-bad,'/',n)
sys.exit(bool(bad))
