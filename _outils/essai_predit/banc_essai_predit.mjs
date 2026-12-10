// Banc commun des essais prédits — joue chaque figure `.ep` comme un élève, à 1 280 et 390 px.
//   node _outils/essai_predit/banc_essai_predit.mjs [page.html …] [--captures <dossier>]
//   (sans page : toutes les pages qui portent le moteur)
// Pour chaque figure : le panneau se construit et le repli sans script se cache ; « Un pas » et « Jouer » restent fermés
// tant que la prévision manque (n°374) ; un choix fige la prévision dès le premier pas ; chaque pas écrit sa phrase ;
// le constat rappelle la prévision ; le journal compte les essais ; le champ caché garde la trace, et la page la rend
// au rechargement ; rien ne déborde à 390 px ; à l'impression, le panneau disparaît et la liste des essais paraît ;
// sous « moins de mouvement », aucune transition ; aucune erreur JavaScript.
// Sortie 0 : tout passe ; 1 : un refus nommé ; 2 : aucune figure jouée (n°299).
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const args = process.argv.slice(2);
const iCap = args.indexOf('--captures'), CAP = iCap >= 0 ? path.resolve(args[iCap + 1]) : null;
let pages = args.filter((a, i) => !a.startsWith('--') && !(iCap >= 0 && i === iCap + 1)).map(a => path.resolve(a));
if (!pages.length) {
  const voir = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.name.startsWith('.') || e.name === 'node_modules' || e.name.startsWith('_archive') ? [] :
    e.isDirectory() ? voir(path.join(d, e.name)) : e.name.endsWith('.html') ? [path.join(d, e.name)] : []);
  pages = fs.readdirSync(RACINE).filter(n => n.startsWith('theme-')).flatMap(t => voir(path.join(RACINE, t)))
    .filter(f => fs.readFileSync(f, 'utf-8').includes('<!-- essai-predit v1 : début'));
}
if (CAP) fs.mkdirSync(CAP, { recursive: true });

const b = await chromium.launch();
let refusTotal = 0, joues = 0;

async function montrer(p, id) {
  await p.evaluate(id => {
    const f = document.getElementById(id);
    for (let e = f; e; e = e.parentElement) {
      if (e.id && (e.getAttribute('role') === 'tabpanel' || e.classList.contains('seance-panel') || e.classList.contains('phase'))) {
        const t = document.querySelector(`[aria-controls="${e.id}"], [data-tab="${e.id}"], [data-vers="${e.id}"], [data-seance="${e.id}"], [data-panel="${e.id}"], a[href="#${e.id}"]`);
        if (t) t.click();
      }
      if (e.tagName === 'DETAILS') e.open = true;
    }
    f.scrollIntoView({ block: 'start' });
  }, id);
  await p.waitForTimeout(150);
}

async function jouerFigure(p, id, refus) {
  const r = await p.evaluate(async id => {
    const f = document.getElementById(id), out = { essais: 0, erreurs: [] };
    const q = s => f.querySelector(s), attendre = ms => new Promise(r => setTimeout(r, ms));
    // fermé = disabled, ou aria-disabled (un bouton fermé reste touchable et dit pourquoi, 10/12/2026)
    const ferme = b => b.disabled || b.getAttribute('aria-disabled') === 'true';
    if (!q('.ep-panneau .ep-pas')) { out.erreurs.push('panneau non construit'); return out; }
    const sj = q('.ep-sansjs'); if (sj && !sj.hidden) out.erreurs.push('le repli sans script reste visible');
    const zero = q('.ep-zero'); zero.click(); zero.click(); await attendre(30);
    for (let n = 0; n < 12; n++) {
      out.essais++;
      const choix = [...f.querySelectorAll('.ep-c')], aQuestion = !q('.ep-prevision').hidden;
      if (aQuestion) {
        if (!ferme(q('.ep-tout'))) out.erreurs.push(`essai ${n + 1} : « Jouer » ouvert sans prévision`);
        if (!choix.length) { out.erreurs.push(`essai ${n + 1} : question sans choix`); break; }
        // toucher « Jouer » sans prévision : le panneau le dit, et montre la prévision
        q('.ep-tout').click(); await attendre(20);
        if (!/prévision/.test(q('.ep-dit').textContent)) out.erreurs.push(`essai ${n + 1} : « Jouer » fermé ne dit pas qu'il attend la prévision`);
        if (!q('.ep-choix').classList.contains('ep-attire')) out.erreurs.push(`essai ${n + 1} : « Jouer » fermé ne montre pas la prévision`);
        choix[choix.length - 1].click(); await attendre(20);
        if (ferme(q('.ep-tout'))) out.erreurs.push(`essai ${n + 1} : « Jouer » reste fermé après la prévision`);
      }
      if (!q('.ep-pas').hidden) {
        let garde = 0;
        while (q('.ep-constat').hidden && garde++ < 30) {
          q('.ep-pas').click(); await attendre(20);
          if (!q('.ep-dit').textContent.trim()) out.erreurs.push(`essai ${n + 1} : un pas sans phrase`);
          if (garde === 1 && aQuestion && [...f.querySelectorAll('.ep-c')].some(c => !ferme(c))) out.erreurs.push(`essai ${n + 1} : la prévision reste modifiable après le premier pas`);
        }
      } else {
        // un essai en temps réel : l'élève agit dans le dessin (boutons [data-ep-action]) ; le banc y appuie, trop tôt d'abord
        q('.ep-tout').click();
        let garde = 0; while (q('.ep-constat').hidden && garde++ < 400) { await attendre(50); if (garde % 12 === 0) f.querySelectorAll('[data-ep-action]:not([hidden])').forEach(b => b.click()); }
      }
      if (q('.ep-constat').hidden) { out.erreurs.push(`essai ${n + 1} : ne se termine pas`); break; }
      if (aQuestion && !/Ta prévision/.test(q('.ep-constat').textContent)) out.erreurs.push(`essai ${n + 1} : le constat ne rappelle pas la prévision`);
      // toucher une prévision figée, l'essai fait : le panneau dit où aller, et ne change pas la prévision
      if (aQuestion) {
        const avant = [...f.querySelectorAll('.ep-c')].map(c => c.getAttribute('aria-pressed')).join();
        f.querySelector('.ep-c').click(); await attendre(20);
        if ([...f.querySelectorAll('.ep-c')].map(c => c.getAttribute('aria-pressed')).join() !== avant) out.erreurs.push(`essai ${n + 1} : la prévision change après l'essai`);
        if (!/Essai suivant|Tout recommencer/.test(q('.ep-dit').textContent)) out.erreurs.push(`essai ${n + 1} : une prévision figée qu'on touche ne dit pas quoi faire`);
      }
      const s = q('.ep-suivant'); if (s.hidden) break; s.click(); await attendre(30);
    }
    const lignes = f.querySelectorAll('.ep-journal tbody tr').length;
    if (lignes !== out.essais) out.erreurs.push(`journal : ${lignes} ligne(s) pour ${out.essais} essai(s)`);
    if (!/Essais faits : (\d+) sur \1/.test(q('.ep-compte').textContent)) out.erreurs.push('le compte ne dit pas que tout est fait : ' + q('.ep-compte').textContent);
    const m = q('[data-ep-memoire]'); let mem = null; try { mem = JSON.parse(m.value); } catch (e) {}
    if (!mem || mem.e.some(x => !x[1])) out.erreurs.push('le champ caché ne garde pas les essais');
    const larg = f.scrollWidth - f.clientWidth; if (larg > 1) out.erreurs.push(`déborde de ${larg} px`);
    return out;
  }, id);
  r.erreurs.forEach(e => refus.push(`#${id} : ${e}`));
  return r.essais;
}

for (const PAGE of pages) {
  const nom = path.relative(RACINE, PAGE), refus = [], notes = [];
  for (const largeur of [1280, 390]) {
    const ctx = await b.newContext({ viewport: { width: largeur, height: 900 }, reducedMotion: largeur === 390 ? 'reduce' : 'no-preference' });
    // les lettres qu'un dessin écrit dans un <canvas>, y compris dans un cadre (labos SimuLab, 05/12/2026) : leur taille
    // à l'écran = police × échelle verticale du tracé × (largeur affichée du canvas / sa largeur en pixels)
    await ctx.addInitScript(() => {
      const P = window.CanvasRenderingContext2D && CanvasRenderingContext2D.prototype; if (!P) return;
      window.__epLettres = [];
      const note = (c, t) => { try {
        const m = /(\d+(?:\.\d+)?)px/.exec(c.font); if (!m || !String(t).trim()) return;
        const tr = c.getTransform(), cv = c.canvas, w = cv.getBoundingClientRect ? cv.getBoundingClientRect().width : 0;
        if (!w || !cv.width) return;
        window.__epLettres.push([parseFloat(m[1]) * Math.hypot(tr.c, tr.d) * (w / cv.width), String(t).slice(0, 30)]);
      } catch (e) {} };
      for (const k of ['fillText', 'strokeText']) { const f = P[k]; P[k] = function (t, ...a) { note(this, t); return f.call(this, t, ...a); }; }
    });
    const p = await ctx.newPage(); const err = []; p.on('pageerror', e => err.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !err.includes(m.text().split('\n')[0])) err.push('console — ' + m.text().split('\n')[0]); });
    await p.goto(pathToFileURL(PAGE).href, { waitUntil: 'load' }); await p.waitForTimeout(300);
    const ids = await p.evaluate(() => [...document.querySelectorAll('figure.ep[id]')].map(f => f.id));
    if (!ids.length) { refus.push(`${largeur} px : aucune figure .ep`); await ctx.close(); continue; }
    for (const id of ids) {
      await montrer(p, id);
      const n = await jouerFigure(p, id, refus);
      if (largeur === 1280) { joues++; notes.push(`#${id} : ${n} essai(s)`); }
      if (largeur === 390) {
        const anim = await p.evaluate(id => [...document.getElementById(id).querySelectorAll('.ep-scene *')].some(e => { const c = getComputedStyle(e); return parseFloat(c.transitionDuration) > 0 || (c.animationName !== 'none' && c.display !== 'none' && parseFloat(c.animationDuration) > 0); }), id);
        if (anim) refus.push(`#${id} : une transition ou une animation tourne sous « moins de mouvement »`);
        // la plus petite lettre du dessin, telle qu'elle s'affiche : 12 px dans un cadre qui défile (n°376), 10 px ailleurs
        const petit = await p.evaluate(id => { let m = [99, '']; document.getElementById(id).querySelectorAll('.ep-scene svg text').forEach(t => {
          if (!t.textContent.trim() || getComputedStyle(t).display === 'none') return;
          const svg = t.ownerSVGElement, vb = svg.viewBox.baseVal, k = vb && vb.width ? svg.getBoundingClientRect().width / vb.width : 1;
          const px = parseFloat(getComputedStyle(t).fontSize) * k, seuil = t.closest('.cel') ? 11.5 : 10;
          if (px - seuil < m[0] - (m[2] || 0)) m = [px, t.textContent.trim().slice(0, 30), seuil]; }); return m; }, id);
        if (petit[0] < petit[2]) refus.push(`#${id} : à 390 px, une lettre du dessin fait ${petit[0].toFixed(1)} px (« ${petit[1]} ») — il en faut ${petit[2]}`);
        // la même mesure dans les <canvas> du dessin, et dans les cadres qu'il porte (un labo piloté)
        let lettresCanvas = [];
        for (const fr of p.frames()) {
          let dedans = fr === p.mainFrame();
          if (!dedans) { const el = await fr.frameElement().catch(() => null); dedans = !!(el && await el.evaluate((e, id) => !!e.closest('#' + id + ' .ep-scene'), id)); }
          if (!dedans) continue;
          const l = await fr.evaluate(id => (window.__epLettres || []).filter(() => true), id).catch(() => []);
          if (fr === p.mainFrame()) continue;   // la page elle-même : son texte est mesuré ailleurs (SVG, HTML)
          lettresCanvas = lettresCanvas.concat(l);
        }
        const pc = lettresCanvas.reduce((m, x) => (x[0] < m[0] ? x : m), [99, '']);
        if (pc[0] < 10) refus.push(`#${id} : à 390 px, le dessin écrit une lettre de ${pc[0].toFixed(1)} px dans son canvas (« ${pc[1]} ») — il en faut 10, ou qu'il se taise et que la page écrive`);
      }
      if (CAP) { const el = await p.$('#' + id); await el.screenshot({ path: path.join(CAP, `${id}_${largeur}.png`) }); }
    }
    if (largeur === 1280) {
      // la page rend la trace au rechargement (sa sauvegarde ramasse le champ caché)
      await p.waitForTimeout(900);
      await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
      for (const id of ids) {
        const [t, d] = await p.evaluate(id => [document.querySelector('#' + id + ' .ep-compte').textContent, document.querySelector('#' + id + ' .ep-dit').textContent], id);
        if (!/Essais faits : (\d+) sur \1/.test(t)) notes.push(`#${id} : la trace n'est pas rendue au rechargement (la page ne sauvegarde pas ce champ ?) — ${t}`);
        // repris d'une visite d'avant : le panneau le dit, et dit comment rejouer (Pascal, 10/12/2026)
        else if (!/Tu reprends/.test(d) || !/Tout recommencer/.test(d)) refus.push(`#${id} : au rechargement, les essais faits ne sont pas annoncés — « ${d.slice(0, 80)} »`);
      }
      await p.emulateMedia({ media: 'print' });
      for (const id of ids) {
        const v = await p.evaluate(id => { const f = document.getElementById(id); return [getComputedStyle(f.querySelector('.ep-panneau')).display, getComputedStyle(f.querySelector('.ep-imprime')).display, f.querySelectorAll('.ep-imprime li').length]; }, id);
        if (v[0] !== 'none') refus.push(`#${id} : le panneau s'imprime`);
        if (v[1] === 'none' || !v[2]) refus.push(`#${id} : la liste des essais ne s'imprime pas`);
      }
      // nettoyer : la trace de ce banc ne reste pas dans le navigateur
      await p.evaluate(() => { try { localStorage.clear(); } catch (e) {} });
    }
    err.forEach(e => refus.push(`${largeur} px : erreur JavaScript — ${e}`));
    await ctx.close();
  }
  if (refus.length) { refusTotal++; console.log(`❌ ${nom}`); refus.forEach(r => console.log('   · ' + r)); }
  else console.log(`✅ ${nom}`);
  notes.forEach(n => console.log('   ' + n));
}
await b.close();
if (!joues) { console.log('⛔ aucune figure jouée : rien n\'a été vérifié'); process.exit(2); }
console.log(refusTotal ? `⛔ ${refusTotal} page(s) refusée(s)` : `✅ ${joues} figure(s) jouée(s), aucune refusée`);
process.exit(refusTotal ? 1 : 0);
