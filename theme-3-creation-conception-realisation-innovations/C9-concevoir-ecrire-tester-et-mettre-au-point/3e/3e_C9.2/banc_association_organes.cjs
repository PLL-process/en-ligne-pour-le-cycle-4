const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');const fs=require('node:fs');const assert=require('node:assert/strict');
const dir=process.env.STATION_DIR||__dirname;let checks=0;
function ok(v,s){assert.ok(v,s);checks++}function eq(a,b){assert.equal(a,b);checks++}
(async()=>{let b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
for(const f of fs.readdirSync(dir).filter(x=>x==='sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html'||x.endsWith('station_1_besoin-et-algorithme.html'))){
 for(const w of [390,768,1024,1280])for(const mission of [false,true]){
 console.log(f,w,mission);
 const p=await b.newPage({offline:true,viewport:{width:w,height:1024},hasTouch:w<=1024});const errors=[];p.setDefaultTimeout(4500);p.on('pageerror',e=>errors.push(e.message));
 if(mission)await p.addInitScript(()=>sessionStorage.setItem('mission:suite','1'));
 await p.goto(pathToFileURL(dir+'/'+f).href+'#association-organes-station');
 const g=p.locator('#association-organes-station');
 const cells=g.locator('.station-assoc-case');const labs=g.locator('.station-assoc-etiquette');
 await cells.first().waitFor();
 eq(await cells.count(),6);eq(await labs.count(),4);
 eq(await g.locator('.station-assoc-compteur').innerText(),'0 / 6 posées');
 const toucher=async x=>{await x.scrollIntoViewIfNeeded();if(w<=1024)await x.tap();else await x.press('Enter');};
 await toucher(labs.getByText('Acquérir',{exact:true}));await toucher(cells.nth(0));
 await toucher(cells.nth(1));await toucher(labs.getByText('Acquérir',{exact:true}));
 eq(await g.locator('.station-assoc-compteur').innerText(),'2 / 6 posées');
 eq(await g.locator('input[name=a1_1]:checked').inputValue(),'Acquérir');
 eq(await g.locator('input[name=a1_2]:checked').inputValue(),'Acquérir');
 await toucher(cells.nth(1));await toucher(g.getByRole('button',{name:'Retirer l’étiquette'}));
 eq(await g.locator('input[name=a1_2]:checked').count(),0);
 await toucher(cells.nth(0));await toucher(labs.getByText('Alimenter',{exact:true}));
 eq(await g.locator('input[name=a1_1]:checked').inputValue(),'Alimenter');
 await p.waitForFunction(()=>JSON.parse(localStorage.getItem('seq_3eC92-3eC83_station-alerte')||'{}').radios?.a1_1==='Alimenter');
 await p.reload();await cells.first().waitFor();
 eq(await g.locator('input[name=a1_1]:checked').inputValue(),'Alimenter');
 eq(await g.locator('.station-assoc-compteur').innerText(),'1 / 6 posées');
 ok(await cells.first().innerText().then(x=>x.includes('Alimenter')),'rendu de la réponse restaurée');
 eq(await p.evaluate(()=>document.documentElement.scrollWidth),w);
 eq(errors.length,0);
 await p.emulateMedia({media:'print'});
 eq(await g.locator('.station-assoc-reserve:visible').count(),0);
 if(!mission)ok(await g.getByText('À quelle fonction appartient le potentiomètre',{exact:false}).first().isVisible(),'question originale imprimable');
 await p.emulateMedia({media:'screen'});
 if(!mission){
  const correction=p.locator('#act1 [data-check="1"]');await correction.press('Enter');
  ok((await p.locator('#fb1').textContent()).trim().length>0,'vérificateur d’origine');
  eq(await p.locator('#a1_just').count(),1);
  if(w===390||w===1280){
  }
 }
 await p.close();
 }
}
await b.close();console.log({checks});})().catch(e=>{console.error(e);process.exit(1)});
