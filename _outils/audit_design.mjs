/**
 * audit_design.mjs — neuf regards de designers sur une page élève, ce qu'une machine en mesure (mesure, en essai depuis le 21/12/2026).
 *
 * L'IDÉE (demande de Pascal du 21/12/2026 : le plugin `ux-design` de `wondelai/skills`, MIT — neuf skills qui résument
 * neuf livres ou doctrines de design : Refactoring UI, la typographie web, les heuristiques de Krug et Nielsen,
 * « The Design of Everyday Things » de Norman, les Human Interface Guidelines d'Apple, les microinteractions de Saffer,
 * le « top design » des agences primées, le Lean UX de Gothelf, la revue à la Steve Jobs). Chacun finit par un
 * « diagnostic rapide » de six à douze questions oui/non. Le skill du dépôt `audit-design-neuf-regards` les réécrit
 * pour une page élève ; cet outil mesure celles qu'un navigateur peut trancher, sur les styles calculés, sans clic.
 * Rien de tiers n'est copié ni exécuté ; Playwright et Chromium sont ceux du poste.
 *
 * CE QU'IL MESURE, page par page, à 390 px (téléphone) puis 1280 px (poste)
 *   Typographie (web-typography, Refactoring UI)
 *   T1  corps sous 16 px : la médiane des tailles de police des paragraphes et items visibles est sous 16 px ;
 *   T2  lignes trop longues : au poste, un paragraphe de 120 caractères ou plus qui porte plus de 90 caractères par
 *       ligne (caractères ÷ lignes, les lignes lues sur la hauteur réelle) — l'œil perd sa ligne au retour (n°331 :
 *       45 à 90) ; le nombre de paragraphes, la médiane et le pire sont donnés ;
 *   T3  interligne serré : un paragraphe de 20 mots ou plus sous 1,4 (les listings exclus) ;
 *   T4  tailles de police distinctes : plus de 8 tailles (arrondies au demi-pixel) sur les textes visibles = une
 *       hiérarchie sans échelle ; T5  plus de deux familles de police.
 *   Hiérarchie (Refactoring UI, ux-heuristics)
 *   H1  pas exactement un `h1` visible ;  H2  un `h3` plus gros qu'un `h2`, ou un `h2` plus gros qu'un `h1` (niveau inversé).
 *   Cibles et signifiants (HIG, Norman, Krug)
 *   C1  cibles sous 44 × 44 px au téléphone, parmi les boutons, liens de navigation, champs, résumés visibles — un lien
 *       dans une phrase et une case à cocher dans son étiquette ne comptent pas (WCAG 2.5.8 les exempte) ; la n°370
 *       mesure déjà le seuil WCAG de 24 px ;
 *   M1  commande sans nom : un bouton ou un lien visible sans texte, sans `aria-label` ni `title` ni image nommée ;
 *   L1  lien qu'on ne voit pas : un lien dans un paragraphe ou un item, de la couleur de son texte et sans souligné.
 *   Retour et état (Norman, microinteractions, Nielsen « visibilité de l'état »)
 *   S1  une page qui porte un bouton « Vérifier / Valider / Tester / Envoyer » sans aucune zone `role="status"` ni
 *       `aria-live` : l'élève ne sait pas si son geste a marché.
 *   Densité et simplicité (Krug « ne me fais pas réfléchir », Jobs, Refactoring UI « trop dense »)
 *   D1  commandes au premier écran du téléphone, EN VUE ÉLÈVE (la page ouverte en mission, comme à sa première visite) :
 *       nombre de boutons, liens et champs visibles sans défiler ; au-delà de 10, la première impression est une grille
 *       de commandes ; la hauteur où commence la première carte est donnée (`eleve.carteA`) ;
 *   E1  espacements hors échelle : parmi les `padding` et `margin` verticaux des cartes et sections visibles, les
 *       valeurs qui ne sont ni 0 ni un multiple de 4 px (nombre de valeurs distinctes).
 * Ce qu'il ne voit pas : le flou, le gris, le « huh ? » — les neuf regards se lisent aussi à l'œil (skill) ; le
 * mouvement (`controle_mouvement.py`), le contraste (`controle_axe.mjs`, `controle_contraste_liens.mjs`), le focus
 * (`controle_focus_visible.py`), le zoom à 200 % (`controle_zoom_espacement.mjs`), l'italique (`controle_lisibilite_dys.mjs`).
 *
 * STATUT : MESURE (règle en essai). Sortie 0 quand la mesure est faite ; avec --strict, 1 dès qu'une page a un T1, un
 * H1 ou un M1 ; 2 EN PANNE si Playwright manque ou si aucune page n'a été lue (n°299).
 * Usage : node _outils/audit_design.mjs [chemins…] [--strict] [--muet] [--max N] [--json fichier] [--tp] [--sequences]
 *   Sans chemin : les séquences et les TP des trois thèmes. `--detail` : chaque page, même propre.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.resolve(ICI, '..');
const IGNORES = new Set(['.git', 'node_modules', '_archive-anciennes-versions', '_outils', '_exports', 'docs']);

const args = process.argv.slice(2);
const strict = args.includes('--strict');
const muet = args.includes('--muet');
const detail = args.includes('--detail');
const iMax = args.indexOf('--max');
const iJson = args.indexOf('--json');
const max = iMax >= 0 ? parseInt(args[iMax + 1], 10) : Infinity;
const sortieJson = iJson >= 0 ? args[iJson + 1] : null;
// garde-fou (21/12/2026) : `--json` suivi d'une page l'écraserait avec les mesures — on refuse, on n'écrit rien
if (iJson >= 0 && (!sortieJson || sortieJson.startsWith('--') || /\.html?$/i.test(sortieJson))) {
  console.error('✘ --json attend un nom de fichier de mesures (.json), pas « ' + (sortieJson || 'rien') + ' » : rien n\'est écrit');
  process.exit(2);
}
const departs = args.filter((a, i) => !a.startsWith('--') && !(iMax >= 0 && i === iMax + 1) && !(iJson >= 0 && i === iJson + 1));
const MOTIF = /^(sequence_|tp_).*\.html$/;

function pages(depart) {
  if (!fs.existsSync(depart)) return [];
  const st = fs.statSync(depart);
  if (st.isFile()) return depart.endsWith('.html') ? [depart] : [];
  const out = [];
  for (const e of fs.readdirSync(depart, { withFileTypes: true })) {
    if (IGNORES.has(e.name) || e.name.startsWith('.') || e.name === '_generation' || e.name === 'scenarios') continue;
    const p = path.join(depart, e.name);
    if (e.isDirectory()) out.push(...pages(p));
    else if (MOTIF.test(e.name) && !/_modele_|_v1_/.test(e.name)) out.push(p);
  }
  return out.sort();
}

let chromium;
try { ({ chromium } = await import('playwright')); } catch (e) {
  console.log('⛔ EN PANNE : Playwright introuvable (' + (e.message || e).toString().slice(0, 60) + ').');
  process.exit(2);
}

const liste = (departs.length ? departs : [RACINE]).flatMap(d => pages(path.resolve(d))).slice(0, max);
if (!liste.length) { console.log('⛔ EN PANNE : aucune page lue (n°299).'); process.exit(2); }

// Ce qui se mesure dans la page, pour une largeur donnée.
const MESURER = (largeur) => {
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return false;
    if (el.checkVisibility && !el.checkVisibility({ visibilityProperty: true, opacityProperty: true })) return false;   // un ancêtre masqué masque aussi
    const s = getComputedStyle(el);
    return s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0';
  };
  const px = (v) => parseFloat(v) || 0;
  const textes = [...document.querySelectorAll('p, li, td, th, dd, figcaption, summary, label, h1, h2, h3, h4, h5, h6')].filter(visible);
  const paragraphes = [...document.querySelectorAll('p, li, dd, figcaption')].filter(visible);
  const mots = (el) => (el.innerText || '').trim().split(/\s+/).filter(Boolean).length;
  const chars = (el) => (el.innerText || '').trim().length;
  // T1 corps
  const tailles = paragraphes.filter(el => mots(el) >= 4).map(el => px(getComputedStyle(el).fontSize)).sort((a, b) => a - b);
  const medianeCorps = tailles.length ? tailles[Math.floor(tailles.length / 2)] : null;
  // T2 lignes longues (au poste seulement, décidé par l'appelant)
  let lignesLongues = 0, pireLigne = 0; const cpls = [];
  for (const el of paragraphes) {
    if (chars(el) < 120 || el.closest('pre, code, table')) continue;
    const s = getComputedStyle(el);
    const lh = s.lineHeight === 'normal' ? 1.2 * px(s.fontSize) : px(s.lineHeight);
    const lignes = Math.max(1, Math.round(el.getBoundingClientRect().height / (lh || 20)));
    const cpl = chars(el) / lignes;   // caractères par ligne, mesurés sur la hauteur réelle du paragraphe
    cpls.push(cpl);
    if (cpl > pireLigne) pireLigne = cpl;
    if (cpl > 90) lignesLongues++;
  }
  cpls.sort((a, b) => a - b);
  const medianeCpl = cpls.length ? Math.round(cpls[Math.floor(cpls.length / 2)]) : null;
  // T3 interligne
  let interligneSerre = 0;
  for (const el of paragraphes) {
    if (mots(el) < 20 || el.closest('pre, code')) continue;
    const s = getComputedStyle(el);
    const lh = s.lineHeight === 'normal' ? 1.2 * px(s.fontSize) : px(s.lineHeight);
    if (px(s.fontSize) && lh / px(s.fontSize) < 1.4) interligneSerre++;
  }
  // T4, T5
  const taillesDistinctes = new Set(), familles = new Set();
  for (const el of textes) {
    if (!chars(el) || el.closest('pre, code, svg')) continue;
    const s = getComputedStyle(el);
    taillesDistinctes.add(Math.round(px(s.fontSize) * 2) / 2);
    familles.add((s.fontFamily.split(',')[0] || '').replace(/["']/g, '').trim().toLowerCase());
  }
  // H1, H2
  const h1 = [...document.querySelectorAll('h1')].filter(visible);
  const tailleTitre = (sel) => { const l = [...document.querySelectorAll(sel)].filter(visible); return l.length ? Math.max(...l.map(e => px(getComputedStyle(e).fontSize))) : null; };
  const t1 = tailleTitre('h1'), t2 = tailleTitre('h2'), t3 = tailleTitre('h3');
  const niveauInverse = (t2 !== null && t3 !== null && t3 > t2) || (t1 !== null && t2 !== null && t2 > t1);
  // C1, M1, D1
  const commandes = [...document.querySelectorAll('button, a[href], input:not([type=hidden]), select, textarea, summary, [role=button]')].filter(visible);
  let petites = 0;
  const sansNom = [];
  const famillesPetites = {};
  const cle = (el) => el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.split(' ').filter(Boolean)[0] : '') || el.tagName.toLowerCase();
  let premierEcran = 0;
  // une zone de toucher agrandie par un pseudo-élément absolu (le dessin ne change pas, le doigt touche plus large :
  // les étiquettes de compétence, lisibilite_ecran v8) compte pour sa vraie taille
  const zone = (el) => {
    const r = el.getBoundingClientRect();
    let w = r.width, h = r.height;
    for (const ps of ['::before', '::after']) {
      const a = getComputedStyle(el, ps);
      if (a.position !== 'absolute' || a.content === 'none' || getComputedStyle(el).position === 'static') continue;
      const t = px(a.top), b = px(a.bottom), l = px(a.left), ri = px(a.right);
      if ([a.top, a.bottom, a.left, a.right].some(v => v === 'auto')) continue;
      w = Math.max(w, r.width - l - ri); h = Math.max(h, r.height - t - b);
    }
    return { width: w, height: h };
  };
  for (const el of commandes) {
    const r = zone(el);
    const enLigne = el.matches('a[href]') && el.closest('p, li, td, figcaption, dd') && !el.classList.contains('btn') && !el.classList.contains('button');
    const coche = el.matches('input[type=radio], input[type=checkbox]') && el.closest('label, .qcm-option, .option');
    if (!enLigne && !coche && (r.width < 44 || r.height < 44)) { petites++; const k = cle(el) + ' ' + Math.round(r.width) + '×' + Math.round(r.height); famillesPetites[k] = (famillesPetites[k] || 0) + 1; }
    const rb = el.getBoundingClientRect();
    if (rb.top + window.scrollY < 844 && rb.bottom > 0 && rb.left < innerWidth && rb.right > 0) premierEcran++;   // vu sans défiler, ni en bas ni de côté
    if (el.matches('button, a[href], [role=button]')) {
      const nom = (el.innerText || el.textContent || '').trim() || el.getAttribute('aria-label') || el.getAttribute('title') || el.querySelector('img[alt]:not([alt=""]), svg[aria-label], svg title') || el.getAttribute('aria-labelledby');
      if (!nom) sansNom.push((el.id ? '#' + el.id : el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : '')));
    }
  }
  // L1
  let liensInvisibles = 0;
  for (const a of [...document.querySelectorAll('p a[href], li a[href], td a[href]')].filter(visible)) {
    const s = getComputedStyle(a), p = getComputedStyle(a.parentElement);
    const decore = (s.textDecorationLine || s.textDecoration || '').includes('underline') || px(s.borderBottomWidth) > 0 || s.backgroundColor !== 'rgba(0, 0, 0, 0)';
    if (!decore && s.color === p.color && s.fontWeight === p.fontWeight) liensInvisibles++;
  }
  // S1
  const boutonsVerif = [...document.querySelectorAll('button')].filter(b => /v[ée]rifi|valid|test|envoy|corrig/i.test(b.innerText || ''));
  const zonesEtat = document.querySelectorAll('[role=status], [aria-live], output, [role=alert]').length;
  // E1
  const horsEchelle = new Set();
  for (const el of [...document.querySelectorAll('.card, section, article, details, .bloc, .panel')].filter(visible).slice(0, 400)) {
    const s = getComputedStyle(el);
    for (const v of [s.paddingTop, s.paddingBottom, s.marginTop, s.marginBottom]) {
      const n = Math.round(px(v));
      if (n !== 0 && n % 4 !== 0) horsEchelle.add(n);
    }
  }
  return {
    largeur, medianeCorps, lignesLongues, pireLigne: Math.round(pireLigne), medianeCpl, interligneSerre,
    taillesDistinctes: taillesDistinctes.size, familles: [...familles].filter(Boolean),
    h1: h1.length, niveauInverse, commandes: commandes.length, petites, sansNom: sansNom.slice(0, 6), nbSansNom: sansNom.length,
    premierEcran, liensInvisibles, boutonsVerif: boutonsVerif.length, zonesEtat, horsEchelle: [...horsEchelle].sort((a, b) => a - b),
    famillesPetites: Object.entries(famillesPetites).sort((a, b) => b[1] - a[1]).slice(0, 6),
  };
};

const navigateur = await chromium.launch();
const resultats = [];
let renvois = 0;
for (const fichier of liste) {
  if (/<meta[^>]+http-equiv=["']?refresh/i.test(fs.readFileSync(fichier, 'utf8').slice(0, 4000))) { renvois++; continue; }
  const rel = path.relative(RACINE, fichier);
  const r = { fichier: rel };
  for (const largeur of [390, 1280]) {
    // 390 px = un téléphone : écran tactile (`pointer: coarse`), meta viewport honorée — c'est là que les cibles de 44 px comptent
    const ctx = await navigateur.newContext({ viewport: { width: largeur, height: largeur === 390 ? 844 : 900 }, reducedMotion: 'reduce',
                                              ...(largeur === 390 ? { isMobile: true, hasTouch: true, deviceScaleFactor: 2 } : {}) });
    const page = await ctx.newPage();
    try {
      await page.goto(pathToFileURL(fichier).href, { waitUntil: 'load', timeout: 30000 });
      await page.waitForTimeout(150);
      r[largeur] = await page.evaluate(MESURER, largeur);
    } catch (e) {
      r.erreur = String(e.message || e).slice(0, 80);
    }
    await ctx.close();
  }
  // D1 se lit en VUE ÉLÈVE : la page s'ouvre en mission (un écran à la fois) quand le navigateur ne se dit pas robot ;
  // la mesure du reste se fait sur la page complète (ce que les bancs mesurent), comme ci-dessus
  if (!r.erreur) {
    const ctx = await navigateur.newContext({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce', isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false, configurable: true }); });
    const page = await ctx.newPage();
    try {
      await page.goto(pathToFileURL(fichier).href, { waitUntil: 'load', timeout: 30000 });
      await page.waitForTimeout(400);
      r.eleve = await page.evaluate(() => {
        const visible = (el) => { const b = el.getBoundingClientRect(); return b.width >= 2 && b.height >= 2 && (!el.checkVisibility || el.checkVisibility({ visibilityProperty: true, opacityProperty: true })); };
        let n = 0;
        for (const el of document.querySelectorAll('button, a[href], input:not([type=hidden]), select, textarea, summary, [role=button]')) {
          if (!visible(el)) continue;
          const b = el.getBoundingClientRect();
          if (b.top + window.scrollY < 844 && b.bottom > 0 && b.left < innerWidth && b.right > 0) n++;
        }
        const carte = document.querySelector('#trois-lignes, .trois-lignes, main .card, main section');
        return { mission: document.body.classList.contains('ms'), premierEcran: n,
                 carteA: carte ? Math.round(carte.getBoundingClientRect().top + window.scrollY) : null };   // à quelle hauteur commence la première carte
      });
    } catch (e) { r.eleve = { erreur: String(e.message || e).slice(0, 60) }; }
    await ctx.close();
    const t = r[390], d = r[1280];
    if (r.eleve && r.eleve.premierEcran !== undefined) t.premierEcran = r.eleve.premierEcran;
    r.constats = {
      T1: t.medianeCorps !== null && t.medianeCorps < 16,
      T2: d.lignesLongues,
      T3: d.interligneSerre,
      T4: d.taillesDistinctes > 8,
      T5: d.familles.length > 2,
      H1: t.h1 !== 1,
      H2: t.niveauInverse,
      C1: t.petites,
      M1: t.nbSansNom,
      L1: t.liensInvisibles,
      S1: t.boutonsVerif > 0 && t.zonesEtat === 0,
      D1: t.premierEcran,
      E1: t.horsEchelle.length,
    };
  }
  resultats.push(r);
}
await navigateur.close();

const lus = resultats.filter(r => !r.erreur);
if (!lus.length) { console.log('⛔ EN PANNE : aucune page mesurée (n°299).'); process.exit(2); }

const somme = (k) => lus.reduce((n, r) => n + (typeof r.constats[k] === 'number' ? r.constats[k] : (r.constats[k] ? 1 : 0)), 0);
const pagesAvec = (k) => lus.filter(r => r.constats[k] && r.constats[k] !== 0).length;
const SEUILS = { C1: 0, D1: 10, E1: 0 };

if (!muet) {
  for (const r of resultats) {
    if (r.erreur) { console.log('✘ ' + r.fichier + ' : ' + r.erreur); continue; }
    const c = r.constats, t = r[390], d = r[1280];
    const lignes = [];
    if (c.T1) lignes.push(`T1 corps ${t.medianeCorps} px au téléphone`);
    if (c.T2) lignes.push(`T2 ${c.T2} paragraphe(s) au-delà de 90 caractères par ligne au poste (médiane ${d.medianeCpl}, pire ${d.pireLigne})`);
    if (c.T3) lignes.push(`T3 ${c.T3} paragraphe(s) à l'interligne sous 1,4`);
    if (c.T4) lignes.push(`T4 ${d.taillesDistinctes} tailles de police distinctes`);
    if (c.T5) lignes.push(`T5 ${d.familles.length} familles (${d.familles.slice(0, 4).join(', ')})`);
    if (c.H1) lignes.push(`H1 ${t.h1} titre(s) h1 visible(s)`);
    if (c.H2) lignes.push('H2 un niveau de titre inversé (h3 plus gros que h2, ou h2 que h1)');
    if (c.C1) lignes.push(`C1 ${c.C1} cible(s) sous 44 px sur ${t.commandes} au téléphone`);
    if (c.M1) lignes.push(`M1 ${c.M1} commande(s) sans nom : ${t.sansNom.join(', ')}`);
    if (c.L1) lignes.push(`L1 ${c.L1} lien(s) de la couleur du texte, sans souligné`);
    if (c.S1) lignes.push(`S1 ${t.boutonsVerif} bouton(s) « Vérifier… » sans zone role="status" ni aria-live`);
    if (c.D1 > SEUILS.D1) lignes.push(`D1 ${c.D1} commandes au premier écran du téléphone${r.eleve && r.eleve.mission ? ' (en mission)' : ''}${r.eleve && r.eleve.carteA ? ', première carte à ' + r.eleve.carteA + ' px' : ''}`);
    if (c.E1) lignes.push(`E1 espacements hors échelle de 4 px : ${t.horsEchelle.join(', ')}`);
    if (lignes.length || detail) {
      console.log('— ' + r.fichier);
      for (const l of lignes) console.log('   · ' + l);
    }
  }
}
const resume = [
  `T1 corps < 16 px : ${pagesAvec('T1')} page(s)`, `T2 lignes > 90 caractères au poste : ${somme('T2')} paragraphes dans ${pagesAvec('T2')} page(s)`,
  `T3 interligne < 1,4 : ${somme('T3')} dans ${pagesAvec('T3')}`, `T4 > 8 tailles : ${pagesAvec('T4')}`, `T5 > 2 familles : ${pagesAvec('T5')}`,
  `H1 h1 ≠ 1 : ${pagesAvec('H1')}`, `H2 niveau inversé : ${pagesAvec('H2')}`,
  `C1 cibles < 44 px : ${somme('C1')} dans ${pagesAvec('C1')}`, `M1 sans nom : ${somme('M1')} dans ${pagesAvec('M1')}`,
  `L1 liens invisibles : ${somme('L1')} dans ${pagesAvec('L1')}`, `S1 vérifier sans état : ${pagesAvec('S1')}`,
  `D1 > 10 commandes au premier écran : ${lus.filter(r => r.constats.D1 > SEUILS.D1).length} (médiane ${[...lus.map(r => r.constats.D1)].sort((a, b) => a - b)[Math.floor(lus.length / 2)]})`,
  `E1 hors échelle : ${pagesAvec('E1')} page(s)`,
];
console.log(`${lus.length} page(s) mesurée(s) à 390 et 1280 px${renvois ? ' · ' + renvois + ' renvoi(s) ignoré(s)' : ''}${resultats.length - lus.length ? ' · ' + (resultats.length - lus.length) + ' en erreur' : ''}`);
console.log('   · ' + resume.join('\n   · '));
console.log('ℹ Non vu : le flou, le gris, le « huh ? », le mouvement, le contraste, le focus, le zoom (autres contrôles et lecture à l\'œil, skill `audit-design-neuf-regards`).');
if (sortieJson) fs.writeFileSync(sortieJson, JSON.stringify({ date: new Date().toISOString(), seuils: SEUILS, pages: resultats }, null, 1));
const refus = strict && lus.some(r => r.constats.T1 || r.constats.H1 || r.constats.M1);
console.log(refus ? '✘ au moins une page a un corps sous 16 px, un h1 absent ou doublé, ou une commande sans nom (--strict).' : '📏 mesure (en essai) : rien n\'est refusé sans --strict');
process.exit(refus ? 1 : 0);
