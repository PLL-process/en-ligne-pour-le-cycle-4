import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';

/* Règle d'or n°300 (V2 de l'audit, 07/11/2026) : les questions de la page sont des groupes de boutons
   radio (fieldset.qcm-groupe) qui portent leur valeur. selectOption et fill visant un groupe cochent la
   proposition qui porte cette valeur — la leçon de la vague du 20/09 : on vise la VALEUR, jamais la
   position. Rien d'autre du banc ne change. */
function _groupesRadio(page){
  const origIV = page.inputValue.bind(page);
  page.inputValue = async (sel, ...reste) => {
    const groupe = typeof sel === 'string' && await page.evaluate(s => { const e = document.querySelector(s); return !!(e && e.tagName === 'FIELDSET' && e.classList.contains('qcm-groupe')); }, sel);
    return groupe ? page.evaluate(s => document.querySelector(s).value, sel) : origIV(sel, ...reste);
  };
  for (const nom of ['selectOption', 'fill']) {
    const orig = page[nom].bind(page);
    page[nom] = async (sel, val, ...reste) => {
      const groupe = typeof sel === 'string' && await page.evaluate(s => { const e = document.querySelector(s); return !!(e && e.tagName === 'FIELDSET' && e.classList.contains('qcm-groupe')); }, sel);
      if (!groupe) return orig(sel, val, ...reste);
      // comme Playwright sur un <select> : une chaîne vise la valeur OU le libellé ; {index}, {value}, {label} sont acceptés
      const v = (val && typeof val === 'object') ? val : { label: String(val), value: String(val) };
      const ok = await page.evaluate(([s, v]) => {
        const e = document.querySelector(s); const inputs = [...e.querySelectorAll('input[type=radio]')];
        const lib = i => (e.querySelector('label[for="' + i.id + '"]') || {}).textContent?.trim();
        const c = v.index !== undefined ? inputs[v.index]
          : inputs.find(i => i.value === v.value) || inputs.find(i => lib(i) === v.label);
        if (!c) return false;
        c.checked = true; c.dispatchEvent(new Event('change', {bubbles: true})); return true;
      }, [sel, v]);
      if (!ok) throw new Error('aucune proposition \u00ab ' + JSON.stringify(v) + ' \u00bb dans ' + sel);
    };
  }
  return page;
}
import { readFileSync } from 'fs';
/* 22/12/2026 — sans argument, ce banc prend les fichiers de son dossier : un test qu'on ne sait pas
   lancer n'est pas lancé, et ses défauts passent inaperçus. */
if (process.argv.length < 3) {
  process.chdir(new URL('.', import.meta.url).pathname);
  process.argv.push('sequence_3e_C7.4_energie-de-la-station.html', '3e', 'reponses_3e_C7.4.json');
}
const f = process.argv[2], niveau = process.argv[3];
const b = await chromium.launch();
const p = _groupesRadio(await b.newPage());
const err = [], fail = [], dlg = [];
p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });
p.on('requestfailed', r => fail.push(r.url()));
p.on('dialog', async d => { dlg.push(d.message()); await d.dismiss(); });
const T = []; const ok = (n, c, d = '') => T.push({ n, ok: !!c, d });
/* Séances à onglets (vague de la règle d'or n°311, 04/11/2026) : une activité n'est plus à l'écran au chargement. Avant d'agir
 * sur un champ, on ouvre, comme l'élève, l'onglet de la séance qui le porte ; un champ de l'ouverture se trouve à la séance 1
 * (dès la séance 2, il est replié dans le volet « Rappel »). Le banc suit les séances 1 et 2 ; à la séance 3, il est rangé. */
async function ouvrirSeanceDe(sel) {
  const id = await p.evaluate(s => {
    const e = document.querySelector(s); if (!e) return null;
    const pan = e.closest('.seance-panel');
    if (pan) return pan.classList.contains('active') ? null : pan.id;
    const v = e.closest('#ouverture');
    return v && !v.open ? document.querySelector('.seance-tab').dataset.panel : null;
  }, sel);
  if (id) { await p.click('.seance-tab[data-panel="' + id + '"]'); await p.waitForTimeout(80); }
}
const src = readFileSync(f, 'utf8');
await p.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await p.waitForTimeout(500);

ok('charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('aucune requête échouée', fail.length === 0, fail.slice(0, 2).join(' | '));
ok('aucune boîte modale', dlg.length === 0);

const SRC = ['Pile 9 V alcaline', '4 piles AA alcalines', 'Accu Li-ion 18650 rechargeable',
  'Secteur — adaptateur USB scellé', 'Panneau solaire 1 W crête + accu'];

const ATT = {
  '5e': { tot: '2,78', pile: '24 heures', part0: 81.1, nCons: 3, solOk: true },
  '4e': { tot: '5,87', pile: '11 heures', part0: 92.0, nCons: 5, solOk: false },
  '3e': { tot: '6,04', pile: '11 heures', part0: 89.4, nCons: 5, solOk: false },
}[niveau];

// ── le banc calcule ────────────────────────────────────────────────────────
ok('le total du jour est juste', (await p.textContent('#etot')) === ATT.tot + ' Wh',
   await p.textContent('#etot'));
ok('autant de lignes que de consommateurs',
   (await p.$$eval('table.conso tr', n => n.length)) === ATT.nCons + 2,
   String(await p.$$eval('table.conso tr', n => n.length)));

await p.selectOption('#src', SRC[0]);
ok('pile 9 V : énergie stockée 4,95 Wh', (await p.textContent('#sBrute')) === '4,95 Wh',
   await p.textContent('#sBrute'));
ok('pile 9 V : rendement 56 % (5 V ÷ 9 V)', (await p.textContent('#sRend')) === '56 %',
   await p.textContent('#sRend'));
ok('pile 9 V : énergie utile 2,8 Wh', (await p.textContent('#sUtile')) === '2,8 Wh',
   await p.textContent('#sUtile'));
ok('pile 9 V : autonomie annoncée', (await p.textContent('#verdict')).includes(ATT.pile),
   (await p.textContent('#verdict')).slice(0, 70));

await p.selectOption('#src', SRC[1]);
ok('4 AA : rendement 83 % (5 V ÷ 6 V)', (await p.textContent('#sRend')) === '83 %',
   await p.textContent('#sRend'));
await p.selectOption('#src', SRC[2]);
ok('accu : énergie utile 9,4 Wh', (await p.textContent('#sUtile')) === '9,4 Wh',
   await p.textContent('#sUtile'));

await p.selectOption('#src', SRC[3]);
ok('secteur : autonomie illimitée', (await p.textContent('#verdict')).includes('illimitée'),
   (await p.textContent('#verdict')).slice(0, 60));

await p.selectOption('#src', SRC[4]);
const vsol = await p.textContent('#verdict');
ok('panneau : le verdict raisonne en Wh PAR JOUR',
   (await p.textContent('#sUtile')).includes('PAR JOUR'), await p.textContent('#sUtile'));
ok(ATT.solOk ? 'panneau : il suffit à ce montage' : 'panneau 1 W : il ne suffit pas',
   ATT.solOk ? vsol.includes('il suffit') : vsol.includes('NE SUFFIT PAS'), vsol.slice(0, 95));

// ── éteindre un consommateur ──────────────────────────────────────────────
const avant = await p.textContent('#etot');
await p.uncheck('#ck0');
const apres = await p.textContent('#etot');
ok('éteindre la carte fait chuter le total', avant !== apres, avant + ' → ' + apres);
ok('la ligne éteinte est barrée',
   (await p.getAttribute('#tr0', 'class') || '').includes('eteint'));
await p.check('#ck0');
ok('la barre donne la part exacte de la carte',
   Math.abs((await p.$eval('#pt0', e => parseFloat(e.style.width))) - ATT.part0) < 0.15,
   String(await p.$eval('#pt0', e => parseFloat(e.style.width))));

ok('verrou des cinq sources ouvert', await p.evaluate(() => !!window.__exp.srcAll));
ok('verrou « un consommateur éteint » ouvert', await p.evaluate(() => !!window.__exp.eteint));

// ── structure de la page ──────────────────────────────────────────────────
const duree = await p.$eval('.badge.duree', e => e.textContent.trim());
ok('bandeau de durée présent', /\d+ séances? de \d+ min/.test(duree), duree);
ok('un seul bouton QCM', (await p.$$eval('a.btn[href*="qcm"]', n => n.length)) === 1);
ok('hypothèse d’entrée présente', !!(await p.$('#hyp')));
ok('encadré de sécurité TBT présent', src.includes('très basse tension'));
ok('les trois versions A/B/C sont annoncées',
   ['🅰', '🅱', '🅲'].every(x => src.includes(x)));
ok('aucun marqueur de gabarit non remplacé', !/__[A-Z0-9][A-Z_0-9]*__/.test(src),
   (src.match(/__[A-Z0-9][A-Z_0-9]*__/g) || []).slice(0, 3).join(' '));

// ── les trois séances de 55 min (découpage du 24/10/2026) ──────────────────
ok('bandeau : 3 séances de 55 min', duree.includes('3 séances de 55 min'), duree);
ok('le bandeau de durée a un title et un aria-label',
   await p.$eval('.badge.duree', e => !!e.getAttribute('title') && !!e.getAttribute('aria-label')));
const S = await p.$$eval('section.seance-entete', l => l.map(s => s.id));
ok('trois en-têtes de séance, dans l’ordre', S.join() === 'seance-1,seance-2,seance-3', S.join());
const parSeance = await p.evaluate(() => {
  const out = {}; let cur = null;
  for (const el of document.querySelectorAll('section.card')) {
    if (el.classList.contains('seance-entete')) { cur = el.id; out[cur] = { min: 0, acts: [], clot: [] }; continue; }
    if (!cur) continue;
    const h = el.querySelector('h2'); if (!h) continue;
    const t = h.textContent, m = t.match(/⏱\s*~?\s*(\d+)\s*min/);
    if (m && !/bonus|facultatif/i.test(t)) { out[cur].min += +m[1]; out[cur].acts.push(t.split('—')[0].trim()); }
    if (/bonus/i.test(t)) out[cur].clot.push('Bonus');
    if (/bilan/i.test(t)) out[cur].clot.push('Bilan');
    if (/entraîner/i.test(t)) out[cur].clot.push('QCM');
  }
  return out;
});
for (const [id, m] of Object.entries({ 'seance-1': 45, 'seance-2': 52, 'seance-3': 47 }   /* 03/12/2026 : 3 min de reprise (n°369) en tête des séances 2 et 3 */))
  ok(id + ' : ' + m + ' min d’activités annoncées, au plus 55',
     !!parSeance[id] && parSeance[id].min === m && m <= 55,
     parSeance[id] ? parSeance[id].min + ' min — ' + parSeance[id].acts.join(' + ') : 'absente');
ok('aucune activité avant la séance 1, et 144 min en tout (plus 6 min de reprise)',
   Object.values(parSeance).reduce((s, x) => s + x.min, 0) === 144
   && (await p.evaluate(() => { const s1 = document.getElementById('seance-1');
        return [...document.querySelectorAll('section.card h2')].filter(h => /⏱/.test(h.textContent)
          && (h.compareDocumentPosition(s1) & Node.DOCUMENT_POSITION_FOLLOWING)).length; })) === 0);
ok('clôture à la dernière séance seulement : Bonus → Bilan → QCM',
   !!parSeance['seance-3'] && parSeance['seance-3'].clot.join(' → ') === 'Bonus → Bilan → QCM'
   && !parSeance['seance-1'].clot.length && !parSeance['seance-2'].clot.length,
   parSeance['seance-3'] ? parSeance['seance-3'].clot.join(' → ') : '');
const btns = await p.$$eval('nav.fin-seance a.vers-seance', l => l.map(a => a.getAttribute('href')));
ok('un bouton vers la séance suivante au bas des séances 1 et 2', btns.join() === '#seance-2,#seance-3', btns.join());
const liens = await p.$$eval('.seances-nav a', l => l.map(a => a.getAttribute('href')));
ok('des liens vers les trois séances sous le titre', liens.join() === '#seance-1,#seance-2,#seance-3', liens.join());
ok('chaque lien « banc » mène à un banc qui existe',
   await p.evaluate(() => [...document.querySelectorAll('a[href="#banc"]')].length > 0 && !!document.getElementById('banc')));
await p.setViewportSize({ width: 390, height: 844 });
for (const cible of ['seance-2', 'seance-3']) {
  await p.click(`nav.fin-seance a[href="#${cible}"]`); await p.waitForTimeout(200);
  const top = await p.$eval('#' + cible, e => e.getBoundingClientRect().top);
  ok('à 390 px, le bouton ➡ mène à la séance ' + cible.slice(-1), top >= 0 && top < 160, 'haut à ' + Math.round(top) + ' px');
}
ok('à 390 px, aucun défilement horizontal',
   (await p.evaluate(() => document.documentElement.scrollWidth)) <= 390,
   String(await p.evaluate(() => document.documentElement.scrollWidth)));
await p.setViewportSize({ width: 1280, height: 720 });
await p.evaluate(() => { history.replaceState(null, '', location.pathname); scrollTo(0, 0); });

// ── les activités, répondues juste ────────────────────────────────────────
const REP = JSON.parse(readFileSync(process.argv[4], 'utf8'));
// gestes exigés par les verrous expérientiels de ce niveau
for (const id of (REP.prealable || [])) {
  await ouvrirSeanceDe('#' + id);
  await p.uncheck('#' + id); await p.check('#' + id);
}
if (REP.verrous) for (const v of REP.verrous)
  ok('verrou ' + v + ' ouvert après les gestes exigés',
     await p.evaluate(v => !!window.__exp[v], v));
for (const [n, champs] of Object.entries(REP.activites)) {
  for (const [id, val] of Object.entries(champs)) {
    const el = await p.$('#' + id);
    if (!el) { ok('champ ' + id + ' présent', false); continue; }
    await ouvrirSeanceDe('#' + id);
    const tag = await el.evaluate(e => e.tagName);
    if (tag === 'SELECT') await p.selectOption('#' + id, val);
    else await p.fill('#' + id, val);
  }
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), n);
  const fb = await p.textContent('#fb' + n);
  /* une réponse libre n'est plus « validée » par la page (audit externe, étape 2) : elle est enregistrée, et la page dit
     qu'elle n'est pas corrigée automatiquement (révision du 15/11/2026 : le banc suit la page) */
  const libre = /Réponse enregistrée/.test(fb);
  ok('activité ' + n + (libre ? ' : réponse libre enregistrée, renvoyée à la correction' : ' validée (' + REP.totaux[n] + ')'),
     /* 17/11/2026 : le réinvestissement porte aussi une question notée (la génératrice de l'éolienne) : 2/2 */
     libre ? /^(\d+)\/\1$/.test(REP.totaux[n]) && /pas corrigée automatiquement/.test(fb) : fb.includes(REP.totaux[n]), fb.slice(0, 75));
}

// ── un relevé approximatif est refusé ─────────────────────────────────────
if (REP.refus) {
  await ouvrirSeanceDe('#' + REP.refus.id);
  await p.fill('#' + REP.refus.id, REP.refus.faux);
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.refus.act);
  ok('un relevé approximatif est refusé (' + REP.refus.faux + ')',
     (await p.textContent('#fb' + REP.refus.act)).includes(REP.refus.attendu),
     (await p.textContent('#fb' + REP.refus.act)).slice(0, 45));
  await p.fill('#' + REP.refus.id, REP.refus.juste);
}

// ── persistance ───────────────────────────────────────────────────────────
// ── le billet de sortie (n°330, 27/11/2026) : avant le Bonus, deux zones gardées, deux aides, deux critères ──
const TXT = "Besoin : 3 Wh × 3 jours = 9 Wh ; avec la marge, 10,8 Wh.";
const billet = await p.evaluate(() => {
  const s = document.getElementById('billetSortie'); if (!s) return null;
  const cartes = [...document.querySelectorAll('section.card')], bonus = document.querySelector('section.card.bonus');
  const c = s.querySelector('details.correction')?.textContent || '';
  return { zones: s.querySelectorAll('textarea[data-save]').length, aides: s.querySelectorAll('details.etayage').length,
    criteres: (c.match(/Critère/g) || []).length, contre: (c.match(/✘/g) || []).length,
    boutons: s.querySelectorAll('button').length, avantBonus: !!bonus && cartes.indexOf(s) === cartes.indexOf(bonus) - 1 };
});
ok('un billet de sortie existe', !!billet);
if (billet) {
  ok('billet : deux zones sauvegardées, deux versions étayées', billet.zones === 2 && billet.aides === 2,
    billet.zones + ' zones, ' + billet.aides + ' aides');
  ok('billet : deux critères et des contre-exemples, aucun bouton', billet.criteres === 2 && billet.contre >= 2 && billet.boutons === 0,
    billet.criteres + ' critères, ' + billet.contre + ' ✘, ' + billet.boutons + ' bouton(s)');
  ok('billet : juste avant le Bonus', billet.avantBonus);
  await p.evaluate(() => { const t = document.querySelector('.seance-tab[data-panel="s3"]'); if (t) t.click(); });
  await p.fill('#bs_3e_C7_4_1', TXT);
  await p.evaluate(() => document.getElementById('bs_3e_C7_4_1').blur());
}
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
const [idT, valT] = Object.entries(REP.persistance)[0];
ok('les réponses survivent au rechargement',
   (await p.inputValue('#' + idT)) === valT,
   idT + ' = ' + (await p.inputValue('#' + idT)));
ok('les verrous survivent au rechargement', await p.evaluate(() => !!window.__exp.srcAll));
if (billet) ok('billet : la réponse survit au rechargement', (await p.inputValue('#bs_3e_C7_4_1')) === TXT);

const ANCIENNE = { inputs: { hyp: 'Un panneau solaire suffit, il y a du soleil toute l’année.',
    src: 'Accu Li-ion 18650 rechargeable', a1besoin: '18,12', a3piles: '787',
    a4avis: 'Source normale : le secteur. Réserve : trois accus.', reinv: 'Sur l’îlet, il faudrait un panneau plus grand et cinq accus.' },
  checks: { ck0: true, ck1: true, ck2: true, ck3: true, ck4: true }, exp: { srcAll: true, eteint: true } };
// ── une sauvegarde faite avec l'ancien découpage (2 séances de 90 min) se relit ──
// save() n'a pas changé : même clé, mêmes identifiants. On écrit une sauvegarde de
// l'ancienne page, telle que save() la produisait, puis on recharge la page découpée.
{
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  const q = _groupesRadio(await ctx.newPage()); const e2 = [];
  q.on('pageerror', e => e2.push(e.message));
  const CLE = (src.match(/const KEY = "([^"]+)"/) || [])[1];
  await q.goto(pathToFileURL(f).href, { waitUntil: 'load' });
  await q.evaluate(([k, v]) => localStorage.setItem(k, v), [CLE, JSON.stringify(ANCIENNE)]);
  await q.reload({ waitUntil: 'load' }); await q.waitForTimeout(300);
  ok('ancienne sauvegarde : la page se recharge sans erreur JS', e2.length === 0, e2.slice(0, 2).join(' | '));
  const relu = {};
  for (const id of Object.keys(ANCIENNE.inputs)) relu[id] = await q.inputValue('#' + id);
  ok('ancienne sauvegarde : chaque réponse revient à sa place, séance 3 comprise',
     Object.entries(ANCIENNE.inputs).every(([k, v]) => relu[k] === v),
     Object.entries(relu).map(([k, v]) => k + '=' + String(v).slice(0, 14)).join(' · '));
  ok('ancienne sauvegarde : l’idée de départ est rappelée au bilan',
     (await q.textContent('#rappelHyp')) === ANCIENNE.inputs.hyp);
  ok('ancienne sauvegarde : les verrous sont conservés',
     await q.evaluate(v => v.every(x => !!window.__exp[x]), Object.keys(ANCIENNE.exp)));
  await ctx.close();
}

const r0 = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${r0} / ${T.length}`);
await b.close(); process.exit(r0 === T.length ? 0 : 1);
