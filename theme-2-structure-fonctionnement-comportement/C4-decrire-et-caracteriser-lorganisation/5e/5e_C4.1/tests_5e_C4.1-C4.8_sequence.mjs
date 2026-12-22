/* tests_5e_C4.1-C4.8_sequence.mjs — les seize coches de la séquence, rejouées.
 *
 * LE CONSTAT QUI A DONNÉ CE FICHIER
 * ---------------------------------
 * Le rapport du lot annonçait « Séquence (16 tests) », seize lignes, seize
 * coches vertes — et citait un script `tests_lot05.js` **jamais commité**. Le
 * QCM a reçu sa suite le 31/08/2026 ; la séquence est restée avec sa liste de
 * bonnes intentions (règle d'or n°259).
 *
 * Ce fichier conduit la séquence POUR DE VRAI : il remplit les huit activités,
 * manœuvre le simulateur, provoque un passage devant le détecteur, et lit ce
 * que la page répond.
 *
 * SIX SÉANCES DEPUIS LE 24/10/2026
 * --------------------------------
 * La séance 5 annonçait 25 + 25 + 25 = 75 min pour 55. Le réinvestissement (la
 * sonnette, clé 7) et la clôture passent en séance 6, avec l'activité 7 « Le FAST
 * du lampadaire, complet » (clé 8 : l'exercice 2 de l'atelier FAST, inséré). Les
 * clés des activités déjà validées ne changent pas : une sauvegarde faite avec la
 * version à cinq séances se relit (contrôles 31 à 35).
 *
 * IL NE RECOPIE PAS LES BONNES RÉPONSES. Elles sont extraites des fonctions
 * `CHECKS` de la page elle-même : un test qui recopie ce qu'il doit vérifier
 * cesse de le vérifier, et se désynchronise en silence le jour où la séquence
 * change une option.
 *
 * CE QU'IL A TROUVÉ EN NAISSANT
 * -----------------------------
 * `window.__exp` valait `{"jour":"eteint"}` **au chargement de la page** :
 * `majLampe()` était appelé à l'initialisation et enregistrait l'état affiché
 * comme une expérience observée. Le verrou de l'activité 3 en exige quatre
 * (jour, nuit, nuit+passage, jour+passage) : il s'ouvrait donc en partie tout seul, avant
 * que l'élève ait touché le curseur. C'est exactement ce que la règle d'or
 * n°226 interdit, et le tableau écrit à la main affirmait le contraire.
 *
 * Usage, depuis ce dossier :
 *   node tests_5e_C4.1-C4.8_sequence.mjs
 * Playwright/Chromium requis. Sortie 0 si tout passe.
 */
import { chromium } from 'playwright';
import path from 'node:path';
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
import fs from 'node:fs';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const PAGE = path.join(ICI, 'sequence_5e_C4.1-C4.8_lampadaire_intelligent.html');

const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
const p = _groupesRadio(await ctx.newPage());
const err = [], fail = [], dlg = [];
p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });
p.on('requestfailed', r => { if (!/fonts\.g/.test(r.url())) fail.push(r.url()); });
p.on('dialog', async d => { dlg.push(d.message()); await d.dismiss(); });

const T = []; const ok = (n, c, d = '') => T.push({ n, ok: !!c, d });

await p.goto(pathToFileURL(PAGE).href, { waitUntil: 'load' });
/* révision du 11/11/2026 : le Bonus est replié — le banc l'ouvre, comme l'élève qui a fini */
const _ouvrirVolets = pg => pg.evaluate(() => document.querySelectorAll('details.bonus-replie').forEach(d => { d.open = true; }));
await _ouvrirVolets(p);
await p.waitForTimeout(350);

ok('1 · charge sans erreur JS', err.length === 0, err.slice(0, 2).join(' | '));
ok('2 · aucune requête locale échouée', fail.length === 0, fail.slice(0, 2).join(' | '));

/* ── règle d'or n°226 : aucun verrou ouvert avant le premier geste ───────── */
const expDepart = await p.evaluate(() => window.__exp || {});
ok('3 · aucune expérience enregistrée au chargement (règle n°226)',
   Object.keys(expDepart).length === 0, JSON.stringify(expDepart));
ok('4 · aucune activité validée au chargement',
   Object.keys(await p.evaluate(() => window.__valid || {})).length === 0);

/* ── les réponses attendues, LUES dans la page ───────────────────────────── */
const ATT = await p.evaluate(() => {
  const out = {};
  for (const n of Object.keys(CHECKS)) {
    const m = CHECKS[n].toString().match(/att\s*=\s*(\{[\s\S]*?\})\s*;/);
    out[n] = m ? eval('(' + m[1] + ')') : {};
  }
  return out;
});
const totalChamps = Object.values(ATT).reduce((s, o) => s + Object.keys(o).length, 0);
ok('5 · les bonnes réponses sont extraites de la page, pas recopiées ici',
   Object.keys(ATT).length === 10 && totalChamps >= 51,
   `${Object.keys(ATT).length} activités · ${totalChamps} champs`);

/* Les activités vivent dans six onglets de séance, et un onglet inactif est
   masqué : il faut l'ouvrir comme un élève le ferait. La répartition est celle
   de `majProgress()` dans la page — s5 porte les clés 5, 6 et 10 (6 bis), s6 les clés 8
   (activité 7, le FAST) et 7 (la sonnette). */
const SEANCE = { 1: 's1', 2: 's2', 3: 's3', 4: 's4', 5: 's5', 6: 's5', 7: 's6', 8: 's6', 9: 's6', 10: 's5' };
async function ouvrirSeance(n) {
  await p.click(`.seance-tab[data-panel="${SEANCE[n]}"]`);
  await p.waitForTimeout(120);
}

/** Renseigne les champs d'une activité avec ce que la page attend. */
async function remplir(n) {
  await ouvrirSeance(n);
  for (const [id, v] of Object.entries(ATT[n])) {
    const balise = await p.$eval('#' + id, e => e.tagName);
    if (balise === 'SELECT') await p.selectOption('#' + id, v);
    else await p.fill('#' + id, v);
  }
}
const valider = async n => { await p.click(`[data-check="${n}"]`); await p.waitForTimeout(90); };
const retour = n => p.textContent('#fb' + n);

/** L'exercice d'atelier incrusté en tête de l'activité 1 (diagramme FAST) : ses bonnes
    réponses sont LUES dans la définition JSON de sa section, comme celles des CHECKS. */
async function remplirIncruste(uid) {
  await p.evaluate(uid => {
    const sec = document.getElementById(uid).closest('.atelier-incruste');
    const D = JSON.parse(sec.querySelector('script[type="application/json"]').textContent).exercices[uid];
    const coche = (name, v) => [...document.getElementsByName(name)].find(r => r.value === v).click();
    for (const w of D.widgets) {
      if (w.type === 'choix') coche(w.name, w.bonne);
      else if (w.type === 'classer') w.items.forEach(it => coche(it.name, it.bonne));
      else if (w.type === 'slots') w.slots.forEach(s => coche(s.name, s.bonnes[0]));
      else if (w.type === 'cases') w.bonnes.forEach(v => coche(w.name, v));
    }
  }, uid);
}

/* ── activité 1 : associations + matériaux + justification ───────────────── */
await remplir(1);
await valider(1);
ok('6 · act. 1 refusée tant que la justification ne parle pas du sel marin',
   !/Excellent|Bravo|Très bien/.test(await retour(1)), (await retour(1)).slice(0, 80));
await p.fill('#e1_just', "Près de la mer, les embruns apportent du sel : l'acier rouille vite.");
await valider(1);
ok('6 bis · act. 1 refusée tant que l\'exercice du diagramme FAST inséré n\'est pas réussi',
   /diagramme FAST/.test(await retour(1)) && !(await p.evaluate(() => !!window.__valid[1])),
   (await retour(1)).slice(0, 120));
await p.click('#fa_5e_e1 button.verifier');
await p.waitForTimeout(80);
ok('6 ter · l\'exercice FAST inséré se vérifie à vide (retour à reprendre)',
   (await p.textContent('#fa_5e_e1 .retour')).includes('🔴'),
   (await p.textContent('#fa_5e_e1 .retour')).slice(0, 70));
await remplirIncruste('fa_5e_e1');
await p.click('#fa_5e_e1 button.verifier');
await p.waitForTimeout(80);
ok('6 quater · l\'exercice FAST inséré, rempli juste, est réussi',
   (await p.textContent('#fa_5e_e1 .retour')).includes('Tout est juste'),
   (await p.textContent('#fa_5e_e1 .retour')).slice(0, 70));
await valider(1);
ok('7 · act. 1 validée avec les 9 réponses, la justification et l\'exercice FAST',
   /9 \/ 9/.test(await retour(1)) && await p.evaluate(() => !!window.__valid[1]),
   (await retour(1)).slice(0, 70));

/* ── activité 2 : chaîne d'énergie, ordre et natures ─────────────────────── */
await remplir(2);
await valider(2);
ok('8 · act. 2 refusée sans la chaîne fléchée au cahier',
   !/16 \/ 16 réponses correctes. (Excellent|Bravo|Très bien)/.test(await retour(2)),
   (await retour(2)).slice(0, 80));
await p.fill('#e2_cahier', 'lumineuse → électrique → chimique → électrique → lumineuse');
await valider(2);
/* 17/11/2026 : la partie d) « Les cinq conversions à connaître » (SFC 11) ajoute 5 questions : 11 → 16 */
ok('9 · act. 2 validée (16/16) une fois la chaîne écrite', /16 \/ 16/.test(await retour(2)),
   (await retour(2)).slice(0, 70));

ok('9 bis · d) les cinq conversions : le schéma muet sous les questions, le schéma complet dans la correction',
   await p.evaluate(() => {
     const muet = document.querySelector('figure.schema-sous-les-yeux object[data="Images/cinq_constituants_muet.svg"]');
     const q = document.getElementById('e2_c5');
     const corr = [...document.querySelectorAll('details.correction')].find(d => d.querySelector('object[data="Images/cinq_conversions.svg"]'));
     return !!muet && !!q && !!corr && muet.closest('section') === q.closest('section') && corr.closest('section') === q.closest('section')
       && document.querySelectorAll('#e2_c4 input[data-pourquoi]').length === 3;
   }), 'figure muette, 5 questions, 3 pourquoi par question, correction illustrée');

/* ── activité 3 : LE VERROU EXPÉRIENTIEL ─────────────────────────────────── */
await remplir(3);
await valider(3);
ok('10 · act. 3 REFUSÉE tant que les quatre expériences ne sont pas faites',
   /Fais VRAIMENT les quatre expériences/.test(await retour(3)), (await retour(3)).slice(0, 90));

/** Manœuvre le simulateur comme un élève : curseur, puis bouton de passage. */
async function regler(lum) {
  await p.evaluate(v => {
    const s = document.getElementById('simJour');
    s.value = String(v);
    s.dispatchEvent(new Event('input', { bubbles: true }));
  }, lum);
  await p.waitForTimeout(60);
}
await regler(80);
ok('11 · jour (80 lux) : la LED est éteinte',
   (await p.textContent('#simLedTxt')).includes('éteint'), await p.textContent('#simLedTxt'));
await regler(10);
ok('12 · nuit (10 lux) sans passage : veille',
   (await p.textContent('#simLedTxt')).includes('veille'), await p.textContent('#simLedTxt'));
await p.click('#btnPassage');
await p.waitForTimeout(80);
ok('13 · nuit + passage : pleine puissance',
   (await p.textContent('#simLedTxt')).includes('PLEINE PUISSANCE'),
   await p.textContent('#simLedTxt'));

await regler(80);   // le passage dure 5 s : il fait jour, quelqu'un passe encore
ok('13 bis · jour + passage : la LED reste éteinte',
   (await p.textContent('#simLedTxt')).includes('éteint'), await p.textContent('#simLedTxt'));

const exp = await p.evaluate(() => window.__exp);
ok('14 · les quatre situations sont tracées, et seulement par le geste',
   ['jour', 'nuit', 'nuit+passage', 'jour+passage'].every(k => k in exp), JSON.stringify(exp));

await valider(3);
ok('15 · act. 3 validée (11/11) une fois les expériences réellement faites',
   /11 \/ 11/.test(await retour(3)), (await retour(3)).slice(0, 70));

/* ── activités 4 à 7 ─────────────────────────────────────────────────────── */
await remplir(4);
await p.fill('#e4_6', '2');
await valider(4);
ok('16 · act. 4 descripteurs et lecture de la table validée (7/7)',
   /7 \/ 7/.test(await retour(4)), (await retour(4)).slice(0, 70));

await remplir(5);
await valider(5);
ok('17 · act. 5 réseau local validée (6/6)', /6 \/ 6/.test(await retour(5)),
   (await retour(5)).slice(0, 70));

await remplir(6);
await valider(6);
ok('18 · act. 6 refusée tant que la justification n\'explique pas le conflit',
   /justification/.test(await retour(6)), (await retour(6)).slice(0, 90));
await p.fill('#e6_just',
  'Deux machines de même nom : le réseau ne sait plus à qui livrer, une adresse doit être unique.');
await valider(6);
ok('19 · act. 6 jeu du courrier validée (5/5)', /5 \/ 5/.test(await retour(6)),
   (await retour(6)).slice(0, 70));

await remplir(10);
await p.evaluate(() => { const c = document.querySelector('#e10_6 input:checked'); if (c) c.checked = false; });
await valider(10);
ok('19 bis · act. 6 bis validée sans la question 6, facultative (5/5)', /5 \/ 5/.test(await retour(10)) && await p.evaluate(() => !!window.__valid[10]),
   (await retour(10)).slice(0, 70));
await remplir(10);
await valider(10);
ok('19 ter · act. 6 bis validée avec la question 6 (6/6)', /6 \/ 6/.test(await retour(10)) && await p.evaluate(() => !!window.__valid[10]),
   (await retour(10)).slice(0, 70));

await remplir(7);
await valider(7);
ok('20 · act. 7 réinvestissement sonnette connectée validée (6/6)',
   /6 \/ 6/.test(await retour(7)), (await retour(7)).slice(0, 70));

/* ── séance 6, activité 7 (clé 8) : l'exercice 2 de l'atelier FAST, inséré ── */
await ouvrirSeance(8);
await valider(8);
ok('20 bis · activité 7 (FAST) refusée tant que l\'exercice inséré n\'est pas réussi',
   /Tout est juste/.test(await retour(8)) && !(await p.evaluate(() => !!window.__valid[8])),
   (await retour(8)).slice(0, 110));
await p.click('#fa_5e_e2 button.verifier');
await p.waitForTimeout(80);
ok('20 ter · l\'exercice FAST e2 inséré se vérifie à vide (retour à reprendre)',
   (await p.textContent('#fa_5e_e2 .retour')).includes('🔴'),
   (await p.textContent('#fa_5e_e2 .retour')).slice(0, 70));
await remplirIncruste('fa_5e_e2');
await p.click('#fa_5e_e2 button.verifier');
await p.waitForTimeout(80);
ok('20 quater · l\'exercice FAST e2, rempli juste, est réussi',
   (await p.textContent('#fa_5e_e2 .retour')).includes('Tout est juste'),
   (await p.textContent('#fa_5e_e2 .retour')).slice(0, 70));
const caseSchema = await p.evaluate(() => [...document.querySelectorAll('#fa_5e_e2 [data-miroir], #fa-lamp2 text')]
  .map(e => e.textContent).join(' | '));
ok('20 quinquies · les choix s\'écrivent dans le schéma vivant (batterie, panneau, détecteur)',
   /batterie/.test(caseSchema) && /panneau solaire/.test(caseSchema) && /détecteur de mouvement/.test(caseSchema),
   caseSchema.slice(0, 120));
await valider(8);
ok('20 sexies · activité 7 (FAST) validée une fois l\'exercice réussi',
   /5 \/ 5/.test(await retour(8)) && await p.evaluate(() => !!window.__valid[8]),
   (await retour(8)).slice(0, 70));
const sauvee = await p.evaluate(() => JSON.parse(localStorage.getItem('seq_5e_C4.1-C4.8_lampadaire') || '{}'));
const capte = [...Object.keys(sauvee.inputs || {}), ...Object.keys(sauvee.radios || {})].filter(k => /^fa_5e_/.test(k));
ok('20 septies · la sauvegarde de la page ne capte pas les champs des exercices insérés (ils ont leur clé)',
   capte.length === 0, capte.slice(0, 4).join(' · '));

/* ── progression, hypothèse, persistance ─────────────────────────────────── */
/* ── séance 6, l'échauffement (clé 9) : les deux chaînes du lampadaire, de mémoire, posées dans le schéma ── */
await remplir(9);
await valider(9);
ok('20 octies · l\'échauffement de la séance 6 (les deux chaînes de mémoire) validé (8/8)',
   /8 \/ 8/.test(await retour(9)) && await p.evaluate(() => !!window.__valid[9]), (await retour(9)).slice(0, 70));

ok('21 · progression 10 / 10 activités validées',
   (await p.textContent('#progTxt')).includes('10 / 10'), await p.textContent('#progTxt'));
const coches = await p.$$eval('[id^="done-s"]', l => l.map(e => e.textContent.trim()));
ok('22 · les six séances portent leur coche', coches.length === 6 && coches.every(c => c === '✔'),
   coches.join('|'));

/* Règle d'or n°311 : dès la séance 2, l'hypothèse est repliée dans le volet
   « Rappel » ; l'élève l'écrit à la séance 1, on y retourne comme lui. */
await ouvrirSeance(1);
await p.fill('#hyp1', 'Je pense que le lampadaire s\'allume seulement quand il fait nuit.');
await p.waitForTimeout(120);
ok('23 · l\'hypothèse est rappelée dès la saisie',
   (await p.textContent('#hypRappelTxt')).includes('nuit'),
   await p.textContent('#hypRappelTxt'));

/* ── billet de sortie (règle d'or n°330, 28/11/2026) : seul, sans aide, sur un objet neuf ── */
{
  const avant = await p.evaluate(() => document.querySelector('.seance-panel.active').id);
  await p.click('.seance-tab[data-panel="s6"]'); await p.waitForTimeout(100);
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
  ok('billet de sortie · il existe, visible à la séance 6', !!bs && bs.visible && bs.panneau === 's6', JSON.stringify(bs));
  ok('billet de sortie · deux zones gardées, deux versions étayées', !!bs && bs.zones === 2 && bs.etayages === 2);
  ok('billet de sortie · une correction à deux critères, des contre-exemples, aucun bouton',
     !!bs && bs.criteres === 2 && bs.contre >= 2 && bs.boutons === 0, JSON.stringify(bs));
  ok('billet de sortie · juste avant le Bonus', !!bs && bs.avantBonus);
  await p.fill('#bs_5e_C4_1_1', 'ACQUÉRIR : le détecteur de présence');
  await p.click(`.seance-tab[data-panel="${avant}"]`); await p.waitForTimeout(80);
  await p.click('#btnSave'); await p.waitForTimeout(150);
}

await p.reload({ waitUntil: 'load' });  await _ouvrirVolets(p);
await p.waitForTimeout(350);
ok('24 · les réponses survivent au rechargement',
   (await p.inputValue('#e5_1')) === ATT[5].e5_1, await p.inputValue('#e5_1'));
ok('billet de sortie · la réponse écrite survit au rechargement',
   (await p.inputValue('#bs_5e_C4_1_1')) === 'ACQUÉRIR : le détecteur de présence', await p.inputValue('#bs_5e_C4_1_1'));
ok('25 · les validations survivent au rechargement',
   (await p.textContent('#progTxt')).includes('10 / 10'), await p.textContent('#progTxt'));
ok('26 · les traces d\'expériences survivent au rechargement',
   await p.evaluate(() => ['jour', 'nuit', 'nuit+passage', 'jour+passage'].every(k => k in (window.__exp || {}))));
const cochesFast = await p.$$eval('#fa_5e_e1 input[type=radio]:checked', l => l.length);
ok('26 bis · l\'exercice FAST inséré retrouve ses 8 réponses au rechargement (sa propre sauvegarde)',
   cochesFast === 8, cochesFast + ' cases cochées');
const cochesFast2 = await p.$$eval('#fa_5e_e2 input[type=radio]:checked', l => l.length);
ok('26 ter · l\'exercice FAST e2 (séance 6) retrouve ses 5 réponses au rechargement',
   cochesFast2 === 5, cochesFast2 + ' cases cochées');

/* ── liens locaux et hygiène ─────────────────────────────────────────────── */
const liens = await p.$$eval('a[href]', a => a.map(x => x.getAttribute('href')));
const casses = liens
  .filter(h => h && !/^(https?:|mailto:|#|javascript:)/.test(h))
  .map(h => decodeURIComponent(h.split('#')[0]))
  .filter(h => h && !fs.existsSync(path.join(ICI, h)));
ok('27 · aucun lien local cassé', casses.length === 0, casses.slice(0, 3).join(' · '));

const ids = await p.evaluate(() => [...document.querySelectorAll('[id]')].map(e => e.id));
ok('28 · aucun identifiant HTML en double', ids.length === new Set(ids).size);
ok('29 · aucune boîte modale sur tout le parcours', dlg.length === 0, dlg.join(' | '));
ok('30 · aucune erreur JS après l\'ensemble des interactions', err.length === 0,
   err.slice(0, 2).join(' | '));

/* ── six séances : le temps, la navigation, la clôture ───────────────────── */
const decoupe = await p.evaluate(() => {
  const ong = [...document.querySelectorAll('.seance-tab')].map(o => o.dataset.panel);
  const minutes = ong.map(id => [...document.querySelectorAll('#' + id + ' .activite > header .duree')]
    .reduce((s, d) => s + parseInt(d.textContent.replace(/\D+/g, ''), 10), 0));
  const bandeau = (document.querySelector('.badge.duree') || {}).textContent || '';
  return { ong, minutes, bandeau };
});
ok('31 · six onglets, et le bandeau dit « 6 séances de 55 min »',
   decoupe.ong.join() === 's1,s2,s3,s4,s5,s6' && /6 séances de 55 min/.test(decoupe.bandeau),
   decoupe.ong.join() + ' · ' + decoupe.bandeau);
ok('32 · chaque séance annonce 55 min d\'activités au plus (s1 : 45, s5 : 50, s6 : 40 depuis le 22/12/2026)',
   decoupe.minutes.every(m => m > 0 && m <= 55) && decoupe.minutes[0] === 45 && decoupe.minutes[4] === 50 && decoupe.minutes[5] === 40,
   decoupe.minutes.join(' / '));
await ouvrirSeance(5);
await p.click('#s5 .vers-seance[data-vers="s6"]');
await p.waitForTimeout(150);
const apresBouton = await p.evaluate(() => ({ actif: document.querySelector('.seance-panel.active').id,
  volet: document.getElementById('ouverture').classList.contains('volet'),
  taches: document.getElementById('tachesBandeau').textContent }));
ok('33 · le bouton de fin de séance 5 ouvre la séance 6 (volet « Rappel » replié, tâches de la séance 6)',
   apresBouton.actif === 's6' && apresBouton.volet && /Séance 6/.test(apresBouton.taches) && /FAST/.test(apresBouton.taches),
   JSON.stringify(apresBouton).slice(0, 140));
const cloture = await p.evaluate(() => {
  const ou = t => [...document.querySelectorAll('.seance-panel')].filter(pn => [...pn.querySelectorAll('h2')].some(h => h.textContent.includes(t))).map(pn => pn.id).join();
  return { bonus: ou('Bonus'), bilan: ou('Mon bilan'), qcm: ou('Prêt·e'), synth: ou('Synthèse de la séquence'), sonnette: document.getElementById('act7').closest('.seance-panel').id };
});
ok('34 · la sonnette, la synthèse, le Bonus, le bilan et le QCM sont en séance 6, et seulement là',
   Object.values(cloture).every(v => v === 's6'), JSON.stringify(cloture));

/* Une sauvegarde faite avec la version à cinq séances (activités 1 à 7 validées) se relit. */
await p.evaluate(() => {
  localStorage.removeItem('rep_fast_5e_e2');
  localStorage.setItem('seq_5e_C4.1-C4.8_lampadaire', JSON.stringify({
    inputs: { e5_1: 'terminaux', e7_1: 'la sonnerie de la vie scolaire', hyp1: 'Ancienne hypothèse.' },
    radios: { confiance: '3' }, valid: { 1: true, 2: true, 3: true, 4: true, 5: true, 6: true, 7: true },
    exp: { jour: 'eteint', nuit: 'veille', 'nuit+passage': 'fort' } }));
});
const errAvant = err.length;
await p.reload({ waitUntil: 'load' });  await _ouvrirVolets(p);
await p.waitForTimeout(350);
const reprise = await p.evaluate(() => ({ prog: document.getElementById('progTxt').textContent,
  s5: document.getElementById('done-s5').textContent.trim(), s6: document.getElementById('done-s6').textContent.trim(),
  e7: document.getElementById('e7_1').value, hyp: document.getElementById('hyp1').value }));
ok('35 · une sauvegarde de la version à cinq séances se relit : 7 / 10, séances 5 (activité 6 bis neuve) et 6 à finir',
   err.length === errAvant && reprise.prog.includes('7 / 10') && reprise.s5 === '' && reprise.s6 === '' &&
   reprise.e7.startsWith('la sonnerie') && reprise.hyp === 'Ancienne hypothèse.', JSON.stringify(reprise));

/* ── clôture : le Bonus a un champ et un corrigé complet par défi ; le bilan a son positionnement ── */
await ouvrirSeance(7);
const bonus = await p.evaluate(() => {
  const sec = [...document.querySelectorAll('#s6 section.card')].find(s => /Bonus/.test(s.querySelector('h2')?.textContent || ''));
  return [...sec.querySelectorAll('.bonus-defi')].map(d => {
    const c = d.querySelector('details.correction');
    const champ = d.querySelector('textarea[id]');
    return { id: d.id, champ: champ ? champ.id : null,
      etaye: !!(champ && champ.nextElementSibling && champ.nextElementSibling.matches('details.etayage')),
      replie: !!c && !c.open, resume: c ? c.querySelector('summary').textContent : '',
      erreurs: !!c && /Erreurs classiques/.test(c.textContent), pourquoi: !!c && /Pourquoi/.test(c.textContent),
      texte: c ? c.textContent : '' };
  });
});
ok('36 · Bonus : trois défis, chacun avec son champ, sa version étayée et un corrigé replié (réponse, pourquoi, erreurs classiques)',
   bonus.length === 3 && bonus.every(b => b.champ && b.etaye && b.replie && /Corrigé/.test(b.resume) && b.erreurs && b.pourquoi),
   bonus.map(b => `${b.id}:${b.champ}/${b.etaye}/${b.replie}/${b.erreurs}/${b.pourquoi}`).join(' · '));
const [maq, mai, fil] = bonus.map(b => b.texte);
ok('37 · les corrigés disent ce qu\'il faut observer : 4 états de la LED, une chaîne exemple fléchée, le ping et le doublon d\'adresse dans Filius',
   /éteinte[\s\S]*en veille[\s\S]*pleine puissance[\s\S]*éteinte/.test(maq)
   && /ALIMENTER[\s\S]*DISTRIBUER[\s\S]*CONVERTIR/.test(mai) && /TRANSMETTRE est absent/.test(mai)
   && /ping 192\.168\.1\.107/.test(fil) && /même adresse/.test(fil) && /Afficher les échanges de données/.test(fil),
   [maq.length, mai.length, fil.length].join(' / ') + ' caractères');
await p.fill('#bonusFilius', 'Essai : PC-TECHNO-01 en 192.168.1.11.');
const pos = await p.evaluate(() => [...document.querySelectorAll('#s6 fieldset.positionnement')].map(f => ({
  code: (f.querySelector('legend')?.textContent || '').slice(0, 7),
  radios: f.querySelectorAll('input[type=radio]').length,
  noms: new Set([...f.querySelectorAll('input[type=radio]')].map(r => r.name)).size,
  etiquetes: [...f.querySelectorAll('input[type=radio]')].every(r => !!document.querySelector(`label[for="${r.id}"]`)) })));
const codes = ['5e_C4.1', '5e_C4.2', '5e_C4.3', '5e_C4.4', '5e_C4.5', '5e_C4.6', '5e_C4.7', '5e_C4.8'];
ok('38 · bilan : « Je me positionne », un groupe de quatre boutons radio par code (les huit), chacun étiqueté',
   pos.length === 8 && pos.every((g, i) => g.code === codes[i] && g.radios === 4 && g.noms === 1 && g.etiquetes),
   pos.map(g => `${g.code}:${g.radios}`).join(' '));
for (const [i, c] of ['c41', 'c42', 'c43', 'c44', 'c45', 'c46', 'c47', 'c48'].entries())
  await p.check(`#pos_${c}_${(i % 4) + 1}`);
await p.waitForTimeout(800);
await p.reload({ waitUntil: 'load' });  await _ouvrirVolets(p);
await p.waitForTimeout(350);
const posApres = await p.evaluate(() => ['c41', 'c42', 'c43', 'c44', 'c45', 'c46', 'c47', 'c48']
  .map(c => (document.querySelector(`input[name="pos_${c}"]:checked`) || {}).value || '-'));
ok('39 · le positionnement et les champs du Bonus survivent au rechargement',
   posApres.join() === 'insuffisante,fragile,satisfaisante,tres-bonne,insuffisante,fragile,satisfaisante,tres-bonne'
   && (await p.inputValue('#bonusFilius')).startsWith('Essai'), posApres.join(' '));
/* ── séance 2 : les deux chaînes animées, pas à pas (30/10/2026) ─────────────
   L'animation remplace le schéma fixe à l'écran ; le schéma fixe reste dans un volet replié (agrandir), et s'imprime.
   « Suivant » n'est pas bloqué à la prédiction (le banc commun du lecteur doit pouvoir parcourir toutes les étapes) ;
   c'est « Regarder » qui s'y arrête, et choisir une réponse mène à l'étape 5 avec son retour. */
await ouvrirSeance(2);
const SEL = '#chaines-lampadaire-pas-a-pas';
const cpt = () => p.$eval(`${SEL} [data-lpp="compte"]`, e => e.textContent.trim());
const anim = await p.evaluate(sel => {
  const b = document.querySelector(sel), s2 = document.getElementById('s2'), vol = document.getElementById('chlFixe');
  const voix = [];
  for (let k = 1; k <= 9; k++) voix.push('Audio/chaines_lampadaire_etape' + k);
  return { dansS2: !!b && s2.contains(b), avantAct2: !!b && !!(b.compareDocumentPosition(document.getElementById('act2')) & Node.DOCUMENT_POSITION_FOLLOWING),
    dispo: document.getElementById('chlDessin').getAttribute('data-dispo'), blocs: document.querySelectorAll('#chlDessin .chx-bloc').length,
    defile: (bo => bo.scrollWidth > bo.clientWidth + 2 && bo.classList.contains('cel') && bo.getAttribute('role') === 'region' && bo.tabIndex === 0)(document.getElementById('chlBoite')),
    lisible: (s => Math.min(...[...s.querySelectorAll('text')].map(t => parseFloat(getComputedStyle(t).fontSize) * s.getBoundingClientRect().width / s.viewBox.baseVal.width)))(document.getElementById('chlDessin')),
    bandeau: !document.getElementById('chlBandeau').hidden,
    volet: !!vol && !vol.classList.contains('ouvert') && document.getElementById('chlFixeCorps').getBoundingClientRect().height === 0
      && !!vol.querySelector('object[data="Images/chaines_energie_information_lampadaire.svg"]'),
    objetHorsVolet: [...document.querySelectorAll('object[data="Images/chaines_energie_information_lampadaire.svg"]')].filter(o => !o.closest('#chlFixe')).length,
    large: document.documentElement.scrollWidth > innerWidth + 1, voix: b.getAttribute('data-lpp-voix') };
}, SEL);
const voixManquantes = [];
for (let k = 1; k <= 9; k++) for (const e of ['.ogg', '.mp3'])
  if (!fs.existsSync(path.join(ICI, 'Audio', 'chaines_lampadaire_etape' + k + e))) voixManquantes.push(k + e);
ok('41 · séance 2 : les deux chaînes animées, avant l\'activité 2, « Étape 1 / 9 », huit blocs ; à 390 px, EN LIGNE (n°376) : textes ≥ 12 px, la boîte défile de côté (atteignable au clavier), la page non, le dehors en bandeau ; le schéma fixe dans un volet replié ; neuf prises de voix',
   anim.dansS2 && anim.avantAct2 && (await cpt()) === 'Étape 1 / 9' && anim.blocs === 8 && anim.dispo === 'large' && anim.defile && anim.lisible >= 11.9 && anim.bandeau && !anim.large
   && anim.volet && anim.objetHorsVolet === 0 && voixManquantes.length === 0,
   JSON.stringify(anim) + (voixManquantes.length ? ' · voix absentes : ' + voixManquantes.join(' ') : ''));
for (let k = 1; k < 4; k++) { await p.click(`${SEL} [data-lpp="suiv"]`); await p.waitForTimeout(80); }
const etape4 = await p.evaluate(() => ({ pred: !document.getElementById('chlPrediction').hidden,
  choix: document.querySelectorAll('#chlPrediction [data-choix]').length,
  question: getComputedStyle(document.querySelector('#chlDessin [data-id="question"]')).display !== 'none' }));
await p.click('#chlPrediction [data-choix="veille"]');
await p.waitForTimeout(120);
const apresVeille = { compte: await cpt(), retour: await p.evaluate(() => { const r = document.getElementById('chlRetour'); return r.hidden ? '' : r.className + ' | ' + r.textContent; }) };
await p.click(`${SEL} [data-lpp="prec"]`); await p.waitForTimeout(80);
await p.click('#chlPrediction [data-choix="pleine"]'); await p.waitForTimeout(120);
const apresPleine = await p.evaluate(() => document.getElementById('chlRetour').className);
ok('42 · étape 4 : la prédiction propose trois réponses ; en choisir une mène à l\'étape 5, avec son retour (la veille : « sans passage » ; pleine puissance : juste)',
   etape4.pred && etape4.choix === 3 && etape4.question && apresVeille.compte === 'Étape 5 / 9'
   && /faux/.test(apresVeille.retour) && /sans/.test(apresVeille.retour) && /juste/.test(apresPleine),
   JSON.stringify({ etape4, apresVeille, apresPleine }).slice(0, 220));
/* « Regarder » depuis l'étape 3 : la voix de l'étape 3, puis celle de l'étape 4… et le déroulé attend la réponse. */
await p.click(`${SEL} [data-lpp="zero"]`); await p.waitForTimeout(80);
for (let k = 1; k < 3; k++) { await p.click(`${SEL} [data-lpp="suiv"]`); await p.waitForTimeout(80); }
await p.click(`${SEL} [data-lpp="regarder"]`);
let attendu = '';
for (let t = 0; t < 60 && !attendu; t++) {
  await p.waitForTimeout(500);
  const e = await p.evaluate(sel => ({ c: document.querySelector(sel + ' [data-lpp="compte"]').textContent.trim(),
    b: document.querySelector(sel + ' [data-lpp="regarder"]').textContent.trim(), f: document.activeElement && document.activeElement.getAttribute('data-choix') }), SEL);
  if (e.c === 'Étape 4 / 9' && /Regarder/.test(e.b) && e.f) attendu = JSON.stringify(e);
  if (e.c === 'Étape 5 / 9') { attendu = 'PASSÉ : ' + JSON.stringify(e); break; }
}
await p.waitForTimeout(1500);
const toujours = await cpt();
await p.click('#chlPrediction [data-choix="pleine"]'); await p.waitForTimeout(200);
const reprend = { compte: await cpt(), bouton: await p.$eval(`${SEL} [data-lpp="regarder"]`, e => e.textContent.trim()) };
await p.click(`${SEL} [data-lpp="regarder"]`);           // pause
ok('43 · « Regarder » s\'arrête à l\'étape 4 tant que l\'élève n\'a pas répondu, met le premier choix sous le doigt, puis reprend à l\'étape 5',
   attendu && !attendu.startsWith('PASSÉ') && toujours === 'Étape 4 / 9' && reprend.compte === 'Étape 5 / 9' && /Pause/.test(reprend.bouton),
   (attendu || 'jamais arrêté à l\'étape 4') + ' · ' + JSON.stringify(reprend));
for (let k = 5; k < 9; k++) { await p.click(`${SEL} [data-lpp="suiv"]`); await p.waitForTimeout(80); }
const fin = await p.evaluate(() => {
  const t = document.getElementById('chlTache'), a = document.getElementById('chlVersAct2');
  return { tache: !t.hidden, cible: a.getAttribute('href') };
});
await p.click('#chlFixeBouton'); await p.waitForTimeout(80);
fin.ouvert = await p.evaluate(() => document.getElementById('chlFixeCorps').getBoundingClientRect().height > 100);
await p.click('#chlFixeBouton'); await p.waitForTimeout(80);
await p.evaluate(() => window.dispatchEvent(new Event('beforeprint')));   // comme une vraie impression : la fiche papier marque la séance
await p.emulateMedia({ media: 'print' });
fin.imprime = await p.evaluate(() => ({ schema: document.getElementById('chlFixeCorps').getBoundingClientRect().height > 100,
  anim: getComputedStyle(document.getElementById('chaines-lampadaire-pas-a-pas')).display === 'none' }));
await p.emulateMedia({ media: 'screen' });
await p.evaluate(() => window.dispatchEvent(new Event('afterprint')));
ok('44 · étape 9 « À toi » : le bouton mène à l\'activité 2 ; le schéma fixe s\'ouvre à la demande ; à l\'impression, le schéma fixe, pas l\'animation',
   (await cpt()) === 'Étape 9 / 9' && fin.tache && fin.cible === '#act2' && fin.ouvert && fin.imprime.schema && fin.imprime.anim, JSON.stringify(fin));
/* ── Bonus, défi maison : le constructeur de chaîne d'énergie (04/11/2026) ─────────────────────────────────────────
   « Dessine sa chaîne d'énergie » demandait un geste que la page ne permettait pas : la réponse était une ligne de
   texte. Le défi a maintenant un constructeur : l'élève choisit chaque bloc (fonctions et leurres), écrit le composant,
   choisit la forme d'énergie de chaque flèche, écrit l'entrée et l'action finale ; la chaîne se dessine à mesure, par le
   moteur des chaînes de la séance 2 (règle n°310 : fonctions dans les blocs, composants dessous, énergies sur les
   flèches). « Vérifier » juge la forme, pas l'objet. La zone de texte, sa version étayée et le corrigé restent. */
{
const ctx2 = await b.newContext({ viewport: { width: 1280, height: 900 } });
const q = await ctx2.newPage();
const err2 = [];
q.on('pageerror', e => err2.push(e.message));
q.on('console', m => { if (m.type() === 'error') err2.push('console: ' + m.text()); });
await q.goto(pathToFileURL(PAGE).href, { waitUntil: 'load' }); await q.waitForTimeout(350); await _ouvrirVolets(q);
await q.click('.seance-tab[data-panel="s6"]'); await q.waitForTimeout(200);
const VENT = { bmObjet: 'mon ventilateur', bmNb: '4', bmE0: 'Énergie électrique', bmSource: 'la prise',
  bmF1: 'ALIMENTER', bmC1: 'La prise et le câble', bmE1: 'Énergie électrique', bmF2: 'DISTRIBUER', bmC2: 'Interrupteur et sélecteur',
  bmE2: 'Énergie électrique', bmF3: 'CONVERTIR', bmC3: 'Moteur électrique', bmE3: 'Énergie cinétique',
  bmF4: 'TRANSMETTRE', bmC4: "L'axe et l'hélice", bmE4: 'Énergie cinétique', bmAction: "Brasser l'air" };
const remplir2 = async R => { for (const [id, v] of Object.entries(R)) {
  if ((await q.$eval('#' + id, e => e.tagName)) === 'SELECT') await q.selectOption('#' + id, v); else await q.fill('#' + id, v); } await q.waitForTimeout(150); };
/* ce que le dessin montre : les blocs (fonction, composant, sous le bloc ?), les flèches et leur étiquette, l'action */
const chaine = () => q.evaluate(() => {
  const s = document.getElementById('bmDessin'), vb = s.viewBox.baseVal, k = s.getBoundingClientRect().width / vb.width;
  const blocs = [...s.querySelectorAll('.chx-bloc')].map(g => {
    const r = g.querySelector('.chx-cadre').getBBox(), t = [...g.querySelectorAll('text')];
    const f = t.filter(x => x.getAttribute('font-weight') === '700'), c = t.filter(x => x.getAttribute('font-weight') !== '700');
    return { f: f.map(x => x.textContent).join(' '), c: c.map(x => x.textContent).join(' '), x: r.x, dessous: c.every(x => +x.getAttribute('y') > r.y + r.height) };
  });
  const fleches = [...s.querySelectorAll('.chx-fleche')].map(g => [...g.querySelectorAll('text')].map(x => x.textContent).join(' '));
  const absent = [...s.querySelectorAll('.chx-absent')].map(g => ({ f: g.querySelector('text').textContent, tirets: g.querySelector('.chx-cadre').getAttribute('stroke-dasharray'),
    raison: [...g.querySelectorAll('text')].slice(1).map(x => x.textContent).join(' ') }));
  const action = [...s.querySelectorAll('.chx-texte text')].map(x => x.textContent).join(' ');
  const tailles = [...s.querySelectorAll('text')].map(x => parseFloat(getComputedStyle(x).fontSize) * k);
  const lignes = new Set(blocs.map(b => Math.round([...s.querySelectorAll('.chx-bloc .chx-cadre')][blocs.indexOf(b)].getBBox().y))).size;
  return { blocs, fleches, absent, action, min: Math.min(...tailles), dispo: s.getAttribute('data-dispo'), lignes, trous: s.querySelectorAll('.cb-trou').length,
           label: s.getAttribute('aria-label') };
});
const debut = await q.evaluate(() => {
  const opts = id => [...document.getElementById(id).options].map(o => o.value).filter(Boolean);
  const d = document.getElementById('bonus-maison'), champ = d.querySelector('textarea[id]');
  return { fonctions: opts('bmF1'), energies: opts('bmE1'), entree: opts('bmE0'), absent: opts('bmAbsent'),
           texte: champ && champ.id, etaye: !!(champ && champ.nextElementSibling && champ.nextElementSibling.matches('details.etayage')),
           corrige: !!d.querySelector('details.corrige-bonus'), exp: Object.keys(window.__exp || {}).length, valid: Object.keys(window.__valid || {}).length,
           consigne: /dessine <b>sa<\/b>/.test(d.innerHTML) };
});
const vide2 = await chaine();
const VOCAB = ['ALIMENTER', 'STOCKER', 'DISTRIBUER', 'CONVERTIR', 'TRANSMETTRE'];
ok('45 · défi maison : le constructeur — un menu par bloc (les cinq fonctions et des leurres), un menu par flèche (les formes d\'énergie et des leurres), l\'entrée, l\'action finale, la fonction absente ; la zone de texte, sa version étayée et le corrigé restent ; au départ, 3 blocs « FONCTION ? » dessinés, rien d\'enregistré',
   VOCAB.every(f => debut.fonctions.includes(f)) && debut.fonctions.length >= 9 && debut.energies.filter(e => /^Énergie /.test(e)).length >= 5
   && ['Eau', 'Information'].every(e => debut.energies.includes(e)) && debut.entree.includes('aucune') && debut.absent.includes('TRANSMETTRE')
   && debut.texte === 'bonusMaison' && debut.etaye && debut.corrige && debut.exp === 0 && debut.valid === 0 && !debut.consigne
   && vide2.blocs.length === 3 && vide2.blocs.every(b => b.f === 'FONCTION ?') && vide2.trous >= 8,
   JSON.stringify({ f: debut.fonctions.length, e: debut.energies.length, blocs: vide2.blocs.length, trous: vide2.trous }));

await remplir2({ bmObjet: 'mon ventilateur', bmF1: 'ALIMENTER' });
const pas1 = await chaine();
await remplir2(VENT);
const vent = await chaine();
ok('46 · la chaîne se dessine à mesure : un choix, et le bloc 1 dit ALIMENTER ; le ventilateur complet, 4 blocs sur une ligne de gauche à droite, chaque composant SOUS son bloc, l\'entrée et chaque flèche portent leur forme d\'énergie, l\'action finale après la sortie ; à 1 280 px, aucun texte sous 14 px',
   pas1.blocs[0].f === 'ALIMENTER' && pas1.blocs[1].f === 'FONCTION ?'
   && vent.dispo === 'large' && vent.blocs.map(b => b.f).join() === 'ALIMENTER,DISTRIBUER,CONVERTIR,TRANSMETTRE' && vent.lignes === 1
   && vent.blocs.every((b, k) => b.dessous && (!k || b.x > vent.blocs[k - 1].x)) && /Moteur électrique/.test(vent.blocs[2].c)
   && vent.fleches.length === 5 && /Énergie électrique \(la prise\)/.test(vent.fleches[0]) && vent.fleches.every(f => /^Énergie /.test(f))
   && vent.action === "Brasser l'air" && vent.trous === 0 && vent.min >= 14 && /TRANSMETTRE/.test(vent.label),
   JSON.stringify({ f: vent.blocs.map(b => b.f), fl: vent.fleches, min: vent.min.toFixed(1), lignes: vent.lignes }).slice(0, 240));

await q.click('#bmVerifier'); await q.waitForTimeout(80);
const ventOk = await q.evaluate(() => ({ c: document.getElementById('bmRetour').className, t: document.getElementById('bmRetour').textContent }));
/* le réveil du corrigé : pas d'entrée (des piles), STOCKER, et TRANSMETTRE absent ; puis le lampadaire à 5 blocs, sur deux lignes */
await remplir2({ bmObjet: 'mon réveil', bmNb: '3', bmE0: 'aucune', bmSource: '', bmF1: 'STOCKER', bmC1: 'Deux piles', bmE1: 'Énergie électrique',
  bmF2: 'DISTRIBUER', bmC2: 'Le circuit électronique', bmE2: 'Énergie électrique', bmF3: 'CONVERTIR', bmC3: 'Haut-parleur', bmE3: 'Énergie sonore',
  bmAction: 'Réveiller', bmAbsent: 'TRANSMETTRE', bmRaison: 'rien ne se déplace' });
const reveil = await chaine();
await q.click('#bmVerifier'); await q.waitForTimeout(80);
const reveilOk = await q.evaluate(() => document.getElementById('bmRetour').className);
await remplir2({ bmNb: '5', bmF4: 'DISTRIBUER', bmC4: 'Interrupteur commandé', bmE4: 'Énergie électrique', bmF5: 'CONVERTIR', bmC5: 'LED', bmE5: 'Énergie lumineuse' });
const cinq = await chaine();
ok('47 · le corrigé se construit : le ventilateur est jugé complet ; le réveil sans entrée (des piles), STOCKER avec « Énergie chimique stockée » sous la pile, TRANSMETTRE absent en pointillés, grisé, sa raison dessous ; à 5 blocs, la chaîne passe sur deux lignes',
   /ok/.test(ventOk.c) && /✔/.test(ventOk.t) && /ok/.test(reveilOk)
   && reveil.fleches.length === 3 && /Énergie chimique stockée/.test(reveil.blocs[0].c) && reveil.absent.length === 1 && reveil.absent[0].f === 'TRANSMETTRE'
   && !!reveil.absent[0].tirets && /Absente : rien ne se déplace/.test(reveil.absent[0].raison) && cinq.blocs.length === 5 && cinq.lignes === 2 && cinq.min >= 14,
   JSON.stringify({ ventOk: ventOk.t.slice(0, 30), reveil: reveil.absent, lignes: cinq.lignes }).slice(0, 220));

/* « Vérifier » : à vide, un retour par manque ; avec les pièges, le retour qui explique ; chacun mène à son champ */
await q.evaluate(() => localStorage.clear()); await q.reload({ waitUntil: 'load' }); await q.waitForTimeout(350); await _ouvrirVolets(q);
await q.click('.seance-tab[data-panel="s6"]'); await q.waitForTimeout(200);
await q.click('#bmVerifier'); await q.waitForTimeout(80);
const aVide = await q.evaluate(() => [...document.querySelectorAll('#bmRetour li a')].map(a => a.getAttribute('data-champ')));
await remplir2({ ...VENT, bmF3: 'MOTEUR', bmE2: 'Eau', bmC4: 'électrique', bmAction: 'le vent', bmE0: 'Information' });
await q.click('#bmVerifier'); await q.waitForTimeout(80);
const pieges = await q.evaluate(() => ({ items: [...document.querySelectorAll('#bmRetour li a')].map(a => ({ c: a.getAttribute('data-champ'), t: a.textContent })),
  marques: [...document.querySelectorAll('#bmChaine [aria-invalid="true"]')].map(e => e.id) }));
await q.click('#bmRetour a[data-champ="bmF3"]'); await q.waitForTimeout(40);
const focus2 = await q.evaluate(() => document.activeElement.id);
const p3 = (c, re) => pieges.items.some(i => i.c === c && re.test(i.t));
ok('48 · « Vérifier » ne juge pas l\'objet mais la forme : à vide, un retour par manque (objet, entrée, chaque fonction, chaque composant, chaque flèche, action) ; avec les pièges (MOTEUR dans un bloc, de l\'eau sur une flèche, « électrique » sous un bloc, une information en entrée, « le vent »), le retour qui explique ; chacun mène à son champ, marqué',
   ['bmObjet', 'bmE0', 'bmF1', 'bmF2', 'bmF3', 'bmC1', 'bmC2', 'bmC3', 'bmE1', 'bmE2', 'bmE3', 'bmAction'].every(c => aVide.includes(c))
   && p3('bmF3', /composant/) && p3('bmE2', /matière/) && p3('bmC4', /forme d'énergie/) && p3('bmE0', /chaîne d'information/) && p3('bmAction', /infinitif/)
   && pieges.items.length === 5 && focus2 === 'bmF3' && ['bmF3', 'bmE2', 'bmC4', 'bmE0', 'bmAction'].every(c => pieges.marques.includes(c)),
   JSON.stringify({ aVide: aVide.length, pieges: pieges.items.map(i => i.c) }));

await remplir2(VENT);
const avant = await chaine();
await q.waitForTimeout(800);                                    // la sauvegarde de la page part 600 ms après la dernière saisie
await q.reload({ waitUntil: 'load' }); await q.waitForTimeout(350); await _ouvrirVolets(q);
await q.click('.seance-tab[data-panel="s6"]'); await q.waitForTimeout(200);
const apres = await chaine();
ok('49 · sauvegarde : au rechargement, les choix reviennent et la chaîne se redessine à l\'identique',
   (await q.inputValue('#bmF4')) === 'TRANSMETTRE' && (await q.inputValue('#bmNb')) === '4' && (await q.inputValue('#bmC3')) === 'Moteur électrique'
   && JSON.stringify(apres.blocs) === JSON.stringify(avant.blocs) && JSON.stringify(apres.fleches) === JSON.stringify(avant.fleches) && apres.action === avant.action,
   apres.blocs.map(b => b.f + '/' + b.c).join(' · ').slice(0, 160));

/* Sur le papier : les réglages disparaissent, le cadre de la chaîne s'imprime, fond blanc, encre foncée ; la ligne de texte reste. */
await q.evaluate(() => window.dispatchEvent(new Event('beforeprint')));
await q.emulateMedia({ media: 'print' }); await q.waitForTimeout(150);
const papier = await q.evaluate(() => {
  const vis = e => !!e && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().height > 0, s = document.getElementById('bmDessin');
  return { reglages: vis(document.querySelector('.cb-reglages')), cadre: vis(document.getElementById('bmBoite')), bouton: vis(document.getElementById('bmVerifier')),
           fond: getComputedStyle(s.querySelector('.chx-papier')).fill, bloc: getComputedStyle(s.querySelector('.chx-bloc .chx-cadre')).fill,
           encre: [...s.querySelectorAll('text')].every(t => { const m = getComputedStyle(t).fill.match(/\d+/g); return m && (0.2126 * m[0] + 0.7152 * m[1] + 0.0722 * m[2]) < 140; }),
           texte: vis(document.getElementById('bonusMaison')), consigne: vis(document.querySelector('#bmChaine .pp-papier')) };
});
await q.emulateMedia({ media: 'screen' }); await q.evaluate(() => window.dispatchEvent(new Event('afterprint')));
ok('50 · à l\'impression : les menus disparaissent, le cadre de la chaîne s\'imprime (fond blanc, blocs blancs, textes foncés), avec sa consigne papier ; la ligne de texte reste',
   !papier.reglages && papier.cadre && !papier.bouton && papier.fond === 'rgb(255, 255, 255)' && papier.bloc === 'rgb(255, 255, 255)' && papier.encre && papier.texte && papier.consigne,
   JSON.stringify(papier));

/* À 390 px : la chaîne en ligne (n°376), son cadre défile de côté, la page non ; le dessin reste sous les yeux pendant qu'on
   remplit, et défile de côté jusqu'à la pièce touchée. */
await q.setViewportSize({ width: 390, height: 844 }); await q.waitForTimeout(300);
await q.focus('#bmC4'); await q.waitForTimeout(700);
const etroit2 = await q.evaluate(() => {
  const bo = document.getElementById('bmBoite'), s = document.getElementById('bmDessin'), k = s.getBoundingClientRect().width / s.viewBox.baseVal.width;
  const h = sel => [...document.querySelectorAll(sel)].filter(e => e.offsetParent).map(e => Math.round(e.getBoundingClientRect().height));
  const b4 = s.querySelector('[data-id="b4-L"] .chx-cadre').getBoundingClientRect(), rb = bo.getBoundingClientRect();
  return { dispo: s.getAttribute('data-dispo'), large: document.documentElement.scrollWidth > innerWidth + 1, colle: getComputedStyle(bo).position === 'sticky',
           vise: b4.left >= rb.left - 1 && b4.right <= rb.right + 1, defile: bo.scrollWidth > bo.clientWidth + 2 && bo.scrollLeft > 0,
           min: Math.min(...[...s.querySelectorAll('text')].map(t => parseFloat(getComputedStyle(t).fontSize) * k)),
           cibles: Math.min(...h('#bmChaine input'), ...h('#bmChaine select'), ...h('#bmVerifier')) };
});
ok('51 · à 390 px : la chaîne EN LIGNE (n°376), textes ≥ 12 px, son cadre défile de côté et la page non ; le dessin reste collé sous les yeux et défile jusqu\'au bloc qu\'on remplit ; cases et bouton de 44 px',
   etroit2.dispo === 'large' && !etroit2.large && etroit2.colle && etroit2.vise && etroit2.defile && etroit2.min >= 12 && etroit2.cibles >= 44, JSON.stringify(etroit2));
/* au clavier : chaque menu et chaque champ a son étiquette ; Tab suit l'ordre de la chaîne */
const clavier = await q.evaluate(() => [...document.querySelectorAll('#bmChaine .cb-reglages :is(input,select)')].filter(e => e.offsetParent)
  .map(e => ({ id: e.id, lab: !!document.querySelector(`label[for="${e.id}"]`) })));
await q.focus('#bmObjet');
const tabs = ['bmObjet'];
for (let k = 0; k < 6; k++) { await q.keyboard.press('Tab'); tabs.push(await q.evaluate(() => document.activeElement.id)); }
ok('52 · au clavier : chaque menu et chaque champ du constructeur a son étiquette, et Tab suit l\'ordre de la chaîne (objet, blocs, entrée, bloc 1…)',
   clavier.length >= 17 && clavier.every(c => c.lab) && tabs.join(' ') === 'bmObjet bmNb bmE0 bmSource bmF1 bmC1 bmE1', tabs.join(' '));
ok('53 · aucune erreur JS dans le constructeur', err2.length === 0, err2.slice(0, 2).join(' | '));
await ctx2.close();
}
ok('40 · aucune erreur JS jusqu\'à la fin', err.length === 0, err.slice(0, 2).join(' | '));

const n = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n} / ${T.length}`);
await b.close();
process.exit(n === T.length ? 0 : 1);
