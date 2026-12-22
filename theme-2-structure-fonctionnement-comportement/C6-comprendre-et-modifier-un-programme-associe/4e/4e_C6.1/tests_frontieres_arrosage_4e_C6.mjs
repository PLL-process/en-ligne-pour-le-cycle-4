// node tests_frontieres_arrosage_4e_C6.mjs (Playwright et Chromium installés).
// CHROMIUM_EXECUTABLE peut désigner un navigateur de test hors du cache.
import { chromium } from 'playwright';
import assert from 'node:assert/strict';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const ici=path.dirname(fileURLToPath(import.meta.url));
const fichier=process.argv[2]||path.join(ici,'sequence_4e_C6.1-C6.3_ajuster_programme_jardin.html');
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE||undefined,args:['--no-sandbox','--disable-dev-shm-usage']});let n=0;
try{for(const [w,t] of [[390,true],[1280,false]]){
const c=await b.newContext({viewport:{width:w,height:850},isMobile:t,hasTouch:t,offline:true,reducedMotion:'reduce'}),p=await c.newPage(),errors=[];
p.on('pageerror',err=>errors.push(err.message));
const local=pathToFileURL(path.resolve(fichier)).href;await p.goto(local+'#jcross-algo',{waitUntil:'load'});
const s=p.locator('#jcross-algo');
const ok=(x,m)=>{assert(x,m);n++};
const go=async x=>{ if(t)await x.tap();else {await x.focus();await p.keyboard.press('Enter');}};
ok(await s.isVisible(),'Ancre du banc visible');
ok(await s.getByText('8 h et 17 h sont inclus', {exact:false}).isVisible(),'Les bornes sont explicites dans la consigne');
const choose=async(id,value)=>{await go(s.locator('button[data-case="'+id+'"]'));await go(s.locator('button.sac-lab[data-v="'+value+'"]'));};
const start='H < 35 % et hors 8 h – 17 h';
await choose('jc-a',start);await choose('jc-b','H > 45 %');await choose('jc-c','Ne rien changer');
const run=s.locator('[data-b="tous"]');await go(run);
const results=s.locator('.sac-cas-l li');
ok(await results.count()===13,'13 cas attendus');
ok(await results.locator('xpath=..').locator(':scope > li.sac-ok').count()===13,'les 13 cas doivent passer avec les bons blocs');
for(const [needle,outcome] of [
[/34 %, 7 h \(avant : la pompe à l’arrêt\)/,'en marche'],
[/34 %, 8 h \(avant : la pompe à l’arrêt\)/,'à l’arrêt'],
[/34 %, 17 h \(avant : la pompe à l’arrêt\)/,'à l’arrêt'],
[/34 %, 18 h \(avant : la pompe à l’arrêt\)/,'en marche'],
[/34 %, 8 h \(avant : la pompe en marche\)/,'en marche'],
[/46 %, 8 h \(avant : la pompe en marche\)/,'à l’arrêt'],
]){const r=results.filter({hasText:needle});ok(await r.count()===1,String(needle));ok((await r.textContent()).replace(/\s+/g,' ').includes(') : la pompe '+outcome),await r.textContent());}
if(process.argv[3]&&w===390){const end=results.filter({hasText:/34 %, 17 h/});await end.evaluate(x=>x.scrollIntoView({block:'center',behavior:'instant'}));await s.locator('.sac-cas-l').screenshot({path:process.argv[3],animations:'disabled'});}
await choose('jc-a','H < 35 %, à toute heure');await go(run);ok(await results.filter({hasText:/34 %, 17 h/}).evaluate(el=>el.classList.contains('sac-ko')));
await choose('jc-a','H ≤ 35 % et hors 8 h – 17 h');await go(run);ok(await results.filter({hasText:/35 %, 7 h/}).evaluate(el=>el.classList.contains('sac-ko')));
await choose('jc-a',start);await choose('jc-b','H ≥ 45 %');await go(run);ok(await results.filter({hasText:/45 %, 7 h/}).evaluate(el=>el.classList.contains('sac-ko')));
await p.goto(local+'#scenEtat');const click=async n=>p.evaluate(i=>document.querySelector('.scenbtn[data-scen="'+i+'"]').click(),n);
for(const i of [1,2,3,4]){await click(i);ok((await p.locator('#scenEtat').textContent()).includes(i+' / 4'))}
ok(/horaire autorisé : NON.*pompe éteinte.*Conforme/.test(await p.locator('#scenTxt').textContent()),'scénario 4 calculé : éteinte');
ok(await p.evaluate(()=>!!window.__exp.scen));
await p.reload();ok(await p.evaluate(()=>!!window.__exp.scen));
ok(errors.length===0);await c.close();
}
console.log(n+' contrôles Chromium hors réseau (390 tactile, 1280 clavier)');
}finally{await b.close()}
})().catch(err=>{console.error(err);process.exit(1)});
