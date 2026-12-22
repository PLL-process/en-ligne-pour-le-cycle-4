/* Contrôle d'une séquence C7.3 — le banc des matériaux, les activités, la mémoire.
 *
 * Usage : node test73.mjs <sequence.html> <niveau> <attendus.json>
 *
 * Ce que ce script vérifie que l'œil ne vérifie pas :
 *   · qu'AUCUN verrou expérientiel n'est ouvert à l'ouverture de la page.
 *     Un verrou que l'état initial suffit à ouvrir n'est pas un verrou, et le
 *     boîtier de 3e — zéro matériau retenu tel qu'il est écrit — est exactement
 *     le cas où l'erreur ne se voit pas ;
 *   · que chaque essai du banc donne LE nombre et LES noms attendus, et pas
 *     seulement « un nombre » ;
 *   · qu'une seule instance du banc existe dans la page (ids uniques) ;
 *   · qu'une réponse fausse est refusée, et pas seulement qu'une juste passe.
 */
import { chromium } from 'playwright';
import { readFileSync } from 'fs';
import { pathToFileURL } from 'node:url';
/* 22/12/2026 — sans argument, ce banc prend les fichiers de son dossier : un test qu'on ne sait pas
   lancer n'est pas lancé, et ses défauts passent inaperçus. */
if (process.argv.length < 3) {
  process.chdir(new URL('.', import.meta.url).pathname);
  process.argv.push('sequence_5e_C7.3_banc-de-la-cour.html', '5e', 'reponses_5e_C7.3.json');
}

const f = process.argv[2], niveau = process.argv[3];
const REP = JSON.parse(readFileSync(process.argv[4], 'utf8'));
const src = readFileSync(f, 'utf8');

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

await p.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await p.waitForTimeout(500);

ok('charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('aucune requête échouée', fail.length === 0, fail.slice(0, 2).join(' | '));
ok('aucune boîte modale', dlg.length === 0, dlg.slice(0, 2).join(' | '));

// ── les verrous ne s'ouvrent pas tout seuls ──────────────────────────────
const expDepart = await p.evaluate(() => Object.keys(window.__exp || {}).filter(k => window.__exp[k]));
ok('aucun verrou ouvert à l’ouverture de la page', expDepart.length === 0, expDepart.join(','));

// ── un seul banc dans la page ────────────────────────────────────────────
ok('un seul établi dans la page', (await p.$$eval('#etabli', n => n.length)) === 1);
const doublons = await p.evaluate(() => {
  const m = {}, d = [];
  document.querySelectorAll('[id]').forEach(e => { m[e.id] = (m[e.id] || 0) + 1; });
  for (const k in m) if (m[k] > 1) d.push(k + '×' + m[k]);
  return d;
});
ok('aucun identifiant en double', doublons.length === 0, doublons.slice(0, 4).join(' '));

// ── le banc ──────────────────────────────────────────────────────────────
const B = REP.banc;
const etat = () => p.evaluate(() => ({
  nRet: document.getElementById('nRet').textContent,
  nMoins: document.getElementById('nMoins').textContent,
  retenus: [...document.querySelectorAll('#tab tr.ok')].map(tr => tr.cells[0].textContent),
  dernier: document.getElementById('verdict').lastElementChild.textContent,
}));
const regler = async r => {
  for (const [id, v] of Object.entries(r || {})) {
    const el = await p.$('#' + id);
    if (!el) { ok('réglage ' + id + ' possible', false); continue; }
    const type = await el.evaluate(e => e.tagName + ':' + (e.type || ''));
    if (type.endsWith('checkbox')) { if (v) await p.check('#' + id); else await p.uncheck('#' + id); }
    else if (type.startsWith('SELECT')) await p.selectOption('#' + id, String(v));
    else await p.fill('#' + id, String(v));
  }
  await p.waitForTimeout(100);
};

ok('les seuils sont écrits à la française',
  (await p.$$eval('.exig .sv input', n => n.map(e => e.value))).every(v => !v.includes('.')),
  (await p.$$eval('.exig .sv input', n => n.map(e => e.value))).join(' '));

for (const e of B.essais) {
  await p.click('#reinit'); await p.waitForTimeout(100);
  await regler(e.regle);
  await p.click('#evaluer'); await p.waitForTimeout(120);
  const s = await etat();
  ok('« ' + e.titre +' » : ' + e.nRet + ' retenu(s)', s.nRet === e.nRet, 'lu ' + s.nRet);
  ok('« ' + e.titre + ' » : ce sont les bons',
    e.retenus.every(x => s.retenus.some(y => y.includes(x))) && s.retenus.length === e.retenus.length,
    s.retenus.join(' · ').slice(0, 90));
  if (e.moins) ok('« ' + e.titre + ' » : le moins cher est ' + e.moins,
    s.nMoins === e.moins, s.nMoins);
  if (e.verdict) ok('« ' + e.titre + ' » : le verdict le dit',
    s.dernier.includes(e.verdict), s.dernier.slice(0, 80));
  if (e.exp) ok('« ' + e.titre + ' » : le verrou ' + e.exp + ' s’ouvre',
    await p.evaluate(v => !!window.__exp[v], e.exp));
}

// ── structure ────────────────────────────────────────────────────────────
const duree = await p.$eval('.badge.duree', e => e.textContent.trim());
ok('bandeau de durée présent', /\d+ séances? de \d+ min/.test(duree), duree);
ok('le bandeau annonce plus de temps que les activités n’en demandent',
  REP.annonce > REP.activitesMin, REP.annonce + ' contre ' + REP.activitesMin);
ok('un seul bouton QCM', (await p.$$eval('a.btn[href*="qcm"]', n => n.length)) === 1);
ok('hypothèse d’entrée présente', !!(await p.$('#hyp')));
ok('consigne de sécurité d’atelier présente', src.includes(REP.securite));
if (REP.secteur) ok('le secteur est explicitement écarté', /secteur/i.test(src));
ok('les trois versions A/B/C sont annoncées', ['🅰', '🅱', '🅲'].every(x => src.includes(x)));
ok('aucun marqueur de gabarit non remplacé', !/__[A-Z0-9][A-Z_0-9]*__/.test(src),
  (src.match(/__[A-Z0-9][A-Z_0-9]*__/g) || []).slice(0, 3).join(' '));
ok('la formulation officielle est recopiée', src.includes(REP.formulation),
  REP.formulation.slice(0, 40));

// ── les activités ────────────────────────────────────────────────────────
// Depuis le passage à onglets (vague n°311, 04/11/2026), une activité de la séance 2 n'est à l'écran qu'une fois son
// onglet ouvert : le banc l'ouvre, comme l'élève. Le banc des matériaux, lui, suit la séance ouverte.
const montrer = id => p.evaluate(id => {
  const e = document.getElementById(id), pan = e && e.closest('.seance-panel');
  if (pan && !pan.classList.contains('active')) document.querySelector('[data-panel="' + pan.id + '"]').click();
}, id);
ok('deux séances à onglets, l’ouverture dans le volet « Rappel »',
  (await p.$$eval('.seance-panel', n => n.length)) === 2 && !!(await p.$('details.rappel-ouverture#ouverture')));
for (const [n, champs] of Object.entries(REP.activites)) {
  if (REP.avant && REP.avant[n]) { await p.click('#reinit'); await p.waitForTimeout(100);
    await regler(REP.avant[n]); await p.click('#evaluer'); await p.waitForTimeout(120); }
  for (const [id, val] of Object.entries(champs)) {
    const el = await p.$('#' + id);
    if (!el) { ok('champ ' + id + ' présent', false); continue; }
    await montrer(id);
    const tag = await el.evaluate(e => e.tagName);
    if (tag === 'SELECT') await p.selectOption('#' + id, val); else await p.fill('#' + id, val);
  }
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), n);
  const fb = await p.textContent('#fb' + n);
  ok('activité ' + n + ' validée (' + REP.totaux[n] + ')', fb.includes(REP.totaux[n]), fb.slice(0, 80));
}

// ── un verrou fermé refuse, et il le dit ─────────────────────────────────
if (REP.verrou) {
  // la preuve est mise de côté puis rendue telle quelle : depuis la V3 elle peut être un objet, pas seulement « vrai »
  const preuve = await p.evaluate(v => { const x = window.__exp[v]; delete window.__exp[v]; return x; }, REP.verrou.exp);
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.verrou.act);
  const fb = await p.textContent('#fb' + REP.verrou.act);
  ok('le verrou fermé refuse la validation', fb.startsWith('🔒'), fb.slice(0, 60));
  await p.evaluate(([v, x]) => { window.__exp[v] = x; }, [REP.verrou.exp, preuve]);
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
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.refus.act);
}

// ── le billet de sortie (n°330, 27/11/2026) : avant le Bonus, deux zones gardées, deux aides, deux critères ──
const billet = await p.evaluate(() => {
  const s = document.getElementById('billetSortie'); if (!s) return null;
  const cartes = [...document.querySelectorAll('section.card')];
  const bonus = document.querySelector('section.card.bonus');
  return { zones: s.querySelectorAll('textarea[data-save]').length, aides: s.querySelectorAll('details.etayage').length,
    criteres: (s.querySelector('details.correction')?.textContent.match(/Critère/g) || []).length,
    contre: (s.querySelector('details.correction')?.textContent.match(/✘/g) || []).length,
    boutons: s.querySelectorAll('button').length,
    avantBonus: !!bonus && cartes.indexOf(s) === cartes.indexOf(bonus) - 1 };
});
if (niveau === '5e') {
  ok('un billet de sortie existe', !!billet);
  if (billet) {
    ok('billet : deux zones sauvegardées, deux versions étayées', billet.zones === 2 && billet.aides === 2,
      billet.zones + ' zones, ' + billet.aides + ' aides');
    ok('billet : deux critères et des contre-exemples, aucun bouton', billet.criteres === 2 && billet.contre >= 2 && billet.boutons === 0,
      billet.criteres + ' critères, ' + billet.contre + ' ✘, ' + billet.boutons + ' bouton(s)');
    ok('billet : juste avant le Bonus', billet.avantBonus);
    await p.evaluate(() => { const s = document.querySelector('.seance-tab[data-panel="s2"]'); if (s) s.click(); });
    await p.fill('#bs_5e_C7_3_1', 'Je retiens l’aluminium : 25 ans et 4 sur 5.');
    await p.evaluate(() => document.getElementById('bs_5e_C7_3_1').blur());
  }
}

// ── la mémoire ───────────────────────────────────────────────────────────
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
const [idT, valT] = Object.entries(REP.persistance)[0];
ok('les réponses survivent au rechargement', (await p.inputValue('#' + idT)) === valT,
  idT + ' = ' + (await p.inputValue('#' + idT)));
ok('les seuils du banc survivent au rechargement',
  (await p.inputValue('#sv_' + REP.seuilTemoin[0])) === REP.seuilTemoin[1],
  await p.inputValue('#sv_' + REP.seuilTemoin[0]));
ok('les verrous survivent au rechargement',
  await p.evaluate(v => !!window.__exp[v], B.essais[0].exp || 'evalue'));
if (niveau === '5e' && billet) ok('billet : la réponse survit au rechargement',
  (await p.inputValue('#bs_5e_C7_3_1')) === 'Je retiens l’aluminium : 25 ans et 4 sur 5.');
ok('le tableau est reconstruit au rechargement',
  (await p.$$eval('#tab tr', n => n.length)) > 1);

const n0 = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n0} / ${T.length}`);
await b.close(); process.exit(n0 === T.length ? 0 : 1);
