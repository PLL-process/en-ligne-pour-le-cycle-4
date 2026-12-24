"""Contrôle du repli sans JS des TP CAO : geste logiciel n°81 conservé."""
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
check('statut TP n°81 conservé','n°81' in fig.get('data-ep-tp',''))
check('sans question écrite artificielle',not doc.xpath(f'//*[@data-ep="{ident}" and @class="ep-question-ecrite"]'))
check('repli visible par défaut','hidden' not in r.attrib)
check('préparation Onshape explicite','Onshape' in norm(r) and 'connexion' in norm(r))
check('détail natif fermé',len(r.xpath('.//details'))==1 and 'open' not in r.xpath('.//details')[0].attrib)
check('scène statique incohérente masquée',f'#{ident}:has(.ep-sansjs:not([hidden])) .ep-scene' in src)
check('cache repli en JS actif','.ep-sansjs[hidden]{display:none!important}' in src)
check('pas de dépendance externe',not r.xpath('.//script|.//img[@src]|.//iframe'))
check('repli natif sans script','<noscript><style>' in src)
svg=r.xpath('.//*[local-name()="svg"]')
if ident=='ep-de-coupe':
 check('deux vues SVG distinctes',len(svg)==2 and len(r.xpath('./details//*[local-name()="svg"]'))==1)
 check('face sans coupe ni plan',len(svg)==2 and len(svg[0].xpath('.//*[@id="replidcfFace"]'))==1 and not svg[0].xpath('.//*[@id="replidcfCoupe" or @id="replidcfPlan"]'))
 check('coupe sans face',len(svg)==2 and len(svg[1].xpath('.//*[@id="replidccCoupe"]'))==1 and not svg[1].xpath('.//*[@id="replidccFace"]'))
 check('face neutre accessible',len(svg)==2 and not any(x in norm(svg[0]) for x in ('fond plat','fond rond','1,5 mm')))
 check('dimensions exactes en coupe',len(svg)==2 and all(x in norm(svg[1]) for x in ('Ø10','Ø10,54','1,5 mm','fond plat','fond rond')))
 check('2 cotes horizontales indépendantes en scène originale',len(fig.xpath('.//*[@id="epdcCoupe"]/*[@data-cote="diametre"]'))==2 and all(x.get('marker-start') and x.get('marker-end') for x in fig.xpath('.//*[@id="epdcCoupe"]/*[@data-cote="diametre"]')))
 check('2 cotes horizontales indépendantes en repli',len(r.xpath('.//*[@id="replidccCoupe"]/*[@data-cote="diametre"]'))==2 and all(x.get('marker-start') and x.get('marker-end') for x in r.xpath('.//*[@id="replidccCoupe"]/*[@data-cote="diametre"]')))
else:
 check('seule coupe zone commune',len(svg)==1 and len(svg[0].xpath('.//*[@id="replisvZone"]'))==1)
 check('pas de loupe incohérente',not r.xpath('.//*[@id="replisvLoupe" or @id="replisvCote"]'))
 check('cible outil distincts dans repère','cible' in norm(r) and 'outil' in norm(r) and '0,25 mm' in norm(r))
 check('coupe neutre',len(svg)==1 and 'outil' not in norm(svg[0]) and 'cible' not in norm(svg[0]))
print(ident,n-bad,'/',n)
sys.exit(bool(bad))
