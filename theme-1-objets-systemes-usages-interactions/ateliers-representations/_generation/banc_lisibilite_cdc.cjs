// Depuis la racine du dépôt avec Playwright/Chromium, facultativement CHROME_PATH et PLAYWRIGHT_MODULE.
const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert=require('node:assert/strict');const {pathToFileURL}=require('node:url');
const root=process.cwd();
const rows=[
  [
    "theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.1/sequence_4e_C2_hangzhou_borne.html",
    "rc_hangzhou_4e",
    9
  ],
  [
    "theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/3e/3e_C3.1/sequence_3e_C3.1-C3.4_shenzhen.html",
    "rc_shenzhen_3e",
    5
  ],
  [
    "theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/3e/3e_C3.1/sequence_3e_C3.1-C3.4_shenzhen.html",
    "ex_3e_e5",
    5
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_3e_representations.html",
    "ex_3e_e4",
    10
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_3e_representations.html",
    "ex_3e_e5",
    5
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_3e_representations.html",
    "fa_3e_e7",
    9
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_4e_representations.html",
    "pv_4e_e6",
    22
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_4e_representations.html",
    "ex_4e_e3",
    8
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_3e_exigences-sysml.html",
    "rc_exigences_3e",
    9
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_3e_exigences-sysml.html",
    "ex_3e_e4",
    10
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_3e_exigences-sysml.html",
    "ex_3e_e5",
    5
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_4e_exigences-sysml.html",
    "rc_exigences_4e",
    9
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_4e_exigences-sysml.html",
    "ex_4e_e3",
    8
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/atelier_3e_fast.html",
    "fa_3e_e7",
    9
  ],
  [
    "theme-1-objets-systemes-usages-interactions/ateliers-representations/interacteurs-pieuvre/atelier_4e_interacteurs-pieuvre.html",
    "pv_4e_e6",
    22
  ],
  [
    "theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1/sequence_4e_C4.1-C4.9_jardin_connecte.html",
    "pv_4e_e6",
    22
  ],
  [
    "theme-2-structure-fonctionnement-comportement/C6-comprendre-et-modifier-un-programme-associe/4e/4e_C6.2/sequence-jardin-connecte-arrosage-automatique.html",
    "rc_arrosage_4e",
    5
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.1/sequence_3e_C7_capteur-confort-ny.html",
    "rc_capteur_confort_3e",
    5
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.3/sequence_3e_C7.3_boitier-de-la-station.html",
    "rc_boitier_3e",
    9
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.5/sequence_3e_C7.5_station-a-equiper.html",
    "rc_station_equiper_3e",
    9
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.7/sequence_3e_C7.7_produire-le-boitier.html",
    "rc_produire_boitier_3e",
    5
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.1/sequence_4e_C7_jardin-conception.html",
    "rc_jardin_conception_4e",
    9
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.3/sequence_4e_C7.3_bac-du-jardin.html",
    "rc_bac_4e",
    9
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.5/sequence_4e_C7.5_jardin-incomplet.html",
    "rc_jardin_incomplet_4e",
    9
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/3e/3e_C8.1/sequence_3e_C8.1_mat-de-la-station.html",
    "rc_mat_simulation_3e",
    5
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/3e/3e_C8.2/sequence_3e_C8.2_mat-de-la-station.html",
    "rc_mat_protocole_3e",
    5
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/4e/4e_C8.1/sequence_4e_C8_jardin-validation.html",
    "rc_validation_4e",
    5
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/4e/4e_C8.1/sequence_4e_C8_jardin-validation.html",
    "ex_4e_e3",
    8
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html",
    "rc_station_programmee_3e",
    5
  ],
  [
    "theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html",
    "rc_station_programmee_3e",
    5
  ]
];
let k=0;
function ok(v,msg){assert.ok(v,msg);k++;}
(async()=>{let b=await chromium.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});
async function check([file,id,num],w){
 const p=await b.newPage({viewport:{width:w,height:w<700?844:1050},hasTouch:w<=1100,offline:true});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 if(w<1100)await p.addInitScript(()=>sessionStorage.setItem('mission:suite','1'));
 try{
 await p.goto(pathToFileURL(root+'/'+file).href+'#'+id);
 let zone=p.locator('#'+id);let cells=zone.locator('.re-cdc-plus .re-cible');
 await cells.first().waitFor({state:'visible',timeout:8500});
 ok(await cells.count()===num,'nombre de cases '+id);
 async function geometry(){
 return cells.evaluateAll(bs=>bs.map(b=>{
   const style=getComputedStyle(b), wrap=b.parentElement, cs=getComputedStyle(wrap), r=b.getBoundingClientRect(), parent=wrap.getBoundingClientRect();
   const inner=parent.width-['paddingLeft','paddingRight','borderLeftWidth','borderRightWidth'].reduce((sum,k)=>sum+(parseFloat(cs[k])||0),0);
   const node=b.firstChild;
   const folds=[...(node?.textContent||'').matchAll(/\p{L}{2,}/gu)].map(m=>{const R=document.createRange();R.setStart(node,m.index);R.setEnd(node,m.index+m[0].length);return [m[0],R.getClientRects().length]});
   return {id:b.dataset.reserveCible,t:b.textContent,w:r.width,available:inner,folds,wm:style.writingMode,horiz:style.overflowWrap,overflow:b.scrollWidth-b.clientWidth};
 }))
 }
 for (const n of await geometry()){
  ok(n.w>=n.available-1, 'cellule non occupée '+id+' width='+w+' '+JSON.stringify(n));
  ok(n.wm==='horizontal-tb'&&n.folds.every(([,parts])=>parts===1)&&n.overflow<=1,'texte vide non lisible '+id+' width='+w+' '+JSON.stringify(n));
 }
 const f=await cells.last().getAttribute('data-reserve-cible');
 const c=zone.locator('.re-cible[data-reserve-cible="'+f+'"]');
 await c.evaluate(e=>e.scrollIntoView({block:'center',inline:'center',behavior:'instant'}));
 if(w<=1100)await c.tap({timeout:8000});else await c.press('Enter');
 const lab=zone.locator('.re-etiquette:visible').first();
 const txt=(await lab.innerText()).replace(/\s+/g,' ').trim();
 await lab.click({timeout:5000});
 ok((await c.innerText()).replace(/\s+/g,' ').trim()===txt,'placement '+id+' '+f+' réel '+JSON.stringify(await c.innerText())+' attendu '+JSON.stringify(txt));
 const filled=(await geometry()).find(x=>x.id===f);
 ok(filled.w>=filled.available-1 && filled.overflow<=1 && filled.folds.every(([,lines])=>lines<=2),'réponse comprimée '+id+' '+JSON.stringify(filled));
 ok(await zone.locator('.re-plus-progression').innerText()==='1 / '+num+' cases remplies','compteur préservé');
 ok(await p.evaluate(()=>document.documentElement.scrollWidth)===w,'débordement page');
 ok(errs.length===0,'erreurs JS '+errs.join(';'));
 await p.emulateMedia({media:'print'});
 ok(!(await zone.locator('.re-cdc-plus .re-reserve').isVisible()),'réserve écran absente du papier');
 }catch(e){throw Error(file+'#'+id+' @'+w+' '+e.message)}finally{await p.close()}
}
let outcomes=[];let list=process.env.RED?[[rows[0],1024]]:rows.flatMap(row=>[390,768,900,1024,1280].map(w=>[row,w]));
for(let i=0;i<list.length;i+=4){const a=await Promise.allSettled(list.slice(i,i+4).map(([row,w])=>check(row,w)));for(const e of a)if(e.status==='rejected'){outcomes.push(e.reason.message);console.log('ÉCHEC',e.reason.message.split('\n')[0]);}if(!outcomes.length&&i%20===0)console.log('Vérifications achevées',i+a.length,'sur',list.length);}
await b.close();console.log({assertions:k,scenarios:list.length,echecs:outcomes.length});if(outcomes.length)process.exitCode=1;})().catch(e=>{console.error(e);process.exit(1)});
