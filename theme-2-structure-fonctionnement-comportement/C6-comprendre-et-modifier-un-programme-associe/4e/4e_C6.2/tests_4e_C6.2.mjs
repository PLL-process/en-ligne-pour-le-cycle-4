/* tests_4e_C6.2.mjs — « Le jardin connecté : arrosage automatique », rejouable.
 *
 * LE CONSTAT QUI A DONNÉ CE FICHIER
 * ---------------------------------
 * Dernier lot de la file publiée par `_outils/controle_rapports_tests.py`. Son
 * rapport de QCM portait 16 coches et citait `tests.mjs` — jamais commité ; le
 * rapport de la séquence annonçait « 27/27 » sans coche ni script. Deux dettes,
 * payées ici ensemble (règles d'or n°259 et n°266).
 *
 * CE QUE CETTE SUITE ÉPROUVE EN PROPRE : LA COUPURE RÉSEAU
 * --------------------------------------------------------
 * Cette séquence est la seule du thème 2 qui charge des ressources distantes :
 * **trois éditeurs Vittascience, chacun derrière un lien-bouton ouvert dans un nouvel
 * onglet** (plus de `<iframe>` depuis l'étape 0 de la vague 2, 13/09/2026). Et deux de ses huit activités
 * ont un verrou qui exige d'ouvrir un de ces éditeurs.
 *
 * La question n'est donc pas « la page cite-t-elle un domaine distant » — elle
 * le fait, et l'assume — mais **« que reste-t-il quand le collège n'a pas de
 * réseau ? »**. La suite y répond en fermant vraiment le robinet : toute requête
 * `http(s)` est **abandonnée** avant de partir, pour toute la session. Les huit
 * activités sont ensuite jouées dans cet état.
 *
 * Résultat mesuré, et c'est le cœur de ce fichier : les verrous `vs1` et `vs2`
 * s'ouvrent sur le **geste** de cliquer le lien-bouton, pas sur le chargement de
 * l'onglet Vittascience. Hors réseau, l'élève perd l'éditeur — il ne perd ni la séquence, ni
 * la possibilité de valider. La version 🅲 « sans matériel » que la page annonce
 * est donc tenue, et on le sait maintenant par mesure.
 *
 * CE QU'ELLE NE RECOPIE PAS, ET COMMENT ELLE S'Y PREND ICI
 * --------------------------------------------------------
 * Les six lots précédents laissaient lire leurs `CHECKS` depuis la console :
 * leur script est classique, ses `const` sont des variables globales. **Celui-ci
 * enferme tout dans une fonction anonyme** — `(function(){ "use strict"; … })()`
 * — et rien n'en sort. Un pilote qui compte sur les globales échoue net.
 *
 * La suite lit donc le **fichier source**, qui est la page elle-même, et y
 * extrait les attendus. C'est plus robuste que d'interroger la fenêtre : cela
 * marche que le script soit enfermé ou non. La convention de ce lot est une
 * sixième : l'appel d'aide `sv("id", "valeur")`. Le banc de tests — T1, T2, T3
 * et leurs attendus — est lu dans la table `BENCH` du même source.
 *
 * Usage, depuis ce dossier :
 *   node tests_4e_C6.2.mjs
 * Playwright/Chromium requis. Sortie 0 si tout passe.
 */
import { chromium } from 'playwright';
import path from 'node:path';
import fs from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';

/* Règle d'or n°300 (révision de la séquence, 11/11/2026) : les questions de la page sont des groupes de boutons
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
import { eprouverEditeurs, eprouverPose, executerBloc, eprouverBanc, eprouverRejouer } from '../../../../_ressources-communes/editeur-python/eprouver_exercices.mjs';
// les éditeurs des activités (l'éditeur d'essai de l'échauffement, 05/11/2026, n'en est pas un)
const ACT_PY = '.editeur-py:not(.editeur-py-essai)';

// fileURLToPath, pas .pathname : sous Windows, .pathname donne « /C:/… » et path.join en fait « C:\C:\… »
const ICI = path.dirname(fileURLToPath(import.meta.url));
const SEQ = path.join(ICI, 'sequence-jardin-connecte-arrosage-automatique.html');
const QCM = path.join(ICI, 'qcm_4e_C6.2_arrosage_automatique.html');

const T = []; const ok = (n, c, d = '') => T.push({ n, ok: !!c, d });
const b = await chromium.launch();

/* ════════════════ SÉQUENCE, RÉSEAU COUPÉ (22 contrôles) ════════════════ */
{
const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
/* Le robinet est fermé pour toute la session : rien ne part vers le réseau. */
const bloquees = [];
await ctx.route('**/*', route => {
  const u = route.request().url();
  if (/^https?:/i.test(u)) { bloquees.push(u); return route.abort(); }
  return route.continue();
});
const p = _groupesRadio(await ctx.newPage());
const err = [], dlg = [];
p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });
p.on('dialog', async d => { dlg.push(d.message()); await d.dismiss(); });

await p.goto(pathToFileURL(SEQ).href, { waitUntil: 'load' });
// Révision du 11/11/2026 : le Bonus, le rappel du cahier des charges et les volets des gestes sont repliés ; le banc les ouvre.
await p.evaluate(() => document.querySelectorAll('details.bonus-replie, details.incruste-repliee, details.geste-detail, details.gestes-vitta-replie, details.carte-detail').forEach(d => { d.open = true; }));
await p.waitForTimeout(360);

const texte = (await p.textContent('body')).replace(/\s+/g, ' ');
ok('1 · chargement RÉSEAU COUPÉ : la page s\'affiche, titre et code 4e_C6.2 présents',
   /jardin connecté/i.test(await p.title()) && texte.includes('4e_C6.2'));

const onglets = await p.$$eval('.seance-tab', l => l.map(e => e.dataset.panel));
await p.click('.seance-tab[data-panel="s3"]'); await p.waitForTimeout(120);
const s3 = await p.$eval('#s3', e => e.classList.contains('active'));
await p.click('.seance-tab[data-panel="s1"]'); await p.waitForTimeout(120);
ok(`2 · ${onglets.length} onglets de séance, bascule vers S3 puis retour S1`,
   onglets.length === 3 && s3, onglets.join('|'));

ok('3 · aucun verrou ouvert au chargement — les trois casiers sont vides (n°226)',
   Object.entries(await p.evaluate(() => window.__exp || {}))
     .filter(([k, v]) => k !== 'mode_essentiel'
       && (typeof v === 'object' ? Object.keys(v).length : v)).length === 0,
   JSON.stringify(await p.evaluate(() => window.__exp)));

/* ── les attendus, LUS DANS LE SOURCE de la page ─────────────────────────── */
const SOURCE = fs.readFileSync(SEQ, 'utf8');
const blocCHECKS = SOURCE.slice(SOURCE.indexOf('const CHECKS = {'));
const PLAN = {};
for (const m of blocCHECKS.matchAll(/\n  (\d+)\(\)\s*\{([\s\S]*?)\n  \}/g)) {
  const champs = {};
  for (const s of m[2].matchAll(/\bsv\("([\w.]+)"\s*,\s*"((?:\\.|[^"])*)"\)/g))
    champs[s[1]] = { mode: 'exact', v: s[2] };
  for (const prose of m[2].matchAll(/\$\("([\w.]+)"\)[^$]{0,140}?length\s*>=\s*(\d+)/g))
    champs[prose[1]] = { mode: 'prose', longueur: Number(prose[2]) };
  PLAN[m[1]] = champs;
}
const compte = m => Object.values(PLAN)
  .reduce((s, o) => s + Object.values(o).filter(c => c.mode === m).length, 0);
ok(`4 · attendus extraits des CHECKS : ${compte('exact')} valeurs et ${compte('prose')} rédaction, `
   + `sur ${Object.keys(PLAN).length} activités — rien n'est recopié ici`,
   Object.keys(PLAN).length === 8 && compte('exact') >= 22 && compte('prose') === 2,
   Object.keys(PLAN).join(','));

const ONGLETS = onglets;
async function ouvrirPour(id) {
  if (await p.isVisible('#' + id).catch(() => false)) return true;
  for (const panneau of ONGLETS) {
    await p.click(`.seance-tab[data-panel="${panneau}"]`);
    await p.waitForTimeout(90);
    if (await p.isVisible('#' + id).catch(() => false)) return true;
  }
  return false;
}
async function remplir(n) {
  for (const [id, c] of Object.entries(PLAN[n])) {
    if (!(await ouvrirPour(id))) continue;
    const el = await p.$('#' + id); if (!el) continue;
    if (c.mode === 'prose') {
      await p.fill('#' + id, 'Je choisis un seuil de 30 %, parce que ma plante a besoin d\'eau.'
        .padEnd(c.longueur + 5, ' .'));
      continue;
    }
    if ((await el.evaluate(e => e.tagName)) === 'SELECT') await p.selectOption('#' + id, c.v);
    else await p.fill('#' + id, c.v);
  }
}
const valider = async n => {
  await ouvrirPour(Object.keys(PLAN[n])[0]);
  await p.click(`[data-check="${n}"]`); await p.waitForTimeout(100);
};
const retour = n => p.textContent('#fb' + n);
/* `par.s`, la liste des activités validées, est enfermée elle aussi. On lit
   donc ce que la page MONTRE : la classe du bandeau de retour. */
const estValidee = async n => ((await p.getAttribute('#fb' + n, 'class')) || '')
  .split(/\s+/).includes('ok');

await remplir(1); await valider(1);
ok('5 · activité 1 validée 3 / 3 (capteur, carte programmable, écran) — sans réseau',
   /activité validée ✔ 3\/3/.test(await retour(1)), (await retour(1)).slice(0, 55));
await remplir(2); await valider(2);
ok('6 · activité 2 validée 4 / 4 (de la mesure brute au pourcentage)',
   /4\/4/.test(await retour(2)), (await retour(2)).slice(0, 55));

/* ── LE VERROU DE L'ÉDITEUR, RÉSEAU COUPÉ ────────────────────────────────── */
await remplir(3); await valider(3);
ok('7 · activité 3 REFUSÉE malgré les 5 étapes remises dans l\'ordre — l\'éditeur n\'a pas servi',
   /🔒/.test(await retour(3)) && /éditeur Python/.test(await retour(3))
   && !(await estValidee(3)), (await retour(3)).slice(0, 70));

// l'éditeur Python intégré (04/11/2026) ; l'éditeur d'essai de l'échauffement (05/11/2026) n'est pas un éditeur d'activité
const editeurs = await p.$$eval(ACT_PY, l => l.map(e => e.id));
await ouvrirPour('vs1');
await p.click('#vs1 .vs-lien'); await p.waitForTimeout(200);
ok(`8 · cliquer le lien-bouton de l'éditeur pose le verrou vs1 — le GESTE suffit, `
   + `l'onglet Vittascience n'a pas besoin de se charger (étape 0 de la vague 2 : plus de cadre)`,
   await p.evaluate(() => !!window.__exp.vs1),
   JSON.stringify(await p.evaluate(() => window.__exp.vs1)));

await valider(3);
ok('9 · activité 3 validée 5 / 5 une fois l\'éditeur ouvert, RÉSEAU TOUJOURS COUPÉ',
   /5\/5/.test(await retour(3)) && await estValidee(3),
   (await retour(3)).slice(0, 55));

await remplir(4); await valider(4);
ok('10 · activité 4 validée 3 / 3, et le pseudo-code s\'est écrit en direct',
   /3\/3/.test(await retour(4))
   && (await p.textContent('#pcSigne')) === '<'
   && /MARCHE/.test(await p.textContent('#pcAction')),
   (await p.textContent('#pcSigne')) + ' ' + (await p.textContent('#pcAction')));

await remplir(5); await valider(5);
ok('11 · activité 5 REFUSÉE à son tour : le programme de l\'éditeur n\'a pas passé le banc d\'essai',
   /🔒/.test(await retour(5)) && /banc d'essai/.test(await retour(5)) && !(await estValidee(5)),
   (await retour(5)).slice(0, 70));
await ouvrirPour('vs2');
await p.click('#vs2 .vs-lien'); await p.waitForTimeout(200);
await valider(5);
/* n°333 (25/11/2026) : l'élève ÉCRIT les trois trous ; la page ne lit pas un programme écrit dans Vittascience — le
   geste d'ouvrir le lien ne prouve plus rien ici (il suffit encore à l'activité 3, où le programme est DONNÉ). */
ok('11 bis · ouvrir Vittascience ne valide plus l\'activité 5 : seul le banc d\'essai de la page prouve',
   /🔒/.test(await retour(5)) && !(await estValidee(5)), (await retour(5)).slice(0, 70));
const PROG5 = 'seuil = 30\nwhile True:\n    humidite = lire_capteur_pourcent(A0)\n    if humidite < seuil:\n        demarrer_pompe()\n    else:\n        arreter_pompe()\n    attendre(1)\n';
await executerBloc(p, 'vs2', PROG5, 20000, 1200);   // ⏹ au bout d'une seconde, comme l'élève : le programme tourne sans fin
await p.waitForFunction(() => /conformes/.test((document.getElementById('vs2-banc') || {}).textContent || ''), null, { timeout: 20000 });
await p.waitForTimeout(700);   // l'éditeur sauvegarde 500 ms après la dernière frappe : on vérifie après, comme l'élève
await valider(5);
ok('12 · activité 5 validée 4 / 4 une fois le programme complété dans l\'éditeur, RÉSEAU COUPÉ — banc d\'essai 6 / 6',
   /4\/4/.test(await retour(5)) && await estValidee(5) && /6 \/ 6 essais conformes/.test(await p.textContent('#vs2-banc')),
   (await retour(5)).slice(0, 55) + ' · ' + (await p.textContent('#vs2-banc')).slice(0, 40));

/* ── LE SIMULATEUR ET LE BANC DE TESTS ───────────────────────────────────── */
await ouvrirPour('seuilRange');
const regler = async (id, v) => {
  await p.$eval('#' + id, (s, x) => {
    s.value = String(x); s.dispatchEvent(new Event('input', { bubbles: true }));
  }, v);
  await p.waitForTimeout(70);
};
const BENCH = eval('(' + (SOURCE.match(/const BENCH = (\{[^;]*\});/) || [])[1] + ')');
const [hSec, sSec] = BENCH['1'];
await regler('seuilRange', sSec); await regler('humRange', hSec);
const sec = await p.textContent('#pompeEtat');
await regler('humRange', Number(sSec) + 20);
const humide = await p.textContent('#pompeEtat');
ok(`13 · simulateur : humidité ${hSec} sous le seuil ${sSec} → pompe en marche ; `
   + `${Number(sSec) + 20} au-dessus → arrêt`,
   /en marche/i.test(sec) && /arrêt/i.test(humide), sec.slice(0, 40) + ' | ' + humide.slice(0, 30));

await remplir(6); await valider(6);
ok('14 · activité 6 REFUSÉE : le banc de tests n\'a pas été exécuté',
   /🔒/.test(await retour(6)) && /les 3 tests du banc/.test(await retour(6))
   && !(await estValidee(6)), (await retour(6)).slice(0, 70));

const tests = Object.keys(BENCH);
/* 22/12/2026 : le banc demande d'abord une prédiction ; l'attendu ne se montre qu'après ▶ */
await p.click('.bench-run[data-t="1"]'); await p.waitForTimeout(70);
ok('14 bis · sans prédiction, ▶ ne montre rien et le dit ; la colonne « Attendu » est vide',
   /prédiction/.test(await p.textContent('#benchMsg')) && (await p.textContent('#bt1')).trim() === '—'
   && (await Promise.all(tests.map(t => p.textContent('#ba' + t)))).every(x => x.trim() === '—'));
await p.selectOption('#p6_1', 'arrêt'); await p.click('.bench-run[data-t="1"]'); await p.waitForTimeout(70);
ok('14 ter · une prédiction fausse n\'est pas une faute : la page dit l\'écart, et le test est joué',
   /écart/.test(await p.textContent('#benchMsg')) && (await p.textContent('#bt1')).includes('✔'), await p.textContent('#benchMsg'));
for (const t of tests) await p.selectOption('#p6_' + t, BENCH[t][2]);
const LIB = { MARCHE: 'en marche', 'arrêt': "à l'arrêt" };
for (const t of tests) { await p.click(`.bench-run[data-t="${t}"]`); await p.waitForTimeout(70); }
const obtenus = await Promise.all(tests.map(t => p.textContent('#bt' + t)));
ok(`15 · les ${tests.length} tests du banc exécutés : chacun rend l'attendu que la page déclare `
   + `(${tests.map((t, i) => 'T' + t + ' ' + BENCH[t][2]).join(' · ')})`,
   obtenus.every((o, i) => o.includes(LIB[BENCH[tests[i]][2]]) && o.includes('✔')),
   obtenus.join(' | '));
ok('16 · le badge du banc s\'affiche et le verrou __exp.tests s\'ouvre — cas frontière compris',
   /badge de validation obtenu/.test(await p.textContent('#benchBadge'))
   && await p.evaluate(() => !!window.__exp.tests),
   (await p.textContent('#benchBadge')).slice(0, 50));

await valider(6);
ok('17 · activité 6 validée une fois le banc au vert',
   /activité validée/.test(await retour(6)) && await estValidee(6),
   (await retour(6)).slice(0, 55));

/* ── activité 7 : le cahier des charges à menus (règle d'or n°317) ───────────
   Les bonnes valeurs sont celles des appels sv() de CHECKS[7] ; les options fausses
   sont lues dans les menus de la page. Rien n'est recopié ici. */
const IDS7 = Object.keys(PLAN[7]);
await ouvrirPour(IDS7[0]);
const menus7 = await p.evaluate(ids => ids.map(id => {
  const s = document.getElementById(id);
  return { id, label: s.getAttribute('aria-label') || '', decrit: s.getAttribute('aria-describedby'),
           dansCase: !!s.closest('td.case-menu'), valeurs: [...s.options].map(o => o.value).filter(Boolean),
           textes: [...s.options].filter(o => o.value).map(o => o.text) };
}), IDS7);
const rangs = menus7.map(m => m.valeurs.indexOf(PLAN[7][m.id].v));
ok('18 a · activité 7 : 4 menus DANS le tableau, chacun nommé « Ligne n, … — ton verdict » et relié à sa case de retour',
   menus7.length === 4 && menus7.every((m, i) => m.dansCase && new RegExp('^Ligne ' + (i + 1) + ', .+ — ton verdict').test(m.label)
     && m.decrit === m.id + '-retour'),
   menus7.map(m => m.label.slice(0, 32)).join(' | '));
const longueurs = menus7.map(m => m.textes.map(t => t.length));
ok(`18 b · options mélangées (la bonne au rang ${rangs.map(r => r + 1).join(', ')}) et de même longueur `
   + '(écart ≤ 12 caractères avec chaque fausse)',
   rangs.every(r => r >= 0) && new Set(rangs).size > 1 && menus7.every(m => m.valeurs.length === 4)
   && longueurs.every((l, i) => l.every(x => Math.abs(x - l[rangs[i]]) <= 12)),
   longueurs.map(l => l.join('/')).join(' · '));

await valider(7);
const vides7 = await p.$$eval('.cdcf-verdict .retour-case.visible', l => l.map(r => r.textContent));
ok('18 c · activité 7 vérifiée à vide : chaque case dit « ○ Sans réponse », en texte',
   vides7.length === 4 && vides7.every(t => /^○ Sans réponse/.test(t)), vides7[0] || '');

/* chaque option fausse, une à une : son retour à elle s'écrit sous sa case */
const retours7 = [];
for (const m of menus7) {
  for (const v of m.valeurs.filter(x => x !== PLAN[7][m.id].v)) {
    await p.selectOption('#' + m.id, v); await valider(7);
    retours7.push(await p.evaluate(id => {
      const r = document.getElementById(id + '-retour'), td = r.closest('td');
      return { id, texte: r.textContent, visible: r.offsetHeight > 0, faux: td.classList.contains('faux'),
               marque: (td.querySelector('.qmark') || {}).textContent };
    }, m.id));
  }
}
const textes7 = retours7.map(r => r.texte);
ok(`18 d · les ${retours7.length} options fausses ont chacune SON retour, écrit sous la case après « Vérifier » `
   + '(✘ et pourquoi), jamais la couleur seule',
   retours7.length === 12 && retours7.every(r => r.visible && r.faux && r.marque === '✘'
     && /^✘ .{40,}/.test(r.texte) && !/Relis le critère de la ligne : cette proposition/.test(r.texte))
   && new Set(textes7).size === 12,
   textes7[0].slice(0, 60));

/* le choix s'écrit en entier dans la case, et la case tient à 390 px */
const vu7 = await p.evaluate(id => {
  const s = document.getElementById(id), vu = s.parentNode.querySelector('.menu-vu');
  const d = s.closest('.defile');
  return { egal: vu.textContent === s.options[s.selectedIndex].text, deborde: d.scrollWidth - d.clientWidth,
           page: document.documentElement.scrollWidth - document.documentElement.clientWidth };
}, IDS7[0]);
ok('18 e · le choix s\'écrit en entier dans sa case, et le tableau tient à 390 px (aucun défilement)',
   vu7.egal && vu7.deborde <= 1 && vu7.page <= 1, JSON.stringify(vu7));

await remplir(7); await valider(7);
ok('18 · activité 7 validée 4 / 4 (chaque exigence du besoin et SA preuve)',
   /4\/4/.test(await retour(7)) && await estValidee(7),
   (await retour(7)).slice(0, 55));
ok('18 f · tout juste : plus aucun retour sous les cases, et chaque case porte ✔',
   (await p.$$eval('.cdcf-verdict .retour-case.visible', l => l.length)) === 0
   && (await p.$$eval('.cdcf-verdict td.case-menu', l => l.filter(td => td.classList.contains('juste')
        && (td.querySelector('.qmark') || {}).textContent === '✔').length)) === 4);
await remplir(8); await valider(8);
ok('19 · activité 8 validée 3 / 3 (le bénéfice, la phrase de l\'élève et le seuil justifié)',
   /3\/3/.test(await retour(8)) && await estValidee(8),
   (await retour(8)).slice(0, 55));

ok('20 · progression 8 / 8 activités, RÉSEAU COUPÉ D\'UN BOUT À L\'AUTRE',
   (await p.textContent('#progTxt')).includes('8 / 8')
   && (await p.$$eval('[id^="done-s"]', l => l.map(e => e.textContent.trim())))
        .every(c => c === '✔'),
   await p.textContent('#progTxt'));

/* ── ce que la coupure a réellement empêché ──────────────────────────────── */
const hotes = [...new Set(bloquees.map(u => new URL(u).host))];
ok(`21 · ${bloquees.length} requête(s) distante(s) refusées pendant toute la séance, `
   + `vers ${hotes.length} hôte(s) : ${hotes.join(', ')}`,
   hotes.length > 0 && hotes.every(h => /vittascience|fonts\.g/.test(h)), hotes.join(', '));
ok(`22 · les ${editeurs.length} éditeurs Python sont DANS la page (04/11/2026), chacun avec un lien-bouton facultatif vers `
   + 'fr.vittascience.com ouvert dans un nouvel onglet, et plus aucun cadre : rien ne part avant un geste',
   editeurs.length === 3
   && (await p.$$eval(ACT_PY,
        l => l.every(e => !e.querySelector('iframe') && e.querySelector('a.vs-lien')
             && /^https:\/\/fr\.vittascience\.com\//.test(e.querySelector('a.vs-lien').href)
             && e.querySelector('a.vs-lien').target === '_blank'))),
   editeurs.join(','));

/* ── persistance ─────────────────────────────────────────────────────────── */
/* billet de sortie (règle d'or n°330, 28/11/2026) : seul, sans aide, sur un objet neuf */
{
  const _avant = await p.evaluate(() => (document.querySelector('.seance-panel.active') || {}).id);
  await p.click('.seance-tab[data-panel="s3"]'); await p.waitForTimeout(100);
  const bs = await p.evaluate(() => {
    const s = document.getElementById('billetSortie'); if (!s) return null;
    const corr = s.querySelector('details.correction');
    const bonus = [...document.querySelectorAll('section.card h2')].find(h => /🎁 Bonus/.test(h.textContent));
    return { visible: s.checkVisibility(), zones: s.querySelectorAll('textarea[data-save]').length,
      etayages: s.querySelectorAll('details.etayage').length, boutons: s.querySelectorAll('button').length,
      criteres: (corr.textContent.match(/Critère/g) || []).length, contre: (corr.textContent.match(/✘/g) || []).length,
      avantBonus: !!bonus && s.nextElementSibling === bonus.closest('section'),
      panneau: (s.closest('.seance-panel') || {}).id };
  });
  ok('billet de sortie · il existe, visible à sa séance, juste avant le Bonus', !!bs && bs.visible && bs.panneau === 's3' && bs.avantBonus, JSON.stringify(bs));
  ok('billet de sortie · deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton',
     !!bs && bs.zones === 2 && bs.etayages === 2 && bs.criteres === 2 && bs.contre >= 2 && bs.boutons === 0, JSON.stringify(bs));
  await p.fill('#bs_4e_C6_2_1', 'ma réponse au billet');
  await p.waitForTimeout(800);
  if (_avant) { await p.click(`.seance-tab[data-panel="${_avant}"]`); await p.waitForTimeout(80); }
}
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(360);
ok('billet de sortie · la réponse écrite survit au rechargement', (await p.inputValue('#bs_4e_C6_2_1')) === 'ma réponse au billet');
ok('23 · rechargement : réponses, progression 8 / 8 et les trois verrous sont restaurés',
   (await p.inputValue('#a1q1')) === PLAN[1].a1q1.v
   && (await p.textContent('#progTxt')).includes('8 / 8')
   && (await p.inputValue('#p6_1')) === BENCH['1'][2] && (await p.textContent('#bt3')).includes('✔')
   && await p.evaluate(() => !!(window.__exp.vs1 && window.__exp.vs2 && window.__exp.tests)),
   await p.textContent('#progTxt'));

/* l'activité 7 sur le papier : le choix s'imprime en texte, une case vide donne une ligne,
   ni la liste des options ni les retours ne s'impriment */
{
  await ouvrirPour('a7_cdcf_1');
  const ecran = await p.evaluate(() => [...document.querySelectorAll('.cdcf-verdict .menu-vu')].map(v => v.textContent));
  await p.selectOption('#a7_cdcf_2', '');
  await p.evaluate(() => window.dispatchEvent(new Event('beforeprint')));
  await p.emulateMedia({ media: 'print' }); await p.waitForTimeout(120);
  const papier = await p.evaluate(() => {
    const vis = e => e && getComputedStyle(e).display !== 'none' && e.offsetHeight > 0;
    const z = document.querySelector('.cdcf-verdict');
    const v1 = document.getElementById('a7_cdcf_1').parentNode.querySelector('.menu-vu');
    const v2 = document.getElementById('a7_cdcf_2').parentNode.querySelector('.menu-vu');
    return { texte: vis(v1) ? v1.textContent : '', ligne: vis(v2) && v2.textContent === ''
               && getComputedStyle(v2).borderBottomStyle === 'solid',
             choix: [...z.querySelectorAll('.pp-choix, select, .retour-case, .menu-fleche')].filter(vis).length };
  });
  await p.emulateMedia({ media: 'screen' });
  ok('23 bis · activité 7 imprimée : le choix en texte (« ' + papier.texte.slice(0, 30) + '… »), une ligne pour la case vide, '
     + 'ni options ni retours',
     papier.texte && papier.texte === ecran[0] && papier.ligne && papier.choix === 0, JSON.stringify(papier).slice(0, 90));
}

const liens = await p.$$eval('a[href]', a => a.map(x => x.getAttribute('href')));
const casses = liens.filter(h => h && !/^(https?:|mailto:|#|javascript:)/.test(h))
  .map(h => decodeURIComponent(h.split('#')[0]))
  .filter(h => h && !fs.existsSync(path.join(ICI, h)));
ok(`24 · les ${liens.length} liens internes existent`, casses.length === 0,
   casses.slice(0, 3).join(' · '));

ok('25 · aucune boîte modale, aucune erreur JS malgré les iframes refusées',
   dlg.length === 0 && err.filter(e => !/ERR_FAILED|net::/i.test(e)).length === 0,
   (err[0] || dlg[0] || '').slice(0, 80));
await ctx.close();
}

/* ════════════════ QCM (10 contrôles) ════════════════ */
{
const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
const p = _groupesRadio(await ctx.newPage());
const err = []; p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });

await p.goto(pathToFileURL(QCM).href, { waitUntil: 'load' });
await p.waitForTimeout(300);

const Q = await p.evaluate(() => QUESTIONS.map(q => ({
  c: q.c, n: q.n, o: q.o, r: q.r, d: q.d, expl: q.expl, ex: q.ex, err: q.err, ret: q.ret })));

ok('26 · chargement du QCM, titre à la charte portant le code 4e_C6.2',
   /4e_C6\.2/.test(await p.title()) || /4e_C6\.2/.test(await p.textContent('body')));

ok(`27 · ${Q.length} questions, ${new Set(Q.map(q => q.n)).size} notions toutes distinctes`,
   Q.length === 30 && new Set(Q.map(q => q.n)).size === Q.length,
   String(new Set(Q.map(q => q.n)).size));

const refutations = Q.reduce((s, q) => s + q.d.filter(x => x).length, 0);
ok(`28 · ${refutations} réfutations — une par distracteur — et aucune posée sur la bonne réponse`,
   refutations === Q.length * 3 && Q.every(q => q.d[q.r] === ''), String(refutations));

const rep = [0, 0, 0, 0]; Q.forEach(q => rep[q.r]++);
ok(`29 · bonnes réponses A/B/C/D = ${rep.join('/')} (écart max 1)`,
   Math.max(...rep) - Math.min(...rep) <= 1, rep.join('/'));

const parCode = {};
Q.forEach(q => { parCode[q.c] = (parCode[q.c] || 0) + 1; });
const inventes = Object.keys(parCode).filter(c => !/^C[1-9]\.\d+$/.test(c));
ok(`30 · ${Object.keys(parCode).length} codes du programme, aucun code inventé : `
   + Object.entries(parCode).map(([c, n]) => c + '×' + n).join(' · '),
   inventes.length === 0, inventes.join(' · '));

const incomplets = Q.filter(q => !(q.o.length === 4 && q.d.length === 4 && q.expl && q.ex
                                   && q.err && q.ret && q.n && q.c));
const doublons = Q.filter(q => new Set(q.o).size !== q.o.length);
ok('31 · gabarit complet partout (c n q o r expl ex err d ret), aucune option dupliquée',
   incomplets.length === 0 && doublons.length === 0,
   incomplets.concat(doublons).map(q => q.n).slice(0, 3).join(' · '));

/* Le test le plus utile du rapport d'origine : la bonne réponse ne doit pas se
   deviner à sa longueur. Le seuil de 8 caractères est celui de la maison. */
const SEUIL = 8;
const detachees = Q.filter(q => {
  const l = q.o.map(o => o.length), bonne = l[q.r];
  const autres = l.filter((_, i) => i !== q.r);
  return bonne - Math.max(...autres) > SEUIL || Math.min(...autres) - bonne > SEUIL;
});
const ecart = Q.reduce((s, q) => {
  const l = q.o.map(o => o.length), autres = l.filter((_, i) => i !== q.r);
  return s + l[q.r] - autres.reduce((a, b) => a + b, 0) / autres.length;
}, 0) / Q.length;
ok(`32 · aucune bonne réponse détachée de plus de ${SEUIL} caractères ; écart moyen `
   + `${ecart.toFixed(1)} caractère(s)`,
   detachees.length === 0, detachees.map(q => q.n).slice(0, 3).join(' · '));

const html = await p.content();
ok('33 · aucune réponse exposée dans le HTML rendu (pas de value="v0" révélateur)',
   !/value="v\d"/.test(html));

const retourSeq = await p.$$eval('a[href]', a => a.map(x => x.getAttribute('href'))
  .filter(h => h && /sequence.*\.html$/.test(h)));
ok('34 · le lien de retour vers la séquence du lot pointe sur un fichier réel',
   retourSeq.length > 0
   && retourSeq.every(h => fs.existsSync(path.join(ICI, decodeURIComponent(h)))),
   retourSeq[0] || '');

ok('35 · aucune erreur JS sur le QCM', err.length === 0, err.slice(0, 2).join(' | '));
await ctx.close();
}

/* ════════════════ ÉDITEUR EN MODE CODE : PRÉAMBULE ET BOUTON « COPIER » (3 contrôles) ════════════════
 * Ajouté le 04/10/2026 (lot correctif). Les captures et le déroulé dans Vittascience même ne se testent pas
 * ici (service externe) : ce bloc éprouve seulement ce que NOTRE page promet — un préambule de huit lignes
 * copié à l'identique, des liens en ?mode=code, et plus de blocs fantômes dans la consigne. */
{
const PREAMBULE = [
  'import time; A0 = 0; mesures = [55, 40, 25, 12, 28, 45]; rang = [0]  # ===== Simulation de la carte (7 lignes) : ne les change pas =====',
  'def suivante(): rang[0] = rang[0] + 1; return mesures[(rang[0] - 1) % len(mesures)]',
  'def lire_capteur_pourcent(broche): v = suivante(); print("[capteur]", v, "%"); return v',
  'def lire_capteur(broche): v = suivante() * 1023 // 100; print("[capteur] valeur brute", v); return v',
  'def demarrer_pompe(): print("[pompe] MARCHE")',
  'def arreter_pompe(): print("[pompe] arrêt")',
  'def attendre(secondes): time.sleep(secondes)',
  '# ===== Ton programme commence ici =====',
].join('\n') + '\n';
const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
await ctx.addInitScript(() => {
  window.__copies = [];
  Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: async t => { window.__copies.push(t); } } });
});
await ctx.route('**/*', route => /^https?:/i.test(route.request().url()) ? route.abort() : route.continue());
const p = _groupesRadio(await ctx.newPage());
await p.goto(pathToFileURL(SEQ).href, { waitUntil: 'load' });
// Révision du 11/11/2026 : le Bonus, le rappel du cahier des charges et les volets des gestes sont repliés ; le banc les ouvre.
await p.evaluate(() => document.querySelectorAll('details.bonus-replie, details.incruste-repliee, details.geste-detail, details.gestes-vitta-replie, details.carte-detail').forEach(d => { d.open = true; }));
const copies = [];
for (const id of ['preambule-vs1', 'preambule-vs2', 'preambule-vs3']) {
  const panneau = await p.evaluate(i => { const q = document.getElementById(i).closest('[role=tabpanel], .seance-panel'); return q ? q.id : null; }, id);
  if (panneau) await p.click(`[data-panel="${panneau}"]`);
  await p.evaluate(i => { const d = document.getElementById(i).closest('details'); if (d) d.open = true; }, id);
  await p.click(`.copier-preambule[data-cible="${id}"]`);
  copies.push(await p.evaluate(() => window.__copies[window.__copies.length - 1]));
}
ok('36 · les trois boutons « Copier » copient chacun les huit lignes du préambule, à l\'identique et sans espace insécable',
   copies.length === 3 && copies.every(c => c === PREAMBULE) && !copies.some(c => / /.test(c)),
   copies.map(c => (c || '').split('\n').length - 1).join(' · ') + ' lignes');
const hrefs = await p.$$eval('a.vs-lien', a => a.map(x => x.getAttribute('href')));
ok('37 · les trois liens-boutons ouvrent l\'éditeur en ?mode=code (et plus en mode mixte)',
   hrefs.length === 3 && hrefs.every(h => /^https:\/\/fr\.vittascience\.com\/python\/\?mode=code(&|&amp;|$)/.test(h)),
   hrefs.join(' | '));
const tout = await p.evaluate(() => document.body.textContent);
ok('38 · plus de « blocs capteurs » ni de « blocs à gauche, Python à droite » ; la consigne nomme « Arrêter » dans chaque barre',
   !/blocs\s*«\s*capteurs/i.test(tout) && !/blocs à gauche/i.test(tout) && !/mode=mixed/.test(await p.content())
   && (await p.$$eval(ACT_PY, l => l.length === 3 && l.every(d => /Arrêter/.test(d.textContent)))),
   '');
const essai = await p.evaluate(async () => {
  const bloc = document.querySelector('.gestes-outil .editeur-py-essai');
  const r = bloc && window.EditeurPython ? await window.EditeurPython.executer(document.getElementById('py_echauffement').value) : null;
  return { actif: !!bloc && bloc.classList.contains('editeur-py--actif'), gestes: document.querySelectorAll('.gestes-outil ol.gestes-pratique > li[data-geste]').length,
           suivi: !!document.querySelector('.gestes-outil ol.gestes-pratique--actif'), sortie: r && r.sortie, erreur: r && r.erreur };
});
ok('38 bis · l\'échauffement a son éditeur d\'essai, monté, et ses quatre gestes suivis ; le programme d\'essai s\'exécute : « Bonjour Camille ! » puis « 2 + 3 = 5 » (05/11/2026)',
   essai.actif && essai.gestes === 4 && essai.suivi && essai.sortie === 'Bonjour Camille !\n2 + 3 = 5\n' && !essai.erreur, JSON.stringify(essai));
await ctx.close();
}

/* ════════════════ L'ÉDITEUR PYTHON INTÉGRÉ ET SES FONCTIONS SIMULÉES (04/11/2026) ════════════════
 * Les trois éditeurs remplacent l'onglet Vittascience ; la carte (capteur, pompe, attente) est simulée par la page.
 * Un test par exercice : son code de départ s'exécute et donne ce qu'il doit (les lignes en désordre et les trous ___
 * donnent une erreur EXPLIQUÉE, à la bonne ligne) ; le programme de la correction donne les lignes de la carte
 * simulée ; le verrou de l'activité 3 s'ouvre sur ce que l'exécution AFFICHE. Réseau coupé ici aussi. */
{
const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
const reseau = [];
await ctx.route('**/*', route => { const u = route.request().url(); if (/^https?:/i.test(u)) { reseau.push(u); return route.abort(); } return route.continue(); });
const p = _groupesRadio(await ctx.newPage());
const err = []; p.on('pageerror', e => err.push(e.message));
await p.goto(pathToFileURL(SEQ).href, { waitUntil: 'load' });
// Révision du 11/11/2026 : le Bonus, le rappel du cahier des charges et les volets des gestes sont repliés ; le banc les ouvre.
await p.evaluate(() => document.querySelectorAll('details.bonus-replie, details.incruste-repliee, details.geste-detail, details.gestes-vitta-replie, details.carte-detail').forEach(d => { d.open = true; })); await p.waitForTimeout(300);
await eprouverPose(p, ['vs1', 'vs2', 'vs3'], ok);
ok('éditeur Python · l\'encadré 🔌 nomme les cinq fonctions simulées, et le script de la carte les définit toutes',
   await p.evaluate(() => { const e = document.getElementById('fonctions-simulees'), s = document.getElementById('carte-simulee-arrosage');
     return !!e && !!s && ['lire_capteur(A0)', 'lire_capteur_pourcent(A0)', 'demarrer_pompe()', 'arreter_pompe()', 'attendre(1)'].every(f => e.textContent.includes(f))
       && ['def lire_capteur(', 'def lire_capteur_pourcent(', 'def demarrer_pompe(', 'def arreter_pompe(', 'def attendre('].every(f => s.textContent.includes(f)); }));
await p.evaluate(() => { const v = document.getElementById('vs1'); v.scrollIntoView(); });
await executerBloc(p, 'vs1');   // le code de départ : des lignes en désordre, une erreur, rien ne s'ouvre
const avant = await p.evaluate(() => !!window.__exp.vs1);
await eprouverEditeurs(p, [
  { bloc: 'vs1', nom: 'activité 3', depart: { erreur: 'SyntaxError', ligne: 4, explication: /décalage/ },
    corrige: { quoi: 'la valeur brute du capteur simulé, puis « Humidité du sol : 54.9… % », une fois par seconde, jusqu\'à ⏹',
      arreterApres: 2600, arret: 'bouton', sortie: /^\[capteur\] valeur brute 562\nHumidité du sol : 54\.93\d* %\n\[capteur\] valeur brute 409\nHumidité du sol : 39\.98\d* %\n/,
      code: 'while True:\n    valeur_brute = lire_capteur(A0)\n    humidite = valeur_brute * 100 / 1023\n    print("Humidité du sol :", humidite, "%")\n    attendre(1)\n' } },
  { bloc: 'vs2', nom: 'activité 5', onglet: '[data-panel="s2"]', depart: { erreur: 'SyntaxError', ligne: 4, explication: /trou/ },
    corrige: { quoi: 'arrêt à 55 et 40 %, MARCHE à 25 et 12 %', arreterApres: 3600, arret: 'bouton',
      sortie: /^\[capteur\] 55 %\n\[pompe\] arrêt\n\[capteur\] 40 %\n\[pompe\] arrêt\n\[capteur\] 25 %\n\[pompe\] MARCHE\n\[capteur\] 12 %\n\[pompe\] MARCHE\n/,
      code: 'seuil = 30\nwhile True:\n    humidite = lire_capteur_pourcent(A0)\n    if humidite < seuil:\n        demarrer_pompe()\n    else:\n        arreter_pompe()\n    attendre(1)\n' } },
  { bloc: 'vs3', nom: 'Bonus', onglet: '[data-panel="s3"]', depart: { sortie: '[capteur] 55 %\n[pompe] arrêt\n' } },
], ok);
ok('act. 3 : le verrou reste fermé après une exécution en erreur, et s\'ouvre quand la console affiche « Humidité du sol » (même arrêtée par ⏹)',
   !avant && await p.evaluate(() => !!window.__exp.vs1 && !!window.__exp.vs2));
/* n°333 (25/11/2026) : le banc d'essai de l'activité 5 (six mesures, 30 % pile, puis 12 → 45 %) et du défi nuit */
const BOUCLE = (test, oui, non) => 'seuil = 30\nwhile True:\n    humidite = lire_capteur_pourcent(A0)\n    if humidite ' + test + ' seuil:\n        ' + oui + '\n    else:\n        ' + non + '\n    attendre(1)\n';
await eprouverBanc(p, 'vs2', [
  { nom: 'act. 5, le programme de la correction : 6 / 6', code: BOUCLE('<', 'demarrer_pompe()', 'arreter_pompe()'), conforme: true, verdict: /6 \/ 6 essais conformes/ },
  { nom: 'act. 5, <= au lieu de < : refusé à 30 % pile', code: BOUCLE('<=', 'demarrer_pompe()', 'arreter_pompe()'), conforme: false, verdict: /30 % pile[\s\S]*Obtenu : pompe en MARCHE/ },
  { nom: 'act. 5, « sinon : attendre » : la pompe ne s\'arrête plus après l\'arrosage', code: BOUCLE('<', 'demarrer_pompe()', 'attendre(1)'), conforme: false, verdict: /12 %, puis à 45 %[\s\S]*Obtenu : pompe en MARCHE/ },
  { nom: 'act. 5, > au lieu de < : refusé dès le sol humide', code: BOUCLE('>', 'demarrer_pompe()', 'arreter_pompe()'), conforme: false, verdict: /sol à 45 %/ },
  { nom: 'act. 5, un trou laissé : l\'erreur se dit avec sa ligne', code: BOUCLE('___', '___', '___'), conforme: false, verdict: /une erreur — [^\n]*ligne 4/ },
], ok, { onglet: '[data-panel="s2"]', arreterApres: 1200 });
await eprouverRejouer(p, 'vs2', ok);
const NUIT = (cond) => 'seuil = 30\nSEUIL_JOUR = 50\nluminosite = 80\nhumidite = lire_capteur_pourcent(A0)\nif ' + cond + ':\n    demarrer_pompe()\nelse:\n    arreter_pompe()\n';
await eprouverBanc(p, 'vs3', [
  { nom: 'Bonus, le défi nuit du corrigé : 6 / 6', code: NUIT('humidite < seuil and luminosite > SEUIL_JOUR'), conforme: true, verdict: /6 \/ 6/ },
  { nom: 'Bonus, or au lieu de and : refusé', code: NUIT('humidite < seuil or luminosite > SEUIL_JOUR'), conforme: false },
  { nom: 'Bonus, sans la luminosité : la pompe arrose la nuit, refusé', code: NUIT('humidite < seuil'), conforme: false, verdict: /luminosité 0[\s\S]*Obtenu : pompe en MARCHE/ },
], ok, { onglet: '[data-panel="s3"]' });
ok('Bonus : les trois défis ont leur corrigé, replié, à ouvrir après l\'essai (n°301 ; avant : « sans vérificateur », sans corrigé)',
   await p.evaluate(() => { const c = [...document.querySelectorAll('#bonus details.correction')].find(d => /Corrigé du Bonus/.test(d.querySelector('summary').textContent));
     return !!c && ['Défi nuit', 'Défi réglage', 'Défi maison'].every(x => c.textContent.includes(x)) && /30 &lt;= 30|30 <= 30/.test(c.innerHTML + c.textContent); }));
ok('éditeur Python · réseau coupé : aucune requête tentée, zéro erreur JavaScript', reseau.length === 0 && err.length === 0, reseau.concat(err).slice(0, 3).join(' | '));
await ctx.close();
}

/* ── les QCM : au moins six questions sur document (n°345, 28/11/2026) ── */
{
  const _fs = await import('node:fs'), _cp = await import('node:child_process');
  for (const f of ['qcm_4e_C6.2_arrosage_automatique.html', 'qcm_eclairage_automatique.html']) {
    const src = _fs.readFileSync(path.join(ICI, f), 'utf8');
    const Q = eval(src.match(/const QUESTIONS\s*=\s*(\[[\s\S]*?\n\]);/)[1]);
    const avec = Q.filter(q => q.img), docs = avec.filter(q => /\/doc_/.test(q.img.src));
    ok(`QCM · ${f} : au moins six questions sur document, chaque image présente`,
       avec.length >= 6 && avec.every(q => _fs.existsSync(path.join(ICI, q.img.src))), String(avec.length));
    ok(`QCM · ${f} : chaque document « doc_ » est décrit en entier`, docs.length >= 3 && docs.every(q => (q.img.alt || '').length > 120));
  }
  let aJour = true;
  try { _cp.execSync('python3 documents_qcm.py --verifier', { cwd: ICI, stdio: 'pipe' }); } catch { aJour = false; }
  ok('QCM · documents_qcm_4e_C6.2.json est à jour du lot', aJour);
}

/* Le bilan vient après TOUS les contrôles (10/12/2026) : avant, les cinq contrôles des QCM s'ajoutaient après le total
   affiché, et le banc sortait à 1 même quand tout passait. */
const n = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n} / ${T.length}`);

await b.close();
process.exit(n === T.length ? 0 : 1);
