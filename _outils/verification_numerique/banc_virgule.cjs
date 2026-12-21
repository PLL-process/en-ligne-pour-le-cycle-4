const {chromium,devices}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const assert=require('node:assert/strict');
const pagePath=process.argv[2]||path.resolve(__dirname,'../../theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html');
const fields=[
 {id:'a3_c2',tab:3,virgule:'0,16',point:'0.16',dehors:'0,17'},
 {id:'a7_5',tab:7,virgule:'8,1',point:'8.1',dehors:'8,2'},
];
const suite=[
 ['touches','virgule','juste'],['insertion','virgule','juste'],
 ['touches','point','juste'],['touches','dehors','revoir'],
 ['insertion','','vide'],['insertion','0,16 puis 17','format'],['insertion','0,1.6','format'],
];
let success=0,failures=[];
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
 try{
 for(const f of fields)for(const locale of ['fr-FR','en-US'])for(const width of [390,1280]){
  const opts=width===390?{...devices['Pixel 7'],viewport:{width,height:900}}:{viewport:{width,height:1000}};
  const p=await b.newPage({...opts,locale,offline:true});
  p.setDefaultTimeout(4500);
  const errors=[];p.on('pageerror',e=>errors.push(e.message));
  if(width===390)await p.addInitScript(()=>{if(top===self)try{sessionStorage.setItem('mission:suite','1')}catch{}});
  try{
   await p.goto(pathToFileURL(pagePath).href+'#'+f.id);
   await p.evaluate(id=>{
    const el=document.getElementById(id);
    const vis=e=>e&&e.getClientRects().length;
    if(vis(el))return;
    const sect=el.closest('.seance-panel[id],.seance-bloc[id]');
    document.querySelector('button[data-panel="'+sect?.id+'"]')?.click();
    const rail=()=>[...document.querySelectorAll('#msRail button')];
    for(let i=0;!vis(el)&&i<rail().length;i++)rail()[i]?.click();
   },f.id);
   const x=p.locator('#'+f.id);
   assert.equal(await x.isVisible(),true);success++;
   const btn=p.locator('button[aria-controls="'+f.id+'-verdict-local"]'), status=p.locator('#'+f.id+'-verdict-local');
   assert.ok(await btn.isVisible());success++;
   for(const [kind,key,result] of suite){
    const value=f[key]??key;
    await x.fill('');await x.focus();
    if(kind==='insertion'){if(value)await p.keyboard.insertText(value);}
    else await x.pressSequentially(value);
    const saved=await x.inputValue();
    if(saved===value)success++;
    else failures.push(f.id+' '+locale+' '+width+' '+kind+' : '+JSON.stringify(value)+' altéré en '+JSON.stringify(saved));
    assert.equal(await status.innerText(),'');success++;
    if(width===390)await btn.tap();else await btn.press('Enter');
    const verdict=await status.getAttribute('data-verdict');
    if(verdict===result)success++;
    else failures.push(f.id+' '+locale+' '+width+' '+kind+' : '+JSON.stringify(value)+' → '+verdict+' au lieu de '+result);
   }
   assert.equal(await x.getAttribute('inputmode'),'decimal');success++;
   assert.ok((await btn.boundingBox()).height>=44);success++;
   assert.deepEqual(errors,[]);success++;
   if(width===1280){
    // Garde le vérificateur de l'activité : bonne borne, saisie hors marge, format invalide.
    await p.evaluate(({id,tab})=>{
     const champs=tab===3?['a3_l1','a3_l2','a3_c1','a3_c3']:['a7_4'];
     for(const k of champs){const x=document.getElementById(k);x.value=x.dataset.nombreAttendu;}
     if(tab===3)document.getElementById('a3_exp').value='Les valeurs continues sont converties en paliers.';
     document.getElementById(id).value='';
    },f);
    const noter=async v=>p.evaluate(({id,tab,v})=>{
     document.getElementById(id).value=v;
     document.querySelector('button[data-check="'+tab+'"]').click();
     return Number(document.getElementById('fb'+tab).textContent.split(' / ')[0]);
    },{...f,v});
    const note=await noter(f.virgule);
    assert.equal(await noter(f.point),note);success++;
    assert.equal(await noter(f.dehors),note-1);success++;
    assert.equal(await noter(f.virgule+'texte'),note-1);success++;
   }
  }catch(e){failures.push(f.id+' '+locale+' '+width+' : '+e.message);}
  finally{await p.close();}
 }
 }finally{await b.close();}
 console.log({scenarios:8,success,failures:failures.length});
 for(const f of failures)console.error(f);
 if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1);});
