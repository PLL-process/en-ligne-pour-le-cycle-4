const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');const path=require('node:path');const depot=process.env.DEPOT_MISSION||path.resolve(__dirname,'../..');const fs=require('node:fs');const assert=require('node:assert/strict');
const rows=require('./banc_supplement_manifest.json').cases;
let checks=0;const eq=(a,b)=>{assert.deepEqual(a,b);checks++};
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
for(const [f,map] of Object.entries(rows))for(const width of [390,1280]){
 const page=await b.newPage({offline:true,viewport:{width,height:950},hasTouch:width===390});let errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.addInitScript(()=>{if(top===self)try{sessionStorage.setItem('mission:suite','1')}catch{}});
 await page.goto(pathToFileURL(depot+'/'+f).href);
 for(const [name,att] of Object.entries(map)){
  const found=await page.evaluate(async name=>{
   const m=document.documentElement._mission,cfg=m.gabarit(),vis=e=>e&&e.getClientRects().length>0;
   const tabs=cfg.T?[...document.querySelectorAll(cfg.T)]:[];
   for(const t of [null,...tabs]){
    if(t){t.click();await new Promise(r=>setTimeout(r,40));}
    const rail=()=>[...document.querySelectorAll('#msRail button')];
    for(let i=0;i<rail().length;i++){
     rail()[i]?.click(); if(vis(document.querySelector('[data-verifier-cases="'+CSS.escape(name)+'"]')))return true;
    }
   }return false;
  },name);
  eq(found,true);
  const x=page.locator('input[type=checkbox][name="'+name+'"]');
  const g=page.locator('[data-verifier-cases="'+name+'"]');
  const statut=page.locator('#'+name+'-verdict-local');
  for(const a of await x.all())if(await a.isChecked())await a.uncheck();
  await g.click();eq(await statut.getAttribute('data-verdict'),'vide');
  let faux=await x.evaluateAll((els,att)=>els.find(e=>!att.includes(e.value))?.value,att);
  if(faux){await x.locator('xpath=self::input[@value="'+faux+'"]').check();await g.click();eq(await statut.getAttribute('data-verdict'),'revoir');}
  for(const a of await x.all()){
   const val=await a.getAttribute('value');
   await a.setChecked(att.includes(val));
  }
  await g.click();eq(await statut.getAttribute('data-verdict'),'juste');
  await pPrint(page,g);
 }
 eq(errors,[]);await page.close();
}
async function pPrint(p,g){await p.emulateMedia({media:'print'});eq(await g.isVisible(),false);await p.emulateMedia({media:'screen'});}
await b.close();console.log({checks});})().catch(e=>{console.error(e);process.exit(1)});
