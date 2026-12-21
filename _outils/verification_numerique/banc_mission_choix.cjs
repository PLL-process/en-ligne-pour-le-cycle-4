const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');const path=require('node:path');const depot=process.env.DEPOT_MISSION||path.resolve(__dirname,'../..');const fs=require('node:fs');const assert=require('node:assert/strict');
const rows=require('./banc_supplement_manifest.json').choix;
let checks=0;function eq(a,b){assert.deepEqual(a,b);checks++}function ok(x,msg){assert.ok(x,msg);checks++}
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
for(const [f,keys] of Object.entries(rows))for(const width of [390,1280]){
 const page=await b.newPage({offline:true,viewport:{width,height:950},hasTouch:width===390});let errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.addInitScript(()=>{if(top===self)try{sessionStorage.setItem('mission:suite','1')}catch{}});
 const root=depot;
 await page.goto(pathToFileURL(root+'/'+f).href);
 const exact=await page.evaluate(keys=>Object.entries(keys).filter(([id,val])=>window.document.documentElement._mission.cle(document.getElementById(id))===val).length,keys);
 eq(exact,Object.keys(keys).length);
 const present=await page.evaluate(async keys=>{
  const m=document.documentElement._mission;const cfg=m.gabarit();
  const vis=e=>e&&e.getClientRects().length>0;
  let p=[];
  const tabs=cfg.T?[...document.querySelectorAll(cfg.T)]:[];
  for(const tab of [null,...tabs]){
   if(tab){tab.click();await new Promise(r=>setTimeout(r,40));}
   const rails=()=>[...document.querySelectorAll('#msRail button')];
   for(let i=0;i<rails().length;i++){
    rails()[i]?.click();
    if(vis(document.getElementById('msVerif'))) for(const key of Object.keys(keys))if(vis(document.getElementById(key)))p.push(key);
   }
  }
  return [...new Set(p)].sort();
 },keys);
 eq(present,Object.keys(keys).sort());
 const id=Object.keys(keys)[0];const a=page.locator('#'+id);const check=page.locator('#msVerif');
 // Remettre à l'écran le premier champ corrigé, et exercer le vrai bouton avec un choix erroné puis exact.
 await page.evaluate(async id=>{
  const m=document.documentElement._mission,cfg=m.gabarit(),vis=e=>e&&e.getClientRects().length>0;
  const tabs=cfg.T?[...document.querySelectorAll(cfg.T)]:[];
  for(const t of [null,...tabs]){if(t){t.click();await new Promise(r=>setTimeout(r,40));}
   const rail=()=>[...document.querySelectorAll('#msRail button')];
   for(let i=0;i<rail().length;i++){rail()[i]?.click();if(vis(document.getElementById(id)))return;}
  }
 },id);
 const fieldInfo=await a.evaluate(el=>({sel:el.tagName==='SELECT',options:(el.tagName==='SELECT'?[...el.options]:[...el.querySelectorAll('input[type=radio]')]).map(x=>x.value).filter(Boolean)}));
 const set=async val=>fieldInfo.sel? a.selectOption(val):a.locator('input[type=radio]').evaluateAll((rs,v)=>rs.find(r=>r.value===v).click(),val);
 await set(fieldInfo.options.find(x=>x!==keys[id]));await check.click();ok((await page.locator('.ms-retour:visible').first().textContent()).includes('Pas encore.'),'retour faux');
 await check.locator(':scope:not([aria-disabled])').waitFor();
 await set(keys[id]);await check.click();ok((await page.locator('.ms-retour:visible').first().textContent()).includes('Tout est juste'),'retour exact');
 eq(errors,[]);await page.close();
 console.log(f.split('/').pop(),width,exact);
}
await b.close();console.log({checks});})().catch(e=>{console.error(e);process.exit(1)});
