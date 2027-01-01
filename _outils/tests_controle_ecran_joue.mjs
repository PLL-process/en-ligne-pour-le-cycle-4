/* tests_controle_ecran_joue.mjs — le banc du contrôle « on joue l'écran avant de dire prêt » (règle d'or n°399).
 *
 * Il recopie une vraie séquence (3e_C4.1, la station) à côté d'elle, y remet un par un les défauts que la relecture
 * croisée a trouvés à la main le 31/12/2026 et le 01/01/2027, et lance le contrôle en ligne de commande, comme on le
 * lance vraiment (n°299). Un défaut remis doit sortir à 1, avec sa lettre ; la page intacte, à 0.
 *
 * Usage : node _outils/tests_controle_ecran_joue.mjs
 */
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url)), RACINE = path.dirname(ICI);
const SOURCE = path.join(RACINE, 'theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.1/sequence_3e_C4.1-C4.2_energie_station.html');
const COPIE = path.join(path.dirname(SOURCE), 'sequence_banc_399.html');
const html = fs.readFileSync(SOURCE, 'utf8');
const lancer = a => { const r = spawnSync(process.execPath, [path.join(ICI, 'controle_ecran_joue.mjs'), ...a], { encoding: 'utf8', cwd: RACINE, timeout: 180000 }); return { code: r.status, s: (r.stdout || '') + (r.stderr || '') }; };
/* la DERNIÈRE balise </body> : un script de la page en écrit une autre dans une chaîne */
const avantFin = b => t => { const i = t.lastIndexOf('</body>'); return t.slice(0, i) + b + t.slice(i); };
const style = c => avantFin(`<style>${c}</style>`);
const script = c => avantFin(`<script>${c}</script>`);
const change = (a, b) => t => { if (!t.includes(a)) throw new Error('repère absent de la page : ' + a); return t.replace(a, () => b); };
const cleReprise = (html.match(/"id": "rp2_1", "bon": "([^"]+)"/) || [])[1];

let n = 0; const echecs = [];
function dire(nom, ok, s) { n++; console.log(`${ok ? '✔' : '✘'} ${nom}`); if (!ok) { echecs.push(nom); console.log(s.split('\n').slice(0, 8).join('\n')); } }
function cas(nom, mute, code, motif, seance = 2, largeur = 390) {
  let r;
  try { fs.writeFileSync(COPIE, mute(html)); r = lancer([COPIE, '--largeurs', String(largeur), '--seance', String(seance)]); }
  catch (e) { r = { code: -1, s: String(e) }; }
  finally { fs.rmSync(COPIE, { force: true }); }
  dire(nom, r.code === code && motif.test(r.s), r.s);
}
try {
  cas('page intacte, téléphone : 0', t => t, 0, /[1-9]\d* questions jouées, 2 reprises/);
  cas('page intacte, ordinateur : 0', t => t, 0, /1280 px.*questions jouées/, 2, 1280);
  cas('J · une reprise dont la clé porte « &nbsp; » en toutes lettres', change(`"bon": "${cleReprise}"`, `"bon": "${cleReprise}&nbsp;"`), 1, /J · reprise S2 · 0 combinaison/);
  cas('nommée · une question dont la bonne réponse n\'existe plus', script(`document.querySelectorAll('#c3_2 input').forEach((e,i)=>e.value='faux '+i)`), 0, /à vérifier soi-même : .*c3_2/);
  cas('Q · la question cachée au moment de répondre', style('.lb-question,#c3_1 legend,#c3_1 .lb-reponse-question{display:none!important}'), 1, /Q · .*c3_1 : aucune question visible/);
  cas('Q · un long document entre la question et ses réponses', style('#c3_1 legend,.lb-question{margin-bottom:1500px!important}#c3_1 .lb-reponse-question{display:none!important}'), 1, /Q · .*c3_1 : \d+ px de la question/);
  cas('M · aucun message après « Vérifier »', style('.ms-retour{display:none!important}'), 1, /M · .*aucun message/);
  cas('M · le message loin des réponses', style('.ms-retour.encore{position:relative!important;top:2000px!important}'), 1, /M · .*message à \d+ px des réponses/);
  cas('S · un écran sans suite', style('#msSuiv,#msVerif{display:none!important}'), 1, /S · .*ni « Vérifier » ni « Suivant »/);
  cas('C · le menu Outils coupé au téléphone', style('#rt2-menu{display:block;}#rt2-menu[hidden]{display:none}#rt2-menu>*{width:600px!important;max-width:none!important}'), 1, /C · barre · menu « Outils » coupé/);
  cas('D · un écran qui défile de côté', style('body.ms::after{content:"";display:block;width:700px;height:2px}html,body{overflow-x:visible!important}'), 1, /D · .*défile de côté/);
  cas('E · une erreur JavaScript', script('nExistePas399()'), 1, /E · page · .*nExistePas399/);
  cas('en panne : une page sans mode mission', () => '<!DOCTYPE html><html lang="fr"><title>x</title><body><p>rien</p></body></html>', 2, /EN PANNE/);
  let r = lancer(['nexiste-pas.html']); dire('en panne : page introuvable', r.code === 2 && /introuvable/.test(r.s), r.s);
  r = lancer([]); dire('en panne : rien de demandé', r.code === 2, r.s);
} finally { fs.rmSync(COPIE, { force: true }); }
console.log(`\n${echecs.length ? '✘' : '✔'} ${n - echecs.length}/${n}`);
process.exit(echecs.length ? 1 : 0);
