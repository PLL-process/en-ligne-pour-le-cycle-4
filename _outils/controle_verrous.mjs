/* controle_verrous.mjs — un verrou ne s'ouvre que par un geste.
 *
 * LE CONSTAT QUI A DONNÉ CE CONTRÔLE
 * ----------------------------------
 * La règle d'or n°226 dit qu'un verrou expérientiel — `window.__exp` — ne doit
 * s'ouvrir que par un GESTE de l'élève, jamais au chargement de la page. Elle
 * était vérifiée à la main, page par page, quand quelqu'un y pensait.
 *
 * Le 31/08/2026, la séquence du lampadaire (`5e_C4.1`) a été mesurée pour la
 * première fois : `window.__exp` valait `{"jour":"eteint"}` **dès l'ouverture**.
 * Sa fonction d'affichage du simulateur était appelée à l'initialisation, et
 * elle enregistrait l'état affiché comme une expérience observée. Le verrou de
 * l'activité 3 en exige trois : il s'ouvrait donc d'un tiers tout seul. Le
 * rapport de tests du lot, écrit à la main, affirmait exactement le contraire.
 *
 * CE QUE CE CONTRÔLE FAIT
 * -----------------------
 * Il ouvre CHAQUE séquence et chaque TP du dépôt dans un navigateur neuf —
 * contexte vierge, aucun stockage hérité — et lit, juste après le chargement,
 * **toutes** les variables `window.__…` que la page s'est données. Toute valeur
 * **vraie** y est un verrou ouvert sans geste.
 *
 * Il ne lisait que `window.__exp` jusqu'au 31/08/2026. Or deux lots gardent leur
 * état d'expérience sous d'autres noms — `__sim` pour « SOS station », `__simOk`
 * et `__rerouteVu` pour « Internet jusqu'à Sainte-Luce » — et leurs verrous
 * échappaient donc entièrement à la mesure. Ne connaître qu'un nom, c'est ne
 * rien voir de ce qui s'appelle autrement (règle d'or n°269, prise par le nom
 * plutôt que par l'extension).
 *
 * CE QU'IL NE COMPTE PAS, ET POURQUOI
 * ------------------------------------
 * Une clé dont la valeur est un objet vide, un tableau vide ou `false` n'est
 * pas une observation : c'est un **casier déclaré d'avance** (`{"bench":{}}`,
 * `{"zoom":false}`). La distinguer d'un verrou ouvert évite de signaler du
 * correct, et un contrôle qui signale du faux finit ignoré (règle d'or n°248).
 *
 * Il ne lit pas non plus ce qu'une page fait APRÈS le chargement : qu'un verrou
 * s'ouvre au bon geste relève de la suite de tests du lot, pas d'ici.
 *
 * Usage :
 *   node _outils/controle_verrous.mjs           # rapport complet
 *   node _outils/controle_verrous.mjs --muet    # seulement les écarts
 * Sortie : 0 aucun verrou ne s'ouvre au chargement · 1 il y a des écarts ·
 *          2 le contrôle n'a RIEN PU VÉRIFIER (règle d'or n°299).
 */
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

/* `fileURLToPath`, et surtout pas `new URL(...).pathname` : sous Windows ce
   dernier rend « /C:/Users/… », dont la barre de tête fabrique un chemin à deux
   lettres de lecteur — « C:\C:\Users\… » — et le contrôle tombait sur
   `ENOENT: scandir` dès son premier `readdirSync`. Un outil décide où il
   travaille en comparant et en construisant des CHEMINS RÉELS, jamais des
   chaînes d'URL (règle d'or n°299, premier corollaire). */
const ICI = path.dirname(fileURLToPath(import.meta.url));
const DEPOT = path.dirname(ICI);
const ECARTES = /_archive-anciennes-versions|[/\\]\.git/;
const A_VERROUS = /^(sequence|tp|atelier)_.*\.html$/i;

/** Les `window.__…` qui ne SONT PAS des observations, et pourquoi.
 *
 *  Cette liste est déclarée, jamais devinée : sans elle, la taille de police de
 *  l'éditeur CodeLab (`__clFs = 14`) serait signalée comme un verrou ouvert, et
 *  un contrôle qui signale du correct finit ignoré (règle d'or n°248). Elle ne
 *  doit contenir que des états d'INTERFACE ou de VALIDATION — jamais la trace
 *  d'un geste. */
const PAS_DES_OBSERVATIONS = {
  __valid: 'les validations d\'activité : un résultat, pas une expérience',
  __clFs: 'la taille de police de l\'éditeur CodeLab — préférence d\'affichage',
  __clHlRange: 'les lignes surlignées par une consigne — affichage, pas trace',
  /* 25/11/2026 — 4e_C8.1 (la console de la jardinière, depuis le 22/11) range ses réponses attendues, calculées par le
     modèle, dans deux variables que ses bancs relisent. Ce sont des clés de correction, posées au chargement comme
     `const CHECKS` : aucun geste d'élève n'y est noté. Le contrôle sortait à 1 sur `main` depuis trois jours. */
  __bonnesSimu: 'les réponses attendues des questions sur la simulation — une clé de correction, pas une trace',
  __bonnesProtocole: 'les réponses attendues des questions sur le protocole — une clé de correction, pas une trace',
  /* 10/12/2026 — le bloc « réseau » de la règle d'or n°384 (`_outils/hors_ligne/poser.py`, 05/12) se déclare dans chaque
     page par `window.__horsLigne384 = true` : le témoin d'un bloc commun, pas un geste d'élève. Sans cette ligne, les
     121 pages à verrous sortaient à 1 depuis le 05/12 (vu par l'audit hebdomadaire du 10/12). */
  __horsLigne384: 'le témoin du bloc « réseau » (n°384), posé au chargement par le bloc commun — pas une trace',
  /* 18/12/2026 — l'infobulle des compétences (règle d'or n°388, `_outils/infobulle_competences/infobulle.js`, 11/12) se
     garde d'une double pose par `window.__infobulleComp = true` : le témoin d'un bloc commun, comme `__horsLigne384`.
     Le contrôle sortait à 1 sur 120 pages depuis le 11/12 (audit hebdomadaire du 18/12). */
  __infobulleComp: 'le témoin de l\'infobulle des compétences (n°388), posé au chargement par le bloc commun — pas une trace',
};

/** Toutes les pages susceptibles de porter un verrou expérientiel. */
function pages(dossier, acc = []) {
  for (const e of fs.readdirSync(dossier, { withFileTypes: true })) {
    const p = path.join(dossier, e.name);
    if (ECARTES.test(p)) continue;
    if (e.isDirectory()) pages(p, acc);
    else if (A_VERROUS.test(e.name)) acc.push(p);
  }
  return acc;
}

/** Une valeur qui vaut « j'ai observé quelque chose », par opposition à un casier vide. Un casier qui n'en contient que des
 *  vides est vide aussi (24/12/2026) : `{"modes":{},"reprise":0}` attend encore son premier geste. */
function estUneObservation(v) {
  if (v === null || v === undefined || v === false) return false;
  if (Array.isArray(v)) return v.some(estUneObservation) || (v.length > 0 && v.some((x) => typeof x !== 'object'));
  if (typeof v === 'object') return Object.values(v).some(estUneObservation);
  return Boolean(v);
}

/** Dans un sac de clés, les valeurs de DÉPART : posées par la page elle-même, elles ne disent rien d'un geste. Déclarées une
 *  par une, clé et valeur, avec leur raison : toute autre valeur de la même clé reste un verrou ouvert. */
const DE_DEPART = {
  '__exp.preuve45v2=true': 'la version de la preuve enregistrée (5e_C6.1) : elle efface une ancienne preuve, elle n\'en donne pas',
  '__sim.phase="constat"': 'la première étape du dépannage (3e_C5.1) : rien n\'est encore mesuré',
};

const muet = process.argv.includes('--muet');

/** Un contrôle qui n'a rien vérifié n'est pas vert, il est en panne : il le dit
 *  sur la sortie d'erreur — donc visible sous `--muet` — et il sort à 2
 *  (règle d'or n°299). Les trois pannes possibles ici : la racine est
 *  introuvable, elle ne porte aucune page à verrous, ou le navigateur ne
 *  démarre pas. Dans les trois cas l'ancienne version sortait à 0. */
const premiereLigne = (e) => String(e && e.message).split(/\r?\n/)[0].slice(0, 90);

function enPanne(raison) {
  console.error(`⛔ EN PANNE — ${raison}`);
  console.error("     Ce contrôle n'a RIEN vérifié ; ne le lisez pas comme un succès (règle d'or n°299).");
  process.exit(2);
}

let liste;
try {
  liste = pages(DEPOT);
} catch (e) {
  enPanne(`racine impossible à parcourir (${DEPOT}) : ${premiereLigne(e)}`);
}
if (!liste.length) {
  enPanne(`aucune page à verrous sous ${DEPOT} `
    + `(attendu : sequence_*.html, tp_*.html, atelier_*.html)`);
}

let navigateur;
try {
  navigateur = await chromium.launch();
} catch (e) {
  enPanne(`le navigateur ne démarre pas : ${premiereLigne(e)}`);
}
const ecarts = [];
let casiers = 0, sansVerrou = 0, illisibles = 0;

for (const f of liste) {
  const ctx = await navigateur.newContext();      // contexte NEUF : aucun stockage hérité
  const p = await ctx.newPage();
  try {
    await p.goto(pathToFileURL(f).href, { waitUntil: 'load' });
    await p.waitForTimeout(160);
    /* Toutes les variables que la page s'est données, aplaties en couples
       « nom (ou nom.clé) → valeur » : `__exp` est un sac de clés, les autres
       sont des drapeaux nus. Les deux se lisent de la même façon. */
    const etat = await p.evaluate((ignores) => {
      const out = {};
      for (const nom of Object.getOwnPropertyNames(window)) {
        if (!nom.startsWith('__') || ignores.includes(nom)) continue;
        const v = window[nom];
        if (v && typeof v === 'object' && !Array.isArray(v)) {
          for (const [k, w] of Object.entries(v)) out[nom + '.' + k] = w;
          if (!Object.keys(v).length) out[nom] = v;
        } else out[nom] = v;
      }
      return out;
    }, Object.keys(PAS_DES_OBSERVATIONS));
    const cles = Object.keys(etat);
    if (!cles.length) { sansVerrou++; }
    else {
      const ouverts = Object.entries(etat).filter(([k, v]) => estUneObservation(v) && !DE_DEPART[`${k}=${JSON.stringify(v)}`]);
      if (ouverts.length === 0) casiers += cles.length;
      else ecarts.push({ f: path.relative(DEPOT, f), ouverts });
    }
  } catch (e) {
    illisibles++;
    ecarts.push({ f: path.relative(DEPOT, f), erreur: premiereLigne(e) });
  }
  await ctx.close();
}
await navigateur.close();

/* Des pages listees mais AUCUNE ouverte : le contrôle n'a rien vu. Les pages
   illisibles, elles, sont deja des ecarts — c'est un refus, pas une panne. */
if (illisibles === liste.length && liste.length) {
  enPanne(`${liste.length} page(s) listée(s), aucune n'a pu être ouverte`);
}

if (!muet) {
  console.log(`${liste.length} page(s) à verrous ouvertes dans un contexte neuf · `
    + `${sansVerrou} sans aucun état window.__… · ${casiers} casier(s) vide(s) déclaré(s) d'avance`);
  console.log('     Écartés par déclaration : '
    + Object.entries({ ...PAS_DES_OBSERVATIONS, ...DE_DEPART }).map(([k, r]) => `${k} (${r})`).join(' · '));
  console.log('     NON LU : ce qu\'une page fait APRÈS le chargement — qu\'un verrou s\'ouvre\n'
    + '     au bon geste relève de la suite de tests du lot.');
}

if (ecarts.length) {
  console.log(`\n⛔ ${ecarts.length} page(s) ouvrent un verrou AU CHARGEMENT (règle n°226) :`);
  for (const e of ecarts) {
    if (e.erreur) { console.log(`  ${e.f}\n     illisible : ${e.erreur}`); continue; }
    console.log(`  ${e.f}\n     ` + e.ouverts.map(([k, v]) => `${k} = ${JSON.stringify(v)}`).join(' · '));
  }
  console.log('\n     Un verrou ne s\'ouvre que par un GESTE. Une fonction d\'affichage appelée\n'
    + '     à l\'initialisation ne doit pas enregistrer ce qu\'elle affiche.');
  process.exit(1);
}
console.log('✅ aucun verrou expérientiel ouvert au chargement');
process.exit(0);
