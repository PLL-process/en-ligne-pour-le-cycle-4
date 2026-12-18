/**
 * Banc de `controle_lisibilite_dys.mjs` (mesure en essai, veille du 18/12/2026) : une page écrite ici qui porte les
 * cinq défauts (I1 italique sur une phrase, M1 phrase en capitales, J1 justifié, L1 interligne serré, S1 souligné
 * hors lien), une page propre qui porte les cas qu'il ne doit PAS compter (un mot en italique, un sigle, un lien
 * souligné, un commentaire de programme en italique, un titre court en capitales). Le banc prouve que la mesure
 * voit ce qu'elle dit voir, et rien d'autre (n°299).
 * Usage : node _outils/tests_controle_lisibilite_dys.mjs — sortie 0 si tout passe, 1 sinon.
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const dossier = fs.mkdtempSync(path.join(os.tmpdir(), 'banc-dys-'));
const PHRASE = 'Le capteur envoie son signal à la carte qui décide ensuite d\'allumer la lampe du couloir.';
const MAUVAISE = `<!doctype html><html lang="fr"><body>
<p style="font-style:italic">${PHRASE}</p>
<p style="text-transform:uppercase">${PHRASE}</p>
<p>LA CARTE ALLUME LA LAMPE quand il fait nuit.</p>
<p style="text-align:justify">${PHRASE} ${PHRASE} ${PHRASE}</p>
<p style="line-height:1.1;font-size:16px">${PHRASE} ${PHRASE} ${PHRASE}</p>
<p><span style="text-decoration:underline">Attention au piège suivant</span> : rien ne se passe sans courant.</p>
</body></html>`;
const BONNE = `<!doctype html><html lang="fr"><body>
<p>Le <em>préactionneur</em> distribue l'énergie. Le sigle DEL se lit tel quel. <a href="#x" style="text-decoration:underline">Voir le schéma</a>.</p>
<h2 style="text-transform:uppercase">Séance 2</h2>
<p style="text-transform:uppercase">Ce qu'il faut regarder ici</p>
<button style="text-decoration:underline">Voir un indice de plus</button>
<pre><code><span style="font-style:italic"># ce commentaire explique la ligne qui suit, comme dans un IDE Arduino</span>
int x = 0;</code></pre>
<p style="line-height:1.5">${PHRASE} ${PHRASE} ${PHRASE}</p>
<details><p style="font-style:italic">${PHRASE}</p></details>
</body></html>`;
fs.writeFileSync(path.join(dossier, 'sequence_mauvaise.html'), MAUVAISE);
fs.writeFileSync(path.join(dossier, 'sequence_bonne.html'), BONNE);

function lancer(...extra) {
  try { return { code: 0, out: execFileSync('node', [path.join(ICI, 'controle_lisibilite_dys.mjs'), ...extra], { encoding: 'utf8' }) }; }
  catch (e) { return { code: e.status, out: String(e.stdout) }; }
}

let echecs = 0;
const cas = (ok, libelle) => { console.log(ok ? '✔' : '✘', libelle); echecs += !ok; };
const m = lancer(path.join(dossier, 'sequence_mauvaise.html'), '--strict');
cas(m.code === 1, 'page à défauts : refusée avec --strict (sortie 1)');
cas(/I1 italique sur une phrase : 1/.test(m.out), 'I1 : la phrase en italique est vue, une fois');
cas(/M1 phrase en capitales : 2/.test(m.out), 'M1 : la phrase en text-transform et la phrase écrite en capitales sont vues');
cas(/J1 texte justifié : 1/.test(m.out), 'J1 : le paragraphe justifié est vu');
cas(/L1 interligne sous 1,3 : 1/.test(m.out), 'L1 : l\'interligne 1,1 est vu');
cas(/S1 souligné hors lien : 1/.test(m.out), 'S1 : le souligné hors lien est vu');
const m2 = lancer(path.join(dossier, 'sequence_mauvaise.html'));
cas(m2.code === 0 && /📏 mesure/.test(m2.out), 'page à défauts sans --strict : mesure, sortie 0');
const b = lancer(path.join(dossier, 'sequence_bonne.html'), '--strict');
cas(b.code === 0 && /✅/.test(b.out), 'page propre : un mot en italique, un sigle, une étiquette de cinq mots en capitales, un lien et un bouton soulignés, un commentaire de code, un details fermé ne comptent pas');
cas(/interligne médian des paragraphes 1\.5/.test(b.out), 'la médiane des interlignes est donnée (1,5)');
const vide = lancer(path.join(dossier, 'rien'));
cas(vide.code === 2, 'dossier sans page : EN PANNE, sortie 2');
fs.rmSync(dossier, { recursive: true, force: true });
console.log(`${10 - echecs}/10 cas passent`);
process.exit(echecs ? 1 : 0);
