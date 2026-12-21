// node tests_auto_test_reception_3e_C6.mjs (Playwright et Chromium installés).
// CHROMIUM_EXECUTABLE peut désigner un navigateur de test hors du cache.
import { chromium } from 'playwright';
import assert from 'node:assert/strict';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const ici=path.dirname(fileURLToPath(import.meta.url));
const fichier=process.argv[2]||path.join(ici,'sequence_3e_C6.2_auto_test_station.html');
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE||undefined,args:['--no-sandbox','--disable-dev-shm-usage']});let n=0,cases=0;
try{for(const [w,t] of [[390,true],[1280,false]]){
const c=await b.newContext({viewport:{width:w,height:850},isMobile:t,hasTouch:t,offline:true,reducedMotion:'reduce'}),p=await c.newPage(),errors=[];
p.on('pageerror',err=>errors.push(err.message));
const local=pathToFileURL(path.resolve(fichier)).href;await p.goto(local+'#banc-essai',{waitUntil:'load'});
const s=p.locator('#banc-essai');
const ok=(x,m)=>{assert(x,m);n++};
const go=async x=>{ if(t)await x.tap();else {await x.focus();await p.keyboard.press('Enter');}};
const journal=p.locator('#journalBanc');
const resume=p.locator('#auto-test-bilan');
const lire=()=>p.evaluate(()=>['autoNbDefauts','autoNbPrepares','autoNbRecus'].map(id=>document.getElementById(id)?.textContent));
ok(await s.isVisible(),'Ancre du banc visible');
ok(await resume.count()===1,'Le bilan sépare les trois étapes'); 
ok((await lire()).every(x=>x==='—'));
const organes=['anémomètre','gyrophare','sirène','liaison radio'];
const labels=['org_anemo','org_gyro','org_sirene','org_radio'];
const m=await p.evaluate(()=>document.querySelector('#e4_2 legend').textContent);ok(m.includes('prépare')&&!m.includes('sont envoyés'));
for(let mask=0;mask<16;mask++){
 const etats=Array.from({length:4},(_,i)=>(mask&(1<<i))===0);
 await p.evaluate(([ids,v])=>ids.forEach((id,i)=>document.getElementById(id).checked=v[i]),[labels,etats]);
 if(mask===0||mask===12)await go(p.locator('#btnBanc'));else await p.evaluate(()=>document.getElementById('btnBanc').click());
 const defauts=etats.filter(x=>!x).length;
 assert.deepEqual(await lire(),[String(defauts),'1',etats[3]?'1':'0']);n++;
 const j=await journal.textContent();
 ok((j.match(/envoyer\(/g)||[]).length===1,'Une seule instruction d’envoi par essai');
 ok(j.indexOf('boucle terminée')>j.lastIndexOf('tester('),'La décision vient après les quatre tests');
 const lst=j.split('\n').find(x=>x.includes('envoyer('));ok(organes.every((x,i)=>lst.includes(x)===!etats[i]));
 ok(j.includes(etats[3]?'Réception simulée : 1 message':'Réception simulée : 0 message'));
 cases++;
 if(mask===12&&process.argv[3]&&w===390){await resume.evaluate(x=>x.scrollIntoView({block:'center',behavior:'instant'}));await resume.screenshot({path:process.argv[3],animations:'disabled'});}
}
ok(await p.evaluate(()=>!!window.__exp.banc_sans_panne&&!!window.__exp.banc_deux_pannes)); 
const next=s.getByText('Comparer deux essais avec le même compteur',{exact:true}); 
await go(next);ok(await s.getByText('Quelle valeur change',{exact:false}).isVisible());
const response=s.getByText('Vérifier ma comparaison',{exact:true});await go(response);
ok(await s.getByText('Deux défauts et un message préparé dans les deux cas',{exact:false}).isVisible());
await p.reload();ok(await p.evaluate(()=>!!window.__exp.banc_sans_panne&&!!window.__exp.banc_deux_pannes));
ok(errors.length===0);await c.close();
}
console.log(n+' contrôles Chromium hors réseau : '+cases+' simulations (16 configurations, 2 écrans)');
}finally{await b.close()}
})().catch(err=>{console.error(err);process.exit(1)});
