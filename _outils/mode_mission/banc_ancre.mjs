// Banc « ancre et écrans vus » du mode mission (04/12/2026).
//   node _outils/mode_mission/banc_ancre.mjs
// Deux défauts relevés par un audit externe le 01/12/2026, corrigés le 04/12/2026 (décision de Pascal du 03/12, « 1a ») :
//   A · une page ouverte par « page.html#ancre », mode mission allumé, montrait son écran 1 au lieu de l'écran de l'ancre
//       (le TP de 4e renvoie au TP de 5e par « tp_5e_de_onshape.html#palier-2 ») ;
//   B · un saut de l'écran 1 à l'écran 6, par la barre, annonçait « vu » les écrans 2 à 5, jamais ouverts.
// Le banc joue de vraies pages du dépôt, mode allumé comme chez l'élève (un robot de test ouvre sinon la page complète).
// Sortie : 0 tout passe · 1 un refus au moins · 2 EN PANNE (page absente, bloc absent, rien n'a pu être joué — n°299).
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const CAO = 'theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/';
const TP5 = path.join(RACINE, CAO, 'tp_5e_de_onshape.html'), BIS = path.join(RACINE, CAO, 'tp_5e_de_calottes.html');
for (const f of [TP5, BIS]) {
  if (!fs.existsSync(f) || !fs.readFileSync(f, 'utf-8').includes('<!-- mode-mission v1 : début')) {
    console.log('⛔ EN PANNE : page absente ou sans le bloc du mode mission : ' + path.relative(RACINE, f)); process.exit(2);
  }
}
const T = []; const ok = (nom, cond, detail = '') => T.push({ nom, ok: !!cond, detail });
const b = await chromium.launch();
const neuf = async () => {            // un élève : pas de robot de test, donc le mode s'allume d'emblée
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctx.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));
  const p = await ctx.newPage(); const err = []; p.on('pageerror', e => err.push(e.message)); return { ctx, p, err };
};
const etat = p => p.evaluate(() => {
  const ou = document.querySelector('#msOu small'), vis = [...document.querySelectorAll('h2')].filter(h => h.offsetParent).map(h => h.textContent.trim());
  const rail = [...document.querySelectorAll('#msRail button.ms-pas')].map(x => ({ fait: x.classList.contains('fait'), ici: x.classList.contains('ici'), dit: x.getAttribute('aria-label') || '' }));
  return { ou: ou ? ou.textContent : '', h2: vis, rail };
});

// ── A · l'ancre
{
  const { ctx, p, err } = await neuf();
  await p.goto(pathToFileURL(TP5).href + '#palier-2', { waitUntil: 'load' }); await p.waitForTimeout(500);
  let e = await etat(p);
  ok('A1 · mode allumé, « #palier-2 » : l\'écran du palier 2 est montré', e.h2.some(t => /^2\s*·/.test(t)) && !e.h2.some(t => /^1\s*·/.test(t)), e.ou + ' | ' + e.h2.join(' / ').slice(0, 80));
  ok('A2 · la barre dit le même écran', e.rail.findIndex(x => x.ici) >= 1 && /palier|Esquisser|2 ·/i.test((e.rail.find(x => x.ici) || {}).dit || ''), (e.rail.find(x => x.ici) || {}).dit);
  await p.evaluate(() => { location.hash = '#palier-7'; }); await p.waitForTimeout(400);
  e = await etat(p);
  ok('A3 · l\'ancre change dans la page ouverte (« #palier-7 ») : l\'écran suit', e.h2.some(t => /^7\s*·/.test(t)), e.h2.join(' / ').slice(0, 80));
  await p.goto(pathToFileURL(TP5).href, { waitUntil: 'load' }); await p.waitForTimeout(400);
  e = await etat(p);
  ok('A4 · sans ancre, la page rouvre là où l\'élève s\'était arrêté (palier 7)', e.h2.some(t => /^7\s*·/.test(t)), e.h2.join(' / ').slice(0, 80));
  await p.goto(pathToFileURL(TP5).href + '#ancre-qui-n-existe-pas', { waitUntil: 'load' }); await p.waitForTimeout(400);
  e = await etat(p);
  ok('A5 · une ancre inconnue ne déplace rien', e.h2.some(t => /^7\s*·/.test(t)), e.h2.join(' / ').slice(0, 80));
  ok('A6 · aucune erreur JavaScript', err.length === 0, err.slice(0, 2).join(' | '));
  await ctx.close();
}
// ── B · les écrans « vus »
{
  const { ctx, p, err } = await neuf();
  await p.goto(pathToFileURL(BIS).href, { waitUntil: 'load' }); await p.waitForTimeout(500);
  await p.click('#msRail button.ms-pas[data-k="5"]'); await p.waitForTimeout(300);
  let e = await etat(p);
  ok('B1 · saut de l\'écran 1 à l\'écran 6 : les écrans 2 à 5 ne sont pas annoncés « vus »', e.rail.slice(1, 5).every(x => !x.fait && !/, vu$/.test(x.dit)), e.rail.slice(0, 6).map(x => x.fait ? 'vu' : '·').join(' '));
  ok('B2 · l\'écran 1, ouvert puis dépassé, est « vu »', e.rail[0].fait && /, vu$/.test(e.rail[0].dit), e.rail[0].dit);
  await p.click('#msRail button.ms-pas[data-k="2"]'); await p.waitForTimeout(250);
  await p.click('#msRail button.ms-pas[data-k="5"]'); await p.waitForTimeout(250);
  e = await etat(p);
  ok('B3 · l\'écran 3, ouvert ensuite, devient « vu » ; les écrans 2, 4 et 5 restent éteints', e.rail[2].fait && !e.rail[1].fait && !e.rail[3].fait && !e.rail[4].fait, e.rail.slice(0, 6).map(x => x.fait ? 'vu' : '·').join(' '));
  // en avançant écran par écran, rien ne change : chaque écran dépassé est « vu »
  const c2 = await neuf();
  await c2.p.goto(pathToFileURL(BIS).href, { waitUntil: 'load' }); await c2.p.waitForTimeout(500);
  for (let i = 0; i < 4; i++) { await c2.p.click('#msSuiv'); await c2.p.waitForTimeout(200); }
  e = await etat(c2.p);
  ok('B4 · en avançant par « Suivant », les quatre écrans dépassés sont « vus »', e.rail.slice(0, 4).every(x => x.fait) && !e.rail[4].fait, e.rail.slice(0, 6).map(x => x.fait ? 'vu' : '·').join(' '));
  // une mémoire d'avant le 04/12/2026 (sans « vus ») : la barre reste allumée comme elle l'était
  const cle = await c2.p.evaluate(() => Object.keys(localStorage).find(k => k.startsWith('mission:')));
  await c2.p.evaluate(k => { const m = JSON.parse(localStorage.getItem(k)); delete m.vus; localStorage.setItem(k, JSON.stringify(m)); }, cle);
  await c2.p.goto(pathToFileURL(BIS).href, { waitUntil: 'load' }); await c2.p.waitForTimeout(500);
  e = await etat(c2.p);
  ok('B5 · une mémoire sans « vus » (avant le 04/12/2026) garde ses quatre écrans allumés', !!cle && e.rail.slice(0, 4).every(x => x.fait), (cle || 'pas de clé') + ' · ' + e.rail.slice(0, 6).map(x => x.fait ? 'vu' : '·').join(' '));
  ok('B6 · aucune erreur JavaScript', err.length === 0 && c2.err.length === 0, err.concat(c2.err).slice(0, 2).join(' | '));
  await ctx.close(); await c2.ctx.close();
}
await b.close();
if (!T.length) { console.log('⛔ EN PANNE : aucun test joué'); process.exit(2); }
for (const t of T) console.log((t.ok ? '  ✔ ' : '  ✘ ') + t.nom + (t.ok || !t.detail ? '' : '\n      → ' + t.detail));
const rates = T.filter(t => !t.ok).length;
console.log(`══ banc ancre et écrans vus : ${T.length - rates} / ${T.length} ══`);
process.exit(rates ? 1 : 0);
