/* Contrôle d'une séquence C7.7 — l'atelier, les activités, la mémoire.
 *
 * Usage : node test77.mjs <sequence.html> <niveau> <attendus.json>
 *
 * Ce que ce script vérifie que l'œil ne vérifie pas :
 *   · qu'AUCUN verrou expérientiel n'est ouvert à l'ouverture de la page
 *     (règle d'or n°226) ;
 *   · que la colonne d'état des cotes affiche exactement ce que la séquence
 *     annonce — « trois lignes portent une croix » doit être vrai ligne par
 *     ligne, et pas seulement en nombre ;
 *   · qu'une correction PARTIELLE ne rend aucun moyen capable. C'est la
 *     démonstration de la séance de 3e, et un test qui ne regarderait que
 *     l'état final la manquerait entièrement (règle d'or n°225) ;
 *   · que les cotes modifiées sans nécessité sont comptées à part ;
 *   · qu'une seule instance de l'atelier existe dans la page.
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
  process.argv.push('sequence_3e_C7.7_produire-le-boitier.html', '3e', 'reponses_3e_C7.7.json');
}

const f = process.argv[2], niveau = process.argv[3];
const REP = JSON.parse(readFileSync(process.argv[4], 'utf8'));
const src = readFileSync(f, 'utf8');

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
 * (dès la séance 2, il est replié dans le volet « Rappel »). L'outil (banc, atelier) suit les séances qui s'en servent. */
async function ouvrirSeanceDe(sel, q = p) {
  const id = await q.evaluate(s => {
    const e = document.querySelector(s); if (!e) return null;
    const pan = e.closest('.seance-panel');
    if (pan) return pan.classList.contains('active') ? null : pan.id;
    const v = e.closest('#ouverture');
    return v && !v.open ? document.querySelector('.seance-tab').dataset.panel : null;
  }, sel);
  if (id) { await q.click('.seance-tab[data-panel="' + id + '"]'); await q.waitForTimeout(80); }
}

await p.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await p.waitForTimeout(500);

ok('charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('aucune requête échouée', fail.length === 0, fail.slice(0, 2).join(' | '));
ok('aucune boîte modale', dlg.length === 0, dlg.slice(0, 2).join(' | '));

const expDepart = await p.evaluate(() => Object.keys(window.__exp || {}).filter(k => window.__exp[k]));
ok('aucun verrou ouvert à l’ouverture de la page', expDepart.length === 0, expDepart.join(','));

ok('un seul atelier dans la page', (await p.$$eval('#etabli', n => n.length)) === 1);
const doublons = await p.evaluate(() => {
  const m = {}, d = [];
  document.querySelectorAll('[id]').forEach(e => { m[e.id] = (m[e.id] || 0) + 1; });
  for (const k in m) if (m[k] > 1) d.push(k + '×' + m[k]);
  return d;
});
ok('aucun identifiant en double', doublons.length === 0, doublons.slice(0, 4).join(' '));

if (REP.editable) {
  const cotes = await p.$$eval('table.traits .val input', n => n.map(e => e.value));
  ok('les cotes sont écrites à la française', cotes.every(v => !v.includes('.')), cotes.join(' '));
}

// ── l'atelier ────────────────────────────────────────────────────────────
const etat = () => p.evaluate(() => ({
  nRet: document.getElementById('nRet').textContent,
  j2: (document.getElementById('nDelai') || document.getElementById('nInutile')).textContent,
  capables: [...document.querySelectorAll('#tab tr.ok')].map(tr => tr.cells[0].textContent),
  etats: [...document.querySelectorAll('table.traits tr[id^=li_]')]
    .map(tr => tr.id.slice(3) + ':' + tr.cells[0].textContent),
  dernier: document.getElementById('verdict').lastElementChild.textContent,
}));
const regler = async r => {
  for (const [id, v] of Object.entries(r || {})) {
    const el = await p.$('#' + id);
    if (!el) { ok('réglage ' + id + ' possible', false); continue; }
    const tag = await el.evaluate(e => e.tagName);
    if (tag === 'SELECT') await p.selectOption('#' + id, String(v));
    else await p.fill('#' + id, String(v));
  }
  await p.waitForTimeout(100);
};

for (const e of REP.atelier.essais) {
  await p.click('#reinit'); await p.waitForTimeout(120);
  await regler(e.regle);
  await p.click('#evaluer'); await p.waitForTimeout(150);
  const s = await etat();
  ok('« ' + e.titre + ' » : ' + e.nRet + ' moyen(s) capable(s)', s.nRet === e.nRet, 'lu ' + s.nRet);
  if (e.j2 !== undefined)
    ok('« ' + e.titre + ' » : seconde jauge à ' + e.j2, s.j2 === e.j2, 'lu ' + s.j2);
  if (e.capables)
    ok('« ' + e.titre + ' » : ce sont les bons',
      e.capables.every(x => s.capables.some(y => y.includes(x))) && s.capables.length === e.capables.length,
      s.capables.join(' · ').slice(0, 80));
  if (e.etats)
    ok('« ' + e.titre + ' » : la colonne d’état dit exactement cela',
      s.etats.join(' ') === e.etats.join(' '), s.etats.join(' '));
  if (e.verdict)
    ok('« ' + e.titre + ' » : le verdict le dit', s.dernier.includes(e.verdict),
      s.dernier.slice(0, 80));
  if (e.exp)
    ok('« ' + e.titre + ' » : le verrou ' + e.exp + ' s’ouvre',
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
ok('le secteur est explicitement écarté', /secteur/i.test(src));
ok('les trois versions A/B/C sont annoncées', ['🅰', '🅱', '🅲'].every(x => src.includes(x)));
// un marqueur de gabarit porte des lettres (__TITRE__) ; « ________ » est le blanc du moteur des essais prédits (05/12/2026)
ok('aucun marqueur de gabarit non remplacé', !/__[A-Z0-9][A-Z_0-9]*__/.test(src),
  (src.match(/__[A-Z0-9][A-Z_0-9]*__/g) || []).slice(0, 3).join(' '));
ok('la formulation officielle est recopiée', src.includes(REP.formulation),
  REP.formulation.slice(0, 40));
ok('le code d’appui est cité', src.includes(REP.appui), REP.appui);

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
     libre ? REP.totaux[n] === '1/1' && /pas corrigée automatiquement/.test(fb) : fb.includes(REP.totaux[n]), fb.slice(0, 80));
}

// ── un verrou fermé refuse, et il le dit ─────────────────────────────────
if (REP.verrou) {
  await p.evaluate(v => { delete window.__exp[v]; }, REP.verrou.exp);
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.verrou.act);
  const fb = await p.textContent('#fb' + REP.verrou.act);
  ok('le verrou fermé refuse la validation', fb.startsWith('🔒'), fb.slice(0, 60));
  await p.evaluate(v => { window.__exp[v] = true; }, REP.verrou.exp);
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
  await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), REP.refus.act);
}

// ── le billet de sortie (n°330, 27/11/2026) : avant le Bonus, deux zones gardées, deux aides, deux critères ──
const TXT_BILLET = "Le bras à 60° : je le ramène à 45°.";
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
  await p.fill('#bs_3e_C7_7_1', TXT_BILLET);
  await p.evaluate(() => document.getElementById('bs_3e_C7_7_1').blur());
}

// ── la mémoire ───────────────────────────────────────────────────────────
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
const [idT, valT] = Object.entries(REP.persistance)[0];
ok('les réponses survivent au rechargement', (await p.inputValue('#' + idT)) === valT,
  idT + ' = ' + (await p.inputValue('#' + idT)));
ok('l’état de l’atelier survit au rechargement',
  (await p.inputValue('#' + REP.temoin[0])) === REP.temoin[1],
  REP.temoin[0] + ' = ' + (await p.inputValue('#' + REP.temoin[0])));
if (billet) ok('billet : la réponse survit au rechargement', (await p.inputValue('#bs_3e_C7_7_1')) === TXT_BILLET);
ok('les verrous survivent au rechargement',
  await p.evaluate(v => !!window.__exp[v], REP.atelier.essais[0].exp || 'evalue'));
ok('le tableau est reconstruit au rechargement',
  (await p.$$eval('#tab tr', n => n.length)) > 1);

// ── les séances de 55 min (décision du 24/10/2026 : une heure par semaine) ──
if (REP.seances) {
  const S = REP.seances;
  ok('le bandeau annonce « ' + S.nombre + ' séances de ' + S.unite + ' min »',
    duree.includes(S.nombre + ' séances de ' + S.unite + ' min'), duree);
  ok('activités + 10 min de service (lancement, transitions, bilan) tiennent dans les séances annoncées',
    S.nombre * S.unite === REP.annonce && REP.activitesMin + 10 <= REP.annonce,
    REP.activitesMin + ' + 10 pour ' + S.nombre + ' × ' + S.unite + ' = ' + S.nombre * S.unite);
  // Les durées de chaque séance, lues à l'écran : en-tête de séance, puis les
  // titres d'activité (⏱ ~N min) jusqu'à l'en-tête suivant, hors Bonus.
  const plan = await p.evaluate(() => {
    const ent = [...document.querySelectorAll('section.seance-entete[id^="seance-"]')];
    const tous = [...document.querySelectorAll('section.seance-entete[id^="seance-"], h2, a.vers-seance, a.btn[href*="qcm"]')];
    return ent.map((e, i) => {
      const deb = tous.indexOf(e), fin = i + 1 < ent.length ? tous.indexOf(ent[i + 1]) : tous.length;
      const morceau = tous.slice(deb + 1, fin);
      const acts = morceau.filter(x => x.tagName === 'H2' && !x.closest('.seance-entete')).map(h => h.textContent.trim());
      const min = acts.filter(t => !/bonus|facultat/i.test(t) && /⏱\s*[~≈]?\s*\d+\s*min/.test(t))
        .map(t => t.match(/⏱\s*[~≈]?\s*(\d+)\s*min/)[1] * 1);
      const vers = morceau.filter(x => x.matches('a.vers-seance')).map(a => a.getAttribute('href'));
      return { id: e.id, titre: e.querySelector('h2').textContent.trim(), min, total: min.reduce((a, b) => a + b, 0),
               vers, bonus: acts.some(t => /bonus/i.test(t)), qcm: morceau.some(x => x.matches('a.btn[href*="qcm"]')) };
    });
  });
  ok(S.nombre + ' en-têtes de séance, dans l’ordre', plan.length === S.nombre &&
    plan.every((s, i) => s.id === 'seance-' + (i + 1)), plan.map(s => s.id).join(' '));
  plan.forEach((s, i) => {
    ok('séance ' + (i + 1) + ' : ' + s.total + ' min d’activités annoncées, au plus ' + S.unite,
      s.total <= S.unite && s.total === S.minutes[i], s.min.join(' + ') + ' = ' + s.total);
    if (i + 1 < plan.length)
      ok('séance ' + (i + 1) + ' : finit par le bouton vers la séance ' + (i + 2),
        s.vers.length === 1 && s.vers[0] === '#seance-' + (i + 2), s.vers.join(' '));
  });
  ok('la somme des séances égale les activités annoncées (' + REP.activitesMin + ' min)',
    plan.reduce((a, s) => a + s.total, 0) === REP.activitesMin);
  const der = plan[plan.length - 1] || {};
  ok('la clôture (Bonus, puis QCM) est dans la dernière séance seulement',
    der.bonus && der.qcm && plan.slice(0, -1).every(s => !s.bonus && !s.qcm));
  const liens = await p.$$eval('nav.seances-liens a', n => n.map(a => a.getAttribute('href')));
  ok('le haut de page mène à chaque séance',
    plan.every(s => liens.includes('#' + s.id)), liens.join(' '));
  // Une activité coupée en deux : la première partie se vérifie seule.
  for (const [n, tot] of Object.entries(REP.parties || {})) {
    await p.evaluate(n => document.querySelector('[data-check="' + n + '"]').click(), n);
    const fb = await p.textContent('#fb' + n);
    ok('activité ' + n + ' (première partie) validée seule (' + tot + ')',
      fb.includes(tot) && fb.includes('Première partie'), fb.slice(0, 60));
  }
  // Une sauvegarde faite avec l'ancien découpage (deux séances de 90 min) se relit.
  const ancienne = REP.ancienneSauvegarde;
  if (ancienne) {
    const e0 = err.length;
    await p.evaluate(([k, v]) => localStorage.setItem(k, JSON.stringify(v)), [ancienne.cle, ancienne.valeur]);
    await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
    const relu = await p.evaluate(ins => Object.entries(ins).every(([id, v]) => {
      const e = document.getElementById(id); return e && e.value === v; }), ancienne.valeur.inputs);
    ok('une sauvegarde de l’ancien découpage se relit sans erreur', relu && err.length === e0,
      err.slice(e0).join(' | '));
  }
  // À 390 px : pas de défilement horizontal, chaque séance atteinte, passage à la suivante.
  const m = _groupesRadio(await b.newPage({ viewport: { width: 390, height: 844 } }));
  const errM = []; m.on('pageerror', e => errM.push(e.message));
  await m.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await m.waitForTimeout(300);
  ok('à 390 px : aucun défilement horizontal',
    !(await m.evaluate(() => document.documentElement.scrollWidth > window.innerWidth)));
  const enVue = id => m.evaluate(id => { const r = document.getElementById(id).getBoundingClientRect();
    return r.top >= -2 && r.top < window.innerHeight / 2; }, id);
  // les liens « Aller à ma séance » sont dans l'ouverture : on les prend à la séance 1, où elle est ouverte
  for (let i = 1; i <= S.nombre; i++) {
    await m.click('.seance-tab[data-panel="s1"]'); await m.waitForTimeout(80);
    await m.click('nav.seances-liens a[href="#seance-' + i + '"]'); await m.waitForTimeout(150);
    ok('à 390 px : le lien du haut atteint la séance ' + i, await enVue('seance-' + i));
  }
  await m.click('.seance-tab[data-panel="s1"]'); await m.waitForTimeout(80);   // de séance en séance, depuis la première
  for (let i = 1; i < S.nombre; i++) {
    await m.click('a.vers-seance[href="#seance-' + (i + 1) + '"]'); await m.waitForTimeout(150);
    ok('à 390 px : « ➡ Séance ' + (i + 1) + ' » mène à son en-tête', await enVue('seance-' + (i + 1)));
  }
  await m.goto(pathToFileURL(f).href + '#seance-' + S.nombre, { waitUntil: 'load' }); await m.waitForTimeout(300);
  await m.reload({ waitUntil: 'load' }); await m.waitForTimeout(300);
  ok('à 390 px : après rechargement, la page reste sur la séance ' + S.nombre, await enVue('seance-' + S.nombre));
  ok('à 390 px : zéro erreur JS', errM.length === 0, errM.slice(0, 2).join(' | '));
  await m.close();
}

const n0 = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n0} / ${T.length}`);
await b.close(); process.exit(n0 === T.length ? 0 : 1);
