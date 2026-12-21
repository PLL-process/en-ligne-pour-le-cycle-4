const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');const fs=require('node:fs');const assert=require('node:assert/strict');
const path=require('node:path');
const depot=process.env.AIDE_DEPOT||path.resolve(__dirname,'../../..');
const lignes=JSON.parse(fs.readFileSync(path.join(__dirname,'banc_aide_progressive_manifest.json'))).map(l=>[depot,...l]);
let checks=0;const eq=(a,b)=>{assert.equal(a,b);checks++};const yes=(a,m)=>{assert.ok(a,m);checks++};
(async()=>{let b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
async function check([base,file,id,type],w,mission){
 const p=await b.newPage({offline:true,viewport:{width:w,height:1024},hasTouch:w<=1024});
 const errors=[];p.setDefaultTimeout(4000);p.on('pageerror',e=>errors.push(e.message));
 if(mission)await p.addInitScript(()=>sessionStorage.setItem('mission:suite','1'));
 try{
 await p.goto(pathToFileURL(base+'/'+file).href+'#'+id);
 const zone=p.locator('#'+id);await zone.evaluate(e=>{for(let x=e;x;x=x.parentElement)if(x.tagName==='DETAILS')x.open=true});
 const panel=zone.locator('.etq-aide-progressive').first();
 await panel.waitFor();
 const t=panel.locator(':scope > summary'), suite=panel.locator('.etq-aide-suite');
 eq(await t.innerText(),'Besoin d’un indice ?');
 eq(await panel.locator('.etq-aide-repere').isVisible(),false);
 const champs=zone.locator('select,input[type=radio]');
 const signature=()=>champs.evaluateAll(a=>a.map(x=>x.type==='radio'?x.checked:x.value).join('|'));
 const avant=await signature();
 if(w===390)await t.tap();else await t.press('Enter');
 yes(await panel.locator('.etq-aide-repere').isVisible(),'niveau 1 visible');
 eq(await panel.locator('.etq-aide-question').isVisible(),false);
 const premier=await panel.locator('.etq-aide-question').textContent();
 await suite.locator('summary').press('Enter');
 yes(await panel.locator('.etq-aide-question').isVisible(),'niveau 2 sur action');
 eq(await signature(),avant);
 if(['cdc','donnees','organes'].includes(type)){
  const cible=zone.locator(type==='cdc'?'.re-cible:visible':type==='donnees'?'.donnees-assoc-case:visible':'.station-assoc-case:visible').first();
  await cible.evaluate(e=>e.scrollIntoView({block:'center',behavior:'instant'}));await cible.press('Enter');
  eq(await suite.evaluate(e=>e.open),false);
  if(type!=='cdc') yes((await panel.locator('.etq-aide-question').textContent())!==premier,'indice de la case');
  eq(await signature(),avant);
 }
 eq(errors.length,0);
 await p.emulateMedia({media:'print'});
 eq(await panel.isVisible(),false);
 }catch(e){throw Error(file+'#'+id+' @'+w+' '+(mission?'mission ':'')+e.message.split('\n')[0]);}finally{await p.close()}
}
let outcomes=[];let list=lignes.flatMap(row=>[390,1280].map(w=>[row,w,false]));
list.push(...lignes.filter(([,f,,t])=>t==='organes'||t==='donnees'||f.includes('jardin_connecte.html')||f.includes('hangzhou_borne.html')).map(row=>[row,390,true]));
for(let i=0;i<list.length;i+=7){const a=await Promise.allSettled(list.slice(i,i+7).map(([row,w,m])=>check(row,w,m)));for(const e of a)if(e.status==='rejected'){outcomes.push(e.reason.message);console.log('ÉCHEC',e.reason.message);}if(i%21===0)console.log('Scénarios',i+a.length,'sur',list.length);}
await b.close();console.log({assertions:checks,scenarios:list.length,echecs:outcomes.length});if(outcomes.length)process.exitCode=1;})().catch(e=>{console.error(e);process.exit(1)});
