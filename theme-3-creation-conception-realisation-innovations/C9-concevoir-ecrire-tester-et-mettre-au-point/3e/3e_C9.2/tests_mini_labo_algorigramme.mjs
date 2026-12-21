import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
const require = createRequire(import.meta.url);
const {chromium} = process.env.PLAYWRIGHT_MODULE ? require(process.env.PLAYWRIGHT_MODULE) : await import('playwright');
const lot = path.resolve(process.argv[2] || path.dirname(fileURLToPath(import.meta.url)));
const pages = process.argv[3] ? [process.argv[3]] : [
  'sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html',
  'sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html'
];
const b = await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
let checks = 0;
const ok = (v,m) => {assert.ok(v,m);checks++;};
const eq = (a,v,m) => {assert.deepEqual(a,v,m);checks++;};
try {
  for (const file of pages) for (const w of [390,1280]) {
    const p = await b.newPage({offline:true,viewport:{width:w,height:930},isMobile:w===390,hasTouch:w===390,reducedMotion:'reduce'});
    p.setDefaultTimeout(4000);
    await p.addInitScript(() => {
      const AudioNative = window.Audio;
      window.Audio = function (...args) {
        const a = new AudioNative(...args);
        window.testMiniAudio = a;
        return a;
      };
    });
    const errors=[];
    p.on('pageerror',e=>errors.push(e.message));
    await p.goto(pathToFileURL(path.resolve(lot,file)).href+'#mini-labo-algorigramme',{waitUntil:'domcontentloaded'});
    const lab = p.locator('#mini-labo-algorigramme');
    eq(await lab.count(),1,'le mini-labo doit exister une seule fois après le rappel');
    await lab.locator('[data-lab-speed]').waitFor();
    const voix = lab.locator('.voix-consigne');
    await voix.click();
    await p.waitForFunction(()=>window.testMiniAudio?.currentTime > .04);
    await voix.click();
    eq(await voix.getAttribute('aria-pressed'),'false','lecture audio puis pause à la demande');
    ok(await p.evaluate(()=>document.querySelector('#rappel-algorigramme').compareDocumentPosition(document.querySelector('#mini-labo-algorigramme')) & Node.DOCUMENT_POSITION_FOLLOWING));
    const find = name=>lab.locator('[data-lab-'+name+']');
    const prediction = find('prediction'), speed=find('speed'), run=find('launch'), step=find('step'), play=find('play'), trace=find('live'), result=find('level');
    const snapshot=()=>lab.locator('svg [data-lab-edge].is-current').getAttribute('data-lab-edge');
    const next=()=>step.click();
    const choose=async val=>prediction.selectOption(val);
    eq(await speed.inputValue(),'200');
    eq(await find('order').evaluateAll(a=>a.map(e=>Number(e.value))),[63,118,178]);
    ok(await run.isDisabled(),'prédiction avant observation');
    await choose('majeur');await run.click();
    eq(await snapshot(),'debut');ok(await speed.isDisabled());
    await next();eq(await snapshot(),'lecture'); ok(/818/.test(await trace.textContent()));
    await next();eq(await snapshot(),'conversion');ok(/200 km\/h/.test(await trace.textContent()));
    await next();eq(await snapshot(),'test-0');ok(/200.*63.*Oui/i.test(await trace.textContent()));
    await next();eq(await snapshot(),'oui-0');eq(await result.textContent(),'Tempête tropicale');
    eq(await find('indicator').getAttribute('data-level'),'tempete');
    await next();eq(await snapshot(),'sortie-0');ok(/prévu.*majeur.*tempête|attendais.*majeur/is.test(await trace.textContent()));
    await next();eq(await snapshot(),'retour');eq(await lab.locator('svg [data-lab-edge="non-0"].is-followed').count(),0);
    ok(await speed.isEnabled());eq(await find('history').locator('li').count(),1);
    const ord=find('order');await ord.nth(0).selectOption('178');await ord.nth(1).selectOption('118');
    eq(await ord.evaluateAll(a=>a.map(e=>Number(e.value))),[178,118,63]);
    await speed.fill('177');await choose('ouragan');await run.click();eq(await snapshot(),'debut');
    await play.click();await run.waitFor({state:'visible'});await p.waitForFunction(()=>!document.querySelector('[data-lab-speed]').disabled);
    eq(await result.textContent(),'Ouragan');
    ok(await lab.locator('svg [data-lab-edge="non-0"].is-followed').count());
    ok(await lab.locator('svg [data-lab-edge="oui-1"].is-followed').count());
    await speed.fill('178');await choose('majeur');await run.click();eq(await snapshot(),'retour');
    eq(await result.textContent(),'Ouragan','la sortie précédente demeure jusqu’à la nouvelle commande');
    await play.click();await p.waitForFunction(()=>!document.querySelector('[data-lab-speed]').disabled);
    eq(await result.textContent(),'Ouragan majeur');
    eq(await find('indicator').getAttribute('data-level'),'majeur');
    ok(/buzzer.*actif/i.test(await find('outputs').textContent()));
    ok(/177.*Ouragan/is.test(await find('history').textContent()) && /178.*Ouragan majeur/is.test(await find('history').textContent()));
    await find('reset').focus();await p.keyboard.press('Enter');
    eq(await find('history').locator('li').count(),0);ok(await run.isDisabled());
    eq(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
    // Le même lien doit mener à l’écran facultatif du mode Mission.
    if (!await p.locator('body').evaluate(x=>x.classList.contains('ms'))) {
      await p.locator('#btnMission').evaluate(x=>x.click());
      if (file.includes('station_1_')) {
        for(let i=0;i<45 && !(await p.locator('#seance-2').evaluate(x=>x.classList.contains('ms-ici')));i++)
          await p.locator('#msSuiv').evaluate(x=>x.click());
      }
      await p.evaluate(()=>dispatchEvent(new HashChangeEvent('hashchange')));
    }
    await find('speed').waitFor();
    ok(await p.locator('body').evaluate(e=>e.classList.contains('ms')));
    await choose('tempete');await run.click();await play.click();
    await p.waitForFunction(()=>!document.querySelector('[data-lab-speed]').disabled);
    eq(await result.textContent(),'Tempête tropicale');
    eq(errors,[]);
    await p.close();
  }
  // Couverture des six ordres et de leurs frontières, sur le vrai contrôleur de la page.
  if (!process.argv[3]) {
    const p = await b.newPage({offline:true,reducedMotion:'reduce'});
    await p.goto(pathToFileURL(path.resolve(lot,pages[0])).href+'#mini-labo-algorigramme');
    const essais = await p.evaluate(() => {
      const r=document.querySelector('#mini-labo-algorigramme');
      const get=n=>r.querySelector('[data-lab-'+n+']');
      const set=(e,v,t='change')=>{e.value=String(v);e.dispatchEvent(new Event(t,{bubbles:true}));};
      const ordres=[[63,118,178],[63,178,118],[118,63,178],[118,178,63],[178,63,118],[178,118,63]];
      const sorties=[];
      for (const ordre of ordres) {
        get('reset').click(); const selects=[...r.querySelectorAll('[data-lab-order]')];
        set(selects[0],ordre[0]);set(selects[1],ordre[1]);
        for (const v of [0,62,63,117,118,177,178,200,250]) {
          set(get('speed'),v,'input');set(get('prediction'),'veille');
          get('launch').click();get('play').click();
          sorties.push({ordre,v,etat:get('indicator').dataset.level,
            oui:[...r.querySelectorAll('[data-lab-edge^="oui-"].is-followed')].map(e=>e.dataset.labEdge),
            non:r.querySelectorAll('[data-lab-edge^="non-"].is-followed').length,
            fin:!get('speed').disabled,history:get('history').children.length});
        }
      }
      return sorties;
    });
    eq(essais.length,54);
    for(const x of essais){
      const first=x.ordre.findIndex(t=>x.v>=t);
      eq(x.etat,first<0?'veille':({63:'tempete',118:'ouragan',178:'majeur'})[x.ordre[first]],JSON.stringify(x));
      eq(x.oui,first<0?[]:['oui-'+first]);
      eq(x.non,first<0?3:first);
      ok(x.fin && x.history<=4);
    }
    await p.close();
  }
} finally { await b.close(); }
console.log(checks+' contrôles Chromium réussis : comparaisons, branches, boucle, clavier, Mission et réseau coupé');
