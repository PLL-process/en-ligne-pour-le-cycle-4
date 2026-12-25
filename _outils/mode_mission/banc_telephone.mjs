// Banc « au téléphone » du mode mission (25/12/2026).
//   node _outils/mode_mission/banc_telephone.mjs [racine du dépôt]
// Décision de Pascal (25/12/2026, « publie cette barre réduite au téléphone ») : les barres prenaient jusqu'à 38 % de
// l'écran d'un téléphone. Quand l'élève descend, la tête de la mission remonte avec la page et s'arrête à sa dernière
// ligne, la ligne de progression. Ce que le banc refuse :
//   A · au début d'un écran, une tête incomplète, ou un titre recouvert ;
//   B · en descendant, plus que la ligne de progression sous la navigation, un bout de la ligne des boutons, une ligne de
//       progression recouverte, ou des barres au-delà du budget ;
//   C · un texte qui saute quand la tête se réduit ; une tête qui ne revient pas entière en remontant ;
//   D · au clavier (WCAG 2.4.11), un bouton de la tête caché quand il a le focus ; une tête qui reste ouverte ensuite ;
//   E · un trait touché du doigt qui laisse la tête ouverte ;
//   F · un lien direct dont le titre n'arrive pas sous la ligne de progression ;
//   G · le téléphone couché : barres au-delà du budget, bouton sous 44 px, réserve d'étiquettes loin de la barre basse ;
//   H · un ordinateur ou une tablette où quelque chose change ;
//   I · une page sans navigation où du texte défile au-dessus de la tête ; J · des traits de progression décalés ;
//   L · un vieux Safari où la mission ne s'ouvre pas.
// Il joue de vraies pages du dépôt, mode allumé comme chez l'élève. Il n'émule pas Safari, ni un vrai téléphone.
// Sortie : 0 tout passe · 1 un refus au moins · 2 EN PANNE (page absente, bloc absent, écran trop court — n°299).
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const RACINE = path.resolve(process.argv[2] || path.join(path.dirname(fileURLToPath(import.meta.url)), '../..'));
const T1 = 'theme-1-objets-systemes-usages-interactions/', T2 = 'theme-2-structure-fonctionnement-comportement/', T3 = 'theme-3-creation-conception-realisation-innovations/';
const C7 = T3 + 'C7-imaginer-concevoir-et-realiser-une-ou-des/', C4 = T2 + 'C4-decrire-et-caracteriser-lorganisation/';
const PAGES = {
  jardin: T3 + 'C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1/sequence_4e_C9_jardin-programme.html',      // navigation collée
  casquette: C7 + '3e/3e_C7.7/sequence_3e_C7.7_produire-le-boitier.html',
  domotique: T2 + 'C6-comprendre-et-modifier-un-programme-associe/4e/4e_C6.2/tp_algorigrammes_domotique.html',       // un TP à phases, navigation qui défile
  onshape: C7 + 'atelier-cao/tp_5e_de_onshape.html',                                                                 // 83 écrans : la barre longue
  lexique: C4 + '5e/5e_C4.1/lexique_5e_C4.1.html',                                                                   // aucune navigation
  coupes: C4 + '5e/5e_C4.1/atelier_coupes_composants.html',                                                          // une page qui espace ses listes
  lampadaire: C4 + '5e/5e_C4.1/sequence_5e_C4.1-C4.8_lampadaire_intelligent.html',                                   // des réserves d'étiquettes collées en bas
  chengdu: T1 + 'C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.1/Synthèses/synthese_eleve_5e_C1.1-C1.6.html',
};
for (const f of Object.values(PAGES)) {
  const c = path.join(RACINE, f);
  if (!fs.existsSync(c) || !fs.readFileSync(c, 'utf-8').includes('<!-- mode-mission v1 : début')) {
    console.log('⛔ EN PANNE : page absente ou sans le bloc du mode mission : ' + f); process.exit(2);
  }
}
const T = []; const ok = (nom, cond, detail = '') => T.push({ nom, ok: !!cond, detail });
const panne = m => { console.log('⛔ EN PANNE : ' + m); process.exit(2); };
const b = await chromium.launch(); const erreurs = [];
async function ouvrir(cle, w, h, ancre = '', avant = null) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 1000 });
  await ctx.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));      // un élève, pas un robot de test
  if (avant) await ctx.addInitScript(avant);
  const p = await ctx.newPage(); p.on('pageerror', e => erreurs.push(cle + ' : ' + e.message));
  await p.goto(pathToFileURL(path.join(RACINE, PAGES[cle])).href + ancre, { waitUntil: 'load' }); await p.waitForTimeout(700);
  if (!await p.evaluate(() => document.body.classList.contains('ms') && !!document.querySelector('#msRail .ms-pas.ici'))) panne(cle + ' : la mission ne s\'est pas ouverte');
  return { ctx, p };
}
// un écran assez long pour descendre d'au moins `min` px ; on avance par « Suivant » jusqu'à le trouver
async function ecranLong(p, min = 450) {
  for (let i = 0; i < 40; i++) {
    if (await p.evaluate(m => document.documentElement.scrollHeight - innerHeight - scrollY > m, min)) return true;
    if (await p.evaluate(() => { const s = document.getElementById('msSuiv'); if (!s || s.disabled || s.getAttribute('aria-disabled') === 'true') return true; s.click(); return false; })) return false;
    await p.waitForTimeout(80);
  }
  return false;
}
const lire = p => p.evaluate(() => {
  const r = e => { const q = e.getBoundingClientRect(); return [Math.round(q.top), Math.round(q.bottom)]; };
  const dessus = e => { const q = e.getBoundingClientRect(), x = q.left + q.width / 2, y = q.top + q.height / 2; if (y < 0 || y > innerHeight) return false; const z = document.elementFromPoint(x, y); return !!z && (z === e || e.contains(z) || z.contains(e) && !!z.closest('.ms-tete')); };
  const t = document.querySelector('.ms-tete'), n = document.getElementById('navharm'), pied = document.querySelector('.ms-pied');
  const sn = n ? getComputedStyle(n).position : '', nav = n && (sn === 'sticky' || sn === 'fixed') && n.getClientRects().length ? Math.max(0, r(n)[1]) : 0;
  const bout = [...t.querySelectorAll('.ms-quitter,.ms-gains,.ms-figer')].filter(e => e.getClientRects().length);
  const premier = t.querySelector('#msOu');
  return { nav, tete: r(t), titre: r(premier), titreVu: dessus(premier), rail: dessus(t.querySelector('.ms-pas.ici')), boutons: bout.map(e => r(e)[1]),
    part: Math.round((Math.max(nav, r(t)[1]) + innerHeight - r(pied)[0]) / innerHeight * 100), y: Math.round(scrollY), h: document.documentElement.scrollHeight };
});
const defile = async (p, dy) => { await p.evaluate(d => window.scrollBy({ top: d, behavior: 'instant' }), dy); await p.waitForTimeout(120); };

// ── A, B, C · debout, 390 × 760 (la fenêtre utile d'un téléphone de 390 × 844) : six genres de page
const BUDGET = { jardin: 24, casquette: 24, domotique: 20, onshape: 20, lexique: 18, chengdu: 24 };
for (const cle of Object.keys(BUDGET)) {
  const { ctx, p } = await ouvrir(cle, 390, 760);
  await p.evaluate(() => document.getElementById('msSuiv').click()); await p.waitForTimeout(250);
  if (!await ecranLong(p)) panne(cle + ' : aucun écran assez long pour descendre');
  let e = await lire(p);
  ok(`A · ${cle} : au début de l'écran, la tête est entière et son titre se lit`, e.tete[0] >= e.nav - 1 && e.titreVu && e.titre[0] >= e.nav, JSON.stringify(e));
  // un mot du texte, sa place dans la page avant et après la réduction
  const place = () => p.evaluate(() => { const x = [...document.querySelectorAll('body *')].filter(z => z.checkVisibility() && !z.closest('.ms-tete,.ms-pied,#navharm') && /^(P|LI|H2|H3|LEGEND|DD)$/.test(z.tagName) && (document.querySelector('.ms-tete').compareDocumentPosition(z) & 4)).pop(); return Math.round(x.getBoundingClientRect().top + scrollY); });
  const avant = await place(), hAvant = e.h;
  await defile(p, 420); e = await lire(p);
  if (e.y < 100) panne(cle + ' : la page n\'a pas défilé');
  ok(`B1 · ${cle} : en descendant, seule la ligne de progression reste, sous la navigation`, e.tete[1] - e.nav <= 62 && e.tete[1] - e.nav >= 20 && e.rail, JSON.stringify(e));
  ok(`B2 · ${cle} : aucun bout de la ligne des boutons ne dépasse`, e.boutons.every(y => y <= e.nav + 1), JSON.stringify(e.boutons) + ' nav ' + e.nav);
  ok(`B3 · ${cle} : les barres prennent au plus ${BUDGET[cle]} % de l'écran`, e.part <= BUDGET[cle], e.part + ' %');
  ok(`C1 · ${cle} : le texte ne saute pas quand la tête se réduit`, await place() === avant && e.h === hAvant, JSON.stringify([avant, await place(), hAvant, e.h]));
  await defile(p, -420); e = await lire(p);
  ok(`C2 · ${cle} : en remontant, la tête est de nouveau entière`, e.tete[0] >= e.nav - 1 && e.titreVu, JSON.stringify(e));
  await ctx.close();
}
// ── D · au clavier
{
  const { ctx, p } = await ouvrir('casquette', 390, 760);
  await p.evaluate(() => document.getElementById('msSuiv').click()); await p.waitForTimeout(250);
  if (!await ecranLong(p)) panne('casquette : aucun écran assez long');
  const depart = await p.evaluate(() => Math.round(scrollY));
  await p.keyboard.press('Tab'); await p.evaluate(y => window.scrollTo({ top: y + 420, behavior: 'instant' }), depart); await p.waitForTimeout(120);      // la touche Tab fait défiler vers son champ : on redescend
  await p.evaluate(() => document.querySelector('.ms-quitter').focus({ preventScroll: true })); await p.waitForTimeout(150);
  const f = await p.evaluate(() => { const e = document.querySelector('.ms-quitter'), q = e.getBoundingClientRect(), n = document.getElementById('navharm').getBoundingClientRect(); const pt = y => { const z = document.elementFromPoint(q.left + q.width / 2, y); return !!z && e.contains(z); }; return { actif: document.activeElement === e, visible: e.matches(':focus-visible'), haut: Math.round(q.top), nav: Math.round(n.bottom), dessus: pt(q.top + 3) && pt(q.bottom - 3) }; });
  ok('D1 · au clavier, « Page complète » a le focus : la tête s\'ouvre, le bouton est entier, sous la navigation', f.actif && f.visible && f.haut >= f.nav && f.dessus, JSON.stringify(f));
  await p.evaluate(() => document.getElementById('msSuiv').focus({ preventScroll: true })); await p.waitForTimeout(150);
  const e = await lire(p);
  ok('D2 · le focus parti, la tête redevient la ligne de progression', e.tete[1] - e.nav <= 62 && e.boutons.every(y => y <= e.nav + 1), JSON.stringify(e));
  await ctx.close();
}
// ── E · au doigt, un trait de la ligne de progression
{
  const { ctx, p } = await ouvrir('casquette', 390, 760);
  const avant = await p.evaluate(() => document.querySelector('#msRail .ms-pas.ici').dataset.k);
  await p.tap('#msRail .ms-pas[data-k="2"]'); await p.waitForTimeout(300);
  const ici = await p.evaluate(() => document.querySelector('#msRail .ms-pas.ici').dataset.k);
  const long = await p.evaluate(() => document.documentElement.scrollHeight - innerHeight - scrollY); if (long < 200) panne('casquette : l\'écran 3 est trop court');
  await defile(p, 420); const e = await lire(p);
  ok('E · un trait touché du doigt change d\'écran, et la tête se réduit quand on descend', avant !== '2' && ici === '2' && e.tete[1] - e.nav <= 62 && e.boutons.every(y => y <= e.nav + 1), JSON.stringify({ avant, ici, e }));
  await ctx.close();
}
// ── F · les liens directs
for (const [cle, id] of [['casquette', 'essai-casquette'], ['jardin', 'act5-memoire'], ['domotique', 'bonus-stores']]) {
  const { ctx, p } = await ouvrir(cle, 390, 760, '#' + id); await p.waitForTimeout(700);
  const e = await lire(p), c = await p.evaluate(i => { const x = document.getElementById(i); return { vu: x.checkVisibility(), haut: Math.round(x.getBoundingClientRect().top) }; }, id);
  ok(`F · ${cle}#${id} : le titre arrive juste sous la ligne de progression`, c.vu && c.haut >= Math.max(e.nav, e.tete[1]) - 1 && c.haut <= Math.max(e.nav, e.tete[1]) + 90, JSON.stringify({ c, e }));
  await ctx.close();
}
// ── G · le téléphone couché, 844 × 390
for (const [cle, budget] of [['casquette', 26], ['lexique', 26]]) {
  const { ctx, p } = await ouvrir(cle, 844, 390);
  await p.evaluate(() => document.getElementById('msSuiv').click()); await p.waitForTimeout(250);
  if (!await ecranLong(p, 250)) panne(cle + ' couché : aucun écran assez long');
  let e = await lire(p); const entier = e.tete[0] >= e.nav - 1 && e.titreVu;
  await defile(p, 240); e = await lire(p);
  const btn = await p.evaluate(() => Math.round(Math.min(...[...document.querySelectorAll('.ms-pied .ms-btn')].filter(x => x.getClientRects().length).map(x => x.getBoundingClientRect().height))));
  ok(`G1 · ${cle}, couché : entière au début, puis la seule ligne de progression ; barres à ${budget} % au plus`, entier && e.tete[1] - e.nav <= 62 && e.rail && e.boutons.every(y => y <= e.nav + 1) && e.part <= budget, JSON.stringify(e));
  ok(`G2 · ${cle}, couché : les boutons du bas gardent 44 px`, btn >= 44, btn + ' px');
  await ctx.close();
}
{
  const { ctx, p } = await ouvrir('lampadaire', 844, 390); let jeu = null;
  for (const o of await p.evaluate(() => [...document.querySelectorAll('.seance-tab[data-panel]')].map(x => x.dataset.panel))) {
    if (jeu !== null) break;
    await p.evaluate(o => document.querySelector(`.seance-tab[data-panel="${o}"]`).click(), o); await p.waitForTimeout(200);
    const n = await p.evaluate(() => document.querySelectorAll('#msRail .ms-pas').length);
    for (let k = 0; k < n && jeu === null; k++) {
      jeu = await p.evaluate(k => {
        const x = document.querySelector(`#msRail .ms-pas[data-k="${k}"]`); if (x.tagName === 'BUTTON') x.click(); else document.getElementById('msSuiv').click();
        const r = [...document.querySelectorAll('.ms-reserve,.sac-reserve,.cac-reserve')].find(z => z.checkVisibility() && getComputedStyle(z).position === 'sticky'); if (!r) return null;
        window.scrollTo({ top: r.parentElement.getBoundingClientRect().top + scrollY - 60, behavior: 'instant' });      // le haut de son bloc sous les barres : la réserve se colle en bas
        const q = r.getBoundingClientRect(), pied = document.querySelector('.ms-pied').getBoundingClientRect(); return Math.abs(innerHeight - q.bottom - parseFloat(getComputedStyle(r).bottom)) < 2 ? Math.round(pied.top - q.bottom) : null;
      }, k);
    }
  }
  if (jeu === null) panne('lampadaire couché : aucune réserve d\'étiquettes collée en bas');
  ok('G3 · couché : la réserve d\'étiquettes est posée juste au-dessus de la barre basse', jeu >= 0 && jeu <= 14, jeu + ' px');
  await ctx.close();
}
// ── H · tablette couchée et ordinateur : rien ne change
for (const [w, h] of [[1180, 820], [1366, 768]]) {
  const { ctx, p } = await ouvrir('casquette', w, h);
  await p.evaluate(() => document.getElementById('msSuiv').click()); await p.waitForTimeout(250);
  if (!await ecranLong(p, 300)) panne('casquette ' + w + ' : aucun écran assez long');
  await defile(p, 280); const e = await lire(p);
  ok(`H · ${w} × ${h} : la tête reste entière sous la navigation`, Math.abs(e.tete[0] - e.nav) <= 4 && e.titreVu && e.rail && e.boutons.every(y => y > e.nav + 20), JSON.stringify(e));
  await ctx.close();
}
// ── I · sans navigation : rien ne défile au-dessus de la tête
for (const [w, h] of [[390, 760], [1280, 800]]) {
  const { ctx, p } = await ouvrir('lexique', w, h);
  await p.evaluate(() => document.getElementById('msSuiv').click()); await p.waitForTimeout(250);
  const debut = (await lire(p)).tete[0]; if (!await ecranLong(p, 250)) panne('lexique ' + w + ' : aucun écran assez long');
  await defile(p, 300); const e = await lire(p);
  ok(`I · lexique, ${w} px : la tête commence et reste en haut de l'écran`, debut >= 0 && debut <= 60 && e.tete[0] <= 0 && e.rail, JSON.stringify({ debut, e }));
  await ctx.close();
}
// ── J · les traits de la progression sur une seule ligne, même dans une page qui espace ses listes
{
  const { ctx, p } = await ouvrir('coupes', 390, 760);
  const m = await p.evaluate(() => [...new Set([...document.querySelectorAll('#msRail .ms-pas')].map(x => { const q = x.getBoundingClientRect(); return Math.round((q.top + q.bottom) / 2); }))]);
  ok('J · les traits de la progression sont alignés', m.length === 1, JSON.stringify(m));
  await ctx.close();
}
// ── L · un vieux Safari (avant 15.4) : « :focus-visible » inconnu, pas de ResizeObserver
{
  const { ctx, p } = await ouvrir('casquette', 390, 760, '', () => {
    const q = Element.prototype.querySelector; window.ResizeObserver = undefined;
    Element.prototype.querySelector = function (s) { if (/:focus-visible/.test(s)) throw new DOMException('sélecteur inconnu', 'SyntaxError'); return q.call(this, s); };
  });
  await p.evaluate(() => document.getElementById('msSuiv').click()); await p.waitForTimeout(250);
  if (!await ecranLong(p)) panne('casquette, vieux Safari : aucun écran assez long');
  await defile(p, 420); const e = await lire(p);
  ok('L · un navigateur qui ne connaît pas « :focus-visible » : la mission s\'ouvre, la tête se réduit', e.tete[1] - e.nav <= 62 && e.rail, JSON.stringify(e));
  await ctx.close();
}
ok('K · aucune erreur JavaScript', erreurs.length === 0, erreurs.slice(0, 3).join(' | '));
await b.close();
for (const t of T) console.log((t.ok ? '  ✔ ' : '  ✘ ') + t.nom + (t.ok || !t.detail ? '' : '\n      → ' + t.detail));
const rates = T.filter(t => !t.ok).length;
console.log(`══ banc du téléphone : ${T.length - rates} / ${T.length} ══`);
process.exit(rates ? 1 : 0);
