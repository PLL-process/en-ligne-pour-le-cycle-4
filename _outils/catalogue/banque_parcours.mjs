/* banque_parcours.mjs — la banque de questions du parcours de révision (audit Copilot du 11/12/2026, EPIC-04).
 *
 * Source : les pages `qcm_*.html` des dossiers de niveau (…/5e/…, …/4e/…, …/3e/…) qui portent `const QUESTIONS = [...]`
 * (format de la séquence modèle 5e_C3.1, décision du 23/10/2026) et `const KEY = "…"` (la clé sous laquelle la page
 * garde les réponses de l'élève dans son navigateur). Les ateliers transversaux, sans niveau, n'y sont pas.
 *
 * Sortie, un fichier par niveau (un <script src>, pas de fetch : la page se lit en file:// et hors ligne, n°384) :
 *   _ressources-communes/parcours/banque_5e.js, banque_4e.js, banque_3e.js
 *     window.PARCOURS_BANQUE["5e"] = { qcm: [{k, u, t, n, c}], q: [{i, j, c, n, q, o, r, expl, ex, err, d, ret, nuance, img}] }
 *   qcm : k = clé de la page dans le navigateur, u = adresse, t = titre, n = nombre de questions, c = ses repères (lus
 *   dans le catalogue de l'index) ; question : i = rang du QCM dans `qcm`, j = rang de la question dans sa page (pour
 *   relire la réponse gardée par la page), c = son repère (« 5e_C3.1 ») quand la page le donne — sinon elle travaille
 *   les repères de sa page ; img.src est rendu relatif à la racine du site.
 *
 * Une question est ÉCARTÉE (et comptée) si son image manque sur le disque : le contexte dont dépend la réponse doit
 * se voir avec la question. Déterministe : pages triées, aucune date, ordre des questions de la page.
 *
 * Usage : node _outils/catalogue/banque_parcours.mjs [--racine .] [--verifier]
 *   --verifier : n'écrit rien, sort 1 si un fichier de banque n'est pas à jour.
 * Sortie 0 · 1 (pas à jour, ou une page QUESTIONS illisible) · 2 (aucune question lue).
 * Appelé par `_outils/make_index.py` (via `pages.py`) ; banc : python3 _outils/catalogue/banc_parcours.py
 */
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const opt = (nom, defaut) => { const i = args.indexOf(nom); return i >= 0 ? args[i + 1] : defaut; };
const RACINE = path.resolve(opt('--racine', path.join(ICI, '..', '..')));
const VERIFIER = args.includes('--verifier');
const SORTIE = path.join(RACINE, '_ressources-communes', 'parcours');
const NIVEAUX = ['5e', '4e', '3e'];
const EXCLUS = new Set(['_archive-anciennes-versions', 'node_modules', '.git', '_exports', '_outils']);

function pagesQcm(dossier, acc = []) {
  for (const e of fs.readdirSync(dossier, { withFileTypes: true }).sort((a, b) => (a.name < b.name ? -1 : a.name > b.name ? 1 : 0))) {
    if (EXCLUS.has(e.name) || e.name.startsWith('.')) continue;
    const p = path.join(dossier, e.name);
    if (e.isDirectory()) pagesQcm(p, acc);
    else if (/^qcm.*\.html$/i.test(e.name)) acc.push(p);
  }
  return acc;
}

const rel = (p) => path.relative(RACINE, p).split(path.sep).join('/');
const niveauDe = (r) => { const m = r.match(/\/([345]e)\//); return m ? m[1] : ''; };

function lire(html) {
  const m = html.match(/const QUESTIONS\s*=\s*(\[[\s\S]*?\n\];)/);
  if (!m) return null;
  return vm.runInNewContext('(' + m[1].slice(0, -1) + ')', {}, { timeout: 2000 });
}

function titre(html) {
  const h1 = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);
  const t = html.match(/<title>([\s\S]*?)<\/title>/i);
  const brut = (h1 ? h1[1] : t ? t[1] : '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;|&#160;/g, ' ')
    .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'");
  return brut.replace(/\s+/g, ' ').trim();
}

const CHAMPS = ['n', 'q', 'o', 'r', 'expl', 'ex', 'err', 'd', 'ret', 'nuance'];

// Les repères de chaque QCM, tels que le catalogue de l'index les connaît (nom, titre, page) : une question dont le champ
// `c` n'est pas un repère (« MOD », « LIR »… : une étiquette de famille propre à la page) travaille ceux de sa page.
const CATALOGUE = JSON.parse(fs.readFileSync(path.join(RACINE, 'catalogue_ressources.json'), 'utf8'));
const CODES_PAGE = new Map(CATALOGUE.ressources.map((r) => [r.url, r.codes || []]));

const banques = Object.fromEntries(NIVEAUX.map((n) => [n, { qcm: [], q: [] }]));
const bilan = { pages: 0, questions: 0, ecartees: [], illisibles: [] };
for (const p of pagesQcm(RACINE)) {
  const r = rel(p);
  if (!r.startsWith('theme-')) continue;
  const niv = niveauDe(r);
  if (!niv) continue;
  const html = fs.readFileSync(p, 'utf8');
  if (!/const QUESTIONS\s*=/.test(html)) continue;
  const cle = (html.match(/const KEY\s*=\s*["']([^"']+)["']/) || [])[1];
  let qs;
  try { qs = lire(html); } catch (e) { bilan.illisibles.push(r + ' : ' + e.message); continue; }
  if (!qs || !cle) { bilan.illisibles.push(r + (cle ? ' : QUESTIONS illisible' : ' : pas de const KEY')); continue; }
  const B = banques[niv];
  const i = B.qcm.length;
  const codesPage = (CODES_PAGE.get(r) || []).filter((c) => c.startsWith(niv + '_'));
  B.qcm.push({ k: cle, u: r, t: titre(html), n: qs.length, c: codesPage });
  bilan.pages++;
  qs.forEach((q, j) => {
    if (!q || !Array.isArray(q.o) || typeof q.r !== 'number' || !q.q) { bilan.ecartees.push(`${r} q${j + 1} : incomplète`); return; }
    const code = /^[345]e_/.test(q.c || '') ? q.c : `${niv}_${q.c || ''}`;
    const sortie = { i, j };
    if (/^[345]e_C\d+\.\d+$/.test(code)) sortie.c = code;          // sinon : les repères de la page (qcm[i].c)
    else if (!codesPage.length) { bilan.ecartees.push(`${r} q${j + 1} : ni repère (« ${q.c} ») ni repère de page`); return; }
    for (const k of CHAMPS) if (q[k] !== undefined && q[k] !== '' && q[k] !== null) sortie[k] = q[k];
    if (q.img && q.img.src) {
      const src = rel(path.join(path.dirname(p), q.img.src));
      if (!fs.existsSync(path.join(RACINE, src))) { bilan.ecartees.push(`${r} q${j + 1} : image absente (${q.img.src})`); return; }
      sortie.img = { src, alt: q.img.alt || '' };
    }
    B.q.push(sortie);
    bilan.questions++;
  });
}

if (!bilan.questions) { console.error('✘ aucune question lue'); process.exit(2); }

fs.mkdirSync(SORTIE, { recursive: true });
let pasAJour = 0;
for (const niv of NIVEAUX) {
  const B = banques[niv];
  const lignes = [
    '/* FICHIER ENGENDRÉ par _outils/catalogue/banque_parcours.mjs (appelé par _outils/make_index.py) — ne pas l\'écrire à la main.',
    ` * La banque de questions du parcours de révision, niveau ${niv} : ${B.q.length} questions tirées de ${B.qcm.length} QCM du site,`,
    ' * avec leur correction complète. Un <script src> et non un fetch : la page se lit aussi en file:// et hors ligne (n°384). */',
    'window.PARCOURS_BANQUE=window.PARCOURS_BANQUE||{};',
    `window.PARCOURS_BANQUE[${JSON.stringify(niv)}]={"qcm":[`,
    B.qcm.map((x) => JSON.stringify(x)).join(',\n') + '],',
    '"q":[',
    B.q.map((x) => JSON.stringify(x)).join(',\n') + ']};',
    '',
  ];
  const texte = lignes.join('\n');
  const f = path.join(SORTIE, `banque_${niv}.js`);
  const ancien = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : null;
  if (ancien !== texte) {
    if (VERIFIER) { pasAJour++; console.error(`✘ ${rel(f)} n'est pas à jour`); }
    else fs.writeFileSync(f, texte);
  }
  console.log(`${niv} : ${B.qcm.length} QCM, ${B.q.length} questions, ${(Buffer.byteLength(texte) / 1024).toFixed(0)} Ko`);
}
if (bilan.ecartees.length) console.log(`${bilan.ecartees.length} question(s) écartée(s) :\n  ` + bilan.ecartees.join('\n  '));
if (bilan.illisibles.length) console.log(`${bilan.illisibles.length} page(s) illisible(s) :\n  ` + bilan.illisibles.join('\n  '));
process.exit(pasAJour || bilan.illisibles.length ? 1 : 0);
