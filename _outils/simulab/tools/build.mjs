// Construire un labo SimuLab en UNE page autonome (hors ligne, n°305).
//   node _outils/simulab/tools/build.mjs <dossier du labo> [<page de sortie.html>]
// Le dossier du labo porte demo.json (titre, note du modèle, "files" à joindre) et ses scripts (model.js, demo.js…).
// Sans page de sortie : <dossier>/dist/index.html.
// D'après tools/build.mjs de SimuLab (MIT, @0xKapri) ; adapté au dépôt : chemins Windows, mode poster retiré,
// page de sortie au choix, polices embarquées (licence SIL OFL, kit/fonts/).
import { readFileSync, writeFileSync, mkdirSync, readdirSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const dir = resolve(process.argv[2] || '.');
const sortie = process.argv[3] ? resolve(process.argv[3]) : join(dir, 'dist/index.html');
const meta = JSON.parse(readFileSync(join(dir, 'demo.json'), 'utf8'));
const r = (p) => readFileSync(join(root, p), 'utf8');

const fonts = [['JetBrains Mono', 400, 'jetbrains-mono-latin-400-normal.woff2'], ['JetBrains Mono', 700, 'jetbrains-mono-latin-700-normal.woff2'], ['Silkscreen', 700, 'silkscreen-latin-700-normal.woff2'], ['Caveat', 700, 'caveat-latin-700-normal.woff2']]
  .map(([fam, w, f]) => `@font-face{font-family:'${fam}';font-weight:${w};font-style:normal;font-display:block;src:url(data:font/woff2;base64,${readFileSync(join(root, 'kit/fonts', f)).toString('base64')}) format('woff2');}`).join('\n');
const core = ['kit/engine.js', 'kit/i18n.js', 'kit/i18n.dict.a.js', 'kit/i18n.dict.b.js', 'assets/materiales.js', 'assets/core.js', 'assets/placas.js', 'assets/modulos.js', 'assets/movimiento.js', 'assets/componentes.js', 'assets/instrumentos.js', 'assets/soldadura.js', 'assets/escena.js', 'kit/ui.js', 'kit/story.js'];
const extra = readdirSync(join(root, 'assets')).filter(f => f.endsWith('.js') && !core.includes('assets/' + f)).sort().map(f => 'assets/' + f);
core.splice(core.indexOf('kit/ui.js'), 0, ...extra);
const nom = dir.split(/[\\/]/).pop();
const parts = [...core.map(f => [f, r(f)]), ...meta.files.map(f => [`${nom}/${f}`, readFileSync(join(dir, f), 'utf8')]), ['kit/main.js', r('kit/main.js')]];
const scripts = parts.map(([n, s]) => `// ==== ${n}\n${s}`).join('\n');
const entete = `<!-- Page engendrée par _outils/simulab/tools/build.mjs depuis ${meta.source || nom} : ne pas la modifier à la main.\n     Moteur SimuLab, licence MIT, (c) 2026 ecapri-dev (@0xKapri) : _outils/simulab/LICENSE. Polices : SIL OFL. -->\n`;
const html = r('kit/index.html').replace('<!DOCTYPE html>\n', '<!DOCTYPE html>\n' + entete).replace('/*FONTS*/', fonts).replace('/*SCRIPTS*/', () => scripts).replaceAll('__TITLE__', meta.title.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;')).replace('__NOTE__', meta.note || '');
mkdirSync(dirname(sortie), { recursive: true });
writeFileSync(sortie, html);
console.log(sortie, (html.length / 1024).toFixed(0) + ' Ko');
