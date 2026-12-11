/* Tests Playwright du composant « étiquettes ».
   Lancement : node test-etiquettes.js
   Sert _ressources-communes/etiquettes en HTTP local (localStorage a besoin
   d'une vraie origine), puis vérifie desktop 1200 px et mobile 390 px tactile.
*/
const { chromium, devices } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');

const RACINE = path.join(__dirname, '..', '_ressources-communes', 'etiquettes');
const SORTIE = process.env.SORTIE_TESTS || path.join(require('os').tmpdir(), 'tests-etiquettes');
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8' };

let ok = 0, ko = 0;
const lignes = [];
function verifier(nom, condition, detail) {
  if (condition) { ok++; lignes.push('  PASS  ' + nom); }
  else { ko++; lignes.push('  ECHEC ' + nom + (detail ? ' — ' + detail : '')); }
}

function serveur() {
  return new Promise((res) => {
    const s = http.createServer((req, rep) => {
      const f = path.join(RACINE, decodeURIComponent(req.url.split('?')[0]));
      fs.readFile(f, (err, data) => {
        if (err) { rep.writeHead(404); rep.end('non trouvé'); return; }
        rep.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
        rep.end(data);
      });
    });
    s.listen(0, '127.0.0.1', () => res(s));
  });
}

async function glisser(page, source, cible) {
  await cible.scrollIntoViewIfNeeded();
  await source.scrollIntoViewIfNeeded();
  const a = await source.boundingBox();
  const b = await cible.boundingBox();
  await page.mouse.move(a.x + a.width / 2, a.y + a.height / 2);
  await page.mouse.down();
  await page.mouse.move(a.x + a.width / 2 + 20, a.y + a.height / 2 + 20, { steps: 5 });
  await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 10 });
  await page.mouse.up();
  await page.waitForTimeout(80);
}

(async () => {
  const srv = await serveur();
  const base = 'http://127.0.0.1:' + srv.address().port + '/demo-etiquettes.html';
  const navigateur = await chromium.launch();
  const erreurs = [];

  function brancherConsole(page, etiquette) {
    page.on('console', (m) => { if (m.type() === 'error') erreurs.push(etiquette + ' : ' + m.text()); });
    page.on('pageerror', (e) => erreurs.push(etiquette + ' : ' + e.message));
  }

  /* ============================ DESKTOP 1200 px ============================ */
  const ctxD = await navigateur.newContext({ viewport: { width: 1200, height: 900 } });
  const d = await ctxD.newPage();
  brancherConsole(d, 'desktop');
  await d.goto(base);
  await d.waitForSelector('[data-etq-pret="true"]');

  const ex1 = d.locator('#velo-cargo-chaine');
  const creuxC = ex1.locator('[data-etq-creux="C"]');
  const creuxA = ex1.locator('[data-etq-creux="A"]');

  // 1. aria-label initial
  verifier('aria-label initial du creux C',
    (await creuxC.getAttribute('aria-label')) === 'Bloc C, moteur. Emplacement vide.',
    await creuxC.getAttribute('aria-label'));

  // 2. glisser à la souris
  await glisser(d, ex1.locator('[data-etq-id="convertir"]'), creuxC);
  verifier('le glisser place CONVERTIR dans le creux C',
    await creuxC.locator('[data-etq-id="convertir"]').count() === 1);
  verifier('aria-label mis à jour après le glisser',
    (await creuxC.getAttribute('aria-label')) === 'Bloc C, moteur. Contient : CONVERTIR.',
    await creuxC.getAttribute('aria-label'));
  verifier('annonce aria-live après le glisser',
    /CONVERTIR placé dans Bloc C, moteur\./.test(await d.locator('#etq-annonce').textContent()),
    await d.locator('#etq-annonce').textContent());
  verifier('la région d\'annonce est bien aria-live=polite',
    (await d.locator('#etq-annonce').getAttribute('aria-live')) === 'polite');

  // 3. l'étiquette posée n'est plus un arrêt du clavier
  verifier('étiquette posée : tabindex -1 et aria-hidden',
    (await creuxC.locator('[data-etq-id]').getAttribute('tabindex')) === '-1' &&
    (await creuxC.locator('[data-etq-id]').getAttribute('aria-hidden')) === 'true');

  // 4. clavier : prendre une étiquette, la poser dans A
  await ex1.locator('[data-etq-id="alimenter"]').focus();
  await d.keyboard.press('Enter');
  verifier('clavier : l\'étiquette est en main',
    (await ex1.locator('[data-etq-id="alimenter"]').getAttribute('data-etq-main')) === 'true');
  verifier('clavier : les creux sont signalés comme cibles',
    (await creuxA.getAttribute('data-etq-cible')) === 'true');
  await creuxA.focus();
  await d.keyboard.press('Enter');
  verifier('clavier : ALIMENTER est posé dans le creux A',
    await creuxA.locator('[data-etq-id="alimenter"]').count() === 1);
  verifier('clavier : le focus suit dans le creux',
    await creuxA.evaluate((el) => el === document.activeElement));

  // 5. Échap libère
  await ex1.locator('[data-etq-id="distribuer"]').focus();
  await d.keyboard.press('Enter');
  await d.keyboard.press('Escape');
  await d.waitForTimeout(80);
  verifier('Échap libère l\'étiquette',
    (await ex1.locator('[data-etq-id="distribuer"]').getAttribute('data-etq-main')) === null);
  verifier('Échap : aucun creux ne reste en cible',
    await ex1.locator('[data-etq-cible]').count() === 0);
  verifier('Échap : rien n\'a été placé',
    await ex1.locator('[data-etq-creux="B"] [data-etq-id]').count() === 0);
  verifier('Échap : annonce de libération',
    /libéré/.test(await d.locator('#etq-annonce').textContent()),
    await d.locator('#etq-annonce').textContent());

  // 6. reprise d'une étiquette déjà placée, vers un autre creux
  await creuxC.click();                    // reprise : CONVERTIR revient en main
  await d.waitForTimeout(60);
  verifier('reprise : CONVERTIR est en main et le creux C est vide',
    (await ex1.locator('[data-etq-id="convertir"]').getAttribute('data-etq-main')) === 'true' &&
    await creuxC.locator('[data-etq-id]').count() === 0);
  const creuxB = ex1.locator('[data-etq-creux="B"]');
  await creuxB.click();
  await d.waitForTimeout(60);
  verifier('reprise : CONVERTIR est déplacé dans le creux B',
    await creuxB.locator('[data-etq-id="convertir"]').count() === 1);
  // on remet CONVERTIR au bon endroit, par glisser
  await glisser(d, creuxB.locator('[data-etq-id="convertir"]'), creuxC);
  verifier('glisser depuis un creux vers un autre creux',
    await creuxC.locator('[data-etq-id="convertir"]').count() === 1 &&
    await creuxB.locator('[data-etq-id]').count() === 0);

  // 7. échange : poser une étiquette dans un creux déjà occupé
  await glisser(d, ex1.locator('[data-etq-id="transmettre"]'), creuxC);
  verifier('échange : l\'occupant précédent retourne dans la réserve',
    await creuxC.locator('[data-etq-id="transmettre"]').count() === 1 &&
    await ex1.locator('[data-etq-reserve] [data-etq-id="convertir"]').count() === 1);
  await glisser(d, creuxC.locator('[data-etq-id="transmettre"]'), ex1.locator('[data-etq-creux="D"]'));
  await glisser(d, ex1.locator('[data-etq-id="convertir"]'), creuxC);
  await glisser(d, ex1.locator('[data-etq-id="distribuer"]'), creuxB);

  // 8. correction
  await ex1.locator('[data-etq-bouton="correction"]').click();
  await d.waitForTimeout(120);
  const corr = ex1.locator('[data-etq-correction]');
  verifier('la correction est ouverte', await corr.evaluate((el) => el.open));
  const txtCorr = await corr.textContent();
  verifier('la correction donne la justification (pourquoi celle-là)',
    /Pourquoi celle-là/.test(txtCorr) && /il en sort un mouvement de rotation/.test(txtCorr));
  verifier('la correction donne les exclusions (pourquoi pas les autres)',
    /Pourquoi pas les autres/.test(txtCorr) && /sa place est Bloc A, moteur|sa place est Bloc/.test(txtCorr));
  verifier('la correction rappelle la règle et le piège',
    /La règle/.test(txtCorr) && /Piège fréquent/.test(txtCorr));
  verifier('les 4 creux sont justes',
    await ex1.locator('.etq-ligne[data-etq-etat="ok"]').count() === 4,
    'ok=' + await ex1.locator('.etq-ligne[data-etq-etat="ok"]').count());
  verifier('verdict dans l\'aria-label après correction',
    /Réponse juste\./.test(await creuxC.getAttribute('aria-label')),
    await creuxC.getAttribute('aria-label'));
  verifier('annonce du score',
    /4 réponses justes sur 4/.test(await d.locator('#etq-annonce').textContent()),
    await d.locator('#etq-annonce').textContent());

  // une réponse fausse doit être signalée
  const ex2 = d.locator('#velo-cargo-legende');
  await glisser(d, ex2.locator('[data-etq-id="dynamo"]'), ex2.locator('[data-etq-creux="1"]'));
  await ex2.locator('[data-etq-bouton="correction"]').click();
  await d.waitForTimeout(100);
  verifier('réponse fausse signalée en rouge et annoncée',
    await ex2.locator('.etq-ligne[data-etq-etat="ko"]').count() === 1 &&
    /Réponse fausse\./.test(await ex2.locator('[data-etq-creux="1"]').getAttribute('aria-label')));
  verifier('exclusion écrite à la main reprise dans la correction',
    /il n'y a pas de dynamo sur ce vélo/.test(await ex2.locator('[data-etq-correction]').textContent()));

  // 9. persistance au rechargement
  await d.reload();
  await d.waitForSelector('[data-etq-pret="true"]');
  const ex1b = d.locator('#velo-cargo-chaine');
  verifier('persistance : les 4 étiquettes sont retrouvées après rechargement',
    await ex1b.locator('[data-etq-creux="A"] [data-etq-id="alimenter"]').count() === 1 &&
    await ex1b.locator('[data-etq-creux="B"] [data-etq-id="distribuer"]').count() === 1 &&
    await ex1b.locator('[data-etq-creux="C"] [data-etq-id="convertir"]').count() === 1 &&
    await ex1b.locator('[data-etq-creux="D"] [data-etq-id="transmettre"]').count() === 1);
  verifier('persistance : la correction n\'est pas rouverte d\'office',
    await ex1b.locator('[data-etq-correction]').evaluate((el) => el.open) === false);
  verifier('persistance : aucun verdict affiché au rechargement',
    await ex1b.locator('.etq-ligne[data-etq-etat]').count() === 0);

  // capture d'écran avant effacement
  await d.screenshot({ path: path.join(SORTIE, 'desktop-1200.png'), fullPage: true });

  // 10. effacement
  await ex1b.locator('[data-etq-bouton="effacer"]').click();
  await d.waitForTimeout(80);
  verifier('effacer : tous les creux sont vides',
    await ex1b.locator('[data-etq-creux] [data-etq-id]').count() === 0);
  verifier('effacer : les 4 étiquettes sont dans la réserve',
    await ex1b.locator('[data-etq-reserve] [data-etq-id]').count() === 4);
  verifier('effacer : localStorage nettoyé',
    await d.evaluate(() => Object.keys(localStorage).filter(k => k.indexOf('velo-cargo-chaine') > -1).length) === 0);
  await d.reload();
  await d.waitForSelector('[data-etq-pret="true"]');
  verifier('effacer : rien ne revient après rechargement',
    await d.locator('#velo-cargo-chaine [data-etq-creux] [data-etq-id]').count() === 0);

  // 11. cibles tactiles >= 44 px (desktop)
  const petitsD = await d.evaluate(() => {
    const r = [];
    document.querySelectorAll('.etq-etiquette, .etq-creux, .etq-btn, .etq-correction>summary')
      .forEach((el) => {
        const b = el.getBoundingClientRect();
        if (b.height < 44 - 0.5) r.push((el.className || el.tagName) + ' h=' + b.height.toFixed(1));
      });
    return r;
  });
  verifier('toutes les cibles font au moins 44 px de haut (desktop)', petitsD.length === 0, petitsD.join(', '));

  await ctxD.close();

  /* ============================ MOBILE 390 px ============================ */
  const ctxM = await navigateur.newContext({
    viewport: { width: 390, height: 844 },
    hasTouch: true, isMobile: true, deviceScaleFactor: 2,
    userAgent: devices['iPhone 13'].userAgent
  });
  const m = await ctxM.newPage();
  brancherConsole(m, 'mobile');
  await m.goto(base);
  await m.waitForSelector('[data-etq-pret="true"]');

  const mex = m.locator('#velo-cargo-chaine');
  // 12. toucher-puis-toucher
  await mex.locator('[data-etq-id="alimenter"]').tap();
  await m.waitForTimeout(80);
  verifier('tactile : l\'étiquette touchée est en main',
    (await mex.locator('[data-etq-id="alimenter"]').getAttribute('data-etq-main')) === 'true');
  await mex.locator('[data-etq-creux="A"]').tap();
  await m.waitForTimeout(80);
  verifier('tactile : toucher-puis-toucher place l\'étiquette',
    await mex.locator('[data-etq-creux="A"] [data-etq-id="alimenter"]').count() === 1);
  verifier('tactile : annonce de placement',
    /ALIMENTER placé dans Bloc A, moteur|ALIMENTER placé dans Bloc A, batterie/.test(
      await m.locator('#etq-annonce').textContent()),
    await m.locator('#etq-annonce').textContent());

  // 13. glisser au doigt
  const src = await mex.locator('[data-etq-id="convertir"]').boundingBox();
  const dst = await mex.locator('[data-etq-creux="C"]').boundingBox();
  await m.touchscreen.tap(1, 1); // relâche tout état en main
  await m.waitForTimeout(50);
  await m.evaluate(async ({ src, dst }) => {
    const el = document.querySelector('#velo-cargo-chaine [data-etq-id="convertir"]');
    const env = (type, x, y) => el.dispatchEvent(new PointerEvent(type, {
      bubbles: true, cancelable: true, pointerId: 1, pointerType: 'touch',
      isPrimary: true, clientX: x, clientY: y, button: 0
    }));
    const x0 = src.x + src.width / 2, y0 = src.y + src.height / 2;
    env('pointerdown', x0, y0);
    for (let i = 1; i <= 6; i++) {
      env('pointermove', x0 + (dst.x + dst.width / 2 - x0) * i / 6,
                         y0 + (dst.y + dst.height / 2 - y0) * i / 6);
      await new Promise((r) => setTimeout(r, 16));
    }
    env('pointerup', dst.x + dst.width / 2, dst.y + dst.height / 2);
  }, { src, dst });
  await m.waitForTimeout(100);
  verifier('tactile : le glisser au doigt place l\'étiquette',
    await mex.locator('[data-etq-creux="C"] [data-etq-id="convertir"]').count() === 1);

  // 14. un simple tap n'est pas pris pour un glisser (seuil 6 px)
  await mex.locator('[data-etq-id="distribuer"]').tap();
  await m.waitForTimeout(60);
  verifier('seuil : un tap met en main, il ne déplace pas l\'étiquette',
    (await mex.locator('[data-etq-id="distribuer"]').getAttribute('data-etq-main')) === 'true' &&
    await mex.locator('[data-etq-reserve] [data-etq-id="distribuer"]').count() === 1);
  await m.locator('body').tap({ position: { x: 5, y: 5 } });
  await m.waitForTimeout(60);
  verifier('un toucher dans le vide relâche (on ne piège pas l\'élève)',
    (await mex.locator('[data-etq-id="distribuer"]').getAttribute('data-etq-main')) === null);

  // 15. pas de défilement horizontal à 390 px
  const debord = await m.evaluate(() => ({
    doc: document.documentElement.scrollWidth,
    vue: window.innerWidth,
    coupables: Array.from(document.querySelectorAll('body *'))
      .filter((el) => el.getBoundingClientRect().right > window.innerWidth + 1)
      .slice(0, 5).map((el) => el.tagName + '.' + el.className)
  }));
  verifier('aucun défilement horizontal à 390 px',
    debord.doc <= debord.vue + 1,
    'scrollWidth=' + debord.doc + ' / innerWidth=' + debord.vue + ' ' + debord.coupables.join(', '));

  // 16. cibles tactiles >= 44 px (mobile)
  const petitsM = await m.evaluate(() => {
    const r = [];
    document.querySelectorAll('.etq-etiquette, .etq-creux, .etq-btn, .etq-correction>summary')
      .forEach((el) => {
        const b = el.getBoundingClientRect();
        if (b.height < 44 - 0.5 || b.width < 44 - 0.5) r.push((el.className || el.tagName) + ' ' + b.width.toFixed(0) + 'x' + b.height.toFixed(0));
      });
    return r;
  });
  verifier('toutes les cibles font au moins 44 x 44 px (mobile)', petitsM.length === 0, petitsM.join(', '));

  await m.screenshot({ path: path.join(SORTIE, 'mobile-390.png'), fullPage: true });

  // 17. rendu d'impression
  await m.emulateMedia({ media: 'print' });
  const impr = await m.evaluate(() => {
    const ex = document.querySelector('#velo-cargo-chaine');
    const sty = (s) => getComputedStyle(ex.querySelector(s));
    return {
      reserve: sty('[data-etq-reserve]').display,
      liste: sty('.etq-liste-impression').display,
      actions: sty('.etq-actions').display,
      corpsCorr: sty('.etq-correction .etq-corps').display,
      creuxVide: sty('[data-etq-creux="B"]').borderBottomStyle,
      aide: sty('.etq-aide').display
    };
  });
  verifier('impression : la réserve interactive est masquée', impr.reserve === 'none', impr.reserve);
  verifier('impression : la liste d\'étiquettes à recopier apparaît', impr.liste === 'block', impr.liste);
  verifier('impression : les boutons disparaissent', impr.actions === 'none', impr.actions);
  verifier('impression : le mode d\'emploi des gestes disparaît', impr.aide === 'none', impr.aide);
  verifier('impression : le corps de la correction est visible même replié',
    impr.corpsCorr === 'block', impr.corpsCorr);
  verifier('impression : un creux devient une ligne à remplir',
    impr.creuxVide === 'solid', impr.creuxVide);
  await m.screenshot({ path: path.join(SORTIE, 'impression-390.png'), fullPage: true });
  await m.emulateMedia({ media: 'screen' });
  await ctxM.close();

  /* ===================== HORS LIGNE : ouverture en file:// ===================== */
  const ctxF = await navigateur.newContext({ viewport: { width: 1200, height: 900 } });
  const f = await ctxF.newPage();
  brancherConsole(f, 'file://');
  await f.goto('file://' + path.join(RACINE, 'demo-etiquettes.html'));
  await f.waitForSelector('[data-etq-pret="true"]');
  await glisser(f, f.locator('#velo-cargo-chaine [data-etq-id="alimenter"]'),
                   f.locator('#velo-cargo-chaine [data-etq-creux="A"]'));
  verifier('hors ligne (file://) : le composant fonctionne sans réseau',
    await f.locator('#velo-cargo-chaine [data-etq-creux="A"] [data-etq-id="alimenter"]').count() === 1);
  const requetes = [];
  f.on('request', (r) => { if (!/^file:/.test(r.url())) requetes.push(r.url()); });
  await f.reload();
  await f.waitForSelector('[data-etq-pret="true"]');
  verifier('aucune requête réseau', requetes.length === 0, requetes.join(', '));
  await ctxF.close();

  verifier('zéro erreur dans la console', erreurs.length === 0, erreurs.join(' | '));

  await navigateur.close();
  srv.close();

  console.log(lignes.join('\n'));
  console.log('\n' + ok + ' tests réussis, ' + ko + ' échecs.');
  process.exit(ko ? 1 : 0);
})().catch((e) => {
  console.log(lignes.join('\n'));
  console.error('PLANTAGE DU SCRIPT :', e.message);
  process.exit(2);
});
