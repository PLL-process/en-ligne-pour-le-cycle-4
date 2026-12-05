// Image fixe d'un labo SimuLab piloté, pour le papier et pour une page sans script (n°176 : l'image est complète).
//   node _outils/simulab/tools/image_fixe.mjs <labo.html> <sortie.jpg> '<état JSON>' [largeur=1128]
// Le labo s'ouvre en mode ?pilote avec l'état donné ; le son est dessiné dans son état final (rendu fixe).
import { chromium } from 'playwright';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [page, sortie, etat, larg] = process.argv.slice(2);
if (!page || !sortie || !etat) { console.log('usage : image_fixe.mjs <labo.html> <sortie.jpg> \'<état JSON>\' [largeur]'); process.exit(2); }
const W = 1504, H = 728, L = Number(larg || 1128);
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: L / W });
const erreurs = []; p.on('pageerror', e => erreurs.push(e.message)); p.on('console', m => { if (m.type() === 'error') erreurs.push(m.text()); });
await p.goto(pathToFileURL(resolve(page)).href + '?pilote&etat=' + encodeURIComponent(etat));
await p.waitForFunction(() => window.READY === true, null, { timeout: 20000 });
await p.waitForTimeout(500);
await (await p.$('#stage')).screenshot({ path: resolve(sortie), type: 'jpeg', quality: 80 });
await b.close();
if (erreurs.length) { console.log('✘ erreurs : ' + erreurs.join(' | ')); process.exit(1); }
console.log('✔ ' + sortie);
