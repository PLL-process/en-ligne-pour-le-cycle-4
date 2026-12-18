/**
 * controle_lisibilite_dys.mjs — la forme du texte ne gêne pas l'élève dyslexique (mesure, en essai depuis le 18/12/2026).
 *
 * L'IDÉE (veille du 18/12/2026). Le skill `isatimur/worksheet-md` (MIT) rend une fiche d'exercices avec un mode
 * `--dyslexia` : lettres plus espacées, pas d'italique, papier crème. Le mode reprend les recommandations de forme
 * du British Dyslexia Association Style Guide (2023) et des règles « Facile à lire et à comprendre » d'Inclusion
 * Europe : pas d'italique sur une phrase, pas de phrase en capitales, texte aligné à gauche (jamais justifié),
 * interligne d'au moins 1,5, le souligné réservé aux liens. Le dépôt n'avait jamais mesuré ces cinq points : la
 * n°370 vérifie qu'un espacement imposé par l'élève ne coupe rien, la n°381 que les couleurs sont les mêmes partout,
 * `identite-visuelle-commune` propose la police Luciole — mais une phrase posée en italique ou en capitales passait
 * inaperçue. L'idée est réécrite ici de zéro ; aucun code tiers n'est lancé.
 *
 * CE QU'IL MESURE, page par page (styles calculés par le navigateur, aucun clic, aucune saisie)
 *   I1  italique : un élément dont le texte propre fait 8 mots ou plus, en italique (`font-style: italic|oblique`).
 *       Un mot ou un titre en italique (< 8 mots) ne compte pas ; un listing (`pre`, `code`, `kbd`) ne compte pas
 *       (les commentaires d'un programme sont en italique comme dans un IDE, n°13).
 *   M1  capitales : un élément dont le texte propre fait 6 mots ou plus, en `text-transform: uppercase`, ou qui porte
 *       quatre mots d'affilée écrits en capitales dans le code (d'au moins deux lettres chacun). Un sigle (n°313) ou
 *       une étiquette de cinq mots au plus (« Ce qu'il faut regarder ») ne comptent pas.
 *   J1  justifié : un élément à `text-align: justify` dont le texte propre fait 20 mots ou plus (les rivières de blanc).
 *   L1  interligne serré : un élément de 20 mots ou plus dont `line-height / font-size` est sous 1,3 ; la médiane
 *       des interlignes des paragraphes est donnée à part (repère de la BDA : 1,5).
 *   S1  souligné hors lien : un élément de 3 mots ou plus souligné (`text-decoration: underline`) sans être un lien
 *       ni dans un lien ni un bouton — un élève lit un lien là où il n'y en a pas.
 * Ce qu'il ne voit pas : la police choisie (Luciole est un réglage du poste), la longueur des lignes (n°331, 45 à
 * 90 caractères), ce qui ne s'ouvre qu'après un clic, un `details` fermé.
 *
 * STATUT : MESURE (règle en essai, n°147). Sortie 0 quand la mesure est faite ; avec --strict, 1 dès qu'une page a
 * un I1, un M1 ou un J1 ; 2 EN PANNE si Playwright manque ou si aucune page n'a été lue (n°299).
 * Usage : node _outils/controle_lisibilite_dys.mjs [chemins…] [--strict] [--muet] [--max N] [--json fichier]
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.resolve(ICI, '..');
const IGNORES = new Set(['.git', 'node_modules', '_archive-anciennes-versions', '_outils', '_exports']);

const args = process.argv.slice(2);
const strict = args.includes('--strict');
const muet = args.includes('--muet');
const iMax = args.indexOf('--max');
const iJson = args.indexOf('--json');
const max = iMax >= 0 ? parseInt(args[iMax + 1], 10) : Infinity;
const sortieJson = iJson >= 0 ? args[iJson + 1] : null;
const departs = args.filter((a, i) => !a.startsWith('--') && !(iMax >= 0 && i === iMax + 1) && !(iJson >= 0 && i === iJson + 1));

function pages(depart) {
  if (!fs.existsSync(depart)) return [];
  const st = fs.statSync(depart);
  if (st.isFile()) return depart.endsWith('.html') ? [depart] : [];
  const out = [];
  for (const e of fs.readdirSync(depart, { withFileTypes: true })) {
    if (IGNORES.has(e.name) || e.name.startsWith('.')) continue;
    const p = path.join(depart, e.name);
    if (e.isDirectory()) out.push(...pages(p));
    else if (/^(sequence|qcm|atelier|tp_|synthese_eleve|lexique|cahier|activite|entrainement).*\.html$/.test(e.name)) out.push(p);
  }
  return out.sort();
}

let chromium;
try { ({ chromium } = await import('playwright')); }
catch { console.log('⛔ EN PANNE : Playwright introuvable (n°299).'); process.exit(2); }

const liste = (departs.length ? departs : [RACINE]).flatMap(d => pages(path.resolve(d))).slice(0, max);
if (!liste.length) { console.log('⛔ EN PANNE : aucune page lue (n°299).'); process.exit(2); }

const navigateur = await chromium.launch();
const resultats = [];
let renvois = 0;
for (const fichier of liste) {
  if (/<meta[^>]+http-equiv=["']?refresh/i.test(fs.readFileSync(fichier, 'utf8').slice(0, 4000))) { renvois++; continue; }
  const ctx = await navigateur.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  const page = await ctx.newPage();
  try {
    await page.goto(pathToFileURL(fichier).href, { waitUntil: 'load', timeout: 30000 });
    await page.waitForTimeout(100);
    const r = await page.evaluate(() => {
      const mots = s => (s || '').trim().split(/\s+/).filter(Boolean);
      // le texte PROPRE d'un élément : ses nœuds texte directs, pas ceux de ses enfants
      const propre = el => Array.from(el.childNodes).filter(n => n.nodeType === 3).map(n => n.nodeValue).join(' ');
      const nom = el => (el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim()
        ? '.' + el.className.trim().split(/\s+/)[0] : '')).slice(0, 40);
      const extrait = s => mots(s).slice(0, 7).join(' ');
      const out = { i1: [], m1: [], j1: [], l1: [], s1: [], interlignes: [] };
      for (const el of document.querySelectorAll('body *')) {
        if (el.closest('svg, script, style, template, [aria-hidden="true"], details:not([open])')) continue;
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        const texte = propre(el);
        const n = mots(texte).length;
        if (!n) continue;
        const enCode = !!el.closest('pre, code, kbd, samp');
        if (n >= 8 && /italic|oblique/.test(cs.fontStyle) && !enCode) out.i1.push(`${nom(el)} « ${extrait(texte)}… »`);
        if (n >= 6) {
          const capsCss = cs.textTransform === 'uppercase';
          // quatre mots d'affilée d'au moins deux lettres, tous en capitales (hors chiffres et sigles isolés)
          const capsTexte = /(?:^|\s)(?:[A-ZÀ-ÖØ-Þ]{2,}[’'\-]?\s+){3}[A-ZÀ-ÖØ-Þ]{2,}(?=\s|$|[.,;:!?])/.test(texte);
          if (capsCss || capsTexte) out.m1.push(`${nom(el)} « ${extrait(texte)}… »`);
        }
        if (n >= 20 && cs.textAlign === 'justify') out.j1.push(nom(el));
        if (n >= 20) {
          const lh = parseFloat(cs.lineHeight), fs_ = parseFloat(cs.fontSize);
          if (lh && fs_) {
            const ratio = lh / fs_;
            out.interlignes.push(Math.round(ratio * 100) / 100);
            if (ratio < 1.3) out.l1.push(`${nom(el)} (${(ratio).toFixed(2)})`);
          }
        }
        if (n >= 3 && /underline/.test(cs.textDecorationLine) && el.tagName !== 'A' && !el.closest('a, abbr, ins, button, [role=button]')) {
          out.s1.push(`${nom(el)} « ${extrait(texte)}… »`);
        }
      }
      return out;
    });
    resultats.push({ fichier: path.relative(RACINE, fichier), ...r });
  } catch (e) {
    resultats.push({ fichier: path.relative(RACINE, fichier), erreur: String(e.message || e).slice(0, 80) });
  }
  await ctx.close();
}
await navigateur.close();

const lues = resultats.filter(r => !r.erreur);
if (!lues.length) { console.log('⛔ EN PANNE : aucune page n\'a pu être ouverte (n°299).'); process.exit(2); }
const cle = k => lues.filter(r => r[k].length);
const total = k => lues.reduce((s, r) => s + r[k].length, 0);
const tous = lues.flatMap(r => r.interlignes).sort((a, b) => a - b);
const mediane = tous.length ? tous[Math.floor(tous.length / 2)] : null;
if (!muet) {
  for (const r of resultats) {
    if (r.erreur) { console.log(`⚠ ${r.fichier} — non ouverte : ${r.erreur}`); continue; }
    if (!r.i1.length && !r.m1.length && !r.j1.length && !r.l1.length && !r.s1.length) continue;
    console.log(r.fichier);
    if (r.i1.length) console.log(`   · I1 italique sur une phrase : ${r.i1.length} — ${r.i1.slice(0, 3).join(' ; ')}`);
    if (r.m1.length) console.log(`   · M1 phrase en capitales : ${r.m1.length} — ${r.m1.slice(0, 3).join(' ; ')}`);
    if (r.j1.length) console.log(`   · J1 texte justifié : ${r.j1.length} — ${r.j1.slice(0, 3).join(', ')}`);
    if (r.l1.length) console.log(`   · L1 interligne sous 1,3 : ${r.l1.length} — ${r.l1.slice(0, 3).join(', ')}`);
    if (r.s1.length) console.log(`   · S1 souligné hors lien : ${r.s1.length} — ${r.s1.slice(0, 3).join(' ; ')}`);
  }
}
if (sortieJson) fs.writeFileSync(sortieJson, JSON.stringify({ pages: resultats, mediane_interligne: mediane }, null, 1));
if (renvois) console.log(`ℹ ${renvois} page(s) de renvoi (meta refresh) non mesurées : elles mènent à une page mesurée.`);
console.log(`Bilan lisibilité dys (mesure en essai) : ${lues.length} page(s) lues · I1 italique sur une phrase ${total('i1')} dans ${cle('i1').length} page(s) · `
  + `M1 phrase en capitales ${total('m1')} dans ${cle('m1').length} · J1 justifié ${total('j1')} dans ${cle('j1').length} · `
  + `L1 interligne sous 1,3 ${total('l1')} dans ${cle('l1').length} · S1 souligné hors lien ${total('s1')} dans ${cle('s1').length}`
  + (mediane !== null ? ` · interligne médian des paragraphes ${mediane} (repère BDA : 1,5)` : ''));
console.log('ℹ Non vu : la police du poste (Luciole), la longueur des lignes (n°331), ce qui ne s\'ouvre qu\'après un clic.');
if (strict && (cle('i1').length || cle('m1').length || cle('j1').length)) {
  console.log('✘ une phrase en italique, en capitales ou justifiée gêne l\'élève dyslexique (--strict)');
  process.exit(1);
}
console.log(cle('i1').length || cle('m1').length || cle('j1').length || cle('l1').length || cle('s1').length
  ? '📏 mesure (en essai) : rien n\'est refusé sans --strict' : '✅ aucune phrase en italique, en capitales, justifiée ou soulignée hors lien');
process.exit(0);
