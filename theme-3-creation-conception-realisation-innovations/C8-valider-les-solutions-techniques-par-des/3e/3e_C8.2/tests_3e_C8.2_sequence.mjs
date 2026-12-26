import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';
/* 22/12/2026 — sans argument, ce banc prend les fichiers de son dossier : un test qu'on ne sait pas
   lancer n'est pas lancé, et ses défauts passent inaperçus. */
if (process.argv.length < 3) {
  process.chdir(import.meta.dirname);
  process.argv.push('sequence_3e_C8.2_mat-de-la-station.html');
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
const f = process.argv[2];
const b = await chromium.launch();
const p = _groupesRadio(await b.newPage());
const err = [], fail = [], dlg = [];
p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });
p.on('requestfailed', r => fail.push(r.url()));
p.on('dialog', async d => { dlg.push(d.message()); await d.dismiss(); });
const T = []; const ok = (n, c, d = '') => T.push({ n, ok: !!c, d });
/* Séances à onglets (vague de la règle d'or n°311, 04/11/2026) : les activités 2 à 5 ne sont plus à l'écran au chargement.
 * Avant d'agir sur un champ, on ouvre, comme l'élève, l'onglet de la séance qui le porte. Le banc suit la séance ouverte. */
const seance = async (id) => { if (!(await p.evaluate(i => document.getElementById(i).classList.contains('active'), id))) {
  await p.click('.seance-tab[data-panel="' + id + '"]'); await p.waitForTimeout(80); } };
await p.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await p.waitForTimeout(600);

ok('charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('aucune requête échouée', fail.length === 0);
ok('aucune boîte modale', dlg.length === 0);

const NOMS = ['Tube aluminium Ø50 × 3', 'Barre pleine acier Ø20', 'Tube PVC Ø50 × 3',
  'Poutre bois 40 × 40', 'Tube acier galvanisé Ø33,7 × 2,6'];
const FLEX = [467, 157, 128, 213, 367];
const FLECHE = ['31,0', '161,7', '723,8', '113,6', '41,1'];
const TRAC = [84.2, 125.7, 23.0, 64.0, 101.6];

// ── flèche lue à la charge d'essai de 100 N ────────────────────────────────
await p.selectOption('#prof', NOMS[0]);
await p.click('#pas2'); await p.click('#pas2');
ok('à 100 N, la flèche du tube alu vaut 31,0 mm', (await p.textContent('#dep')) === '31,0',
   await p.textContent('#dep'));
ok('le banc signale la charge d’essai atteinte',
   /Charge d['’]essai atteinte/.test(await p.textContent('#msg')));
await p.click('#noterFleche100');   // V3 : la lecture à 100 N se note, une rupture ne la remplace pas

// ── rupture en flexion, au pied ────────────────────────────────────────────
for (let i = 0; i < 8; i++) await p.click('#pas2');
ok('le tube alu casse au pied', (await p.textContent('#etat')).includes('CASSÉ AU PIED'),
   await p.textContent('#etat'));
ok('la rupture annonce 467 N', (await p.textContent('#msg')).includes('467'),
   (await p.textContent('#msg')).slice(0, 70));

// ── verrou : trois profilés en flexion ─────────────────────────────────────
await p.evaluate(() => document.querySelector('[data-check="0"]').click());
ok('verrou actif tant que 3 profilés ne sont pas cassés en flexion',
   (await p.textContent('#fb0')).includes('🔒'), (await p.textContent('#fb0')).slice(0, 50));

for (let i = 1; i < 5; i++) {
  await p.selectOption('#prof', NOMS[i]);
  await p.click('#pas2'); await p.click('#pas2'); await p.click('#noterFleche100');
  for (let k = 0; k < 8; k++) await p.click('#pas2');
}
let exp = await p.evaluate(() => ({ f3: !!window.__exp.flex3, f5: !!window.__exp.flex5 }));
ok('verrou 3 profilés flexion ouvert', exp.f3);
ok('verrou 5 profilés flexion ouvert', exp.f5);

await p.selectOption('#a0q1', 'au ras du socle, là où il est encastré');
await p.selectOption('#a0q2', 'très différentes : il cède des centaines de fois plus tôt en flexion');
await p.evaluate(() => document.querySelector('[data-check="0"]').click());
ok('activité 0 validée 2/2', (await p.textContent('#fb0')).includes('2/2'),
   (await p.textContent('#fb0')).slice(0, 60));

// ── mode traction ──────────────────────────────────────────────────────────
await p.click('#mTrac');
ok('les pas passent en kN', (await p.textContent('#pas2')).includes('kN'),
   await p.textContent('#pas2'));
for (let i = 0; i < 5; i++) {
  await p.selectOption('#prof', NOMS[i]);
  for (let k = 0; k < 6; k++) await p.click('#pas2');
}
exp = await p.evaluate(() => !!window.__exp.trac5);
ok('verrou 5 profilés traction ouvert', exp);

// ── activité 1 ─────────────────────────────────────────────────────────────
for (let i = 0; i < 5; i++) await p.fill('#trac' + i, String(TRAC[i]).replace('.', ','));
await p.selectOption('#a1q1', 'Barre pleine acier Ø20');
await p.selectOption('#a1q2', "non : celui qui gagne en traction n'est que quatrième en flexion");
await p.selectOption('#a1q3', "parce qu'en flexion, ce qui compte est autant la forme que la matière");
await p.fill('#a1ph', "Il mesure la resistance a la traction, mais le mat est pousse de cote : il travaille en flexion.");
await p.evaluate(() => document.querySelector('[data-check="1"]').click());
ok('activité 1 validée 9/9', (await p.textContent('#fb1')).includes('9/9'),
   (await p.textContent('#fb1')).slice(0, 70));
await p.fill('#trac0', '84');
await p.evaluate(() => document.querySelector('[data-check="1"]').click());
ok('un relevé de traction approximatif (84 au lieu de 84,2) est refusé',
   (await p.textContent('#fb1')).includes('8/9'), (await p.textContent('#fb1')).slice(0, 40));
await p.fill('#trac0', '84,2');

// ── activité 2 ─────────────────────────────────────────────────────────────
await seance('s2');
await p.selectOption('#a2q1', 'le pousser en tête, perpendiculairement, comme le vent');
await p.selectOption('#a2q2', "la flèche en tête sous une charge d'essai commune");
await p.selectOption('#a2q3', 'la hauteur, la fixation au pied et le point d’application de la charge')
  .catch(() => {}); // l'apostrophe droite suit ; l'ancien repli « #a2q2 index 2 » comptait l'invite de la liste déroulante, absente d'un groupe (n°300)
await p.selectOption('#a2q3', "la hauteur, la fixation au pied et le point d'application de la charge");
await p.fill('#a2q4', '300');
await p.fill('#a2q5', '100');
await p.selectOption('#a2q6', 'je retiens un mât seulement s’il tient les DEUX critères')
  .catch(() => {});
await p.selectOption('#a2q6', "je retiens un mât seulement s'il tient les DEUX critères");
await p.fill('#a2proto', `1. Fixer chaque candidat par encastrement, hauteur libre 2000 mm.
2. Pousser horizontalement en tete, par paliers de 10 N.
3. A 100 N, relever la fleche en tete en mm.
4. Continuer et noter la charge de rupture en N.
5. Reprendre un profile neuf pour chaque candidat.
6. Retenir si rupture >= 300 N ET fleche <= 40 mm.`);
await p.evaluate(() => document.querySelector('[data-check="2"]').click());
ok('protocole non relu : refusé malgré six décisions justes',
   (await p.textContent('#fb2')).includes('0/7 critères déclarés') && !(await p.evaluate(()=>!!window.__exp.valides?.[2])));
for (let i=1;i<=7;i++) await p.check('#a2_relue_'+i);
await p.evaluate(() => document.querySelector('[data-check="2"]').click());
ok('activité 2 : six décisions justes, dépôt et relecture déclarée',
   (await p.textContent('#fb2')).includes('6 / 6') && (await p.evaluate(()=>!!window.__exp.valides?.[2])),
   (await p.textContent('#fb2')).slice(0, 85));
await p.fill('#a2q4', '500');
ok('une décision changée retire immédiatement la validation A2', !(await p.evaluate(()=>!!window.__exp.valides?.[2])));
await p.evaluate(() => document.querySelector('[data-check="2"]').click());
ok('un seuil faux (500 au lieu de 300) est refusé',
   (await p.textContent('#fb2')).includes('5 / 6') && !(await p.evaluate(()=>!!window.__exp.valides?.[2])));
await p.fill('#a2q4', '300');
await p.evaluate(() => document.querySelector('[data-check="2"]').click());
ok('corriger le seuil rétablit le dépôt validé', await p.evaluate(()=>!!window.__exp.valides?.[2]));
await p.uncheck('#a2_relue_7');
ok('décocher un critère retire le dépôt validé', !(await p.evaluate(()=>!!window.__exp.valides?.[2])));
await p.check('#a2_relue_7');
await p.evaluate(() => document.querySelector('[data-check="2"]').click());

// ── activité 3 ─────────────────────────────────────────────────────────────
await seance('s3');
for (let i = 0; i < 5; i++) { await p.fill('#fle' + i, FLECHE[i]); await p.fill('#rup' + i, String(FLEX[i])); }
await p.evaluate(() => document.querySelector('[data-check="3"]').click());
ok('activité 3 validée 10/10', (await p.textContent('#fb3')).includes('10/10'),
   (await p.textContent('#fb3')).slice(0, 70));
await p.fill('#fle4', '41');
await p.evaluate(() => document.querySelector('[data-check="3"]').click());
ok('une flèche arrondie (41 au lieu de 41,1) est refusée',
   (await p.textContent('#fb3')).includes('9/10'), (await p.textContent('#fb3')).slice(0, 40));
await p.fill('#fle4', '41,1');

// ── activité 4 ─────────────────────────────────────────────────────────────
const ANGLES = await p.evaluate(() => {
  const t = {};
  document.querySelectorAll('select[id^="a4q"], fieldset[id^="a4q"]').forEach(s => {
    // liste déroulante (options, invite comprise) ou groupe de boutons radio (n°300) : on compte les propositions non vides
    t[s.id] = [...s.querySelectorAll('option, input[type=radio]')].map(o => o.value).filter(Boolean);
  });
  return t;
});
// révision du 15/11/2026 : la grille des angles morts a une réponse de trop (cinq lignes, six réponses), pour que la
// dernière ligne ne se devine pas
ok('les cinq lignes de l’activité 4 offrent les mêmes 6 réponses (5 angles morts et une de trop)',
   Object.keys(ANGLES).length === 5 && Object.values(ANGLES).every(v => v.length === 6 && JSON.stringify([...v].sort()) === JSON.stringify([...Object.values(ANGLES)[0]].sort())),
   JSON.stringify(Object.keys(ANGLES)));

// ── durée, QCM, hypothèse ──────────────────────────────────────────────────
// 24/10/2026 : « chaque séance a 55 min » (décision de Pascal) — 2 séances de 90 min
// deviennent 4 séances de 55 min (trois ne laisseraient que 5 min de service pour
// 160 min d'activités : n°23). Aucune activité n'est coupée. Page sans onglets : un
// en-tête .seance-entete#seance-N ouvre chaque séance, un bouton .vers-seance la
// termine, la clôture suit la dernière.
const SEANCES = 4;
const duree = await p.$eval('.badge.duree', e => e.textContent.trim()).catch(() => 'absent');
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
      if (m) { min += parseInt(m[1], 10); act.push((s.match(/Activité \d+[ab]?|REFAIRE|Billet de sortie/) || ['?'])[0]); }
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
// 26/11/2026 : le billet de sortie (n°330, environ 5 min) s'ajoute à la séance 4 : 160 + 5 = 165 min
ok('le temps total des activités est conservé (160 min, et 5 min de billet de sortie)',
   parSeance.reduce((a, s) => a + s.min, 0) === 165, String(parSeance.reduce((a, s) => a + s.min, 0)));
ok('chaque activité est dans sa séance (0, 1 | 2 | 3, 4 | 5, REFAIRE, billet de sortie)',
   parSeance.map(s => s.act.join('+')).join(' | ') ===
   'Activité 0+Activité 1 | Activité 2 | Activité 3+Activité 4 | Activité 5+REFAIRE+Billet de sortie',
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
ok('la séance 3 renvoie au protocole rédigé et au banc',
   await p.$eval('#seance-3', e => !!e.querySelector('a[href="#a2proto"]') && !!e.querySelector('a[href="#banc"]'))
   && !!(await p.$('#banc')));
await seance('s1');   // chaque bouton de fin de séance est dans sa séance : on part de la première, comme l'élève
for (const cible of ['#seance-2', '#seance-3', '#seance-4']) {
  await p.click('nav.fin-seance a[href="' + cible + '"]'); await p.waitForTimeout(250);
  const top = await p.evaluate(s => document.querySelector(s).getBoundingClientRect().top, cible);
  ok('le bouton « ' + cible.replace('#seance-', 'Séance ') + ' » amène à son en-tête, sous la barre du haut',
     top >= 0 && top < 140, Math.round(top) + ' px');
}
await p.evaluate(() => window.scrollTo(0, 0));
const qcm = await p.$$eval('a.btn[href*="qcm"]', n => n.length);
ok('un seul bouton QCM', qcm === 1, String(qcm));
ok('hypothèse d’entrée présente', !!(await p.$('#hyp')));
// 25/12/2026 (A2) : la grille de relecture est devenue sept cases à cocher au pied du protocole
ok('grille de relecture du protocole présente : sept critères à cocher', (await p.$$('input[type=checkbox][id^="a2_relue_"]')).length === 7);
// le tracé du mât doit vraiment bouger quand on charge, et casser au pied
await p.click('#mFlex');
await p.selectOption('#prof', NOMS[3]);
const d0 = await p.getAttribute('#mat', 'd');
await p.click('#pas2'); await p.click('#pas2');
const d1 = await p.getAttribute('#mat', 'd');
ok('le tracé du mât se courbe sous la charge', d0 !== d1, d1);
for (let k = 0; k < 4; k++) await p.click('#pas2');
const d2 = await p.getAttribute('#mat', 'd');
ok('le tracé se rompt au pied (deux tronçons)', (d2.match(/M/g) || []).length === 2, d2);
ok('le point de rupture est marqué', Number(await p.getAttribute('#rupt', 'r')) > 0);
// activité 4 : les cinq angles morts
await seance('s3');
const A4 = ["Le banc pousse une fois. Le vent fait vibrer le mât des milliers de fois : c'est la fatigue, et elle casse plus bas que l'essai.",
  "Presque 5 kg à hisser sur un toit et à fixer en haut d'une échelle : le banc, lui, ne pèse rien.",
  "Sous le soleil des tropiques, le PVC vieillit et devient cassant : l'essai, lui, est fait sur un tube neuf.",
  "L'humidité : une poutre qui a pris l'eau ne casse plus à la même charge, et le banc essaie du bois sec.",
  "La galvanisation protège tant qu'on ne la perce pas : c'est le trou de fixation, non traité, qui rouille en premier."];
for (let i = 0; i < 5; i++) await p.selectOption('#a4q' + i, A4[i]);
await p.evaluate(() => document.querySelector('[data-check="4"]').click());
ok('activité 4 validée 5/5', (await p.textContent('#fb4')).includes('5/5'),
   (await p.textContent('#fb4')).slice(0, 60));

// ── activité 5 et REFAIRE ──────────────────────────────────────────────────
await seance('s4');
await p.selectOption('#a5q1', 'deux');
await p.selectOption('#a5q2', 'un seul');
await p.selectOption('#a5q3', "on le refuse en l'état, et mon protocole aurait dû annoncer son incertitude");
await p.fill('#a5avis', "Je recommande le tube aluminium 50x3 : rupture relevee 467 N pour 300 exiges, fleche 31,0 mm pour 40 admis. Mon essai n a pas verifie la fatigue ni l air sale.");
await p.evaluate(() => document.querySelector('[data-check="5"]').click());
ok('activité 5 validée 4/4', (await p.textContent('#fb5')).includes('4/4'),
   (await p.textContent('#fb5')).slice(0, 60));

await p.fill('#reinv', "La ligne 3 passe a 200 N et la ligne 6 exige 600 N : plus aucun candidat ne passe, il faut un profile plus gros ou des haubans.");
await p.evaluate(() => document.querySelector('[data-check="6"]').click());
/* une réponse libre n'est plus « validée » par la page (audit externe, étape 2) : elle est enregistrée, et la page dit
   qu'elle n'est pas corrigée automatiquement (révision du 15/11/2026 : le banc suit la page) */
{ const fb6 = await p.textContent('#fb6');
  ok('réinvestissement : réponse libre enregistrée, renvoyée à la correction',
     /Réponse enregistrée/.test(fb6) ? /pas corrigée automatiquement/.test(fb6) : fb6.includes('1/1'), fb6.slice(0, 50)); }

// ── persistance ────────────────────────────────────────────────────────────
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
ok('les relevés survivent au rechargement', (await p.inputValue('#rup0')) === '467',
   await p.inputValue('#rup0'));
ok('les verrous survivent au rechargement', await p.evaluate(() => !!window.__exp.flex5));

// ── une sauvegarde faite avec l'ancien découpage (2 séances de 90 min) se relit ──
// Même clé, même forme {inputs, exp, flex, trac} : le découpage n'a ajouté ni retiré
// aucun champ. Forme relevée sur une sauvegarde réelle de la page d'avant le 24/10/2026.
const err0 = err.length;
await p.evaluate(() => localStorage.setItem('seq_3e_C8_2_mat_station', JSON.stringify({
  inputs: { hyp: "A mon avis l'essai de traction suffit.", prof: 'Tube aluminium Ø50 × 3',
            a2q1: 'le pousser en tête, perpendiculairement, comme le vent', a2q4: '300', a2proto: '' },
  exp: { flex3: true }, flex: ['Tube aluminium Ø50 × 3', 'Tube PVC Ø50 × 3', 'Poutre bois 40 × 40'], trac: [] })));
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
ok('une sauvegarde de l’ancien découpage se relit sans erreur',
   err.length === err0 && (await p.inputValue('#a2q1')).startsWith('le pousser en tête')
   && (await p.inputValue('#a2q4')) === '300' && (await p.textContent('#rappelHyp')).includes('traction suffit')
   && await p.evaluate(() => !!window.__exp.flex3),
   err.slice(err0).join(' | ') || (await p.inputValue('#a2q4')));

/* ── le billet de sortie (n°330, 26/11/2026) : une preuve faite seul, sur un objet que la séquence n'a pas étudié (le
 * bras de la poulie du jardin) ; deux réponses écrites, deux versions étayées, une correction à deux critères ; aucun
 * bouton (il ne valide rien, n°333) ; à la dernière séance, juste avant le Bonus. */
const bs = await p.evaluate(() => {
  const b = document.getElementById('billetSortie'); if (!b) return null;
  const c = b.querySelector('details.correction'), n = b.nextElementSibling, pan = b.closest('.seance-panel');
  const tous = [...document.querySelectorAll('.seance-panel')].filter(x => !/hors/.test(x.id));
  return { zones: b.querySelectorAll('textarea[data-save]').length, etayees: b.querySelectorAll('details.etayage').length,
           criteres: c ? (c.textContent.match(/Critère/g) || []).length : 0,
           contre: c ? (c.textContent.match(/✘/g) || []).length : 0,
           avantBonus: !!(n && /Bonus/.test(n.textContent.slice(0, 300))),
           derniere: !!pan && pan === tous[tous.length - 1], boutons: b.querySelectorAll('button').length };
});
ok('billet de sortie (n°330) : deux réponses écrites, deux versions étayées, deux critères, des contre-exemples, dernière séance, avant le Bonus, aucun bouton',
   !!bs && bs.zones === 2 && bs.etayees === 2 && bs.criteres === 2 && bs.contre >= 2 && bs.avantBonus && bs.derniere
   && bs.boutons === 0, JSON.stringify(bs));
await seance('s4');
await p.fill('#bs_3e_C8_2_1', 'Flexion ; même longueur, même fixation ; rupture au-delà de 750 N');
await p.waitForTimeout(150);
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
ok('billet de sortie : la réponse écrite survit au rechargement',
   /750 N/.test(await p.inputValue('#bs_3e_C8_2_1')), await p.inputValue('#bs_3e_C8_2_1'));

const r = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${r} / ${T.length}`);
await b.close(); process.exit(r === T.length ? 0 : 1);
