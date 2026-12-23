// banc_tout_effacer.mjs — « 🗑 Tout effacer » est-il à portée, là où l'élève travaille ? (règle d'or n°322, point 5)
//
// Pascal, le 23/12/2026 : « Il faudrait aussi vérifier que dans toutes les séquences et TP le bouton "Tout effacer" est présent. »
// Lire le source ne suffit pas : ce jour-là, une séquence l'avait au bas de sa page complète, et la mission — ce que l'élève voit en
// arrivant — ne le montrait à aucun écran ; un TP ne le montrait qu'à son bilan. Ce banc ouvre chaque séquence et chaque TP, entre en
// mission, et cherche le bouton à l'écran 1 puis à l'écran 3, sur un ordinateur (1 280 px) et sur un téléphone (390 px), puis en page
// complète. Ce qu'il efface vraiment : `banc_effacement.mjs`. Son nom et sa note : `controle_sauvegarde_locale.py`.
//
//   node _outils/banc_tout_effacer.mjs [--muet] [page.html | dossier …]     (sans chemin : les séquences et les TP des trois thèmes)
// Sortie : 0 à portée partout · 1 une page ne le montre pas · 2 rien joué (n°299).
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const DEPOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), args = process.argv.slice(2), MUET = args.includes('--muet'), chemins = args.filter(a => !a.startsWith('--')), NOM = '🗑 Tout effacer', out = [];
const tour = d => { for (const f of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, f.name); if (f.isDirectory()) { if (!/^(_|\.|node_modules)/.test(f.name)) tour(p); } else if (/^(sequence|tp)[-_].*\.html$/.test(f.name)) out.push(p); } };
for (const r of chemins.length ? chemins : fs.readdirSync(DEPOT).filter(d => d.startsWith('theme-')).map(d => path.join(DEPOT, d))) { const a = path.resolve(r); if (fs.existsSync(a)) fs.statSync(a).isDirectory() ? tour(a) : out.push(a); }
if (!out.length) { console.log('✘ aucune séquence, aucun TP : rien n\'a été joué'); process.exit(2); }
const VOIR = (n) => [...document.querySelectorAll('button')].some(b => { const r = b.getBoundingClientRect(); return b.textContent.trim() === n && r.width > 1 && r.height > 1 && b.checkVisibility(); });
const b = await chromium.launch(), file = out.sort().map((f, i) => [f, i]), R = [];
async function un() { while (file.length) { const [f, i] = file.shift(), manque = [];
  for (const [ou, width, height] of [['ordinateur', 1280, 800], ['téléphone', 390, 844]]) { const p = await b.newPage({ viewport: { width, height } }); try {
    await p.goto(pathToFileURL(f).href); await p.waitForTimeout(400); if (!(await p.evaluate(VOIR, NOM))) manque.push('page complète, ' + ou);
    if (await p.evaluate(() => { const m = document.getElementById('btnMission'); if (m && !document.body.classList.contains('ms')) m.click(); return !!m; })) { await p.waitForTimeout(350);
      for (const e of [1, 3]) { if (e === 3) { for (let k = 0; k < 2; k++) { await p.evaluate(() => { const s = document.getElementById('msSuiv'); if (s) s.click(); }); await p.waitForTimeout(250); } } if (!(await p.evaluate(VOIR, NOM))) manque.push('mission, écran ' + e + ', ' + ou); } }
  } catch (e) { manque.push('page non ouverte : ' + String(e).slice(0, 90)); } await p.close(); }
  R[i] = [path.relative(DEPOT, f), manque]; } }
await Promise.all([un(), un(), un()]); await b.close();
const mauvais = R.filter(r => r[1].length); if (!MUET) for (const [f, m] of mauvais) console.log('❌ ' + f + '\n     « ' + NOM + ' » ne se voit pas — ' + m.join(' · '));
console.log((mauvais.length ? '✘' : '✅') + ' « ' + NOM + ' » : ' + (R.length - mauvais.length) + ' séquence(s) et TP sur ' + R.length + ' l\'ont à portée (page complète, mission aux écrans 1 et 3 ; ordinateur et téléphone)');
process.exit(mauvais.length ? 1 : 0);
