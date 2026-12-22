import { chromium } from 'playwright';
import { readFileSync } from 'fs';
import { pathToFileURL } from 'node:url';
/* 22/12/2026 — sans argument, ce banc prend les fichiers de son dossier : un test qu'on ne sait pas
   lancer n'est pas lancé, et ses défauts passent inaperçus. */
if (process.argv.length < 3) {
  process.chdir(new URL('.', import.meta.url).pathname);
  process.argv.push('sequence_5e_C7.4_indicateur-du-hall.html', '5e', 'reponses_5e_C7.4.json');
}
const f = process.argv[2], niveau = process.argv[3];
/* Révision du 15/11/2026 (n°300) : les listes de la page sont devenues des groupes de boutons radio ; ce shim garde les
 * questions du banc : selectOption, fill et inputValue visent le groupe comme ils visaient la liste. */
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

const b = await chromium.launch();
const p = _groupesRadio(await b.newPage());
const err = [], fail = [], dlg = [];
p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });
p.on('requestfailed', r => fail.push(r.url()));
p.on('dialog', async d => { dlg.push(d.message()); await d.dismiss(); });
const T = []; const ok = (n, c, d = '') => T.push({ n, ok: !!c, d });
const src = readFileSync(f, 'utf8');
await p.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await p.waitForTimeout(500);

ok('charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('aucune requête échouée', fail.length === 0, fail.slice(0, 2).join(' | '));
ok('aucune boîte modale', dlg.length === 0);

const SRC = ['Pile 9 V alcaline', '4 piles AA alcalines', 'Accu Li-ion 18650 rechargeable',
  'Secteur — adaptateur USB scellé', 'Panneau solaire 1 W crête + accu'];

const ATT = {
  '5e': { tot: '2,78', pile: '10 heures', part0: 81.1, nCons: 3, solOk: true },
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

// ── les activités, répondues juste ────────────────────────────────────────
const REP = JSON.parse(readFileSync(process.argv[4], 'utf8'));
// gestes exigés par les verrous expérientiels de ce niveau
for (const id of (REP.prealable || [])) {
  await p.uncheck('#' + id); await p.check('#' + id);
}
if (REP.verrous) for (const v of REP.verrous)
  ok('verrou ' + v + ' ouvert après les gestes exigés',
     await p.evaluate(v => !!window.__exp[v], v));
// Depuis le passage à onglets (vague n°311, 04/11/2026), une activité de la séance 2 n'est à l'écran qu'une fois son
// onglet ouvert : le banc l'ouvre, comme l'élève. Le banc d'énergie, lui, suit la séance ouverte.
const montrer = id => p.evaluate(id => {
  const e = document.getElementById(id), pan = e && e.closest('.seance-panel');
  if (pan && !pan.classList.contains('active')) document.querySelector('[data-panel="' + pan.id + '"]').click();
}, id);
ok('deux séances à onglets, l’ouverture dans le volet « Rappel »',
  (await p.$$eval('.seance-panel', n => n.length)) === 2 && !!(await p.$('details.rappel-ouverture#ouverture')));
for (const [n, champs] of Object.entries(REP.activites)) {
  for (const [id, val] of Object.entries(champs)) {
    const el = await p.$('#' + id);
    if (!el) { ok('champ ' + id + ' présent', false); continue; }
    await montrer(id);
    const tag = await el.evaluate(e => e.tagName);
    if (tag === 'SELECT') await p.selectOption('#' + id, val);
    else await p.fill('#' + id, val);
  }
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), n);
  const fb = await p.textContent('#fb' + n);
  ok('activité ' + n + ' validée (' + REP.totaux[n] + ')',
     fb.includes(REP.totaux[n]), fb.slice(0, 75));
}

// ── un relevé approximatif est refusé ─────────────────────────────────────
if (REP.refus) {
  await montrer(REP.refus.id);
  await p.fill('#' + REP.refus.id, REP.refus.faux);
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.refus.act);
  ok('un relevé approximatif est refusé (' + REP.refus.faux + ')',
     (await p.textContent('#fb' + REP.refus.act)).includes(REP.refus.attendu),
     (await p.textContent('#fb' + REP.refus.act)).slice(0, 45));
  await p.fill('#' + REP.refus.id, REP.refus.juste);
}

// ── persistance ───────────────────────────────────────────────────────────
// ── le billet de sortie (n°330, 27/11/2026) : avant le Bonus, deux zones gardées, deux aides, deux critères ──
const TXT = 'Les piles : 12,5 ÷ 3, environ 4 jours ; le panneau récolte 3,7 Wh pour 3.';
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
  await p.evaluate(() => { const t = document.querySelector('.seance-tab[data-panel="s2"]'); if (t) t.click(); });
  await p.fill('#bs_5e_C7_4_1', TXT);
  await p.evaluate(() => document.getElementById('bs_5e_C7_4_1').blur());
}
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
const [idT, valT] = Object.entries(REP.persistance)[0];
ok('les réponses survivent au rechargement',
   (await p.inputValue('#' + idT)) === valT,
   idT + ' = ' + (await p.inputValue('#' + idT)));
ok('les verrous survivent au rechargement', await p.evaluate(() => !!window.__exp.srcAll));
if (billet) ok('billet : la réponse survit au rechargement', (await p.inputValue('#bs_5e_C7_4_1')) === TXT);

const r0 = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${r0} / ${T.length}`);
await b.close(); process.exit(r0 === T.length ? 0 : 1);
