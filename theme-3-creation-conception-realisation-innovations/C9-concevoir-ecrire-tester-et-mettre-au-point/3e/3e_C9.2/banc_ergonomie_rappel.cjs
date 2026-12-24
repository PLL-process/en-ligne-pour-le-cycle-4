const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const {pathToFileURL}=require('node:url');const fs=require('node:fs');const assert=require('node:assert/strict');
const dir=__dirname;let checks=0;
function ok(v,s){assert.ok(v,s);checks++}function eq(a,b){assert.equal(a,b);checks++}
(async()=>{let b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
for(const f of fs.readdirSync(dir).filter(x=>x==='sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html'||x.endsWith('station_1_besoin-et-algorithme.html'))){
 for(const w of (process.env.BEFORE?[390]:[390,768,1024,1280]))for(const mission of (process.env.BEFORE?[false]:[false,true])){
 let p=await b.newPage({offline:true,viewport:{width:w,height:1024},hasTouch:w<=1024});let errors=[];p.setDefaultTimeout(4500);console.log(f,w,mission);p.on('pageerror',e=>errors.push(e.message));
 if(mission)await p.addInitScript(()=>sessionStorage.setItem('mission:suite','1'));
 await p.goto(pathToFileURL(dir+'/'+f).href+'#rappel-algorigramme');let zone=p.locator('#rappel-algorigramme');
 if(!await zone.evaluate(e=>e.open))await zone.locator('summary').first().click();await zone.locator('.re-cible:visible').first().waitFor();
 eq(await zone.locator('.station-rappel-progress').innerText({timeout:1800}),'0 / 17 posées');
 eq(await zone.locator('.station-rappel-form fieldset:visible').count(),1);
 eq(await zone.locator('#station-rappel-repere-actif').innerText(),'Choisis un repère');
 const marker=zone.locator('[data-repere="17"]');
 if(w<=1024) await marker.tap();else await marker.click();
 eq(await zone.locator('#station-rappel-repere-actif').innerText(),'17 · Destination de la flèche de retour');
 eq(await zone.locator('[data-repere].station-repere-actif').getAttribute('data-repere'),'17');
 eq(await zone.locator('.station-rappel-form fieldset:visible').count(),1);
 ok(await zone.locator('[data-reserve-cible="station-rappel-case-17"]').isVisible(),'retour visible');
 await zone.locator('.re-etiquette:visible').first().waitFor();
 const answer=zone.locator('.re-etiquette:visible').filter({hasText:/lecture A1/i}).first();
 if(w<=1024)await answer.tap();else await answer.press('Enter');
 eq(await zone.locator('.station-rappel-progress').innerText(),'1 / 17 posées');
 eq(await zone.locator('select[data-emplacement="17"]').inputValue(),'a1');
 const txt=await zone.locator('[data-retour]').getAttribute('d');ok(txt.endsWith('H92'),'retour A1 mis à jour');
 const stages=zone.locator('.re-onglet');await stages.first().press('Enter');
 const first=zone.locator('[data-reserve-cible="station-rappel-case-1"]');await first.press('Enter');
 const debut=zone.locator('.re-etiquette:visible').getByText('Début',{exact:true});await debut.press('Enter');
 eq(await zone.locator('[data-repere="1"]').textContent(),'Début');
 eq(await zone.locator('.station-rappel-progress').innerText(),'2 / 17 posées');
 await zone.locator('[data-verifier-rappel]').press('Enter');
 ok((await zone.locator('.station-rappel-form [role="status"]').innerText()).includes('2 sur 17'),'validation inchangée');
 await p.emulateMedia({media:'print'});
 eq(await zone.locator('.re-reserve:visible,.station-rappel-interactif:visible').count(),0);
 await p.emulateMedia({media:'screen'});
 await zone.locator('[data-reinitialiser-rappel]').press('Enter');
 eq(await zone.locator('.station-rappel-progress').innerText(),'0 / 17 posées');
 eq(await zone.locator('[data-repere="1"]').textContent(),'1');
 eq(await zone.locator('select[data-emplacement="17"]').inputValue(),'');
 eq(await zone.locator('[data-repere].station-repere-actif').count(),0);
 eq(await p.evaluate(()=>document.documentElement.scrollWidth),w);
 eq(errors.length,0);
 await p.close();
 }
}
await b.close();console.log({checks});})().catch(e=>{console.error(e);process.exit(1)});
