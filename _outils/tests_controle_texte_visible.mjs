/* tests_controle_texte_visible.mjs — le banc de `controle_texte_visible.mjs`, sur des pages fabriquées.
 * Chaque refus vient d'un défaut réel du dépôt (24/12/2026) ; chaque accord, d'une fausse alerte rencontrée en l'écrivant.
 * Usage : node _outils/tests_controle_texte_visible.mjs · Sortie : 0 si tout passe, 1 sinon.
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { main } from './controle_texte_visible.mjs';

const page = (corps, style = '') => `<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Essai</title><style>
body{margin:0;background:#0a1b3d;color:#e4eaf5;font:16px sans-serif}${style}</style></head><body><p>Un texte clair sur fond foncé.</p>${corps}</body></html>`;

async function jouer(contenu) {
  const dossier = fs.mkdtempSync(path.join(os.tmpdir(), 'ctv-')), vrai = [console.log, console.error];
  let texte = '', code;
  if (contenu !== null) fs.writeFileSync(path.join(dossier, 'page.html'), contenu, 'utf8');
  console.log = console.error = (...a) => { texte += a.join(' ') + '\n'; };
  try { code = await main(false, [dossier], 1); } finally { [console.log, console.error] = vrai; fs.rmSync(dossier, { recursive: true, force: true }); }
  return { code, texte };
}

let n = 0; const echecs = [];
async function cas(titre, contenu, attendu, extrait = '') {
  n++;
  const { code, texte } = await jouer(contenu);
  if (code !== attendu) echecs.push(`${titre} : code ${code}, attendu ${attendu}\n     ${texte.trim().replace(/\n/g, '\n     ')}`);
  else if (extrait && !texte.includes(extrait)) echecs.push(`${titre} : « ${extrait} » absent du rapport\n     ${texte.trim().replace(/\n/g, '\n     ')}`);
}

/* ── ce qu'il refuse ── */
await cas('un lien au bleu du navigateur, sur bleu nuit', page('<a href="#">Ouvrir la synthèse élève</a>'), 1, 'Ouvrir la synthèse');
await cas('un bouton blanc sans fond, sur une page claire (« Plus lent »)', page('<section style="background:#fff;color:#111">Lis.<button style="background:transparent;border:0;color:#e4eaf5">Plus lent</button></section>'), 1, 'Plus lent');
await cas('un titre bleu pâle sur une carte orange', page('<div style="background:#ff9800;color:#111">Carte<h4 style="color:#cfe1ff">Brute force</h4></div>'), 1, 'Brute force');
await cas('le même défaut dans un volet fermé', page('<details><summary>Aide</summary><p style="color:#1a56b8">flèches bleues</p></details>'), 1, '(encore fermé)');
await cas('le même défaut dans une séance encore cachée', page('<section style="display:none"><p style="color:#1a56b8">flèches bleues</p></section>'), 1, '(encore fermé)');
await cas('un texte blanc qui finit sur du lilas (dégradé)', page('<button style="background:linear-gradient(90deg,#7a3fa0,#c68ef2);color:#fff">Parcours complet (30)</button>'), 1, 'Parcours complet');
await cas('un petit texte à 3,2:1', page('<p style="background:#fff;color:#8f8f8f">petit texte gris</p>'), 1, 'petit texte gris');
await cas('un texte pâli par une opacité', page('<div style="background:#fff;color:#333"><p style="opacity:.4">presque effacé</p></div>'), 1, 'presque effacé');
await cas('un mélange de couleurs (color-mix) trop proche du fond', page('<p style="color:color-mix(in srgb,#e4eaf5 20%,#0a1b3d)">mélangé</p>'), 1, 'mélangé');
await cas('un défaut du seul thème sombre', page('<p class="f">1 × 8</p>', 'html[data-theme="dark"] .f{background:#e7f0ff;color:#5cddb6}').replace('<html lang="fr">', '<html lang="fr" data-theme="light">'), 1, '(thème sombre)');
await cas('un dossier sans aucune page', null, 2, 'EN PANNE');

/* ── ce qu'il accepte ── */
await cas('un texte clair sur fond foncé', page('<p>Encore un.</p>'), 0, 'chaque texte');
await cas('un voile translucide posé sur un fond foncé', page('<div style="background:rgba(155,190,252,.06)"><p>Sous un voile.</p></div>'), 0);
await cas('un dégradé foncé aux deux bouts', page('<div style="background:linear-gradient(90deg,#1d4e89,#173666)"><p>Blanc, lisible partout.</p></div>'), 0);
await cas('un grand titre à 3,2:1', page('<h2 style="background:#fff;color:#8f8f8f;font-size:28px">Grand titre</h2>'), 0);
await cas('un bouton désactivé', page('<button disabled style="background:#fff;color:#ccc">Vérifier</button>'), 0);
await cas('un cadran peint par un dégradé conique : compté à part', page('<div style="background:conic-gradient(#1ab98b 90deg,#dce4ef 0)"><small style="color:#52657e">Note obtenue</small></div>'), 0, 'dégradé conique) : 1');
await cas('une couleur prise en pleine transition', page('<button class="t">Suite</button>', '.t{background:#1d4e89;color:#fff;animation:a 4s}@keyframes a{from{color:#1d4e89}to{color:#fff}}'), 0);
await cas('un mélange de couleurs qui se lit', page('<div style="background:color-mix(in srgb,#fff 90%,#0a1b3d)"><p style="color:#10233f">Encre sur papier.</p></div>'), 0);
await cas('un emoji et le texte d’un dessin', page('<span style="color:#0a1b3d">🔊</span><svg width="90" height="20"><text y="15" fill="#0a1b3d">dessin</text></svg>'), 0);

/* ── une page de renvoi (redirection au chargement) ne fait pas tomber les suivantes ── */
{
  n++;
  const dossier = fs.mkdtempSync(path.join(os.tmpdir(), 'ctv-')), vrai = console.log; let texte = '';
  fs.writeFileSync(path.join(dossier, 'a_ancienne.html'), '<!DOCTYPE html><meta http-equiv="refresh" content="0; url=b_nouvelle.html"><p style="color:#eee">Déplacée.</p>', 'utf8');
  fs.writeFileSync(path.join(dossier, 'b_nouvelle.html'), page('<p>Me voici.</p>'), 'utf8');
  console.log = (...a) => { texte += a.join(' ') + '\n'; };
  let code; try { code = await main(false, [dossier], 1); } finally { console.log = vrai; fs.rmSync(dossier, { recursive: true, force: true }); }
  if (code !== 0 || !texte.includes('renvoi, non mesurée(s) : 1')) echecs.push(`une page de renvoi : code ${code}\n     ${texte}`);
}

console.log(echecs.length ? '✘ ' + echecs.join('\n✘ ') : '');
console.log(`══ controle_texte_visible : ${n - echecs.length} / ${n} ══`);
process.exit(echecs.length ? 1 : 0);
