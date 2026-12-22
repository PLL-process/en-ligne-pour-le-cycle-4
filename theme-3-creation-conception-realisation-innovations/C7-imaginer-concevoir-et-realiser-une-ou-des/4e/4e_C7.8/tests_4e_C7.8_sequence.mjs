import { chromium } from 'playwright';
import { readFileSync } from 'fs';
import { pathToFileURL } from 'node:url';
/* 22/12/2026 — sans argument, ce banc prend les fichiers de son dossier : un test qu'on ne sait pas
   lancer n'est pas lancé, et ses défauts passent inaperçus. */
if (process.argv.length < 3) {
  process.chdir(new URL('.', import.meta.url).pathname);
  process.argv.push('sequence_4e_C7.8_le-jardin-publie.html', '4e', 'reponses_4e_C7.8.json');
}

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
 * (dès la séance 2, il est replié dans le volet « Rappel »). L'outil de la page suit la séance ouverte : il est toujours à l'écran. */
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
const REP = JSON.parse(readFileSync(process.argv[4], 'utf8'));
await p.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await p.waitForTimeout(500);

ok('charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('aucune requête échouée', fail.length === 0, fail.slice(0, 2).join(' | '));
ok('aucune boîte modale', dlg.length === 0);

// ── le message se compose, et le récepteur dit ce qu'il peut en faire ─────
ok('message vide au départ', (await p.textContent('#trame')) === '{}',
   await p.textContent('#trame'));
const lu = async () => (await p.$$eval('#recu li', n => n.map(x => x.className)));
ok('rien n’est lisible avec un message vide', (await lu()).every(c => c === 'non'));

for (const i of REP.banc.partiel) await p.check('#ch' + i);
ok('le message partiel est celui attendu', (await p.textContent('#trame')) === REP.banc.tramePartielle,
   await p.textContent('#trame'));
const l1 = await lu();
ok('certaines lectures restent impossibles', l1.filter(c => c === 'non').length === REP.banc.nonPartiel,
   l1.filter(c => c === 'non').length + ' non');

for (const i of REP.banc.reste) await p.check('#ch' + i);
ok('le message complet est celui attendu', (await p.textContent('#trame')) === REP.banc.trameComplete,
   await p.textContent('#trame'));
ok('tout devient lisible', (await lu()).every(c => c === 'oui'));
ok('verrou du message valide ouvert', await p.evaluate(() => !!window.__exp.msgOk));

// ── un champ piège est signalé, et referme le verrou ─────────────────────
await p.check('#ch' + REP.banc.piege);
const alerte = await p.$$eval('#recu li.alerte', n => n.length);
ok('un champ de trop est signalé au lieu d’être ignoré', alerte === 1, String(alerte));
await p.uncheck('#ch' + REP.banc.piege);

// ── couper le lien : chaque comportement est essayé, et le journal le dit ──
await p.click('#couper');
ok('le canal passe en coupé',
   (await p.getAttribute('#canal', 'class') || '').includes('coupe'));
for (const c of REP.banc.coupures) {
  await p.selectOption('#hors', c.choix);
  for (let k = 0; k < (c.repete || 1); k++) await p.click('#envoyer');
  ok('« ' + c.choix.slice(0, 34) + '… » : le journal dit « ' + c.attendu + ' »',
     (await p.textContent('#journal')).includes(c.attendu),
     (await p.textContent('#journal')).slice(-70));
}
await p.click('#couper');
if (REP.banc.apresRetablissement)
  ok('au rétablissement, ce qui était en attente repart',
     (await p.textContent('#journal')).includes(REP.banc.apresRetablissement),
     (await p.textContent('#journal')).slice(-70));
for (const v of REP.banc.verrous)
  ok('verrou « ' + v + ' » ouvert', await p.evaluate(v => !!window.__exp[v], v));

await p.click('#envoyer');
ok('lien rétabli : le message est reçu',
   (await p.textContent('#journal')).includes('reçu'),
   (await p.textContent('#journal')).slice(-60));

// ── structure ────────────────────────────────────────────────────────────
const duree = await p.$eval('.badge.duree', e => e.textContent.trim());
ok('bandeau de durée présent', /\d+ séances? de \d+ min/.test(duree), duree);
ok('un seul bouton QCM', (await p.$$eval('a.btn[href*="qcm"]', n => n.length)) === 1);
ok('hypothèse d’entrée présente', !!(await p.$('#hyp')));
ok('encadré de sécurité présent', src.includes('donnée personnelle'));
ok('les trois versions A/B/C sont annoncées', ['🅰', '🅱', '🅲'].every(x => src.includes(x)));
ok('aucun marqueur de gabarit non remplacé', !/__[A-Z0-9][A-Z_0-9]*__/.test(src),
   (src.match(/__[A-Z0-9][A-Z_0-9]*__/g) || []).slice(0, 3).join(' '));

// ── les activités ────────────────────────────────────────────────────────
for (const [n, champs] of Object.entries(REP.activites)) {
  for (const [id, val] of Object.entries(champs)) {
    const el = await p.$('#' + id);
    if (!el) { ok('champ ' + id + ' présent', false); continue; }
    const tag = await el.evaluate(e => e.tagName);
    await ouvrirSeanceDe('#' + id);
    if (tag === 'SELECT') await p.selectOption('#' + id, val); else await p.fill('#' + id, val);
  }
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), n);
  const fb = await p.textContent('#fb' + n);
  // depuis #637 (10/11/2026), une réponse libre n'est pas « validée » mais « enregistrée » : le retour ✍️ vaut 1/1 ;
  // la validation elle-même est vérifiée par la classe « ok » du retour (bandeau des tâches, n°30)
  const okCls = await p.$eval('#fb' + n, e => e.classList.contains('ok'));
  ok('activité ' + n + ' validée (' + REP.totaux[n] + ')', okCls && (fb.includes(REP.totaux[n]) || fb.startsWith('✍️')), fb.slice(0, 75));
}

// ── une réponse fausse est refusée ───────────────────────────────────────
if (REP.refus) {
  await ouvrirSeanceDe('#' + REP.refus.id);
  await p.selectOption('#' + REP.refus.id, REP.refus.faux);
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.refus.act);
  ok('une réponse fausse est refusée',
     (await p.textContent('#fb' + REP.refus.act)).includes(REP.refus.attendu),
     (await p.textContent('#fb' + REP.refus.act)).slice(0, 45));
}

// ── le billet de sortie (n°330, 27/11/2026) : avant le Bonus, deux zones gardées, deux aides, deux critères ──
const TXT = "Le message : id, n, u et t ; envoyé quand le nombre change.";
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
  await p.fill('#bs_4e_C7_8_1', TXT);
  await p.evaluate(() => document.getElementById('bs_4e_C7_8_1').blur());
}
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
const [idT, valT] = Object.entries(REP.persistance)[0];
ok('les réponses survivent au rechargement', (await p.inputValue('#' + idT)) === valT,
   idT + ' = ' + (await p.inputValue('#' + idT)));
ok('les verrous survivent au rechargement', await p.evaluate(() => !!window.__exp.msgOk));
if (billet) ok('billet : la réponse survit au rechargement', (await p.inputValue('#bs_4e_C7_8_1')) === TXT);
ok('les champs cochés survivent au rechargement', await p.isChecked('#ch0'));

// ── sauvegarde : clé propre et migration unique depuis seq_4e_C7_4 (25/10/2026) ──
// Jusqu'au 25/10/2026, la page enregistrait sous la clé de 4e_C7.4 : les deux séquences
// mélangeaient le travail de l'élève. Une sauvegarde écrite par l'ancienne page (même format,
// save() n'a pas changé) se trouve donc sous seq_4e_C7_4.
const ANCIENNE = { inputs: { hyp: 'Le jardin doit tout envoyer, tout le temps.',
    hors: 'garde les mesures en file et les envoie au retour du lien', a3ph: 'Hors ligne, le jardin garde ses mesures et continue.',
    reinv: 'Avec trois jardins, il faut un identifiant dans chaque message.', bilan: 'Je sais composer un message utile.' },
  checks: { ch0: true, ch1: true, ch2: true, ch3: true }, exp: { msgEssaye: true, msgOk: true, coupe: true } };
{
  const CLE = (src.match(/const KEY = "([^"]+)"/) || [])[1];
  ok('la page enregistre sous sa propre clé', CLE === 'seq_4e_C7_8', CLE);
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  const q = _groupesRadio(await ctx.newPage()); const e2 = [];
  q.on('pageerror', e => e2.push(e.message));
  const lit = k => q.evaluate(k => localStorage.getItem(k), k);
  await q.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await q.waitForTimeout(200);
  ok('première ouverture : la clé propre est créée, rien sous seq_4e_C7_4',
     (await lit('seq_4e_C7_8')) !== null && (await lit('seq_4e_C7_4')) === null);
  // l'ancienne sauvegarde existe, la clé propre pas encore : la page doit COPIER l'ancienne
  await q.evaluate(v => { localStorage.removeItem('seq_4e_C7_8'); localStorage.setItem('seq_4e_C7_4', v); },
                   JSON.stringify(ANCIENNE));
  await q.reload({ waitUntil: 'load' }); await q.waitForTimeout(300);
  ok('migration : la page se recharge sans erreur JS', e2.length === 0, e2.slice(0, 2).join(' | '));
  const relu = {};
  for (const id of Object.keys(ANCIENNE.inputs)) relu[id] = await q.inputValue('#' + id);
  ok('migration : chaque réponse de seq_4e_C7_4 apparaît à sa place, bilan compris',
     Object.entries(ANCIENNE.inputs).every(([k, v]) => relu[k] === v),
     Object.entries(relu).map(([k, v]) => k + '=' + String(v).slice(0, 14)).join(' · '));
  ok('migration : les cases cochées reviennent', await q.isChecked('#ch3'));
  ok('migration : l’idée de départ est rappelée au bilan',
     (await q.textContent('#rappelHyp')) === ANCIENNE.inputs.hyp);
  ok('migration : les verrous sont conservés',
     await q.evaluate(v => v.every(x => !!window.__exp[x]), Object.keys(ANCIENNE.exp)));
  ok('migration : copie sans effacer — seq_4e_C7_4 est intacte',
     (await lit('seq_4e_C7_4')) === JSON.stringify(ANCIENNE));
  // écrire dans 4e_C7.8 ne touche plus seq_4e_C7_4
  const NOUV = 'Nouvelle idée, écrite dans 4e_C7.8.';
  await q.fill('#hyp', NOUV); await q.waitForTimeout(100);
  ok('écrire dans 4e_C7.8 ne modifie plus seq_4e_C7_4', (await lit('seq_4e_C7_4')) === JSON.stringify(ANCIENNE));
  ok('… et ce qui est écrit va sous seq_4e_C7_8', ((await lit('seq_4e_C7_8')) || '').includes(NOUV));
  // 4e_C7.4 change ensuite son travail : 4e_C7.8 ne le relit plus jamais
  await q.evaluate(() => localStorage.setItem('seq_4e_C7_4',
    JSON.stringify({ inputs: { hyp: 'IDÉE ÉCRITE DANS 4e_C7.4' }, checks: {}, exp: {} })));
  await q.reload({ waitUntil: 'load' }); await q.waitForTimeout(300);
  ok('migration une seule fois : 4e_C7.8 ne relit plus seq_4e_C7_4', (await q.inputValue('#hyp')) === NOUV,
     await q.inputValue('#hyp'));
  await ctx.close();
}

const n0 = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n0} / ${T.length}`);
await b.close(); process.exit(n0 === T.length ? 0 : 1);
