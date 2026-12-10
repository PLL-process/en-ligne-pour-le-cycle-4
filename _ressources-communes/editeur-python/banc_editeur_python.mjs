#!/usr/bin/env node
/* banc_editeur_python.mjs — le banc de l'éditeur Python intégré (editeur-python.js + .css + Skulpt).
 *
 * Il fabrique, dans un dossier temporaire, une page d'essai qui ressemble à une page du dépôt (thème
 * sombre, sauvegarde de tous les champs à « change », restauration par .value), y pose deux éditeurs
 * (un simple, un avec des fonctions simulées), et éprouve ce que l'éditeur promet :
 *   print(3 + 4) et print("3" + "4") ; les erreurs expliquées en français ; input() dans la console,
 *   jamais par une fenêtre ; la boucle sans fin arrêtée ; ⏹ ; la sauvegarde après rechargement ;
 *   ⬇ puis 📂 (même contenu) ; aucune requête réseau ; Skulpt chargé au premier ▶ seulement ;
 *   390 px sans défilement de côté ; cibles de 44 px ; clavier ; l'impression ; sans JavaScript.
 * Aucune page n'est écrite dans le dépôt.
 *
 *   Le pas à pas (n°8 du suivi de l'audit « Ultra-premium total », 09/12/2026) : l'arrêt avant chaque ligne, les
 *   boîtes et leur type, la valeur d'avant, la boucle, la fonction, l'erreur, la simulation, ⏩, ⏹, input(), 390 px.
 *
 * Usage : node _ressources-communes/editeur-python/banc_editeur_python.mjs [--captures <dossier>]
 * Sortie : 0 si tout passe, 1 sinon.
 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { chromium } from "playwright";

const ICI = path.dirname(fileURLToPath(import.meta.url));
const JS = pathToFileURL(path.join(ICI, "editeur-python.js")).href;
const CSS = pathToFileURL(path.join(ICI, "editeur-python.css")).href;
const CC_JS = pathToFileURL(path.join(ICI, "..", "code-colore", "code-colore.js")).href;
const CC_CSS = pathToFileURL(path.join(ICI, "..", "code-colore", "code-colore.css")).href;
const iCap = process.argv.indexOf("--captures");
const CAP = iCap > 0 ? path.resolve(process.argv[iCap + 1]) : null;
if (CAP) fs.mkdirSync(CAP, { recursive: true });

const TMP = fs.mkdtempSync(path.join(os.tmpdir(), "banc-editeur-py-"));
const PAGE = path.join(TMP, "page_essai.html");
fs.writeFileSync(PAGE, `<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Banc de l'éditeur Python</title>
<link rel="stylesheet" href="${CSS}">
<link rel="stylesheet" href="${CC_CSS}">
<script src="${CC_JS}"></script>
<style>
  :root{--bg:#050f24;--panel:#0d2347;--panel2:#0a1b3d;--border:#274a8a;--text:#e4eaf5;--input-bg:#173666;--input-bd:#2e5d9f;
    --btn:#1d4e89;--btn-h:#2966b1;--hl:#61dafb;--ok:#81fba1;--warn:#ffd66b;--err:#ff7b88}
  *{box-sizing:border-box} body{background:var(--bg);color:var(--text);font-family:system-ui,sans-serif;margin:0;padding:0 16px 40px;line-height:1.55}
  section.card{max-width:940px;margin:16px auto;background:var(--panel);border:1px solid var(--border);border-radius:16px;padding:18px}
  input[type=text],textarea{background:var(--input-bg);border:1px solid var(--input-bd);color:var(--text);border-radius:8px;padding:7px 10px;font-size:.92em;width:100%}
  .btn{background:var(--btn);color:#fff;border:none;border-radius:9px;padding:9px 18px;cursor:pointer;font-weight:600;font-size:.92em}
  @media print{body{background:#fff;color:#111}section.card{background:#fff;border-color:#999}button,.btn{display:none}}
</style></head><body>
<section class="card"><h2>Activité d'essai</h2>
<div class="editeur-py" id="vs1" data-fichier="3e-VARIABLES-TON NOM">
  <label for="py_essai">🐍 Ton programme</label>
  <textarea id="py_essai" class="editeur-py-code" rows="4" wrap="off" spellcheck="false">print(3 + 4)
print("3" + "4")</textarea>
  <p class="editeur-py-vitta">Avec Vittascience (facultatif, Internet) : <a class="btn vs-lien" href="https://fr.vittascience.com/python/?mode=code&amp;console=bottom" target="_blank" rel="noopener">Vittascience, si tu préfères</a></p>
  <p class="editeur-py-sansjs">Les boutons n'apparaissent pas ? Écris ton programme dans la zone ci-dessus.</p>
</div>
<div class="editeur-py" id="vs2" data-fichier="4e-ARROSAGE-TON NOM" data-simulation="carte-simulee">
  <label for="py_sim">🐍 Avec des fonctions simulées</label>
  <textarea id="py_sim" class="editeur-py-code" rows="4" wrap="off" spellcheck="false">h = lire_capteur_pourcent(0)
print("mesure", h)
print(h + "%")</textarea>
</div>
<ol class="gestes-pratique" data-editeur="py_echauf" data-bilan="bilan-echauf">
  <li data-geste="1" data-si-inchange="Change d'abord Camille."><span class="geste-coche">☐</span><span class="geste-texte">1. Écrire et exécuter</span></li>
  <li data-geste="2"><span class="geste-coche">☐</span><span class="geste-texte">2. Nommer</span></li>
  <li data-geste="3"><span class="geste-coche">☐</span><span class="geste-texte">3. Sortir</span></li>
  <li data-geste="4"><span class="geste-coche">☐</span><span class="geste-texte">4. Retrouver</span></li>
</ol>
<p class="gestes-pratique-bilan" id="bilan-echauf" role="status"></p>
<div class="editeur-py editeur-py-essai" id="vsE" data-fichier="5e-HALL-essai-TON NOM">
  <label for="py_echauf">🐍 L'éditeur d'essai</label>
  <textarea id="py_echauf" class="editeur-py-code" rows="3" wrap="off" spellcheck="false">nom = "Camille"
print("Bonjour", nom, "!")</textarea>
</div>
<script type="text/x-python" id="carte-simulee">
mesures = [55, 40, 25]
rang = [0]
def lire_capteur_pourcent(broche):
    rang[0] = rang[0] + 1
    return mesures[(rang[0] - 1) % len(mesures)]
</script>
</section>
<script>
const KEY = "banc_editeur_python";
function save(){ const o = {}; document.querySelectorAll("input, select, textarea").forEach(e => { if(e.id) o[e.id] = e.value; });
  try{ localStorage.setItem(KEY, JSON.stringify(o)); }catch(e){} window.__sauvegardes = (window.__sauvegardes||0) + 1; }
function restore(){ let o; try{ o = JSON.parse(localStorage.getItem(KEY) || "null"); }catch(e){} if(!o) return;
  Object.entries(o).forEach(([id, v]) => { const e = document.getElementById(id); if(e) e.value = v; }); }
document.addEventListener("change", e => { if(e.target.matches("input, select, textarea")) save(); });
restore();
window.__fins = []; document.addEventListener("editeur-py:fin", e => window.__fins.push(e.detail));
</script>
<script src="${JS}" defer></script>
</body></html>
`);
const URL_PAGE = pathToFileURL(PAGE).href;

let nOk = 0, nKo = 0;
function ok(nom, cond, detail = "") {
  if (cond) nOk++; else { nKo++; process.exitCode = 1; }
  console.log((cond ? "✅ " : "❌ ") + nom + (detail ? " — " + detail : ""));
}
const nav = await chromium.launch();
const reseau = [];
const dialogues = [];
async function contexte(opts = {}) {
  const ctx = await nav.newContext({ acceptDownloads: true, viewport: { width: 1280, height: 900 }, ...opts });
  await ctx.route("**/*", (r) => {
    const u = r.request().url();
    if (/^(file|data|blob):/.test(u)) return r.continue();
    reseau.push(u); return r.abort();
  });
  return ctx;
}
async function ouvrir(ctx) {
  const p = await ctx.newPage();
  p.on("dialog", (d) => { dialogues.push(d.type() + " : " + d.message()); d.dismiss().catch(() => {}); });
  p.erreurs = []; p.on("pageerror", (e) => p.erreurs.push(e.message));
  await p.goto(URL_PAGE);
  await p.waitForSelector("#vs1.editeur-py--actif");
  return p;
}
const consoleDe = (p, id) => p.locator(`#${id} .editeur-py-console`).innerText();
async function executer(p, id, attendre = 15000) {
  const n = await p.evaluate(() => window.__fins.length);
  await p.click(`#${id} .editeur-py-executer`);
  await p.waitForFunction((k) => window.__fins.length > k, n, { timeout: attendre });
  return p.evaluate(() => window.__fins[window.__fins.length - 1]);
}
async function ecrireCode(p, id, code) {
  await p.evaluate(([id, c]) => { const t = document.querySelector(`#${id} textarea`); t.value = c; t.dispatchEvent(new Event("input", { bubbles: true })); }, [id, code]);
}
async function capture(p, nom, sel) {
  if (!CAP) return;
  const f = path.join(CAP, nom + ".png");
  if (sel) await p.locator(sel).screenshot({ path: f }); else await p.screenshot({ path: f });
}

const ctx = await contexte();
let p = await ouvrir(ctx);

/* 1. Skulpt n'est pas chargé à l'ouverture */
ok("Skulpt n'est pas chargé à l'ouverture de la page",
   await p.evaluate(() => !window.Sk && !document.querySelector('script[src*="skulpt"]')));
ok("le code de départ est dans la zone, numérotée 1-2",
   (await p.inputValue("#py_essai")) === 'print(3 + 4)\nprint("3" + "4")' &&
   (await p.locator("#vs1 .editeur-py-marge").innerText()).trim() === "1\n2");
await capture(p, "01_vide_1280", "#vs1");

/* 2. print(3 + 4) et print("3" + "4") */
let r = await executer(p, "vs1");
ok('print(3 + 4) → 7 et print("3" + "4") → 34', r.sortie === "7\n34\n" && !r.erreur, JSON.stringify(r.sortie));
ok("la console l'affiche, puis « ✔ Terminé »", /^7\n34\n[\s\S]*✔ Terminé/.test(await consoleDe(p, "vs1")));
ok("Skulpt est chargé au premier ▶ (deux fichiers locaux)",
   await p.evaluate(() => [...document.querySelectorAll('script[src*="skulpt"]')].length === 2 && !!window.Sk));
ok("l'événement editeur-py:fin porte le bloc, le champ et le code",
   r.bloc === "vs1" && r.champ === "py_essai" && /print\(3 \+ 4\)/.test(r.code));
await capture(p, "02_execute_1280", "#vs1");

/* 3. les erreurs, expliquées en français */
const ERREURS = [
  ['print("3" + 4)', 1, /Erreur de type/, /texte \(str\) et un nombre[\s\S]*int\(/, /can only concatenate str \(not "int"\) to str/],
  ['minutes = "21"\nminutes = minutes - 1', 2, /Erreur de type/, /on ne soustrait pas/, /unsupported operand/],
  ['Print("bonjour")', 1, /Nom inconnu/, /« print »/, /NameError/],
  ['print(prix)', 1, /Nom inconnu/, /prix = …\) AVANT/, /NameError/],
  ['x = 5\nif x > 3\n    print(x)', 2, /syntaxe/, /deux-points/, /SyntaxError/],
  ['x = 5\nif x > 3:\nprint(x)', 3, /décalage/, /décalent de 4 espaces/, /SyntaxError/],
  ['x = 5\n    y = 2', 2, /décalage/, /rien ne l'exige/, /SyntaxError/],
  ['x = 3\nif x = 3:\n    print(x)', 2, /syntaxe/, /« == »/, /SyntaxError/],
  ['h = 1\nif h ___ 3:\n    print(h)', 2, /syntaxe/, /trou/, /SyntaxError/],
  ['print("bonjour)', 1, /syntaxe/, /guillemet/, /SyntaxError/],
  ['print((2 + 3)\nprint(1)', 1, /syntaxe/, /parenthèse/, /SyntaxError/],
  ['n = int("douze")', 1, /Valeur impossible/, /« douze »/, /ValueError/],
  ['print(10 / 0)', 1, /Division par zéro/, /divises par zéro/, /ZeroDivisionError: division by zero/],
  ['humidité = 3', 1, /syntaxe/, /accentuée/, /SyntaxError/],
];
for (const [code, ligne, titre, expl, brut] of ERREURS) {
  await ecrireCode(p, "vs1", code);
  r = await executer(p, "vs1");
  const c = await consoleDe(p, "vs1");
  const marque = await p.locator("#vs1 .editeur-py-marge .editeur-py-ko").innerText().catch(() => "");
  ok("erreur expliquée : " + JSON.stringify(code).slice(0, 34),
     r.erreur && r.erreur.ligne === ligne && titre.test(c) && expl.test(c) && brut.test(c) && marque.trim() === String(ligne),
     r.erreur ? "ligne " + r.erreur.ligne + " · " + r.erreur.explication.slice(0, 90) : "pas d'erreur");
  if (code.startsWith('print("3" + 4)')) await capture(p, "03_erreur_1280", "#vs1");
}

/* 4. input() dans la console, jamais par une fenêtre */
await ecrireCode(p, "vs1", 'n = int(input("Combien de minutes ? "))\nprint("Attente :", n * 2, "min")');
const n0 = await p.evaluate(() => window.__fins.length);
await p.click("#vs1 .editeur-py-executer");
await p.waitForSelector("#vs1 .editeur-py-entree-champ", { timeout: 10000 });
ok("input() : l'invite s'écrit dans la console, le champ y apparaît et prend le focus",
   /Combien de minutes \?/.test(await consoleDe(p, "vs1")) &&
   await p.evaluate(() => document.activeElement && document.activeElement.classList.contains("editeur-py-entree-champ")));
await p.waitForTimeout(1200);   // l'attente de l'élève ne compte pas dans la limite de calcul
await p.keyboard.type("21");
await p.keyboard.press("Enter");
await p.waitForFunction((k) => window.__fins.length > k, n0, { timeout: 10000 });
r = await p.evaluate(() => window.__fins[window.__fins.length - 1]);
ok("input() : la réponse 21 donne « Attente : 42 min » ; la console garde l'invite et la réponse",
   r.sortie === "Attente : 42 min\n" && !r.erreur && /Combien de minutes \? 21\nAttente : 42 min/.test(await consoleDe(p, "vs1")), JSON.stringify(r.sortie));
ok("aucune fenêtre (alert, prompt, confirm) n'a été ouverte", dialogues.length === 0, dialogues.join(" | "));

/* 5. la boucle sans fin, arrêtée avec un message clair */
await ecrireCode(p, "vs1", "i = 0\nwhile i < 10:\n    print(\"tour\")\n");
let t0 = Date.now();
r = await executer(p, "vs1", 20000);
ok("une boucle qui affiche sans fin s'arrête (console pleine) avec un message", r.arret === "lignes" && /débordait/.test(await consoleDe(p, "vs1")), (Date.now() - t0) + " ms");
await ecrireCode(p, "vs1", "i = 0\nwhile i < 10:\n    i = i * 1\n");
t0 = Date.now();
r = await executer(p, "vs1", 20000);
const duree = Date.now() - t0;
ok("une boucle sans fin silencieuse est arrêtée au bout de quelques secondes, ligne et explication",
   r.erreur && r.erreur.type === "TimeLimitError" && /Boucle sans fin/.test(await consoleDe(p, "vs1")) && duree < 9000, duree + " ms, " + (r.erreur && r.erreur.explication.slice(0, 60)));

/* 6. ⏹ Arrêter, pendant une attente */
await ecrireCode(p, "vs1", "import time\nwhile True:\n    print(\"mesure\")\n    time.sleep(0.5)\n");
const n1 = await p.evaluate(() => window.__fins.length);
await p.click("#vs1 .editeur-py-executer");
await p.waitForTimeout(1300);
ok("pendant l'exécution, ▶ est grisé et ⏹ disponible",
   await p.evaluate(() => document.querySelector("#vs1 .editeur-py-executer").disabled && !document.querySelector("#vs1 .editeur-py-arreter").disabled));
await p.click("#vs1 .editeur-py-arreter");
await p.waitForFunction((k) => window.__fins.length > k, n1, { timeout: 5000 });
r = await p.evaluate(() => window.__fins[window.__fins.length - 1]);
const lignesAvant = (r.sortie.match(/mesure/g) || []).length;
await p.waitForTimeout(900);
ok("⏹ Arrêter interrompt le programme, même pendant time.sleep, et rien ne s'écrit ensuite",
   r.arret === "bouton" && lignesAvant >= 2 && ((await consoleDe(p, "vs1")).match(/mesure/g) || []).length === lignesAvant, lignesAvant + " mesures");

/* 7. les fonctions simulées : leurs lignes ne décalent pas celles de l'élève */
r = await executer(p, "vs2");
ok("fonctions simulées : la mesure 55 s'affiche, et l'erreur est bien à la ligne 3 de l'élève",
   /^mesure 55\n/.test(r.sortie) && r.erreur && r.erreur.ligne === 3 && r.erreur.type === "TypeError", r.erreur && r.erreur.ligne);

/* 8. l'API sans écran : une vérification qui juge en exécutant */
r = await p.evaluate(() => window.EditeurPython.executer('places = 0\nif places > 0:\n    print("OUVERTE")\nelse:\n    print("FERMÉE")'));
ok("EditeurPython.executer(code) rend la sortie sans toucher à l'écran", r.sortie === "FERMÉE\n" && !r.erreur);
r = await p.evaluate(() => window.EditeurPython.executer("n = 0\nwhile True:\n    n = n + 1\n    if n == 3:\n        print(n)\n        raise SystemExit\nprint('jamais')"));
ok("raise SystemExit arrête un while True sans erreur, comme Python 3 (fin d'une simulation)", r.sortie === "3\n" && !r.erreur && !r.arret, JSON.stringify(r));
r = await p.evaluate(() => window.EditeurPython.executer('a = input()\nprint(a * 2)', { entrees: ["ab"] }));
ok("EditeurPython.executer(code, {entrees}) répond aux input()", r.sortie === "abab\n", JSON.stringify(r.sortie));

/* 9. le clavier : Tab = 4 espaces, Entrée après « : » décale, Échap libère Tab */
await ecrireCode(p, "vs1", "");
await p.focus("#py_essai");
await p.keyboard.type("if True:");
await p.keyboard.press("Enter");
await p.keyboard.type("print(1)");
await p.keyboard.press("Enter");
await p.keyboard.press("Shift+Tab");
await p.keyboard.type("x = 2");
await p.keyboard.press("Enter");
await p.keyboard.press("Tab");
await p.keyboard.type("y");
ok("clavier : Entrée après « : » décale de 4, Maj+Tab retire, Tab insère 4 espaces",
   (await p.inputValue("#py_essai")) === "if True:\n    print(1)\nx = 2\n    y", JSON.stringify(await p.inputValue("#py_essai")));
await p.keyboard.press("Escape");
await p.keyboard.press("Tab");
ok("clavier : Échap puis Tab fait sortir de la zone", await p.evaluate(() => document.activeElement.id !== "py_essai"));

/* 10. ↺ en deux clics, puis ↶ */
await p.click("#vs1 .editeur-py-depart");
ok("↺ : un premier clic demande confirmation, sans rien effacer", (await p.inputValue("#py_essai")) === "if True:\n    print(1)\nx = 2\n    y");
await p.click("#vs1 .editeur-py-depart");
ok("↺ : le second clic remet le code de départ", (await p.inputValue("#py_essai")) === 'print(3 + 4)\nprint("3" + "4")');
await p.click("#vs1 .editeur-py-annuler");
ok("↶ : le programme d'avant revient", (await p.inputValue("#py_essai")) === "if True:\n    print(1)\nx = 2\n    y");

/* 11. la sauvegarde automatique, après rechargement */
await p.click("#py_essai");
await p.keyboard.press("Control+End");
await p.keyboard.type("\nprint(\"sauvé\")");
await p.waitForTimeout(800);
await p.reload();
await p.waitForSelector("#vs1.editeur-py--actif");
const apres = await p.inputValue("#py_essai");
ok("sauvegarde : le programme tapé revient après rechargement, marge comprise",
   /print\("sauvé"\)$/.test(apres) && (await p.locator("#vs1 .editeur-py-marge").innerText()).trim().split("\n").length === apres.split("\n").length,
   JSON.stringify(apres.slice(-30)));

/* 12. ⬇ puis 📂 : le même contenu */
const CODE = 'nom = "Q"\nprint("Train", nom)  # été, °C\nfor i in range(2):\n    print(i)\n';
await ecrireCode(p, "vs1", CODE);
let rappel = false;
p.once("download", () => { rappel = true; });
await p.click("#vs1 .editeur-py-telecharger");
await p.waitForTimeout(300);
ok("⬇ : tant que « TON NOM » est dans le nom, le premier clic le rappelle (geste 2) sans télécharger",
   !rappel && /TON NOM/.test(await p.locator("#vs1 .editeur-py-etat").innerText()));
await p.fill("#py_essai_nom", "3e-VARIABLES-DUPONT");
const [dl] = await Promise.all([p.waitForEvent("download"), p.click("#vs1 .editeur-py-telecharger")]);
const fichier = path.join(TMP, dl.suggestedFilename());
await dl.saveAs(fichier);
const contenu = fs.readFileSync(fichier, "utf8");
ok("⬇ : le fichier s'appelle 3e-VARIABLES-DUPONT.py et contient le programme (fins de ligne Windows)",
   dl.suggestedFilename() === "3e-VARIABLES-DUPONT.py" && contenu.replace(/\r\n/g, "\n") === CODE, dl.suggestedFilename());
await ecrireCode(p, "vs1", "print('autre chose')");
await p.setInputFiles("#vs1 .editeur-py-choix", fichier);
await p.waitForFunction((c) => document.getElementById("py_essai").value === c, CODE, { timeout: 3000 }).catch(() => {});
ok("📂 : le fichier rouvert redonne exactement le même programme", (await p.inputValue("#py_essai")) === CODE);
ok("📂 : le nom du fichier revient aussi", (await p.inputValue("#py_essai_nom")) === "3e-VARIABLES-DUPONT");
const VITTA = path.join(TMP, "3e-VARIABLES-DUPONT_202694_171953.py");
fs.writeFileSync(VITTA, '"""\nInterface : Python\nNom du projet : 3e-VARIABLES-DUPONT\nMode : code\nProjet généré par Vittascience\n"""\n\nprint(3 + 4)\n');
await p.setInputFiles("#vs1 .editeur-py-choix", VITTA);
await p.waitForTimeout(400);
ok("📂 : un fichier téléchargé de Vittascience s'ouvre, son en-tête retiré", (await p.inputValue("#py_essai")) === "print(3 + 4)\n");
await p.waitForTimeout(700);
await p.reload(); await p.waitForSelector("#vs1.editeur-py--actif");
ok("📂 : le programme ouvert est sauvegardé dans la page", (await p.inputValue("#py_essai")) === "print(3 + 4)\n");

/* 12 bis. l'échauffement : ⬇ et 📂 se signalent, et les quatre gestes se cochent quand ils sont réussis */
const coches = () => p.$$eval("ol.gestes-pratique li", (ls) => ls.map((l) => (l.classList.contains("geste-fait") ? "1" : "0")).join(""));
const bilanE = () => p.locator("#bilan-echauf").innerText();
ok("échauffement : au départ, aucun geste coché, les cases sont ☐", (await coches()) === "0000" &&
   (await p.$$eval("ol.gestes-pratique .geste-coche", (cs) => cs.every((c) => c.textContent === "☐"))));
await executer(p, "vsE");
ok("échauffement : ▶ sur le programme de départ ne coche pas le geste 1, et le dit", (await coches()) === "0000" && /Change d'abord Camille/.test(await bilanE()));
await ecrireCode(p, "vsE", 'nom = "Léa"\nprint("Bonjour", nom, "!")');
await executer(p, "vsE");
ok("échauffement : ▶ sur le programme changé, mené au bout, coche le geste 1", (await coches()) === "1000" && /Geste 1 réussi/.test(await bilanE()));
await ecrireCode(p, "vsE", 'print("Bonjour"');
await executer(p, "vsE");
ok("échauffement : une erreur ne décoche rien et ne coche rien", (await coches()) === "1000");
await ecrireCode(p, "vsE", 'nom = "Léa"\nprint("Bonjour", nom, "!")');
await p.fill("#py_echauf_nom", "5e-HALL-essai-DUPONT");
ok("échauffement : un nom sans « TON NOM » coche le geste 2", (await coches()) === "1100");
const signaux = await p.evaluate(() => { window.__sig = []; ["editeur-py:telecharge", "editeur-py:ouvert"].forEach((t) => document.addEventListener(t, (e) => window.__sig.push(t + " " + e.detail.champ + " " + e.detail.fichier))); return true; });
const [dlE] = await Promise.all([p.waitForEvent("download"), p.click("#vsE .editeur-py-telecharger")]);
const fichierE = path.join(TMP, dlE.suggestedFilename());
await dlE.saveAs(fichierE);
ok("échauffement : ⬇ envoie editeur-py:telecharge (champ, fichier) et coche le geste 3",
   signaux && (await coches()) === "1110" && (await p.evaluate(() => window.__sig.join("|"))) === "editeur-py:telecharge py_echauf 5e-HALL-essai-DUPONT.py");
await p.click("#vsE .editeur-py-depart"); await p.click("#vsE .editeur-py-depart");
ok("échauffement : ↺ (deux clics) remet Camille", /Camille/.test(await p.inputValue("#py_echauf")));
await p.setInputFiles("#vsE .editeur-py-choix", fichierE);
await p.waitForFunction(() => /Léa/.test(document.getElementById("py_echauf").value), null, { timeout: 3000 }).catch(() => {});
ok("échauffement : 📂 envoie editeur-py:ouvert, Léa revient, le geste 4 est coché, et le bilan dit les quatre",
   (await coches()) === "1111" && /Léa/.test(await p.inputValue("#py_echauf")) && /quatre gestes sont faits/.test(await bilanE()) &&
   /editeur-py:ouvert py_echauf 5e-HALL-essai-DUPONT\.py/.test(await p.evaluate(() => window.__sig.join("|"))));
ok("échauffement : les cases cochées passent à ✅", await p.$$eval("ol.gestes-pratique .geste-coche", (cs) => cs.every((c) => c.textContent === "✅")));
await p.waitForTimeout(700);
await p.reload(); await p.waitForSelector("#vs1.editeur-py--actif");
ok("échauffement : après rechargement, les coches restent, et le bilan le dit", (await coches()) === "1111" && /déjà faits/.test(await bilanE()));
ok("les autres éditeurs ne cochent rien : la liste ne suit que son éditeur (data-editeur)",
   await p.evaluate(() => document.querySelectorAll("ol.gestes-pratique--actif").length === 1));

/* 13. accessibilité : console aria-live, cibles de 44 px, champs étiquetés */
const a11y = await p.evaluate(() => {
  const c = document.querySelector("#vs1 .editeur-py-console");
  const petits = [...document.querySelectorAll(".editeur-py .editeur-py-btn, .editeur-py input.editeur-py-nom, .editeur-py a.vs-lien")]
    .filter((b) => b.offsetParent && b.getBoundingClientRect().height < 44).map((b) => b.textContent.trim().slice(0, 20));
  const orphelins = [...document.querySelectorAll(".editeur-py input, .editeur-py textarea")].filter((e) =>
    !(e.id && document.querySelector('label[for="' + e.id + '"]')) && !e.closest("label") && !e.getAttribute("aria-label")).map((e) => e.className);
  return { live: c.getAttribute("aria-live"), role: c.getAttribute("role"), petits, orphelins };
});
ok("la console est une zone aria-live (role=log)", a11y.live === "polite" && a11y.role === "log");
ok("toutes les cibles font au moins 44 px de haut", a11y.petits.length === 0, a11y.petits.join(", "));
ok("tous les champs de l'éditeur ont une étiquette", a11y.orphelins.length === 0, a11y.orphelins.join(", "));

/* 14. 390 px : pas de défilement de côté, même avec une très longue ligne de code */
const ctxm = await contexte({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
const pm = await ouvrir(ctxm);
await ecrireCode(pm, "vs1", 'print("' + "une très longue ligne de texte ".repeat(8) + '")\nprint(3 + 4)');
r = await executer(pm, "vs1");
const debord = await pm.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
const zoneDefile = await pm.evaluate(() => { const t = document.getElementById("py_essai"); return t.scrollWidth > t.clientWidth; });
ok("390 px : la page ne défile pas de côté ; la longue ligne défile dans sa zone", debord <= 0 && zoneDefile, "débord " + debord + " px");
ok("390 px : la console replie la longue sortie", await pm.evaluate(() => { const c = document.querySelector("#vs1 .editeur-py-console"); return c.scrollWidth <= c.clientWidth + 1; }));
ok("390 px : zéro erreur JavaScript", pm.erreurs.length === 0, pm.erreurs.join(" | "));
if (CAP) {
  await ecrireCode(pm, "vs1", 'print(3 + 4)\nprint("3" + "4")\nprint("3" + 4)');
  await executer(pm, "vs1");
  await capture(pm, "04_erreur_390", "#vs1");
}
await ctxm.close();

/* 15. l'impression : le programme écrit et la dernière sortie, ou des lignes vides */
await ecrireCode(p, "vs1", 'print("Train Q", 3, "min")');
await executer(p, "vs1");
await p.emulateMedia({ media: "print" });
const imp = await p.evaluate(() => {
  const vis = (s) => { const e = document.querySelector(s); return !!e && getComputedStyle(e).display !== "none" && e.offsetParent !== null; };
  return { code: document.querySelector("#vs1 .editeur-py-imp-code").innerText, sortie: document.querySelector("#vs1 .editeur-py-imp-sortie").innerText,
    zone: vis("#vs1 .editeur-py-zone"), imp: vis("#vs1 .editeur-py-imp"), boutons: vis("#vs1 .editeur-py-executer"),
    fond: getComputedStyle(document.querySelector("#vs1")).backgroundColor, encre: getComputedStyle(document.querySelector("#vs1 .editeur-py-imp-code")).color };
});
ok("impression : le programme écrit et la dernière sortie, sans boutons ni zone d'écran",
   imp.imp && !imp.zone && !imp.boutons && /print\("Train Q", 3, "min"\)/.test(imp.code) && /Train Q 3 min/.test(imp.sortie), JSON.stringify(imp).slice(0, 160));
ok("impression : encre sombre sur fond blanc", imp.fond === "rgb(255, 255, 255)" && imp.encre === "rgb(17, 17, 17)", imp.fond + " / " + imp.encre);
await p.emulateMedia({ media: "screen" });
await ecrireCode(p, "vs1", "");
await p.emulateMedia({ media: "print" });
ok("impression : sans programme, des lignes vides à remplir",
   await p.evaluate(() => document.querySelector("#vs1 .editeur-py-imp-code").classList.contains("editeur-py-imp-vide")));
await p.emulateMedia({ media: "screen" });
ok("page d'essai : zéro erreur JavaScript", p.erreurs.length === 0, p.erreurs.join(" | "));
await ctx.close();

/* 16. sans JavaScript : la zone (avec le code de départ) et le lien Vittascience restent */
const ctxs = await contexte({ javaScriptEnabled: false });
const ps = await ctxs.newPage();
await ps.goto(URL_PAGE);
ok("sans JavaScript : la zone de code (code de départ) et le lien Vittascience restent utilisables",
   (await ps.inputValue("#py_essai")) === 'print(3 + 4)\nprint("3" + "4")' && (await ps.locator("#vs1 a.vs-lien").isVisible()) &&
   (await ps.locator("#vs1 .editeur-py-sansjs").isVisible()));
await ctxs.close();

/* 18. le code en couleurs (règle d'or n°13, 05/11/2026) : sous la zone de saisie, aux mêmes mesures */
{
  const c = await contexte();
  const p = await c.newPage(); p.erreurs = []; p.on("pageerror", (e) => p.erreurs.push(e.message));
  await p.goto(URL_PAGE);
  const d = await p.evaluate(() => {
    const z = document.querySelector("#vs1 .editeur-py-zone"), ta = document.querySelector("#py_essai"), pre = z.querySelector(".editeur-py-couleurs");
    const a = getComputedStyle(ta), b = getComputedStyle(pre), ra = ta.getBoundingClientRect(), rb = pre.getBoundingClientRect();
    const mesures = ["fontFamily", "fontSize", "lineHeight", "paddingTop", "paddingLeft", "tabSize", "whiteSpace"].filter((k) => a[k] !== b[k]);
    return { actif: z.classList.contains("editeur-py-zone--couleurs"), texte: pre.textContent === ta.value + "\n",
      kw: [...pre.querySelectorAll(".py-kw")].map((e) => e.textContent), str: [...pre.querySelectorAll(".py-str")].map((e) => e.textContent),
      num: [...pre.querySelectorAll(".py-num")].map((e) => e.textContent), encre: a.color, curseur: a.caretColor, ecarts: mesures,
      place: Math.abs(ra.left - rb.left) < 1 && Math.abs(ra.top - rb.top) < 1 && Math.abs(ra.width - rb.width) < 1,
      legendes: document.querySelectorAll(".py-legende").length, cache: pre.getAttribute("aria-hidden") };
  });
  ok("couleurs : le code de la zone est coloré dessous (print en mot-clé, \"3\" en texte, 3 et 4 en nombres)",
     d.actif && d.texte && d.kw.join() === "print,print" && d.str.join() === '"3","4"' && d.num.join() === "3,4", JSON.stringify(d).slice(0, 200));
  ok("couleurs : le texte de la zone est transparent, le curseur reste visible", d.encre === "rgba(0, 0, 0, 0)" && d.curseur !== "rgba(0, 0, 0, 0)", d.encre + " / " + d.curseur);
  ok("couleurs : même police, même interligne, mêmes marges, même place que la zone (le curseur tombe sur sa lettre)", d.place && d.ecarts.length === 0, d.ecarts.join(", "));
  ok("couleurs : la couche colorée est muette pour un lecteur d'écran ; une seule légende 🎨 dans la page", d.cache === "true" && d.legendes === 1, d.cache + " · " + d.legendes);
  await ecrireCode(p, "vs1", 'seuil = 28\nif seuil > 20:  # chaud\n    print("Rouge")');
  const e = await p.evaluate(() => { const pre = document.querySelector("#vs1 .editeur-py-couleurs");
    return { v: [...pre.querySelectorAll(".py-var")].map((x) => x.textContent).join(), c: pre.querySelector(".py-com") && pre.querySelector(".py-com").textContent,
      o: [...pre.querySelectorAll(".py-op")].map((x) => x.textContent).join(), couleur: getComputedStyle(pre.querySelector(".py-kw")).color }; });
  ok("couleurs : à chaque frappe, les variables (cyan), les opérateurs, le commentaire suivent", e.v === "seuil,seuil" && e.o === "=,>" && e.c === "# chaud" && e.couleur === "rgb(198, 142, 242)", JSON.stringify(e));
  await ecrireCode(p, "vs1", Array.from({ length: 40 }, (_, i) => "x" + i + " = " + i).join("\n") + "\n" + "y = " + "1 + ".repeat(60) + "1");
  const sc = await p.evaluate(() => { const ta = document.querySelector("#py_essai"), pre = document.querySelector("#vs1 .editeur-py-couleurs");
    ta.scrollTop = 200; ta.scrollLeft = 150; ta.dispatchEvent(new Event("scroll")); return [ta.scrollTop, pre.scrollTop, ta.scrollLeft, pre.scrollLeft]; });
  // la zone grandit avec le programme (elle ne défile pas en hauteur) ; une longue ligne, elle, la fait défiler de côté
  ok("couleurs : quand une longue ligne fait défiler la zone de côté, le code coloré défile avec elle", sc[0] === sc[1] && sc[2] > 0 && sc[2] === sc[3], sc.join(" · "));
  await ecrireCode(p, "vs1", 'print("Train", 3)');
  await p.emulateMedia({ media: "print" });
  const im = await p.evaluate(() => { const k = document.querySelector("#vs1 .editeur-py-imp-code .py-kw"); return k ? getComputedStyle(k).color : null; });
  ok("couleurs : à l'impression, le programme garde ses couleurs, en teintes foncées pour le papier", im === "rgb(106, 27, 154)", String(im));
  await p.emulateMedia({ media: "screen", forcedColors: "active" });
  const fc = await p.evaluate(() => ({ pre: getComputedStyle(document.querySelector("#vs1 .editeur-py-couleurs")).display, ta: getComputedStyle(document.querySelector("#py_essai")).color }));
  ok("couleurs : en mode « couleurs forcées » (contraste élevé), la zone redevient du texte ordinaire", fc.pre === "none" && fc.ta !== "rgba(0, 0, 0, 0)", JSON.stringify(fc));
  await p.emulateMedia({ media: "screen", forcedColors: "none" });
  ok("couleurs : zéro erreur JavaScript", p.erreurs.length === 0, p.erreurs.join(" | "));
  await c.close();
  // sans le fichier des couleurs : l'éditeur reste monochrome, et lisible
  const SANS = path.join(TMP, "page_sans_couleurs.html");
  fs.writeFileSync(SANS, fs.readFileSync(PAGE, "utf8").replace(/<script src="[^"]*code-colore\.js"><\/script>/, ""));
  const c2 = await contexte(); const p2 = await c2.newPage(); await p2.goto(pathToFileURL(SANS).href);
  const m = await p2.evaluate(() => ({ actif: document.querySelector("#vs1 .editeur-py-zone").classList.contains("editeur-py-zone--couleurs"),
    encre: getComputedStyle(document.querySelector("#py_essai")).color, pre: getComputedStyle(document.querySelector("#vs1 .editeur-py-couleurs")).display }));
  ok("sans code-colore.js : l'éditeur reste en une couleur, lisible (rien de transparent)", !m.actif && m.encre !== "rgba(0, 0, 0, 0)" && m.pre === "none", JSON.stringify(m));
  await c2.close();
}

/* 19. le pas à pas (audit « Ultra-premium total », suivi n°8, 09/12/2026) : la ligne qui vient, les boîtes qui changent */
{
  const c = await contexte();
  const p = await c.newPage(); p.erreurs = []; p.on("pageerror", (e) => p.erreurs.push(e.message));
  p.on("dialog", (d) => { dialogues.push(d.type() + " : " + d.message()); d.dismiss().catch(() => {}); });
  await p.goto(URL_PAGE); await p.waitForSelector("#vs1.editeur-py--actif");
  const fins = () => p.evaluate(() => window.__fins.length);
  const ici = (id) => p.locator(`#${id} .editeur-py-marge .editeur-py-marque-ici`).innerText().catch(() => "");
  const fait = (id) => p.locator(`#${id} .editeur-py-marge .editeur-py-marque-fait`).innerText().catch(() => "");
  const etatDe = (id) => p.locator(`#${id} .editeur-py-etat`).innerText();
  const boitesDe = (id) => p.evaluate((id) => [...document.querySelectorAll(`#${id} .editeur-py-boite`)].map((b) => ({
    nom: b.querySelector(".editeur-py-boite-nom").textContent, val: b.querySelector(".editeur-py-boite-val").textContent,
    type: (b.querySelector(".editeur-py-boite-type") || {}).textContent || "", avant: (b.querySelector(".editeur-py-boite-avant") || {}).textContent || "",
    change: b.classList.contains("editeur-py-boite--change") })), id);
  // la bande est-elle sur la ligne qu'elle annonce ? (le haut du texte de cette ligne, mesuré dans la couche colorée)
  const bandeSurLigne = (pg, id) => pg.evaluate((id) => {
    const b = document.querySelector(`#${id} .editeur-py-ici`), m = document.querySelector(`#${id} .editeur-py-marque-ici`);
    if (!b || b.hidden || !m) return { ok: false, pourquoi: "pas de bande" };
    const n = +m.textContent.trim(), pre = document.querySelector(`#${id} .editeur-py-couleurs`), ta = document.querySelector(`#${id} textarea`);
    const w = document.createTreeWalker(pre, NodeFilter.SHOW_TEXT); let x, l = 1, haut = null;
    while ((x = w.nextNode())) {
      const t = x.textContent;
      for (let i = 0; i < t.length; i++) {
        if (t[i] === "\n") { l++; continue; }
        if (l === n && haut === null) { const r = document.createRange(); r.setStart(x, i); r.setEnd(x, i + 1); haut = r.getBoundingClientRect(); }
      }
    }
    const bb = b.getBoundingClientRect();
    return { ok: haut !== null && haut.top >= bb.top - 1 && haut.bottom <= bb.bottom + 1, bande: [Math.round(bb.top), Math.round(bb.bottom)], texte: haut && [Math.round(haut.top), Math.round(haut.bottom)], n, police: getComputedStyle(ta).fontSize };
  }, id);
  async function pas(id) {   // un clic sur ⏭, puis on attend l'arrêt suivant (ou la fin)
    const avant = await etatDe(id), n = await fins();
    await p.click(`#${id} .editeur-py-pas`);
    await p.waitForFunction(([id, a, n]) => window.__fins.length > n || (document.querySelector(`#${id} .editeur-py-etat`).textContent !== a &&
      !document.querySelector(`#${id} .editeur-py-pas`).disabled), [id, avant, n], { timeout: 10000 });
  }
  async function demarrer(id, code) {
    await ecrireCode(p, id, code);
    await p.click(`#${id} .editeur-py-pas`);
    await p.waitForSelector(`#${id} .editeur-py-marge .editeur-py-marque-ici`, { timeout: 15000 });
  }

  ok("pas à pas : 👣 est dans la barre des éditeurs d'activité, pas dans l'éditeur d'essai de l'échauffement",
     await p.locator("#vs1 .editeur-py-pas").isVisible() && await p.locator("#vs2 .editeur-py-pas").isVisible() &&
     (await p.locator("#vsE .editeur-py-pas").count()) === 0 && !(await p.locator("#vs1 .editeur-py-jusquau-bout").isVisible()));

  await demarrer("vs1", "minutes = 4\nminutes = minutes - 1\nprint(minutes)");
  const d0 = await p.evaluate(() => ({ ro: document.querySelector("#py_essai").readOnly, exe: document.querySelector("#vs1 .editeur-py-executer").disabled,
    bouton: document.querySelector("#vs1 .editeur-py-pas").textContent, fin: !document.querySelector("#vs1 .editeur-py-jusquau-bout").hidden,
    boites: !document.querySelector("#vs1 .editeur-py-boites").hidden, bande: !document.querySelector("#vs1 .editeur-py-ici").hidden, debug: window.Sk.debugging }));
  ok("pas à pas : Python s'arrête AVANT la ligne 1 (➜ 1), la zone est en lecture seule, ▶ attend, ⏭ et ⏩ sont là",
     (await ici("vs1")).trim() === "1" && /Prochaine ligne : 1/.test(await etatDe("vs1")) && d0.ro && d0.exe && d0.bouton === "⏭ Ligne suivante" && d0.fin && d0.boites && d0.bande && d0.debug === true,
     JSON.stringify(d0));
  ok("pas à pas : avant la ligne 1, aucune boîte", (await boitesDe("vs1")).length === 0 && /aucune boîte/.test(await p.locator("#vs1 .editeur-py-boites").innerText()));
  const fx = await p.evaluate(() => { const b = document.querySelector("#vs1 .editeur-py-pas"); b.focus(); return document.activeElement === b; });
  await p.keyboard.press("Enter");   // au clavier : Entrée sur ⏭ avance
  await p.waitForFunction(() => document.querySelector("#vs1 .editeur-py-marge .editeur-py-marque-ici") && document.querySelector("#vs1 .editeur-py-marge .editeur-py-marque-ici").textContent.trim() === "2");
  let b = await boitesDe("vs1");
  ok("pas à pas : après la ligne 1 (✔ 1, ➜ 2), la boîte minutes contient 4, de type int, « nouvelle boîte »",
     fx && (await fait("vs1")).trim() === "1" && b.length === 1 && b[0].nom === "minutes" && b[0].val === "4" && b[0].type === "int · nombre entier" &&
     b[0].change && /nouvelle boîte/.test(b[0].avant) && /nouvelle boîte minutes = 4/.test(await etatDe("vs1")), JSON.stringify(b));
  const bl = await bandeSurLigne(p, "vs1");
  ok("pas à pas : la bande jaune couvre exactement la ligne annoncée (➜ 2), mesurée sur le texte en couleurs", bl.ok, JSON.stringify(bl));
  ok("pas à pas : au clavier, le focus reste sur ⏭ d'une ligne à l'autre",
     await p.evaluate(() => document.activeElement === document.querySelector("#vs1 .editeur-py-pas")));
  await p.waitForTimeout(5600);   // regarder plus longtemps que la limite de calcul (5 s) : ce temps ne compte pas
  await pas("vs1");
  b = await boitesDe("vs1");
  ok("pas à pas : après la ligne 2, minutes passe de 4 à 3 — la boîte le montre (avant : 4) et l'état le dit",
     b.length === 1 && b[0].val === "3" && b[0].change && b[0].avant === "avant : 4" && /minutes : 4 → 3/.test(await etatDe("vs1")) && (await ici("vs1")).trim() === "3",
     JSON.stringify(b) + " · " + await etatDe("vs1"));
  await pas("vs1");
  let r = await p.evaluate(() => window.__fins[window.__fins.length - 1]);
  const d1 = await p.evaluate(() => ({ ro: document.querySelector("#py_essai").readOnly, bouton: document.querySelector("#vs1 .editeur-py-pas").textContent,
    fin: document.querySelector("#vs1 .editeur-py-jusquau-bout").hidden, titre: document.querySelector("#vs1 .editeur-py-boites-titre").textContent,
    bande: document.querySelector("#vs1 .editeur-py-ici").hidden }));
  ok("pas à pas : 5,6 s passées à regarder n'ont pas arrêté le programme ; la fin est annoncée (editeur-py:fin, pas = true), sortie « 3 »",
     r && r.pas === true && !r.erreur && !r.arret && r.sortie === "3\n" && /Fin du programme/.test(await etatDe("vs1")) && /affiché dans la console/.test(await etatDe("vs1")),
     JSON.stringify(r).slice(0, 160));
  ok("pas à pas : après la fin, la zone se réécrit, 👣 revient, les boîtes gardent leurs dernières valeurs",
     !d1.ro && d1.bouton === "👣 Pas à pas" && d1.fin && /à la fin du programme/.test(d1.titre) && d1.bande && (await boitesDe("vs1"))[0].val === "3", JSON.stringify(d1));
  await ecrireCode(p, "vs1", "x = 1");
  ok("pas à pas : changer le programme efface les boîtes et les marques de la marge (elles ne disent plus vrai)",
     await p.locator("#vs1 .editeur-py-boites").isHidden() && (await p.locator("#vs1 .editeur-py-marge .editeur-py-marque-fait").count()) === 0);

  // une boucle : Python revient sur la ligne du while à chaque nouveau tour
  await demarrer("vs1", "n = 0\nwhile n < 2:\n    n = n + 1\nprint(n)");
  const lignes = [(await ici("vs1")).trim()];
  let tours = 0;
  for (let k = 0; k < 12 && await p.locator("#vs1 .editeur-py-pas").innerText() === "⏭ Ligne suivante"; k++) {
    await pas("vs1"); const l = (await ici("vs1")).trim(); if (l) lignes.push(l);
    if (/la boucle fait un tour de plus/.test(await etatDe("vs1"))) tours++;
  }
  r = await p.evaluate(() => window.__fins[window.__fins.length - 1]);
  ok("pas à pas : une boucle while revient sur sa ligne à chaque tour (1, 2, 3, 2 🔁, 3, 4) et finit en affichant 2",
     lignes.join(",") === "1,2,3,2,3,4" && tours === 1 && r.sortie === "2\n" && r.pas, lignes.join(",") + " · tours " + tours);

  // une fonction : ses boîtes à elle, puis le retour à la ligne qui l'appelait
  await demarrer("vs1", "def double(n):\n    r = n * 2\n    return r\na = 3\nb = double(a)\nprint(b)");
  const dits = [await etatDe("vs1")]; let groupe = "";
  for (let k = 0; k < 10 && await p.locator("#vs1 .editeur-py-pas").innerText() === "⏭ Ligne suivante"; k++) {
    await pas("vs1"); dits.push(await etatDe("vs1"));
    if (!groupe && await p.locator("#vs1 .editeur-py-boites-fonction").count()) groupe = await p.locator("#vs1 .editeur-py-boites-fonction").innerText();
  }
  const tout = dits.join("\n");
  ok("pas à pas : def annonce une fonction prête, l'appel entre dans double(…) avec n = 3, le retour revient à la ligne 5 et range b = 6",
     /La fonction double\(…\) est prête/.test(tout) && /entre dans la fonction double\(…\)\. ✔ nouvelle boîte n = 3/.test(tout) &&
     /revient à la ligne 5, qui l'appelait\. ✔ nouvelle boîte b = 6/.test(tout) && /Dans la fonction double/.test(groupe) && /\bn\b/.test(groupe), tout.replace(/\n/g, " ⏐ ").slice(0, 400));

  // l'erreur : les boîtes juste avant, avec leur type — le texte "21" se voit
  await demarrer("vs1", 'minutes = "2" + "1"\nminutes = minutes - 1');
  await pas("vs1"); await pas("vs1");
  r = await p.evaluate(() => window.__fins[window.__fins.length - 1]);
  b = await boitesDe("vs1");
  ok("pas à pas : sur une erreur, la console l'explique (ligne 2) et les boîtes restent, juste avant : minutes = \"21\", un str",
     r.erreur && r.erreur.ligne === 2 && /juste avant l'erreur de la ligne 2/.test(await p.locator("#vs1 .editeur-py-boites-titre").innerText()) &&
     b.length === 1 && b[0].val === '"21"' && b[0].type === "str · texte" && (await p.locator("#vs1 .editeur-py-marge .editeur-py-ko").innerText()).trim() === "2",
     JSON.stringify(b));

  // les fonctions simulées de la page : on ne s'y arrête pas, leurs noms ne sont pas des boîtes
  await p.click("#vs2 .editeur-py-pas");
  await p.waitForSelector("#vs2 .editeur-py-marge .editeur-py-marque-ici", { timeout: 15000 });
  const l2 = (await ici("vs2")).trim();
  await pas("vs2");
  b = await boitesDe("vs2");
  ok("pas à pas : avec une simulation, le premier arrêt est la ligne 1 de l'élève ; seules ses boîtes apparaissent (h = 55), pas mesures ni rang",
     l2 === "1" && b.map((x) => x.nom).join() === "h" && b[0].val === "55" && (await ici("vs2")).trim() === "2", l2 + " · " + JSON.stringify(b));
  // ⏩ Jusqu'au bout : la suite sans s'arrêter (ici jusqu'à l'erreur de la ligne 3, h + "%")
  const n2 = await fins();
  await p.click("#vs2 .editeur-py-jusquau-bout");
  await p.waitForFunction((n) => window.__fins.length > n, n2, { timeout: 10000 });
  r = await p.evaluate(() => window.__fins[window.__fins.length - 1]);
  ok("pas à pas : ⏩ Jusqu'au bout finit le programme sans s'arrêter (ici, l'erreur de la ligne 3)",
     r.pas && r.erreur && r.erreur.ligne === 3 && r.sortie === "mesure 55\n" && (await p.locator("#vs2 .editeur-py-pas").innerText()) === "👣 Pas à pas", JSON.stringify(r).slice(0, 160));

  // ⏹ pendant un arrêt
  await demarrer("vs1", "a = 1\nb = 2\nc = 3");
  await pas("vs1");
  const n3 = await fins();
  await p.click("#vs1 .editeur-py-arreter");
  await p.waitForFunction((n) => window.__fins.length > n, n3, { timeout: 10000 });
  r = await p.evaluate(() => window.__fins[window.__fins.length - 1]);
  ok("pas à pas : ⏹ Arrêter, pendant un arrêt, arrête le programme ; la zone se réécrit, les boîtes restent (au moment de l'arrêt)",
     r.arret === "bouton" && r.pas && !(await p.locator("#py_essai").evaluate((t) => t.readOnly)) &&
     /au moment de l'arrêt/.test(await p.locator("#vs1 .editeur-py-boites-titre").innerText()) && (await boitesDe("vs1")).length === 1);

  // input() pendant le pas à pas
  await demarrer("vs1", 'n = int(input("Nombre ? "))\nprint(n * 2)');
  await p.click("#vs1 .editeur-py-pas");
  await p.waitForSelector("#vs1 .editeur-py-entree-champ", { timeout: 10000 });
  await p.fill("#vs1 .editeur-py-entree-champ", "21"); await p.keyboard.press("Enter");
  await p.waitForFunction(() => /\bn = 21\b/.test(document.querySelector("#vs1 .editeur-py-etat").textContent), null, { timeout: 10000 });
  await pas("vs1");
  r = await p.evaluate(() => window.__fins[window.__fins.length - 1]);
  ok("pas à pas : input() répond dans la console (l'invite et la réponse y restent), la boîte n reçoit 21, puis 42 s'affiche",
     r.pas && r.sortie === "42\n" && /Nombre \? 21\n42/.test(await consoleDe(p, "vs1")), JSON.stringify(r.sortie));

  // ▶ Exécuter n'est pas ralenti : Skulpt repasse hors du mode pas à pas
  await ecrireCode(p, "vs1", "print(1)");
  r = await executer(p, "vs1");
  ok("pas à pas : ▶ Exécuter, ensuite, s'exécute sans s'arrêter (Skulpt hors du mode pas à pas), sans boîtes",
     r.sortie === "1\n" && !r.pas && await p.evaluate(() => window.Sk.debugging === false) && await p.locator("#vs1 .editeur-py-boites").isHidden());
  await demarrer("vs1", "x = 1\ny = 2");
  await pas("vs1");
  await p.emulateMedia({ media: "print" });
  ok("pas à pas : à l'impression, les boîtes et la bande ne s'impriment pas",
     await p.evaluate(() => getComputedStyle(document.querySelector("#vs1 .editeur-py-boites")).display === "none"));
  await p.emulateMedia({ media: "screen" });
  await p.click("#vs1 .editeur-py-jusquau-bout");
  await p.waitForFunction(() => document.querySelector("#vs1 .editeur-py-pas").textContent === "👣 Pas à pas");
  ok("pas à pas : zéro erreur JavaScript, aucune fenêtre", p.erreurs.length === 0 && dialogues.length === 0, p.erreurs.join(" | "));
  await capture(p, "19_pas_a_pas_1280", "#vs1");
  await c.close();

  // 390 px : la barre et les boîtes tiennent, sans défilement de côté ; cibles de 44 px
  const cm = await contexte({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const pm = await cm.newPage(); await pm.goto(URL_PAGE); await pm.waitForSelector("#vs1.editeur-py--actif");
  await pm.evaluate(() => { const t = document.querySelector("#py_essai"); t.value = 'train = "Q"\nquai = "96 St"\nminutes = "2" + "1"\ntemperature_c = (77 - 32) / 1,8\nmessage = train + " - " + quai'; t.dispatchEvent(new Event("input", { bubbles: true })); });
  await pm.tap("#vs1 .editeur-py-pas");
  await pm.waitForSelector("#vs1 .editeur-py-marge .editeur-py-marque-ici", { timeout: 15000 });
  for (let k = 0; k < 4; k++) { const a = await pm.locator("#vs1 .editeur-py-etat").innerText(); await pm.tap("#vs1 .editeur-py-pas");
    await pm.waitForFunction((a) => document.querySelector("#vs1 .editeur-py-etat").textContent !== a, a); }
  const m = await pm.evaluate(() => {
    const vu = (x) => !x.hidden && x.getClientRects().length > 0;      // un bouton retiré par le CSS n'a pas de boîte
    const barre = [...document.querySelectorAll("#vs1 .editeur-py-barre .editeur-py-btn")];
    return { large: document.documentElement.scrollWidth,
      boutons: barre.filter(vu).map((x) => Math.round(x.getBoundingClientRect().height)),
      retires: barre.filter((x) => (x.matches(".editeur-py-executer") || x.matches(".editeur-py-depart")) && !vu(x)).length,
      boites: document.querySelectorAll("#vs1 .editeur-py-boite").length,
      deborde: [...document.querySelectorAll("#vs1 .editeur-py-boite")].some((x) => x.getBoundingClientRect().right > 390) };
  });
  ok("pas à pas à 390 px : pas de défilement de côté, quatre boîtes dans la page, boutons visibles de 44 px au moins, ▶ et ↺ retirés de la barre pendant le pas à pas",
     m.large <= 390 && m.boites === 4 && !m.deborde && m.boutons.length >= 3 && m.boutons.every((h) => h >= 44) && m.retires === 2, JSON.stringify(m));
  const bm = await bandeSurLigne(pm, "vs1");
  ok("pas à pas à 390 px (écran tactile, police de 16 px) : la bande couvre la ligne 5, même avec une ligne qui déborde de côté", bm.ok && bm.n === 5, JSON.stringify(bm));
  if (CAP) { await pm.locator("#vs1").scrollIntoViewIfNeeded(); await pm.screenshot({ path: path.join(CAP, "19_pas_a_pas_390.png"), fullPage: true }); }
  await cm.close();
}

/* 17. hors ligne : aucune requête distante pendant tout le banc */
ok("hors ligne : aucune requête vers le réseau pendant tout le banc", reseau.length === 0, reseau.slice(0, 3).join(" | "));

await nav.close();
fs.rmSync(TMP, { recursive: true, force: true });
console.log(`\n${nOk} / ${nOk + nKo} vérifications passées`);
