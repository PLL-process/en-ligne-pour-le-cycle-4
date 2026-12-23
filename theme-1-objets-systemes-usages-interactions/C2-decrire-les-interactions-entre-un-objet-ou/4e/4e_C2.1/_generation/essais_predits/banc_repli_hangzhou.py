"""Contrôle du repli papier Hangzhou, distinct de la mesure interactive."""
from pathlib import Path
from lxml import html
import sys
src=Path(sys.argv[1]).read_text();doc=html.fromstring(src)
fig=doc.xpath('//*[@id="ep-hangzhou-bornes"]')[0]
r=fig.xpath('.//*[@class="ep-sansjs"]')[0]
n=bad=0
def check(label,ok):
 global n,bad
 n+=1
 if not ok: bad+=1;print("FAIL",label)
def norm(el):return " ".join(el.text_content().split())
t=r.xpath('.//table')
check('repli visible par défaut','hidden' not in r.attrib)
check('consigne papier et mesure fictive explicite','version papier' in norm(r).lower() and 'fictif' in norm(r).lower())
check('données sources et réponse séparées',len(t)==2 and len(t[0].xpath('./tbody/tr'))==6)
check('tableau d’élève vierge',len(t)==2 and len(t[1].xpath('./tbody/tr'))==2 and all('……' in norm(x) for x in t[1].xpath('./tbody/tr/td')))
corr=r.xpath('.//details[@class="repli-correction"]')
check('correction séparée et fermée',len(corr)==1 and 'open' not in corr[0].attrib)
ct=norm(corr[0]) if corr else ''
check('deux durées calculables séparément',len(t)==2 and [norm(x) for x in t[0].xpath('./tbody/tr/td[1]')]==['10:00:00','10:00:03','10:00:08','10:01:00','10:01:03','10:01:08'])
check('conclusion exacte','8 s' in ct and 'incertitude' in ct and 'Feng' in ct)
check('verbatim à proximité','Ce qui m\'énerve' in norm(r) or 'Ce qui m’énerve' in norm(r))
check('scène finale masquée en repli','#ep-hangzhou-bornes:has(.ep-sansjs:not([hidden])) .ep-scene' in src)
check('pas de dépendance externe',not r.xpath('.//a[@href]|.//script|.//img[@src]|.//iframe'))
check('cache CSS du repli actif','.ep-sansjs[hidden]{display:none!important}' in src)
check('question interactive masquée en repli',':has(#ep-hangzhou-bornes .ep-sansjs:not([hidden])) > .ep-question-ecrite' in src)
check('repli natif sans script','<noscript><style>' in src)
check('séance visible sans JS','#s3.seance-panel{display:block!important}' in src)
check('question interactive intacte',len(doc.xpath('//*[@data-ep="ep-hangzhou-bornes" and @class="ep-question-ecrite"]'))==1)
print(n-bad,'/',n)
sys.exit(bool(bad))
