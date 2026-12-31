/* tests_controle_schemas.mjs — banc de controle_schemas.mjs (règle d'or n°315).
 * Des schémas fabriqués pour l'occasion, chacun avec UN défaut connu (ou aucun) ; le contrôle doit trouver
 * exactement ce défaut-là, et rien sur les schémas propres.
 * Usage : node _outils/tests_controle_schemas.mjs
 */
import fs from 'fs';
import os from 'os';
import path from 'path';
import { execFileSync } from 'child_process';
import { fileURLToPath } from 'url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'schemas-'));
const svg = (corps, h = 300) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 ${h}" font-family="sans-serif" font-size="14">
  <defs><marker id="m" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto" viewBox="0 0 10 10"><path d="M0 0L10 5L0 10z"/></marker></defs>
  <rect width="600" height="${h}" fill="#fff"/>${corps}</svg>`;
const cadre = (x, y, w, h, t) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="#eef" stroke="#336"/><text x="${x + 12}" y="${y + h / 2 + 5}">${t}</text>`;

const CAS = {
  propre: svg(cadre(20, 40, 160, 60, 'La station') + cadre(300, 40, 160, 60, 'Les usagers')
    + `<path d="M188 70 H 292" stroke="#336" stroke-width="2" fill="none" marker-end="url(#m)"/>`),
  contact: svg(cadre(20, 40, 160, 60, 'La station') + cadre(184, 40, 160, 60, 'Les usagers')),
  chevauchement: svg(cadre(20, 40, 160, 60, 'La station') + cadre(150, 80, 160, 60, 'Les usagers')),
  debordement: svg(cadre(20, 40, 120, 60, 'Un texte bien trop long pour sa boîte')),
  traversee: svg(cadre(20, 120, 140, 60, 'Départ') + cadre(230, 120, 140, 60, 'Obstacle') + cadre(440, 120, 140, 60, 'Arrivée')
    + `<path d="M168 150 H 432" stroke="#336" stroke-width="2" fill="none" marker-end="url(#m)"/>`),
  superposes: svg(`<text x="40" y="60">Premier texte ici</text><text x="46" y="62">Second texte là</text>`),
  tableau: svg(cadre(20, 40, 160, 40, 'Famille') + cadre(180, 40, 160, 40, 'Exemple') + cadre(20, 80, 160, 40, 'Usager') + cadre(180, 80, 160, 40, 'Le cycliste')),
  ecrasee: svg(`<style>text{font-size:13px}</style>` + cadre(20, 40, 260, 60, 'Titre').replace('<text ', '<text font-size="22" ')),
  pastille: svg(cadre(40, 40, 200, 60, 'Léa') + `<circle cx="40" cy="40" r="12" fill="#63c"/><text x="40" y="45" text-anchor="middle" fill="#fff">1</text>`),
  // un numéro collé à son titre (31/12/2026), puis le même à 14 unités
  numeroColle: svg(`<rect x="20" y="20" width="350" height="150" rx="8" fill="#eef" stroke="#336"/><circle cx="50" cy="50" r="16" fill="#63c"/><text x="50" y="55" text-anchor="middle" fill="#fff">1</text><text x="68" y="55">Le réseau du collège</text>`),
  numeroPose: svg(`<rect x="20" y="20" width="350" height="150" rx="8" fill="#eef" stroke="#336"/><circle cx="50" cy="50" r="16" fill="#63c"/><text x="50" y="55" text-anchor="middle" fill="#fff">1</text><text x="80" y="55">Le réseau du collège</text>`),
  inclus: svg(`<rect x="20" y="20" width="400" height="200" rx="12" fill="#eef" stroke="#336"/><text x="40" y="50">Le système</text>`
    + cadre(60, 80, 160, 60, 'Un composant')),
  // la charge (11/11/2026) : dix boîtes bien séparées — aucun défaut, mais un schéma chargé
  // (la seconde rangée est décalée : des boîtes posées, pas les cases d'un tableau)
  charge: svg(Array.from({ length: 10 }, (_, i) => cadre(20 + (i % 5) * 116 + (i >= 5 ? 14 : 0), 30 + Math.floor(i / 5) * 110, i >= 5 ? 80 : 90, 50, 'Boîte ' + (i + 1))).join('')),
  // neuf boîtes : au repère, pas au-dessus
  neuf: svg(Array.from({ length: 9 }, (_, i) => cadre(20 + (i % 5) * 116 + (i >= 5 ? 14 : 0), 30 + Math.floor(i / 5) * 110, i >= 5 ? 80 : 90, 50, 'Boîte ' + (i + 1))).join('')),
  // un tableau dessiné AVEC des gouttières, sans flèche : douze cases séparées de 10 unités
  tableauAere: svg(Array.from({ length: 12 }, (_, i) => cadre(20 + (i % 4) * 140, 30 + Math.floor(i / 4) * 60, 120, 44, 'Case ' + (i + 1))).join('')),
  // deux chaînes de trois blocs alignés, AVEC des flèches : six entités, pas un tableau
  chaines: svg([0, 1, 2].map(i => cadre(20 + i * 190, 40, 130, 50, 'Info ' + (i + 1)) + cadre(20 + i * 190, 170, 130, 50, 'Énergie ' + (i + 1))).join('')
    + [0, 1].map(i => `<path d="M${158 + i * 190} 65 H ${202 + i * 190}" stroke="#336" stroke-width="2" fill="none" marker-end="url(#m)"/><path d="M${158 + i * 190} 195 H ${202 + i * 190}" stroke="#336" stroke-width="2" fill="none" marker-end="url(#m)"/>`).join('')),
  // l'étiquette d'une flèche (15/11/2026) : collée à 3 unités de son trait, puis bien posée à 10 unités
  etiquetteCollee: svg(cadre(20, 120, 140, 60, 'Départ') + cadre(440, 120, 140, 60, 'Arrivée')
    + `<path d="M168 150 H 432" stroke="#336" stroke-width="2" fill="none" marker-end="url(#m)"/><text x="250" y="144">énergie</text>`),
  etiquettePosee: svg(cadre(20, 120, 140, 60, 'Départ') + cadre(440, 120, 140, 60, 'Arrivée')
    + `<path d="M168 150 H 432" stroke="#336" stroke-width="2" fill="none" marker-end="url(#m)"/><text x="250" y="136">énergie</text>`),
  // presque égaux (18/12/2026) : trois boîtes d'une même rangée, 160, 150 et 160 de large (6 % d'écart) ;
  // puis les mêmes franchement différentes (160, 110, 160) — un choix, rien à dire
  presqueEgaux: svg(cadre(20, 40, 160, 60, 'Acquérir') + cadre(220, 40, 150, 60, 'Traiter') + cadre(410, 40, 160, 60, 'Communiquer')),
  differents: svg(cadre(20, 40, 160, 60, 'Acquérir') + cadre(220, 40, 110, 60, 'Traiter') + cadre(410, 40, 160, 60, 'Communiquer')),
  // flèche courte (18/12/2026) : une flèche de 6 unités entre deux cadres à 16 unités — une pointe sans trait
  flecheCourte: svg(cadre(20, 120, 140, 60, 'Départ') + cadre(176, 120, 140, 60, 'Arrivée')
    + `<path d="M163 150 H 169" stroke="#336" stroke-width="2" fill="none" marker-end="url(#m)"/>`),
  // le « oui » d'un losange, dans le coin vide de sa boîte (24/12/2026) ; puis un texte trop long pour son losange
  losangeOui: svg(`<polygon points="120,60 220,110 120,160 20,110" fill="#eef" stroke="#336"/><text x="120" y="114" text-anchor="middle">Il pleut ?</text><text x="212" y="80">oui</text>` + cadre(260, 85, 130, 50, 'Fermer')),
  losangeTrop: svg(`<polygon points="120,60 220,110 120,160 20,110" fill="#eef" stroke="#336"/><text x="120" y="114" text-anchor="middle">Le vent dépasse-t-il cinquante kilomètres ?</text>`),
  // un tableau de douze cellules : douze cadres, aucune entité
  grandTableau: svg(Array.from({ length: 12 }, (_, i) => cadre(20 + (i % 4) * 130, 30 + Math.floor(i / 4) * 40, 130, 40, 'Case ' + (i + 1))).join('')),
};
for (const [n, s] of Object.entries(CAS)) fs.writeFileSync(path.join(tmp, `${n}.svg`), s);
const sortie = path.join(tmp, 'r.json');
try { execFileSync('node', [path.join(ICI, 'controle_schemas.mjs'), tmp, '--json', sortie, '--muet'], { stdio: 'pipe' }); } catch (e) { /* 1 = au moins un ✘ : attendu */ }
const R = Object.fromEntries(JSON.parse(fs.readFileSync(sortie, 'utf8')).map(r => [path.basename(r.schema, '.svg'), r]));
let ok = 0, ko = 0;
const t = (nom, c, d = '') => { if (c) ok++; else { ko++; console.log('  ✘', nom, d); } };
const types = n => R[n].defauts.filter(d => d.g === '✘').map(d => d.type);
t('schéma propre : aucun ✘, aucun ⚠', R.propre.score === 0, JSON.stringify(R.propre.defauts));
t('deux cadres à 4 unités : contact', types('contact').includes('contact'));
t('deux cadres qui se chevauchent : contact', types('chevauchement').includes('contact'));
t('texte plus long que sa boîte : débordement', types('debordement').includes('débordement'));
t('flèche qui passe dans un cadre : traversée', types('traversee').includes('traversée'));
t('flèche qui passe dans un cadre : le départ et l\'arrivée ne comptent pas', types('traversee').length === 2, JSON.stringify(R.traversee.defauts));
t('deux textes l\'un sur l\'autre : superposés', types('superposes').includes('superposés'));
t('cellules d\'un tableau bord contre bord : rien', R.tableau.croix === 0, JSON.stringify(R.tableau.defauts));
t('taille en attribut écrasée par la feuille de style : ⚠ écrasée', R.ecrasee.defauts.some(d => d.type === 'écrasée'));
t('une pastille sur le coin d\'un cadre : pas un contact', R.pastille.croix === 0, JSON.stringify(R.pastille.defauts));
t('un numéro sous son titre : ⚠ numéro collé, aucun ✘', R.numeroColle.defauts.some(d => d.type === 'numéro collé') && R.numeroColle.croix === 0, JSON.stringify(R.numeroColle.defauts));
t('FAUX COUPABLE — un numéro à 14 unités de son titre : rien', !R.numeroPose.defauts.some(d => d.type === 'numéro collé'), JSON.stringify(R.numeroPose.defauts));
t('un cadre dans un autre : pas un contact', R.inclus.croix === 0, JSON.stringify(R.inclus.defauts));
t('étiquette à 3 unités de sa flèche : ⚠ étiquette collée', R.etiquetteCollee.defauts.some(d => d.type === 'étiquette collée') && R.etiquetteCollee.croix === 0, JSON.stringify(R.etiquetteCollee.defauts));
t('étiquette à 10 unités de sa flèche : rien', R.etiquettePosee.score === 0, JSON.stringify(R.etiquettePosee.defauts));
t('trois boîtes alignées à 6 % près : ⚠ presque égaux, une paire, aucun ✘', R.presqueEgaux.defauts.filter(d => d.type === 'presque égaux').length === 1 && /2 paire/.test(R.presqueEgaux.defauts.find(d => d.type === 'presque égaux').detail) && R.presqueEgaux.croix === 0, JSON.stringify(R.presqueEgaux.defauts));
t('FAUX COUPABLE — trois boîtes franchement différentes : rien', R.differents.score === 0, JSON.stringify(R.differents.defauts));
t('une flèche de 6 unités : ⚠ flèche courte, aucun ✘', R.flecheCourte.defauts.some(d => d.type === 'flèche courte') && R.flecheCourte.croix === 0, JSON.stringify(R.flecheCourte.defauts));
t('FAUX COUPABLE — le « oui » posé dans le coin vide d\'un losange : aucun ✘', R.losangeOui.croix === 0, JSON.stringify(R.losangeOui.defauts));
t('un texte plus long que son losange : débordement', types('losangeTrop').includes('débordement'), JSON.stringify(R.losangeTrop.defauts));
t('les autres schémas propres ne portent ni presque égaux ni flèche courte', ['propre', 'traversee', 'chaines', 'charge', 'neuf', 'tableauAere', 'grandTableau'].every(n => !R[n].defauts.some(d => d.type === 'presque égaux' || d.type === 'flèche courte')), JSON.stringify(['propre', 'traversee', 'chaines', 'charge', 'neuf', 'tableauAere', 'grandTableau'].map(n => [n, R[n].defauts])));
// ── la charge : une mesure, jamais un défaut ──
t('schéma propre : 2 entités, 4 mots, pas chargé', R.propre.entites === 2 && R.propre.mots === 4 && R.propre.charge === false, JSON.stringify([R.propre.entites, R.propre.mots, R.propre.charge]));
t('dix boîtes séparées : 10 entités, chargé', R.charge.entites === 10 && R.charge.charge === true, JSON.stringify([R.charge.entites, R.charge.charge]));
t('dix boîtes séparées : chargé, mais score 0 — la charge n\'est pas un défaut', R.charge.score === 0, JSON.stringify(R.charge.defauts));
t('neuf boîtes : au repère, pas chargé', R.neuf.entites === 9 && R.neuf.charge === false, JSON.stringify([R.neuf.entites, R.neuf.charge]));
t('FAUX COUPABLE — un tableau de douze cellules : 0 entité, 12 cellules, pas chargé', R.grandTableau.entites === 0 && R.grandTableau.cellules === 12 && R.grandTableau.charge === false, JSON.stringify([R.grandTableau.entites, R.grandTableau.cellules]));
t('FAUX COUPABLE — un tableau à gouttières, sans flèche : 0 entité, 12 cellules', R.tableauAere.entites === 0 && R.tableauAere.cellules === 12 && R.tableauAere.croix === 0, JSON.stringify([R.tableauAere.entites, R.tableauAere.cellules, R.tableauAere.defauts]));
t('deux chaînes alignées AVEC des flèches : six entités, aucune cellule', R.chaines.entites === 6 && R.chaines.cellules === 0 && R.chaines.fleches === 4, JSON.stringify([R.chaines.entites, R.chaines.cellules, R.chaines.fleches]));
t('une pastille n\'est pas une entité', R.pastille.entites === 1, String(R.pastille.entites));
t('un cadre dans un autre : deux entités', R.inclus.entites === 2, String(R.inclus.entites));
{
  // --charge : la liste sort, la sortie du contrôle ne change pas (0 sur un dossier sans ✘)
  const seul = fs.mkdtempSync(path.join(os.tmpdir(), 'schemas-charge-'));
  fs.writeFileSync(path.join(seul, 'charge.svg'), CAS.charge);
  let code = 0, texte = '';
  try { texte = execFileSync('node', [path.join(ICI, 'controle_schemas.mjs'), seul, '--charge', '5', '--muet'], { encoding: 'utf8' }); } catch (e) { code = e.status; texte = String(e.stdout); }
  t('--charge : un schéma chargé sans ✘ sort à 0', code === 0, String(code));
  t('--charge : la liste nomme le schéma et le marque ▲', /▲\s+10 ·/.test(texte) && texte.includes('charge.svg'), texte);
  fs.rmSync(seul, { recursive: true, force: true });
}
{
  // data-illustration (audit du 15/11/2026, #721) : une illustration déclarée sort du score — dans un .svg comme dans
  // une page — et la sortie la nomme ; la même figure sans la déclaration reste refusée.
  const seul = fs.mkdtempSync(path.join(os.tmpdir(), 'schemas-illustration-'));
  const jouer = () => { try { return [0, execFileSync('node', [path.join(ICI, 'controle_schemas.mjs'), seul], { encoding: 'utf8' })]; } catch (e) { return [e.status, String(e.stdout)]; } };
  const declare = CAS.contact.replace('<svg ', '<svg data-illustration="essai : une frise, pas un schéma" ');
  fs.writeFileSync(path.join(seul, 'frise.svg'), declare);
  fs.writeFileSync(path.join(seul, 'page.html'), `<!doctype html><meta charset="utf-8"><body><figure>${declare}</figure></body>`);
  fs.writeFileSync(path.join(seul, 'propre.svg'), CAS.propre);   // un vrai schéma, mesuré : sans lui, rien n'est lu (sortie 2, n°299)
  let [code, texte] = jouer();
  t('data-illustration : un .svg et une page déclarés sortent du score (sortie 0)', code === 0, String(code) + ' ' + texte);
  t('data-illustration : la sortie nomme les 2 illustrations et leur raison', /2 illustration\(s\) déclarée\(s\)/.test(texte) && texte.includes('une frise, pas un schéma'), texte);
  fs.writeFileSync(path.join(seul, 'frise.svg'), CAS.contact);
  [code, texte] = jouer();
  t('sans data-illustration, la même figure reste un ✘ contact (sortie 1)', code === 1 && texte.includes('contact'), String(code));
  fs.rmSync(seul, { recursive: true, force: true });
}
fs.rmSync(tmp, { recursive: true, force: true });
console.log(`${ok} / ${ok + ko} tests réussis`);
process.exit(ko ? 1 : 0);
