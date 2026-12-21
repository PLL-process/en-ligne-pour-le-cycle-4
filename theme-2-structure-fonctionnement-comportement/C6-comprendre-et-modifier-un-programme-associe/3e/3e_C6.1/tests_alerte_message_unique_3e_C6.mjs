// node tests_alerte_message_unique_3e_C6.mjs (Playwright et Chromium installés).
// CHROMIUM_EXECUTABLE peut désigner un navigateur de test hors du cache.
import { chromium } from 'playwright';
import assert from 'node:assert/strict';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const ici=path.dirname(fileURLToPath(import.meta.url));
const fichier=process.argv[2]||path.join(ici,'sequence_3e_C6.1-C6.3_programmer_alerte.html');
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE||undefined,args:['--no-sandbox','--disable-dev-shm-usage']});let n=0;
try{for(const [w,t] of [[390,true],[1280,false]]){
const c=await b.newContext({viewport:{width:w,height:850},isMobile:t,hasTouch:t,offline:true,reducedMotion:'reduce'}),p=await c.newPage(),errors=[];
p.on('pageerror',err=>errors.push(err.message));
const local=pathToFileURL(path.resolve(fichier)).href;await p.goto(local+'#banc5',{waitUntil:'load'});
const ok=(x,m)=>{assert(x,m);n++};
const go=async x=>{if(t)await x.tap();else {await x.focus();await p.keyboard.press('Enter');}};
const v2=await p.locator('#act4 details.correction pre').textContent();
const double=v2.replace('envoyer(message)','envoyer("Message parasite")\nenvoyer(message)');
const rien=v2.replace('envoyer(message)','# ne rien envoyer');
const equiv=v2.replace('envoyer(message)','envoyer("Vigilance " + vigilance)');
const egal=v2.replace('> SEUIL_OURAGAN','>= SEUIL_OURAGAN');
const np=await p.evaluate(([normal,deux,zero,alt,borne])=>[normal,deux,zero,alt,borne].map(code=>essayerStation(code,"v2",VENTS_BANC).map(x=>[x.conforme,x.v,x.obs.messages.length,ecart(x.v,x.att,x.obs)])),[v2,double,rien,equiv,egal]);
ok(np[0].length===10&&np[0].every(e=>e[0]&&e[2]===1),'la version de référence passe dix fois');
ok(np[1].every(e=>!e[0]&&e[2]===2),'le double envoi ne doit jamais passer même avec le bon dernier message');
ok(np[2].every(e=>!e[0]&&e[2]===0),'aucun message ne doit jamais passer');
ok(np[3].every(e=>e[0]),'une écriture équivalente est acceptée');
ok(np[4].filter(e=>!e[0]).length===1&&!np[4].find(e=>e[1]===118)[0],'le défaut à la borne 118 est toujours détecté');
ok(await p.locator('#banc5').isVisible(),'Le banc est accessible à son ancre');
const V=(key)=>p.locator(key).textContent();
const make=v=>p.evaluate(code=>document.querySelector('#clTa').value=code,v);
const verifier=n=>p.evaluate(i=>document.querySelector('[data-check="'+i+'"]').click(),n);
const v1r=await p.evaluate(()=>PROGRAMME_V1.replace('SEUIL_ORANGE = 50','SEUIL_ORANGE = 60'));
await make(v1r.replace('envoyer(message)','envoyer("parasite")\nenvoyer(message)'));await verifier(3);ok((await V('#fb3')).includes('1 message attendu, 2 obtenus'));
await make(v1r);await verifier(3);ok((await V('#fb3')).includes('à 61 km/h, « Vigilance orange »'));
await make(double);await verifier(4);ok((await V('#fb4')).includes('0 / 10')&&(await V('#fb4')).includes('1 message attendu, 2 obtenus'));
await make(v2);await verifier(4);ok((await V('#fb4')).includes('10 / 10')&&await p.evaluate(()=>!!window.__valid[4]));

await p.evaluate(code=>{document.querySelector('#clTa').value=code;const vals={d5_1:"verte · sirène arrêtée · gyrophare arrêté",d5_2:"verte · sirène arrêtée · gyrophare arrêté",d5_3:"orange · gyrophare seul",d5_8:"orange · gyrophare seul",d5_4:"rouge · sirène seule",d5_5:"violette · sirène et gyrophare"};for(const [id,v] of Object.entries(vals))document.getElementById(id).value=v;},double);
await go(p.locator('#banc5Tout'));
ok((await V('#banc5Etat')).includes('0 / 10'));
ok((await V('#banc5Table')).includes('1 message attendu, 2 obtenus'));
ok((await V('#banc5Table')).includes('2 messages simulés')); 
const oldN=await p.evaluate(()=>window.__banc.journal.length);
const vent=p.locator('#bancVent');
for(const invalid of ['-1','401','90.5','']){await vent.fill(invalid);await go(p.locator('#banc5Un'));ok((await V('#banc5Etat')).includes('nombre entier entre 0 et 400'));ok(await p.evaluate(()=>window.__banc.journal.length)===oldN);}
await vent.fill('118');await go(p.locator('#banc5Un'));ok((await V('#banc5Etat')).includes('1 message attendu, 2 obtenus'));
if(w===390&&process.argv[3]){const e=p.locator('#banc5Etat');await e.evaluate(x=>x.scrollIntoView({block:'center',behavior:'instant'}));await e.screenshot({path:process.argv[3],animations:'disabled'});}
await p.evaluate(code=>{document.querySelector('#clTa').value=code;},v2);await go(p.locator('#banc5Tout'));
ok((await V('#banc5Etat')).includes('10 / 10'));
ok(await p.evaluate(()=>window.__banc.a5.contrat)===2);
await p.reload();ok((await V('#banc5Etat')).includes('10 / 10'));
await p.evaluate(()=>{const k='seq_3e_C6.1-C6.3_programmer_alerte';const keys=Object.keys(localStorage);const key=keys.includes(k)?k:keys.find(x=>x.startsWith('seq_3e_C6'));const d=JSON.parse(localStorage.getItem(key));delete d.banc.a5.contrat;d.valid[5]=true;localStorage.setItem(key,JSON.stringify(d));});
await p.reload();ok((await V('#banc5Etat')).includes('ancien résultat'));ok(await p.evaluate(()=>!!window.__valid[5]));
ok(errors.length===0);await c.close();
}
console.log(n+' contrôles Chromium hors réseau (390 tactile, 1280 clavier)');
}finally{await b.close()}
})().catch(err=>{console.error(err);process.exit(1)});
