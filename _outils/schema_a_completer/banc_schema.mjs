// Banc du schéma à compléter (clé de voûte n°386) : le geste, le jumeau et le papier, dans Chromium.
//
//   node _outils/schema_a_completer/banc_schema.mjs [page.html …]     (sans argument : l'exemple et toutes les pages à schéma)
//
// Pour chaque schéma `div.sac[data-sac]` d'une page :
//   · aucune erreur JavaScript, aucune fenêtre <dialog> ouverte (n°188) ;
//   · une case par case déclarée, et la réserve porte toutes les étiquettes ;
//   · les trois gestes cochent le bon bouton : étiquette puis case, case puis étiquette, clavier (Entrée, Entrée) ;
//     glisser une étiquette sur une case ;
//   · un banc d'algorigramme : dans la page, une façon de remplir les cases satisfait le cahier des charges et une
//     autre non (le banc discrimine) ; avec la bonne, le jumeau prend l'état attendu sur un cas limite, et le tour
//     s'achève tout de suite quand le système demande moins de mouvement ;
//   · à 390 px, rien ne déborde de côté et le plus petit texte du dessin garde 10 px (la règle de la chaîne, n°376 :
//     plus étroit, le dessin défile de côté avec un texte de 12 px) ;
//   · à l'impression, la réserve se cache et la liste des étiquettes s'écrit.
// Sortie 0 : tout est vrai. 1 : un défaut, nommé. 2 : aucun schéma joué (n°299).
import { createRequire } from "module";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const ICI = path.dirname(fileURLToPath(import.meta.url)), DEPOT = path.resolve(ICI, "../..");

function pagesASchema(){
  const r = [path.join(ICI, "exemple.html")];
  (function tour(d){
    for (const n of fs.readdirSync(d, {withFileTypes: true})) {
      if (n.name.startsWith(".") || n.name === "node_modules" || n.name.startsWith("_archive") || n.name === "_outils") continue;
      const p = path.join(d, n.name);
      if (n.isDirectory()) tour(p);
      else if (n.name.endsWith(".html") && fs.readFileSync(p, "utf8").includes('class="sac"')) r.push(p);
    }
  })(DEPOT);
  return r;
}
const pages = process.argv.slice(2).length ? process.argv.slice(2).map(p => path.resolve(p)) : pagesASchema();
const fautes = []; let joues = 0;
function faute(p, t){ fautes.push(path.relative(DEPOT, p) + " — " + t); }

const nav = await chromium.launch();
for (const page of pages) {
  const ctx = await nav.newContext({viewport: {width: 1280, height: 900}, reducedMotion: "reduce"});
  const p = await ctx.newPage(); const erreurs = [];
  p.on("pageerror", e => erreurs.push(e.message));
  await p.goto("file://" + page); await p.waitForTimeout(250);
  const n = await p.$$eval(".sac[data-sac]", s => s.length);
  for (let i = 0; i < n; i++) {
    joues++;
    const sel = `.sac[data-sac] >> nth=${i}`;
    const racine = p.locator(".sac[data-sac]").nth(i);
    // l'exercice peut être dans un onglet ou un volet fermé : le banc le montre (il éprouve le moteur, pas les onglets)
    await p.evaluate(k => { const r = document.querySelectorAll(".sac[data-sac]")[k]; let e = r; while (e && e !== document.body) { if (e.tagName === "DETAILS") e.open = true; if (e.hidden) e.hidden = false; if (getComputedStyle(e).display === "none") e.style.setProperty("display", "block", "important"); e = e.parentElement; } r._sac && r._sac.rendre(); }, i);
    await racine.scrollIntoViewIfNeeded().catch(() => {});
    const info = await p.evaluate(k => {
      const r = document.querySelectorAll(".sac[data-sac]")[k], a = r._sac;
      if (!a) return null;
      return {cases: a.cases.map(c => c.id), boutons: r.querySelectorAll(".sac-case").length, etiquettes: a.etiquettes, banc: !!a.banc,
              siennes: [...a.cases[0].f.querySelectorAll("input[type=radio]")].map(x => x.value),
              reserve: [...r.querySelectorAll(".sac-lab")].map(b => b.getAttribute("data-v"))};
    }, i);
    if (!info) { faute(page, `schéma ${i + 1} : le moteur ne l'a pas pris`); continue; }
    if (info.boutons !== info.cases.length) faute(page, `schéma ${i + 1} : ${info.boutons} cases à toucher pour ${info.cases.length} déclarées`);
    // la réserve : toutes les étiquettes encore libres
    const libres = await p.evaluate(k => { const a = document.querySelectorAll(".sac[data-sac]")[k]._sac; return a.etiquettes.filter(v => !a.cases.some(c => (c.f.querySelector("input:checked") || {}).value === v)); }, i);
    if (libres.some(v => !info.reserve.includes(v)) && !(await p.evaluate(k => document.querySelectorAll(".sac[data-sac]")[k]._sac.cases.some(c => c.f.closest(".sac").querySelector(".sac-reserve").hidden), i)))
      faute(page, `schéma ${i + 1} : une étiquette libre manque dans la réserve`);
    const vider = () => p.evaluate(k => { const a = document.querySelectorAll(".sac[data-sac]")[k]._sac; a.cases.forEach(c => a.poser(c, null)); a.rendre(); }, i);
    const coche = (c) => p.evaluate(([k, c]) => { const a = document.querySelectorAll(".sac[data-sac]")[k]._sac, x = a.parId(c), r = x.f.querySelector("input:checked"); return r ? r.value : ""; }, [i, c]);
    await vider();
    const c0 = info.cases[0], v0 = info.siennes[0], v1 = info.siennes[1] || v0;
    const lab = v => racine.locator(`.sac-lab[data-v="${v.replace(/"/g, '\\"')}"]`);
    const kase = c => racine.locator(`.sac-case[data-case="${c}"]`);
    // geste 1 : ouverture volontaire de la réserve, étiquette puis case
    const voir = racine.locator(".sac-voir");
    const reserve = racine.locator(".sac-reserve-l");
    if (await reserve.isVisible()) await voir.click();
    if (await reserve.isVisible()) faute(page, `schéma ${i + 1} : les propositions ne se replient pas`);
    await voir.click(); await lab(v0).click(); await kase(c0).click();
    if (await coche(c0) !== v0) faute(page, `schéma ${i + 1} : étiquette puis case — le bouton n'est pas coché`);
    // geste 2 : depuis la réserve repliée, la case ouvre les propositions, puis la pose les replie
    await voir.click(); await kase(c0).click();
    if (!(await reserve.isVisible())) faute(page, `schéma ${i + 1} : case d'abord — les propositions restent cachées`);
    await lab(v1).first().click();
    if (await reserve.isVisible()) faute(page, `schéma ${i + 1} : après pose directe, la réserve ne se replie pas`);
    if (await coche(c0) !== v1) faute(page, `schéma ${i + 1} : case puis étiquette — le bouton n'est pas coché`);
    // geste 3 : le clavier
    await vider(); await kase(c0).focus(); await p.keyboard.press("Enter"); await p.keyboard.press("Enter");
    if (!(await coche(c0))) faute(page, `schéma ${i + 1} : au clavier, Entrée puis Entrée ne pose rien`);
    // geste 4 : glisser depuis une réserve ouverte manuellement
    await vider();
    if (!(await reserve.isVisible())) await voir.click();
    const b1 = await lab(v0).boundingBox(), b2 = await kase(c0).boundingBox();
    if (b1 && b2) {
      await p.mouse.move(b1.x + b1.width / 2, b1.y + b1.height / 2); await p.mouse.down();
      await p.mouse.move(b1.x + 30, b1.y - 30, {steps: 4}); await p.mouse.move(b2.x + b2.width / 2, b2.y + b2.height / 2, {steps: 8}); await p.mouse.up();
      if (await coche(c0) !== v0) faute(page, `schéma ${i + 1} : glisser l'étiquette sur la case ne la pose pas`);
    }
    // le banc : il discrimine, et le jumeau suit
    if (info.banc) {
      const r = await p.evaluate(k => {
        const a = document.querySelectorAll(".sac[data-sac]")[k]._sac, conf = JSON.parse(a.racine.getAttribute("data-sac")).banc;
        const lues = [...new Set(Object.values(conf.noeuds).filter(x => x.case).map(x => x.case))];
        const P = lues.map(c => [...a.parId(c).f.querySelectorAll("input[type=radio]")].map(x => x.value));
        let bon = null, mauvais = null, total = P.reduce((t, x) => t * x.length, 1);
        for (let m = 0; m < total && !(bon && mauvais); m++) {
          let x = m; const choix = {};
          lues.forEach((c, k) => { choix[c] = P[k][x % P[k].length]; x = Math.floor(x / P[k].length); });
          lues.forEach(c => a.poser(a.parId(c), choix[c])); a.rendre(); a.banc.tous();
          const ok = !!a.racine.querySelector(".sac-verdict .sac-res .sac-ok");
          if (ok && !bon) bon = choix; if (!ok && !mauvais) mauvais = choix;
        }
        if (bon) { lues.forEach(c => a.poser(a.parId(c), bon[c])); a.rendre(); }
        return {bon, mauvais, cas: (conf.attendu || [])[0], jumeau: conf.jumeau || null};
      }, i);
      if (!r.bon) faute(page, `schéma ${i + 1} : aucune façon de remplir les cases ne satisfait le banc`);
      if (!r.mauvais) faute(page, `schéma ${i + 1} : le banc dit « juste » à tout`);
      if (r.bon && r.cas && r.jumeau && Object.keys(r.cas.si).length === 1 && !r.cas.avant) {
        const k = Object.keys(r.cas.si)[0], b = racine.locator(`.sac-cas-b[data-e="${k}"][data-v="${r.cas.si[k]}"]`);
        if (await b.count()) {
          await b.first().click(); await p.waitForTimeout(60);           // moins de mouvement : le tour s'achève tout de suite
          for (const [sk, sv] of Object.entries(r.cas.alors)) {
            const vu = await p.getAttribute("#" + r.jumeau, "data-" + sk);
            if (String(vu) !== String(sv)) faute(page, `schéma ${i + 1} : à ${r.cas.si[k]}, le jumeau montre ${sk}=${vu}, le cahier des charges ${sv}`);
          }
        }
      }
    }
  }
  if (n) {
    if (await p.$$eval("dialog[open]", d => d.length)) faute(page, "une fenêtre <dialog> ouverte (n°188)");
    await p.setViewportSize({width: 390, height: 844}); await p.waitForTimeout(250);
    const larg = await p.evaluate(() => document.documentElement.scrollWidth);
    if (larg > 392) faute(page, `à 390 px, la page déborde de côté (${larg} px)`);
    const mini = await p.evaluate(() => { let m = 99; document.querySelectorAll(".sac[data-sac] svg text").forEach(t => { const s = t.ownerSVGElement, R = s.getBoundingClientRect(); if (!R.width || !t.textContent.trim() || t.closest(".sac-jumeau")) return; const vb = s.viewBox.baseVal; const k = vb && vb.width ? R.width / vb.width : 1; m = Math.min(m, parseFloat(getComputedStyle(t).fontSize) * k); }); return Math.round(m * 10) / 10; });
    if (mini < 10) faute(page, `à 390 px, un texte du dessin descend à ${mini} px (10 au moins, n°376)`);
    await p.emulateMedia({media: "print"});
    const imp = await p.evaluate(() => [...document.querySelectorAll(".sac.sac-pret")].map(r => ({res: getComputedStyle(r.querySelector(".sac-reserve")).display, pap: getComputedStyle(r.querySelector(".sac-papier")).display})));
    if (imp.some(x => x.res !== "none" || x.pap === "none")) faute(page, "à l'impression, la réserve reste ou la liste des étiquettes manque");
  }
  if (erreurs.length) faute(page, "erreur JavaScript : " + erreurs[0]);
  await ctx.close();
}
await nav.close();
if (!joues) { console.log("✘ aucun schéma joué : le banc n'a rien vérifié (n°299)"); process.exit(2); }
for (const f of fautes) console.log("✘ " + f);
console.log((fautes.length ? "✘ " : "✔ ") + `${joues} schéma(s) joué(s) dans ${pages.length} page(s), ${fautes.length} défaut(s)`);
process.exit(fautes.length ? 1 : 0);
