#!/usr/bin/env node
/* exporter.mjs — étape 1 de l'objet 3D réaliste : d'un modèle three.js (un film, ou des pièces à soi) à ses triangles.
     node exporter.mjs <objet.js> <sortie>            → <sortie>/brut.json, brut.bin, images/
     node exporter.mjs <objet.js> <sortie> --arbre    → l'arbre de la scène (pour retrouver un morceau de film), rien d'écrit
   Suite : cuire.py (lumière indirecte), puis emballer.mjs (le .glb et son script).

   <objet.js> est petit ; il dit quelles pièces montrer et où poser les numéros :
     export async function objet(K) {
       const { sc, film } = await K.film('jardin');           // facultatif : le film, posé à sa dernière image ({ t: 12.4 } : à cet instant)
       return { pieces: { bac: sc.children[9], sonde: … },     // un Object3D, ou une liste ; une pièce posée DANS une autre garde son nom
         reperes: { bac: [x, y, z], … },                       // où poser le numéro : sur une face que la vue de départ montre
         decor: sc,                                            // le reste (sans numéro) ; ou null
         direction: [1, 0.77, 1.75],                           // d'où l'on regarde au départ
         sol: 0,                                               // hauteur du sol (0 si on ne dit rien) ; null : l'objet flotte, pas d'ombre au sol
         echelle: 1,                                           // combien d'unités de la scène pour 10 cm (1 si on ne dit rien) : règle la taille du bois, du grain…
         lumiere: [x, y, z],                                   // facultatif : d'où vient la lumière (sinon : au-dessus de l'épaule gauche)
         dessous: false,                                       // facultatif : l'élève ne passe pas sous le sol (l'objet n'a pas de fond, il n'y a rien à y voir)
         leger: 0.0006,                                        // facultatif : retirer ce qui ne change pas la forme de plus que cela (alleger.mjs ; un écart par genre se dit aussi)
         cuisson: { finesse: 0.13 },                           // facultatif : les réglages de cuire.py pour cet objet (moins fin = moins de triangles)
         vues: { carte: [0.1, 0.1, 1], sonde: { de: [0.3, 0.5, 1], k: 0.8, vers: [x, y, z] } },      // facultatif : quand on touche ce numéro, d'où la vue
                                                               //   regarde la pièce ; k < 1 : de plus près ; vers : le point visé (sinon le milieu de la pièce)
         coupe: [0, 0, 1] };                                   // facultatif : la `normale` de la coupe de la figure ; l'intérieur est alors gardé, et éclairé comme ouvert
     }
   K = le kit des films (`_outils/film_3d/kit.js` : mat.*, boite, tube, carte…), plus S (scène), W, H et K.film(nom, { t }).
   `/pieces_vraies.js`, `/kit.js`, `/films/<nom>/film.js` s'importent comme dans un film ; `/objet/…` est le dossier de <objet.js>.
   Ce qui ne part pas : halos, perles, étiquettes (`userData.graphique`), sprites, lignes, personnes (corps à os), sol et décor du film,
   tout ce qui est invisible. Le `genre` d'une matière (kit.js) choisit sa vraie texture dans cuire.py ; `reglage` l'affine.
   `reglage.px` d'une matière à image : sa taille au plus dans le .glb (une carte cachée sous une autre n'a pas besoin de 2 048 points).
   Il faut `three` (THREE_DIR), playwright ; ACTIFS=<dossier> si l'objet charge un modèle photographié. */
import { createRequire } from 'node:module'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ICI = path.dirname(fileURLToPath(import.meta.url)), FILM3D = path.resolve(ICI, '../../film_3d'), arg = process.argv.slice(2), [OBJET, OUT] = arg.filter((x) => !x.startsWith('--')).map((x) => path.resolve(x));
if (!OBJET || !OUT) { console.error('usage : node exporter.mjs <objet.js> <sortie> [--arbre]'); process.exit(2); }
const THREE_DIR = process.env.THREE_DIR || '/home/claude/f3d/node_modules/three', ACTIFS = process.env.ACTIFS || '/home/claude/f3d/actifs3';
let chromium; try { ({ chromium } = await import('playwright')); } catch { ({ chromium } = createRequire(process.env.PLAYWRIGHT_DEPUIS || '/home/claude/node_modules/x.js')('playwright')); }

const PAGE = `<!doctype html><meta charset="utf-8"><title>objet 3D</title><canvas id="gl"></canvas><canvas id="film"></canvas>
<script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script>
<script type="module">
import * as kit from '/kit.js'; import { lire, arbre } from '/realiste/lire.js';
const W = 960, H = 676, gl = document.getElementById('gl'), cv = document.getElementById('film'); gl.width = cv.width = W; gl.height = cv.height = H; await document.fonts.ready;
const S = kit.scene({ canvas: gl, W, H, passes: 1 }), K = { ...kit, S, W, H, E: kit.habillage(cv.getContext('2d'), S, W, H, {}) };
/** construit un film et le pose à l'instant t du film (sans t : sa dernière image) */
K.film = async (nom, { t } = {}) => { const spec = await (await fetch('/films/' + nom + '/film.json')).json(), T = await (await fetch('/films/' + nom + '/temps.json')).json(), tempo = T.tempo || 1, D0 = T.accroche || 0;
  const film = await (await import('/films/' + nom + '/film.js')).construire({ ...K, E: kit.habillage(cv.getContext('2d'), S, W, H, spec), T: T.phrases, DUREE: T.duree, spec }), fin = ((T.video || D0 + T.duree) - 0.04 - D0) * tempo;
  film.maj(t ?? fin); S.cadrer(); S.sc.updateMatrixWorld(true); return { film, spec, sc: S.sc, S, t: t ?? fin }; };
try { const o = await (await import('/objet/' + new URLSearchParams(location.search).get('o'))).objet(K); window.lu = () => lire(o, S); window.arbre = () => arbre(S.sc); window.pret = true; } catch (e) { console.error(e.stack || e); window.pret = 'rate'; }
</script>`;
const TY = { '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end(PAGE); }
  const f = u.startsWith('/three/') ? path.join(THREE_DIR, u.slice(7)) : u.startsWith('/actifs/') ? path.join(ACTIFS, u.slice(8)) : u.startsWith('/objet/') ? path.join(path.dirname(OBJET), u.slice(7)) : u.startsWith('/realiste/') ? path.join(ICI, u.slice(10)) : path.join(FILM3D, u);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TY[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }); await new Promise((r) => srv.listen(0, '127.0.0.1', r));
const t0 = Date.now(), b = await chromium.launch({ executablePath: process.env.CHROME_EXE || undefined, args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-accelerated-2d-canvas'] }), p = await b.newPage();
let erreur = 0; p.on('pageerror', (e) => { erreur = 1; console.error('✘', e.message); }); p.on('console', (m) => { if (m.type() === 'error') { erreur = 1; console.error('✘', m.text()); } else if (m.text().startsWith('»')) console.log(m.text()); });
await p.goto(`http://127.0.0.1:${srv.address().port}/?o=${encodeURIComponent(path.basename(OBJET))}`); await p.waitForFunction(() => window.pret, null, { timeout: 120000 });
const finir = async (code) => { await b.close(); srv.close(); process.exit(code); };
if (await p.evaluate(() => window.pret) !== true) await finir(1);
if (arg.includes('--arbre')) { console.log(await p.evaluate(() => window.arbre())); await finir(0); }
const { json, morceaux, images } = await p.evaluate(() => window.lu());
let bin = Buffer.concat(morceaux.map((m) => Buffer.from(m, 'base64'))); if (json.leger) { const r = await (await import('./alleger.mjs')).alleger(json, bin, json.leger); bin = r.bin; console.log(`  allégé : ${r.avant} → ${r.apres} triangles`); }
fs.rmSync(path.join(OUT, 'images'), { recursive: true, force: true }); fs.mkdirSync(path.join(OUT, 'images'), { recursive: true }); fs.writeFileSync(path.join(OUT, 'brut.bin'), bin); fs.writeFileSync(path.join(OUT, 'brut.json'), JSON.stringify(json));
for (const [k, v] of Object.entries(images)) fs.writeFileSync(path.join(OUT, 'images', k + '.png'), Buffer.from(v, 'base64'));
const n = (l) => l.reduce((s, q) => s + q.i[1] / 3, 0); for (const [nom, q] of Object.entries(json.pieces)) console.log(`  ${nom.padEnd(12)} ${String(n(q.lots)).padStart(7)} triangles · ${q.lots.length} matières${q.repere ? '' : nom === 'decor' ? '' : '  (sans repère !)'}`);
console.log(`✔ exporté : ${n(Object.values(json.pieces).flatMap((q) => q.lots))} triangles, ${Object.keys(json.matieres).length} matières, ${Object.keys(images).length} images, ${((Date.now() - t0) / 1000).toFixed(1)} s → ${OUT}`); await finir(erreur);
