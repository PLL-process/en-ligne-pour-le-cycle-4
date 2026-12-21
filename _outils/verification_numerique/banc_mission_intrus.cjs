const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');const path=require('node:path');const depot=process.env.DEPOT_MISSION||path.resolve(__dirname,'../..');const assert=require('node:assert/strict');
let checks=0;function eq(a,b){assert.deepEqual(a,b);checks++}function ok(x,msg){assert.ok(x,msg);checks++}
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
for(const width of [390,1024,1280])for(const mission of [false,true]){
 const p=await b.newPage({offline:true,viewport:{width,height:950},hasTouch:width<=1024});let errors=[];p.on('pageerror',e=>errors.push(e.message));
 if(mission)await p.addInitScript(()=>{if(top===self)try{sessionStorage.setItem('mission:suite','1')}catch{}});
 await p.goto(pathToFileURL(path.join(depot,'theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.1/sequence_3e_C4.1-C4.2_energie_station.html')).href+'#i1_a');
 const a=p.locator('#i1_a'), autre=p.locator('#i1_b'), verifier=p.locator('#verifierIntrus'), v=p.locator('#verdictIntrus');
 for(const el of [a,autre,verifier])ok(await el.isVisible(),'contrôles dans le même écran');
 const choisir=async (g,val)=>g.locator('input').evaluateAll((rs,v)=>rs.find(r=>r.value===v).click(),val);
 await verifier.click();ok((await v.innerText()).includes('Choisis deux éléments avant'));
 await choisir(a,"l'ampoule");await choisir(autre,"l'ampoule");await verifier.click();ok((await v.innerText()).includes('différents'));
 await choisir(a,'la batterie 12 V');await choisir(autre,"l'ampoule");await verifier.click();ok((await v.innerText()).startsWith('À revoir'));
 for(const [x,y] of [["l'ampoule",'le haut-parleur'],['le haut-parleur',"l'ampoule"]]){await choisir(a,x);await choisir(autre,y);await verifier.click();ok((await v.innerText()).startsWith('✓ Correct'));}
 eq(errors,[]);await p.close();
}
await b.close();console.log({checks});})().catch(e=>{console.error(e);process.exit(1)});
