// Règle d'or n°394 — la correction donne-t-elle la réponse de chaque question à choix, et la bonne ?
//   node _outils/demonstration/banc_questions.mjs [--ecrire] [--liste] [page.html…]      (sans page : tout le site)
// La bonne réponse est celle que la page elle-même attend (prise `_mission.cle` du mode mission), jamais la donnée.
//   Q1 ✘  la réponse écrite par questions.py n'est pas celle que la page attend, ou l'intitulé a changé ;
//   Q2 ✘  le bloc « Les réponses, une par une » n'est pas dans la correction de l'activité ;
//   Q3 ✘  une page a plus de réponses absentes de sa correction que ne le dit `etat_questions.json` (il ne peut que baisser).
// Une réponse de moins de quatre signes (« oui », un numéro d'étape) ne se retrouve pas dans un texte : non jugée.
// Non mesuré : que la raison soit la bonne. Une réponse retrouvée dans la correction peut y être sans sa raison : à lire.
import { chromium } from 'playwright';
import { execSync } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';

const RACINE = path.resolve(import.meta.dirname, '../..'), ETAT = path.join(import.meta.dirname, 'etat_questions.json'), args = process.argv.slice(2);
const donnees = path.join(import.meta.dirname, 'raisons'), dit = {};
for (const f of fs.existsSync(donnees) ? fs.readdirSync(donnees) : []) { const j = JSON.parse(fs.readFileSync(path.join(donnees, f), 'utf-8')); dit[j.page] = j.questions; }
const demandees = args.filter(a => !a.startsWith('--')).map(a => path.relative(RACINE, path.resolve(a)).split(path.sep).join('/'));
const pages = demandees.length ? demandees : execSync("git ls-files -z theme-*", { cwd: RACINE, maxBuffer: 1 << 28 }).toString().split('\0').filter(f => /\/(sequence|tp|atelier|activite)[^/]*\.html$/.test(f) && !f.includes('_archive'));
const etat = fs.existsSync(ETAT) ? JSON.parse(fs.readFileSync(ETAT, 'utf-8')) : {}, neuf = demandees.length ? { ...etat } : {};
const b = await chromium.launch(); let ko = 0, total = 0, absentes = 0; const file = [...pages], sortie = {};
const lire = () => {
  const nu = x => (x || '').replace(/\s+/g, ' ').trim(), M = document.documentElement._mission, A = []; if (!M || !M.cle) return null;
  const texte = e => { const c = e.cloneNode(true); c.querySelectorAll('button,script,style').forEach(x => x.remove()); return nu(c.textContent); };
  document.querySelectorAll('fieldset[id],select[id]:not([data-interface])').forEach(f => {
    if (f.closest('details.correction')) return; let k; try { k = M.cle(f); } catch (e) { /* champ sans clé */ } if (k === undefined || k === null) return;
    const ok = [...f.querySelectorAll('input[type=radio]')].find(r => r.value === String(k)), et = ok && (ok.closest('label') || f.querySelector('label[for="' + ok.id + '"]')), so = [...(f.options || [])].find(o => o.value === String(k)), a = et ? texte(et) : so ? nu(so.textContent) : String(k);
    let n = f.parentElement, cor = null;
    while (n && !cor) { cor = [...n.querySelectorAll('details.correction,details.corrige,details.correction-complete')].find(d => (f.compareDocumentPosition(d) & 4) && !/Revoir|jumeau/.test((d.querySelector('summary') || d).textContent)); n = n.parentElement; }
    const L = f.querySelector('legend'), blocs = cor ? [...cor.querySelectorAll('.dm-questions li')].map(x => nu(x.textContent)) : [];
    A.push({ id: f.id, q: L ? texte(L) : '', a, dans: a.length < 4 || !!cor && nu(cor.textContent).toLowerCase().includes(a.toLowerCase().replace(/[.…]+$/, '').slice(0, 45)), blocs, cor: !!cor });
  });
  return A;
};
await Promise.all(Array.from({ length: 5 }, async () => {
  while (file.length) { const f = file.shift(), p = await b.newPage(); await p.goto(pathToFileURL(path.join(RACINE, f)).href); await p.waitForTimeout(300); sortie[f] = await p.evaluate(lire); await p.close(); }
}));
await b.close();
for (const f of pages) {
  const R = sortie[f]; if (!R) continue; const nom = path.basename(f), par = Object.fromEntries(R.map(x => [x.id, x]));
  for (const q of dit[f] || []) {
    const x = par[q.id]; if (!x) { ko++; console.log(`✘ Q1 ${nom} : « ${q.id} » n'est plus une question de la page`); continue; }
    if (x.a !== q.reponse) { ko++; console.log(`✘ Q1 ${nom} ${q.id} : la page attend « ${x.a} », la correction dit « ${q.reponse} »`); }
    if (x.q && !q.question.endsWith(x.q)) { ko++; console.log(`✘ Q1 ${nom} ${q.id} : l'intitulé a changé (« ${x.q} »)`); }
    if (!x.blocs.some(t => t.includes(q.pourquoi.replace(/\s+/g, ' ')))) { ko++; console.log(`✘ Q2 ${nom} ${q.id} : sa réponse n'est pas dans la correction de son activité`); }
  }
  const m = R.filter(x => x.cor && !x.dans); total += R.length; absentes += m.length; const max = etat[f] || 0;
  if (m.length > max && !args.includes('--ecrire')) { ko++; console.log(`✘ Q3 ${nom} : ${m.length} réponse(s) absente(s) de la correction, ${max} au plus`); }
  if (m.length) neuf[f] = m.length; else delete neuf[f];
  if (args.includes('--liste')) for (const x of m) console.log(`· ${nom} ${x.id} : ${x.q} → ${x.a}`);
}
if (args.includes('--ecrire')) fs.writeFileSync(ETAT, JSON.stringify(Object.fromEntries(Object.entries(neuf).sort()), null, 0).replace(/,"/g, ',\n"') + '\n');
console.log(`${pages.length} page(s) · ${total} question(s) à choix · ${absentes} réponse(s) absente(s) de la correction · ${ko ? '⛔ ' + ko + ' écart(s)' : '✅ aucun écart'} (n°394)`);
process.exit(ko ? 1 : 0);
