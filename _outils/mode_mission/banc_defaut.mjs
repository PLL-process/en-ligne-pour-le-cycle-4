// Banc du mode mission « allumé d'emblée » (décision de Pascal du 14/11/2026) — sur chaque page du dépôt qui porte le
// mode mission : les séquences, et depuis le 25/11/2026 les ateliers, les TP, les cahiers, les activités.
//   node _outils/mode_mission/banc_defaut.mjs [--filtre <texte>]
// Un navigateur d'élève (navigator.webdriver faux) :
//   · arrive en mission à sa première visite, sur toute page dont le mode reconnaît les séances ;
//   · « 📄 Page complète » le ramène à la page qui défile, et la page s'en souvient au rechargement ;
//     — sauf une séquence ou un TP forcé (clé de voûte n°391, 20/12/2026) : ils reviennent en mission au rechargement,
//       et un TP forcé ne montre pas le bouton à l'élève ;
//   · « 🎮 Mode mission » l'y renvoie, et la page s'en souvient aussi ;
//   · une sauvegarde effacée (stockage vidé) le remet en mission ;
//   · imprimé en mission, il sort la même fiche que la page complète (tout ce qui cache est sous @media screen) ;
//   · sur une page sans bouton d'effacement (un TP, une activité : elle n'enregistre rien), le mode ne laisse dans le
//     navigateur que le choix d'affichage — ni écran, ni étoile, ni réussite n'attend l'élève suivant (n°322).
// Un robot de test (navigator.webdriver vrai, le défaut de Playwright) ouvre la page complète : c'est ce que les
// autres bancs et les contrôles du dépôt mesurent.
// Sortie 0 si tout passe, 1 sinon. Ne dépend d'aucun réseau.
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const i = process.argv.indexOf('--filtre'); const FILTRE = i > 0 ? process.argv[i + 1] : '';
const pages = [];
(function lire(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const c = path.join(d, e.name);
    if (e.isDirectory()) { if (!/^(\.|node_modules|_archive)/.test(e.name)) lire(c); }
    else if (/\.html$/.test(e.name) && /^theme-/.test(path.relative(RACINE, c)) && (!FILTRE || c.includes(FILTRE))
      && fs.readFileSync(c, 'utf8').includes('<!-- mode-mission v1 : début')) pages.push(c);
  }
})(RACINE);
pages.sort();
if (!pages.length) { console.log('⛔ aucune page à mode mission lue'); process.exit(2); }

const refus = []; let reconnues = 0, telles = [], effacees = 0, sansBouton = 0; const sansCle = [];
const b = await chromium.launch();
const eleve = await b.newContext({ viewport: { width: 390, height: 844 } });
await eleve.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false, configurable: true }); });
const robot = await b.newContext({ viewport: { width: 390, height: 844 } });
const etat = (p) => p.evaluate(() => ({ ms: document.body.classList.contains('ms'), bouton: !!document.getElementById('btnMission') }));
const texteImprime = (p) => p.evaluate(() => {
  const vu = (e) => { for (let x = e; x; x = x.parentElement) { const c = getComputedStyle(x); if (c.display === 'none' || c.visibility === 'hidden') return false; } return true; };
  return [...document.querySelectorAll('h2,h3,legend,label,p,li,td')].filter(vu).map((e) => e.textContent.trim()).join('\n').length;
});

for (const page of pages) {
  const rel = path.relative(RACINE, page), url = pathToFileURL(page).href, faute = (m) => refus.push(rel + ' — ' + m);
  const p = await eleve.newPage(); const err = []; p.on('pageerror', (e) => err.push(e.message));
  await p.goto(url, { waitUntil: 'load' }); await p.evaluate(() => { localStorage.clear(); sessionStorage.clear(); });
  await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(250);
  let e = await etat(p);
  if (!e.bouton) { telles.push(rel); faute(e.ms ? 'mission allumée sans bouton pour la quitter' : 'la page porte le mode mission, et le mode ne reconnaît pas son gabarit : aucun bouton'); await p.close(); continue; }
  reconnues++;
  /* une page qui s'ouvre toujours en mission (20/12/2026) : un TP forcé (<meta name="mode-mission" content="force">,
     sans bouton « Page complète » pour l'élève) ou une séquence (le bouton reste, pour la visite en cours seulement) */
  const force = await p.evaluate(() => !!document.querySelector('meta[name="mode-mission"][content~="force"]'));
  const ouvre = force || /^sequence[-_]/i.test(path.basename(page));
  if (force && await p.evaluate(() => { const q = document.getElementById('msQuitter'); return !!q && !!q.offsetParent; })) faute('mission forcée : le bouton « 📄 Page complète » est visible');
  if (!e.ms) faute('première visite d\'un élève : la page ne s\'ouvre pas en mission');
  // imprimée en mission, la fiche est celle de la page complète
  await p.emulateMedia({ media: 'print' }); const enMission = await texteImprime(p); await p.emulateMedia({ media: 'screen' });
  await p.evaluate(() => document.getElementById('msQuitter').click()); await p.waitForTimeout(150);
  await p.emulateMedia({ media: 'print' }); const pleine = await texteImprime(p); await p.emulateMedia({ media: 'screen' });
  if (Math.abs(enMission - pleine) > Math.max(40, pleine * 0.02)) faute(`imprimée en mission, la fiche diffère de la page complète (${enMission} contre ${pleine} caractères)`);
  if ((await etat(p)).ms) faute('« 📄 Page complète » ne quitte pas la mission');
  await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(200);
  /* Chromium écrit `localStorage` en deux temps : rechargée dans les millisecondes qui suivent l'écriture, une page ne la
     retrouve pas toujours (mesuré le 25/11/2026, machine chargée : 3 sur 150 ; banc_lecture.mjs le dit). Aucun élève ne
     recharge si vite : avant de refuser, on rejoue le geste une fois, en laissant au navigateur le temps d'écrire. */
  if (!ouvre && (await etat(p)).ms) {
    await p.evaluate(() => document.getElementById('msQuitter').click()); await p.waitForTimeout(900);
    await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(200);
  }
  if (!ouvre && (await etat(p)).ms) faute('après « 📄 Page complète » et un rechargement, la page revient en mission');
  if (ouvre && !(await etat(p)).ms) faute('séquence ou TP forcé : après « 📄 Page complète » et un rechargement, la page ne revient pas en mission');
  await p.evaluate(() => document.getElementById('btnMission').click()); await p.waitForTimeout(150); await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(200);
  if (!(await etat(p)).ms) faute('après « 🎮 Mode mission » et un rechargement, la page ne revient pas en mission');
  // « Effacer ma sauvegarde » : la page retire sa propre clé (KEY) puis se recharge. La page avait enregistré quelque chose
  // (sa clé existe) quand l'élève a choisi la page complète ; sa clé disparue, l'élève suivant arrive en mission.
  // La clé : `KEY` quand elle est globale ; sinon celle que le source déclare (KEY, cle ou CLE, de valeur « seq_… ») —
  // dans près d'une séquence sur deux elle vit dans une fonction, et ce banc sautait alors l'épreuve (20/11/2026).
  const cle = await p.evaluate(() => { try { if (typeof KEY === 'string') return KEY; } catch (e) {}
    const src = [...document.scripts].filter((s) => !s.src && !/json/.test(s.type || '')).map((s) => s.textContent).join('\n');
    const m = /(?:const|let|var)\s+(?:KEY|cle|CLE)\s*=\s*"(seq_[^"]+)"/.exec(src); return m ? m[1] : null; });
  if (!cle) sansCle.push(rel);
  if (cle) {
    effacees++;
    await p.evaluate((k) => { localStorage.setItem(k, '{}'); document.getElementById('msQuitter').click(); }, cle); await p.waitForTimeout(100);
    await p.evaluate((k) => localStorage.removeItem(k), cle); await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(200);
    if (!(await etat(p)).ms) faute('« Effacer ma sauvegarde » (la clé de la page retirée) : la page ne revient pas en mission');
  }
  // un navigateur neuf (stockage vide) : la mission
  await p.evaluate(() => document.getElementById('msQuitter').click()); await p.waitForTimeout(100);
  await p.evaluate(() => localStorage.clear()); await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(200);
  if (!(await etat(p)).ms) faute('stockage vide : la page ne revient pas en mission');
  // une page sans bouton d'effacement : deux écrans plus loin, le navigateur ne garde que le choix d'affichage
  if (!(await p.$('#btnReset, #btnEffacer, #btn-effacer, #clear'))) {
    sansBouton++;
    for (let j = 0; j < 2; j++) { await p.evaluate(() => { const x = document.getElementById('msSuiv'); if (x && !x.hidden) x.click(); }); await p.waitForTimeout(80); }
    const reste = await p.evaluate(() => { let m = null; try { const c = decodeURIComponent(location.pathname).split('/'), f = c.pop(), d = c.pop(); m = JSON.parse(localStorage.getItem('mission:' + (d ? d + '/' : '') + f) || 'null'); } catch (x) {}
      return m ? Object.keys(m).filter((c) => c !== 'v' && c !== 'on') : null; });
    if (reste === null) faute('page sans bouton d\'effacement : le choix d\'affichage n\'est pas gardé');
    else if (reste.length) faute('page sans bouton d\'effacement : le mode garde dans le navigateur « ' + reste.join(', ') + ' » — rien que l\'élève suivant ne doive trouver');
  }
  if (err.length) faute('erreur JS : ' + err[0]);
  await p.close();
  const r = await robot.newPage(); await r.goto(url, { waitUntil: 'load' }); await r.evaluate(() => localStorage.clear());
  await r.reload({ waitUntil: 'load' }); await r.waitForTimeout(200);
  if ((await etat(r)).ms) faute('un robot de test arrive en mission : les bancs ne mesureraient plus la page complète');
  await r.close();
}
await b.close();
console.log(`${pages.length} page(s) à mode mission · ${reconnues} s'ouvrent en mission pour l'élève · ${telles.length} s'ouvrent telles quelles (gabarit non reconnu)`);
for (const t of telles) console.log('   · telle quelle : ' + t);
console.log(`« Effacer ma sauvegarde » éprouvé sur ${effacees} page(s)` + (sansCle.length ? ` · ${sansCle.length} sans clé « seq_… » lue (épreuve sautée)` : ''));
for (const t of sansCle) console.log('   · sans clé lue : ' + t);
console.log(`${sansBouton} page(s) sans bouton d'effacement : le mode n'y garde que le choix d'affichage`);
if (refus.length) { for (const r of refus) console.log('❌ ' + r); process.exit(1); }
console.log('✅ chaque page à mode mission s\'ouvre en mission pour l\'élève, se quitte et s\'en souvient (une séquence et un TP forcé y reviennent), revient en mission après une sauvegarde effacée, s\'imprime entière ; un robot de test ouvre la page complète');
