"""Contrôle structure/contenu des 5 replis papier T3. Les sources et poses HTML sont contrôlées séparément."""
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
check('tableau accessible',len(t)==1 and t[0].xpath('./caption') and all(x.get('scope')=='col' for x in t[0].xpath('./thead/tr/th')))
nb={'ep-jardin-memoire':6,'ep-pince':6,'ep-casquette':3,'ep-mbot-echo':2,'ep-mbot-15cm':3}[ident]
check('lignes attendues',len(t)==1 and len(t[0].xpath('./tbody/tr'))==nb)
check('cases de réponse vierges',len(t)==1 and len(t[0].xpath('.//td[contains(text(),"……")]'))>=nb*2)
corr=r.xpath('.//details[@class="repli-correction"]')
check('correction séparée et fermée',len(corr)==1 and 'open' not in corr[0].attrib)
ct=norm(corr[0]) if corr else ''
if ident=='ep-jardin-memoire':
 for vals,expected in [([30,32,34,36,38,40],'allumée'),([50,48,46,44,42,40],'éteinte')]:
  etat=None
  for x in vals:etat='allumée' if x<35 else 'éteinte' if x>45 else etat
  check(f'40% {expected}',etat==expected and f'40 % : {expected}' in ct)
 check('seuils stricts','35 et 45 inclus' in ct)
 check('scène vide masquée',f'#{ident}:has(.ep-sansjs:not([hidden])) .ep-scene' in src)
elif ident=='ep-pince':
 check('saturation et cas modèle',min(37,20)==20 and '37 N' in ct and '20 N' in ct and '5 N' in ct)
 check('arrêt après premier seuil atteint','dès 5 N' in ct and 'ne pas poursuivre' in ct)
 check('garde avant décision','F >= 20' in ct and 'avant' in ct)
 check('limites modèle','modèle' in ct and 'garantie' in ct)
elif ident=='ep-casquette':
 check('recouvrement',round(100*max(0,.45-.20)/.45)==56 and max(0,.45-.55)==0 and '56 %' in ct and '0 %' in ct)
 check('appui avec supports','supports' in ct and 'temps' in ct)
 check('limite non universelle','pas une limite universelle' in ct)
 check('planche SVG locale',len(r.xpath('.//*[local-name()="svg"]'))==1)
elif ident=='ep-mbot-echo':
 check('distance et décision',20+20==40 and 40/2==20 and all(x in ct for x in ['40 cm','20 cm','15','25','recule','avance']))
 check('origine information','programme' in ct and 'capteur' in ct)
 check('photo avec résultat masquée',f'#{ident}:has(.ep-sansjs:not([hidden])) .epme-cadre' in src)
 check('code conservé',len(fig.xpath('.//*[@class="code epme-code"]'))==1)
else:
 check('évaluation stricte aux limites',[x<15 for x in (14,15,16)]==[True,False,False] and all(x in ct for x in ['14 < 15','15 < 15','16 < 15']))
 check('condition inclusive expliquée','<= SEUIL' in ct and 'recule' in ct)
 check('code conservé',len(fig.xpath('.//*[@class="code epmb-code"]'))==1)
 check('scène trompeuse masquée',f'#{ident}:has(.ep-sansjs:not([hidden])) .epmb-robot' in src)
check('pas de dépendance externe',not r.xpath('.//a[@href]|.//script|.//img[@src]|.//iframe'))
check('cache CSS du repli actif','.ep-sansjs[hidden]{display:none!important}' in src)
check('question interactive masquée en repli',f':has(#{ident} .ep-sansjs:not([hidden])) > .ep-question-ecrite' in src)
check('repli natif sans script','<noscript><style>' in src)
check('question interactive intacte',len(doc.xpath(f'//*[@data-ep="{ident}" and @class="ep-question-ecrite"]'))==1)
print(ident,n-bad,'/',n)
sys.exit(bool(bad))
