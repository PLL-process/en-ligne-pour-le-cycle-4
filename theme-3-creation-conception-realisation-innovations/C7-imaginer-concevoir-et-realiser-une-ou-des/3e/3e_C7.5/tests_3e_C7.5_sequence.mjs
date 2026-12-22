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
  process.argv.push('sequence_3e_C7.5_station-a-equiper.html', '3e', 'reponses_3e_C7.5.json');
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
 * (dès la séance 2, il est replié dans le volet « Rappel »). L'établi sert aux séances 3 et 4 : on le monte à la séance 3. */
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
const seance = async (id) => { if (!(await p.evaluate(i => document.getElementById(i).classList.contains('active'), id))) {
  await p.click('.seance-tab[data-panel="' + id + '"]'); await p.waitForTimeout(80); } };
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
await seance('s3');   // l'établi est à la séance 3, dans l'activité 2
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
// 24/10/2026 : « chaque séance a 55 min » (décision de Pascal) — la page passe de
// 2 séances de 90 min à 4 séances de 55 min. Elle défile d'un seul tenant (pas
// d'onglets) : un en-tête .seance-entete#seance-N ouvre chaque séance, un bouton
// .vers-seance la termine, la clôture suit la dernière.
const SEANCES = 4;
const duree = await p.$eval('.badge.duree', e => e.textContent.trim());
ok('bandeau de durée : ' + SEANCES + ' séances de 55 min', duree.includes(SEANCES + ' séances de 55 min'), duree);
const parSeance = await p.evaluate(() => {
  const ent = [...document.querySelectorAll(".seance-entete[id^='seance-']")];
  return ent.map((h, i) => {
    const r = document.createRange();
    r.setStartAfter(h);
    if (ent[i + 1]) r.setEndBefore(ent[i + 1]); else r.setEndAfter(document.querySelector('footer'));
    let min = 0; const act = [];
    r.cloneContents().querySelectorAll('h2').forEach(t => {
      const s = t.textContent;
      if (/bonus|facultatif/i.test(s)) return;
      const m = s.match(/~\s*(\d+)\s*min/);
      if (m) { min += parseInt(m[1], 10); act.push((s.match(/Activité \d+[ab]?|REFAIRE/) || ['?'])[0]); }
    });
    return { id: h.id, min, act };
  });
});
ok(SEANCES + ' en-têtes de séance, dans l’ordre',
   parSeance.length === SEANCES && parSeance.every((s, i) => s.id === 'seance-' + (i + 1)),
   parSeance.map(s => s.id).join(', '));
ok('chaque séance tient dans ses 55 min d’activités annoncées',
   parSeance.length === SEANCES && parSeance.every(s => s.min > 0 && s.min <= 55),
   parSeance.map(s => s.id + ' = ' + s.min + ' min').join(' · '));
ok('le temps total des activités est conservé (147 min, plus 9 min de reprise)',
   parSeance.reduce((a, s) => a + s.min, 0) === 147, String(parSeance.reduce((a, s) => a + s.min, 0)));
ok('chaque activité est dans sa séance (0 | 1 | 2, 3 | 4, REFAIRE)',
   parSeance.map(s => s.act.join('+')).join(' | ') ===
   'Activité 0 | Activité 1 | Activité 2+Activité 3 | Activité 4+REFAIRE',
   parSeance.map(s => s.act.join('+')).join(' | '));
const ordre = await p.evaluate(() => {
  const pos = el => el ? [...document.querySelectorAll('*')].indexOf(el) : -1;
  const h2 = re => [...document.querySelectorAll('h2')].find(h => re.test(h.textContent));
  return { s4: pos(document.getElementById('seance-4')), refaire: pos(h2(/REFAIRE/)),
           synthese: pos(h2(/Synthèse/)), bonus: pos(h2(/Bonus/)), bilan: pos(h2(/bilan personnel/)),
           qcm: pos(h2(/Prêt·e à t.entraîner/)) };
});
ok('la clôture suit la dernière séance : synthèse → Bonus → Bilan → QCM',
   ordre.s4 < ordre.refaire && ordre.refaire < ordre.synthese && ordre.synthese < ordre.bonus
   && ordre.bonus < ordre.bilan && ordre.bilan < ordre.qcm, JSON.stringify(ordre));
const liens = await p.$$eval('nav.fin-seance a.vers-seance', a => a.map(x => x.getAttribute('href')));
ok('chaque séance (sauf la dernière) mène explicitement à la suivante',
   liens.join(',') === '#seance-2,#seance-3,#seance-4', liens.join(', '));
const nav = await p.$$eval('nav.seances-nav a', a => a.map(x => x.getAttribute('href')));
ok('le haut de page mène à chacune des séances',
   nav.join(',') === '#seance-1,#seance-2,#seance-3,#seance-4', nav.join(', '));
await seance('s1');   // chaque bouton de fin de séance est dans sa séance : on part de la première, comme l'élève
for (const cible of ['#seance-2', '#seance-3', '#seance-4']) {
  await p.click('nav.fin-seance a[href="' + cible + '"]'); await p.waitForTimeout(250);
  const top = await p.evaluate(s => document.querySelector(s).getBoundingClientRect().top, cible);
  ok('le bouton « ' + cible.replace('#seance-', 'Séance ') + ' » amène à son en-tête, sous la barre du haut',
     top >= 0 && top < 140, Math.round(top) + ' px');
}
await p.evaluate(() => window.scrollTo(0, 0));
ok('la séance 3 (montage) renvoie à l’encadré de sécurité',
   await p.$eval('#seance-3', e => !!e.querySelector('a[href="#securite"]')) && !!(await p.$('#securite')));
ok('un seul bouton QCM', (await p.$$eval('a.btn[href*="qcm"]', n => n.length)) === 1);
ok('hypothèse d’entrée présente', !!(await p.$('#hyp')));
ok('consigne de sécurité très basse tension présente', src.includes(REP.securite));
ok('le secteur est explicitement écarté', /secteur/i.test(src));
ok('les trois versions A/B/C sont annoncées', ['🅰', '🅱', '🅲'].every(x => src.includes(x)));
ok('aucun marqueur de gabarit non remplacé', !/__[A-Z0-9][A-Z_0-9]*__/.test(src),
   (src.match(/__[A-Z0-9][A-Z_0-9]*__/g) || []).slice(0, 3).join(' '));

// ── les activités ────────────────────────────────────────────────────────
for (const [n, champs] of Object.entries(REP.activites)) {
  for (const [id, val] of Object.entries(champs)) {
    const el = await p.$('#' + id);
    if (!el) { ok('champ ' + id + ' présent', false); continue; }
    await ouvrirSeanceDe('#' + id);
    const tag = await el.evaluate(e => e.tagName);
    if (tag === 'SELECT') await p.selectOption('#' + id, val); else await p.fill('#' + id, val);
  }
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), n);
  const fb = await p.textContent('#fb' + n);
  /* une réponse libre n'est plus « validée » par la page (audit externe, étape 2) : elle est enregistrée, et la page dit
     qu'elle n'est pas corrigée automatiquement (révision du 15/11/2026 : le banc suit la page) */
  const libre = /Réponse enregistrée/.test(fb);
  ok('activité ' + n + (libre ? ' : réponse libre enregistrée, renvoyée à la correction' : ' validée (' + REP.totaux[n] + ')'),
     libre ? REP.totaux[n] === '1/1' && /pas corrigée automatiquement/.test(fb) : fb.includes(REP.totaux[n]), fb.slice(0, 75));
}

// ── une réponse fausse est refusée ───────────────────────────────────────
if (REP.refus) {
  await ouvrirSeanceDe('#' + REP.refus.id);
  await p.selectOption('#' + REP.refus.id, REP.refus.faux);
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.refus.act);
  ok('une réponse fausse est refusée',
     (await p.textContent('#fb' + REP.refus.act)).includes(REP.refus.attendu),
     (await p.textContent('#fb' + REP.refus.act)).slice(0, 45));
  await p.selectOption('#' + REP.refus.id, REP.activites[REP.refus.act][REP.refus.id]);
}

// ── le billet de sortie (n°330, 27/11/2026) : avant le Bonus, deux zones gardées, deux aides, deux critères ──
const TXT = "Courant : 45 + 15 + 300 + 40 = 400 mA ; la batterie.";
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
  await p.evaluate(() => { const t = document.querySelector('.seance-tab[data-panel="s4"]'); if (t) t.click(); });
  await p.fill('#bs_3e_C7_5_1', TXT);
  await p.evaluate(() => document.getElementById('bs_3e_C7_5_1').blur());
}

await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
const [idT, valT] = Object.entries(REP.persistance)[0];
ok('les réponses survivent au rechargement', (await p.inputValue('#' + idT)) === valT,
   idT + ' = ' + (await p.inputValue('#' + idT)));
ok('le montage survit au rechargement',
   (await p.inputValue('#pt_carte')) === 'SOCLE', await p.inputValue('#pt_carte'));
ok('les verrous survivent au rechargement', await p.evaluate(() => !!window.__exp.ok));
if (billet) ok('billet : la réponse survit au rechargement', (await p.inputValue('#bs_3e_C7_5_1')) === TXT);

// ── une sauvegarde faite avec l'ancien découpage (2 séances de 90 min) se relit ──
// Même clé, même forme {inputs, checks, exp} : le découpage n'a ajouté ni retiré
// aucun champ. Forme relevée sur une sauvegarde réelle de la page d'avant le
// 24/10/2026 (34 champs, réduits ici à cinq).
const err0 = err.length;
await p.evaluate(() => localStorage.setItem('seq_3e_C7_5', JSON.stringify({
  inputs: { hyp: 'Je partirais du cahier des charges.', a0r0: "elle impose l'anémomètre : c'est la seule grandeur du cahier des charges",
            pt_carte: 'SOCLE', pt_anemo: 'A0', reinv: '' },
  checks: {}, exp: { monte: true, teste: true, ok: true } })));
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
ok('une sauvegarde de l’ancien découpage se relit sans erreur',
   err.length === err0 && (await p.inputValue('#a0r0')).startsWith("elle impose l'anémomètre")
   && (await p.inputValue('#pt_anemo')) === 'A0' && (await p.textContent('#rappelHyp')).includes('cahier des charges'),
   err.slice(err0).join(' | ') || (await p.inputValue('#pt_anemo')));

const n0 = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n0} / ${T.length}`);
await b.close(); process.exit(n0 === T.length ? 0 : 1);
