const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert=require('node:assert/strict'),fs=require('node:fs');const {pathToFileURL}=require('node:url');
// Depuis la racine du dépôt. --tous inclut le FAST du thème 3 une fois le lot fusionné.
let checks=0;const eq=(a,b)=>{assert.equal(a,b);checks++};const yes=(a,msg)=>{assert.ok(a,msg);checks++};
(async()=>{let b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
const lignes=[
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/interacteurs-pieuvre/atelier_5e_interacteurs-pieuvre.html",
    "#pv_5e_e3",
    "",
    3
  ],
  [
    "theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/5e/5e_C2.1/sequence_5e_C2_shenzhen_station_velos.html",
    "#bac_a",
    "bac_a_hg",
    1
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_4e_exigences-sysml.html",
    "#rc_exigences_4e",
    "rc_exigences_4e__cdcf_0_2",
    1
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.1/sequence_4e_C7_jardin-conception.html",
    "#incruste-fa-4e-jardin-conception",
    "",
    1
  ]
];
for(const [f,a,k] of lignes.filter(r=>process.argv.includes('--tous') || r[0].startsWith('theme-1-'))){
 for(const w of [390,1280]){
  const p=await b.newPage({viewport:{width:w,height:900},hasTouch:w===390,offline:true}); const errs=[];p.on('pageerror',e=>errs.push(e.message));
  const l=p.locator(a);
  await p.goto(pathToFileURL(f).href+a);
  const c=k?l.locator('[data-reserve-cible="'+k+'"]'):l.locator('.sac-case').first();
  const touch=async q=>{if(w===390)await q.tap({timeout:4000});else{await q.focus();await p.keyboard.press('Enter');}};
  const find=v=>l.locator(k?'.re-etiquette:visible':'.sac-lab:visible').getByText(v,{exact:true});
  yes(await c.isVisible(),a+' cases');
  if(k){
   const old=p.locator('#'+k);eq(await old.inputValue(),'');
   if(a==='#bac_a')eq(await l.locator('.re-banque').getAttribute('hidden'),'');
   await touch(c);
   const opts=await old.locator('option[value]:not([value=""])').evaluateAll(nodes=>nodes.map(x=>[x.value,x.textContent.trim().replace(/\s+/g,' ')]));
   await touch(find(opts.at(-1)[1]));eq(await old.inputValue(),opts.at(-1)[0]);
   if(a==='#bac_a')eq(await l.locator('.re-banque').getAttribute('hidden'),'');
   await touch(c);await touch(find(opts[1][1]));eq(await old.inputValue(),opts[1][0]);
   yes((await c.innerText()).includes(opts[1][1]),a+' affichage');
   if(a==='#bac_a'){
    await touch(l.getByRole('button',{name:'Voir les propositions'}));
    await touch(find(opts.at(-1)[1]));await touch(c);eq(await old.inputValue(),opts.at(-1)[0]);
    await touch(l.getByRole('button',{name:'Masquer les propositions'}));
    await p.locator('[data-bac="a"].bac-verifier').click();
    yes(await p.locator('#'+k+'_verdict').isVisible(),a+' retour');
   }
  }else{
   const wrong=a.includes('jardin')?'une deuxième électrovanne':'la chaîne';
   const good=a.includes('jardin')?"le capteur de niveau d'eau":'les enfants';
   await touch(c);await touch(find(wrong));
   yes((await c.getAttribute('aria-label')).includes(wrong),a+' faux');
   await touch(c);await touch(find(good));
   yes((await c.getAttribute('aria-label')).includes(good),a+' juste');
  }
  eq(errs.length,0);eq(await p.evaluate(()=>document.documentElement.scrollWidth),w);
  await p.emulateMedia({media:'print'});
  eq(await l.locator(k?'.re-reserve:visible':'.sac-reserve:visible').count(),0);
  await p.close();
 }
}
await b.close();console.log(checks+' contrôles');})().catch(e=>{console.error(e);process.exit(1)});

