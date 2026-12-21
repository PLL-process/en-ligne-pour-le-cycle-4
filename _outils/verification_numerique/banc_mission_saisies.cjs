const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');const path=require('node:path');const depot=process.env.DEPOT_MISSION||path.resolve(__dirname,'../..');const fs=require('node:fs');const assert=require('node:assert/strict');
let checks=0;function eq(a,b){assert.equal(a,b);checks++}function ok(a,b){assert.ok(a,b);checks++}
const rows=Object.entries(require('./banc_supplement_manifest.json').saisies).flatMap(([f,g])=>Object.entries(g).map(([id,v])=>[depot,f,id,v]));
(async()=>{let b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
async function active(page,file,id){
 return page.evaluate(async({file,id})=>{
 const visible=e=>e&&e.getClientRects().length>0;
 const champ=()=>document.getElementById(id);
 if(visible(champ()))return true;
 const di=champ()?.closest('details');
 if(di)di.open=true;
 if(visible(champ()))return true;
 const sect=champ()?.closest('.seance-panel[id],.seance-bloc[id]');
 const ong=document.querySelector('button[data-panel="'+sect?.id+'"]');
 ong?.click();
 if(file.includes('_station_1_')&&id.startsWith('a2_s')){
   location.hash='rappel-algorigramme';await new Promise(r=>setTimeout(r,150));
 }
 const rails=()=>[...document.querySelectorAll('#msRail button')];
 for(let i=0;i<rails().length;i++){
   rails()[i]?.click(); if(visible(champ()))return true;
 }
 return visible(champ());
 },{file,id});
}
async function verifier([r,file,id,att],w,mission){
 const p=await b.newPage({offline:true,viewport:{width:w,height:1024},hasTouch:w<=1024});
 p.setDefaultTimeout(4500);const errors=[];p.on('pageerror',e=>errors.push(e.message));
 if(mission)await p.addInitScript(()=>{if(top===self)try{sessionStorage.setItem('mission:suite','1')}catch{}});
 try{
 await p.goto(pathToFileURL(r+'/'+file).href+'#'+(mission && file.includes('_station_1_') && id.startsWith('a2_s')?'rappel-algorigramme':id));
 if(!(await p.locator('#'+id).isVisible())) await active(p,file,id);
 let f=p.locator('#'+id);
 ok(await f.isVisible(),'champ visible');
 const grp=await f.evaluate(e=>e.closest('[data-nombre-groupe]')?.dataset.nombreGroupe);
 const msgId=(grp||id)+'-verdict-local',v=p.locator('button[aria-controls="'+msgId+'"]'),s=p.locator('#'+msgId);
 ok(await v.isVisible(),'bouton visible avec le champ');
 const before=await p.evaluate(()=>JSON.stringify(window.__valid));
 const tap=async()=>{if(w<=1024)await v.tap();else await v.press('Enter');};
 await tap();eq(await s.getAttribute('data-verdict'),'vide');
 if(grp){
   const all=p.locator('[data-nombre-groupe="'+grp+'"] input[data-nombre-attendu]');
   for(const c of await all.all())await c.fill(await c.getAttribute('data-nombre-attendu'));
 }
 let expected=Number(att.attendu),delta=Number(att.marge||0);
 let incorrect=expected + 2 + delta;
 await f.fill(String(incorrect));await tap();eq(await s.getAttribute('data-verdict'),'revoir');
 await f.fill(att.attendu.replace('.',','));eq(await s.innerText(),'');await tap();eq(await s.getAttribute('data-verdict'),'juste');
 eq(await p.evaluate(()=>JSON.stringify(window.__valid)),before);
 eq(await p.evaluate(()=>document.documentElement.scrollWidth),w);
 eq(errors.length,0);
 await p.emulateMedia({media:'print'});eq(await v.isVisible(),false);
 }catch(e){throw Error(file.split('/').pop()+'#'+id+' @'+w+' '+(mission?'mission ':'' )+e.stack);}finally{await p.close()}
}
let list=rows.flatMap(row=>[[row,390,true],[row,1024,true],[row,1280,false]]);
let errors=[];
for(let i=0;i<list.length;i+=6){
 for(const e of await Promise.allSettled(list.slice(i,i+6).map(([r,w,m])=>verifier(r,w,m))))if(e.status==='rejected'){errors.push(e.reason.message);console.log('ÉCHEC',e.reason.message);}
}
await b.close();console.log({scenarios:list.length,checks,errors:errors.length});if(errors.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
