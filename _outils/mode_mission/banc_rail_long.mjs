/* Banc « barre longue » du mode mission (audit design du 21/12/2026, D1).
 *
 *     node _outils/mode_mission/banc_rail_long.mjs
 *
 * Au-delà de 20 écrans, la barre d'avancement n'est plus faite de boutons : un dessin (des <span>), hors de l'ordre de
 * tabulation, caché aux lecteurs d'écran ; « écran n sur N » reste écrit ; « Suivant » avance ; la souris peut encore
 * cliquer un pas. Jusqu'à 20 écrans, rien ne change : un bouton par écran.
 * Joué sur un TP de l'atelier CAO (83 écrans) et sur une séquence courte, en vue élève (téléphone tactile de 390 px).
 * Sortie (n°299) : 0 tout passe · 1 un cas échoue · 2 banc impossible.
 */
import path from 'path'; import fs from 'fs'; import { fileURLToPath } from 'url';
const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const LONG = 'theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/tp_5e_de_onshape.html';
const COURT = 'theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/sequence_5e_C4.1-C4.8_lampadaire_intelligent.html';
let chromium;
try { ({ chromium } = await import('playwright')); } catch (e) { console.log('✘ banc impossible : Playwright absent'); process.exit(2); }
for (const f of [LONG, COURT]) if (!fs.existsSync(path.join(RACINE, f))) { console.log('✘ banc impossible : page absente ' + f); process.exit(2); }
const b = await chromium.launch(); let ok = 0, total = 0; const erreurs = [];
const cas = (t, c) => { total++; if (c) ok++; console.log((c ? '  ✔ ' : '  ✘ ') + t); };
const ouvrir = async (f) => {
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  await c.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));
  const p = await c.newPage(); p.on('pageerror', e => erreurs.push(e.message));
  await p.goto('file://' + path.join(RACINE, f)); await p.waitForSelector('#msRail .ms-pas'); return p;
};
const etat = (p) => p.evaluate(() => { const r = document.getElementById('msRail'); return {
  pas: r.querySelectorAll('.ms-pas').length, boutons: r.querySelectorAll('button').length, cache: r.parentNode.getAttribute('aria-hidden'),
  long: r.classList.contains('ms-long'), ici: [...r.querySelectorAll('[data-k]')].findIndex(x => x.classList.contains('ici')),
  ou: document.getElementById('msOu').textContent + ' ' + (document.querySelector('.ms-tete') || document.body).textContent,
  focus: [...r.querySelectorAll('.ms-pas')].filter(x => x.tabIndex >= 0).length }; });
let p = await ouvrir(LONG); let e = await etat(p);
cas(`L1 · barre longue (${e.pas} écrans) : aucun bouton, aucun arrêt de tabulation`, e.pas > 20 && e.boutons === 0 && e.focus === 0 && e.long);
cas('L2 · la barre est cachée aux lecteurs d\'écran, « écran 1 sur N » reste écrit', e.cache === 'true' && new RegExp('1 sur ' + e.pas).test(e.ou));
await p.click('#msSuiv'); await p.waitForTimeout(250); let e2 = await etat(p);
cas('L3 · « Suivant » avance d\'un écran et la barre le montre', e2.ici === e.ici + 1);
await p.evaluate(() => document.querySelector('#msRail [data-k="0"]').click()); await p.waitForTimeout(250); e2 = await etat(p);
cas('L4 · un clic de souris sur un pas y mène encore', e2.ici === 0);
await p.close();
p = await ouvrir(COURT); e = await etat(p);
cas(`L5 · barre courte (${e.pas} écrans) : un bouton par écran, visible des lecteurs d'écran`, e.pas <= 20 && e.boutons === e.pas && e.cache === null && !e.long);
await p.close(); await b.close();
cas('L6 · aucune erreur JavaScript', erreurs.length === 0);
console.log(`══ banc barre longue : ${ok} / ${total} ══`); process.exit(ok === total ? 0 : 1);
