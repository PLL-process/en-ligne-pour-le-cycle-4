#!/usr/bin/env node
/* Suite de tests Playwright du lot 4e_C9 « Le jardin connecté se programme ».

   La suite SIMULE la séquence comme un élève et prend une capture d'écran à
   chaque action (dossier passé en argument 2, défaut /tmp/captures_jardin).
   Elle ne déclare que ce qu'elle exécute.

   Usage : node tests_4e_C9.mjs [dossier_du_lot] [dossier_captures]            */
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
   (fieldset.qcm-groupe) dont chaque bouton porte le texte de sa proposition. selectOption et inputValue visant un
   groupe cochent ou lisent le bouton de cette valeur ; posé une fois sur le prototype de la page, il vaut pour
   toutes les pages du banc. Rien d'autre ne change. */
function _groupesRadio(page){
  const P = Object.getPrototypeOf(page);
  if (P.__groupesRadio) return page;
  P.__groupesRadio = true;
  const estGroupe = (pg, s) => pg.evaluate(s => { const e = document.querySelector(s); return !!(e && e.tagName === 'FIELDSET' && e.classList.contains('qcm-groupe')); }, s);
  const origIV = P.inputValue, origSO = P.selectOption;
  P.inputValue = async function(sel, ...reste){
    return (typeof sel === 'string' && await estGroupe(this, sel)) ? this.evaluate(s => document.querySelector(s).value, sel) : origIV.call(this, sel, ...reste);
  };
  P.selectOption = async function(sel, val, ...reste){
    if (!(typeof sel === 'string' && await estGroupe(this, sel))) return origSO.call(this, sel, val, ...reste);
    const v = (val && typeof val === 'object') ? (val.value ?? val.label) : String(val);
    const ok = await this.evaluate(([s, v]) => {
      const e = document.querySelector(s); const ins = [...e.querySelectorAll('input[type=radio]')];
      if (v === '') { ins.forEach(i => { i.checked = false; }); e.dispatchEvent(new Event('change', {bubbles: true})); return true; }
      const lib = i => ((e.querySelector('label[for="' + i.id + '"]') || {}).textContent || '').trim();
      const c = ins.find(i => i.value === v) || ins.find(i => lib(i) === v); if (!c) return false;
      c.checked = true; c.dispatchEvent(new Event('input', {bubbles: true})); c.dispatchEvent(new Event('change', {bubbles: true})); return true;
    }, [sel, String(v)]);
    if (!ok) throw new Error('aucune proposition « ' + v + ' » dans ' + sel);
  };
  return page;
}

const LOT = path.resolve(process.argv[2] || ".");
const CAP = path.resolve(process.argv[3] || "/tmp/captures_jardin");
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

/* ── l'atelier du programme (activité 5), conduit AU CLAVIER : focus, flèches, chiffres, Entrée ── */
async function choisirAuClavier(p, id, texte) {
  await p.focus("#" + id);
  const opts = await p.$$eval("#" + id + " option", os => os.map(o => o.textContent.trim()));
  const cible = opts.indexOf(texte);
  if (cible < 0) throw new Error(id + " : pas d'option « " + texte + " » (" + opts.join(" / ") + ")");
  let cur = await p.$eval("#" + id, s => s.selectedIndex);
  while (cur !== cible) {
    await p.keyboard.press(cur < cible ? "ArrowDown" : "ArrowUp");
    const n = await p.$eval("#" + id, s => s.selectedIndex);
    if (n === cur) throw new Error(id + " : les flèches ne changent plus le choix");
    cur = n;
  }
}
async function nombreAuClavier(p, id, v) { await p.focus("#" + id); await p.keyboard.press("Control+A"); await p.keyboard.type(String(v)); }
async function boutonAuClavier(p, sel) { await p.focus(sel); await p.keyboard.press("Enter"); await p.waitForTimeout(40); }
const PROGRAMMES = {
  sinonEteint: { sb: 35, sh: 45, b: [["<", "SEUIL_BAS", "allumer la pompe"], [">", "SEUIL_HAUT", "éteindre la pompe"]], sinon: "éteindre la pompe" },
  inverses:    { sb: 35, sh: 45, b: [[">", "SEUIL_BAS", "allumer la pompe"], ["<", "SEUIL_HAUT", "éteindre la pompe"]], sinon: "ne rien changer" },
  croisees:    { sb: 35, sh: 45, b: [["<", "SEUIL_HAUT", "allumer la pompe"], [">", "SEUIL_BAS", "éteindre la pompe"]], sinon: "ne rien changer" },
  bon:         { sb: 35, sh: 45, b: [["<", "SEUIL_BAS", "allumer la pompe"], [">", "SEUIL_HAUT", "éteindre la pompe"]], sinon: "ne rien changer" },
};
async function construireAuClavier(p, P) {
  await boutonAuClavier(p, "#atDepart");                        // le programme de départ : SI … SINON
  await choisirAuClavier(p, "at_n", "deux seuils");
  await nombreAuClavier(p, "at_sb", P.sb);
  await nombreAuClavier(p, "at_sh", P.sh);
  for (let k = 1; k <= P.b.length; k++) {
    if (k > 1) await boutonAuClavier(p, "#atPlusSinonSi");
    const [cmp, ref, act] = P.b[k - 1];
    await choisirAuClavier(p, "at_b" + k + "_cmp", cmp);
    await choisirAuClavier(p, "at_b" + k + "_ref", ref);
    await choisirAuClavier(p, "at_b" + k + "_act", act);
  }
  await choisirAuClavier(p, "at_sinon_act", P.sinon);
}
async function essaiAtelier(p, essai) {
  await boutonAuClavier(p, '.at-essai[data-essai="' + essai + '"]');
  await boutonAuClavier(p, "#atFin");                           // ⏩ jusqu'à la fin
  return { n: parseInt(await p.textContent("#atCompteur"), 10), bilan: (await p.textContent("#atBilan")).trim(),
           lignes: await p.$$eval("#atConsole > div", d => d.map(x => x.textContent.replace(/\u00a0/g, " "))) };
}
const hDe = l => parseInt((l.match(/H = (\d+)/) || [])[1], 10);

/* ── liens locaux ── */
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
  ok("liens locaux : zéro lien cassé dans le lot", casses.length === 0, casses.join(" · ") || (htmls.length + " HTML parcourus"));
}

const run = async () => {
  verifLiens();
  const navigateur = await chromium.launch();
  const ctx = await navigateur.newContext({ viewport: { width: 1280, height: 900 } });
  const page = _groupesRadio(await ctx.newPage());
  const erreursJS = [];
  page.on("pageerror", e => erreursJS.push(String(e)));
  page.on("dialog", d => d.accept());

  /* ════════ SÉQUENCE ════════ */
  const SEQ = "sequence_4e_C9_jardin-programme.html";
  /* Les bonnes réponses sont choisies par leur TEXTE : depuis le 19/10/2026, elles ne sont plus
     toutes en première position (règles n°144 et n°198 appliquées aux activités). */
  const BONNE = {
    be_1: "une boîte qui porte un nom et contient une valeur",
    be_2: "une condition : une question vraie ou fausse",
    a1_5: "DISTRIBUER",
    a1_r1: "parce qu'elle demande trop de courant pour une broche",
    a1_r2: "non : il laisse passer celle de l'alimentation 12 V",
    a2_q1: "parce que c'est UNE seule décision sur deux conditions",
    a2_q2: "non : le programme boucle et ne doit pas s'arrêter",
    a2_q3: "3 : mesurer, allumer, éteindre",
    a2_q4: "la sortie NON : l'heure est hors de la plage",
    a2_q5: "par un seul des deux : le 4 sur OUI, le 5 sur NON",
    a3_q1: "pour changer le réglage à un seul endroit",
    a3_q2: "au losange de décision",
    a3_q3: "la pompe s'allume dès qu'UNE condition est vraie",
    a3_q4: "les lignes H = 25, heure = 8 et les print",
    a4_a6: "pompe OFF, sans aucun message d'alerte",
    a4_m1: "parce que lui seul distingue « H < 40 » de « H ≤ 40 »",
    a4_m2: "non : il n'arrose pas, mais il ne signale rien",
    a5_q1: "6 fois, pour 2 points d'humidité",
    a5_q2: "oui : c'est la règle elle-même qui est mal choisie",
    a5_q3: "d'un capteur réel : aucune mesure n'est stable",
    a5_q4: "RIEN : la pompe garde son état",
    a5_q5: "une mémoire : une variable qui retient l'état",
    a6_q1: "la grandeur mesurée, les seuils et l'action",
    e7_q1: "oui : 30 est sous le seuil de 40, et 8 h est dans la plage",
    e7_q2: "ALIMENTER — l'alimentation 12 V",
    e7_q3: "DISTRIBUER — le relais",
    e7_q4: "le relais, et le fil qui lui apporte l'ordre",
    e7_q5: "aucun des quatre : c'est le circuit d'eau",
    e7_q6: "que la carte a donné l'ordre — et rien de plus",
  };
  const bonne = (id) => page.selectOption("#" + id, BONNE[id]);
  await page.goto(url(SEQ));
  await page.waitForTimeout(600);
  await shot(page, "sequence_accueil");
  ok("séquence : chargement file:// sans erreur JS", erreursJS.length === 0, erreursJS.join(" | "));

  /* billet d'entrée — sans note, hors progression (règle n°26) */
  await bonne("be_1");
  await bonne("be_2");
  await page.selectOption("#be_3", "ACQUÉRIR");
  await page.click("#btnBillet");
  const billet = await page.textContent("#fbBillet");
  ok("billet d'entrée : feedback affiché, et déclaré hors progression",
     billet.includes("3 / 3") && billet.includes("ne compte pas"), billet.slice(0, 60));
  ok("billet d'entrée : la progression reste à 0", (await page.textContent("#progTxt")).includes("0 / 7"));
  await shot(page, "billet_entree");

  /* identité + hypothèses */
  await page.fill("#id_nom", "TEST"); await page.fill("#id_prenom", "Éla"); await page.fill("#id_classe", "4eT");
  await page.fill("#hyp1", "Le programme a besoin de l'humidité du sol et de l'heure ; il arrose si la terre est sèche et si c'est le matin.");
  await page.fill("#hyp2", "Je testerais des valeurs autour du seuil, surtout 39 et 40.");

  /* ── tableau de bord (règle n°30) ── */
  ok("tableau de bord : les 6 activités et l'enquête listées", await page.locator("#tachesBandeau .tache").count() === 7);
  ok("tableau de bord : l'enquête porte son nom, sans « facultative » (quatre séances, 05/12/2026), entre l'activité 4 et l'activité 5",
     await page.evaluate(() => { const t = [...document.querySelectorAll("#tachesBandeau .tache")].map(x => x.textContent); const i = t.findIndex(x => x.includes("Enquête —")); return i === 4 && !t[4].includes("facultative") && t[3].includes("Activité 4") && t[5].includes("Activité 5"); }));

  /* ── règles n°144 et n°198 dans les activités : ni le rang ni la longueur ne désignent la bonne réponse ── */
  const forme = await page.evaluate((B) => Object.entries(B).map(([id, rep]) => {
    /* n°300 : un groupe de boutons radio porte ses propositions dans ses boutons (révision du 15/11/2026) */
    const o = ([...document.querySelectorAll("#" + id + " option")].map(x => x.textContent).concat(
               [...document.querySelectorAll("#" + id + " input[type=radio]")].map(x => x.value)))
      .filter(x => x && !x.startsWith("—") && x !== "je ne sais pas encore");
    const autres = o.filter(x => x !== rep).map(x => x.length);
    return { id, rang: o.indexOf(rep), detachee: rep.length > Math.max(...autres) + 8 || rep.length < Math.min(...autres) - 8 };
  }), BONNE);
  const premieres = forme.filter(x => x.rang === 0).length;
  ok("activités : chaque bonne réponse existe dans son menu", forme.every(x => x.rang >= 0),
     forme.filter(x => x.rang < 0).map(x => x.id).join(", "));
  ok("activités : la bonne réponse n'est en tête que dans moins d'un tiers des menus (" + premieres + "/" + forme.length + ")",
     premieres * 3 < forme.length);
  ok("activités : aucune bonne réponse détachée par sa longueur (> 8 caractères)", forme.every(x => !x.detachee),
     forme.filter(x => x.detachee).map(x => x.id).join(", "));

  /* ════════ ACTIVITÉ 1 — les deux chaînes se bâtissent dans le schéma (audit du 19/11/2026) ════════ */
  ok("activité 1 : le schéma complet n'est plus sous les yeux pendant les questions (n°331) — il est replié, après la correction",
     await page.evaluate(() => { const i = document.querySelector('#act1 img[src*="chaines_jardin_programme"]'); return !!i && !i.checkVisibility() && !!i.closest("details.approfondissement"); }));
  ok("activité 1 : deux étapes de chaîne à compléter, dessinées (six fonctions, puis sept flèches)",
     await page.evaluate(() => { const c = [...document.querySelectorAll("#act1 .cac.cac-pret:not(.cac-corrige)")]; return c.length === 2 && c[0].querySelectorAll(".cac-case").length === 6 && c[1].querySelectorAll(".cac-case").length === 7; }));
  /* le geste de l'élève : toucher l'étiquette, puis sa case — la réponse s'écrit dans le groupe de boutons radio */
  // la case d'abord : ses propositions apparaissent (22/12/2026, propositions en fondu), puis l'étiquette
  await page.locator('#act1 .cac >> nth=0').locator('.cac-case[data-cle="acquerir.fonction"]').click();
  await page.locator('#act1 .cac >> nth=0').locator('.cac-lab[data-v="ACQUÉRIR"]').click();
  ok("activité 1 : une étiquette posée dans le schéma coche la réponse du groupe", (await page.inputValue("#a1_1")) === "ACQUÉRIR", await page.inputValue("#a1_1"));
  for (const [id, v] of [["a1_2","TRAITER"],["a1_3","COMMUNIQUER"],["a1_4","CONVERTIR"],["a1_6","ALIMENTER"],
                         ["a1_f1","Mesures"],["a1_f2","Ordre"],["a1_f3","Message"],["a1_f4","Énergie électrique"],["a1_f5","Énergie électrique"],["a1_f6","Énergie cinétique"],["a1_f7","Eau"]])
    await page.selectOption("#" + id, v);
  await bonne("a1_5");
  await bonne("a1_r1");
  await page.selectOption("#a1_r2", "oui, il la produit à partir du signal de la carte");   /* l'erreur que l'audit laissait passer */
  await page.fill("#a1_just", "L'heure est une entrée parce que le programme s'en sert pour décider, exactement comme il se sert de l'humidité ; elle vient de l'horloge.");
  await page.click('[data-check="1"]');
  ok("activité 1 : 14 / 15 avec une erreur sur le relais → refusée (avant l'audit, 6 / 7 passait)",
     (await page.textContent("#fb1")).includes("14 / 15") && (await page.textContent("#fb1")).includes("relais") && !(await page.evaluate(() => window.__valid.act1)),
     await page.textContent("#fb1"));
  await page.fill("#a1_just", "");
  await bonne("a1_r2");
  await page.click('[data-check="1"]');
  ok("verrou de rédaction : act. 1 refusée sans la justification écrite",
     (await page.textContent("#fb1")).includes("justification"));
  await page.fill("#a1_just", "L'heure est une entrée parce que le programme s'en sert pour décider, exactement comme il se sert de l'humidité ; ce qui change est son origine, elle vient de l'horloge et non du monde physique. Sans elle, on arroserait en plein soleil.");
  await page.click('[data-check="1"]');
  ok("activité 1 validée (15/15 + justification)", (await page.textContent("#fb1")).includes("15 / 15") && (await page.evaluate(() => window.__valid.act1)), await page.textContent("#fb1"));
  /* une flèche peut rester à reprendre : 14 / 15, les six fonctions et le relais justes → validée */
  await page.selectOption("#a1_f7", "Mesures");
  await page.click('[data-check="1"]');
  ok("activité 1 : 14 / 15 avec une seule flèche à reprendre (fonctions et relais justes) → validée",
     (await page.textContent("#fb1")).includes("14 / 15") && (await page.evaluate(() => window.__valid.act1)), await page.textContent("#fb1"));
  await page.selectOption("#a1_f7", "Eau");
  await page.click('[data-check="1"]');
  await page.locator("#act1 details.correction > summary").click(); await page.waitForTimeout(350);
  ok("activité 1 : la correction porte le schéma complet, dessiné (n°336) — six fonctions écrites, aucune case à remplir",
     await page.evaluate(() => { const c = document.querySelector("#act1 details.correction .cac.cac-corrige"); const t = c ? c.textContent : "";
       return !!c && c.querySelectorAll(".cac-dessin *").length > 40 && !c.querySelector(".cac-case")
           && ["ACQUÉRIR", "TRAITER", "COMMUNIQUER", "ALIMENTER", "DISTRIBUER", "CONVERTIR", "cinétique", "Ordre"].every(m => t.includes(m)); }));
  await page.locator("#act1 details.correction > summary").click();
  await shot(page, "act1_validee");

  /* ════════ ACTIVITÉ 2 ════════ */
  for (const [id, v] of [["ag1","1"],["ag2","2"],["ag3","3"],["ag4","4"],["ag5","5"]])
    await page.selectOption("#" + id, v);
  for (const id of ["a2_q1","a2_q2","a2_q3","a2_q4","a2_q5"]) await bonne(id);
  await page.fill("#prog1", "SEUIL = 40\nlire humidite -> H\nlire heure -> heure\nSI H < SEUIL ET heure >= 6 ET heure <= 10 ALORS\n    allumer pompe\nSINON\n    eteindre pompe\nFIN SI");
  await page.click('[data-check="2"]');
  ok("activité 2 validée (ordre + lecture + pseudo-code avec ET et bornes)",
     (await page.textContent("#fb2")).includes("6 / 6"), await page.textContent("#fb2"));
  await shot(page, "act2_validee");

  /* ════════ LE BANC D'ESSAI ════════ */
  await page.click('.seance-tab[data-panel="s2"]');
  const lcd = async () => (await page.textContent("#bL1")).trim();

  await page.fill("#bHumNum", "25"); await page.waitForTimeout(200);
  ok("banc : sol sec à 8 h → POMPE ON", (await lcd()) === "POMPE ON", await lcd());
  await page.fill("#bHumNum", "55"); await page.waitForTimeout(200);
  ok("banc : sol humide à 8 h → POMPE OFF", (await lcd()) === "POMPE OFF", await lcd());
  await page.fill("#bHeure", "23"); await page.dispatchEvent("#bHeure", "input");
  await page.fill("#bHumNum", "25"); await page.waitForTimeout(200);
  ok("banc : sol sec mais 23 h → POMPE OFF (le ET exige les deux conditions)",
     (await lcd()) === "POMPE OFF", await lcd());
  await shot(page, "banc_hors_plage", "#bancCard");

  await page.fill("#bHeure", "8"); await page.dispatchEvent("#bHeure", "input");
  await page.fill("#bHumNum", "39"); await page.waitForTimeout(200);
  ok("banc : frontière 39 % → POMPE ON", (await lcd()) === "POMPE ON", await lcd());
  await page.fill("#bHumNum", "40"); await page.waitForTimeout(200);
  ok("banc : frontière 40 % pile → POMPE OFF (40 < 40 est FAUX)", (await lcd()) === "POMPE OFF", await lcd());
  await shot(page, "banc_frontieres", "#bancCard");

  /* ════════ ACTIVITÉ 3 ════════ */
  for (const id of ["a3_q1","a3_q2","a3_q3","a3_q4"]) await bonne(id);
  await page.click('[data-check="3"]');
  ok("act. 3 : journal vide refusé",
     (await page.textContent("#fb3")).includes("Rédige ton journal") && !(await page.evaluate(() => !!window.__valid.act3)));
  await page.fill("#a3_journal", "J'ai mis H = 25 et heure = 8, la console a affiché POMPE ON. Puis H = 55 : POMPE OFF. Enfin H = 25 avec heure = 23 : POMPE OFF, ce qui m'a surpris au début.");
  await page.click('[data-check="3"]');
  ok("act. 3 : journal non relu, aucune validation", (await page.textContent("#fb3")).includes("0/3 critères déclarés") && !(await page.evaluate(() => !!window.__valid.act3)));
  for (let i=1;i<=3;i++) await page.check("#a3_relue_"+i);
  /* n°333 (25/11/2026) : l'élève écrit sa décision dans l'éditeur de l'activité 3 ; la page la juge en l'exécutant sur
     huit cas. Avant ce jour, l'activité se validait sans que personne ne lise ce programme. */
  await page.click('[data-check="3"]');
  ok("activité 3 refusée tant que le programme de l'éditeur n'a pas passé le banc d'essai",
     (await page.textContent("#fb3")).includes("Ton programme") && !(await page.evaluate(() => !!window.__valid.act3)),
     (await page.textContent("#fb3")).slice(0, 120));
  await executerBloc(page, "edpy-a3", 'SEUIL = 40\nHEURE_DEBUT = 6\nHEURE_FIN = 10\nH = 25\nheure = 8\nif H < SEUIL and heure >= HEURE_DEBUT and heure <= HEURE_FIN:\n    print("POMPE ON")\nelse:\n    print("POMPE OFF")\n');
  await page.waitForFunction(() => /conformes/.test((document.getElementById("edpy-a3-banc") || {}).textContent || ""));
  await page.waitForTimeout(700);   // l'éditeur sauvegarde 500 ms après la dernière frappe (un « change ») : on vérifie après, comme l'élève
  for (let i=1;i<=3;i++) await page.check("#a3_relue_"+i);
  await page.click('[data-check="3"]');
  ok("activité 3 validée (4/4 + journal + essais au banc + programme 8 / 8)",
     (await page.textContent("#fb3")).includes("4 / 4") && (await page.evaluate(() => !!window.__valid.act3)),
     await page.textContent("#fb3"));
  await shot(page, "act3_validee");
  await page.uncheck("#a3_relue_2");
  ok("act. 3 : décocher un critère retire la validation", !(await page.evaluate(() => !!window.__valid.act3)));
  await page.check("#a3_relue_2"); await page.click('[data-check="3"]');
  ok("act. 3 : relecture déclarée à nouveau", await page.evaluate(() => !!window.__valid.act3));

  /* ════════ ACTIVITÉ 4 — le jeu d'essais (audit du 19/11/2026) ════════ */
  for (const [id, v] of [["a4_a1","pompe ON"],["a4_a2","pompe OFF"],["a4_a3","pompe OFF"],
                         ["a4_a4","pompe ON"],["a4_a5","pompe OFF"]])
    await page.selectOption("#" + id, v);
  await bonne("a4_a6");
  await bonne("a4_m1");
  await bonne("a4_m2");
  /* l'audit : six « observé » faux validaient. Ici, six observés remplis à l'envers, et les essais pas tous exécutés */
  const FAUX = ["pompe OFF", "pompe ON", "pompe ON", "pompe OFF", "pompe ON", "pompe ON"];
  for (let i = 1; i <= 6; i++) await page.selectOption("#a4_o" + i, FAUX[i - 1]);
  await page.click('[data-check="4"]');
  ok("activité 4 : six « observé » qui ne disent pas ce que le banc affiche → refusée, et la page le dit",
     !(await page.evaluate(() => window.__valid.act4)) && (await page.textContent("#fb4")).includes("ne dit pas ce que le banc affiche"), await page.textContent("#fb4"));
  ok("activité 4 : un écart entre ATTENDU et OBSERVÉ est nommé", (await page.textContent("#fb4")).includes("C'est un écart"), await page.textContent("#fb4"));
  const OBS = ["pompe ON", "pompe OFF", "pompe OFF", "pompe ON", "pompe OFF", "pompe OFF, sans aucune alerte"];
  for (let i = 1; i <= 6; i++) await page.selectOption("#a4_o" + i, OBS[i - 1]);
  await page.click('[data-check="4"]');
  ok("activité 4 : six observés justes mais des essais non exécutés (39 et 40 faits à 8 h, pas à 7 h ; 250 jamais) → refusée",
     !(await page.evaluate(() => window.__valid.act4)) && (await page.textContent("#fb4")).includes("/ 6 tracés"), await page.textContent("#fb4"));
  /* les six essais du tableau, réellement exécutés : les deux entrées de chaque ligne */
  for (const [h, t] of [[25, 8], [55, 8], [25, 23], [39, 7], [40, 7]]) {
    await page.fill("#bHeure", String(t)); await page.dispatchEvent("#bHeure", "input");
    await page.fill("#bHumNum", String(h)); await page.waitForTimeout(120);
  }
  ok("banc : cinq essais tracés, le sixième reste à faire et le banc le nomme",
     /5 \/ 6 — il reste le n° 6/.test(await page.textContent("#v-essais")), await page.textContent("#v-essais"));
  await page.fill("#bHeure", "8"); await page.dispatchEvent("#bHeure", "input");
  await page.fill("#bHumNum", "250"); await page.waitForTimeout(150);
  ok("banc : 250 % (capteur débranché) est donné tel quel à la règle — l'écran affiche H: 250 et POMPE OFF, sans alerte (avant : ramené à 100 en silence)",
     (await page.textContent("#bL2")).includes("250") && (await lcd()) === "POMPE OFF" && (await page.textContent("#bHumVal")).trim() === "250", await page.textContent("#bL2"));
  ok("banc : les six essais du tableau sont cochés ✔", (await page.textContent("#v-essais")).startsWith("✔"), await page.textContent("#v-essais"));
  await page.fill("#bHum", "30"); await page.dispatchEvent("#bHum", "input"); await page.waitForTimeout(120);
  ok("banc : le curseur reprend la main après une valeur hors de 0–100", (await page.textContent("#bL2")).includes("H: 30 "), await page.textContent("#bL2"));
  await page.click('[data-check="4"]');
  ok("activité 4 validée (8/8 + six essais exécutés + six observés qui disent ce que le banc affiche)",
     (await page.textContent("#fb4")).includes("8 / 8") && (await page.evaluate(() => window.__valid.act4)), await page.textContent("#fb4"));
  await page.setViewportSize({ width: 390, height: 844 }); await page.waitForTimeout(150);
  ok("activité 4 · 390 px : le tableau d'essais est une fiche par essai, sans défilement de côté (avant : 150 px visibles sur 525)",
     await page.evaluate(() => { const t = document.querySelector("#act4 table.recette.fiches"); const r = t.rows[1]; return t.scrollWidth <= t.clientWidth + 1 && getComputedStyle(r).display === "block" && getComputedStyle(t.rows[0]).display === "none"; }));
  await shot(page, "act4_fiches_390", "#act4 table.recette.fiches");
  /* au téléphone, dès la séance 2, le banc est replié en tête de page : un bouton de l'activité y mène et le déplie */
  await page.locator("#act4 [data-vers-banc]").click(); await page.waitForTimeout(500);
  ok("activité 4 · 390 px : « Aller au banc d'essai » déplie le banc et y mène (le champ « valeur exacte » se voit)",
     await page.evaluate(() => { const c = document.getElementById("bancCard"), r = c.getBoundingClientRect(); return !c.classList.contains("entete-carte-pliee") && r.top < 300 && !!document.getElementById("bHumNum").offsetParent; }));
  await page.setViewportSize({ width: 1280, height: 900 }); await page.waitForTimeout(150);
  await shot(page, "act4_validee");

  /* ════════ L'ENQUÊTE — « POMPE ON… et l'eau ne coule pas » (audit du 19/11/2026) ════════ */
  /* Pascal, 19/11/2026 : l'enquête était facultative, faute de temps en séance 2. Le 05/12/2026 (« Oui »), la séquence
     passe à quatre séances : l'enquête ouvre la séance 3, en classe, et compte dans la progression (7 activités). */
  ok("la séance 2 est cochée par ses deux activités, et la progression dit 4 / 7",
     (await page.textContent("#done-s2")).trim() === "✔" && (await page.textContent("#progTxt")) === "4 / 7 activités validées", await page.textContent("#progTxt"));
  await page.click('.seance-tab[data-panel="s3"]'); await page.waitForTimeout(150);  /* le schéma se dessine à l'ouverture de sa séance */
  ok("enquête : en classe, elle ouvre la séance 3 (avant l'activité 5), sans pastille « Facultatif », avec son schéma dessiné (cinq points ① à ⑤) et quatre relevés",
     await page.evaluate(() => { const a = document.getElementById("act7"), b = document.getElementById("act5"), c = a && a.querySelector("figure.schema-sous-les-yeux .cac-corrige"), t = c ? c.textContent : "";
       return !!a && a.closest(".seance-panel").id === "s3" && !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING) && a.querySelectorAll(".releve").length === 4
           && !a.querySelector(".pastille-maison")
           && document.querySelector("#s3 .activite").id === "act7"
           && !!c && c.querySelectorAll(".cac-dessin *").length > 40 && ["①", "②", "③", "④", "⑤", "DISTRIBUER", "Ordre"].every(m => t.includes(m)); }));
  for (const id of ["e7_q1","e7_q2","e7_q4","e7_q5","e7_q6"]) await bonne(id);
  await page.selectOption("#e7_q3", "CONVERTIR — la pompe");
  await page.fill("#e7_just", "Je pense que le réservoir est vide. Pour le vérifier, je regarde le niveau de l'eau. Si j'ai raison, le tuyau n'est plus dans l'eau.");
  await page.click('[data-check="7"]');
  ok("enquête : 5 / 6 avec un maillon faux (le relais pris pour la pompe) → refusée",
     (await page.textContent("#fb7")).includes("5 / 6") && (await page.textContent("#fb7")).includes("trois maillons") && !(await page.evaluate(() => window.__valid.act7)), await page.textContent("#fb7"));
  await bonne("e7_q3");
  await page.fill("#e7_just", "");
  await page.click('[data-check="7"]');
  ok("verrou de rédaction : enquête refusée sans la vérification écrite du jardin D", (await page.textContent("#fb7")).includes("jardin D"), await page.textContent("#fb7"));
  await page.fill("#e7_just", "Je pense que le réservoir est vide. Pour le vérifier, je regarde le niveau de l'eau. Si j'ai raison, le tuyau n'est plus dans l'eau.");
  await page.click('[data-check="7"]');
  ok("enquête validée (6/6 + vérification écrite)", (await page.textContent("#fb7")).includes("6 / 6") && (await page.evaluate(() => window.__valid.act7)), await page.textContent("#fb7"));
  /* les trois maillons justes et l'écrit, une autre réponse fausse : 5 / 6 → validée (le critère l'annonce) */
  await page.selectOption("#e7_q1", "non : à 8 h, on est hors de la plage d'arrosage");
  await page.click('[data-check="7"]');
  ok("enquête : 5 / 6, les trois maillons justes et l'écrit → validée",
     (await page.textContent("#fb7")).includes("5 / 6") && (await page.evaluate(() => window.__valid.act7)), await page.textContent("#fb7"));
  await bonne("e7_q1");
  await page.click('[data-check="7"]');
  await shot(page, "enquete_validee", "#act7");
  ok("enquête validée : elle compte dans la progression (5 / 7)",
     (await page.textContent("#progTxt")) === "5 / 7 activités validées", await page.textContent("#progTxt"));

  /* ════════ ACTIVITÉ 5 — la démonstration de l'hystérésis, dans l'atelier du programme (31/10/2026) ════════ */
  await page.click('.seance-tab[data-panel="s3"]');
  for (const id of ["a5_q1","a5_q2","a5_q3","a5_q4","a5_q5"]) await bonne(id);
  await page.fill("#a5_diag", "La pompe change d'état 6 fois en 70 secondes alors que l'humidité n'a varié que de 2 points. Le relais s'use à chaque manœuvre, la pompe démarre sans cesse, et l'eau arrive par à-coups qui ne descendent jamais aux racines.");
  ok("atelier · prog3 n'est plus une zone où écrire : cachée, en lecture seule, elle porte le Python écrit par les blocs",
     await page.evaluate(() => { const t = document.getElementById("prog3"); return t.hidden && t.readOnly && !t.checkVisibility() && t.value.includes("while True:") && t.value.includes("if H < SEUIL:"); }));

  /* le banc du haut garde son rôle (activités 3 et 4) : sa démonstration un seuil / deux seuils reste vraie */
  await page.click('.seance-tab[data-panel="s2"]');
  await page.check('input[name="bMode"][value="un"]');
  await page.click("#btnRAZ");
  await page.click("#btnTrembler"); await page.waitForTimeout(3800);
  const nUn = parseInt(await page.textContent("#bCompteur"), 10);
  ok("banc : en UN seuil, la mesure qui tremble affole la pompe", nUn >= 4, nUn + " basculements");
  await shot(page, "banc_clignotement", "#bancCard");

  await page.check('input[name="bMode"][value="deux"]');
  await page.click("#btnRAZ");
  await page.click("#btnTrembler"); await page.waitForTimeout(3800);
  const nDeux = parseInt(await page.textContent("#bCompteur"), 10);
  ok("banc : en DEUX seuils, le MÊME tremblement n'affole plus la pompe", nDeux <= 1, nDeux + " basculement(s)");
  ok("banc : la démonstration est probante (au moins 4 basculements évités)", nUn - nDeux >= 4, nUn + " → " + nDeux);
  await shot(page, "banc_hysteresis", "#bancCard");
  const expBanc = await page.evaluate(() => JSON.stringify(window.__exp));
  ok("atelier · le tremblement du banc ne coche plus les verrous de l'activité 5 (ils se cochent dans l'atelier, qui exécute le programme de l'élève)",
     !/"clignote"|"hysteres"/.test(expBanc), expBanc);

  await page.click('.seance-tab[data-panel="s3"]');
  /* d) 1. le programme de départ, sur le tremblement */
  const dep = await essaiAtelier(page, "tremblement");
  ok("atelier · le programme de départ (SEUIL = 40, SI H < SEUIL ALORS allumer SINON éteindre), sur le tremblement : la pompe s'affole, et le verrou « pompe affolée » se coche",
     dep.n >= 4 && dep.bilan.includes("s'affole") && (await page.textContent("#v-clign")).startsWith("✔"), dep.n + " basculements · « " + dep.bilan.slice(0, 70) + " »");
  /* c) un programme faux qui CONTIENT « 35 », « 45 » et « elif » : l'ancien vérificateur l'aurait accepté */
  await construireAuClavier(page, PROGRAMMES.sinonEteint);
  const faux = await essaiAtelier(page, "tremblement");
  await page.fill("#a5_n1", String(dep.n));
  await page.fill("#a5_n2", String(faux.n));
  await page.click('[data-check="5"]');
  const fbFaux = await page.textContent("#fb5"), pyFaux = await page.inputValue("#prog3");
  ok("atelier · CHECKS[5] juge le programme par son exécution : « SINON éteindre » (35, 45 et elif dans le Python) est refusé, et la vraie matinée est nommée",
     pyFaux.includes("35") && pyFaux.includes("45") && pyFaux.includes("elif") && !fbFaux.includes("Excellent") && /vraie matinée, la pompe bascule \d+ fois/.test(fbFaux),
     fbFaux.slice(fbFaux.indexOf("Ton programme"), fbFaux.indexOf("Ton programme") + 120));
  /* c) le bon programme, au clavier, puis d) 2. le même tremblement */
  await construireAuClavier(page, PROGRAMMES.bon);
  const bonT = await essaiAtelier(page, "tremblement");
  ok("atelier · ton programme à deux seuils, sur le même tremblement : au plus un basculement, et le verrou « pompe calmée » se coche",
     bonT.n <= 1 && (await page.textContent("#v-hyst")).startsWith("✔"), bonT.n + " basculement(s)");
  await page.fill("#a5_n1", String(dep.n));
  await page.fill("#a5_n2", String(bonT.n));
  await essaiAtelier(page, "matinee");
  for(const i of [1,2]) await page.check("#a5_relue_"+i);
  await page.click('[data-check="5"]');
  ok("activité 5 validée (5/5 + diagnostic + programme qui passe les deux essais de l'atelier + démonstration)",
     (await page.textContent("#fb5")).includes("5 / 5") && (await page.evaluate(() => window.__valid.act5)),
     await page.textContent("#fb5"));
  const pyBon = await page.inputValue("#prog3");
  await shot(page, "act5_validee", "#atelier");

  /* ════════ ACTIVITÉ 6 — réinvestissement sans squelette, dans l'éditeur Python (05/11/2026) ════════ */
  ok("séance 3 cochée par l'enquête et l'activité 5", (await page.textContent("#done-s3")).trim() === "✔", await page.textContent("#done-s3"));
  await page.click('.seance-tab[data-panel="s4"]'); await page.waitForTimeout(100);  /* séance 4 depuis le 05/12/2026 */
  const depart6 = await page.evaluate(() => { const i = window.EditeurPython && window.EditeurPython.instance("reinv"); return i ? i.depart : null; });
  ok("act. 6 · l'éditeur Python est monté, avec la carte simulée du lampadaire, et sans squelette (le code de départ n'est que des commentaires)",
     await page.evaluate(() => document.querySelector("#edpy-a6").classList.contains("editeur-py--actif") && document.querySelector("#edpy-a6").dataset.simulation === "carte-lampadaire")
     && depart6 !== null && depart6.split("\n").every(l => !l.trim() || l.trim().startsWith("#")), JSON.stringify(depart6).slice(0, 80));
  /* avant de programmer : les deux chaînes du lampadaire, cinq étiquettes (19/11/2026, la preuve sur un objet nouveau) */
  ok("act. 6 · les deux chaînes du lampadaire : un schéma à compléter, cinq cases, sept étiquettes dont deux leurres",
     await page.evaluate(() => { const c = document.querySelector("#act6 .cac.cac-pret:not(.cac-corrige)"); return !!c && c.querySelectorAll(".cac-case").length === 5 && c.querySelectorAll(".cac-lab").length === 7; }));
  await page.locator('#act6 .cac:not(.cac-corrige) .cac-case[data-cle="convertir.fonction"]').click();
  await page.locator('#act6 .cac:not(.cac-corrige) .cac-lab[data-v="CONVERTIR"]').click();
  ok("act. 6 · une étiquette posée sur la lampe coche son groupe", (await page.inputValue("#a6_c2")) === "CONVERTIR", await page.inputValue("#a6_c2"));
  await bonne("a6_q1");
  await page.fill("#a6_just", "J'allume à 20 et j'éteins à 60, soit une bande de 40 points, parce que la luminosité varie beaucoup au crépuscule : nuages, phares, reflets.");
  for (let i=1;i<=2;i++) await page.check("#a6_relue_"+i);
  await page.click('[data-check="6"]');
  ok("act. 6 · refusée tant que le programme n'a pas été exécuté (la page juge ce qu'il fait)", (await page.textContent("#fb6")).includes("exécute-le d'abord"));
  await page.evaluate(() => document.addEventListener("editeur-py:fin", e => { if (e.detail.champ === "reinv") window.__n6 = (window.__n6 || 0) + 1; }));
  const execA6 = async (code) => {
    await page.fill("#reinv", code);
    const n0 = await page.evaluate(() => window.__n6 || 0);
    await page.click("#edpy-a6 .editeur-py-executer");
    await page.waitForFunction(k => (window.__n6 || 0) > k, n0, { timeout: 30000 });
    await page.click('[data-check="6"]');
    return { fb: await page.textContent("#fb6"), console: await page.locator("#edpy-a6 .editeur-py-console").innerText() };
  };
  const L6 = (c) => "while True:\n    L = lire_luminosite()\n" + c;
  const essais6 = [
    ["le pseudo-code d'avant (SI … ALORS) s'arrête sur une erreur expliquée", "SEUIL_BAS = 20\nSI L < SEUIL_BAS ALORS\n    allumer lampadaire\n", /s'arrête sur une erreur/],
    ["un seul seuil (if / else) s'affole et le retour le dit", L6("    if L < 30:\n        allumer_lampadaire()\n    else:\n        eteindre_lampadaire()\n"), /7 basculement\(s\) le soir[\s\S]*Avec un seul seuil/],
    ["deux seuils mais un « else » qui éteint : refusé, le else nommé", L6("    if L < 20:\n        allumer_lampadaire()\n    elif L > 60:\n        eteindre_lampadaire()\n    else:\n        eteindre_lampadaire()\n"), /15 basculement\(s\) le soir[\s\S]*Ton « else »/],
    ["seuils inversés : éteint à la nuit noire, allumé en plein jour", L6("    if L > 60:\n        allumer_lampadaire()\n    elif L < 20:\n        eteindre_lampadaire()\n"), /nuit noire, le lampadaire était éteint[\s\S]*en plein jour, il était encore allumé/],
    ["seuils croisés (60 / 20) : il s'affole, seuils « trop proches, ou croisés »", "SEUIL_BAS = 60\nSEUIL_HAUT = 20\n" + L6("    if L < SEUIL_BAS:\n        allumer_lampadaire()\n    elif L > SEUIL_HAUT:\n        eteindre_lampadaire()\n"), /9 le matin[\s\S]*trop proches, ou croisés/],
    ["le 35-45 de la pompe : bande trop étroite, refusé", L6("    if L < 35:\n        allumer_lampadaire()\n    elif L > 45:\n        eteindre_lampadaire()\n"), /3 basculement\(s\) le soir/],
    ["sans boucle : il ne lit la lumière qu'une fois, le retour demande une boucle", "L = lire_luminosite()\nif L < 20:\n    allumer_lampadaire()\nelif L > 60:\n    eteindre_lampadaire()\n", /il lui faut une boucle/],
  ];
  for (const [nom, code, attendu] of essais6) {
    const r = await execA6(code);
    ok("act. 6 · " + nom, !r.fb.includes("Bravo") && !r.fb.includes("Excellent") && !r.fb.includes("Très bien") && attendu.test(r.fb), r.fb.slice(r.fb.indexOf("Ton programme"), r.fb.indexOf("Ton programme") + 160));
  }
  const BON6 = "SEUIL_BAS = 20\nSEUIL_HAUT = 60\n" + L6("    if L < SEUIL_BAS:\n        allumer_lampadaire()\n    elif L > SEUIL_HAUT:\n        eteindre_lampadaire()\n");
  const rBon = await execA6(BON6);
  ok("act. 6 · le bon programme passe la nuit : un basculement le soir (19 h 10), un le matin (6 h 09), allumé la nuit, éteint le jour",
     /19 h 10 — L = 18 → 💡/.test(rBon.console) && /6 h 09 — L = 61 → 🌙/.test(rBon.console)
     && /le soir[^:]*: 1 basculement[\s\S]*nuit noire, le lampadaire était allumé[\s\S]*le matin[^:]*: 1 basculement[\s\S]*en plein jour, il était éteint/.test(rBon.console),
     rBon.console.split("\n").slice(0, 2).join(" | "));
  ok("act. 6 · le bon programme ne suffit pas : une seule étiquette juste sur 5 dans les chaînes du lampadaire → refusée",
     rBon.fb.includes("2 / 6") && rBon.fb.includes("chaînes du lampadaire") && !(await page.evaluate(() => window.__valid.act6)), rBon.fb);
  for (const [id, v] of [["a6_c1", "DISTRIBUER"], ["a6_c3", "Ordre"], ["a6_c4", "Énergie électrique"], ["a6_c5", "Énergie cinétique"]]) await page.selectOption("#" + id, v);
  await page.click('[data-check="6"]');
  ok("act. 6 : le programme modifié impose une nouvelle relecture", (await page.textContent("#fb6")).includes("0/2 critères déclarés") && !(await page.evaluate(() => !!window.__valid.act6)));
  for (let i=1;i<=2;i++) await page.check("#a6_relue_"+i);
  await page.click('[data-check="6"]');
  ok("activité 6 validée (4 étiquettes justes sur 5 — la sortie de la lampe dite « cinétique » —, programme exécuté sur la nuit simulée, justification et relecture déclarées)",
     (await page.textContent("#fb6")).includes("5 / 6") && (await page.evaluate(() => window.__valid.act6)), await page.textContent("#fb6"));
  await page.selectOption("#a6_c5", "Énergie lumineuse");
  await page.click('[data-check="6"]');
  ok("activité 6 : les cinq étiquettes justes → 6 / 6", (await page.textContent("#fb6")).includes("6 / 6") && !(await page.textContent("#fb6")).includes("Justifie") && !(await page.textContent("#fb6")).includes("Ton programme"), await page.textContent("#fb6"));
  await page.locator("#act6 details.correction > summary").click(); await page.waitForTimeout(350);
  ok("act. 6 · la correction porte les deux chaînes du lampadaire, dessinées et complètes",
     await page.evaluate(() => { const c = document.querySelector("#act6 details.correction .cac.cac-corrige"), t = c ? c.textContent : "";
       return !!c && !c.querySelector(".cac-case") && ["DISTRIBUER", "CONVERTIR", "Ordre", "lumineuse", "Lampe à LED"].every(m => t.includes(m)); }));
  await page.locator("#act6 details.correction > summary").click();
  await page.fill("#reinv", BON6 + "# une ligne de plus\n");
  await page.click('[data-check="6"]');
  ok("act. 6 · un programme changé après son exécution doit être exécuté encore avant d'être vérifié",
     (await page.textContent("#fb6")).includes("exécute-le encore"));
  await page.fill("#reinv", BON6);
  const n6 = await page.evaluate(() => window.__n6 || 0);
  await page.click("#edpy-a6 .editeur-py-executer");
  await page.waitForFunction(k => (window.__n6 || 0) > k, n6, { timeout: 30000 });
  for (let i=1;i<=2;i++) await page.check("#a6_relue_"+i);
  await page.click('[data-check="6"]');
  await shot(page, "act6_validee");

  /* ════════ le billet de sortie (règle d'or n°330, 27/11/2026) : seul, sans aide, sur un objet neuf ════════ */
  {
    const avant = await page.evaluate(() => document.querySelector(".seance-panel.active").id);
    await page.click('.seance-tab[data-panel="s4"]'); await page.waitForTimeout(100);
    const b = await page.evaluate(() => {
      const s = document.getElementById("billetSortie"); if (!s) return null;
      const corr = s.querySelector("details.correction");
      const bonus = [...document.querySelectorAll("section.card h2")].find(h => /🎁 Bonus/.test(h.textContent));
      return { visible: s.checkVisibility(), zones: s.querySelectorAll("textarea[data-save]").length,
        etayages: s.querySelectorAll("details.etayage").length, boutons: s.querySelectorAll("button").length,
        criteres: (corr.textContent.match(/Critère/g) || []).length, contre: (corr.textContent.match(/✘/g) || []).length,
        avantBonus: !!bonus && s.nextElementSibling === bonus.closest("section"),
        panneau: s.closest(".seance-panel") && s.closest(".seance-panel").id };
    });
    ok("billet de sortie : il existe, visible à la séance 4", !!b && b.visible && b.panneau === "s4", JSON.stringify(b));
    ok("billet de sortie : deux zones gardées, deux versions étayées", !!b && b.zones === 2 && b.etayages === 2);
    ok("billet de sortie : une correction à deux critères, avec des contre-exemples, et aucun bouton",
       !!b && b.criteres === 2 && b.contre >= 2 && b.boutons === 0, JSON.stringify(b));
    ok("billet de sortie : juste avant le Bonus", !!b && b.avantBonus);
    await page.fill("#bs_4e_C9_1_1", "SI T > 28 ET heure >= 7 ET heure <= 17");
    await page.click('.seance-tab[data-panel="' + avant + '"]'); await page.waitForTimeout(80);
  }

  /* ════════ progression, persistance ════════ */
  ok("progression : 7 / 7 activités validées, l'enquête comprise", (await page.textContent("#progTxt")) === "7 / 7 activités validées", await page.textContent("#progTxt"));
  const coches = await page.evaluate(() => ["s1","s2","s3","s4"].map(s => document.getElementById("done-" + s).textContent.trim()).join(""));
  ok("onglets : les 4 séances cochées ✔", coches === "✔✔✔✔", coches);
  ok("tableau de bord : les 7 lignes cochées (six activités, et l'enquête)",
     await page.locator("#tachesBandeau .tache.fait").count() === 7);
  await page.fill("#bilan1", "J'ai appris qu'un programme peut être juste et inutilisable.");
  await page.check('input[name="conf_c91"][value="3"]');
  await page.check('input[name="conf_c93"][value="3"]');
  ok("bilan : le rappel d'hypothèse est affiché", await page.isVisible("#rappelHyp"));
  await shot(page, "bilan_6sur6");

  await page.waitForTimeout(900);
  await page.reload(); await page.waitForTimeout(700);
  ok("persistance : progression 7/7 restaurée après rechargement", (await page.textContent("#progTxt")).includes("7 / 7"));
  ok("persistance : les essais du banc et les réponses de l'enquête reviennent",
     (await page.textContent("#v-essais")).startsWith("✔") && (await page.inputValue("#e7_q5")) === BONNE.e7_q5 && (await page.inputValue("#a1_f6")) === "Énergie cinétique" && (await page.inputValue("#a6_c5")) === "Énergie lumineuse");
  ok("persistance : réponses restaurées (prog3 contient les deux seuils)",
     (await page.inputValue("#prog3")).includes("35") && (await page.inputValue("#prog3")).includes("45"));
  ok("persistance : verrous du banc restaurés (frontières cochées)",
     (await page.textContent("#v-front")).startsWith("✔"));
  ok("billet de sortie : la réponse écrite survit au rechargement",
     (await page.inputValue("#bs_4e_C9_1_1")) === "SI T > 28 ET heure >= 7 ET heure <= 17");
  ok("atelier · persistance : le programme revient tel quel après rechargement (blocs, Python, verrous de l'atelier)",
     (await page.inputValue("#prog3")) === pyBon && (await page.inputValue("#at_n")) === "2" && (await page.inputValue("#at_sb")) === "35" &&
     (await page.inputValue("#at_b2_ref")) === "SEUIL_HAUT" && (await page.inputValue("#at_sinon_act")) === "rien" &&
     (await page.evaluate(() => document.getElementById("atPy").textContent.includes("pass   # rien : la pompe garde son état"))) &&
     (await page.textContent("#v-clign")).startsWith("✔") && (await page.textContent("#v-hyst")).startsWith("✔"));
  await shot(page, "persistance");

  /* ════════ règles d'or vérifiables à l'écran ════════ */
  ok("règle n°4 : UN SEUL bouton QCM dans la séquence", await page.locator("a.btn.qcm").count() === 1);
  ok("règle n°101 : 3 boutons « séance suivante » (quatre séances)", await page.locator("button.vers-seance").count() === 3);
  await page.click('.seance-tab[data-panel="s1"]');
  await page.locator('button.vers-seance[data-vers="s2"]').click();
  await page.waitForTimeout(250);
  ok("règle n°101 : le bouton bascule réellement sur la séance suivante",
     await page.locator("#s2.active").count() === 1);

  ok("règle n°122 : sélecteur de parcours dans la barre d'outils (3 boutons : 🅱, 🅲, tout afficher — la version 🅰 est retirée)",
     await page.locator(".toolbar .parcours-btn").count() === 3);
  await page.click('.parcours-btn[data-choix="c"]');
  await page.waitForTimeout(200);
  ok("règle n°122 : choisir 🅲 masque les blocs propres au parcours 🅱",
     await page.evaluate(() => document.body.classList.contains("parcours-c") &&
       [...document.querySelectorAll('[data-parcours="b"]')].every(e => getComputedStyle(e).display === "none")));
  ok("règle n°122 : le choix ne retire AUCUNE question",
     await page.evaluate(() => [...document.querySelectorAll("input[id],select[id],textarea[id]")]
       .filter(e => e.closest("[data-parcours]")).length === 0));
  await page.click('.parcours-btn[data-choix="tous"]');
  await page.waitForTimeout(200);

  /* — lot du 05/10/2026 : encart sans compte (mode mixte conservé), version 🅰 retirée —
     Le contenu de Vittascience (blocs, Python, réouverture) a été mesuré à la main et n'est pas rejoué ici :
     service externe. On éprouve ce que NOTRE page promet. */
  {
    const hrefs = await page.$$eval("a.vs-lien", a => a.map(x => x.getAttribute("href")));
    ok("gestes · l'unique lien-bouton garde l'éditeur en ?mode=mixed (l'activité 3 va des blocs au Python)",
       hrefs.length === 1 && /^https:\/\/fr\.vittascience\.com\/python\/\?mode=mixed(&|&amp;|$)/.test(hrefs[0]), hrefs.join(" | "));

    const choix = await page.$$eval(".parcours-btn", b => b.map(x => x.dataset.choix).join(","));
    const texte = await page.evaluate(() => document.body.textContent);
    ok("gestes · plus de version 🅰 : ni bouton, ni carte, ni « matériel réel », ni « J'ai le matériel »",
       choix === "b,c,tous" && !/🅰/.test(texte) && !/Matériel réel/i.test(texte) && !/J'ai le matériel/i.test(texte),
       "boutons : " + choix);

    const consigne = await page.locator("#s2 .consigne").first().textContent();
    // règle d'or n°342 (18/11/2026) : une action par ligne — « Nomme ton fichier… » et « Télécharge-le » sont deux
    // étapes numérotées ; on lit le texte tel qu'il s'affiche (innerText : un <br> y est un retour à la ligne)
    const consigneLue = await page.locator("#s2 .consigne").first().evaluate(e => e.innerText);
    ok("gestes · la consigne de l'activité 3 dit « Nomme ton fichier 4e-JARDIN-TON NOM », puis « Télécharge-le (geste 3) », une étape par ligne (éditeur intégré, 04/11/2026 ; plus « Enregistre sous » ; n°342)",
       /Nomme ton fichier 4e-JARDIN-TON NOM\.\n⑥ Télécharge-le \(geste 3\)/.test(consigneLue) && !/Enregistre sous/.test(consigne),
       consigneLue.trim().slice(0, 140));
    ok("gestes · la consigne de l'activité 3 limite le volet Python à ce que la consigne demande (« Dans le volet Python, change seulement ce que la consigne demande. » puis « Le reste, fais-le avec les blocs. », chacun sur sa ligne)",
       /Dans le volet Python, change seulement ce que la consigne demande\.\nLe reste, fais-le avec les blocs\./.test(consigneLue));

    await page.evaluate(() => document.querySelectorAll(".gestes-outil img").forEach(i => { i.loading = "eager"; }));
    await page.waitForTimeout(800);
    const imgs = await page.$$eval(".gestes-outil img", l => l.map(i => ({ charge: i.complete && i.naturalWidth > 0, alt: (i.getAttribute("alt") || "").trim().length })));
    ok("gestes · les " + imgs.length + " captures de Windows de l'encart se chargent, toutes avec un texte alternatif (depuis le 05/11/2026, l'éditeur n'y est plus en image : il y est en vrai)",
       imgs.length === 4 && imgs.every(i => i.charge && i.alt > 20),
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
    const ctxA = await navigateur.newContext({ viewport: { width: 390, height: 844 } });
    await ctxA.addInitScript(() => localStorage.setItem("seq_4e_C9_jardin-connecte", JSON.stringify({ exp: { parcours: "a" } })));
    const pA = await ctxA.newPage();
    await pA.goto(url(SEQ));
    await pA.waitForTimeout(400);
    const classeA = await pA.evaluate(() => document.body.className);
    const noteA = await pA.locator("#parcoursNote").textContent();
    ok("gestes · un ancien choix « a » mémorisé retombe sur « tous » (rien n'est masqué à tort)",
       !/parcours-/.test(classeA) && /tous/.test(noteA), noteA.trim());
    await ctxA.close();
  }

  await page.click("#btnEssentiel");
  ok("règle n°29 : le mode essentiel masque les corrections, et la page n'a plus de référentiel (n°298)",
     await page.evaluate(() => document.body.classList.contains("essentiel") &&
       [...document.querySelectorAll("details.correction")].every(e => e.offsetParent === null) && !document.querySelector(".referentiel-card")));
  await shot(page, "mode_essentiel");
  await page.click("#btnEssentiel");

  ok("règle n°135 : tout tableau de 3 colonnes ou plus a un séparateur ou une alternance",
     await page.evaluate(() => [...document.querySelectorAll("table")]
       .filter(t => t.rows.length > 2 && t.rows[0].cells.length >= 3)
       .every(t => {
         const c = t.rows[1].cells[1]; if (!c) return true;
         const st = getComputedStyle(c);
         const separ = parseFloat(st.borderLeftWidth) > 0 || parseFloat(st.borderRightWidth) > 0;
         const zebre = getComputedStyle(t.rows[1]).backgroundColor
                    !== getComputedStyle(t.rows[2]).backgroundColor;
         return separ || zebre;
       })));

  ok("règle n°117 : chaque figure porte un alt long et une description dépliable",
     await page.evaluate(() => {
       const figs = [...document.querySelectorAll("img.figure")];
       return figs.length >= 4 && figs.every(i => (i.getAttribute("alt")||"").length >= 120)
              && figs.every(i => i.getAttribute("aria-describedby") &&
                   document.getElementById(i.getAttribute("aria-describedby")));
     }));
  await page.click('.seance-tab[data-panel="s1"]');   /* la figure doit être dans le panneau visible */
  await page.waitForTimeout(200);
  await page.locator("#act2 img.figure").first().click();
  ok("règle n°92 : la loupe ouvre l'image en grand", await page.isVisible(".loupe-fond[data-ouvert]"));
  await page.keyboard.press("Escape");
  ok("loupe : Échap referme", !(await page.isVisible(".loupe-fond[data-ouvert]")));
  ok("séquence : zéro erreur JS sur tout le parcours", erreursJS.length === 0, erreursJS.join(" | "));

  /* ════════ L'ANIMATION « la pompe qui s'affole » (act. 5 b, 30/10/2026) ════════
     Le banc commun (_outils/lecteur_pas_a_pas/banc_lecteur.py) la parcourt à 1280 / 390 px, en mouvement réduit, à
     l'impression et par son lien. Ici : ce qui lui est propre — la prédiction, et les nombres de la trace. */
  {
    const ANIM = "#pompe-pas-a-pas";
    const compte = async (p) => (await p.textContent(ANIM + ' [data-lpp="compte"]')).trim();
    const errAnim = [];

    /* 1. « Regarder » s'arrête à la prédiction. La voix est remplacée par un fichier qui finit tout de suite. */
    const ctxR = await navigateur.newContext({ viewport: { width: 1280, height: 900 } });
    await ctxR.addInitScript(() => {
      HTMLMediaElement.prototype.play = function () { setTimeout(() => this.dispatchEvent(new Event("ended")), 60); return Promise.resolve(); };
    });
    const pr = await ctxR.newPage();
    pr.on("pageerror", e => errAnim.push(String(e)));
    await pr.goto(url(SEQ)); await pr.waitForTimeout(400);
    await pr.click("#tab-s3"); await pr.locator(ANIM).scrollIntoViewIfNeeded();
    const total = await compte(pr);
    const voixManquantes = [];
    for (let k = 1; k <= 9; k++) for (const e of [".ogg", ".mp3"])
      if (!fs.existsSync(path.join(LOT, "Audio", "pompe_etape" + k + e))) voixManquantes.push(k + e);
    ok("animation de la pompe : 9 étapes, et ses 18 fichiers de voix (.ogg et .mp3)",
       total === "Étape 1 / 9" && voixManquantes.length === 0, total + (voixManquantes.length ? " · manquent " + voixManquantes.join(", ") : ""));
    for (let k = 2; k <= 5; k++) { await pr.click(ANIM + ' [data-lpp="suiv"]'); await pr.waitForTimeout(80); }
    await pr.click(ANIM + ' [data-lpp="regarder"]');
    await pr.waitForTimeout(6500);
    const arret = await compte(pr);
    const regarder = (await pr.textContent(ANIM + ' [data-lpp="regarder"]')).trim();
    const predVisible = await pr.isVisible("#ppaPrediction");
    ok("animation : « Regarder » s'arrête à la prédiction (étape 6) tant que l'élève n'a pas répondu",
       arret === "Étape 6 / 9" && regarder === "▶ Regarder" && predVisible, arret + " · bouton « " + regarder + " »");
    await shot(pr, "animation_prediction", ANIM);
    await pr.locator("#ppaPrediction [data-pred]").nth(1).click();
    await pr.waitForTimeout(300);
    const apres = await compte(pr);
    const rappel = await pr.isVisible("#ppaRappel") ? (await pr.textContent("#ppaRappel")) : "";
    ok("animation : la réponse mène à l'étape 7, qui rappelle la prédiction",
       apres === "Étape 7 / 9" && rappel.includes("garde son état"), apres + " · « " + rappel.slice(0, 60) + " »");
    await ctxR.close();

    /* 2. Les nombres, image finale de chaque étape (mouvement réduit) : ceux de la trace et du banc. */
    const ctxF = await navigateur.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: "reduce" });
    const pf = await ctxF.newPage();
    pf.on("pageerror", e => errAnim.push(String(e)));
    await pf.goto(url(SEQ)); await pf.waitForTimeout(400);
    await pf.click("#tab-s3"); await pf.locator(ANIM).scrollIntoViewIfNeeded();
    const lire = () => pf.evaluate(() => ({
      un: document.querySelector('#ppaChrono [data-voie="un"] .ma-compte').textContent,
      deux: document.querySelector('#ppaChrono [data-voie="deux"] .ma-compte').textContent,
      console: document.querySelector("#ppaAlgo .ma-console-ligne").textContent
    }));
    const aller = async (n) => { while (await compte(pf) !== "Étape " + n + " / 9") { await pf.click(ANIM + ' [data-lpp="suiv"]'); await pf.waitForTimeout(60); } };
    await aller(3);
    const e3 = await lire();
    ok("animation : un seul seuil, 6 basculements, et la console finit sur la dernière ligne de la trace (étape 3)",
       e3.un === "6 basculements" && e3.console === "10:32:12  H=41  POMPE OFF", e3.un + " · « " + e3.console + " »");
    await aller(7);
    const e7 = await lire();
    await aller(8);
    const e8 = await lire();
    ok("animation : deux seuils, 0 basculement sur la même trace (étape 7), puis 1 quand le sol sèche sous 35 (étape 8)",
       e7.deux === "0 basculement" && e8.deux === "1 basculement" && e8.console === "10:32:42  H=34  POMPE ON",
       e7.deux + " → " + e8.deux + " · « " + e8.console + " »");
    await shot(pf, "animation_deux_seuils", ANIM);
    /* 3. À l'impression : l'animation se retire, le chronogramme fixe s'imprime (son volet s'ouvre). */
    await pf.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
    await pf.emulateMedia({ media: "print" });
    const impr = await pf.evaluate(() => ({
      anim: getComputedStyle(document.getElementById("pompe-pas-a-pas")).display,
      volet: document.getElementById("ppaFixe").open,
      img: !!document.querySelector('#ppaFixe img[src="Images/hysteresis_chronogramme.svg"]')
    }));
    await pf.emulateMedia({ media: "screen" });
    await pf.evaluate(() => window.dispatchEvent(new Event("afterprint")));
    ok("animation : à l'impression, elle se retire et le chronogramme fixe s'imprime à sa place",
       impr.anim === "none" && impr.volet && impr.img, JSON.stringify(impr));
    await ctxF.close();
    ok("animation : zéro erreur JS", errAnim.length === 0, errAnim.join(" | "));
  }

  /* ════════ L'ATELIER DU PROGRAMME (act. 5 c et d, 31/10/2026) ════════
     Les cinq programmes du cahier des charges, construits au clavier ; ce que l'atelier affiche pour chacun, sur le
     tremblement et sur la vraie matinée ; le clavier ; 390 px ; le pas à pas et le mouvement réduit ; l'impression et
     la page sans JavaScript ; la place (sous l'animation, dans la séance 3, hors du volet « Rappel ») ; aucun réseau. */
  {
    const errAt = [], reseau = [];
    const ctxA = await navigateur.newContext({ viewport: { width: 1280, height: 900 } });
    const pa = await ctxA.newPage();
    pa.on("pageerror", e => errAt.push(String(e)));
    pa.on("request", r => { if (!r.url().startsWith("file:") && !r.url().startsWith("data:")) reseau.push(r.url()); });
    await pa.goto(url(SEQ)); await pa.waitForTimeout(400);
    ok("atelier · au chargement, aucun verrou ouvert (window.__exp vide)", (await pa.evaluate(() => JSON.stringify(window.__exp))) === "{}");
    await pa.click("#tab-s3"); await pa.waitForTimeout(150);
    const place = await pa.evaluate(() => {
      const at = document.getElementById("atelier"), anim = document.getElementById("pompe-pas-a-pas"), q4 = document.getElementById("a5_q4");
      const apres = (a, b) => !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING);
      return { s3: !!at.closest("#s3"), volet: !!at.closest("#ouverture"), sousAnim: apres(anim, at) && apres(at, q4),
               entre: [...document.querySelectorAll("#act5 h4")].map(h => h.textContent.trim().slice(0, 2)).join(" ") };
    });
    ok("atelier · juste sous l'animation, à la place de c) et d), dans la séance 3 — rien de lui dans le volet « Rappel »",
       place.s3 && !place.volet && place.sousAnim, JSON.stringify(place));
    const dep0 = await pa.evaluate(() => document.getElementById("prog3").value);
    ok("atelier · état de départ : le programme à un seul seuil de a), et son Python (SEUIL = 40, if H < SEUIL, else, commander_relais)",
       (await pa.textContent("#atQuel")).includes("programme de départ") &&
       ["SEUIL = 40", "pompe_allumee = False", "while True:", "    H = lire_humidite()", "    if H < SEUIL:", "        pompe_allumee = True", "    else:",
        "        pompe_allumee = False", "    commander_relais(pompe_allumee)"].every(l => dep0.split("\n").includes(l)), dep0.replace(/\n/g, " ⏎ "));

    /* les cinq programmes */
    const R = {};
    R.depart = { t: await essaiAtelier(pa, "tremblement"), m: await essaiAtelier(pa, "matinee") };
    await shot(pa, "atelier_depart_matinee", "#atelier");
    for (const nom of ["sinonEteint", "inverses", "croisees", "bon"]) {
      await construireAuClavier(pa, PROGRAMMES[nom]);
      R[nom] = { t: await essaiAtelier(pa, "tremblement"), m: await essaiAtelier(pa, "matinee"), py: await pa.inputValue("#prog3") };
      if (nom === "bon") await shot(pa, "atelier_bon_matinee", "#atelier");
    }
    const resume = n => n + " : " + R[n].t.n + " / " + R[n].m.n;
    ok("atelier · un seul seuil (départ) : le tremblement fait basculer la pompe au moins 4 fois (et la matinée aussi)",
       R.depart.t.n >= 4 && R.depart.m.n >= 4, resume("depart"));
    const se = R.sinonEteint.m, k1 = se.lignes.findIndex(l => /POMPE ON/.test(l));
    const maxApres = Math.max(...se.lignes.slice(k1).map(hDe));
    ok("atelier · deux seuils mais SINON éteindre : le tremblement passe, la vraie matinée montre la pompe qui bat et le sol qui n'atteint jamais le seuil haut",
       R.sinonEteint.t.n <= 1 && se.n >= 4 && k1 >= 0 && maxApres < 45 && se.bilan.includes("jamais remonté au-dessus de " + maxApres + " %"),
       resume("sinonEteint") + " · sol au plus " + maxApres + " % après le premier arrosage");
    const inv = R.inverses;
    ok("atelier · seuils inversés (SI H > SEUIL_BAS ALORS allumer) : la pompe arrose un sol mouillé — allumée dès 41 %, jamais éteinte, le sol monte au-dessus de 55 %",
       /^t = 0 s\s+H = 41 → if H > SEUIL_BAS \? oui → allumer → POMPE ON/.test(inv.t.lignes[0]) && inv.m.lignes.every(l => /POMPE ON/.test(l)) &&
       Math.max(...inv.m.lignes.map(hDe)) >= 55 && inv.m.bilan.includes("ne s'éteint plus"), resume("inverses") + " · « " + inv.t.lignes[0].trim() + " »");
    const cr = R.croisees;
    ok("atelier · bornes croisées (SI H < 45 allumer, SINON SI H > 35 éteindre) : allumée dans la bande dès la 1re mesure, et la matinée la fait battre autour de 45",
       /H = 41 → if H < SEUIL_HAUT \? oui → allumer → POMPE ON/.test(cr.t.lignes[0]) && cr.m.n >= 4, resume("croisees"));
    const bon = R.bon.m;
    ok("atelier · le bon programme (35 / 45, ne rien changer au milieu) : au plus 1 basculement sur le tremblement ; sur la matinée, allumée sous 35, allumée dans toute la bande, éteinte au-dessus de 45",
       R.bon.t.n <= 1 && bon.n === 2 && /H = 33 → if H < SEUIL_BAS \? oui → allumer → POMPE ON\s+⇄ basculement n°1/.test(bon.lignes[10]) &&
       /H = 48 → .*elif H > SEUIL_HAUT \? oui → éteindre → POMPE OFF\s+⇄ basculement n°2/.test(bon.lignes[23]) &&
       bon.lignes.slice(10, 23).every(l => /POMPE ON/.test(l)) && bon.lignes.slice(11, 23).some(l => hDe(l) < 35 || (hDe(l) >= 35 && hDe(l) <= 45)),
       resume("bon") + " · « " + bon.bilan + " »");
    ok("atelier · le Python du bon programme dit exactement ce que disent les blocs (elif, else : pass, la mémoire avant la boucle)",
       ["SEUIL_BAS = 35", "SEUIL_HAUT = 45", "# la mémoire : la pompe est-elle allumée ?", "pompe_allumee = False", "    if H < SEUIL_BAS:", "        pompe_allumee = True",
        "    elif H > SEUIL_HAUT:", "        pompe_allumee = False", "    else:", "        pass   # rien : la pompe garde son état"].every(l => R.bon.py.split("\n").includes(l)),
       R.bon.py.replace(/\n/g, " ⏎ "));
    ok("atelier · la fin d'un essai se dit en texte : le nombre de basculements et ce qu'il signifie",
       /^8 basculements en deux minutes : le relais claque, l'eau n'atteint pas les racines/.test(R.depart.t.bilan) &&
       /^2 basculements en 2 h 30\. La pompe s'allume pour la première fois à la mesure 11 \(H = 33 %\)/.test(bon.bilan), R.depart.t.bilan);

    /* le clavier : l'ordre de tabulation suit les blocs, chaque champ a un nom lisible */
    await boutonAuClavier(pa, "#atStructure");
    const structure = await pa.evaluate(() => ({ n: document.getElementById("at_n").value, sb: document.getElementById("at_sb").value,
      b1: ["cmp", "ref", "act"].map(c => document.getElementById("at_b1_" + c).value).join(""), b2: document.getElementById("at_b2_on").value,
      sinon: document.getElementById("at_sinon_on").value + document.getElementById("at_sinon_act").value, annuler: !document.getElementById("atAnnuler").hidden }));
    ok("atelier · version étayée : « 🪜 Me donner la structure » pose les trois branches vides (SI, SINON SI, SINON), sans valeurs ni actions — et l'on peut remettre son programme",
       structure.n === "2" && structure.sb === "" && structure.b1 === "" && structure.b2 === "1" && structure.sinon === "1" && structure.annuler, JSON.stringify(structure));
    await boutonAuClavier(pa, "#atAnnuler");
    ok("atelier · « ↶ Remettre mon programme » rend le programme d'avant", (await pa.inputValue("#prog3")) === R.bon.py);
    await pa.focus("#atDepart");
    const ordre = [];
    for (let i = 0; i < 20; i++) {
      ordre.push(await pa.evaluate(() => { const e = document.activeElement; return e.getAttribute("aria-label") || e.textContent.trim(); }));
      await pa.keyboard.press("Tab");
    }
    const attendu = ["Réglages — combien de seuils", "Réglage — valeur de SEUIL_BAS", "Réglage — valeur de SEUIL_HAUT", "Branche 1 (SI) — comparaison",
      "Branche 1 (SI) — comparé à", "Branche 1 (SI) — action", "Branche 2 (SINON SI) — comparaison", "Branche 2 (SINON SI) — comparé à",
      "Branche 2 (SINON SI) — action", "SINON — action", "▶ Exécuter sur la vraie matinée"];
    let pos = -1;
    const enOrdre = attendu.every(a => { const k = ordre.indexOf(a, pos + 1); if (k < 0) return false; pos = k; return true; });
    const sansNom = await pa.evaluate(() => [...document.querySelectorAll("#atelier select, #atelier input:not([type=hidden]), #atelier button")]
      .filter(e => e.checkVisibility() && !(e.getAttribute("aria-label") || e.textContent.trim())).length);
    ok("atelier · au clavier : Tab parcourt les blocs dans l'ordre, chaque champ a un nom lisible (« Branche 2 (SINON SI) — comparaison »)",
       enOrdre && sansNom === 0, ordre.slice(0, 14).join(" | "));
    const etiquettes = await pa.$$eval("#atelier .at-bloc > .at-cat", l => l.map(x => x.textContent.trim()).join(","));
    ok("atelier · pas de couleur seule : chaque bloc porte sa catégorie écrite (Variables, Logique, Action)",
       etiquettes === "Variables,Variables,Logique" && (await pa.locator("#atelier .at-action .at-cat").first().textContent()).trim() === "Action", etiquettes);

    /* l'impression : la fiche, remplie */
    await pa.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
    await pa.emulateMedia({ media: "print" });
    const fiche = await pa.evaluate(() => ({ ecran: getComputedStyle(document.getElementById("atEcran")).display,
      fiche: getComputedStyle(document.getElementById("atFiche")).display, texte: document.getElementById("atFiche").innerText }));
    await pa.emulateMedia({ media: "screen" });
    await pa.evaluate(() => window.dispatchEvent(new Event("afterprint")));
    ok("atelier · à l'impression : les blocs écrits avec leurs valeurs, le Python, le dernier compteur — l'atelier interactif se retire",
       fiche.ecran === "none" && fiche.fiche !== "none" && fiche.texte.includes("Réglages : SEUIL_BAS = 35 ; SEUIL_HAUT = 45") &&
       fiche.texte.includes("SINON SI H > SEUIL_HAUT ALORS éteindre la pompe") && fiche.texte.includes("commander_relais(pompe_allumee)") &&
       fiche.texte.includes("la vraie matinée — 2 basculements"), fiche.texte.replace(/\s+/g, " ").slice(0, 200));
    ok("atelier · aucun appel au réseau, zéro erreur JavaScript", reseau.length === 0 && errAt.length === 0, reseau.concat(errAt).join(" | "));

    /* « À toi » : l'étape 9 dit où travailler, et son bouton mène à l'atelier, focus compris */
    await pa.goto(url(SEQ)); await pa.waitForTimeout(300); await pa.click("#tab-s3");
    while ((await pa.textContent('#pompe-pas-a-pas [data-lpp="compte"]')).trim() !== "Étape 9 / 9") await pa.click('#pompe-pas-a-pas [data-lpp="suiv"]');
    const phrase9 = (await pa.textContent('#pompe-pas-a-pas [data-lpp="texte"]')).trim();
    await pa.click("#ppaVersProg"); await pa.waitForTimeout(250);
    const focus9 = await pa.evaluate(() => { const r = document.getElementById("atelier").getBoundingClientRect();
      return { id: document.activeElement.id, vu: r.top < innerHeight && r.bottom > 0 }; });
    ok("atelier · l'étape 9 dit « juste en dessous, dans l'atelier » et son bouton mène à l'atelier, qui reçoit le focus",
       phrase9.includes("juste en dessous, dans l'atelier") && focus9.id === "atelier" && focus9.vu, phrase9 + " · " + JSON.stringify(focus9));
    await ctxA.close();

    /* 390 px : blocs, puis Python, puis console ; aucun débordement ; cibles de 44 px */
    const ctxM = await navigateur.newContext({ viewport: { width: 390, height: 844 } });
    const pm3 = await ctxM.newPage();
    await pm3.goto(url(SEQ)); await pm3.waitForTimeout(300); await pm3.click("#tab-s3");
    await construireAuClavier(pm3, PROGRAMMES.bon);
    await essaiAtelier(pm3, "matinee");
    const m390 = await pm3.evaluate(() => {
      const top = s => document.querySelector(s).getBoundingClientRect().top;
      return { debord: document.documentElement.scrollWidth - document.documentElement.clientWidth,
               ordre: top("#atelier .at-blocs") < top("#atPy") && top("#atPy") < top("#atConsole"),
               petits: [...document.querySelectorAll("#atelier button, #atelier select, #atelier input:not([type=hidden])")]
                 .filter(e => e.checkVisibility() && e.getBoundingClientRect().height < 44).map(e => e.id || e.textContent.trim()) };
    });
    ok("atelier · 390 px : blocs, puis Python, puis console, en colonne ; aucun débordement de la page ; cibles de 44 px",
       m390.debord <= 1 && m390.ordre && m390.petits.length === 0, JSON.stringify(m390));
    await shot(pm3, "atelier_390_matinee", "#atChrono");
    await ctxM.close();

    /* le pas à pas, et le mouvement réduit (une mesure par clic) */
    const ctxP = await navigateur.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: "reduce" });
    const pp = await ctxP.newPage();
    await pp.goto(url(SEQ)); await pp.waitForTimeout(300); await pp.click("#tab-s3");
    await boutonAuClavier(pp, "#atPas"); await boutonAuClavier(pp, "#atPas");
    const pas = { mesure: (await pp.textContent("#atMesure")).trim(), lignes: await pp.locator("#atConsole > div").count(),
                  actif: await pp.locator("#atPy .at-l.at-actif").count(), teste: await pp.getAttribute("#atPy .at-l.at-teste", "data-res") };
    ok("atelier · « ⏭ Pas à pas » : une mesure par clic, la ligne Python exécutée s'éclaire, la console écrit une ligne",
       pas.mesure.startsWith("Mesure 2 / 12") && pas.lignes === 2 && pas.actif >= 1 && pas.teste === "oui", JSON.stringify(pas));
    await boutonAuClavier(pp, "#atLancer");
    const calme = { mesure: (await pp.textContent("#atMesure")).trim(), note: await pp.isVisible("#atCalme") };
    await pp.waitForTimeout(900);
    ok("atelier · sous « mouvement réduit », ▶ avance d'une mesure par clic, et la page le dit",
       calme.mesure.startsWith("Mesure 3 / 12") && calme.note && (await pp.textContent("#atMesure")).trim().startsWith("Mesure 3 / 12"), JSON.stringify(calme));
    await ctxP.close();

    /* ▶ Exécuter, en mouvement : la course se joue toute seule, puis le verrou se coche (sur le geste) */
    const ctxR = await navigateur.newContext({ viewport: { width: 1280, height: 900 } });
    const pr2 = await ctxR.newPage();
    await pr2.goto(url(SEQ)); await pr2.waitForTimeout(300); await pr2.click("#tab-s3");
    await boutonAuClavier(pr2, "#atLancer"); await pr2.waitForTimeout(1500);
    const enCours = { bouton: (await pr2.textContent("#atLancer")).trim(), mesure: (await pr2.textContent("#atMesure")).trim() };
    await pr2.waitForTimeout(5200);
    ok("atelier · « ▶ Exécuter sur le tremblement » joue les 12 mesures, puis coche « pompe affolée »",
       enCours.bouton === "⏸ Pause" && /^Mesure [1-9] \/ 12/.test(enCours.mesure) && (await pr2.textContent("#atCompteur")) === "8" &&
       (await pr2.textContent("#v-clign")).startsWith("✔"), JSON.stringify(enCours));
    await ctxR.close();

    /* sans JavaScript : l'atelier se lit comme une fiche, avec des lignes à remplir */
    const ctxN = await navigateur.newContext({ viewport: { width: 1280, height: 900 }, javaScriptEnabled: false });
    const pn = await ctxN.newPage();
    await pn.goto(url(SEQ)); await pn.waitForTimeout(300);
    const nojs = await pn.evaluate(() => ({ ecran: getComputedStyle(document.getElementById("atEcran")).display,
      fiche: getComputedStyle(document.getElementById("atFiche")).display, texte: document.getElementById("atFiche").textContent.replace(/\s+/g, " "),
      lignes: document.querySelectorAll("#atFiche .at-blanc").length }));
    ok("atelier · sans JavaScript : la fiche « Mon programme à deux seuils », avec ses lignes à remplir",
       nojs.ecran === "none" && nojs.fiche !== "none" && nojs.texte.includes("Mon programme à deux seuils") && nojs.lignes >= 8, JSON.stringify(nojs).slice(0, 160));
    await ctxN.close();
  }

  /* ════════ QCM ════════ */
  const QCM = "qcm_4e_C9_jardin-programme.html";
  await page.goto(url(QCM)); await page.waitForTimeout(500);
  await shot(page, "qcm_accueil");
  ok("QCM : 30 questions, grille complète",
     await page.evaluate("QUESTIONS.length") === 30 && await page.locator("#grille button").count() === 30);
  const parts = await page.evaluate("['C9.1','C9.2','C9.3'].map(c=>QUESTIONS.filter(q=>q.c===c).length)");
  ok("QCM : 10 questions par code (C9.1 / C9.2 / C9.3)", parts.join("/") === "10/10/10", parts.join("/"));
  {
    /* n°345 demande AU MOINS six questions sur document. Le banc exigeait « exactement 6 » : il est passé au rouge le
       08/12 quand la clé n°9 a ajouté l'algorigramme à trois questions (94ddfd37), alors que le QCM respectait mieux la
       règle. Corrigé le 10/12/2026 : au moins six, et chaque image présente et décrite. */
    const ill = await page.evaluate("QUESTIONS.filter(q=>q.img).map(q=>({src:q.img.src, alt:q.img.alt||''}))");
    ok("QCM : au moins six questions illustrées, sur document (n°345), chaque image présente et décrite",
       ill.length >= 6 && ill.every(d => fs.existsSync(path.join(LOT, d.src)) && d.alt.length > 60),
       ill.length + " questions illustrées");
  }
  {
    const docs = await page.evaluate("QUESTIONS.filter(q=>q.img && /\\/doc_/.test(q.img.src)).map(q=>({src:q.img.src, alt:q.img.alt}))");
    ok("QCM · chaque document « doc_ » est un fichier du lot", docs.length >= 2 && docs.every(d => fs.existsSync(path.join(LOT, d.src))),
       docs.map(d => d.src).join(", "));
    ok("QCM · chaque document est décrit en entier (alt de plus de 120 signes)", docs.every(d => (d.alt || "").length > 120),
       docs.map(d => (d.alt || "").length).join(" · "));
    let aJour = true;
    try { execSync("python3 documents_qcm.py --verifier", { cwd: LOT, stdio: "pipe" }); } catch { aJour = false; }
    ok("QCM · documents_qcm_4e_C9.1.json est à jour de la séquence (règle, tableau d'essais)", aJour);
  }
  const rep = await page.evaluate("[0,1,2,3].map(k=>QUESTIONS.filter(q=>q.r===k).length)");
  ok("QCM : bonnes réponses réparties A/B/C/D", JSON.stringify(rep) === "[8,7,7,8]", rep.join("/"));
  ok("QCM : chaque question a 4 réfutations cohérentes (d[r] vide, 3 non vides)",
     await page.evaluate("QUESTIONS.every(q=>q.d.length===4 && q.d[q.r]==='' && q.d.filter(x=>x).length===3)"));
  ok("QCM : chaque question porte explication, exemple, erreur fréquente et à-retenir",
     await page.evaluate("QUESTIONS.every(q=>q.expl&&q.ex&&q.err&&q.ret)"));

  const r1 = await page.evaluate("QUESTIONS[0].r");
  await page.locator("#qOptions .option").nth(r1).click();
  await page.click("#btnValider"); await page.waitForTimeout(250);
  const corr = await page.textContent("#corrBloc");
  ok("QCM : réponse correcte comptée + correction complète",
     ["Correct","Explication","Exemple","Erreur fréquente","Pourquoi les autres","À retenir"].every(x => corr.includes(x)));
  await shot(page, "qcm_correction");

  const idxImg = await page.evaluate("QUESTIONS.findIndex(q=>q.img)");
  await page.locator("#grille button").nth(idxImg).click(); await page.waitForTimeout(250);
  ok("QCM : la question illustrée affiche son document", await page.isVisible("#qFigure img"));
  await shot(page, "qcm_illustree");

  const r2 = await page.evaluate(`(QUESTIONS[${idxImg}].r+1)%4`);
  await page.locator("#qOptions .option").nth(r2).click();
  await page.click("#btnValider"); await page.waitForTimeout(250);
  ok("QCM : réponse fausse comptée", (await page.textContent("#corrBloc")).includes("Incorrect"));
  await page.click("#btnMarquer");
  ok("QCM : marquage 🔖 à revoir", (await page.textContent("#dMarq")) === "1");

  await page.click('[data-mode="cible"]');
  await page.selectOption("#selComp", "C9.3"); await page.waitForTimeout(250);
  ok("QCM : révision ciblée 4e_C9.3 = 10 questions", await page.locator("#grille button").count() === 10);
  await page.click('[data-mode="erreurs"]');
  ok("QCM : mode « uniquement mes erreurs » = 1 question", await page.locator("#grille button").count() === 1);
  await page.click('[data-mode="complet"]');
  await shot(page, "qcm_modes");

  /* scénarios de notes */
  await page.evaluate(() => { localStorage.clear(); }); await page.reload(); await page.waitForTimeout(400);
  await page.evaluate(() => {
    for (let i = 0; i < QUESTIONS.length; i++) {
      etat.courante = i; rendreTout();
      document.querySelectorAll("#qOptions .option")[QUESTIONS[i].r].click();
      document.getElementById("btnValider").click();
    }
  });
  await page.click("#btnTerminer"); await page.waitForTimeout(300);
  ok("scénario 1 (30 justes) : 20,0 /20 · 100 %",
     (await page.textContent("#rNote")).includes("20,0") && (await page.textContent("#rPct")).includes("100"));
  ok("scénario 1 : bilan par compétence = 3 lignes maîtrisées",
     await page.evaluate(() => document.querySelectorAll("#tblBilan tbody tr").length === 3 &&
       document.querySelectorAll("#tblBilan .maitrise-ok").length === 3));
  await shot(page, "qcm_tout_juste");

  await page.evaluate(() => { localStorage.clear(); }); await page.reload(); await page.waitForTimeout(400);
  await page.evaluate(() => {
    for (let i = 0; i < QUESTIONS.length; i++) {
      etat.courante = i; rendreTout();
      const cible = (i < 15) ? QUESTIONS[i].r : (QUESTIONS[i].r + 1) % 4;
      document.querySelectorAll("#qOptions .option")[cible].click();
      document.getElementById("btnValider").click();
    }
  });
  await page.click("#btnTerminer"); await page.waitForTimeout(300);
  ok("scénario 2 (15 justes / 15 fausses) : 10,0 /20 · 50 %",
     (await page.textContent("#rNote")).includes("10,0") && (await page.textContent("#rPct")).includes("50"));

  await page.evaluate(() => { localStorage.clear(); }); await page.reload(); await page.waitForTimeout(400);
  await page.evaluate(() => {
    for (let i = 0; i < 12; i++) {
      etat.courante = i; rendreTout();
      const cible = (i < 6) ? QUESTIONS[i].r : (QUESTIONS[i].r + 1) % 4;
      document.querySelectorAll("#qOptions .option")[cible].click();
      document.getElementById("btnValider").click();
    }
  });
  await page.click("#btnTerminer"); await page.waitForTimeout(300);
  ok("scénario 3 (6 justes, 6 fausses, 18 NR) : 4,0 /20 · 18 non répondues",
     (await page.textContent("#rNote")).includes("4,0") && (await page.textContent("#rNon")) === "18");
  await shot(page, "qcm_non_repondues");
  ok("QCM : zéro erreur JS sur tout le parcours", erreursJS.length === 0, erreursJS.join(" | "));

  /* ════════ Synthèses + mobile ════════ */
  for (const f of ["Synthèses/synthese_eleve_4e_C9.html", "Synthèses/synthese_professeur_4e_C9.html"]) {
    if (!fs.existsSync(path.join(LOT, f))) continue;
    await page.goto(url(f)); await page.waitForTimeout(300);
    ok("synthèse « " + path.basename(f) + " » : chargement sans erreur JS", erreursJS.length === 0);
  }
  await shot(page, "synthese_eleve");

  const mob = await ctx.browser().newContext({ viewport: { width: 390, height: 844 } });
  const pm = await mob.newPage();
  const errMob = []; pm.on("pageerror", e => errMob.push(String(e)));
  await pm.goto(url(SEQ)); await pm.waitForTimeout(600);
  const debordement = await pm.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  ok("mobile 390 px : pas de défilement horizontal, zéro erreur JS", debordement <= 1 && errMob.length === 0, "débord=" + debordement);
  await pm.screenshot({ path: path.join(CAP, String(++nCap).padStart(2, "0") + "_mobile_390px.png") });
  await mob.close();

  /* ════════ L'ÉDITEUR PYTHON INTÉGRÉ (activité 3, 04/11/2026) — il remplace l'onglet Vittascience ════════
     Le code de départ (réglages + entrées) s'exécute sans rien afficher ; la décision de la correction affiche POMPE ON,
     puis POMPE OFF quand H = 55 ; le banc d'essai juge la décision sur huit cas (n°333, 25/11/2026) ; Skulpt n'est pas
     chargé à l'ouverture ; aucun réseau. */
  {
    const ctxE = await navigateur.newContext({ viewport: { width: 1280, height: 900 } });
    const reseau = [], errE = [];
    ctxE.on("request", r => { if (/^https?:/.test(r.url())) reseau.push(r.url()); });
    const pe = await ctxE.newPage(); pe.on("pageerror", e => errE.push(String(e)));
    await pe.goto(url(SEQ)); await pe.waitForTimeout(400);
    await eprouverPose(pe, ["edpy-a3"], ok);
    const DECISION = "\nif H < SEUIL and heure >= HEURE_DEBUT and heure <= HEURE_FIN:\n    print(\"POMPE ON\")\nelse:\n    print(\"POMPE OFF\")\n";
    const depart = await pe.evaluate(() => document.getElementById("py_a3").defaultValue);
    await eprouverEditeurs(pe, [
      { bloc: "edpy-a3", nom: "activité 3", onglet: "#tab-s2", depart: { sortie: "" },
        corrige: { quoi: "POMPE ON (H = 25, heure = 8)", code: depart + DECISION, sortie: "POMPE ON\n" } },
      { bloc: "edpy-a3", nom: "activité 3, H = 55", depart: { sortie: "" },
        corrige: { quoi: "POMPE OFF quand H = 55", code: depart.replace("H = 25", "H = 55") + DECISION, sortie: "POMPE OFF\n" } },
    ], ok);
    /* n°333 (25/11/2026) : le banc d'essai de l'activité 3 — huit cas, 40 % pile, 6 h et 10 h pile */
    await eprouverBanc(pe, "edpy-a3", [
      { nom: "la décision de la correction : 8 / 8", code: depart + DECISION, conforme: true, verdict: /8 \/ 8 essais conformes/ },
      { nom: "la comparaison enchaînée HEURE_DEBUT <= heure <= HEURE_FIN : même verdict",
        code: depart + '\nif H < SEUIL and HEURE_DEBUT <= heure <= HEURE_FIN:\n    print("POMPE ON")\nelse:\n    print("POMPE OFF")\n', conforme: true, verdict: /8 \/ 8/ },
      { nom: "> et < aux bornes : refusé à 6 h pile", code: depart + '\nif H < SEUIL and heure > HEURE_DEBUT and heure < HEURE_FIN:\n    print("POMPE ON")\nelse:\n    print("POMPE OFF")\n',
        conforme: false, verdict: /heure = 6 h[\s\S]*Attendu : « POMPE ON »[\s\S]*Obtenu : « POMPE OFF »/ },
      { nom: "or au lieu de and : refusé à 40 % pile", code: depart + '\nif H < SEUIL or heure >= HEURE_DEBUT:\n    print("POMPE ON")\nelse:\n    print("POMPE OFF")\n',
        conforme: false, verdict: /H = 40 %[\s\S]*40 < 40 est faux/ },
      { nom: "le code de départ, sans décision : refusé, « rien d'affiché »", code: depart, conforme: false, verdict: /Obtenu : rien d'affiché/ },
    ], ok, { onglet: "#tab-s2" });
    await eprouverBanc(pe, "edpy-a3", [{ nom: "la correction, rejouée", code: depart + DECISION, conforme: true }], ok);
    await eprouverRejouer(pe, "edpy-a3", ok);
    ok("éditeur Python · hors du parcours 🅱 : visible dans les deux parcours, aucun champ dans un bloc [data-parcours]",
       await pe.evaluate(() => !document.getElementById("edpy-a3").closest("[data-parcours]")));
    ok("éditeur Python · aucune requête réseau, zéro erreur JavaScript", reseau.length === 0 && errE.length === 0, reseau.concat(errE).slice(0, 3).join(" | "));
    await ctxE.close();
  }

  await navigateur.close();

  const reussis = resultats.filter(r => r.ok).length;
  console.log(`\n══ ${reussis} / ${resultats.length} tests réussis · ${nCap} captures dans ${CAP} ══`);
  fs.writeFileSync(path.join(CAP, "resultats.json"), JSON.stringify(resultats, null, 2));
};
run().catch(e => { console.error("ÉCHEC de la suite :", e); process.exit(2); });
