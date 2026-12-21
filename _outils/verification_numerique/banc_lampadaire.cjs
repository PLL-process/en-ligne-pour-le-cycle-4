const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');const assert=require('node:assert/strict');
let n=0;const eq=(a,b)=>{assert.equal(a,b);n++};const oui=(v)=>{assert.ok(v);n++};
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
for(const w of [390,768,1024,1280])for(const mission of [false,true]){
 const p=await b.newPage({offline:true,viewport:{width:w,height:1024},hasTouch:w<=1024});const errors=[];p.on('pageerror',e=>errors.push(e.message));
 if(mission)await p.addInitScript(()=>sessionStorage.setItem('mission:suite','1'));
 await p.goto(pathToFileURL(process.argv[2]).href+'#e1_7');
 const x=p.locator('#e1_7');await x.waitFor({timeout:5000});
 const v=p.locator('button[aria-controls="e1_7-verdict-local"]'),s=p.locator('#e1_7-verdict-local');
 const tap=async()=>{if(w<=1024)await v.tap();else await v.press('Enter');};
 const progress=()=>p.evaluate(()=>JSON.stringify(window.__valid));
 const avant=await progress();
 await tap();eq(await s.getAttribute('data-verdict'),'vide');
 await x.fill('29');await tap();eq(await s.getAttribute('data-verdict'),'revoir');oui(!(await s.innerText()).includes('30'));
 await x.fill('30');eq(await s.innerText(),'');await tap();eq(await s.innerText(),'✓ Correct : 30 lux.');
 eq(await progress(),avant);eq(await x.inputValue(),'30');
 await x.fill('31');await tap();eq(await s.getAttribute('data-verdict'),'revoir');
 if(mission) eq(await p.evaluate(()=>document.documentElement._mission.ecran().id),'act1#1.0');
 else oui(await p.locator('#act1 [data-check="1"]').isVisible());
 eq(await p.evaluate(()=>document.documentElement.scrollWidth),w);
 eq(errors.length,0);
 await p.emulateMedia({media:'print'});eq(await v.isVisible(),false);
 await p.close();
}
await b.close();console.log(n+' contrôles réussis, 8 scénarios.');})().catch(e=>{console.error(e);process.exit(1)});
