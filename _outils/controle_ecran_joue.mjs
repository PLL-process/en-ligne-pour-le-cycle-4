/* controle_ecran_joue.mjs — on joue l'écran avant de dire « prêt » (règle d'or n°399).
 *
 * LE CONSTAT
 * ----------
 * Chantier « design de la rentrée », 31/12/2026 et 01/01/2027 : onze lots annoncés prêts, bancs verts. La relecture
 * croisée, écran par écran, y a trouvé une question cachée au moment de répondre, un message loin des réponses, un menu
 * coupé au téléphone, deux écrans sans suite visible. Et une reprise (5e_C4.1, séance 2) refusait TOUTES les réponses,
 * la bonne comprise : sa clé portait « &nbsp; » en toutes lettres. Aucun contrôle ne répondait à la place de l'élève.
 *
 * CE QU'IL FAIT
 * -------------
 * Il ouvre la page comme un élève (mode mission, 390 px puis 1 280 px), passe TOUS les écrans de TOUTES les séances et
 * répond : d'abord la première proposition, puis les suivantes, jusqu'à la bonne.
 *
 *   J  une question dont aucune proposition n'est acceptée ; une reprise où aucune combinaison ne passe, ou plusieurs ;
 *   Q  on répond sans voir ce qu'on demande : aucune question visible, ou plus de deux écrans entre elle et sa première
 *      réponse. Entre un et deux écrans (un tableau ou un schéma posé entre les deux), c'est un avis ⚠ : à regarder ;
 *   M  après « Vérifier », aucun message visible, un message hors de l'écran ou sous la barre, ou si loin des
 *      réponses qu'on ne voit pas les deux ensemble ;
 *   S  un écran d'où l'on ne peut ni vérifier ni continuer ;
 *   C  un menu de la barre qui sort de l'écran une fois ouvert ;
 *   D  un écran de mission qui défile de côté ;
 *   E  une erreur JavaScript.
 *
 * CE QU'IL NE VOIT PAS (à regarder soi-même, et à écrire « pas vérifié » sinon)
 * ----------------------------------------------------------------------------
 * La beauté, le sens, le contraste, la voix, le papier, un vrai téléphone. Les étiquettes à placer, listes, nombres,
 * textes libres et simulateurs ne sont pas joués : leurs écrans sont comptés à part, jamais comptés comme vérifiés. Une question dont la
 * mission ne trouve pas la bonne réponse est nommée (« à vérifier soi-même ») : parfois voulu, parfois une clé fausse.
 *
 * Usage :
 *   node _outils/controle_ecran_joue.mjs <page.html | dossier>…    les pages du lot
 *   node _outils/controle_ecran_joue.mjs --modifiees               les pages changées depuis origin/main ; une feuille ou
 *                                                                  un script commun changé fait jouer les pages qui le citent
 *   --largeurs 390,1280 · --seance 2 (une seule) · --muet (écarts seuls) · --json <f>
 * Sortie : 0 aucun écart · 1 au moins un écart · 2 EN PANNE ou rien de joué (n°299).
 */
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.resolve(ICI, '..');
const IGNORES = new Set(['.git', 'node_modules', '_archive-anciennes-versions', '_outils', '_exports', '_generation', '_sortie', 'captures']);
const args = process.argv.slice(2);
const AVEC_VALEUR = ['--largeurs', '--seance', '--json'];
const valeur = n => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : null; };
const MUET = args.includes('--muet'), JSON_OUT = valeur('--json'), SEANCE = valeur('--seance') ? +valeur('--seance') : 0;
const LARGEURS = (valeur('--largeurs') || '390,1280').split(',').map(Number);
const chemins = args.filter((a, i) => !a.startsWith('--') && !AVEC_VALEUR.includes(args[i - 1]));
const panne = m => { console.error('⛔ EN PANNE : ' + m + ' (n°299).'); process.exit(2); };
if (!LARGEURS.every(l => l >= 200)) panne('--largeurs attend des nombres, par exemple 390,1280');

function pagesDe(depart) {
  if (!fs.existsSync(depart)) panne('introuvable : ' + depart);
  if (!fs.statSync(depart).isDirectory()) return [path.resolve(depart)];
  const out = [];
  (function marcher(d) {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      const c = path.join(d, e.name);
      if (e.isDirectory()) { if (!e.name.startsWith('.') && !IGNORES.has(e.name)) marcher(c); }
      else if (/\.html$/i.test(e.name)) out.push(path.resolve(c));
    }
  })(depart);
  return out;
}
const git = (...a) => execFileSync('git', ['-c', 'core.quotePath=false', ...a], { cwd: RACINE, encoding: 'utf8', maxBuffer: 1 << 28 }).split('\n').filter(Boolean);
function pagesModifiees() {
  let noms;
  try { noms = [...git('diff', '--name-only', '--diff-filter=d', 'origin/main...HEAD'), ...git('diff', '--name-only', '--diff-filter=d', 'HEAD'), ...git('ls-files', '--others', '--exclude-standard')]; }
  catch { panne('git ne peut pas comparer à origin/main (git fetch origin main)'); }
  const html = noms.filter(n => /\.html$/i.test(n) && !n.split('/').some(x => IGNORES.has(x))).map(n => path.join(RACINE, n));
  const communs = [...new Set(noms.filter(n => /\.(js|css)$/i.test(n) && !n.startsWith('_outils/')).map(n => path.basename(n)))];
  if (communs.length) for (const d of fs.readdirSync(RACINE)) if (d.startsWith('theme-'))
    for (const p of pagesDe(path.join(RACINE, d))) { const t = fs.readFileSync(p, 'utf8'); if (communs.some(c => t.includes(c))) html.push(p); }
  return html;
}

const MODIFIEES = args.includes('--modifiees');
if (!chemins.length && !MODIFIEES) panne('donner une page, un dossier, ou --modifiees');
let liste = [...new Set([...chemins.flatMap(c => pagesDe(path.resolve(c))), ...(MODIFIEES ? pagesModifiees() : [])])];
const sans = liste.filter(p => !/data-mode-mission/.test(fs.readFileSync(p, 'utf8')));
liste = liste.filter(p => !sans.includes(p)).sort((a, b) => a.localeCompare(b, 'fr'));
if (!liste.length) {
  if (MODIFIEES && !chemins.length) { console.log('✔ aucune page à mode mission touchée par cette branche : rien à jouer' + (sans.length ? ` (${sans.length} page(s) sans mode mission, à regarder soi-même)` : '') + '.'); process.exit(0); }
  panne('aucune page à mode mission dans ce qui est demandé');
}

let chromium;
try { ({ chromium } = await import('playwright')); } catch { panne('Playwright introuvable'); }

/* Posé dans la page avant ses scripts : elle se croit ouverte par un élève, et nos mesures vivent à part. */
function outils() {
  // les propositions sont mélangées à chaque visite : un hasard fixe, pour que deux passages disent la même chose
  let graine = 399; Math.random = () => { graine = (graine * 16807) % 2147483647; return graine / 2147483647; };
  Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false, configurable: true });
  const vis = e => !!e && e.checkVisibility({ visibilityProperty: true, opacityProperty: true }) && e.getBoundingClientRect().width > 4;
  const q = s => document.querySelector(s), qq = (s, r) => [...(r || document).querySelectorAll(s)];
  const texte = e => (e.innerText || '').replace(/\s+/g, ' ').trim();
  // la fenêtre utile : sous la barre du haut, au-dessus de celle du bas
  const fenetre = () => {
    const t = q('.ms-tete'), v = [q('#msSuiv'), q('#msVerif')].find(vis), pied = v && v.parentElement;
    const haut = vis(t) && /sticky|fixed/.test(getComputedStyle(t).position) ? Math.max(0, t.getBoundingClientRect().bottom) : 0;
    const bas = pied ? Math.min(innerHeight, pied.getBoundingClientRect().top) : innerHeight;
    return { haut: haut < innerHeight / 2 ? haut : 0, bas: bas > innerHeight / 2 ? bas : innerHeight };
  };
  const champs = () => qq('fieldset').filter(f => vis(f) && !f.closest('dialog') && qq('input[type=radio]', f).some(x => vis(x) || qq('label', f).some(l => vis(l) && (l.htmlFor === x.id || l.contains(x)))) && f.closest('.ms-ecran, .seance-panel, main, body'));
  const pret = () => { const b = q('#msVerif'); return vis(b) && !b.disabled; };
  const api = {
    accueil: () => document.body.classList.contains('lb-intro'),
    passer: () => { const b = qq('.lb-primary').filter(vis).pop(); if (b) b.click(); return !!b; },
    mission: () => document.body.classList.contains('ms'),
    ou: () => { const e = q('#msOu'); return e ? texte(e).replace(/ /g, ' ') : ''; },
    etat: () => ({ suite: vis(q('#msSuiv')) && !q('#msSuiv').disabled, verif: pret(), deborde: document.documentElement.scrollWidth - innerWidth }),
    questions: () => pret() ? champs().filter(f => !f.querySelector('input').disabled).map(f => {
      const o = f.querySelector('label') || f.querySelector('input'), ro = o.getBoundingClientRect(), w = fenetre();
      const titres = [f.querySelector('legend'), q('.lb-question'), f.querySelector('.lb-reponse-question')].filter(e => vis(e) && texte(e));
      const lab = f.getAttribute('aria-labelledby'); if (lab) lab.split(/\s+/).forEach(i => { const e = document.getElementById(i); if (vis(e) && texte(e)) titres.push(e); });
      const loin = titres.length ? Math.min(...titres.map(e => ro.bottom - e.getBoundingClientRect().top)) : null;
      return { id: f.id || f.querySelector('input').name, n: f.querySelectorAll('input[type=radio]').length, loin, place: w.bas - w.haut };
    }) : [],
    muettes: () => champs().filter(f => !f.matches('.positionnement') && !f.querySelector('input').disabled).map(f => f.id || f.querySelector('input').name),
    repondre: tour => {          // la tour-ième proposition de chaque question qui n'est pas encore juste
      const c = champs();
      c.forEach(f => { if (f.classList.contains('ms-juste')) return; const r = qq('input[type=radio]', f), x = r[Math.min(tour, r.length - 1)]; if (x && !x.disabled) x.click(); });
      const d = c.filter(f => !f.classList.contains('ms-juste')).pop(); if (d) (d.querySelector('input:checked') || d).scrollIntoView({ block: 'center', behavior: 'instant' });          // l'élève a ses réponses sous les yeux
      q('#msVerif').click();
      return c.length;
    },
    combiner: n => {          // la n-ième combinaison, pour un écran que juge la vérification de la page
      const g = champs().map(f => qq('input[type=radio]', f)), total = g.reduce((a, x) => a * x.length, 1); if (n >= total || total > 256) return false;
      let k = n; g.forEach(c => { const x = c[k % c.length]; k = Math.floor(k / c.length); if (!x.disabled) x.click(); }); q('#msVerif').click(); return true;
    },
    // une page qui refuse (« fais d'abord l'essai ») et le dit près de la barre : son message à elle compte
    verrou: () => { const b = innerHeight; return qq('[role=status],[role=alert],[aria-live],.feedback,.retour,[id^="res-"],[id^="fb"],details[open]').some(e => !e.matches('.ms-retour') && !e.closest('.ms-tete') && vis(e) && texte(e).length > 12 && e.getBoundingClientRect().top < b && e.getBoundingClientRect().bottom > 120); },
    haut: () => qq('.ms-retour').map(e => Math.round(e.getBoundingClientRect().top)).join(),
    bilan: () => {
      const m = qq('.ms-retour').filter(e => vis(e) && texte(e)), w = fenetre(), r = m[0] && m[0].getBoundingClientRect();
      const rep = champs().flatMap(f => qq('label', f)).filter(vis).map(e => e.getBoundingClientRect()), loin = r && rep.length ? Math.round(Math.max(0, Math.min(...rep.map(x => r.top > x.bottom ? r.top - x.bottom : x.top - r.bottom)))) : 0;
      return { loin, aide: qq('details.ms-pousse[open]').some(vis), place: w.bas - w.haut, messages: m.length, juste: !!m.length && m[0].classList.contains('ok'), encore: !!m.length && m[0].classList.contains('encore'),
        page: qq('.ms-message').some(e => vis(e) && e.classList.contains('ok')), cache: !!m.length && ![...m, ...qq('.ms-message').filter(vis)].some(e => { const x = e.getBoundingClientRect(); return x.top <= w.bas - Math.min(x.height, 44) + 2 && x.bottom >= w.haut + Math.min(x.height, 44) - 2; }),
        faux: champs().filter(f => !f.classList.contains('ms-juste')).map(f => f.id || f.querySelector('input').name) };
    },
    suivant: () => { const m = api.ou().match(/écran (\d+) sur (\d+)/), s = q('#msSuiv'); if (!m || m[1] === m[2] || !vis(s) || s.disabled) return false; s.click(); return true; },
    menus: () => qq('button[aria-controls][aria-expanded="false"]').filter(b => vis(b) && !b.closest('fieldset, details, dialog') && b.getBoundingClientRect().bottom < innerHeight).map(b => {
      b.click(); const z = document.getElementById(b.getAttribute('aria-controls')); let d = 0;
      if (vis(z)) { const c = z.getBoundingClientRect(), g = Math.max(0, c.left), dr = Math.min(document.documentElement.clientWidth, c.right);
        [z, ...qq('button, a, input, label', z)].filter(vis).forEach(e => { const r = e.getBoundingClientRect(); d = Math.max(d, Math.round(Math.max(g - r.left, r.right - dr))); }); d = Math.max(d, Math.round(-c.left), Math.round(c.right - document.documentElement.clientWidth)); }
      if (b.getAttribute('aria-expanded') === 'true') b.click();
      return { nom: texte(b) || b.getAttribute('aria-label'), d };
    }),
    reprises: async () => {
      const out = [];
      for (const b of qq('button[data-reprise-verif]')) {
        const id = b.dataset.repriseVerif, fb = document.getElementById('fbReprise' + id); let z = b.parentElement;
        while (z && !z.querySelector('input[type=radio]')) z = z.parentElement;
        if (!z || !fb) { out.push({ id, illisible: true }); continue; }
        const l = qq('input[type=radio]', z), g = [...new Set(l.map(x => x.name))].map(n => l.filter(x => x.name === n));
        const total = g.reduce((a, x) => a * x.length, 1); let bonnes = 0;
        if (total > 600) { out.push({ id, illisible: true }); continue; }
        for (let n = 0; n < total; n++) {
          let k = n; for (const c of g) { const x = c[k % c.length]; k = Math.floor(k / c.length); x.checked = true; x.dispatchEvent(new Event('change', { bubbles: true })); }
          b.click(); await Promise.resolve(); if (fb.classList.contains('ok')) bonnes++;
        }
        out.push({ id, total, bonnes });
      }
      return out;
    },
  };
  Object.defineProperty(window, 'ecranJoue399', { value: api, enumerable: false });
}
const J = (p, f, ...a) => p.evaluate(([f, a]) => window.ecranJoue399[f](...a), [f, a]);

async function jouer(nav, fichier, largeur) {
  const r = { ecarts: [], avis: [], aVoir: [], ecrans: 0, questions: 0, nonJoues: 0, reprises: 0 }, vus = new Set();
  const ecart = (code, ou, quoi) => { const c = code + ou + quoi; if (!vus.has(c)) { vus.add(c); r.ecarts.push({ code, ou, quoi }); } };
  const avis = (code, ou, quoi) => { const c = code + ou + quoi; if (!vus.has(c)) { vus.add(c); r.avis.push({ code, ou, quoi }); } };
  const ouvrir = async () => {
    const ctx = await nav.newContext({ viewport: { width: largeur, height: largeur < 600 ? 844 : 900 } });
    await ctx.addInitScript(outils); await ctx.clock.install();
    const p = await ctx.newPage(); p.setDefaultTimeout(20000);
    p.on('pageerror', e => ecart('E', 'page', e.message.slice(0, 120)));
    p.on('dialog', d => d.accept().catch(() => {}));
    await p.goto(pathToFileURL(fichier).href, { waitUntil: 'load' }); await p.clock.runFor(1500); await p.waitForTimeout(150);
    return { ctx, p };
  };
  const pause = async (p, ms) => { await p.clock.runFor(ms); await p.waitForTimeout(25); };
  const immobile = async p => {          // un défilement doux prend du temps réel : on mesure la page arrêtée
    // six mesures égales de suite : un poste chargé tarde à lancer le défilement, et une seule égalité criait au message caché (02/01/2027)
    for (let i = 0, avant = null, calme = 0; i < 60; i++) { const h = await J(p, 'haut'); calme = h === avant ? calme + 1 : 0; if (calme > 5) return; avant = h; await p.waitForTimeout(40); }
  };
  const { ctx, p } = await ouvrir();
  try {
    for (let i = 0; i < 15 && await J(p, 'accueil'); i++) { if (!await J(p, 'passer')) break; await pause(p, 250); }
    if (!await J(p, 'mission')) { ecart('S', 'ouverture', 'la page ne s\'ouvre pas en mode mission'); return r; }
    const mn = await J(p, 'menus'); r.menus = mn.length; mn.filter(m => m.d > 1).forEach(m => ecart('C', 'barre', `menu « ${m.nom} » coupé de ${m.d} px`));
    await pause(p, 200);
    // un onglet qui mène à une AUTRE page (3e_C9.2, une page par séance) n'est pas une séance d'ici
    const ici = await p.evaluate(() => [...document.querySelectorAll('.seance-tab')].map((t, i) => t.tagName === 'A' && !/^#/.test(t.getAttribute('href') || '#') ? -1 : i).filter(i => i >= 0));
    const onglets = ici.length;
    for (let se = 0; se < Math.max(1, onglets); se++) {
      if (SEANCE && se !== SEANCE - 1) continue;
      if (onglets > 1) { await p.evaluate(i => document.querySelectorAll('.seance-tab')[i].click(), ici[se]); await pause(p, 450); }
      for (let n = 0; n < 200; n++) {
        const ou = await J(p, 'ou'), e = await J(p, 'etat'); r.ecrans++;
        const fin = /écran (\d+) sur \1$/.test(ou);
        if (!e.suite && !e.verif && !fin) ecart('S', ou, 'ni « Vérifier » ni « Suivant » utilisable');
        if (e.deborde > 1) ecart('D', ou, `l'écran défile de côté de ${e.deborde} px`);
        const qs = await J(p, 'questions');
        if (qs.length) {
          for (const x of qs) {
            r.questions++;
            if (x.loin === null) ecart('Q', ou, `${x.id} : aucune question visible devant les réponses`);
            else if (x.loin > x.place) (x.loin > 2 * x.place ? ecart : avis)('Q', ou, `${x.id} : ${Math.round(x.loin)} px de la question à la première réponse, pour ${Math.round(x.place)} px d'écran`);
          }
          const tours = Math.max(...qs.map(x => x.n)); let b = null;
          for (let t = 0; t < tours; t++) {
            await J(p, 'repondre', t); await pause(p, 420); await immobile(p); b = await J(p, 'bilan');
            if (!b.messages && await J(p, 'verrou')) { r.questions -= qs.length; r.nonJoues++; r.aVoir.push(...qs.map(x => x.id)); break; }
            if (!b.messages) ecart('M', ou, 'aucun message après « Vérifier »');
            else if (b.cache && (b.encore || !await J(p, 'verrou'))) ecart('M', ou, 'message hors de l\'écran ou sous la barre');
            if (!t && b.encore && b.loin > b.place) (b.aide ? avis : ecart)('M', ou, `message à ${b.loin} px des réponses, pour ${Math.round(b.place)} px d'écran`);
            if (b.juste || b.page || !b.encore) break;
            await pause(p, 2100);          // la page laisse deux secondes pour relire
          }
          if (b && b.messages && !b.juste && !b.encore && !b.page) {          // « C'est noté » : la page juge l'activité, pas la mission
            for (let n = 0; n < 256 && !b.page && await J(p, 'combiner', n); n++) { await pause(p, 120); b = { ...b, page: (await J(p, 'bilan')).page }; }
            if (!b.page) { r.questions -= qs.length; r.nonJoues++; r.aVoir.push(...qs.map(x => x.id)); }          // elle attend peut-être d'autres réponses de l'activité
          }
          if (b && b.encore && !b.juste && b.faux.length) ecart('J', ou, `aucune proposition acceptée : ${b.faux.join(', ')}`);
        } else if (e.verif) r.nonJoues++;
        else { const m = await J(p, 'muettes'); if (m.length) { r.nonJoues++; r.aVoir.push(...m); } }          // des réponses à choisir, et rien ne les vérifie ici
        if (!await J(p, 'suivant')) break;
        await pause(p, 260);
      }
    }
  } finally { await ctx.close(); }
  if (largeur === LARGEURS[0]) {          // les clés des reprises ne dépendent pas de la largeur : page neuve, une fois
    const { ctx: c2, p: p2 } = await ouvrir();
    try {
      for (const x of await J(p2, 'reprises')) {
        r.reprises++;
        if (x.illisible) ecart('J', 'reprise ' + x.id, 'reprise que le contrôle ne sait pas jouer : à essayer à la main');
        else if (x.bonnes !== 1) ecart('J', 'reprise ' + x.id, `${x.bonnes} combinaison(s) acceptée(s) sur ${x.total}, une seule attendue`);
      }
    } finally { await c2.close(); }
  }
  return r;
}

const nav = await chromium.launch(), taches = liste.flatMap(f => LARGEURS.map(l => ({ f, l }))), res = [];
let pannes = 0;
await Promise.all(Array.from({ length: Math.min(4, taches.length) }, async () => {
  for (let t; (t = taches.shift());) {
    const nom = path.relative(RACINE, t.f);
    try {
      const r = await jouer(nav, t.f, t.l); res.push({ page: nom, largeur: t.l, ...r });
      if (!MUET || r.ecarts.length) console.log(`${r.ecarts.length ? '✘' : '✔'} ${t.l} px · ${path.basename(nom)} : ${r.ecrans} écrans, ${r.questions} questions jouées${r.reprises ? `, ${r.reprises} reprises` : ''}${r.nonJoues ? `, ${r.nonJoues} écrans à vérifier soi-même` : ''}`
        + r.ecarts.map(e => `\n     ✘ ${e.code} · ${e.ou} · ${e.quoi}`).join('') + (MUET ? '' : r.avis.map(e => `\n     ⚠ ${e.code} · ${e.ou} · ${e.quoi}`).join('') + (r.aVoir.length ? `\n     à vérifier soi-même : ${[...new Set(r.aVoir)].join(', ')}` : '')));
    } catch (e) { pannes++; console.error(`⛔ ${t.l} px · ${nom} : ${String(e.message).split('\n')[0]}`); }
  }
}));
await nav.close();
if (JSON_OUT) fs.writeFileSync(JSON_OUT, JSON.stringify(res, null, 1));
const somme = k => res.reduce((a, r) => a + r[k], 0), nb = res.reduce((a, r) => a + r.ecarts.length, 0);
console.log(`\n${nb ? '✘' : pannes ? '⛔' : '✔'} n°399 — ${liste.length} page(s), ${somme('ecrans')} écrans, ${somme('questions')} questions jouées, ${nb} écart(s), ${res.reduce((a, r) => a + r.avis.length, 0)} avis${pannes ? `, ${pannes} en panne` : ''}.`
  + (somme('nonJoues') ? ` ${somme('nonJoues')} écrans à étiquettes, texte libre ou simulateur ne sont pas joués : à vérifier soi-même.` : '')
  + (sans.length ? ` ${sans.length} page(s) sans mode mission, non jouée(s).` : ''));
process.exit(pannes || !somme('ecrans') ? 2 : nb ? 1 : 0);
