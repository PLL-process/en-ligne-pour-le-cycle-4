/* Contrôle d'une séquence C8.1 — le simulateur, les activités, la mémoire.
 *
 * Usage : node test81.mjs <sequence.html> <attendus.json> <5e|3e>
 *
 * Ce que ce script vérifie que l'œil ne vérifie pas :
 *   · qu'AUCUN verrou expérientiel n'est ouvert à l'ouverture de la page
 *     (règle d'or n°226) ;
 *   · qu'une activité verrouillée REFUSE avant le geste, et l'écrit ;
 *   · que le simulateur de la page calcule exactement ce que le modèle Python
 *     calcule — les attendus sont engendrés par `attendus.py`, jamais recopiés
 *     (règle d'or n°233) ;
 *   · qu'en 5e la contrainte affichée NE DÉPEND PAS du matériau : c'est la
 *     démonstration de la séquence, et un test qui ne regarderait que le
 *     verdict final la manquerait entièrement ;
 *   · qu'en 3e chacun des douze réglages donne le nombre de retenus attendu ;
 *   · que les réponses, les verrous et l'état du simulateur survivent au
 *     rechargement.
 */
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
  process.argv.push('sequence_3e_C8.1_mat-de-la-station.html', 'attendus_3e.json', '3e');
}

const f = process.argv[2];
const REP = JSON.parse(readFileSync(process.argv[3], 'utf8'));
const niveau = process.argv[4];
const src = readFileSync(f, 'utf8');
/* Une phrase coupée par un retour à la ligne du gabarit est la MÊME phrase.
 * Chercher la consigne de sécurité dans le texte brut la faisait manquer selon
 * l'endroit où la ligne était pliée — un contrôle qui dépend de la mise en page
 * ne contrôle pas le contenu. On compare donc sur du texte aplati. */
// Une balise de texte (abbr, b, i, em, strong, span, a) s'efface sans laisser d'espace : « d’un <abbr>OST</abbr>. » se
// lit « d’un OST. », comme à l'écran (infobulles des sigles, n°44, 22/11/2026). Les autres balises séparent les mots.
const norm = t => t.replace(/<\/?(?:abbr|b|i|em|strong|span|a)\b[^>]*>/g, '').replace(/<[^>]+>/g, ' ').replace(/[’‘]/g, "'").replace(/\s+/g, ' ');
const plat = norm(src);
const dit = phrase => plat.includes(norm(phrase));
/* Règle d'or n°298 (vague du thème 3, 26/10/2026) : le référentiel — formulation officielle, code d'appui —
 * a quitté la page élève pour la synthèse professeur du lot. On l'y lit, au mot près. */
const platSynthese = norm(readFileSync(new URL('Synthèses/synthese_professeur_3e_C8.1.html', pathToFileURL(f)), 'utf8'));
const ditSynthese = phrase => platSynthese.includes(norm(phrase));

const b = await chromium.launch();
const p = _groupesRadio(await b.newPage());
const err = [], fail = [], dlg = [];
p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });
p.on('requestfailed', r => fail.push(r.url()));
p.on('dialog', async d => { dlg.push(d.message()); await d.dismiss(); });

const T = []; const ok = (n, c, d = '') => T.push({ n, ok: !!c, d });
const $ = s => p.textContent(s);
/* Séances à onglets (vague de la règle d'or n°311, 04/11/2026) : une activité n'est plus à l'écran au chargement. Avant d'agir
 * sur un champ ou un bouton, on ouvre, comme l'élève, l'onglet de la séance qui le porte ; un champ de l'ouverture se trouve à
 * la séance 1 (dès la séance 2, il est replié dans le volet « Rappel »). Le simulateur suit la séance ouverte : il est toujours à l'écran. */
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

await p.goto(pathToFileURL(f).href, { waitUntil: 'load' });
await p.waitForTimeout(400);

/* ── la page elle-même ───────────────────────────────────────────────────── */
ok('charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('aucune requête échouée', fail.length === 0, fail.slice(0, 2).join(' | '));
ok('aucune boîte modale', dlg.length === 0, dlg.slice(0, 2).join(' | '));

const expDepart = await p.evaluate(() => Object.keys(window.__exp || {}).filter(k => window.__exp[k]));
ok('aucun verrou ouvert à l’ouverture de la page', expDepart.length === 0, expDepart.join(','));

const doublons = await p.evaluate(() => {
  const m = {}, d = [];
  document.querySelectorAll('[id]').forEach(e => { m[e.id] = (m[e.id] || 0) + 1; });
  for (const k in m) if (m[k] > 1) d.push(k + '×' + m[k]);
  return d;
});
ok('aucun identifiant en double', doublons.length === 0, doublons.slice(0, 4).join(' '));

ok('un seul bouton QCM', (await p.$$eval('a.btn[href*="qcm"]', n => n.length)) === 1);
ok('hypothèse d’entrée présente', !!(await p.$('#hyp')));
ok('bandeau de durée présent', /\d+ séances? de \d+ min/.test(await $('.badge.duree')));
ok('le bandeau annonce plus de temps que les activités n’en demandent',
  REP.annonce > REP.activitesMin, REP.annonce + ' contre ' + REP.activitesMin);
ok('la formulation officielle est recopiée (synthèse professeur, n°298)', ditSynthese(REP.formulation),
  REP.formulation.slice(0, 40));
ok('le code d’appui est cité (synthèse professeur, n°298)', ditSynthese(REP.appui), REP.appui);
ok('la formulation officielle du code d’appui est recopiée exactement (synthèse professeur, n°298)',
  ditSynthese(REP.formulationAppui), REP.formulationAppui.slice(0, 46));
ok('consigne de sécurité présente', dit(REP.securite), REP.securite.slice(0, 40));
ok('le secteur est explicitement écarté', /secteur/i.test(src));
ok('les trois versions A/B/C sont annoncées', ['🅰', '🅱', '🅲'].every(x => src.includes(x)));
ok('aucun marqueur de gabarit non remplacé', !/__[A-Z0-9][A-Z_0-9]*__/.test(src),
  (src.match(/__[A-Z0-9][A-Z_0-9]*__/g) || []).slice(0, 3).join(' '));
ok('bloc bonus présent', src.includes('🎁 Bonus'));

/* ── un verrou fermé refuse, et il le dit ────────────────────────────────── */
for (const [n, cle] of Object.entries(REP.verrous)) {
  await ouvrirSeanceDe('[data-check="' + n + '"]');
  await p.click('[data-check="' + n + '"]');
  await p.waitForTimeout(60);
  const fb = await $('#fb' + n);
  ok('activité ' + n + ' refuse tant que « ' + cle + ' » est fermé', fb.startsWith('🔒'),
    fb.slice(0, 50));
}

/* ── le simulateur ───────────────────────────────────────────────────────── */
if (niveau === '5e') {
  const S = REP.simulateur;
  const lus = [];
  for (const m of S.materiaux) {
    await p.selectOption('#mat', m);
    await p.click('#calculer');
    await p.waitForTimeout(50);
    lus.push(await $('#lSigma'));
    ok('coefficient de « ' + m + ' »', (await $('#lCoef')) === S.coefficients[m],
      'lu ' + (await $('#lCoef')) + ', attendu ' + S.coefficients[m]);
  }
  ok('la contrainte ne dépend PAS du matériau',
    lus.every(x => x === S.sigma_service), lus.join(' · '));

  for (const m of S.materiaux) {
    await p.selectOption('#mat', m);
    await p.click('#ajouter');
    await p.waitForTimeout(40);
  }
  ok('les cinq essais sont reportés', (await $('#nEssais')) === String(S.materiaux.length));
  ok('le tableau retient ' + S.retenus + ' matériaux',
    (await $('#nRetenus')) === String(S.retenus), 'lu ' + (await $('#nRetenus')));
  const ecarte = await p.evaluate(nom => {
    const tr = [...document.querySelectorAll('#tab tbody tr')]
      .filter(t => t.cells[0].textContent === nom)[0];
    return tr ? tr.className : 'absent';
  }, S.ecarte);
  ok('« ' + S.ecarte +' » est marqué écarté dans le tableau', ecarte === 'ko', ecarte);
} else {
  for (const r of REP.reglages) {
    await p.selectOption('#haut', r.haut);
    await p.selectOption('#cas', r.cas);
    await p.selectOption('#crit', r.crit);
    await p.click('#simuler');
    await p.waitForTimeout(50);
    ok('réglage ' + r.haut + '·' + r.cas + '·' + r.crit + ' → ' + r.n + ' retenu(s)',
      (await $('#nRet')) === r.n, 'lu ' + (await $('#nRet')));
    const noms = await p.$$eval('#tab tbody tr.ok td:first-child', n => n.map(e => e.textContent));
    ok('réglage ' + r.haut + '·' + r.cas + '·' + r.crit + ' → ce sont les bons',
      noms.length === r.retenus.length && r.retenus.every(x => noms.includes(x)),
      noms.join(' · '));
  }
  const M = REP.moments;
  await p.selectOption('#haut', REP.bonReglage.haut);
  await p.selectOption('#cas', 'vent');
  await p.click('#simuler');
  await p.waitForTimeout(60);
  const lus = await p.$$eval('#tab tbody tr', n =>
    Object.fromEntries(n.map(t => [t.cells[0].textContent, t.cells[1].textContent])));
  for (const [nom, m] of Object.entries(M)) {
    ok('moment du vent sur « ' + nom + ' »',
      lus[nom] === String(m.vent).replace('.', ',') + ' N·m',
      'lu ' + lus[nom] + ', attendu ' + m.vent + ' N·m');
  }
  const noms = Object.keys(M);
  ok('le vent ne charge PAS tous les profilés pareil',
    new Set(noms.map(n => M[n].vent)).size > 1,
    noms.map(n => M[n].vent).join(' · '));
  ok('le banc, lui, charge tout le monde pareil',
    new Set(noms.map(n => M[n].banc)).size === 1,
    noms.map(n => M[n].banc).join(' · '));
}

/* ── les activités, une fois les verrous ouverts ─────────────────────────── */
if (niveau === '3e') {
  await p.selectOption('#haut', REP.bonReglage.haut);
  await p.selectOption('#cas', REP.bonReglage.cas);
  await p.selectOption('#crit', REP.bonReglage.crit);
  await p.click('#simuler');
  await p.waitForTimeout(60);
}
for (const [n, champs] of Object.entries(REP.activites)) {
  for (const [id, val] of Object.entries(champs)) {
    const el = await p.$('#' + id);
    if (!el) { ok('champ ' + id + ' présent', false); continue; }
    await ouvrirSeanceDe('#' + id);
    await p.selectOption('#' + id, val);
  }
  await ouvrirSeanceDe('[data-check="' + n + '"]');
  await p.click('[data-check="' + n + '"]');
  await p.waitForTimeout(60);
  const fb = await $('#fb' + n);
  const total = Object.keys(champs).length;
  ok('activité ' + n + ' validée (' + total + '/' + total + ')',
    fb.includes('✅ ' + total + '/' + total), fb.slice(0, 70));
}

/* ── activité 5 : le cas construit par l'élève (audit du 10/12/2026, « mettre en œuvre ») ─────── */
if (REP.casLibre) {
  await ouvrirSeanceDe('#casLibre');
  const fb6 = async () => (await $('#fb6')) || '';
  await p.click('[data-check="6"]'); await p.waitForTimeout(60);
  ok('activité 5 : sans calcul lancé, rien ne se vérifie', (await fb6()).startsWith('🔒'), (await fb6()).slice(0, 60));
  const saisir = async c => { await p.selectOption('#clMat', c.mat); await p.fill('#clD', String(c.d)); await p.fill('#clE', String(c.e));
    await p.fill('#clH', String(c.h)); await p.fill('#clV', String(c.v)); await p.click('#clCalculer'); await p.waitForTimeout(60); };
  let ecarts = [];
  for (const c of REP.casLibre.cas) {
    await saisir(c);
    const t = (await $('#clResultat')) || '';
    const dit = t.includes('coefficient ' + c.k) && t.includes('flèche ' + c.f + ' mm') && t.includes('masse ' + c.masse + ' kg')
      && t.includes(c.tient ? '✔ Ce cas tient' : '✘ Ce cas ne tient pas');
    if (!dit) ecarts.push(c.mat + ' Ø' + c.d + '×' + c.e + ' → ' + t.replace(/\s+/g, ' ').slice(60, 170));
  }
  ok('activité 5 : la page calcule chaque cas comme le modèle Python (' + REP.casLibre.cas.length + ' cas : k, flèche, masse, verdict)',
    ecarts.length === 0, ecarts.slice(0, 2).join(' | '));
  const tient = REP.casLibre.cas.filter(c => c.tient)[0], lourd = REP.casLibre.cas.filter(c => !c.tient)[0];
  await saisir(lourd); await p.selectOption('#b6q1', REP.casLibre.bon);
  await p.click('[data-check="6"]'); await p.waitForTimeout(60);
  ok('activité 5 : un tube qui ne tient pas le cahier des charges du quai est refusé', !(await fb6()).startsWith('✅'), (await fb6()).slice(0, 80));
  await saisir(Object.assign({}, tient, { v: 150 }));
  await p.click('[data-check="6"]'); await p.waitForTimeout(60);
  ok('activité 5 : le bon tube, mais au vent du toit (150 km/h), est refusé — le cas du quai n’est pas posé',
    !(await fb6()).startsWith('✅') && /180 km\/h/.test(await fb6()), (await fb6()).slice(0, 90));
  await saisir(tient);
  await p.fill('#clD', String(tient.d + 5));
  await p.click('[data-check="6"]'); await p.waitForTimeout(60);
  ok('activité 5 : des valeurs changées après le calcul demandent de le relancer', (await fb6()).startsWith('↻'), (await fb6()).slice(0, 60));
  await saisir(tient);
  await p.click('[data-check="6"]'); await p.waitForTimeout(60);
  ok('activité 5 validée (5/5) : cas du quai posé, tube qui tient, question juste', (await fb6()).startsWith('✅ 5/5'), (await fb6()).slice(0, 60));
  ok('activité 5 : chaque essai est inscrit au journal', (await p.$$eval('#clJournal tbody tr', n => n.length)) >= 4);
  await p.fill('#clE', '2.5'); await p.waitForTimeout(40);
  ok('activité 5 : une valeur changée après la validation la retire (n°340)',
    !(await p.evaluate(() => ((window.__exp || {}).valides || {})['6'])));
  await saisir(tient); await p.click('[data-check="6"]'); await p.waitForTimeout(60);
}

/* ── une réponse fausse est refusée ──────────────────────────────────────── */
const [premierId, bonne] = Object.entries(REP.activites['1'])[0];
const options = await p.$$eval('#' + premierId + ' option, #' + premierId + ' input[type=radio]', n => n.map(e => e.value)); // liste déroulante ou groupe (n°300)
const fausse = options.filter(o => o && o !== bonne)[0];
await ouvrirSeanceDe('#' + premierId);
await p.selectOption('#' + premierId, fausse);
await p.click('[data-check="1"]');
await p.waitForTimeout(60);
ok('une réponse fausse est refusée', !(await $('#fb1')).startsWith('✅'),
  (await $('#fb1')).slice(0, 50));
await p.selectOption('#' + premierId, bonne);
await p.click('[data-check="1"]');
await p.waitForTimeout(60);

/* ── la mémoire ──────────────────────────────────────────────────────────── */
const [idH, valH] = Object.entries(REP.persistance)[0];
await ouvrirSeanceDe('#' + idH);
await p.fill('#' + idH, valH);
await p.waitForTimeout(120);
await p.reload({ waitUntil: 'load' });
await p.waitForTimeout(400);
ok('les réponses survivent au rechargement', (await p.inputValue('#' + idH)) === valH,
  idH + ' = ' + (await p.inputValue('#' + idH)));
ok('l’hypothèse est rappelée au bilan', (await $('#rappelHyp')) === valH,
  await $('#rappelHyp'));
ok('les verrous survivent au rechargement',
  (await p.evaluate(() => Object.keys(window.__exp || {}).filter(k => window.__exp[k]))).length > 0);
ok('le tableau du simulateur est reconstruit au rechargement',
  (await p.$$eval('#tab tbody tr', n => n.length)) > 1);

/* ── le billet de sortie (n°330, 26/11/2026) : une preuve faite seul, sur un objet que la séquence n'a pas étudié (le
 *    poteau du panneau d'affichage). Deux réponses écrites qui survivent au rechargement, deux versions étayées, deux
 *    critères dans la correction, dans la dernière séance, juste avant le Bonus, et aucun bouton (n°333). ── */
if (niveau === '3e') {
  const bs = await p.evaluate(() => {
    const b = document.getElementById('billetSortie'); if (!b) return null;
    const c = b.querySelector('details.correction'), n = b.nextElementSibling, pan = b.closest('.seance-panel');
    const tous = [...document.querySelectorAll('.seance-panel')].filter(x => !/hors/.test(x.id));
    return { zones: b.querySelectorAll('textarea[data-save]').length, etayees: b.querySelectorAll('details.etayage').length,
             criteres: c ? (c.textContent.match(/Critère/g) || []).length : 0,
             avantBonus: !!(n && /Bonus/.test(n.textContent.slice(0, 300))),
             derniere: !!pan && pan === tous[tous.length - 1], boutons: b.querySelectorAll('button').length };
  });
  ok('billet de sortie (n°330) : deux réponses écrites, deux versions étayées, deux critères, dernière séance, avant le Bonus, aucun bouton',
     !!bs && bs.zones === 2 && bs.etayees === 2 && bs.criteres === 2 && bs.avantBonus && bs.derniere && bs.boutons === 0,
     JSON.stringify(bs));
  await ouvrirSeanceDe('#bs_3e_C8_1_1');
  await p.fill('#bs_3e_C8_1_1', 'Le cas vent, la limite élastique, 2 000 mm');
  await p.waitForTimeout(150);
  await p.reload({ waitUntil: 'load' });
  await p.waitForTimeout(400);
  ok('billet de sortie : la réponse écrite survit au rechargement',
     /limite élastique/.test(await p.inputValue('#bs_3e_C8_1_1')), await p.inputValue('#bs_3e_C8_1_1'));
}

const n0 = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n0} / ${T.length}`);
await b.close();
process.exit(n0 === T.length ? 0 : 1);
