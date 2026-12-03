#!/usr/bin/env node
/**
 * Banc de l'épinglé du contexte (`_outils/epingle_contexte/`, règle d'or n°375, 28/11/2026). Des pages fabriquées,
 * le bloc posé par `poser.py`, jouées dans Chromium :
 *   serie     un titre, une consigne, une figure, quatre questions hautes → un épinglé, copie inerte aux ids suffixés,
 *             montré (la série dépasse la fenêtre), collé sous la barre du site quand la dernière question est en bas ;
 *   courte    deux petites questions sous leur consigne → l'épinglé existe mais reste caché ;
 *   parties   « a) » avec sa consigne, « b) » sans rien à lire → deux épinglés ; celui de b) reprend le document du bloc ;
 *   etiquette une étiquette posée avant son champ → l'épinglé passe avant l'étiquette, jamais entre elle et son champ ;
 *   options   les propositions d'une question (boutons d'un même nom) ne font pas une série : pas d'épinglé entre elles ;
 *   exclus    billet d'entrée, tableau à remplir, identification (nom, classe), constructeur de chaîne → aucun épinglé ;
 *   tardive   des questions écrites par script 300 ms après le chargement → leur épinglé arrive quand même ;
 *   mission et impression → aucun épinglé visible ; zéro erreur JavaScript.
 * Et `poser.py` : posé deux fois = identique ; --verifier sort à 1 sur une page en retard, à 0 à jour ; --retirer ;
 * une page sans </head> le reçoit avant <body> ; une page absente : sortie 2 (n°299).
 *   node _outils/epingle_contexte/banc_epingle.mjs     # 0 tout passe · 1 un point échoue · 2 en panne
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const POSER = path.join(ICI, 'poser.py');
let chromium;
try { ({ chromium } = await import('playwright')); } catch { console.log('⛔ EN PANNE : Playwright introuvable (n°299)'); process.exit(2); }

const D = fs.mkdtempSync(path.join(os.tmpdir(), 'epingle-'));
const nav = '<nav id="navharm" style="position:sticky;top:0;height:48px;background:#123">⌂ Accueil</nav>';
const page = (corps, avecHead = true) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>t</title><style>body{font:16px sans-serif;margin:0 16px}fieldset{min-height:220px}</style>${avecHead ? '</head>' : ''}<body>${nav}<main><h1>Essai</h1>${corps}</main></body></html>`;
// les propositions dans un bloc `.options` : des boutons d'un même nom, qui ne forment pas une série à eux seuls
const fs1 = (n, h = 220) => `<fieldset style="min-height:${h}px"><legend>Question ${n} ?</legend><div class="options"><label><input type="radio" name="q${n}" value="a"> oui</label><label><input type="radio" name="q${n}" value="b"> non</label><label><input type="radio" name="q${n}" value="c"> peut-être</label></div></fieldset>`;
const FIG = '<figure id="fig1"><svg viewBox="0 0 10 10" width="200" height="100" aria-labelledby="fig1-t"><title id="fig1-t">Schéma</title><defs><marker id="m1"/></defs><path marker-end="url(#m1)" d="M0 0L9 9"/></svg><figcaption>Le schéma</figcaption></figure>';
const PAGES = {
  serie: page(`<section class="card"><h2>Activité 1</h2><div class="exo"><p class="consigne-p">La consigne de l'activité.</p>${FIG}${fs1(1)}${fs1(2)}${fs1(3)}${fs1(4)}</div></section>`),
  courte: page(`<section class="card"><h2>Activité 2</h2><div class="exo"><p>Une consigne courte.</p>${fs1(5, 40)}${fs1(6, 40)}</div></section>`),
  parties: page(`<section class="card"><h2>Activité 3</h2>${FIG}<div class="exo"><h4>a) La lecture</h4><p>Lis la ligne 3.</p>${fs1(7)}${fs1(8)}${fs1(9)}<h4>b) Les symboles</h4>${fs1(10)}${fs1(11)}${fs1(12)}</div></section>`),
  etiquette: page(`<section class="card"><h2>Activité 4</h2><div class="exo"><p>Le cas.</p>${fs1(13)}${fs1(14)}<h4>c) Écris</h4><label for="t1">Ta phrase</label><textarea id="t1"></textarea>${fs1(15)}</div></section>`),
  exclus: page(`<section class="card" id="billet"><h2>Billet</h2><p>Avant de commencer.</p>${fs1(16)}${fs1(17)}</section>
    <section class="card"><h2>Tableau</h2><p>Remplis.</p><table><tr><th>Essai</th><th>Verdict</th></tr><tr><td>1</td><td>${fs1(18)}</td></tr><tr><td>2</td><td>${fs1(19)}</td></tr></table></section>
    <div class="identite"><p>Qui es-tu ?</p><label>Nom <input type="text" name="nom"></label><label>Classe <input type="text" name="classe"></label></div>
    <div class="cb"><p>Construis ta chaîne.</p><div class="cb-tetes"><label>Objet <select name="obj"><option>a</option></select></label><label>Blocs <select name="nb"><option>2</option></select></label></div></div>`),
  tardive: page(`<section class="card"><h2>Activité 5</h2><div class="exo" id="tard"><p>Le cas écrit avant.</p></div></section>
    <script>setTimeout(function(){ var e = document.getElementById("tard"); for (var i = 20; i < 24; i++) e.insertAdjacentHTML("beforeend", '<fieldset style="min-height:220px"><legend>Q' + i + ' ?</legend><label><input type="radio" name="t' + i + '"> a</label></fieldset>'); }, 300);</script>`),
  sanshead: page(`<section class="card"><h2>A</h2><div class="exo"><p>x</p>${fs1(30)}${fs1(31)}</div></section>`, false),
  // des menus posés SUR un dessin, en position absolue (la bête à cornes de 5e_C2.1, 03/12/2026) ; au téléphone, ils
  // passent sous le dessin
  dessin: page(`<style>.dess{position:relative;display:grid;grid-template-columns:400px 1fr}.dess .ctl{position:absolute;width:120px}
    @media (max-width:600px){.dess{display:block}.dess .ctl{position:static;min-height:200px}}</style>
    <section class="card"><h2>Activité 6</h2><p>Place les mots dans la bête à cornes.</p><div class="dess">
    <svg viewBox="0 0 400 700" width="400" height="700"><ellipse cx="100" cy="100" rx="80" ry="40"/></svg>
    <div class="ctl" style="left:40px;top:80px"><label>Case 1 <select name="d1"><option>a</option></select></label></div>
    <div class="ctl" style="left:240px;top:80px"><label>Case 2 <select name="d2"><option>a</option></select></label></div>
    <div class="ctl" style="left:140px;top:300px"><label>Case 3 <select name="d3"><option>a</option></select></label></div>
    <div class="ctl" style="left:140px;top:600px"><label>Case 4 <select name="d4"><option>a</option></select></label></div></div></section>`),
};
for (const [k, v] of Object.entries(PAGES)) fs.writeFileSync(path.join(D, `${k}.html`), v);
const fichier = (k) => path.join(D, `${k}.html`);
const poser = (...a) => spawnSync('python3', [POSER, ...a], { encoding: 'utf8' });

let ok = 0, ko = 0;
const verifier = (nom, cond, detail = '') => { if (cond) { ok++; console.log(`✅ ${nom}`); } else { ko++; console.log(`❌ ${nom}${detail ? ' — ' + String(detail).slice(0, 300) : ''}`); } };

// ── poser.py ──
const v0 = poser('--verifier', fichier('serie'));
verifier('--verifier sur une page sans bloc : sortie 1', v0.status === 1, v0.stdout);
const p1 = poser(...Object.keys(PAGES).map(fichier));
verifier('poser : toutes les pages reçoivent le bloc, sortie 0', p1.status === 0 && Object.keys(PAGES).every((k) => fs.readFileSync(fichier(k), 'utf8').includes('epingle-contexte v1 : début')), p1.stdout);
const avant = fs.readFileSync(fichier('serie'), 'utf8'); poser(fichier('serie'));
verifier('poser deux fois : la page ne change pas', fs.readFileSync(fichier('serie'), 'utf8') === avant);
verifier('--verifier sur une page à jour : sortie 0', poser('--verifier', fichier('serie')).status === 0);
const sh = fs.readFileSync(fichier('sanshead'), 'utf8');
verifier('une page sans </head> reçoit le bloc juste avant <body>', /epingle-contexte : fin -->\s*<body/.test(sh));
verifier('une page absente : EN PANNE, sortie 2 (n°299)', poser(path.join(D, 'nexiste.html')).status === 2);

// ── dans le navigateur ──
const b = await chromium.launch();
async function jouer(k, w = 390, h = 664, attente = 600) {
  const ctx = await b.newContext({ viewport: { width: w, height: h } });
  const p = await ctx.newPage(); const err = []; p.on('pageerror', (e) => err.push(String(e)));
  await p.goto(pathToFileURL(fichier(k)).href); await p.waitForTimeout(attente);
  return { ctx, p, err };
}
// ouvre chaque épinglé (la copie se fabrique à la première ouverture), puis lit ce qu'il montre
const etat = async (p) => { await p.evaluate(() => document.querySelectorAll('details.epingle').forEach((d) => { d.dataset.cache = d.hidden ? '1' : ''; d.open = true; }));
  await p.waitForTimeout(80);
  return p.evaluate(() => [...document.querySelectorAll('details.epingle')].map((d) => ({
  cache: d.dataset.cache === '1', label: d.querySelector('summary').textContent, avant: (d.nextElementSibling || {}).tagName,
  copie: d.querySelector('.epingle-copie').innerHTML, inerte: d.querySelector('.epingle-copie').hasAttribute('inert') }))); };

{
  const { ctx, p, err } = await jouer('serie');
  const vide = await p.evaluate(() => [...document.querySelectorAll('details.epingle')].map((d) => d.querySelectorAll('.epingle-copie').length + ':' + document.querySelectorAll('svg').length));
  verifier('serie : avant la première ouverture, aucune copie dans la page (rien que ses scripts ou ses bancs puissent compter)', vide.join() === '0:1', vide.join());
  const e = await etat(p);
  verifier('serie : aucun épinglé entre les propositions d\'une même question', (await p.evaluate(() => document.querySelectorAll('.options details.epingle, fieldset details.epingle').length)) === 0);
  verifier('serie : un épinglé « 📌 Revoir le document et la consigne », montré, avant la 1re question',
    e.length === 1 && !e[0].cache && e[0].label === '📌 Revoir le document et la consigne' && e[0].avant === 'FIELDSET', JSON.stringify(e));
  verifier('serie : ouverte, la copie est inerte, porte la consigne et le schéma ; seuls les ids qu\'elle cite restent, renommés',
    e[0] && e[0].inerte && /La consigne de l'activité/.test(e[0].copie) && !/id="fig1"/.test(e[0].copie) && /url\(#ep\d+-\d+\)/.test(e[0].copie)
    && /aria-labelledby="ep\d+-\d+"/.test(e[0].copie) && (await p.evaluate(() => document.querySelectorAll('#fig1, #fig1-t, #m1').length)) === 3, e[0] && e[0].copie.slice(0, 200));
  const colle = await p.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto';
    const q = [...document.querySelectorAll('fieldset')].pop(); scrollTo({ top: q.getBoundingClientRect().bottom + scrollY - innerHeight + 5, behavior: 'instant' });
    const d = document.querySelector('details.epingle').getBoundingClientRect(), n = document.getElementById('navharm').getBoundingClientRect();
    return { haut: Math.round(d.top), nav: Math.round(n.bottom), dessus: d.bottom <= q.getBoundingClientRect().top }; });
  verifier('serie : la dernière question en bas de l\'écran, l\'épinglé est collé juste sous la barre du site, au-dessus d\'elle',
    colle.haut >= colle.nav && colle.haut <= colle.nav + 8 && colle.dessus, JSON.stringify(colle));
  await p.evaluate(() => document.body.classList.add('ms'));
  verifier('mission : aucun épinglé visible', await p.evaluate(() => [...document.querySelectorAll('details.epingle')].every((d) => getComputedStyle(d).display === 'none')));
  await p.evaluate(() => document.body.classList.remove('ms')); await p.emulateMedia({ media: 'print' });
  verifier('impression : aucun épinglé', await p.evaluate(() => [...document.querySelectorAll('details.epingle')].every((d) => getComputedStyle(d).display === 'none')));
  verifier('serie : zéro erreur JavaScript', !err.length, err.join(' | '));
  await ctx.close();
}
{
  const { ctx, p } = await jouer('courte'); const e = await etat(p);
  verifier('courte : la série tient dans la fenêtre, son épinglé reste caché', e.length === 1 && e[0].cache, JSON.stringify(e)); await ctx.close();
}
{
  const { ctx, p } = await jouer('parties'); const e = await etat(p);
  verifier('parties : deux épinglés, un par partie titrée', e.length === 2, JSON.stringify(e.map((x) => x.label)));
  verifier('parties : a) garde sa consigne et reprend le schéma ; b), sans rien à lire, reprend le schéma du bloc',
    e.length === 2 && /Lis la ligne 3/.test(e[0].copie) && /<svg/.test(e[0].copie) && /<svg/.test(e[1].copie) && !/Lis la ligne 3/.test(e[1].copie), JSON.stringify(e.map((x) => x.copie.slice(0, 80))));
  await ctx.close();
}
{
  const { ctx, p } = await jouer('etiquette');
  const r = await p.evaluate(() => { const t = document.getElementById('t1'); return { colle: t.previousElementSibling && t.previousElementSibling.tagName,
    ep: [...document.querySelectorAll('details.epingle')].map((d) => (d.nextElementSibling || {}).tagName) }; });
  verifier('etiquette : l\'étiquette reste collée à son champ, l\'épinglé passe avant elle', r.colle === 'LABEL' && r.ep.includes('LABEL'), JSON.stringify(r));
  await ctx.close();
}
{
  const { ctx, p } = await jouer('exclus'); const e = await etat(p);
  verifier('exclus : ni le billet d\'entrée, ni le tableau à remplir, ni l\'identification, ni un constructeur ne reçoivent d\'épinglé', e.length === 0, JSON.stringify(e.map((x) => x.label)));
  await ctx.close();
}
{
  const { ctx, p } = await jouer('dessin', 1280, 600); const e = await etat(p);
  const dans = await p.evaluate(() => document.querySelectorAll('.dess details.epingle').length);
  verifier('dessin (1 280 px) : des menus posés en absolu sur le dessin ne reçoivent pas d\'épinglé, qui décalerait le dessin', e.length === 0 && dans === 0, JSON.stringify(e.map((x) => x.label)));
  await ctx.close();
}
{
  const { ctx, p } = await jouer('dessin', 390, 664); const e = await etat(p);
  verifier('dessin (390 px) : les menus passés sous le dessin redeviennent une série, avec son épinglé', e.length === 1, JSON.stringify(e.map((x) => x.label)));
  await ctx.close();
}
{
  const { ctx, p } = await jouer('tardive', 390, 664, 1600); const e = await etat(p);
  verifier('tardive : des questions écrites 300 ms après le chargement ont leur épinglé', e.length === 1 && /Le cas écrit avant/.test(e[0].copie), JSON.stringify(e.map((x) => x.label)));
  await ctx.close();
}
await b.close();

const r = poser('--retirer', fichier('serie'));
verifier('--retirer : le bloc s\'en va', r.status === 0 && !fs.readFileSync(fichier('serie'), 'utf8').includes('epingle-contexte'));
fs.rmSync(D, { recursive: true, force: true });
console.log(ko ? `\n${ok} / ${ok + ko}` : `\n✅ ${ok} / ${ok + ko} — l'épinglé se pose là où une série dépasse la fenêtre, et nulle part ailleurs`);
process.exit(ko ? 1 : 0);
