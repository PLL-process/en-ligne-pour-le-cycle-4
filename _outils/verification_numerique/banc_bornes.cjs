const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const assert=require('node:assert/strict');
const root=process.env.DEPOT_MISSION||path.resolve(__dirname,'../..');
const pages=require('./banc_bornes_manifest.json');
let checks=0,failures=[];
const decimales=x=>String(x).split('.')[1]?.length||0;
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
 try{
 for(const [file,fields] of Object.entries(pages))for(const width of [390,1280]){
  const p=await browser.newPage({offline:true,viewport:{width,height:1024},hasTouch:width===390});
  p.setDefaultTimeout(5000);
  const errors=[];p.on('pageerror',e=>errors.push(e.message));
  if(width===390)await p.addInitScript(()=>{if(top===self)try{sessionStorage.setItem('mission:suite','1')}catch{}});
  try{
   await p.goto(pathToFileURL(path.join(root,file)).href);
   for(const [id,spec] of Object.entries(fields)){
    try{
     if(width===390)await p.goto(pathToFileURL(path.join(root,file)).href+'#'+id);
     if(!(await p.locator('#'+id).isVisible()))await p.evaluate(async id=>{
      const vis=e=>e&&e.getClientRects().length;
      const x=document.getElementById(id);
      const section=x?.closest('.seance-panel[id],.seance-bloc[id]');
      const tab=document.querySelector('button[data-panel="'+section?.id+'"]');
      x?.closest('details')?.setAttribute('open','');
      if(vis(x))return;
      tab?.click();
      if(vis(x))return;
      const rails=()=>[...document.querySelectorAll('#msRail button')];
      for(let i=0;i<rails().length;i++){rails()[i]?.click();if(vis(x))return;}
     },id);
     const field=p.locator('#'+id);
     assert.equal(await field.isVisible(),true);checks++;
     assert.equal(await field.getAttribute('data-nombre-attendu'),spec.attendu);checks++;
     assert.equal(await field.getAttribute('data-nombre-marge'),spec.marge);checks++;
     const grp=await field.evaluate(e=>e.closest('[data-nombre-groupe]')?.dataset.nombreGroupe);
     if(grp){
      for(const c of await p.locator('[data-nombre-groupe="'+grp+'"] input[data-nombre-attendu]').all()){
       await c.fill(await c.getAttribute('data-nombre-attendu'));
      }
     }
     const msgId=(grp||id)+'-verdict-local';
     const button=p.locator('button[aria-controls="'+msgId+'"]'),verdict=p.locator('#'+msgId);
     assert.equal(await button.isVisible(),true);checks++;
     assert.ok((await button.boundingBox()).height>=44);checks++;
     const scale=10**Math.max(decimales(spec.attendu),decimales(spec.marge));
     const n=Math.round(Number(spec.attendu)*scale),d=Math.round(Number(spec.marge)*scale);
     const step=Number(await field.getAttribute('step'))||0;
     const outside=Math.max(step,1/scale);
     for(const [value,result] of [[(n-d)/scale,'juste'],[(n+d)/scale,'juste'],[(n-d)/scale-outside,'revoir'],[(n+d)/scale+outside,'revoir']]){
      await field.fill(String(value));
      if(width===390)await button.tap();else await button.press('Enter');
      const observed=await verdict.getAttribute('data-verdict');
      if(observed===result)checks++;
      else failures.push(file.split('/').pop()+'#'+id+' @'+width+' '+value+' : '+observed+' au lieu de '+result);
      const global=await field.evaluate((e,v)=>{
       if(typeof window.reponseNumeriqueDansMarge!=='function')return null;
       return window.reponseNumeriqueDansMarge(v,Number(e.dataset.nombreAttendu),Number(e.dataset.nombreMarge));
      },value);
      if(global!==null){
       if(global===(result==='juste'))checks++;
       else failures.push(id+' : comparaison commune incohérente pour '+value);
      }
     }
    }catch(e){failures.push(file.split('/').pop()+'#'+id+' @'+width+' : '+e.message);}
   }
   if(width===1280 && file.includes('C4.3-C4.6_station_alerte_cyclonique')){
    await p.evaluate(()=>{
     for(const id of ['a3_l1','a3_l2','a3_c1','a3_c3']){
      const f=document.getElementById(id);f.value=f.dataset.nombreAttendu;
     }
     document.getElementById('a3_exp').value='La grandeur varie de façon continue, mais le convertisseur donne des paliers.';
    });
    for(const [v,score] of [['0.16','5 / 5'],['0.17','4 / 5']]){
     await p.evaluate(v=>{
      document.getElementById('a3_c2').value=v;
      document.querySelector('button[data-check="3"]').click();
     },v);
     assert.ok((await p.locator('#fb3').innerText()).startsWith(score));checks++;
    }
   }
   if(width===1280 && file.includes('C7.3_boitier-de-la-station')){
    for(const [v,classe] of [['1,63','ok'],['1,62','ko']]){
     const f=p.locator('#rel1');await f.fill(v);
     await p.locator('button[data-check="0"]').click();
     assert.equal(await f.evaluate((e,c)=>e.classList.contains(c),classe),true);checks++;
    }
   }
   assert.deepEqual(errors,[]);checks++;
  }catch(e){failures.push(file+' @'+width+' : '+e.message);}
  finally{await p.close();}
 }
 }finally{await browser.close();}
 console.log({pages:Object.keys(pages).length,checks,failures:failures.length});
 for(const failure of failures)console.error(failure);
 if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1);});
