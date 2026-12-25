#!/usr/bin/env node
/* Banc des films « Comment ça marche ? » dans leurs pages (clé de voûte n°397).
     node _outils/film_3d/banc_films.mjs [objet…]        tous les films posés (ceux qui ont leur temps.json), ou ceux qu'on nomme
   Pour chaque film et chaque page, à 1 366 et 390 px : rien n'est demandé au réseau avant le premier geste ; un lien direct ouvre le volet ; une image de la bande
   rejoue son moment puis s'arrête ; la question arrive à l'instant prévu, la bande se cache, le bilan suit ; les mots se cachent et reviennent ; « À toi de raconter »
   coupe la voix puis la rend ; un schéma se construit avec le film et ne souffle pas la réponse ; un numéro de la dernière image donne un nom ; rien ne déborde, aucune erreur, aucune adresse distante ; la dernière image est l'affiche (n°176).
   Le film est joué trois fois plus vite. Ce que ce banc ne dit pas : si l'explication est juste et claire pour un élève (cela se regarde, en classe).
   Sortie : 0 tout passe, 1 un contrôle échoue, 2 rien n'a été lu. Il faut playwright et ffmpeg. */
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath, pathToFileURL } from 'node:url';
const ICI = path.dirname(fileURLToPath(import.meta.url)), RACINE = path.resolve(ICI, '../..'), voulus = process.argv.slice(2).filter((x) => !x.startsWith('--')), VITE = 3;
let chromium; try { ({ chromium } = await import('playwright')); } catch { ({ chromium } = createRequire(process.env.PLAYWRIGHT_DEPUIS || '/home/claude/node_modules/x.js')('playwright')); }
const films = fs.readdirSync(path.join(ICI, 'films')).filter((f) => fs.existsSync(path.join(ICI, 'films', f, 'temps.json')) && (!voulus.length || voulus.includes(f))).map((f) => JSON.parse(fs.readFileSync(path.join(ICI, 'films', f, 'film.json'), 'utf8')));
if (!films.length) { console.log('aucun film posé à lire'); process.exit(2); }
let bon = 0, mal = 0; const ok = (n, v, d = '') => { v ? bon++ : mal++; if (!v || process.argv.includes('--tout')) console.log(`   ${v ? '✔' : '✘'} ${n}${d !== '' ? ' — ' + d : ''}`); };

/* la dernière image du film est son affiche */
function memeImage(film, affiche) { const px = (f, avant) => execFileSync('ffmpeg', ['-v', 'error', ...avant, '-i', f, '-frames:v', '1', '-vf', 'scale=160:113', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], { maxBuffer: 1 << 24 }), a = px(film, ['-sseof', '-0.12']), b = px(affiche, []); let s = 0; for (let i = 0; i < b.length; i++) s += Math.abs(a[i] - b[i]); return s / b.length; }

const nav = await chromium.launch();
for (const s of films) for (const rel of [].concat(s.page)) for (const [w, h] of [[1366, 768], [390, 844]]) {
  console.log(`${s.objet} · ${rel.split('/').pop()} · ${w} px`);
  const c = await nav.newContext({ viewport: { width: w, height: h } }), p = await c.newPage(), err = [], dem = [], V = `#${s.id}-film-volet`, F = `#${s.id}-film`, url = pathToFileURL(path.join(RACINE, rel)).href;
  p.on('pageerror', (e) => err.push(e.message)); p.on('request', (r) => { const u = r.url(); if (/\/Films\//.test(u)) dem.push(u); if (/^https?:/.test(u)) err.push('distant : ' + u); });
  await p.goto(url + V); await p.waitForTimeout(1300);
  ok('un lien direct ouvre le volet', await p.locator(V).evaluate((x) => x.open)); ok('rien n\'est demandé avant le premier geste', !dem.filter((u) => !/\.vtt$/.test(u)).length, dem.slice(0, 2).join(' '));
  const vol = p.locator(V), etat = () => p.evaluate((f) => { const v = document.querySelector(f), q = (x) => v.closest('.f3d').querySelector(x); return { t: v.currentTime, pause: v.paused, q: !q('.f3d-question').hidden, texte: !q('.f3d-texte').hidden, bilan: q('.f3d-bilan').textContent, muet: v.muted }; }, F), vite = () => p.evaluate(([f, k]) => { document.querySelector(f).playbackRate = k; }, [F, VITE]), quand = (fn, ms = 30000) => p.waitForFunction(fn, F, { timeout: ms }).then(() => true, () => false), dans = 0.1 + 0.05 * VITE;
  const D = JSON.parse(await vol.locator('script.f3d-donnees').textContent()), q = D.question;
  /* le schéma qui se construit avec le film (n°376 : en ligne, de gauche à droite, son cadre défile au téléphone) */
  const fig = vol.locator('.f3d-chaine'), schema = () => fig.evaluate((f) => { const M = [...f.querySelectorAll('[data-id]')], c = f.querySelector('.cel'); return { tous: M.length, vus: M.filter((x) => !x.classList.contains('f3d-pas-encore')).map((x) => x.dataset.id).sort().join(' '), ici: M.filter((x) => x.classList.contains('f3d-ici')).map((x) => x.dataset.id), vide: f.classList.contains('f3d-vide'), complet: f.classList.contains('f3d-complet'), glisse: c.scrollLeft, large: c.scrollWidth > c.clientWidth + 2 }; }), dits = (t) => [...new Set(D.chaine.filter((x) => x[0] <= t + 0.02).flatMap((x) => x[1]))].sort().join(' ');
  if (D.chaine) { const x = await schema(); ok('le schéma attend le film', x.vide && !x.vus, x.vus); if (w > 1000) { const H = await vol.evaluate((v) => v.querySelector('.f3d-chaine').getBoundingClientRect().bottom - v.querySelector('.f3d-ecran').getBoundingClientRect().top); ok('le film et le schéma tiennent ensemble à l\'écran', H < h - 50, `${Math.round(H)} px sur ${h}`); } }
  /* un numéro de la dernière image */
  const rep = vol.locator('.f3d-ecran .fr-rep'); if (await rep.count()) { await rep.first().click(); const nom = await vol.locator('.fr-bulle').first().textContent(); ok('un numéro donne un nom', /^\d+ — \S/.test(nom), nom); await p.keyboard.press('Escape'); } else ok('sans numéros : le film le dit', !!s.sans_numeros);
  /* une image de la bande */
  const n = Math.min(1, s.etapes.length - 1), bt = vol.locator('.f3d-bande button').nth(n), [de, a] = await bt.evaluate((x) => [+x.dataset.de, +x.dataset.a]); await bt.click(); await vite(); await p.waitForTimeout(700); let e = await etat(); ok('la bande : le moment joue', !e.pause && e.t >= de - 0.1 && e.t < a, `${e.t.toFixed(2)} dans [${de} ; ${a}]`);
  await quand((f) => document.querySelector(f).paused); e = await etat(); ok('la bande : il s\'arrête à la fin du moment', Math.abs(e.t - a) < dans, `${e.t.toFixed(2)} / ${a}`); ok('pas de question après une image', !e.q);
  /* la question */
  if (q) { await p.evaluate(([f, t]) => { document.querySelector(f).currentTime = t; }, [F, Math.max(0, q.t - 3)]); await p.waitForTimeout(250); await p.evaluate((f) => document.querySelector(f).play(), F); await vite(); const posee = await quand((f) => !document.querySelector(f).closest('.f3d').querySelector('.f3d-question').hidden); e = await etat(); ok('la question arrive à son instant, le film s\'arrête', posee && e.pause && Math.abs(e.t - q.t) < dans, `${e.t.toFixed(2)} / ${q.t}`); ok('la bande se cache pendant la question', await vol.locator('.f3d-cote').evaluate((x) => getComputedStyle(x).visibility === 'hidden'));
    if (D.chaine) { const x = await schema(); ok('à la question, le schéma ne montre que ce qui a été dit', x.vus === dits(e.t) && x.vus.split(' ').length < x.tous, x.vus); }
    /* l'instant du bilan se lit dans la page, quand son texte change : relu d'ici, une machine chargée le voyait 0,4 s trop tard (24/12/2026) */
    if (q.c.length) { await p.evaluate((f) => { const v = document.querySelector(f), b = v.closest('.f3d').querySelector('.f3d-bilan'); window.__bilan = null; new MutationObserver(() => { if (window.__bilan === null && /Bien prévu/.test(b.textContent)) window.__bilan = v.currentTime; }).observe(b, { childList: true, subtree: true, characterData: true }); }, F);
      ok('trois réponses, une seule bonne', q.c.length === 3 && new Set(q.c).size === 3 && q.bon < 3); await vol.locator('.f3d-choix button').nth(q.bon).click(); await vite(); await quand((f) => /Bien prévu/.test(document.querySelector(f).closest('.f3d').querySelector('.f3d-bilan').textContent)); e = await etat(); const quandBilan = await p.evaluate(() => window.__bilan); ok('le bilan arrive quand l\'image répond', /Bien prévu/.test(e.bilan) && quandBilan !== null && Math.abs(quandBilan - q.fin) < dans + 0.1, `${(quandBilan ?? NaN).toFixed(2)} / ${q.fin}`); }
    else { await vol.locator('.f3d-suite').click(); await p.waitForTimeout(250); e = await etat(); ok('« Voir la suite » : le film repart', !e.pause && !e.q); } }
  if (D.chaine) {
    const k = D.chaine.findIndex((x) => x[1].length === 1), nom = D.chaine[k][1][0]; await p.evaluate((f) => document.querySelector(f).pause(), F); await fig.locator(`[data-id="${nom}"]`).click();
    /* on guette le moment, à vitesse normale : après un délai fixe, une machine chargée l'avait déjà passé (24/12/2026) */
    let x = await schema(); for (let i = 0; i < 100 && !x.ici.includes(nom); i++) { await p.waitForTimeout(50); x = await schema(); }
    e = await etat(); ok('toucher un bloc rejoue son moment', !e.pause && x.ici.includes(nom), `${nom} à ${e.t.toFixed(2)}`); await vite(); await quand((f) => document.querySelector(f).paused);
    const der = D.chaine.length - 1; await p.evaluate(([f, t]) => { document.querySelector(f).currentTime = t; }, [F, D.chaine[der - 1][0] + 0.3]); await p.waitForTimeout(500); x = await schema(); if (w < 500) ok('au téléphone, le cadre glisse jusqu\'au bloc du moment', x.large && (x.glisse > 0 || x.ici.length > 3), `${Math.round(x.glisse)} px`);
    await p.evaluate(([f, t]) => { document.querySelector(f).currentTime = t; }, [F, D.chaine[der][0] + 0.3]); await p.waitForTimeout(500); x = await schema(); ok('à la fin, le schéma est complet', x.complet && x.vus.split(' ').length === x.tous, `${x.vus.split(' ').length} / ${x.tous}`);
  }
  /* les mots, puis raconter */
  await vol.locator('.f3d-mots').click(); e = await etat(); ok('les mots se cachent', !e.texte); await vol.locator('.f3d-mots').click(); e = await etat(); ok('les mots reviennent', e.texte);
  await vol.locator('.f3d-raconte').click(); await p.waitForTimeout(700); e = await etat(); ok('« À toi de raconter » : le film repart sans la voix', e.muet && !e.pause && e.t < 4); await vol.locator('.f3d-raconte').click(); e = await etat(); ok('puis la voix revient', !e.muet);
  const l = await p.evaluate(() => [document.documentElement.scrollWidth, innerWidth]); ok('rien ne déborde', l[0] <= l[1] + 1, l.join(' / ')); ok('aucune erreur, aucune adresse distante', !err.length, err.slice(0, 2).join(' | '));
  if (w > 1000) { const src = await vol.locator('source').evaluateAll((x) => x.map((y) => y.src)), aff = await p.locator(F).evaluate((x) => x.poster), f = (u) => fileURLToPath(u); for (const u of src.slice(0, 2)) ok('la dernière image est l\'affiche', memeImage(f(u), f(aff)) < 5, u.split('.').pop());
    await p.emulateMedia({ media: 'print' }); await p.waitForTimeout(200); ok('au papier : ni lecteur ni boutons', await vol.evaluate((x) => ['.f3d-ecran', '.f3d-texte', '.f3d-raconte', '.f3d-mots'].every((k) => { const y = x.querySelector(k); return !y || getComputedStyle(y).display === 'none'; }))); }
  await c.close();
}
await nav.close(); console.log(`${bon} / ${bon + mal} contrôles passés, ${films.length} film(s)`); process.exit(mal ? 1 : 0);
