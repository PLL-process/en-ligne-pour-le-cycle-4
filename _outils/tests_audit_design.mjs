/**
 * Banc de `audit_design.mjs` (21/12/2026). Deux pages témoins écrites dans un dossier temporaire : une propre, une qui
 * cumule les défauts mesurés. Sortie : 0 tout passe · 1 un cas échoue · 2 banc impossible (Playwright absent).
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const OUTIL = path.join(ICI, 'audit_design.mjs');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'audit_design_'));
const paragraphe = 'Le capteur mesure la lumière et la carte décide : si la valeur passe sous le seuil, elle allume la lampe, sinon elle attend la mesure suivante. '.repeat(3);

const PROPRE = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Propre</title>
<style>body{font:16px/1.6 system-ui;margin:0}main{max-width:640px;margin:0 auto;padding:16px}h1{font-size:28px}h2{font-size:22px}h3{font-size:18px}
button{min-width:48px;min-height:48px;font:inherit}a{color:#0645ad;text-decoration:underline}.card{padding:16px;margin:16px 0}</style></head>
<body><main><h1>Un titre</h1><div class="card"><h2>Une partie</h2><h3>Un point</h3><p>${paragraphe}</p><p>Lis <a href="#a">la fiche</a> avant.</p>
<button type="button">Vérifier ma réponse</button><p role="status"></p></div></main></body></html>`;

const FAUTIF = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Fautif</title>
<style>body{font:14px/1.2 Georgia;margin:0}main{padding:7px}h1{font-size:20px}h2{font-size:26px}h3{font-size:30px}.a{font-family:Arial}.b{font-family:Verdana}.c{font-family:'Courier New'}
button{width:20px;height:20px;border:0;padding:0}a{color:inherit;text-decoration:none}.card{padding:5px;margin:3px 0}
.s1{font-size:11px}.s2{font-size:12px}.s3{font-size:13px}.s4{font-size:15px}.s5{font-size:17px}.s6{font-size:19px}.s7{font-size:21px}.s8{font-size:23px}.s9{font-size:25px}</style></head>
<body><main><h1>Un</h1><h1>Deux</h1><div class="card">${'<button type="button">b</button>'.repeat(12)}<h2>Partie</h2><h3>Point</h3>
<p>${paragraphe}${paragraphe}</p><p>Lis <a href="#a">la fiche</a> avant.</p>
<p class="s1 a">x1 y1 z1 w1</p><p class="s2 b">x2 y2 z2 w2</p><p class="s3 c">x3 y3 z3 w3</p><p class="s4">x4 y4 z4 w4</p><p class="s5">x5 y5 z5 w5</p><p class="s6">x6 y6 z6 w6</p><p class="s7">x7 y7 z7 w7</p><p class="s8">x8 y8 z8 w8</p><p class="s9">x9 y9 z9 w9</p>
<button type="button"></button><button type="button">Vérifier</button>
</div></main></body></html>`;

fs.writeFileSync(path.join(tmp, 'sequence_propre.html'), PROPRE);
fs.writeFileSync(path.join(tmp, 'sequence_fautive.html'), FAUTIF);
const json = path.join(tmp, 'r.json');
const r = spawnSync(process.execPath, [OUTIL, tmp, '--json', json, '--muet'], { encoding: 'utf8' });
if (r.status === 2) { console.log('✘ banc impossible : ' + r.stdout.trim().slice(0, 200)); process.exit(2); }
const res = JSON.parse(fs.readFileSync(json, 'utf8')).pages;
const propre = res.find(p => p.fichier.endsWith('sequence_propre.html')).constats;
const fautif = res.find(p => p.fichier.endsWith('sequence_fautive.html')).constats;

let ok = 0, total = 0;
const cas = (titre, cond) => { total++; if (cond) ok++; console.log((cond ? '✅ ' : '✘ ') + titre); };
cas('sortie 0 en mesure, même avec des défauts', r.status === 0);
cas('page propre : aucun constat', Object.entries(propre).every(([k, v]) => k === 'D1' ? v <= 10 : !v));
cas('T1 corps sous 16 px', fautif.T1 && !propre.T1);
cas('T2 lignes de plus de 90 caractères au poste', fautif.T2 > 0 && propre.T2 === 0);
cas('T3 interligne sous 1,4', fautif.T3 > 0 && propre.T3 === 0);
cas('T4 plus de 8 tailles de police', fautif.T4 && !propre.T4);
cas('T5 plus de deux familles', fautif.T5 && !propre.T5);
cas('H1 deux h1', fautif.H1 && !propre.H1);
cas('H2 h3 plus gros que h2', fautif.H2 && !propre.H2);
cas('C1 cibles sous 44 px', fautif.C1 > 0 && propre.C1 === 0);
cas('M1 un bouton sans nom', fautif.M1 === 1 && propre.M1 === 0);
cas('L1 un lien de la couleur du texte sans souligné', fautif.L1 === 1 && propre.L1 === 0);
cas('S1 « Vérifier » sans zone d\'état', fautif.S1 && !propre.S1);
cas('D1 plus de 10 commandes au premier écran', fautif.D1 > 10 && propre.D1 <= 10);
cas('E1 espacements hors échelle', fautif.E1 > 0 && propre.E1 === 0);
const r2 = spawnSync(process.execPath, [OUTIL, tmp, '--muet', '--strict'], { encoding: 'utf8' });
cas('sortie 1 avec --strict', r2.status === 1);
const vide = path.join(tmp, 'vide'); fs.mkdirSync(vide);
const r3 = spawnSync(process.execPath, [OUTIL, vide, '--muet'], { encoding: 'utf8' });
cas('sortie 2 sans page lue (n°299)', r3.status === 2);
const pagePropre = path.join(tmp, 'sequence_propre.html');
const r4 = spawnSync(process.execPath, [OUTIL, '--json', pagePropre, '--muet'], { encoding: 'utf8' });
cas('--json suivi d\'une page : sortie 2, la page n\'est pas écrasée', r4.status === 2 && fs.readFileSync(pagePropre, 'utf8') === PROPRE);
fs.rmSync(tmp, { recursive: true, force: true });
console.log(`${ok === total ? '✅' : '✘'} banc : ${ok} / ${total} cas`);
process.exit(ok === total ? 0 : 1);
