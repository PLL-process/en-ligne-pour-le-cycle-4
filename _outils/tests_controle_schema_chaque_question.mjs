#!/usr/bin/env node
/**
 * Banc de `controle_schema_chaque_question.mjs` et du moteur du mode mission (n°331, à chaque question, 23/12/2026).
 * Des pages fabriquées, qui reçoivent le vrai bloc (`mode_mission/poser.py`) :
 *   serie     un schéma, puis trois questions : les trois écrans le montrent (avant le 23/12/2026, le premier seul) ;
 *   zones     une partie sans figure, puis un schéma et une deuxième partie de deux questions : les deux le montrent ;
 *   perdue    un schéma réservé à une autre question (`data-schema-pour`) : la question sans lui est refusée (P) ;
 *   designe   le même, réservé aux deux questions : plus rien à refuser ;
 *   nomme     « D'après le schéma… » et aucune figure dans l'activité : refusée (N) ;
 *   connait   une question qui ne nomme aucun document : rien ;
 *   dessin    des cases posées sur un dessin (bête à cornes) : la mise en page côte à côte n'y touche pas ;
 *   casse     les mêmes cases, sorties du dessin par une feuille de style : refusées (C) ;
 *   aide      la seule figure est dans une aide repliée : la question n'a rien perdu.
 * Et la panne : un chemin qui n'existe pas fait sortir à 2 (n°299).
 *   node _outils/tests_controle_schema_chaque_question.mjs     # 0 tout passe · 1 un contrôle échoue · 2 en panne
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const ICI = path.dirname(fileURLToPath(import.meta.url)), OUTIL = path.join(ICI, 'controle_schema_chaque_question.mjs');
try { await import('playwright'); } catch { console.log('⛔ EN PANNE : Playwright introuvable (n°299)'); process.exit(2); }
const D = fs.mkdtempSync(path.join(os.tmpdir(), 'schema-'));
const FIG = (a = '') => `<figure ${a}><svg viewBox="0 0 400 300" width="400" height="300" role="img" aria-label="Le montage"><rect width="400" height="300" fill="#246"/></svg></figure>`;
const Q = (n, t = 'Que fait cette pièce ?') => `<fieldset class="qcm-groupe" id="q${n}"><legend>${t} (${n})</legend><div><input type="radio" name="q${n}" id="q${n}a" value="a"><label for="q${n}a">a</label></div><div><input type="radio" name="q${n}" id="q${n}b" value="b"><label for="q${n}b">b</label></div></fieldset>`;
const DESSIN = (g) => `<div class="exo"><div class="ms-dessin" style="position:relative;width:400px"><svg viewBox="0 0 400 300" width="400" height="300" role="img" aria-label="La bête à cornes"><rect width="400" height="300" fill="#246"/></svg>${[1, 2].map((n) => `<select id="m${n}" aria-label="Case ${n}" style="position:absolute;left:${g}%;top:${n * 25}%;width:90px"><option value="">—</option><option value="a">a</option></select>`).join('')}</div>${V}</div>`;
const V = '<button class="btn" data-check="1">Vérifier</button><div class="feedback"></div>';
const page = (corps) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>t</title></head><body><main><h1>Essai</h1>
<div class="seance-tabs" role="tablist"><button class="seance-tab active" role="tab" data-panel="seance1">Séance 1</button></div>
<section class="seance-panel active" id="seance1"><section class="card"><h2>La pièce</h2><div class="activite" id="act1"><h3>Activité 1</h3><p class="consigne">Lis, puis réponds.</p>${corps}</div></section></section></main>
<script>var KEY="essai-331";</script></body></html>`;
const PAGES = {
  serie: page(`<p>Un texte.</p><div class="exo">${FIG()}${Q(1)}${Q(2)}${Q(3)}${V}</div>`),
  zones: page(`<div class="exo"><h4>a) Avant</h4>${Q(1)}${V}</div>${FIG()}<div class="exo"><h4>b) Après</h4>${Q(2)}${Q(3)}${V}</div>`),
  perdue: page(`<div class="exo">${FIG('data-schema-pour="q1"')}${Q(1)}${Q(2)}${V}</div>`),
  designe: page(`<div class="exo">${FIG('data-schema-pour="q1 q2"')}${Q(1)}${Q(2)}${V}</div>`),
  nomme: page(`<div class="exo">${Q(1, "D'après le schéma, que fait la pompe ?")}${V}</div>`),
  connait: page(`<div class="exo">${Q(1)}${V}</div>`),
  dessin: page(DESSIN(30)),
  casse: page(DESSIN(130)),
  aide: page(`<details class="aide1"><summary>Aide</summary>${FIG()}</details><div class="exo">${Q(1)}${V}</div>`),
};
const py = (f) => spawnSync('python3', [path.join(ICI, 'mode_mission', 'poser.py'), f], { encoding: 'utf-8' });
const joue = (n) => { const f = path.join(D, n + '.html'), j = path.join(D, n + '.json'); fs.writeFileSync(f, PAGES[n]); const pose = py(f);
  const r = spawnSync('node', [OUTIL, f, '--json', j], { encoding: 'utf-8' }); return { code: r.status, sortie: r.stdout + pose.stdout + pose.stderr, d: fs.existsSync(j) ? JSON.parse(fs.readFileSync(j, 'utf-8'))[0] : null }; };
let ok = 0, ko = 0; const dit = (c, t, x = '') => { c ? ok++ : ko++; console.log(`${c ? '✅' : '✘'} ${t}${c ? '' : ' — ' + x}`); };
const R = Object.fromEntries(Object.keys(PAGES).map((n) => [n, joue(n)])); const t = (n) => R[n].d ? R[n].d.refus.map((x) => x.type + x.id).join(',') : 'pas lu';
dit(R.serie.code === 0 && R.serie.d.questions === 3 && R.serie.d.avecFigure === 3, 'une série de trois questions montre trois fois son schéma', `${t('serie')} ${JSON.stringify(R.serie.d)} ${R.serie.sortie}`);
dit(R.zones.code === 0 && R.zones.d.avecFigure === 2, 'le schéma posé entre deux parties suit les deux questions de la seconde', `${t('zones')} ${JSON.stringify(R.zones.d)}`);
dit(R.perdue.code === 1 && t('perdue') === 'Pq2', 'une question privée du schéma de son activité est refusée (P)', t('perdue'));
dit(R.designe.code === 0 && R.designe.d.avecFigure === 2, '`data-schema-pour` montre le document aux questions qu\'il nomme', `${t('designe')} ${JSON.stringify(R.designe.d)}`);
dit(R.nomme.code === 1 && t('nomme') === 'Nq1', 'un schéma nommé et jamais montré est refusé (N)', t('nomme'));
dit(R.connait.code === 0 && R.connait.d.questions === 1, 'une question de connaissance ne demande rien', t('connait'));
dit(R.dessin.code === 0, 'des cases posées sur un dessin y restent', `${t('dessin')} ${R.dessin.sortie.slice(-300)}`);
dit(R.casse.code === 1 && R.casse.d.refus.some((x) => x.type === 'C'), 'une case sortie de son dessin est refusée (C)', t('casse'));
dit(R.aide.code === 0, 'une figure d\'aide repliée ne compte pas comme perdue', t('aide'));
dit(spawnSync('node', [OUTIL, path.join(D, 'absent.html')]).status === 2, 'un chemin absent fait sortir à 2');
fs.rmSync(D, { recursive: true, force: true });
console.log(`\n${ok} / ${ok + ko} contrôles passés`); process.exit(ko ? 1 : 0);
