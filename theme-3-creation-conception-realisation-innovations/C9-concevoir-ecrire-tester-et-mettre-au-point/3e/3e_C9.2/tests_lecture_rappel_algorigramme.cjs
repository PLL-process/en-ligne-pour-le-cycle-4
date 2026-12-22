const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');
(async () => {
  const d = process.argv[2] || __dirname;
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM, args:['--no-sandbox']});
  let checks = 0;
  try {
    for (const name of (process.argv[3] ? [process.argv[3]] : fs.readdirSync(d).filter(x=>x.startsWith("sequence_")&&/station_(alerte_cyclonique|1_besoin-et-algorithme)\.html$/.test(x)))) {
      for (const width of [390,1280]) {
        console.log(name,width);
        const c = await browser.newContext({viewport:{width,height:900},hasTouch:width===390,isMobile:width===390,offline:true});
        const p = await c.newPage(); const errors=[];
        p.on('pageerror',e=>errors.push(e.message));
        await p.goto(pathToFileURL(path.resolve(d,name)).href+'#lecture-algorigramme-detail');
        if (process.env.MISSION) {
          if (!(await p.locator('body').evaluate(e=>e.classList.contains('ms')))) {
            await p.locator('#btnMission:visible, #msRevenir:visible').first().click({timeout:8000});
          }
          if (name.includes('station_1_')) {
            for(let i=0;i<35 && !(await p.locator('#seance-2').evaluate(x=>x.classList.contains('ms-ici')));i++)
              await p.locator('#msSuiv').evaluate(x=>x.click());
          }
          await p.evaluate(()=>{location.hash='a2_q5'});
        }
        await p.locator('#a2_q5 .station-algo-question').waitFor({state:'attached',timeout:4500}).catch(()=>{});
        assert.equal(await p.locator('#act2 .station-algo-question').count(),10,'chaque question de lecture doit porter son schéma');
        const q=p.locator('#a2_q5');
        await q.locator('legend').waitFor({timeout:6000});
        for (const n of [1,2,3,4,5,6,7,8,9,10]) {
          if (process.env.MISSION) await p.evaluate(n=>{location.hash="a2_q"+n},n);
          const image=p.locator('#a2_q'+n+' .station-algo-question img');
          await image.scrollIntoViewIfNeeded({timeout:6000});
          assert.ok(await image.evaluate(el=>el.clientWidth>=270));checks++;
          await image.evaluate(el=>el.decode());
          assert.ok(await image.isVisible()); checks++;
          if (process.env.MISSION) { assert.equal(await p.locator('#act2 fieldset[id^=a2_q]:visible').count(),1); checks++; }
        }
        assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);checks++;
        if (process.env.MISSION) await p.evaluate(()=>{location.hash="rappel-algorigramme"});
        const rappel=p.locator('#rappel-algorigramme');
        await rappel.locator(':scope > summary').click();
        const slots=rappel.locator('select[data-emplacement]');
        assert.equal(await slots.count(),17);checks++;
        assert.equal(await rappel.locator('.station-rappel-plan [data-repere="1"]').textContent(),'1');checks++;
        await rappel.getByRole('button',{name:'Vérifier mon schéma'}).click();
        assert.match(await rappel.locator('.station-rappel-form [role=status]').textContent(),/17 emplacements/);checks++;
        // la réserve d'étiquettes remplace les menus : toucher la case, puis l'étiquette ; un menu resté visible se choisit comme avant
        const placer=async(i,cle)=>{
          const sel=slots.nth(i);
          if (await sel.isVisible()) return sel.selectOption(cle);
          if (await sel.inputValue()===cle) return;
          const texte=await sel.evaluate((s,v)=>[...s.options].find(o=>o.value===v).textContent.replace(/\s+/g,' ').trim(),cle);
          const groupe=await sel.evaluate(s=>s.closest('fieldset').querySelector('legend').textContent.trim());
          await rappel.locator('button.re-onglet').filter({hasText:groupe}).click();   // un groupe de cases à la fois
          await rappel.locator('[data-reserve-cible="'+(await sel.evaluate(s=>s.id||s.dataset.reserveCle))+'"]').click();
          const libelles=(await rappel.locator('button.re-etiquette').allTextContents()).map(t=>t.replace(/\s+/g,' ').trim());
          for (let k=0;k<libelles.length;k++) if (libelles[k]===texte && await rappel.locator('button.re-etiquette').nth(k).isVisible()) { await rappel.locator('button.re-etiquette').nth(k).click(); break; }
          assert.equal(await sel.inputValue(),cle,'étiquette « '+texte+' » posée dans la case '+(i+1));
        };
        const keys=['debut','a1','conversion','s178','s118','s63','majeur','ouragan','tempete','veille','oui','non','oui','non','oui','non','a1'];
        for (let i=0;i<keys.length;i++) await placer(i,keys[i]);
        await placer(16,'debut');
        await rappel.getByRole('button',{name:'Vérifier mon schéma'}).click();
        assert.match(await rappel.locator('.station-rappel-form [role=status]').textContent(),/16 sur 17.*repère 17/is);checks++;
        await placer(16,'a1');
        await rappel.getByRole('button',{name:'Vérifier mon schéma'}).click();
        assert.match(await rappel.locator('.station-rappel-form [role=status]').textContent(),/17 sur 17/);checks++;
        await rappel.getByRole('button',{name:'Repartir de zéro'}).focus();await p.keyboard.press('Enter');
        assert.equal(await slots.nth(0).inputValue(),'');assert.equal(await slots.nth(16).inputValue(),'');checks++;
        assert.deepEqual(errors,[]);checks++;
        await c.close();
      }
    }
    console.log(checks+' contrôles Chromium');
  } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exit(1)});
