/* tests_4e_C6.1-C6.3.mjs — « Ajuster le programme du jardin », rejouable.
 *
 * LE CONSTAT QUI A DONNÉ CE FICHIER
 * ---------------------------------
 * Le rapport de ce lot citait `tests_lot11.js`, jamais commité. Il l'avoue
 * depuis le 31/08/2026 ; il lui manquait la suite. C'est le lot en tête de la
 * file publiée par `_outils/controle_rapports_tests.py` (règles n°259, n°266).
 *
 * Les vingt-trois lignes du tableau sont ici rejouées : le **banc de scénarios**
 * est conduit scénario par scénario — y compris dans le désordre, que la page
 * accepte volontairement —, les quatre activités et l'algorigramme sont remplis,
 * la page est rechargée, puis le QCM ouvert et joué.
 *
 * Les réponses ne sont pas recopiées ici : elles sont extraites des fonctions
 * `CHECKS` de la page, selon les **deux conventions** que ce lot emploie —
 * l'objet `att = {id: "valeur"}` et la liste de paires `[["id","valeur"], …]`.
 *
 * Usage, depuis ce dossier :
 *   node tests_4e_C6.1-C6.3.mjs
 * Playwright/Chromium requis. Sortie 0 si tout passe.
 */
import { chromium } from 'playwright';
import path from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';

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
const SEQ = path.join(ICI, 'sequence_4e_C6.1-C6.3_ajuster_programme_jardin.html');
const QCM = path.join(ICI, 'qcm_4e_C6.1-C6.3_ajuster_programme_jardin.html');

const T = []; const ok = (n, c, d = '') => T.push({ n, ok: !!c, d });
const b = await chromium.launch();

/* ════════════════ SÉQUENCE (15 contrôles) ════════════════ */
{
const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
const p = _groupesRadio(await ctx.newPage());
const err = [], fail = [], dlg = [];
p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });
p.on('requestfailed', r => { if (!/fonts\.g/.test(r.url())) fail.push(r.url()); });
p.on('dialog', async d => { dlg.push(d.message()); await d.dismiss(); });

await p.goto(pathToFileURL(SEQ).href, { waitUntil: 'load' });
// Révision du 11/11/2026 : le Bonus et les volets repliés ; le banc les ouvre.
await p.evaluate(() => document.querySelectorAll('details.bonus-replie, details.erreurs-repliees').forEach(d => { d.open = true; }));
await p.waitForTimeout(320);

const texte = (await p.textContent('body')).replace(/\s+/g, ' ');
ok('1 · chargement, titre « Ajuster le programme du jardin » et sous-titre en tête',
   /Ajuster le programme du jardin/i.test(await p.title())
   || /Ajuster le programme du jardin/i.test(texte));
ok('2 · les badges des deux codes 4e_C6.1 / 4e_C6.3 sont là',
   texte.includes('4e_C6.1') && texte.includes('4e_C6.3'));

await p.click('.seance-tab[data-panel="s2"]'); await p.waitForTimeout(120);
ok('3 · onglets de séance : la bascule vers S2 fonctionne',
   await p.$eval('#s2', e => e.classList.contains('active')));
await p.click('.seance-tab[data-panel="s1"]'); await p.waitForTimeout(120);

ok('3 bis · aucun verrou ouvert au chargement (règle n°226)',
   Object.keys(await p.evaluate(() => window.__exp || {}))
     .filter(k => k !== 'mode_essentiel').length === 0,
   JSON.stringify(await p.evaluate(() => window.__exp)));

/* ── les réponses attendues, LUES dans la page ───────────────────────────── */
const ATT = await p.evaluate(() => {
  const out = {};
  for (const n of Object.keys(CHECKS)) {
    const src = CHECKS[n].toString();
    const plan = {};
    const objet = src.match(/att\s*=\s*(\{[\s\S]*?\})\s*;/);
    if (objet) Object.assign(plan, eval('(' + objet[1] + ')'));
    // seconde convention de ce lot : une liste de paires [["id","valeur"], …]
    const paires = src.match(/\[\s*(\[\s*"[\w.]+"\s*,\s*"[^"]*"\s*\]\s*,?\s*)+\]/);
    if (paires) for (const [id, v] of eval(paires[0])) plan[id] = v;
    out[n] = plan;
  }
  return out;
});
const champs = Object.values(ATT).reduce((s, o) => s + Object.keys(o).length, 0);
ok(`3 ter · ${champs} champs extraits de la page (aucune réponse recopiée ici)`,
   Object.keys(ATT).length === 5 && champs >= 25, String(champs));

/* On ne devine pas dans quel onglet vit un champ : on ouvre les onglets jusqu'à
   ce qu'il soit visible. Deviner la répartition, c'est se tromper le jour où
   elle change — et Playwright refuse d'écrire dans ce qui est masqué. */
const ONGLETS = await p.$$eval('.seance-tab', l => l.map(e => e.dataset.panel));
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
  for (const [id, v] of Object.entries(ATT[n])) {
    if (!(await ouvrirPour(id))) continue;
    const el = await p.$('#' + id); if (!el) continue;
    if ((await el.evaluate(e => e.tagName)) === 'SELECT') await p.selectOption('#' + id, v);
    else await p.fill('#' + id, v);
  }
}
const valider = async n => {
  await ouvrirPour(Object.keys(ATT[n])[0]);
  await p.click(`[data-check="${n}"]`); await p.waitForTimeout(90);
};
const retour = n => p.textContent('#fb' + n);

await remplir(1); await valider(1);
ok('4 · activité 1 validée 5/5 (anomalies et causes logicielles)',
   /5 \/ 5/.test(await retour(1)), (await retour(1)).slice(0, 65));
await remplir(2); await valider(2);
ok('5 · activité 2 validée 5/5 (algorithme corrigé : hystérésis + plage horaire)',
   /5 \/ 5/.test(await retour(2)), (await retour(2)).slice(0, 65));

/* ── le verrou du banc de scénarios ──────────────────────────────────────── */
await remplir(3); await valider(3);
ok('6 · activité 3 REFUSÉE tant que les scénarios ne sont pas joués (verrou actif)',
   /Joue les 4 scénarios du modèle/.test(await retour(3)) && !(await p.evaluate(() => !!window.__valid[3])), (await retour(3)).slice(0, 90));

/* ── le banc, joué DANS LE DÉSORDRE : la page l'accepte volontairement ───── */
const clique = async n => { await p.click(`.scenbtn[data-scen="${n}"]`); await p.waitForTimeout(45); };
await clique(2);
ok('7 · banc de test : l\'ordre est LIBRE — le scénario 2 joué en premier compte 1 / 4',
   (await p.textContent('#scenEtat')).includes('1 / 4'), await p.textContent('#scenEtat'));
for (const n of [4, 1, 3]) await clique(n);
ok('8 · les quatre scénarios joués → programme validé en simulation et verrou __exp.scen',
   (await p.textContent('#scenEtat')).includes('4 / 4')
   && await p.evaluate(() => !!window.__exp.scen), await p.textContent('#scenEtat'));

await valider(3);
ok('9 · activité 3 validée 6/6 (verdicts, sauvegarde, non-régression) une fois le banc joué',
   /6 \/ 6/.test(await retour(3)) && !/Joue les 4 scénarios/.test(await retour(3)),
   (await retour(3)).slice(0, 65));

await remplir(4); await valider(4);
ok('10 · activité 4 validée 4/4 (transfert au lampadaire)',
   /4 \/ 4/.test(await retour(4)), (await retour(4)).slice(0, 65));

/* 22/12/2026 : la remise en ordre des six blocs est repliée et facultative ; elle ne bloque pas la progression */
ok('10 ter · l\'ordre des blocs est facultatif : 4 / 4 avant même de l\'avoir fait, et le bloc est replié au départ',
   (await p.textContent('#progTxt')).includes('4 / 4') && /<details class="bonus-replie algo-facultatif"><summary>➕ Facultatif/.test(fs.readFileSync(SEQ, 'utf8')));
await remplir(5); await valider(5);
ok('10 bis · l\'algorigramme se remet dans l\'ordre (6/6)',
   /6 \/ 6/.test(await retour(5)), (await retour(5)).slice(0, 65));

ok('11 · barre de progression : 4 / 4 activités validées',
   (await p.textContent('#progTxt')).includes('4 / 4'), await p.textContent('#progTxt'));
const coches = await p.$$eval('[id^="done-s"]', l => l.map(e => e.textContent.trim()));
ok('11 bis · les deux onglets de séance portent leur coche',
   coches.length > 0 && coches.every(c => c === '✔'), coches.join('|'));

/* ── persistance ─────────────────────────────────────────────────────────── */
/* billet de sortie (règle d'or n°330, 28/11/2026) : seul, sans aide, sur un objet neuf */
{
  const _avant = await p.evaluate(() => (document.querySelector('.seance-panel.active') || {}).id);
  await p.click('.seance-tab[data-panel="s2"]'); await p.waitForTimeout(100);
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
  ok('billet de sortie · il existe, visible à sa séance, juste avant le Bonus', !!bs && bs.visible && bs.panneau === 's2' && bs.avantBonus, JSON.stringify(bs));
  ok('billet de sortie · deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton',
     !!bs && bs.zones === 2 && bs.etayages === 2 && bs.criteres === 2 && bs.contre >= 2 && bs.boutons === 0, JSON.stringify(bs));
  await p.fill('#bs_4e_C6_1_1', 'ma réponse au billet');
  await p.waitForTimeout(800);
  if (_avant) { await p.click(`.seance-tab[data-panel="${_avant}"]`); await p.waitForTimeout(80); }
}
await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(320);
ok('billet de sortie · la réponse écrite survit au rechargement', (await p.inputValue('#bs_4e_C6_1_1')) === 'ma réponse au billet');
const premier = Object.keys(ATT[1])[0];
ok('12 · rechargement : réponses, validations ET verrou du banc restaurés',
   (await p.inputValue('#' + premier)) === ATT[1][premier]
   && (await p.textContent('#progTxt')).includes('4 / 4')
   && await p.evaluate(() => !!window.__exp.scen),
   await p.textContent('#progTxt'));

const boutonsQcm = await p.$$eval('a[href*="qcm"]', a => a.filter(x => /btn/.test(x.className)).length);
ok('13 · blocs « Prêt·e » et « Bonus », un seul bouton vers le QCM',
   boutonsQcm === 1 && /Prêt/i.test(texte) && /Bonus|🎁/i.test(texte), String(boutonsQcm));

const liens = await p.$$eval('a[href]', a => a.map(x => x.getAttribute('href')));
const casses = liens.filter(h => h && !/^(https?:|mailto:|#|javascript:)/.test(h))
  .map(h => decodeURIComponent(h.split('#')[0]))
  .filter(h => h && !fs.existsSync(path.join(ICI, h)));
ok(`14 · les ${liens.length} liens internes (dont LOT 10, 4e_C6.2 et 4e_C4.1) existent`,
   casses.length === 0, casses.slice(0, 3).join(' · '));

const svg = await p.$$eval('img[src$=".svg"], object[data$=".svg"]',
  l => l.map(e => e.getAttribute('src') || e.getAttribute('data')));
const svgAbsents = svg.filter(s => !fs.existsSync(path.join(ICI, s)));
ok(`15 · les ${svg.length} SVG référencés existent sur le disque`,
   svgAbsents.length === 0, svgAbsents.join(' · '));

ok('15 bis · aucune boîte modale, aucune requête échouée, aucune erreur JS',
   dlg.length === 0 && fail.length === 0 && err.length === 0,
   (err[0] || fail[0] || dlg[0] || '').slice(0, 80));
await ctx.close();
}

/* ════════════════ QCM (8 contrôles) ════════════════ */
{
const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
const p = _groupesRadio(await ctx.newPage());
const err = []; p.on('pageerror', e => err.push(e.message));
p.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text()); });

await p.goto(pathToFileURL(QCM).href, { waitUntil: 'load' });
await p.waitForTimeout(280);

const Q = await p.evaluate(() => QUESTIONS.map(q => ({
  c: q.c, n: q.n, o: q.o, r: q.r, d: q.d, expl: q.expl, ex: q.ex, err: q.err, ret: q.ret,
  img: q.img ? q.img.src : null })));
const badge = await p.$eval('.badge.theme', e => e.textContent);

ok('16 · chargement, titre « Ajuster le programme du jardin », taille annoncée exacte',
   /Ajuster le programme/i.test(await p.title()) && badge.includes(String(Q.length)),
   badge.trim());

const parCode = {};
Q.forEach(q => { parCode[q.c] = (parCode[q.c] || 0) + 1; });
ok('17 · 30 questions exactement, 15 par code',
   Q.length === 30 && parCode['C6.1'] === 15 && parCode['C6.3'] === 15,
   JSON.stringify(parCode));

const rep = [0, 0, 0, 0]; Q.forEach(q => rep[q.r]++);
ok(`18 · bonnes réponses A/B/C/D = ${rep.join('/')} (écart max 1) et d[r] vide partout`,
   Math.max(...rep) - Math.min(...rep) <= 1 && Q.every(q => q.d[q.r] === ''), rep.join('/'));

const illustrees = Q.filter(q => q.img);
const imgAbsentes = illustrees.filter(q => !fs.existsSync(path.join(ICI, q.img)));
ok(`19 · ${illustrees.length} questions illustrées, fichiers présents sur le disque`,
   illustrees.length > 0 && imgAbsentes.length === 0, imgAbsentes.map(q => q.img).join(' · '));

const incomplets = Q.filter(q => !(q.o.length === 4 && q.d.length === 4 && q.expl && q.ex
                                   && q.err && q.ret));
ok('20 · chaque question : 4 options, explication, exemple, erreur, « à retenir », 4 réfutations',
   incomplets.length === 0, incomplets.map(q => q.n).slice(0, 3).join(' · '));

const options = await p.$$('#qOptions .option');
const r0 = await p.evaluate(() => QUESTIONS[Number(document.getElementById('qNum').textContent) - 1].r);
await options[r0].click();
await p.click('#btnValider');
await p.waitForTimeout(120);
ok('21 · une partie démarre et une réponse se joue vraiment (correction affichée)',
   (await p.$eval('#corrBloc', e => e.textContent.trim().length)) > 20);

const cles = await p.evaluate(() => Object.keys(window.localStorage));
ok('22 · la clé localStorage du QCM est écrite',
   cles.some(k => k.includes('qcm_4e_C6.1-C6.3_ajuster_programme_jardin')), cles.join(' · '));

const retourSeq = await p.$$eval('a[href]', a => a.map(x => x.getAttribute('href'))
  .filter(h => h && /sequence.*\.html$/.test(h)));
ok('23 · le lien de retour vers la séquence existe et pointe sur un fichier réel',
   retourSeq.length > 0 && retourSeq.every(h => fs.existsSync(path.join(ICI, decodeURIComponent(h)))),
   retourSeq[0] || '');

ok('23 bis · aucune erreur JS sur le QCM', err.length === 0, err.slice(0, 2).join(' | '));
await ctx.close();
}

/* ── les QCM : au moins six questions sur document (n°345, 28/11/2026) ── */
{
  const _fs = await import('node:fs'), _cp = await import('node:child_process');
  for (const f of ['qcm_4e_C6.1-C6.3_ajuster_programme_jardin.html']) {
    const src = _fs.readFileSync(path.join(ICI, f), 'utf8');
    const Q = eval(src.match(/const QUESTIONS\s*=\s*(\[[\s\S]*?\n\]);/)[1]);
    const avec = Q.filter(q => q.img), docs = avec.filter(q => /\/doc_/.test(q.img.src));
    ok(`QCM · ${f} : au moins six questions sur document, chaque image présente`,
       avec.length >= 6 && avec.every(q => _fs.existsSync(path.join(ICI, q.img.src))), String(avec.length));
    ok(`QCM · ${f} : chaque document « doc_ » est décrit en entier`, docs.length >= 3 && docs.every(q => (q.img.alt || '').length > 120));
  }
  let aJour = true;
  try { _cp.execSync('python3 documents_qcm.py --verifier', { cwd: ICI, stdio: 'pipe' }); } catch { aJour = false; }
  ok('QCM · documents_qcm_4e_C6.1.json est à jour du lot', aJour);
}

await b.close();
/* le bilan se fait APRÈS les contrôles du QCM : avant le 22/12/2026, ils n'étaient ni comptés ni montrés, et la suite sortait en 1 */
const n = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n} / ${T.length}`);
process.exit(n === T.length ? 0 : 1);
