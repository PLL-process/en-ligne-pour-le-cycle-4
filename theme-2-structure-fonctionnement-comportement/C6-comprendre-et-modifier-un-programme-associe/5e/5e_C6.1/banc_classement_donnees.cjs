const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');const fs=require('node:fs');const assert=require('node:assert/strict');
const dir=process.env.STATION_DIR||__dirname;let checks=0;
function ok(v,s){assert.ok(v,s);checks++}function eq(a,b){assert.equal(a,b);checks++}
(async()=>{let b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
for(const f of fs.readdirSync(dir).filter(x=>x==='sequence_5e_C6.1-C6.3_programmer_lampadaire.html')){
 for(const w of [390,768,1024,1280])for(const mission of [false,true]){
 console.log(f,w,mission);
 const p=await b.newPage({offline:true,viewport:{width:w,height:1024},hasTouch:w<=1024});const errors=[];p.setDefaultTimeout(4500);p.on('pageerror',e=>errors.push(e.message));
 if(mission)await p.addInitScript(()=>sessionStorage.setItem('mission:suite','1'));
 await p.goto(pathToFileURL(dir+'/'+f).href+'#classement-donnees-lampadaire');
 const g=p.locator('#classement-donnees-lampadaire');
 const cells=g.locator('.donnees-assoc-case');const labs=g.locator('.donnees-assoc-etiquette');
 await cells.first().waitFor();
 eq(await cells.count(),6);eq(await labs.count(),3);
 eq(await g.locator('.donnees-assoc-compteur').innerText(),'0 / 6 posées');
 const toucher=async x=>{await x.scrollIntoViewIfNeeded();if(w<=1024)await x.tap();else await x.press('Enter');};
 await toucher(labs.getByText('Entrée mesurée',{exact:true}));await toucher(cells.nth(0));
 await toucher(cells.nth(1));await toucher(labs.getByText('Entrée mesurée',{exact:true}));
 eq(await g.locator('.donnees-assoc-compteur').innerText(),'2 / 6 posées');
 eq(await g.locator('input[name=e1_1]:checked').inputValue(),'donnée UTILISÉE (entrée)');
 eq(await g.locator('input[name=e1_2]:checked').inputValue(),'donnée UTILISÉE (entrée)');
 await toucher(cells.nth(1));await toucher(g.getByRole('button',{name:'Retirer l’étiquette'}));
 eq(await g.locator('input[name=e1_2]:checked').count(),0);
 await toucher(cells.nth(0));await toucher(labs.getByText('Paramètre réglable',{exact:true}));
 eq(await g.locator('input[name=e1_1]:checked').inputValue(),'paramètre réglable');
 await p.waitForFunction(()=>JSON.parse(localStorage.getItem('seq_5e_C6.1-C6.3_programmer_lampadaire')||'{}').inputs?.e1_1==='paramètre réglable');
 await p.reload();await cells.first().waitFor();
 eq(await g.locator('input[name=e1_1]:checked').inputValue(),'paramètre réglable');
 eq(await g.locator('.donnees-assoc-compteur').innerText(),'1 / 6 posées');
 ok(await cells.first().innerText().then(x=>x.includes('Paramètre réglable')),'rendu de la réponse restaurée');
 eq(await p.evaluate(()=>document.documentElement.scrollWidth),w);
 eq(errors.length,0);
 await p.emulateMedia({media:'print'});
 eq(await g.locator('.donnees-assoc-reserve:visible').count(),0);
 if(!mission)ok(await g.getByText('La luminosité mesurée par le capteur',{exact:false}).first().isVisible(),'question originale imprimable');
 await p.emulateMedia({media:'screen'});
 if(!mission){
  const correction=p.locator('#act1 [data-check="1"]');await correction.press('Enter');
  ok((await p.locator('#fb1').textContent()).trim().length>0,'vérificateur d’origine');
  eq(await p.locator('#e1_7').count(),1);
  if(w===390||w===1280){
  }
 }
 await p.close();
 }
}
await b.close();console.log({checks});})().catch(e=>{console.error(e);process.exit(1)});
