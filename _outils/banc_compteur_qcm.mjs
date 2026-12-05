// Banc du compteur des QCM (04/12/2026) — « Question 3 / 10 · n° 7 de la banque ».
//   node _outils/banc_compteur_qcm.mjs [qcm.html …]        (sans argument : tous les QCM qui portent le moteur du gabarit)
// Audit externe du 01/12/2026 : en mode « 10 questions », la page montrait dix boutons et écrivait « Question 1 / 30 ».
// Pour chaque QCM : parcours complet (place et total de la banque, pas de mention de banque) ; « 10 questions » (place
// sur 10, numéro de banque égal à celui du bouton de la grille, et il suit « Suivant ») ; « Entraînement mélangé »
// (place sur le total, numéro de banque) ; retour au parcours complet.
// Sortie : 0 · 1 un refus au moins · 2 EN PANNE (aucun QCM joué, n°299).
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
let pages = process.argv.slice(2).filter(a => !a.startsWith('--')).map(a => path.resolve(a));
if (!pages.length) {
  const voir = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.name.startsWith('.') || e.name === 'node_modules' || e.name.startsWith('_') ? [] :
    e.isDirectory() ? voir(path.join(d, e.name)) : /^qcm.*\.html$/.test(e.name) ? [path.join(d, e.name)] : []);
  pages = fs.readdirSync(RACINE).filter(n => n.startsWith('theme-')).flatMap(t => voir(path.join(RACINE, t)));
}
pages = pages.filter(f => fs.existsSync(f) && fs.readFileSync(f, 'utf-8').includes('data-mode="dix"'));
if (!pages.length) { console.log('⛔ EN PANNE : aucun QCM du gabarit à jouer (n°299).'); process.exit(2); }
const b = await chromium.launch(); let refusTotal = 0, joues = 0;
const lire = p => p.evaluate(() => ({ num: document.getElementById('qNum').textContent, tot: document.getElementById('qTot').textContent,
  banque: (document.getElementById('qBanque') || {}).textContent || '', ligne: document.getElementById('qNum').parentElement.textContent.replace(/\s+/g, ' ').trim(),
  grille: [...document.querySelectorAll('#grille button')].map(x => x.textContent.trim()), actuelle: (document.querySelector('#grille button.actuelle') || {}).textContent || '' }));
for (const PAGE of pages) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
  const err = []; p.on('pageerror', e => err.push(e.message)); p.on('dialog', d => d.dismiss());
  await p.goto(pathToFileURL(PAGE).href, { waitUntil: 'load' }); await p.waitForTimeout(250);
  const refus = [], N = await p.evaluate(() => typeof QUESTIONS !== 'undefined' ? QUESTIONS.length : 0);
  if (!N) { console.log('❌ ' + path.relative(RACINE, PAGE) + '\n   · la banque QUESTIONS est introuvable'); refusTotal++; await ctx.close(); continue; }
  joues++;
  const mode = async m => { await p.evaluate(m => document.querySelector('[data-mode="' + m + '"]').click(), m); await p.waitForTimeout(120); };
  await mode('complet'); let e = await lire(p);
  if (!(e.num === '1' && e.tot === String(N) && e.banque === '')) refus.push('parcours complet : « ' + e.ligne + ' » (attendu : Question 1 / ' + N + ', sans mention de banque)');
  await mode('dix'); e = await lire(p);
  if (!(e.grille.length === 10 && e.num === '1' && e.tot === '10' && e.banque === ' · n° ' + e.actuelle + ' de la banque' && e.actuelle === e.grille[0]))
    refus.push('10 questions, première : « ' + e.ligne + ' » · grille ' + e.grille.join(',') + ' (attendu : Question 1 / 10 · n° ' + e.grille[0] + ' de la banque)');
  await p.click('#btnSuiv'); await p.waitForTimeout(120); e = await lire(p);
  if (!(e.num === '2' && e.tot === '10' && e.banque === ' · n° ' + e.grille[1] + ' de la banque'))
    refus.push('10 questions, après « Suivant » : « ' + e.ligne + ' » (attendu : Question 2 / 10 · n° ' + e.grille[1] + ' de la banque)');
  if (await p.$('[data-mode="melange"]')) { await mode('melange'); e = await lire(p);
    if (!(e.tot === String(N) && /^ · n° \d+ de la banque$/.test(e.banque) && e.banque === ' · n° ' + e.actuelle + ' de la banque' && Number(e.num) === e.grille.indexOf(e.actuelle) + 1))
      refus.push('entraînement mélangé : « ' + e.ligne + ' » · question en cours n° ' + e.actuelle); }
  await mode('complet'); e = await lire(p);
  if (!(e.tot === String(N) && e.banque === '' && e.num === e.actuelle)) refus.push('retour au parcours complet : « ' + e.ligne + ' »');
  if (err.length) refus.push('erreur JavaScript : ' + err[0]);
  if (refus.length) { refusTotal++; console.log('❌ ' + path.relative(RACINE, PAGE)); refus.forEach(r => console.log('   · ' + r)); }
  await ctx.close();
}
await b.close();
if (!joues) { console.log('⛔ EN PANNE : aucun QCM joué (n°299).'); process.exit(2); }
console.log(`══ compteur des QCM : ${joues} QCM joué(s), ${refusTotal ? refusTotal + ' refusé(s)' : 'aucun refus'} ══`);
process.exit(refusTotal ? 1 : 0);
