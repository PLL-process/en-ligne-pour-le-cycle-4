/* banc_moteur.mjs — joue le moteur de recherche (recherche.js) sur les données engendrées, sans navigateur.
 * Appelé par banc_catalogue.py ; seul : node _outils/catalogue/banc_moteur.mjs [racine]
 * Sortie : une ligne JSON par requête { q, filtres, n, ms, premiers:[{t,u,n,c,y}], definitions, suggestions }.
 */
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.resolve(process.argv[2] || path.join(ICI, '..', '..'));
const DOSSIER = path.join(RACINE, '_ressources-communes', 'recherche');
const ctx = { window: {}, console, performance };
vm.createContext(ctx);
for (const f of ['catalogue.js', 'plein_texte.js', 'lexique.js', 'recherche.js']) {
  vm.runInContext(fs.readFileSync(path.join(DOSSIER, f), 'utf8'), ctx, { filename: f });
}
const M = ctx.window.RechercheCycle4;
const t0 = performance.now();
const cat = M.preparer(ctx.window.CATALOGUE_CYCLE4);
const pt = M.preparerPleinTexte(ctx.window.PLEIN_TEXTE_CYCLE4);
const preparation = performance.now() - t0;

const REQUETES = [
  ['énergie', {}], ['energie', {}], ['pieuvre', {}], ['Packet Tracer', {}], ['4e_C6.2', {}], ['C6', {}], ['c6.2 4e', {}],
  ['photo', {}], ['pont en H', {}], ['QCM réseau', {}], ['bête à cornes', {}], ['variables', {}], ['dé', {}],
  ['zzzzqx', {}], ['robot 3e', {}], ['vittascience blocs', {}], ['chaîne d\'énergie', {}], ['algorigramme', {}],
  ['capteur de température', {}], ['synthèse lampadaire', {}], ['mBot2', {}], ['développement durable', {}],
  ['', { niveau: '5e', type: 'qcm' }], ['', { comp: 'C9' }], ['', { niveau: '3e', comp: 'C4', type: 'sequence' }],
  ['tracer', {}], ['cahier des charges', { niveau: '4e' }], ['onshape', {}], ['binaire', {}], ['cycle de vie', {}]
];
console.log(JSON.stringify({ preparation_ms: +preparation.toFixed(1), ressources: cat.r.length, cle: cat.cle,
                             cle_plein_texte: pt && pt.cle, mots: pt ? pt._cles.length : 0 }));
for (const [q, f] of REQUETES) {
  const a = performance.now();
  const res = M.chercher(cat, pt, q, f);
  const ms = performance.now() - a;
  console.log(JSON.stringify({
    q, filtres: f, n: res.resultats.length, ms: +ms.toFixed(2),
    analyse: res.analyse,
    premiers: res.resultats.slice(0, 5).map(x => ({ t: x.r.t, u: x.r.u, n: x.r.n, c: x.r.c, y: x.r.type, g: x.r.groupe })),
    tous: res.resultats.map(x => ({ n: x.r.n, c: x.r.c, g: x.r.groupe })),
    definitions: M.definitions(ctx.window.LEXIQUE_CYCLE4, q, f.niveau || '').map(d => d.mot),
    suggestions: M.suggestions(cat, q, 6)
  }));
}
