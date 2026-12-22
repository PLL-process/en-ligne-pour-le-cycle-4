import { chromium } from 'playwright';
import { readFileSync } from 'fs';
import { pathToFileURL } from 'node:url';
/* 22/12/2026 — sans argument, ce banc prend les fichiers de son dossier : un test qu'on ne sait pas
   lancer n'est pas lancé, et ses défauts passent inaperçus. */
if (process.argv.length < 3) {
  process.chdir(new URL('.', import.meta.url).pathname);
  process.argv.push('sequence_5e_C7.5_eclairage-du-preau.html', '5e', 'reponses_5e_C7.5.json');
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
        c.checked = true; c.dispatchEvent(new Event('input', {bubbles: true})); c.dispatchEvent(new Event('change', {bubbles: true})); return true;   // comme un clic : input, puis change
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
const REP = JSON.parse(readFileSync(process.argv[4], 'utf8'));
await p.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await p.waitForTimeout(500);

ok('charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('aucune requête échouée', fail.length === 0, fail.slice(0, 2).join(' | '));
ok('aucune boîte modale', dlg.length === 0);

const E = REP.etabli;
const pose = async o => { for (const [k, v] of Object.entries(o)) await p.selectOption('#pt_' + k, v); };
const dernier = () => p.evaluate(() => {
  const v = document.getElementById('verdict');
  return v.lastElementChild ? v.lastElementChild.textContent : '';
});

// ── l'établi part vide, et il le dit ─────────────────────────────────────
ok('aucun constituant monté au départ',
   (await p.$$eval('#pt_carte', n => n.map(x => x.value))).every(v => v === ''));
ok('aucune fonction tenue au départ',
   (await p.$$eval('.fct.tenue', n => n.length)) === 0);

// ── le montage juste est accepté, et le verdict est celui attendu ─────────
await pose(E.montageJuste);
// toutes les fonctions de l'établi sont tenues : 4 en 5e et en 3e, 6 en 4e (deux chaînes, audit du 10/12/2026)
ok('toutes les fonctions de l\'établi sont tenues', (await p.$$eval('.fct.tenue', n => n.length)) === (await p.$$eval('.fct', n => n.length)),
   String(await p.$$eval('.fct.tenue', n => n.length)) + ' / ' + String(await p.$$eval('.fct', n => n.length)));
if (E.budget)
  ok('le courant demandé est celui attendu', (await p.textContent('#budget')).includes(E.budget),
     (await p.textContent('#budget')).trim().slice(0, 70));
await p.click('#tester'); await p.waitForTimeout(120);
ok('le montage juste est accepté', (await dernier()).startsWith('✔'), (await dernier()).slice(0, 60));
ok('le verdict décrit le comportement obtenu', (await dernier()).includes(E.verdictOk),
   (await dernier()).slice(0, 80));

// ── chaque erreur reçoit SON diagnostic, pas un message générique ─────────
for (const c of E.erreurs) {
  if (c.cas) { await p.selectOption('#cas', c.cas); await p.waitForTimeout(80); }
  if (c.pose) await pose(c.pose);
  await p.click('#tester'); await p.waitForTimeout(100);
  const v = await dernier();
  ok('« ' + c.titre + ' » : le diagnostic est le bon', v.includes(c.attendu), v.slice(0, 90));
  ok('« ' + c.titre + ' » : le verrou ' + c.diag + ' s’ouvre',
     await p.evaluate(d => !!window.__exp['diag_' + d], c.diag));
}

// ── on remet le montage juste, et les verrous sont tous ouverts ───────────
if (E.remise) { await p.selectOption('#cas', ''); }
await pose(Object.assign({}, E.vide || {}, E.montageJuste));
await p.click('#tester'); await p.waitForTimeout(120);
ok('le montage juste est de nouveau accepté', (await dernier()).startsWith('✔'),
   (await dernier()).slice(0, 50));
// ── les retraits un par un (V3) : un seul constituant manque à chaque essai, et le montage complet revient entre deux ──
const vus = () => p.evaluate(() => Object.keys((window.__exp.retraitsUnParUn || { verifies: {} }).verifies).length);
for (const k of (E.retraits || [])) {
  const avant = await vus();
  await p.selectOption('#pt_' + k, ''); await p.click('#tester'); await p.waitForTimeout(80);
  ok('retrait isolé de « ' + k + ' » compté', (await vus()) === avant + 1);
  await pose(E.montageJuste); await p.click('#tester'); await p.waitForTimeout(80);
}
if (E.retraits) ok('tous les retraits isolés sont observés', (await vus()) === E.retraits.length);
for (const v of E.verrous)
  ok('verrou « ' + v + ' » ouvert', await p.evaluate(v => !!window.__exp[v], v));

// ── structure ────────────────────────────────────────────────────────────
const duree = await p.$eval('.badge.duree', e => e.textContent.trim());
ok('bandeau de durée présent', /\d+ séances? de \d+ min/.test(duree), duree);
ok('un seul bouton QCM', (await p.$$eval('a.btn[href*="qcm"]', n => n.length)) === 1);
ok('hypothèse d’entrée présente', !!(await p.$('#hyp')));
ok('consigne de sécurité très basse tension présente', src.includes(REP.securite));
ok('le secteur est explicitement écarté', /secteur/i.test(src));
ok('les trois versions A/B/C sont annoncées', ['🅰', '🅱', '🅲'].every(x => src.includes(x)));
ok('aucun marqueur de gabarit non remplacé', !/__[A-Z0-9][A-Z_0-9]*__/.test(src),
   (src.match(/__[A-Z0-9][A-Z_0-9]*__/g) || []).slice(0, 3).join(' '));

// ── les activités ────────────────────────────────────────────────────────
// Depuis le passage à onglets (vague n°311, 04/11/2026), une activité de la séance 2 n'est à l'écran qu'une fois son
// onglet ouvert : le banc l'ouvre, comme l'élève. L'établi, lui, suit la séance ouverte.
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
    if (tag === 'SELECT') await p.selectOption('#' + id, val); else await p.fill('#' + id, val);
  }
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), n);
  const fb = await p.textContent('#fb' + n);
  ok('activité ' + n + ' validée (' + REP.totaux[n] + ')', fb.includes(REP.totaux[n]), fb.slice(0, 75));
}

// ── une réponse fausse est refusée ───────────────────────────────────────
if (REP.refus) {
  await montrer(REP.refus.id);
  await p.selectOption('#' + REP.refus.id, REP.refus.faux);
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.refus.act);
  ok('une réponse fausse est refusée',
     (await p.textContent('#fb' + REP.refus.act)).includes(REP.refus.attendu),
     (await p.textContent('#fb' + REP.refus.act)).slice(0, 45));
  await p.selectOption('#' + REP.refus.id, REP.activites[REP.refus.act][REP.refus.id]);
}

// ── le billet de sortie (n°330, 27/11/2026) : avant le Bonus, deux zones gardées, deux aides, deux critères ──
const TXT = 'Acquérir : le capteur de température, sur un port analogique.';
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
  await p.fill('#bs_5e_C7_5_1', TXT);
  await p.evaluate(() => document.getElementById('bs_5e_C7_5_1').blur());
}
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
const [idT, valT] = Object.entries(REP.persistance)[0];
ok('les réponses survivent au rechargement', (await p.inputValue('#' + idT)) === valT,
   idT + ' = ' + (await p.inputValue('#' + idT)));
ok('le montage survit au rechargement',
   (await p.inputValue('#pt_carte')) === 'SOCLE', await p.inputValue('#pt_carte'));
ok('les verrous survivent au rechargement', await p.evaluate(() => !!window.__exp.ok));
if (billet) ok('billet : la réponse survit au rechargement', (await p.inputValue('#bs_5e_C7_5_1')) === TXT);

const n0 = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n0} / ${T.length}`);
await b.close(); process.exit(n0 === T.length ? 0 : 1);
