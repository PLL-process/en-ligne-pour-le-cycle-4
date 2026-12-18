#!/usr/bin/env node
/* Suite de tests Playwright — lot 5e_C7.1 « Mini-projet : le voyant du hall » (arc « jardin connecté » de 4e).

   Écrite le 26 août 2026 à l'occasion de l'harmonisation du lot. Elle simule la
   séquence comme un élève et ne déclare que ce qu'elle exécute.

   Règle d'or n°136 : chaque dispositif est vérifié par la MESURE de son effet —
   un nombre —, jamais par la présence de ses commandes. Un contrôle dont le
   résultat attendu est « oui » plutôt qu'un nombre ne contrôle rien.

   Usage : node tests_5e_C7.mjs [dossier_du_lot] [dossier_captures]                 */
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { execSync } from "node:child_process";
import { eprouverEditeurs, eprouverPose, executerBloc, eprouverBanc, eprouverRejouer } from "../../../../_ressources-communes/editeur-python/eprouver_exercices.mjs";
import { pathToFileURL } from 'node:url';

let chromium;
try { ({ chromium } = await import("playwright")); }
catch {
  const racineGlobale = execSync("npm root -g").toString().trim();
  ({ chromium } = createRequire(import.meta.url)(path.join(racineGlobale, "playwright", "index.js")));
}

/* Règle d'or n°300 (révision du 15/11/2026) : les questions de la page sont des groupes de boutons radio
   (fieldset.qcm-groupe) qui portent leur valeur. selectOption et inputValue visant un groupe cochent ou lisent la
   proposition de cette valeur (ou de ce libellé). Un choix par rang ({index: n}) suit l'ordre d'origine de la liste
   (ORIGINE, l'option 0 étant « — choisir — ») : le mélange des propositions a changé leur place. Rien d'autre ne change. */
const ORIGINE = {
  be_1: ["— choisir —", "un besoin : quelqu'un a un problème à résoudre", "une envie de faire joli", "une mode", "je ne sais pas encore"],
  be_2: ["— choisir —", "on l'essaie en suivant un protocole écrit", "on le regarde et on devine", "on demande au professeur", "je ne sais pas encore"],
  be_3: ["— choisir —", "une condition — elle décide entre deux cas", "un calcul", "le nom d'un composant", "je ne sais pas encore"]
};
function _groupesRadio(page){
  const estGroupe = s => page.evaluate(s => { const e = document.querySelector(s); return !!(e && e.tagName === 'FIELDSET' && e.classList.contains('qcm-groupe')); }, s);
  const origIV = page.inputValue.bind(page);
  page.inputValue = async (sel, ...reste) => (typeof sel === 'string' && await estGroupe(sel))
    ? page.evaluate(s => document.querySelector(s).value, sel) : origIV(sel, ...reste);
  const orig = page.selectOption.bind(page);
  page.selectOption = async (sel, val, ...reste) => {
    if (!(typeof sel === 'string' && await estGroupe(sel))) return orig(sel, val, ...reste);
    let v = (val && typeof val === 'object') ? val : { value: String(val), label: String(val) };
    if (v.index !== undefined) { const txt = (ORIGINE[sel.replace(/^#/, '')] || [])[v.index]; if (!txt) throw new Error('rang ' + v.index + ' inconnu pour ' + sel); v = { value: txt, label: txt }; }
    const ok = await page.evaluate(([s, v]) => {
      const e = document.querySelector(s); const inputs = [...e.querySelectorAll('input[type=radio]')];
      const lib = i => ((e.querySelector('label[for="' + i.id + '"]') || {}).textContent || '').trim();
      const c = inputs.find(i => i.value === v.value) || inputs.find(i => lib(i) === v.label);
      if (!c) return false;
      c.checked = true; c.dispatchEvent(new Event('input', {bubbles: true})); c.dispatchEvent(new Event('change', {bubbles: true})); return true;
    }, [sel, v]);
    if (!ok) throw new Error('aucune proposition « ' + JSON.stringify(v) + ' » dans ' + sel);
  };
  return page;
}


/* n°300 (audit du 18/12/2026) : les cases 4 et 5 des algorigrammes se complètent par des groupes de boutons radio
   (`.choix-radios`), plus par des listes déroulantes. `cocher` coche la proposition de cette valeur et prévient la page
   (événement change), `valeurDe` lit la valeur cochée ('' si rien) : ce que faisaient selectOption et inputValue. */
const cocher = (p, sel, v) => p.evaluate(([s, v]) => {
  const g = document.querySelector(s); const i = g && [...g.querySelectorAll('input[type=radio]')].find(x => x.value === v);
  if (!i) throw new Error('aucune proposition ' + v + ' dans ' + s);
  i.checked = true; i.dispatchEvent(new Event('input', {bubbles: true})); i.dispatchEvent(new Event('change', {bubbles: true}));
}, [sel, v]);
const valeurDe = (p, sel) => p.evaluate(s => { const i = document.querySelector(s + ' input[type=radio]:checked'); return i ? i.value : ''; }, sel);
/* ── ce qui change d'un lot à l'autre ── */
const CFG = {
  seq: "sequence_5e_C7_mini-projet-objet.html",
  qcm: "qcm_5e_C7_mini-projet.html",
  cle: "seq_5e_C7_mini_projet",
  captures: "/tmp/captures_5eC7",
  etayages: 2,
  formulations: [
    "Suivre un processus de conception et de réalisation dans une durée, avec des tâches identifiées.",
    "Vérifier le comportement et les performances d'un objet technique en suivant un protocole fourni.",
    "Réaliser et mettre au point un programme simple commandant un OST"
  ],
  essaisBanc: null,
  reponsesAct0: null
};

const LOT = path.resolve(process.argv[2] || ".");
const CAP = path.resolve(process.argv[3] || CFG.captures);
fs.mkdirSync(CAP, { recursive: true });

const resultats = [];
let nCap = 0;
function ok(nom, cond, detail = "") {
  resultats.push({ nom, ok: !!cond, detail });
  console.log((cond ? "✅" : "❌") + " " + nom + (detail ? " — " + detail : ""));
  if (!cond) process.exitCode = 1;
}
async function shot(page, nom, selecteur) {
  nCap++;
  const f = path.join(CAP, String(nCap).padStart(2, "0") + "_" + nom + ".png");
  if (selecteur) { try { await page.locator(selecteur).scrollIntoViewIfNeeded(); await page.waitForTimeout(120); } catch {} }
  await page.screenshot({ path: f, fullPage: false });
}
const url = f => pathToFileURL(path.join(LOT, f)).href;

function verifLiens() {
  const htmls = [];
  (function walk(d) {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      const p = path.join(d, e.name);
      if (e.isDirectory()) walk(p); else if (e.name.endsWith(".html")) htmls.push(p);
    }
  })(LOT);
  const casses = [];
  for (const h of htmls) {
    const src = fs.readFileSync(h, "utf8");
    for (const m of src.matchAll(/(?:href|src|data)="([^"#]+)"/g)) {
      const cible = m[1];
      if (/^(https?:|mailto:|data:|javascript:)/.test(cible)) continue;
      const abs = path.resolve(path.dirname(h), decodeURI(cible));
      if (!fs.existsSync(abs)) casses.push(path.basename(h) + " → " + cible);
    }
  }
  ok("liens locaux : zéro lien cassé dans le lot", casses.length === 0,
     casses.join(" · ") || (htmls.length + " HTML parcourus"));
}

const nav = await chromium.launch();
async function ouvrir(ctx, fichier) {
  const page = _groupesRadio(await ctx.newPage());
  const erreurs = [];
  page.on("pageerror", e => erreurs.push(String(e)));
  page.on("console", m => { if (m.type() === "error" && !/net::|ERR_/.test(m.text())) erreurs.push(m.text()); });
  await page.goto(url(fichier));
  await page.waitForTimeout(400);
  return { page, erreurs };
}

/* ═══════════════════ 1. La séquence ═══════════════════ */
const ctx = await nav.newContext({ viewport: { width: 1280, height: 900 } });
const { page, erreurs } = await ouvrir(ctx, CFG.seq);
await shot(page, "sequence_chargee");
ok("séquence : chargement file:// sans erreur JS", erreurs.length === 0, erreurs.slice(0, 3).join(" | "));

/* — n°23 : le cadre horaire est reconnaissable, et il tient — */
{
  /* depuis le passage à onglets (vague n°311, 04/11/2026), les durées vivent dans trois panneaux dont deux sont repliés :
     on lit le texte entier de la page, pas seulement ce qui est à l'écran (comme le pilote 4e_C8.1) */
  const txt = await page.evaluate(() => document.body.textContent);
  const cadre = txt.match(/(\d+)\s*séances?\s+de\s+(\d+)\s*min/i);
  const parts = [...txt.matchAll(/~\s*(\d+)\s*min/g)].map(m => parseInt(m[1], 10));
  const total = parts.reduce((a, b) => a + b, 0);
  ok("n°23 : la page annonce un cadre « N séances de M min »", !!cadre, cadre ? cadre[0] : "absent");
  /* 5 durées pour 6 vérificateurs : l'activité 1 en porte deux (le diagramme,
     puis le planning) — elles partagent le même créneau annoncé. */
  ok("n°23 : les durées d'activité sont à la convention ~n min", parts.length >= 5, parts.join(" + "));
  const dispo = cadre ? parseInt(cadre[1], 10) * parseInt(cadre[2], 10) : 0;
  ok("n°23 : le total tient dans le cadre annoncé, marge comprise",
     total + 10 <= dispo, total + " min pour " + dispo + " disponibles");
}

/* — n°26 : le billet d'entrée, hors progression — */
{
  await page.selectOption("#be_1", { index: 1 });
  await page.selectOption("#be_2", { index: 1 });
  await page.selectOption("#be_3", { index: 1 });
  await page.click("#btnBillet");
  await page.waitForTimeout(150);
  const fb = (await page.locator("#fbBillet").textContent()) || "";
  ok("n°26 : le billet d'entrée rend un feedback", /3 \/ 3/.test(fb), fb.slice(0, 55));
  ok("n°26 : le billet se déclare hors progression", /ne compte pas dans ta progression/.test(fb));
  ok("n°26 : la progression reste à 0 après le billet",
     /^0 \//.test((await page.locator("#progTxt").textContent()).trim()));
  await shot(page, "billet_entree", "#billet");
}

/* — n°29 : le mode essentiel masque un nombre MESURÉ de blocs — */
{
  // n°298 (vague du thème 3, 26/10/2026) : la carte de référentiel a quitté la page élève ; le témoin du mode
  // essentiel est désormais le nombre de corrections visibles.
  const visibleAvant = await page.evaluate(() => [...document.querySelectorAll("details.correction")].filter(e => e.offsetParent !== null).length);
  await page.click("#btnEssentiel");
  await page.waitForTimeout(150);
  const visibleApres = await page.evaluate(() => [...document.querySelectorAll("details.correction")].filter(e => e.offsetParent !== null).length);
  ok("n°29 : le mode essentiel masque les corrections, et la page n'a plus de carte de référentiel (n°298)",
     visibleAvant > 0 && visibleApres === 0 && (await page.locator(".referentiel-card").count()) === 0,
     visibleAvant + " → " + visibleApres);
  const total = await page.locator("details.correction").count();
  const cachees = await page.evaluate(() =>
    [...document.querySelectorAll("details.correction")].filter(e => e.offsetParent === null).length);
  ok("n°29 : les corrections sont masquées, toutes", total > 0 && cachees === total, cachees + "/" + total);
  await shot(page, "mode_essentiel");
  await page.click("#btnEssentiel");
  await page.waitForTimeout(120);
  ok("n°29 : un second clic rétablit l'affichage complet",
     (await page.evaluate(() => [...document.querySelectorAll("details.correction")].filter(e => e.offsetParent !== null).length)) > 0);
}

/* Algorigrammes : l'élève doit trouver et utiliser le document, y compris au téléphone. */
{
  const c = await nav.newContext({ viewport: { width: 390, height: 844 }, offline: true });
  const p = await c.newPage();
  const erreurs = [];
  p.on("pageerror", e => erreurs.push(String(e)));
  await p.goto(url(CFG.seq) + "#s1");
  await p.locator("#simBtn").click();
  const occupe = await p.locator("#simCouleur").textContent();
  await p.locator("#simBtn").click();
  ok("séance 1 : le simulateur nomme les deux couleurs, sans dépendre de la couleur du point",
     occupe === "rouge" && await p.locator("#simCouleur").textContent() === "verte");
  await p.goto(url(CFG.seq) + "#s2");
  const lien = p.locator('#s2 .seance-tete a[href="#algorigramme-hall"]');
  ok("act. 3a : accès direct depuis le plan de séance", await lien.isVisible());
  if (await lien.count()) await lien.click();
  const svg = p.locator("#rgt-diagram");
  ok("act. 3a : dessin visible et d'au moins 300 px à 390 px", await svg.count() === 1 && await svg.isVisible() && (await svg.boundingBox()).width >= 300);
  if (await svg.count()) {
    const oui = p.locator("#rgtCommandeOui"), non = p.locator("#rgtCommandeNon");
    await cocher(p, "#rgtCommandeOui", "vert"); await cocher(p, "#rgtCommandeNon", "rouge");
    await p.locator('[data-rgt-case="occupee"]').click();
    await p.locator('[data-rgt-run]').click();
    ok("act. 3a : un choix faux est exécuté puis expliqué", /verte/.test(await p.locator("[data-rgt-result]").textContent()) &&
      /ne respecte pas/.test(await p.locator("[data-rgt-feedback]").textContent()));
    await p.locator('[data-rgt-slot="oui"]').press("Enter");
    await p.locator('[data-rgt-choice="rouge"]').click();
    await cocher(p, "#rgtCommandeNon", "vert");
    await p.reload();
    ok("act. 3a : commandes et dessin relus après rechargement", await valeurDe(p, "#rgtCommandeOui") === "rouge" &&
      await valeurDe(p, "#rgtCommandeNon") === "vert" && /verte/.test(await svg.locator('[data-rgt-label="non"]').textContent()));
    await p.locator('[data-rgt-run]').click();
    ok("act. 3a : branche Non verte après rechargement", /verte/.test(await p.locator("[data-rgt-result]").textContent()));
    await p.locator('[data-rgt-case="occupee"]').click();
    await p.locator('[data-rgt-run]').click();
    ok("act. 3a : branche Oui rouge et retour vers le capteur", /rouge/.test(await p.locator("[data-rgt-result]").textContent()) &&
       /capteur sera relu/.test(await p.locator("[data-rgt-trace]").textContent()));
    const reglages = p.locator(".entete-bascule");
    if (await reglages.isVisible() && await reglages.getAttribute("aria-expanded") === "false") await reglages.click();
    await p.locator('button[data-choix="c"]').click();
    ok("act. 3a : schéma visible dans le parcours papier à l’écran", await svg.isVisible());
    await p.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
    await p.emulateMedia({media:"print"});
    ok("act. 3a : le diagramme reste visible sur papier, commandes non dévoilées", await svg.isVisible() &&
       await p.locator("#rgt-diagram [data-rgt-label]").first().evaluate(n => getComputedStyle(n).display === "none") && await p.locator("#rgtCommandeOui").isHidden());
    await p.emulateMedia({media:"screen"});
    await p.evaluate(() => window.dispatchEvent(new Event("afterprint")));
    await p.goto(url(CFG.seq) + "#programme-hall");
    const pythonSchema = p.locator("#rgt-python-schema svg");
    ok("3b : le diagramme est affiché avant le champ pseudo-code", await pythonSchema.count() === 1 && await pythonSchema.isVisible() &&
       await p.locator("#rgt-python-schema").evaluate(n => Boolean(n.compareDocumentPosition(document.querySelector("#prog")) & Node.DOCUMENT_POSITION_FOLLOWING)));
    if (await pythonSchema.count()) {
      ok("3b : le dessin reprend les choix de 3a", /LED rouge/.test(await pythonSchema.locator('[data-rgt-label="oui"]').textContent()));
      await cocher(p, '#rgt-python-schema [data-rgt-miroir="oui"]', "vert");
      ok("3b : modifier le schéma synchronise la même commande en 3a", await valeurDe(p, "#rgtCommandeOui") === "vert" &&
         /LED verte/.test(await pythonSchema.locator('[data-rgt-label="oui"]').textContent()));
      await p.reload();
      ok("3b : le schéma synchronisé est restauré après rechargement", /LED verte/.test(await pythonSchema.locator('[data-rgt-label="oui"]').textContent()));
    }

  }
  await p.goto(url(CFG.seq) + "#reinvestissement");
  const livre = p.locator("#rgt-livre-schema svg");
  ok("séance 3 : le schéma à compléter précède la réponse et ne révèle pas les couleurs", await livre.count() === 1 &&
     await livre.isVisible() && await livre.locator("[data-rgt-label]").allTextContents().then(x=>x.every(t=>/À compléter/.test(t))) &&
     await p.locator("#rgt-livre-schema").evaluate(n => Boolean(n.compareDocumentPosition(document.querySelector("#reinv")) & Node.DOCUMENT_POSITION_FOLLOWING)));
  if (await livre.count()) {
    await cocher(p, "#rgtLivreOui", "rouge");
    await cocher(p, "#rgtLivreNon", "vert");
    await p.locator('[data-rgt-livre-essai="oui"]').click();
    ok("séance 3 : le banc exécute la commande fausse choisie", /rouge/.test(await p.locator("#rgtLivreRetour").textContent()) &&
       /ne respecte pas/.test(await p.locator("#rgtLivreRetour").textContent()));
    await cocher(p, "#rgtLivreOui", "vert");
    await cocher(p, "#rgtLivreNon", "rouge");
    await p.reload();
    await p.locator('[data-rgt-livre-essai="non"]').click();
    ok("séance 3 : le tracé du livre absent suit le choix sauvegardé", /rouge/.test(await p.locator("#rgtLivreRetour").textContent()) &&
       /respecte le besoin/.test(await p.locator("#rgtLivreRetour").textContent()) &&
       await livre.locator('[data-rgt-part="e-non"]').evaluate(n=>n.classList.contains("rgt-active")));
  }
  const corrige = p.locator("#rang-livre-diagramme");
  ok("séance 3 : le corrigé du nouveau cas contient un algorigramme masqué avant essai", await corrige.count() === 1 && await corrige.isHidden());
  if (await corrige.count()) {
    await p.locator("#reinvestissement .correction summary").click();
    ok("séance 3 : le corrigé associe Oui à vert et Non à rouge", await corrige.isVisible() &&
       /LED verte/.test(await corrige.locator('[data-rgt-part="oui"]').textContent()) &&
       /LED rouge/.test(await corrige.locator('[data-rgt-part="non"]').textContent()));
  }
  if (await livre.count()) {
    await p.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
    await p.emulateMedia({media:"print"});
    ok("séance 3 : sur papier, le schéma à compléter est présent sans solution", await livre.isVisible() &&
       await livre.locator("[data-rgt-label]").first().evaluate(n=>getComputedStyle(n).display === "none"));
    await p.emulateMedia({media:"screen"});
    await p.evaluate(() => window.dispatchEvent(new Event("afterprint")));
  }
  ok("algorigrammes : aucune erreur JavaScript hors ligne", erreurs.length === 0, erreurs.join(" · "));
  await c.close();
}

/* — n°30 : le tableau de bord — */
{
  const n = await page.locator("#tachesBandeau .tache").count();
  ok("n°30 : le tableau de bord liste les 6 activités", n === 6, n + " tâches");
  ok("n°30 : aucune tâche cochée en début de parcours",
     (await page.locator("#tachesBandeau .tache.fait").count()) === 0);
}

/* — n°31 : les versions étayées — */
{
  const e = await page.locator("details.etayage").count();
  ok("n°31 : les rédactions principales ont leur version étayée", e >= CFG.etayages,
     e + " étayages (attendu ≥ " + CFG.etayages + ")");
}

/* — n°34 : étiquettes — */
{
  const orphelins = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll("input, select, textarea").forEach(e => {
      if (e.type === "hidden" || e.type === "button") return;
      const parLe = e.id && document.querySelector('label[for="' + CSS.escape(e.id) + '"]');
      const dedans = e.closest("label");
      const aria = e.getAttribute("aria-label") || e.getAttribute("aria-labelledby");
      if (!parLe && !dedans && !aria) out.push(e.id || e.name || e.tagName);
    });
    return out;
  });
  ok("n°34 : aucun champ sans étiquette", orphelins.length === 0, orphelins.slice(0, 5).join(", "));
}

/* — n°42 : le référentiel recopie le programme, au mot près — lu dans la synthèse professeur depuis la
   vague n°298 du thème 3 (26/10/2026) : la page élève ne le porte plus — */
{
  const synth = fs.readFileSync(path.join(LOT, "synthese_professeur_5e_C7.html"), "utf8");
  const debut = synth.indexOf("referentiel-eleve");
  const txt = synth.slice(debut, synth.indexOf("</table>", debut)).replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ")
    .replace(/&#39;|&apos;/g, "'").replace(/\s+/g, " ").replace(/’/g, "'");
  const manquants = CFG.formulations.filter(f => !txt.includes(f));
  ok("n°42 : les 3 formulations sont celles du programme, au mot près",
     manquants.length === 0, manquants.map(m => m.slice(0, 40)).join(" | "));
}

/* — n°122 + n°136 : le sélecteur masque un nombre MESURÉ de blocs — */
{
  await page.click('.parcours-btn[data-choix="c"]');
  await page.waitForTimeout(150);
  const classe = await page.evaluate(() => document.body.className);
  const note = await page.locator("#parcoursNote").textContent();
  const bTotal = await page.locator('[data-parcours="b"]').count();
  const bMasques = await page.evaluate(() =>
    [...document.querySelectorAll('[data-parcours="b"]')].filter(e => e.offsetParent === null).length);
  ok("n°122 : choisir 🅲 applique la classe parcours-c", /parcours-c/.test(classe));
  ok("n°122 : la note annonce le parcours choisi", /🅲/.test(note) || /papier/.test(note), note.trim());
  ok("n°136 : les blocs 🅱 sont réellement masqués (0 sur 0 = échec)",
     bTotal > 0 && bMasques === bTotal, bMasques + "/" + bTotal);
  await shot(page, "parcours_c");
  await page.click('.parcours-btn[data-choix="tous"]');
  await page.waitForTimeout(120);
  ok("n°122 : aucune question retirée (6 vérificateurs)",
     (await page.locator(".btn.check").count()) === 6);

  /* — lot du 05/10/2026 : encart sans compte (mode mixte conservé), version 🅰 retirée —
     Le contenu de Vittascience (blocs, Python, réouverture) a été mesuré à la main et n'est pas rejoué ici :
     service externe. On éprouve ce que NOTRE page promet. */
  {
    const hrefs = await page.$$eval("a.vs-lien", a => a.map(x => x.getAttribute("href")));
    ok("gestes · les liens-boutons gardent l'éditeur en ?mode=mixed (l'activité 3 va des blocs au Python)",
       hrefs.length >= 1 && hrefs.every(h => /^https:\/\/fr\.vittascience\.com\/python\/\?mode=mixed(&|&amp;|$)/.test(h)), hrefs.join(" | "));
    const choix = await page.$$eval(".parcours-btn", b => b.map(x => x.dataset.choix).join(","));
    const texte = await page.evaluate(() => document.body.textContent);
    ok("gestes · plus de version 🅰 : ni bouton, ni carte, ni « Avec le matériel »",
       choix === "b,c,tous" && !/🅰/.test(texte) && !/Avec le matériel/i.test(texte), "boutons : " + choix);
    const note = (await page.locator("#vs1").first().textContent()).replace(/\s+/g, " ");   // l'éditeur Python intégré (04/11/2026) ; la note Vittascience se replie dessous (15/11/2026)
    ok("gestes · l'activité 3 limite le volet Python (Vittascience, facultatif) et demande de nommer puis télécharger (geste 3 de l'éditeur intégré)",
       note.includes("Dans le volet Python, change seulement ce que la consigne demande. Le reste, fais-le avec les blocs.")
       && note.includes("Nomme ton fichier 5e-HALL-TON NOM, puis télécharge-le (geste 3)."), note.trim().slice(0, 120));
    await page.evaluate(() => document.querySelectorAll(".gestes-outil img").forEach(i => { i.loading = "eager"; }));
    await page.waitForTimeout(800);
    const imgs = await page.$$eval(".gestes-outil img", l => l.map(i => ({ charge: i.complete && i.naturalWidth > 0, alt: (i.getAttribute("alt") || "").trim().length })));
    ok("gestes · les " + imgs.length + " captures de Windows de l'encart se chargent, toutes avec un texte alternatif (depuis le 05/11/2026, l'éditeur n'y est plus en image : il y est en vrai)",
       imgs.length === 3 && imgs.every(i => i.charge && i.alt > 20),
       imgs.filter(i => !i.charge).length + " cassée(s), " + imgs.filter(i => i.alt <= 20).length + " sans texte alternatif");
    const essai = await page.evaluate(async () => {
      const bloc = document.querySelector(".gestes-outil .editeur-py-essai");
      const r = bloc && window.EditeurPython ? await window.EditeurPython.executer(document.getElementById("py_echauffement").value) : null;
      return { actif: !!bloc && bloc.classList.contains("editeur-py--actif"), gestes: document.querySelectorAll(".gestes-outil ol.gestes-pratique > li[data-geste]").length,
               suivi: !!document.querySelector(".gestes-outil ol.gestes-pratique--actif"), sortie: r && r.sortie, erreur: r && r.erreur };
    });
    ok("gestes · l'échauffement a son éditeur d'essai, monté, et ses quatre gestes suivis ; le programme d'essai s'exécute : « Bonjour Camille ! » puis « 2 + 3 = 5 » (05/11/2026)",
       essai.actif && essai.gestes === 4 && essai.suivi && essai.sortie === "Bonjour Camille !\n2 + 3 = 5\n" && !essai.erreur, JSON.stringify(essai));
    /* un élève qui avait choisi 🅰 avant le retrait : sa sauvegarde dit « a » — dans un contexte à part */
    const ctxA = await nav.newContext({ viewport: { width: 390, height: 844 } });
    await ctxA.addInitScript(() => localStorage.setItem("seq_5e_C7_mini_projet", JSON.stringify({ inputs: {}, exp: { parcours: "a" } })));
    const pA = await ctxA.newPage();
    await pA.goto(url(CFG.seq));
    await pA.waitForTimeout(400);
    const classeA = await pA.evaluate(() => document.body.className);
    const noteA = await pA.locator("#parcoursNote").textContent();
    ok("gestes · un ancien choix « a » mémorisé retombe sur « tous » (rien n'est masqué à tort)",
       !/parcours-/.test(classeA) && /tous/.test(noteA), noteA.trim());
    await ctxA.close();
  }
}

/* — n°135 : les tableaux restent lisibles — */
{
  const verdict = await page.evaluate(() => {
    const tables = [...document.querySelectorAll("table")].filter(t => t.offsetParent !== null);
    const sans = [];
    for (const t of tables) {
      const c = t.querySelector("td, th");
      if (!c) continue;
      const s = getComputedStyle(c);
      const bords = [s.borderBottomWidth, s.borderLeftWidth, s.borderTopWidth, s.borderRightWidth]
        .map(v => parseFloat(v) || 0);
      const fond = getComputedStyle(t.querySelector("tr")).backgroundColor;
      if (bords.every(v => v === 0) && (fond === "rgba(0, 0, 0, 0)" || fond === "transparent"))
        sans.push(t.className || "(sans classe)");
    }
    return { total: tables.length, sans };
  });
  ok("n°135 : aucun tableau visible sans séparation lisible",
     verdict.sans.length === 0, verdict.total + " tableaux · " + verdict.sans.join(", "));
}

/* — le verrou expérientiel de l'activité 0 (seulement là où il existe) — */
if (!CFG.essaisBanc) {
  console.log("·  activité 0 : ce lot n'a pas de verrou de banc — contrôle NON applicable, donc NON exécuté");
} else {
  await page.click('.btn.check[data-check="0"]');
  await page.waitForTimeout(150);
  const fb0 = await page.locator("#fb0").textContent();
  ok("act. 0 : refusée tant que 3 essais n'ont pas été lancés au banc",
     /🔒/.test(fb0), fb0.slice(0, 70));

  for (const essai of CFG.essaisBanc) {
    for (const [sel, val] of Object.entries(essai)) await page.selectOption(sel, val);
    await page.click("#simGo");
    await page.waitForTimeout(90);
  }
  const res = await page.locator("#simRes").textContent();
  ok("act. 0 : le banc rend un verdict pour l'essai joué", res.trim().length > 20, res.trim().slice(0, 70));
  await shot(page, "banc", "#simRes");

  for (const [sel, val] of Object.entries(CFG.reponsesAct0)) await page.selectOption(sel, val);
  await page.click('.btn.check[data-check="0"]');
  await page.waitForTimeout(150);
  ok("act. 0 : validée 2/2 une fois les 3 essais faits",
     /activité validée/.test(await page.locator("#fb0").textContent()));
}

/* — la progression : elle démarre à zéro, et le tableau de bord est complet — */
{
  const prog = await page.locator("#progTxt").textContent();
  ok("progression : la page démarre à 0 / 6", /^0 \/ 6/.test(prog.trim()), prog.trim());
  ok("tableau de bord : aucune tâche cochée avant validation",
     (await page.locator("#tachesBandeau .tache.fait").count()) === 0);
}

/* — trois séances à onglets, l'ouverture dans le volet « Rappel » (vague n°311, 04/11/2026) — */
{
  const n = await page.locator(".seance-panel").count();
  ok("onglets : trois séances, l'ouverture dans le volet « Rappel », le simulateur dans la séance ouverte",
     n === 3 && (await page.locator("details.rappel-ouverture#ouverture").count()) === 1
     && (await page.evaluate(() => !!document.querySelector(".seance-panel.active #outilSimu"))), n + " panneaux");
}

/* — l'ordre des étapes : la validation exige le bon ordre — */
{
  await page.click("#tab-s2");   // l'activité 3 est dans la séance 2 (onglets, 04/11/2026)
  for (let i = 1; i <= 5; i++) await page.selectOption("#a3o" + i, String(i));
  await page.click('.btn.check[data-check="3"]');
  await page.waitForTimeout(150);
  ok("act. 3 : l’algorigramme validé 5/5 dans le bon ordre",
     /activité validée/.test(await page.locator("#fb3").textContent()));
  await page.selectOption("#a3o2", "4");
  await page.click('.btn.check[data-check="3"]');
  await page.waitForTimeout(150);
  const fb = await page.locator("#fb3").textContent();
  ok("act. 3 : un ordre faux est refusé (4/5)", /4\/5/.test(fb), fb.slice(0, 45));
  await page.selectOption("#a3o2", "2");
  /* « 🗺 Où j'en suis » (04/11/2026) : ouvert à la séance 1, replié dès la séance 2 derrière une ligne qui dit le même compte */
  {
    const avant = await page.evaluate(() => document.querySelector(".seance-panel.active").id);
    await page.click("#tab-s1"); await page.waitForTimeout(80);
    const s1 = await page.evaluate(() => document.getElementById("tachesVolet").open);
    await page.click("#tab-s2"); await page.waitForTimeout(80);
    const s2 = await page.evaluate(() => { const d = document.getElementById("tachesVolet"), s = d.querySelector("summary");
      return { open: d.open, ligne: s.checkVisibility() && s.getBoundingClientRect().height >= 44, txt: document.getElementById("tachesResume").textContent }; });
    const prog = (await page.locator("#progTxt").textContent()).trim();
    ok("« Où j'en suis » : ouvert à la séance 1, replié à la séance 2 derrière une ligne de 44 px qui dit le même compte que la progression",
       s1 && !s2.open && s2.ligne && s2.txt.split(" ")[0] === prog.split(" ")[0] && s2.txt.split(" ")[2] === prog.split(" ")[2], s2.txt + " · " + prog);
    await page.click("#tab-" + avant); await page.waitForTimeout(80);
  }
}

/* — sauvegarde / restauration — */
{
  await page.waitForTimeout(200);
  const cle = await page.evaluate(k => localStorage.getItem(k), CFG.cle);
  ok("sauvegarde : la clé localStorage attendue est écrite", !!cle && cle.length > 50, CFG.cle);
  await page.reload();
  await page.waitForTimeout(400);
  ok("restauration : la progression est relue sans erreur",
     /^[01] \/ 6/.test((await page.locator("#progTxt").textContent()).trim()));
  ok("restauration : le tableau de bord est reconstruit",
     (await page.locator("#tachesBandeau .tache").count()) === 6);
}

/* — act. 2 : la grille de validation (règle d'or n°317) — des menus DANS la grille, nommés, la décision globale
     sur sa dernière ligne, et un retour écrit sous chaque case fausse ou vide après « Vérifier ». Les options
     fausses sont lues dans les menus de la page ; seules les bonnes réponses sont écrites ici. — */
{
  await page.click("#tab-s2");   // la grille est dans la séance 2 (onglets, 04/11/2026)
  const BONNES = [["#a2a1", "LED rouge"], ["#a2c1", "Oui"], ["#a2a2", "LED verte"], ["#a2c2", "Oui"], ["#a2c3", "Non vérifiable ici"], ["#a2dec", "Validation incomplète"]];
  const grille = await page.evaluate(ids => ids.map(id => {
    const s = document.querySelector(id);
    /* n°300 (révision du 15/11/2026) : chaque case est un groupe de boutons radio ; son nom est sa légende */
    const opts = s.options ? [...s.options].map(o => o.value) : [...s.querySelectorAll("input[type=radio]")].map(i => i.value);
    return { id, label: s.getAttribute("aria-label") || ((s.querySelector("legend") || {}).textContent || "").trim(),
             decrit: s.getAttribute("aria-describedby"),
             dansGrille: !!s.closest(".grille-conforme table td.case-menu"),
             valeurs: opts.filter(Boolean) };
  }), BONNES.map(b => b[0]));
  ok("act. 2 : les 6 menus de la grille sont dans ses cases (décision globale comprise), nommés « Ligne n, … » "
     + "et reliés à leur case de retour",
     grille.every(g => g.dansGrille && /^Ligne [1-4], .+/.test(g.label) && g.decrit === g.id.slice(1) + "-retour"),
     grille.map(g => g.label.slice(0, 24)).join(" | "));
  await page.click('.btn.check[data-check="2"]');
  await page.waitForTimeout(120);
  const vides = await page.$$eval(".grille-conforme .retour-case.visible", l => l.map(r => r.textContent));
  ok("act. 2 : la grille vérifiée à vide dit « ○ Sans réponse » sous chacune de ses 6 cases",
     vides.length === 6 && vides.every(x => /^○ Sans réponse/.test(x)), vides[0] || "");
  const retours = [];
  for (const [id, bonne] of BONNES) {
    for (const v of grille.find(g => g.id === id).valeurs.filter(x => x !== bonne)) {
      await page.selectOption(id, v);
      await page.click('.btn.check[data-check="2"]');
      await page.waitForTimeout(80);
      retours.push(await page.evaluate(i => {
        const r = document.getElementById(i.slice(1) + "-retour"), td = r.closest("td");
        return { texte: r.textContent, visible: r.offsetHeight > 0, marque: (td.querySelector(".qmark") || {}).textContent };
      }, id));
    }
  }
  ok(`act. 2 : les ${retours.length} options fausses de la grille ont chacune SON retour, écrit sous la case (✘ et pourquoi)`,
     retours.length === 9 && retours.every(r => r.visible && r.marque === "✘" && /^✘ .{40,}/.test(r.texte))
     && new Set(retours.map(r => r.texte)).size === 9, (retours[0] || {}).texte?.slice(0, 60));
  await page.evaluate(() => { const f = document.getElementById("a2a1"); f.value = ""; });
  await page.click("[data-rang-essai=pose]");
  ok("act. 2 : pas d’essai enregistré sans prédiction", /Prédit|Prédis/i.test(await page.locator("#rangEssaiEtat").textContent())
     && /pas encore testé/.test(await page.locator("#rangTracePose").textContent()));
  for (const [id, v] of BONNES) await page.selectOption(id, v);
  await page.click('.btn.check[data-check="2"]');
  ok("act. 2 : les cases cochées ne prouvent pas les essais", /🔒/.test(await page.locator("#fb2").textContent()));
  await page.click("[data-rang-essai=pose]");
  await page.click("[data-rang-essai=retrait]");
  ok("act. 2 : les deux états observés sont inscrits en texte et le jumeau réagit au retrait",
     /rouge/.test(await page.locator("#rangTracePose").textContent()) &&
     /verte/.test(await page.locator("#rangTraceRetrait").textContent()) &&
     /libre/.test(await page.locator("#rangEssaiEtat").textContent()));
  await page.selectOption("#a2a1", "LED verte");
  await page.selectOption("#a2a1", "LED rouge");
  await page.click('.btn.check[data-check="2"]');
  ok("act. 2 : une prédiction changée impose de refaire l’essai", /🔒/.test(await page.locator("#fb2").textContent()));
  await page.click("[data-rang-essai=pose]");
  await page.click('.btn.check[data-check="2"]');
  await page.waitForTimeout(120);
  ok("act. 2 : remplie juste, validée 6/6, et plus aucun retour sous les cases",
     /activité validée/.test(await page.locator("#fb2").textContent()) && /6\/6/.test(await page.locator("#fb2").textContent())
     && (await page.locator(".grille-conforme .retour-case.visible").count()) === 0);
}

/* — l'éditeur Python intégré (04/11/2026) : il remplace l'onglet Vittascience. Le code de départ s'exécute (rien à
     afficher : la décision est à écrire) ; le programme de la correction affiche ce que dit la correction ; le banc
     d'essai juge la règle avec True et False (n°333, 25/11/2026). — */
{
  const ctxE = await nav.newContext({ viewport: { width: 1280, height: 900 } });
  const reseau = [];
  ctxE.on("request", r => { if (/^https?:/.test(r.url())) reseau.push(r.url()); });
  const { page: pe, erreurs: ee } = await ouvrir(ctxE, CFG.seq);
  await eprouverPose(pe, ["vs1"], ok);
  await eprouverEditeurs(pe, [
    { bloc: "vs1", nom: "activité 3b", onglet: "#tab-s2", depart: { sortie: "" },
      corrige: { quoi: "ROUGE", sortie: "ROUGE\n",
        code: 'occupee = True\nif occupee:\n    print("ROUGE")\nelse:\n    print("VERT")\n' } },
  ], ok);
  /* n°333 (25/11/2026) : le banc d'essai rejoue la règle avec occupee = True puis False ; seule une règle qui fait ce
     que dit l'algorigramme ouvre le verrou. Avant : une sortie non vide suffisait. */
  await eprouverBanc(pe, "vs1", [
    { nom: "la règle de la correction : 2 / 2", code: 'occupee = True\nif occupee:\n    print("ROUGE")\nelse:\n    print("VERT")\n', conforme: true, verdict: /2 \/ 2 essais conformes/ },
    { nom: "== True, minuscules, « verte » : même verdict", code: 'occupee = True\nif occupee == True:\n    print("rouge")\nelse:\n    print("verte")\n', conforme: true, verdict: /2 \/ 2/ },
    { nom: "print(\"ROUGE\") seul : refusé quand la case est vide (avant, il ouvrait le verrou)", code: 'occupee = True\nprint("ROUGE")\n', conforme: false, verdict: /occupee = False[\s\S]*Attendu : « VERT »[\s\S]*Obtenu : « ROUGE »/ },
    { nom: "les deux couleurs inversées : refusé dès le premier essai", code: 'occupee = True\nif occupee:\n    print("VERT")\nelse:\n    print("ROUGE")\n', conforme: false, verdict: /0 \/ 2/ },
  ], ok, { onglet: "#tab-s2" });
  /* l'activité 3b de bout en bout : validée avec le banc, puis revalidée après une frappe */
  await pe.evaluate(() => { const e = document.getElementById("prog"); e.value = "SI la case est occupée ALORS rouge SINON vert"; e.dispatchEvent(new Event("input", { bubbles: true })); });
  await executerBloc(pe, "vs1", 'occupee = True\nif occupee:\n    print("ROUGE")\nelse:\n    print("VERT")\n');
  await pe.waitForFunction(() => /conformes/.test((document.getElementById("vs1-banc") || {}).textContent || ""));
  await pe.waitForTimeout(700);   // l'éditeur sauvegarde 500 ms après la dernière frappe (un « change ») : on vérifie après, comme l'élève
  const prog = async () => parseInt(((await pe.locator("#progTxt").textContent()) || "0").trim(), 10);
  await pe.evaluate(() => document.querySelector('.btn.check[data-check="4"]').click());
  const avant = await prog();
  ok("act. 3b : validée quand le banc d'essai dit 2 / 2", /activité validée/.test(await pe.locator("#fb4").textContent()), (await pe.locator("#fb4").textContent()).slice(0, 80));
  await eprouverRejouer(pe, "vs1", ok);
  const apres = await prog();
  ok("act. 3b : la validation est retirée (la progression perd une activité), et le message dit pourquoi",
     /revalider/.test(await pe.locator("#fb4").textContent()) && apres === avant - 1, (await pe.locator("#fb4").textContent()).slice(0, 60) + " · " + avant + " → " + apres);
  ok("éditeur Python · aucune requête réseau, zéro erreur JavaScript", reseau.length === 0 && ee.length === 0, reseau.concat(ee).slice(0, 3).join(" | "));
  await pe.close(); await ctxE.close();
}

/* — aucun envoi réseau — */
{
  const sorties = [];
  const p2 = _groupesRadio(await ctx.newPage());
  p2.on("request", r => { if (/^https?:/.test(r.url())) sorties.push(r.url()); });
  await p2.goto(url(CFG.seq));
  await p2.waitForTimeout(800);
  ok("réseau : la page ne sort pas (elle fonctionne hors connexion)",
     sorties.length === 0, sorties.slice(0, 3).join(" · "));
  await p2.close();
}

await page.close();
await ctx.close();

/* ═══════════════════ 2. Mobile 390 px ═══════════════════ */
{
  const ctxm = await nav.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const { page: pm, erreurs: em } = await ouvrir(ctxm, CFG.seq);
  const debord = await pm.evaluate(() =>
    Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth));
  ok("mobile 390 px : aucun défilement horizontal", debord === 0, "débord = " + debord + " px");
  ok("mobile 390 px : zéro erreur JS", em.length === 0, em.slice(0, 2).join(" | "));
  await shot(pm, "mobile_390");
  await pm.close();
  await ctxm.close();
}

/* ═══════════════════ 3. Le QCM ═══════════════════ */
{
  const ctxq = await nav.newContext({ viewport: { width: 1280, height: 900 } });
  const { page: pq, erreurs: eq } = await ouvrir(ctxq, CFG.qcm);
  ok("QCM : chargement sans erreur JS", eq.length === 0, eq.slice(0, 2).join(" | "));
  /* Format actuel du dépôt : {q, o, r, expl, d, …} — 30 questions, 4 propositions `o`,
     bonne réponse `r` (0 à 3), explication `expl`, et `d` : une réfutation par
     proposition, VIDE à l'index de la bonne réponse. On lit ces champs-là et eux seuls,
     sans repli sur les anciens noms (opts, ok, exp) : un champ renommé doit faire échouer. */
  const meta = await pq.evaluate(src => {
    const m = src.match(/const (?:QUESTIONS|questions)\s*=\s*(\[[\s\S]*?\n\];)/);
    if (!m) return null;
    let q;
    try { q = eval(m[1].replace(/;\s*$/, "")); } catch { return null; }
    if (!Array.isArray(q)) return null;
    const rep = {};
    q.forEach(x => { rep[x.r] = (rep[x.r] || 0) + 1; });
    const plein = t => typeof t === "string" && t.trim() !== "";
    const sansExp = q.filter(x => !plein(x.expl)).length;
    const sansQuatre = q.filter(x => !(Array.isArray(x.o) && x.o.length === 4 && x.o.every(plein)
      && Number.isInteger(x.r) && x.r >= 0 && x.r <= 3)).length;
    /* réfutation attendue : 4 entrées, vide à l'index r, non vide sur les 3 autres */
    const sansRefutation = q.filter(x => !(Array.isArray(x.d) && x.d.length === 4
      && x.d.every((t, i) => i === x.r ? (typeof t === "string" && t.trim() === "") : plein(t)))).length;
    return { n: q.length, rep, sansExp, sansQuatre, sansRefutation };
  }, fs.readFileSync(path.join(LOT, CFG.qcm), "utf8"));
  // Chaque question qui parle de « cet algorigramme » déplie un vrai document.
  {
    const mobile = await nav.newContext({viewport:{width:390,height:844},offline:true});
    const p = await mobile.newPage();
    await p.goto(url(CFG.qcm));
    const banque = await p.evaluate(() => QUESTIONS.map(q => q.n));
    const qnum = n => banque.indexOf(n) + 1;
    const noms = ["Le losange", "Lire le capteur", "La flèche qui remonte"];
    const rendus = [];
    for (const n of noms) {
      await p.locator('#grille button[aria-label="Question '+qnum(n)+'"]').click();
      const img = p.locator('#qImg');
      rendus.push(await img.isVisible() && await img.evaluate(n => n.complete && n.naturalWidth > 0) &&
          (await img.boundingBox()).width >= 280);
    }
    ok("QCM : les trois questions sur l’algorigramme affichent le document hors ligne à 390 px", rendus.every(Boolean), rendus.join(", "));
    await p.locator('#grille button[aria-label="Question '+qnum("Lire le capteur")+'"]').click();
    const choix = p.locator("#qOptions .option").filter({hasText:"un parallélogramme"});
    if (await choix.count()) {
      await choix.click(); await p.locator("#btnValider").click();
    }
    ok("QCM : le parallélogramme est la réponse validée pour la lecture du capteur",
       await p.locator("#qOptions .bonne").count() === 1 &&
       /parallélogramme/.test(await p.locator("#qOptions .bonne").textContent()));
    await p.evaluate(({a,b}) => {
      const o=JSON.parse(localStorage.getItem(KEY) || "{}");
      o.reponses=Array(QUESTIONS.length).fill(null); o.validees=o.reponses.map(()=>false); o.premiers=o.reponses.slice();
      for(const i of [a,b]){o.reponses[i]=3; o.validees[i]=true; o.premiers[i]=3;}
      delete o.schemaHallRev; localStorage.setItem(KEY,JSON.stringify(o));
    },{a:qnum("Lire le capteur")-1,b:qnum("Le losange")-1});
    await p.reload();
    ok("QCM : une ancienne copie ne reprend que l’item dont la réponse a changé", await p.evaluate(({a,b}) =>
      !etat.validees[a] && etat.reponses[a] === null && premiersEssais()[a] === null &&
      etat.validees[b] && etat.reponses[b] === 3 && premiersEssais()[b] === 3,
      {a:qnum("Lire le capteur")-1,b:qnum("Le losange")-1}));
    await mobile.close();
  }
  if (meta) {
    ok("QCM : le tableau des questions est lisible et chargé", meta.n > 0, meta.n + " questions");
    ok("QCM : chaque question a 4 propositions", meta.sansQuatre === 0, meta.sansQuatre + " anomalies");
    ok("QCM : chaque question porte une explication", meta.sansExp === 0, meta.sansExp + " sans explication");
    ok("QCM : les 4 positions servent de bonne réponse",
       Object.keys(meta.rep).length === 4, JSON.stringify(meta.rep));
    ok("QCM : état déclaré — chaque mauvaise réponse a sa réfutation (vide sur la bonne)",
       meta.sansRefutation === 0, meta.sansRefutation + " question(s) sans réfutation complète (0 attendu)");
  } else {
    ok("QCM : le tableau des questions est lisible depuis la source", false,
       "const questions = [...] introuvable ou non évaluable — contrôle NON exécuté");
  }
  await shot(pq, "qcm");
  await pq.close();
  await ctxq.close();
}

/* ── 27/11/2026 : les questions sur document (n°345) et le billet de sortie (n°330) ── */
{
  const src = fs.readFileSync(path.join(LOT, CFG.qcm), "utf8");
  const srcs = [...src.matchAll(/img:\{src:"(Images\/[^"]+)",alt:"([^"]*)"/g)].map(m => [m[1], m[2].length]);
  ok("QCM : au moins six questions sur document (n°345), chacune une image du lot, présente et décrite",
     srcs.length >= 6 && srcs.every(([f, n]) => fs.existsSync(path.join(LOT, f)) && n > 80), JSON.stringify(srcs));
  let aJour = true;
  try { execSync("python3 documents_qcm.py --verifier", { cwd: LOT, stdio: "pipe" }); } catch (e) { aJour = false; }
  ok("QCM : les documents disent ce que dit la séquence (documents_qcm.py --verifier)", aJour);
  const ctxb = await nav.newContext({ viewport: { width: 390, height: 844 } });
  const pb = await ctxb.newPage();
  await pb.goto(pathToFileURL(path.join(LOT, CFG.seq)).href); await pb.waitForTimeout(400);
  const bs = await pb.evaluate(() => {
    const b = document.getElementById("billetSortie"); if (!b) return null;
    const c = b.querySelector("details.correction"), n = b.nextElementSibling, pan = b.closest(".seance-panel");
    const tous = [...document.querySelectorAll(".seance-panel")].filter(x => !/hors/.test(x.id));
    return { zones: b.querySelectorAll("textarea[data-save]").length, etayees: b.querySelectorAll("details.etayage").length,
             criteres: c ? (c.textContent.match(/Critère/g) || []).length : 0, contre: c ? (c.textContent.match(/✘/g) || []).length : 0,
             avantBonus: !!(n && /Bonus/.test(n.textContent.slice(0, 300))), derniere: !!pan && pan === tous[tous.length - 1],
             boutons: b.querySelectorAll("button").length };
  });
  ok("billet de sortie (n°330) : deux réponses écrites, deux versions étayées, deux critères, des contre-exemples, dernière séance, avant le Bonus, aucun bouton",
     !!bs && bs.zones === 2 && bs.etayees === 2 && bs.criteres === 2 && bs.contre >= 2 && bs.avantBonus && bs.derniere && bs.boutons === 0,
     JSON.stringify(bs));
  await pb.evaluate(() => { const p = document.getElementById("billetSortie").closest(".seance-panel");
    document.querySelectorAll(".seance-panel").forEach(x => x.classList.toggle("active", x === p)); });
  await pb.fill("#bs_5e_C7_1_2", "SI une place est libre ALORS vert SINON rouge");
  await pb.locator("#bs_5e_C7_1_2").blur();   /* la page sauve à l'événement « change » */
  await pb.waitForTimeout(300);
  await pb.reload({ waitUntil: "load" }); await pb.waitForTimeout(500);
  ok("billet de sortie : la réponse écrite survit au rechargement",
     /SINON rouge/.test(await pb.inputValue("#bs_5e_C7_1_2")), await pb.inputValue("#bs_5e_C7_1_2"));
  await ctxb.close();
}

verifLiens();
await nav.close();

const total = resultats.length, reussis = resultats.filter(r => r.ok).length;
console.log("\n═══ " + reussis + " / " + total + " tests réussis · captures dans " + CAP + " ═══");
if (reussis !== total) {
  console.log("Échecs :");
  resultats.filter(r => !r.ok).forEach(r => console.log("  ❌ " + r.nom + (r.detail ? " — " + r.detail : "")));
}
