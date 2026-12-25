#!/usr/bin/env node
/* Suite de tests Playwright du lot 3e_C9.2 + 3e_C8.3 « La station d'alerte
   cyclonique se programme ».

   La suite SIMULE la séquence comme un élève (méthode du « dé de 5e ») et
   prend une capture d'écran à chaque action (dossier passé en argument 2,
   défaut /tmp/captures_station). Elle ne déclare que ce qu'elle exécute.

   Usage : node tests_3e_C9.2-C8.3.mjs [dossier_du_lot] [dossier_captures]      */
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { execSync, execFileSync } from "node:child_process";
import { pathToFileURL } from 'node:url';


/* Règle d'or n°300 (révision du 15/11/2026) : les 62 questions de la page, posées par des listes déroulantes, sont
   devenues des groupes de boutons radio (fieldset.qcm-groupe) qui portent leur valeur. selectOption, fill et
   inputValue visant un groupe cochent ou lisent la proposition de cette valeur. Un { index: n } du banc visait la
   n-ième ligne de l'ancienne liste (l'invite « — choisis — » était la ligne 0) : ORIGINE garde cet ordre, et l'index
   devient la VALEUR qui s'y trouvait — le mélange des boutons ne la déplace pas. On vise la valeur, jamais la place. */
const ORIGINE = {"be_1": ["", "Acquérir", "Traiter", "Communiquer", "Alimenter"], "be_2": ["", "une boîte étiquetée qui garde une valeur", "un câble de la carte qui transporte la valeur", "un type d'écran qui affiche les nombres", "une erreur de programme signalée par le logiciel"], "be_3": ["", "0 et 1023", "0 et 100", "−512 et 512", "0 et 5"], "ph_pred": ["", "sens1", "sens2", "arret", "nsp"], "a1_e1": ["", "comportement (ce que fait la station)", "performance (à quelle vitesse / avec quelle qualité)", "coût (le prix des composants et du montage)", "esthétique (l'allure de la station, ses couleurs)"], "a1_e2": ["", "comportement (ce que fait la station)", "performance (à quelle vitesse / avec quelle qualité)", "coût (le prix des composants et du montage)", "esthétique (l'allure de la station, ses couleurs)"], "a1_e3": ["", "le cahier des charges de la mairie", "le professeur, pour que l'exercice tombe juste", "le programme, qui les calcule pendant le cyclone", "le potentiomètre, tourné jusqu'en butée"], "a1_1": ["", "Acquérir", "Traiter", "Communiquer", "Alimenter"], "a1_2": ["", "Acquérir", "Traiter", "Communiquer", "Alimenter"], "a1_3": ["", "Acquérir", "Traiter", "Communiquer", "Alimenter"], "a1_4": ["", "Acquérir", "Traiter", "Communiquer", "Alimenter"], "a1_5": ["", "Acquérir", "Traiter", "Communiquer", "Alimenter"], "a1_6": ["", "Acquérir", "Traiter", "Communiquer", "Alimenter"], "a2_s4": ["", "veille", "ouragan majeur", "tempête tropicale", "panne"], "a2_q1": ["", "losange 178 : NON → losange 118 : OUI → ouragan", "losange 178 : OUI → ouragan majeur", "losange 63 : OUI → losange 118 : OUI → ouragan majeur", "aucun losange : la lecture du vent mène droit à « veille »"], "a2_q2": ["", "parce qu'un vent à 200 km/h doit finir en « ouragan majeur », pas en « ouragan »", "parce que la carte compare plus vite les grands nombres, et gagne ainsi du temps", "par habitude : l'ordre des losanges ne change rien au niveau affiché", "parce que le capteur envoie d'abord les grandes vitesses, puis les petites"], "a2_q3": ["", "la boucle : la station recommence sans fin", "une erreur de dessin, à effacer du schéma", "le retour du courant électrique vers la pile", "la fin du programme : la station s'arrête là"], "a2_q4": ["", "une décision, avec deux sorties OUI / NON", "une action, que la station exécute à coup sûr", "le début du programme, d'où partent les flèches", "un capteur, qui envoie sa mesure au programme"], "a2_q5": ["", "ouragan majeur : « ≥ 178 » veut dire 178 COMPRIS", "ouragan : 178 n'est pas encore « au-dessus » de 178", "veille : le losange ne répond ni OUI ni NON", "impossible à savoir sans faire tourner le programme"], "a2_q6": ["", "1 : la conversion de la mesure en km/h", "3 : les trois losanges, qui sont des traitements", "4 : seulement les quatre commandes de niveau", "5 : la conversion et les quatre commandes"], "a2_q7": ["", "un commentaire de lecture : il explique le dessin sans faire partie de l'algorigramme", "un rectangle de traitement : un calcul que la station refait à chaque tour de boucle", "un losange de décision déguisé, qui choisit de recommencer ou non", "le symbole normalisé de la boucle, qu'on doit dessiner dans tout algorigramme"], "a2_q8": ["", "elle mesure le vent UNE SEULE FOIS, affiche un niveau, puis ne bouge plus", "elle mesure deux fois plus vite, puisqu'il n'y a plus de retour à faire", "rien ne change : la flèche est décorative, la carte boucle de toute façon", "elle repart au DÉBUT toute seule, comme tout programme qui arrive au bout"], "a2_q9": ["", "4 — un par niveau : ouragan majeur, ouragan, tempête tropicale, veille", "3 — un par losange : 178, 118 et 63, chacun mène à son niveau", "1 — l'algorigramme est une ligne droite, de la lecture au retour de boucle", "une infinité, puisque la boucle ne s'arrête jamais et repasse sans cesse"], "a2_q10": ["", "dans quel langage on programmera : blocs, C++, Python… le raisonnement, lui, reste le même", "l'ordre dans lequel les tests se font : c'est au programmeur de le décider ensuite", "ce que le système fait quand aucun seuil n'est atteint : ce cas-là n'a pas de bloc à lui", "où se prennent les décisions : les losanges ne disent pas quelle question ils posent"], "a3_p1b": ["", "ouragan : ta vitesse dépasse 118, sans atteindre 178", "tempête tropicale : ta vitesse dépasse 63, le premier seuil", "ouragan majeur : ta vitesse est déjà un vent très fort", "veille : ta vitesse n'atteint pas le dernier seuil, 178"], "a3_p2": ["", "tempête tropicale — c'est le bug, et il coûte DEUX niveaux !", "ouragan majeur, comme le tien : l'ordre des tests ne change pas le résultat", "veille : à 200 km/h, le premier test répond NON et tout s'arrête", "un message d'erreur, car deux tests peuvent répondre OUI à la fois"], "a3_p2b": ["", "sur 178 pile, et sur elle seule : elle affiche « ouragan » au lieu d'« ouragan majeur »", "sur toutes les valeurs au-dessus de 178 : elle affiche « ouragan » au lieu d'« ouragan majeur »", "sur toutes les valeurs en dessous de 63", "sur aucune : « > » et « ≥ » font la même chose dès qu'on arrondit la vitesse"], "a3_p3": ["", "orange seul allumé et pulsant, les trois autres voyants éteints, buzzer muet, écran « OURAGAN »", "vert allumé fixe, tout le reste éteint, écran « VEILLE » : l'alerte n'a pas encore commencé", "rouge allumé et pulsant, buzzer qui sonne, écran « OURAGAN MAJEUR » : c'est déjà un vent violent", "jaune et orange allumés tous les deux, buzzer muet, écran « OURAGAN » : 130 dépasse 63 et 118"], "a3_p3b": ["", "un sous-programme allume sa sortie sans éteindre les autres", "le potentiomètre est cassé et envoie deux valeurs à la fois", "la boucle tourne trop vite pour que l'œil voie le changement", "il manque le bloc « attendre 200 millisecondes »"], "a4_q1": ["", "le buzzer se tait, mais l'écran et le voyant restent en alerte", "toute la station s'éteint jusqu'à la prochaine mesure du vent", "la station redescend d'un niveau, puisque l'agent a vu l'alerte", "rien : le bouton ne sert qu'au démarrage, pour lancer les mesures"], "a4_q2": ["", "le changement de niveau est un NOUVEL événement : l'acquittement est effacé", "le bouton est resté coincé, et la carte lit l'appui comme un nouvel appel", "le programme a un bug : un acquittement devrait durer jusqu'à la fin du cyclone", "le bouton n'a coupé le son que pour un temps fixé, puis il revient"], "a4_q3": ["", "le cahier des charges l'exige : l'information visuelle doit rester tant que dure l'alerte", "c'est un oubli du programmeur : il a coupé le buzzer et n'a pas pensé au voyant", "le voyant consomme trop peu pour qu'on ait besoin de l'éteindre, même pendant une longue alerte", "le bouton ne peut commander qu'une sortie à la fois, et il a déjà choisi le buzzer"], "a4_q4": ["", "niveauPrecedent", "vitesseVent", "mesureBrute", "le moniteur série"], "a5_q1": ["", "ils ne changent jamais pendant l'exécution : le programme interdit de les modifier par accident", "pour qu'ils changent tout seuls avec le vent, comme la vitesse lue sur A1 à chaque tour", "parce que « const » rend le programme plus rapide à téléverser, et la carte le lit alors en premier", "c'est obligatoire pour tous les nombres écrits en dur dans un programme en C++"], "a5_q2": ["", "le calcul de conversion de l'échelle du capteur vers l'échelle lisible", "le bloc « si / sinon » du palier 2, qui range chaque vitesse dans son niveau", "le bloc « répéter indéfiniment », qui relit le capteur à chaque tour", "le bloc d'affichage sur le moniteur, qui écrit la vitesse en km/h"], "a5_q3": ["", "le SINON SI de notre algorithme : testé seulement si le premier SI a répondu non", "une deuxième boucle, qui reprend les tests depuis le début à chaque tour", "une erreur de traduction du logiciel de blocs : en C++ on écrirait deux if séparés", "un commentaire, que la carte saute quand elle exécute le programme"], "a5_q4": ["", "la boucle reste lisible, et l'affichage se teste et se corrige à UN seul endroit", "le programme devient plus lent, donc plus sûr : l'écran a le temps de se rafraîchir", "c'est purement décoratif : la carte exécute exactement les mêmes instructions", "ça évite d'utiliser des variables, puisque le sous-programme garde tout en lui"], "a5_q5": ["", "leur seuil de tempête tropicale est mal réglé (par exemple 118 au lieu de 63) ou le SINON SI a disparu", "le potentiomètre est cassé (la vitesse ne monte plus), et la station reste bloquée sur la dernière valeur lue", "le moniteur série ment : il affiche l'ancien niveau, le temps que la carte calcule le nouveau", "le CAN ne sait pas compter au-delà de 100, donc toute vitesse plus forte se lit comme une veille"], "a6_v1": ["", "40 km/h (franchement dans la zone)", "62 km/h (trop près de la frontière pour un test nominal)", "150 km/h", "0 km/h uniquement"], "a6_v2": ["", "117 ET 118 : juste sous la frontière, et pile dessus", "seulement 118 : c'est la seule valeur qui compte pour ce seuil", "90 et 150 : une valeur de chaque côté, bien loin de la frontière", "119 seulement : juste au-dessus de la frontière, pour être sûr"], "a6_v3": ["", "OURAGAN MAJEUR : « à partir de 178 » veut dire 178 compris (≥)", "OURAGAN : 178 n'est pas encore « au-dessus » de 178, il faut le dépasser (>)", "au choix du programmeur, tant qu'il l'écrit dans le protocole de recette", "l'écran s'éteint : la station hésite entre deux niveaux"], "a6_v4": ["", "chronométrer le délai entre le franchissement du seuil et le changement d'affichage, exigence : moins de 1 s", "regarder si « ça a l'air rapide » en tournant le potentiomètre devant toute la classe", "compter les blocs du programme : moins il y a de blocs, plus la station réagit vite au franchissement du seuil", "mesurer la longueur des câbles, car le signal met plus de temps à parcourir un câble long"], "a6_v5": ["", "il faut prouver que le son se coupe À l'appui ET qu'il repart à l'événement suivant", "le bouton s'use vite : on vérifie qu'il marche encore au deuxième appui", "un seul essai suffirait, mais deux font plus sérieux devant l'agent de la mairie", "la mairie paie au nombre d'essais, et chaque essai doit figurer au procès-verbal de recette"], "a7_r1": ["", "conforme", "non conforme"], "a7_r2": ["", "conforme", "non conforme"], "a7_r3": ["", "conforme", "non conforme"], "a7_r4": ["", "conforme", "non conforme"], "a7_a5": ["", "veille", "tempête tropicale", "ouragan", "ouragan majeur"], "a7_r5": ["", "conforme", "non conforme"], "a7_a6": ["", "veille", "tempête tropicale", "ouragan", "ouragan majeur"], "a7_r6": ["", "conforme", "non conforme"], "a7_a7": ["", "veille", "tempête tropicale", "ouragan", "ouragan majeur"], "a7_r7": ["", "conforme", "non conforme"], "a7_a8": ["", "veille", "tempête tropicale", "ouragan", "ouragan majeur"], "a7_r8": ["", "conforme", "non conforme"], "a7_a9": ["", "veille", "tempête tropicale", "ouragan", "ouragan majeur"], "a7_r9": ["", "conforme", "non conforme"], "a7_a10": ["", "veille", "tempête tropicale", "ouragan", "ouragan majeur"], "a7_r10": ["", "conforme", "non conforme"], "a7_r11": ["", "conforme", "non conforme"], "a7_r12": ["", "conforme", "non conforme"], "a7_r13": ["", "conforme", "non conforme"]};
function _groupesRadio(page){
  const estGroupe = s => page.evaluate(s => { const e = document.querySelector(s); return !!(e && e.tagName === 'FIELDSET' && e.classList.contains('qcm-groupe')); }, s);
  const origIV = page.inputValue.bind(page);
  page.inputValue = async (sel, ...reste) => (typeof sel === 'string' && await estGroupe(sel))
    ? page.evaluate(s => document.querySelector(s).value, sel) : origIV(sel, ...reste);
  for (const nom of ['selectOption', 'fill']) {
    const orig = page[nom].bind(page);
    page[nom] = async (sel, val, ...reste) => {
      if (!(typeof sel === 'string' && await estGroupe(sel))) return orig(sel, val, ...reste);
      let v = (val && typeof val === 'object') ? val : { label: String(val), value: String(val) };
      if (v.index !== undefined) {
        const id = sel.replace(/^#/, ''), liste = ORIGINE[id];
        if (!liste || liste[v.index] === undefined) throw new Error('pas de ligne ' + v.index + ' dans l\'ancienne liste ' + sel);
        v = { value: liste[v.index], label: liste[v.index] };
      }
      const ok = await page.evaluate(([s, v]) => {
        const e = document.querySelector(s); const inputs = [...e.querySelectorAll('input[type=radio]')];
        const lib = i => (e.querySelector('label[for="' + i.id + '"]') || {}).textContent?.trim();
        const c = inputs.find(i => i.value === v.value) || inputs.find(i => lib(i) === v.label);
        if (!c) return false;
        c.checked = true; c.dispatchEvent(new Event('input', {bubbles: true})); c.dispatchEvent(new Event('change', {bubbles: true})); return true;
      }, [sel, v]);
      if (!ok) throw new Error('aucune proposition « ' + JSON.stringify(v) + ' » dans ' + sel);
    };
  }
  return page;
}

/* Playwright : installation locale si présente, sinon installation globale. */
let chromium;
try { ({ chromium } = await import("playwright")); }
catch {
  const racineGlobale = execSync("npm root -g").toString().trim();
  ({ chromium } = createRequire(import.meta.url)(path.join(racineGlobale, "playwright", "index.js")));
}

const LOT = path.resolve(process.argv[2] || ".");
const CAP = path.resolve(process.argv[3] || "/tmp/captures_station");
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

/* ── vérification des liens locaux (href/src/data) des HTML du lot ── */
function verifLiens() {
  const htmls = [];
  (function walk(d) {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      const p = path.join(d, e.name);
      if (e.isDirectory()) walk(p);
      else if (e.name.endsWith(".html")) htmls.push(p);
    }
  })(LOT);
  let casses = [];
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

  /* ════════ SÉQUENCE — simulée comme un élève ════════ */
  const SEQ = "sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html";
  await page.goto(url(SEQ));
  await page.waitForTimeout(600);
  await shot(page, "sequence_accueil");
  ok("séquence : chargement file:// sans erreur JS", erreursJS.length === 0, erreursJS.join(" | "));

  /* billet d'entrée */
  await page.selectOption("#be_1", "Acquérir");
  await page.selectOption("#be_2", { index: 1 });
  await page.selectOption("#be_3", { index: 1 });
  await page.click("#btnBillet");
  ok("billet d'entrée : feedback sans note affiché", await page.locator("#fbBillet.show").count() === 1,
     (await page.textContent("#fbBillet")).slice(0, 40));
  await shot(page, "billet_entree");

  /* identité + hypothèses */
  await page.fill("#id_nom", "TEST"); await page.fill("#id_prenom", "Éla");
  await page.fill("#id_classe", "3eT");
  await page.fill("#hyp1", "Je pense que le programme compare la vitesse du vent à des seuils fixés par la mairie.");
  await page.fill("#hyp2", "Je testerais plusieurs vitesses, surtout autour des seuils.");
  await shot(page, "identite_hypotheses");

  /* activité 1 */
  await page.selectOption("#a1_e1", { index: 2 });
  await page.selectOption("#a1_e2", { index: 1 });
  await page.selectOption("#a1_e3", { index: 1 });
  for (const [id, v] of [["a1_1","Acquérir"],["a1_2","Acquérir"],["a1_3","Traiter"],["a1_4","Communiquer"],["a1_5","Communiquer"],["a1_6","Alimenter"]])
    await page.selectOption("#"+id, v);
  await page.fill("#a1_just", "Le bouton fait entrer l'information « l'agent a pris connaissance de l'alarme », produite par un humain, alors que l'anémomètre capte une grandeur physique.");
  await page.click('[data-check="1"]');
  ok("activité 1 validée (9/9 + justification)", (await page.textContent("#fb1")).includes("9 / 9"), await page.textContent("#fb1"));
  await shot(page, "act1_validee");

  /* activité 2 — séance 2 */
  await page.click('.seance-tab[data-panel="s2"]');
  await page.fill("#a2_s1", "178"); await page.fill("#a2_s2", "118"); await page.fill("#a2_s3", "63");
  await page.selectOption("#a2_s4", "veille");
  for (const id of ["a2_q1","a2_q2","a2_q3","a2_q4","a2_q5","a2_q6","a2_q7","a2_q8","a2_q9","a2_q10"])
    await page.selectOption("#"+id, { index: 1 });
  await page.click('[data-check="2"]');
  ok("activité 2 validée (algorithme à 3 seuils + algorigramme 14/14, dont les 6 questions de lecture fine)",
     (await page.textContent("#fb2")).includes("14 / 14"), await page.textContent("#fb2"));
  await shot(page, "act2_validee");

  /* refonte v2 : les 6 questions ajoutées sous l'algorigramme existent bien */
  for (const id of ["a2_q5","a2_q6","a2_q7","a2_q8","a2_q9","a2_q10"])
    ok("question de lecture fine présente : #" + id, (await page.locator("#"+id).count()) === 1);
  ok("l'algorigramme distingue le commentaire du symbole (question a2_q7)",
     (await page.textContent("#a2_q7")).includes("commentaire de lecture"));

  /* verrou : act3 doit REFUSER sans expériences au banc.
     Séances de 55 min : l'activité 3 est coupée en deux — paliers 1 et 2 en
     séance 3, palier 3, journal et vérificateur en séance 4. */
  await page.click('.seance-tab[data-panel="s3"]');
  await page.fill("#a3_p1", "125");   // échelle unique : 512 x 250 / 1023
  for (const id of ["a3_p1b", "a3_p2", "a3_p2b"]) await page.selectOption("#"+id, { index: 1 });
  await page.click('.seance-tab[data-panel="s4"]');
  for (const id of ["a3_p3", "a3_p3b"]) await page.selectOption("#"+id, { index: 1 });
  await page.click('[data-check="3"]');
  ok("verrou expérientiel : act. 3 refusée sans manipulation au banc",
     (await page.textContent("#fb3")).includes("banc"), (await page.textContent("#fb3")).slice(0, 90));
  await shot(page, "act3_verrou_refuse");

  /* le banc : faire varier le vent, atteindre les 3 niveaux */
  /* un seul voyant allumé à la fois : invariant vérifié à chaque palier */
  const voyants = async () => page.evaluate(() =>
    ["Vert","Jaune","Orange","Rouge"].map(c =>
      document.getElementById("simDel"+c).className.includes("on") ? 1 : 0));

  for (const v of [10, 30, 70, 130, 40]) { await page.fill("#simVentNum", String(v)); await page.waitForTimeout(250); }
  ok("banc : VEILLE à 40 km/h — vert seul", (await page.getAttribute("#simLcd", "class")).includes("lcd-vert") &&
     JSON.stringify(await voyants()) === "[1,0,0,0]", await page.textContent("#simL1"));
  await shot(page, "banc_veille_40", "#bancCard");

  await page.fill("#simVentNum", "90"); await page.waitForTimeout(300);
  ok("banc : TEMPÊTE TROPICALE à 90 km/h — jaune seul, buzzer muet",
     (await page.getAttribute("#simLcd", "class")).includes("lcd-jaune") &&
     JSON.stringify(await voyants()) === "[0,1,0,0]" &&
     !(await page.getAttribute("#simBuz", "class")).includes("on"), await page.textContent("#simL1"));
  await shot(page, "banc_tempete_90", "#bancCard");

  await page.fill("#simVentNum", "150"); await page.waitForTimeout(300);
  ok("banc : OURAGAN à 150 km/h — orange seul, buzzer muet",
     (await page.getAttribute("#simLcd", "class")).includes("lcd-orange") &&
     JSON.stringify(await voyants()) === "[0,0,1,0]" &&
     !(await page.getAttribute("#simBuz", "class")).includes("on"), await page.textContent("#simL1"));
  await shot(page, "banc_ouragan_150", "#bancCard");

  await page.fill("#simVentNum", "200"); await page.waitForTimeout(300);
  ok("banc : OURAGAN MAJEUR à 200 km/h — rouge seul + buzzer qui sonne",
     (await page.getAttribute("#simLcd", "class")).includes("lcd-rouge") &&
     JSON.stringify(await voyants()) === "[0,0,0,1]" &&
     (await page.getAttribute("#simBuz", "class")).includes("on"), await page.textContent("#simL1"));
  await shot(page, "banc_majeur_200", "#bancCard");

  /* règle n°119 : le niveau est TOUJOURS écrit en toutes lettres, jamais seulement une couleur */
  const libelles = {};
  for (const [v, attendu] of [[40,"VEILLE"],[90,"TEMPETE"],[150,"OURAGAN"],[200,"MAJEUR"]]) {
    await page.fill("#simVentNum", String(v)); await page.waitForTimeout(220);
    libelles[v] = (await page.textContent("#simL1")).includes(attendu);
  }
  ok("règle n°119 : le niveau est écrit en toutes lettres aux 4 paliers",
     Object.values(libelles).every(Boolean), JSON.stringify(libelles));

  /* les SIX frontières, testées une par une — le cœur de la compétence C8.3 */
  const frontieres = [[62,"lcd-vert"],[63,"lcd-jaune"],[117,"lcd-jaune"],
                      [118,"lcd-orange"],[177,"lcd-orange"],[178,"lcd-rouge"]];
  for (const [v, classe] of frontieres) {
    await page.fill("#simVentNum", String(v)); await page.waitForTimeout(260);
    ok("frontière " + v + " km/h → " + classe.replace("lcd-",""),
       (await page.getAttribute("#simLcd", "class")).includes(classe), await page.textContent("#simL1"));
  }
  await shot(page, "banc_six_frontieres", "#bancCard");

  /* verrou de rédaction : act3 refusée tant que le journal de paliers est vide */
  await page.click('[data-check="3"]');
  ok("verrou de rédaction : act. 3 refusée tant que le journal de paliers est vide",
     (await page.textContent("#fb3")).includes("journal de paliers"),
     (await page.textContent("#fb3")).slice(0, 90));

  /* act3 doit maintenant passer */
  await page.fill("#a3_journal", "Palier 1 : potentiomètre à mi-course, le moniteur affichait 125 km/h ; la valeur monte quand je tourne, donc la lecture fonctionne. Palier 2 : à 62 j'ai lu VEILLE, à 63 TEMPETE TROPICALE. Palier 3 : à 150, l'orange seul était allumé, les trois autres éteints, buzzer muet.");
  await page.waitForTimeout(200);
  await page.click('[data-check="3"]');
  ok("activité 3 validée après manipulations (verrous lecture + 3 niveaux)",
     (await page.textContent("#fb3")).includes("6 / 6") && !(await page.textContent("#fb3")).includes("banc d'essai"),
     await page.textContent("#fb3"));
  await shot(page, "act3_validee");

  /* refonte v2 : la séance 2 est bien passée sur Vittascience, avec repli hors-ligne */
  ok("séance 2 : l'emplacement de l'interface Vittascience existe",
     (await page.locator("#vitta-embed").count()) === 1);
  // Étape 0 de la vague 2 (13/09/2026) : plus de cadre <iframe> (X-Frame-Options: SAMEORIGIN), un
  // lien-bouton vers le programme partagé ouvert dans un nouvel onglet ; le repli garde son Plan B,
  // le Plan A (« ouvre fr.vittascience.com/arduino dans un onglet ») est devenu la voie normale.
  ok("séance 2 : lien-bouton vers le programme partagé (nouvel onglet), aucun cadre, repli Plan B seul",
     (await page.locator("#vitta-embed a.vs-lien[target=_blank]").getAttribute("href")) === "https://fr.vittascience.com/arduino/?link=6a8e2a2348ed2" &&
     (await page.locator("#vitta-embed iframe").count()) === 0 &&
     (await page.textContent("#vitta-embed")).includes("Plan B") &&
     !(await page.textContent("#vitta-embed")).includes("Plan A"));
  /* l'activité 3 vit dans deux panneaux : sa première partie (#act3, séance 3)
     et sa suite (#act3-suite, séance 4) — on lit les deux ensemble */
  const texteAct3 = (await page.textContent("#act3")) + (await page.textContent("#act3-suite"));
  ok("séances 3-4 : une SEULE échelle, affirmée et sans reste (aucune trace de la maquette 0-100)",
     texteAct3.includes("Une seule échelle, une seule station") &&
     texteAct3.includes("250 km/h") &&
     !texteAct3.includes("seuil_vigilance"));
  ok("séances 3-4 : les trois seuils de Saffir-Simpson sont dans les paliers",
     ["63","118","178"].every(v => texteAct3.includes(v)));
  ok("séances 3-4 : ArduBlock est devenu un bonus facultatif hors parcours",
     texteAct3.includes("Bonus (facultatif — hors parcours obligatoire)") &&
     texteAct3.includes("ArduBlock"));
  /* 55 min : l'activité de ~70 min est coupée en deux parties nommées, à la
     frontière palier 2 / palier 3, et la suite s'ouvre sur une reprise */
  const parties = await page.evaluate(() => ["act3", "act3-suite"].map(id => {
    const a = document.getElementById(id);
    return a ? { num: a.querySelector(".num").textContent, duree: a.querySelector(".duree").textContent,
                 panneau: a.closest(".seance-panel").id,
                 paliers: [...a.querySelectorAll(".palier h4")].map(h => h.textContent.slice(0, 8)) } : null;
  }));
  ok("55 min : activité 3 en deux parties nommées (première partie / suite), 35 + 35 min, séances 3 et 4",
     parties[0] && parties[1] &&
     parties[0].num.includes("première partie") && parties[1].num.includes("suite") &&
     parties[0].duree.includes("~35") && parties[1].duree.includes("~35") &&
     parties[0].panneau === "s3" && parties[1].panneau === "s4", JSON.stringify(parties));
  ok("55 min : la coupe tombe entre le palier 2 et le palier 3",
     parties[0] && parties[0].paliers.includes("Palier 1") && parties[0].paliers.includes("Palier 2") &&
     !parties[0].paliers.includes("Palier 3") && parties[1].paliers.includes("Palier 3"));
  ok("55 min : la suite commence par une phrase de reprise, sans affirmer ce que l'élève a fait",
     await page.evaluate(() => {
       const r = document.querySelector("#act3-suite .reprise");
       return !!r && r.textContent.includes("Reprise de l'activité 3") && !/tu as (fait|construit|programmé)/i.test(r.textContent);
     }));
  for (const src of ["Images/bonus_ardublock_palier1.png", "Images/bonus_ardublock_palier2.png"])
    ok("capture réelle ArduBlock présente : " + src, (await page.locator(`img[src="${src}"]`).count()) === 1);

  /* ── règles n°94 / n°121 : les captures RÉELLES du programme Vittascience ── */
  const CAPS = ["C_1_demarrage","C_2_boucle_haut","C_3_boucle_bas",
                "C_4_mode_vert","C_5_mode_jaune","C_6_mode_orange","C_7_mode_rouge",
                "C_frontiere_062kmh_brut254","C_frontiere_063kmh_brut258",
                "C_frontiere_117kmh_brut479","C_frontiere_118kmh_brut483",
                "C_frontiere_177kmh_brut725","C_frontiere_178kmh_brut729"];
  for (const c of CAPS)
    ok("capture réelle Vittascience présente : " + c,
       await page.locator(`img[src="Images/vittascience/${c}.png"]`).count() === 1);
  ok("règle n°117 : chaque capture réelle porte un alt d'au moins 120 caractères",
     await page.evaluate(() => [...document.querySelectorAll('img[src^="Images/vittascience/"]')]
       .every(i => (i.getAttribute("alt") || "").length >= 120)));
  ok("réserve honnête : le simulateur dessine tous les voyants en vert, et c'est écrit",
     (await page.textContent("body")).includes("tous les voyants sont dessinés en vert") &&
     (await page.textContent("body")).includes("les voyants sont tous dessinés en vert"));
  ok("écart assumé : les 300 ms du programme réel sont expliqués, pas masqués",
     texteAct3.includes("300 ms"));

  /* séance 5 : acquittement puis re-déclenchement */
  await page.click('.seance-tab[data-panel="s5"]');
  await page.fill("#simVentNum", "200"); await page.waitForTimeout(300);
  await page.click("#btnAcquit"); await page.waitForTimeout(300);
  ok("banc : acquittement — buzzer muet, écran TOUJOURS rouge, voyant rouge TOUJOURS allumé",
     !(await page.getAttribute("#simBuz", "class")).includes("on") &&
     (await page.getAttribute("#simLcd", "class")).includes("lcd-rouge") &&
     (await page.getAttribute("#simDelRouge", "class")).includes("on"));
  await shot(page, "banc_acquitte", "#bancCard");
  await page.fill("#simVentNum", "50"); await page.waitForTimeout(400);
  await page.fill("#simVentNum", "210"); await page.waitForTimeout(400);
  ok("banc : nouvel événement — le buzzer REPART sans appui",
     (await page.getAttribute("#simBuz", "class")).includes("on"));
  await shot(page, "banc_retrigger", "#bancCard");
  /* l'expérience ② telle que la consigne l'écrit : acquitter à 178 ou plus,
     redescendre à 177 (ouragan), remonter à 178 — le buzzer doit repartir */
  ok("consigne de l'activité 4 : l'expérience ② cite la frontière 177/178, plus les anciens seuils",
     (await page.textContent("#act4")).includes("redescends sous 178") &&
     !/sous 100|au-dessus de 150/.test(await page.textContent("#act4")));
  await page.fill("#simVentNum", "200"); await page.waitForTimeout(300);
  await page.click("#btnAcquit"); await page.waitForTimeout(300);
  const muetApresAppui = !(await page.getAttribute("#simBuz", "class")).includes("on");
  await page.fill("#simVentNum", "177"); await page.waitForTimeout(400);
  const muetA177 = !(await page.getAttribute("#simBuz", "class")).includes("on");
  await page.fill("#simVentNum", "178"); await page.waitForTimeout(400);
  ok("banc : l'expérience ② telle qu'écrite — muet après l'appui, muet à 177, le buzzer REPART à 178",
     muetApresAppui && muetA177 && (await page.getAttribute("#simBuz", "class")).includes("on"));

  /* activité 4 */
  for (const id of ["a4_q1","a4_q2","a4_q3","a4_q4"]) await page.selectOption("#"+id, { index: 1 });
  await page.fill("#a4_exp", "alarmeAcquittee sert à retenir que l'agent a répondu ; elle repasse à faux quand le niveau change, car un changement est un nouvel événement.");
  await page.click('[data-check="4"]');
  ok("activité 4 validée (chronogramme + 2 expériences tracées)", (await page.textContent("#fb4")).includes("4 / 4") && !(await page.textContent("#fb4")).includes("banc"));
  await shot(page, "act4_validee");

  /* activité 5 — séance 6 */
  await page.click('.seance-tab[data-panel="s6"]');
  for (const id of ["a5_q1","a5_q2","a5_q3","a5_q4","a5_q5"]) await page.selectOption("#"+id, { index: 1 });
  await page.fill("#a5_exp", "La trace montre que la vitesse monte correctement de 97 à 161 : le capteur et la conversion sont innocentés, c'est la décision qui rate.");
  await page.click('[data-check="5"]');
  ok("activité 5 validée (lecture C++ + diagnostic)", (await page.textContent("#fb5")).includes("5 / 5"));
  await shot(page, "act5_validee");

  /* séance 7 : activité 6 */
  await page.click('.seance-tab[data-panel="s7"]');
  for (const id of ["a6_v1","a6_v2","a6_v3","a6_v4","a6_v5"]) await page.selectOption("#"+id, { index: 1 });
  await page.fill("#a6_redac", "Nominaux : 40, 90, 150, 200. Frontières : 162, 163, 1117, 1118, 1177, 1178. Performance : chronométrer le délai entre changement du vent et affichage. Interaction : appui bouton, puis nouvelle alerte. Décision : recette si 13/13 conformes.");
  await page.click('[data-check="6"]');
  ok("activité 6 : les six faux nombres voisins ne valident plus", (await page.textContent("#fb6")).includes("0/6 valeurs") && !(await page.evaluate(()=>!!window.__valid[6])));
  await page.fill("#a6_redac", "Essais nominaux : 40 (veille), 90 (tempête tropicale), 150 (ouragan), 200 (ouragan majeur). Frontières : 62 et 63, 117 et 118, 177 et 178, car les bugs vivent aux frontières. Performance : je chronomètre le temps entre le franchissement de 178 et l'affichage, exigence moins d'une seconde. Interaction : appui sur le bouton pendant l'alarme (le son se coupe), puis redescente et remontée (le buzzer repart). Règle de décision : recette prononcée si 13 essais sur 13 sont réussis, sinon ajournée avec réserves.");
  await page.click('[data-check="6"]');
  ok("activité 6 validée (5 choix, 6 frontières exactes et protocole déposé)", (await page.textContent("#fb6")).includes("5 / 5") && (await page.textContent("#fb6")).includes("6/6 valeurs") && (await page.textContent("#fb6")).includes("à relire") && await page.evaluate(()=>!!window.__valid[6]));
  await shot(page, "act6_protocole_redige");

  /* activité 7 (séance 8) : exécution — frontières exactes + chrono */
  await page.click('.seance-tab[data-panel="s8"]');
  // V3 : la page compte les 13 essais RÉELLEMENT joués, chacun avec son observation ; le banc les joue tous
  const restent = async () => (await page.textContent("#preuveRecetteV3")).trim();
  for (const v of [40, 90, 150, 200, 62, 63, 117, 118, 177, 178]) { await page.fill("#simVentNum", String(v)); await page.waitForTimeout(320); }
  ok("banc : les dix essais de vent sont observés (12 et 13 l'ont été à la séance 5), il reste le chrono", /12\/13/.test(await restent()) && /À jouer : 11\./.test(await restent()), await restent());
  await shot(page, "banc_frontieres_executees", "#bancCard");
  await page.click("#btnChrono");
  await page.waitForTimeout(1800);
  const chrono = await page.textContent("#chronoNote");
  ok("banc : temps de réponse mesuré et conforme (< 1 s)", /moins de 1 s\. Ce n’est pas une mesure de la station réelle/.test(chrono), chrono.slice(0, 200));
  await page.waitForTimeout(400);
  await page.click("#btnAcquit"); await page.waitForTimeout(400);                      // essai 12 : le son se coupe
  await page.fill("#simVentNum", "150"); await page.waitForTimeout(400);
  await page.fill("#simVentNum", "200"); await page.waitForTimeout(400);                // essai 13 : l'alarme repart seule
  ok("banc : appui puis nouvelle alerte, les 13 essais sont observés", /13\/13/.test(await restent()), await restent());
  await shot(page, "banc_chrono", "#bancCard");
  for (const [id, v] of [["a7_a5","veille"],["a7_a6","tempête tropicale"],["a7_a7","tempête tropicale"],
                         ["a7_a8","ouragan"],["a7_a9","ouragan"],["a7_a10","ouragan majeur"]])
    await page.selectOption("#" + id, v);
  for (let i = 1; i <= 13; i++) await page.selectOption("#a7_r" + i, "conforme");
  await page.fill("#a7_pv", "Procès-verbal de recette — le 19/08, nous avons exécuté les 13 essais du protocole sur le banc de simulation. 13 conformes sur 13, les six frontières vérifiées, temps de réponse 0,3 s (exigence < 1 s). Recette prononcée, sans réserve.");
  await page.click('[data-check="7"]');
  ok("activité 7 validée (13 essais observés, 13 verdicts, PV)",
     (await page.textContent("#fb7")).includes("6 / 6") && (await page.getAttribute("#fb7", "class")).split(" ").includes("ok") && !/Il manque|à comparer/.test(await page.textContent("#fb7")), (await page.textContent("#fb7")).slice(0, 160));
  await shot(page, "act7_recette_validee");

  /* progression + persistance */
  ok("progression : 7 / 7 activités validées", (await page.textContent("#progTxt")).includes("7 / 7"));
  const coches = await page.evaluate(() => ["s1","s2","s3","s4","s5","s6","s7","s8"].map(s => document.getElementById("done-"+s).textContent.trim()).join(""));
  ok("onglets : les 8 séances cochées ✔", coches === "✔".repeat(8), coches);
  await page.fill("#bilan1", "J'ai appris à programmer une interaction humain-machine.");
  await page.check('input[name="conf_c92"][value="3"]');
  await page.check('input[name="conf_c83"][value="3"]');
  ok("bilan : rappel d'hypothèse affiché", await page.isVisible("#rappelHyp"));
  await shot(page, "bilan_7sur7");
  await page.waitForTimeout(900); /* laisse la sauvegarde différée s'écrire */
  await page.reload(); await page.waitForTimeout(700);
  ok("persistance : progression 7/7 restaurée après rechargement", (await page.textContent("#progTxt")).includes("7 / 7"));
  ok("persistance : réponses restaurées (a2_s1 = 178)", (await page.inputValue("#a2_s1")) === "178");
  ok("persistance : verrous du banc restaurés (frontières cochées)",
     (await page.textContent("#v-bornes")).startsWith("✔"));
  await shot(page, "persistance_apres_rechargement");

  /* blocs règle n°4 + mode essentiel + loupe */
  const boutonsQCM = await page.locator('a.btn.qcm').count();
  ok("règle n°4 : UN SEUL bouton QCM dans la séquence", boutonsQCM === 1, String(boutonsQCM));
  const bonusCorriges = await page.evaluate(() => {
    const b = [...document.querySelectorAll("section.card h2")].find(h => h.textContent.includes("Bonus"));
    return b ? b.closest("section").querySelectorAll("details.correction").length : 0;
  });
  ok("règle n°86 : chaque défi bonus a son corrigé replié (3/3)", bonusCorriges === 3, String(bonusCorriges));

  /* encadré jumelage : les ouragans cités, et le tout REPLIÉ (hors parcours obligatoire) */
  const jumelage = await page.evaluate(() => {
    const s = [...document.querySelectorAll("details > summary")]
      .find(x => x.textContent.includes("New York lit-elle aussi ce dossier"));
    if (!s) return null;
    const d = s.parentElement;
    const interne = d.querySelector("details");
    return { replie: !d.open, interneReplie: !!interne && !interne.open,
             texte: d.textContent, tableaux: d.querySelectorAll("table").length };
  });
  ok("encadré jumelage présent", !!jumelage);
  ok("encadré jumelage : replié par défaut (ne coupe pas la situation déclenchante)",
     jumelage && jumelage.replie && jumelage.interneReplie);
  for (const nom of ["1938", "Irene", "Sandy", "Henri", "Ida"])
    ok("encadré jumelage : ouragan cité — " + nom, jumelage && jumelage.texte.includes(nom));
  ok("encadré jumelage : comparaison Martinique / New York en tableau",
     jumelage && jumelage.tableaux === 2, String(jumelage && jumelage.tableaux));
  ok("encadré jumelage : déclaré hors parcours obligatoire",
     jumelage && jumelage.texte.includes("hors parcours obligatoire"));
  ok("encadré jumelage : la limite du prototype est nommée (il ne mesure que le vent)",
     jumelage && jumelage.texte.includes("montée des eaux"));

  /* ── lisibilité : mesure / vigilance / alerte en trois cartes, pas en tableau ── */
  ok("mesure/vigilance/alerte : trois cartes distinctes, numérotées 1-2-3",
     await page.evaluate(() => {
       const n = [...document.querySelectorAll(".trois-niveaux .niv")];
       return n.length === 3 &&
              n.map(x => x.querySelector(".niv-rang").textContent.trim()).join("") === "123";
     }));
  ok("mesure/vigilance/alerte : chaque carte porte une couleur de bord distincte",
     await page.evaluate(() => {
       const c = [...document.querySelectorAll(".trois-niveaux .niv")]
         .map(x => getComputedStyle(x).borderLeftColor);
       return new Set(c).size === 3;
     }));
  ok("mesure/vigilance/alerte : la place de la station est marquée sur le niveau 1",
     await page.evaluate(() => {
       const p = document.querySelector(".niv-mesure .niv-ici");
       return !!p && p.textContent.includes("s'arrête ICI");
     }));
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

  /* ── règle n°101 : chaque séance mène explicitement à la suivante ── */
  ok("règle n°101 : 7 boutons « séance suivante » dans la page tout-en-un (8 séances)",
     await page.locator("button.vers-seance").count() === 7);
  ok("règle n°101 : chaque séance sauf la dernière mène à la suivante, dans l'ordre",
     await page.evaluate(() => [1,2,3,4,5,6,7].every(n => {
       const b = document.querySelector(`#s${n} button.vers-seance`);
       return b && b.dataset.vers === "s" + (n + 1) && b.textContent.startsWith("Séance " + (n + 1));
     })) && await page.locator("#s8 button.vers-seance").count() === 0);
  await page.click('.seance-tab[data-panel="s1"]');
  await page.locator('button.vers-seance[data-vers="s2"]').click();
  await page.waitForTimeout(250);
  ok("règle n°101 : le bouton bascule réellement sur la séance suivante",
     await page.locator("#s2.active").count() === 1);
  await page.click('.seance-tab[data-panel="s3"]');
  await page.locator('button.vers-seance[data-vers="s4"]').click();
  await page.waitForTimeout(250);
  ok("règle n°101 : de la première partie de l'activité 3 à sa suite (séance 3 → séance 4)",
     await page.locator("#s4.active").count() === 1 && await page.isVisible("#act3-suite"));

  /* ── séances de 55 min : bandeau et tableau de bord ── */
  ok("bandeau : « 8 séances de 55 min », plus aucune trace des 90 min",
     (await page.textContent(".badge.duree")).includes("8 séances de 55 min") &&
     !(await page.textContent("body")).includes("1 h 30") && !(await page.textContent("body")).includes("90 min"));
  ok("8 onglets, 8 panneaux de séance",
     await page.locator(".seance-tab").count() === 8 && await page.locator(".seance-panel").count() === 8);
  await page.click('.seance-tab[data-panel="s6"]');
  await page.waitForTimeout(150);
  ok("tableau de bord : il suit la séance ouverte (séance 6)",
     (await page.textContent("#tachesBandeau")).includes("Séance 6"), (await page.textContent("#tachesBandeau")).slice(0, 60));

  /* ── une sauvegarde faite avec l'ancien découpage (4 séances) se relit ── */
  const erreursAvantAncienne = erreursJS.length;
  await page.evaluate(() => localStorage.setItem("seq_3eC92-3eC83_station-alerte", JSON.stringify({
    inputs: { hyp1: "Sauvegarde du découpage en quatre séances.", a2_s1: "178", a6_redac: "Protocole d'avant." },
    radios: { conf_c92: "2" },
    valid: { 1: true, 2: true, 3: true, 4: true, 5: true, 6: true, 7: false },
    exp: { lecture: true, niveaux: true, parcours: "tous" } })));
  await page.reload(); await page.waitForTimeout(700);
  ok("ancienne sauvegarde : relue sans erreur JS, réponses rétablies ; activité 6 à revérifier, son protocole n'a pas les six valeurs (5 / 7)",
     erreursJS.length === erreursAvantAncienne &&
     (await page.inputValue("#a2_s1")) === "178" && (await page.inputValue("#a6_redac")) === "Protocole d'avant." &&
     (await page.textContent("#progTxt")).includes("5 / 7") && (await page.textContent("#fb6")).includes("vérifie de nouveau"), (await page.textContent("#progTxt")));
  ok("ancienne sauvegarde : coches réparties sur les 8 séances (activités 1 à 5 → séances 1 à 6 ✔, séances 7 et 8 non)",
     await page.evaluate(() => ["s1","s2","s3","s4","s5","s6","s7","s8"]
       .map(s => document.getElementById("done-" + s).textContent.trim() ? 1 : 0).join("")) === "11111100");
  await page.evaluate(() => localStorage.clear());
  await page.reload(); await page.waitForTimeout(500);

  /* ── règle n°122 : trois parcours, pas trois paragraphes ── */
  ok("règle n°122 : le sélecteur de parcours est dans la barre d'outils (4 boutons)",
     await page.locator(".toolbar .parcours-btn").count() === 4);
  await page.click('.parcours-btn[data-choix="c"]');
  await page.waitForTimeout(200);
  ok("règle n°122 : choisir 🅲 masque les blocs propres au parcours 🅰",
     await page.evaluate(() => document.body.classList.contains("parcours-c") &&
       [...document.querySelectorAll('[data-parcours="a"]')]
         .every(e => getComputedStyle(e).display === "none")));
  ok("règle n°122 : le choix ne retire AUCUNE question",
     await page.evaluate(() => [...document.querySelectorAll("input[id],select[id],textarea[id]")]
       .filter(e => e.closest("[data-parcours]")).length === 0));
  await page.waitForTimeout(700);
  await page.reload(); await page.waitForTimeout(600);
  ok("règle n°122 : le parcours choisi est restauré après rechargement",
     await page.evaluate(() => document.body.classList.contains("parcours-c")));
  await page.click('.parcours-btn[data-choix="tous"]');
  await page.waitForTimeout(200);
  ok("règle n°122 : « Tout afficher » remet tout en place",
     await page.evaluate(() => !document.body.className.includes("parcours-")));

  await page.click("#btnEssentiel");
  ok("mode essentiel : référentiel et corrections masqués",
     await page.evaluate(() => document.body.classList.contains("essentiel") &&
       [...document.querySelectorAll("details.correction")].every(e => e.offsetParent === null) && !document.querySelector(".referentiel-card")));
  await shot(page, "mode_essentiel_on");
  await page.click("#btnEssentiel");
  await page.locator('img.figure').first().click();
  ok("règle n°92 : la loupe ouvre l'image en grand", await page.isVisible(".loupe-fond[data-ouvert]"));
  await shot(page, "loupe_ouverte");
  await page.keyboard.press("Escape");
  ok("loupe : Échap referme", !(await page.isVisible(".loupe-fond[data-ouvert]")));
  ok("séquence : zéro erreur JS sur tout le parcours", erreursJS.length === 0, erreursJS.join(" | "));

  /* ════════ QCM ════════ */
  const QCM = "qcm_3e_C9.2-C8.3_station_alerte_cyclonique.html";
  await page.goto(url(QCM)); await page.waitForTimeout(500);
  await shot(page, "qcm_accueil");
  const nQ = await page.evaluate("QUESTIONS.length");
  ok("QCM : 30 questions, grille complète", nQ === 30 && await page.locator("#grille button").count() === 30);
  const parts = await page.evaluate("[QUESTIONS.filter(q=>q.c==='C9.2').length, QUESTIONS.filter(q=>q.c==='C8.3').length, QUESTIONS.filter(q=>q.img).length]");
  /* 26/11/2026 (n°345) : quatre questions de plus se lisent sur un document du lot (la trace, le courrier, la recette) */
  ok("QCM : répartition 15 C9.2 / 15 C8.3, 8 illustrées", parts[0] === 15 && parts[1] === 15 && parts[2] === 8, parts.join("/"));
  const docsQcm = await page.evaluate("QUESTIONS.filter(q=>q.img && /doc_/.test(q.img.src)).map(q=>[q.img.src,(q.img.alt||'').length])");
  ok("QCM : les documents dessinés pour le téléphone sont ceux du lot, présents et décrits",
     docsQcm.length === 4 && docsQcm.every(([src, n]) => fs.existsSync(path.join(LOT, src)) && n > 80), JSON.stringify(docsQcm));
  let docsAJour = true;
  try { execFileSync("python3", ["documents_qcm.py", "--verifier"], { cwd: LOT, stdio: "pipe" }); } catch (e) { docsAJour = false; }
  ok("QCM : les documents disent ce que calcule le programme de la station (documents_qcm.py --verifier)", docsAJour);
  const repartition = await page.evaluate("[0,1,2,3].map(k=>QUESTIONS.filter(q=>q.r===k).length)");
  ok("QCM : bonnes réponses réparties A/B/C/D", JSON.stringify(repartition) === "[8,7,7,8]", repartition.join("/"));
  ok("QCM : chaque question a 4 réfutations cohérentes (d[r] vide, 3 non vides)",
     await page.evaluate("QUESTIONS.every(q=>q.d.length===4 && q.d[q.r]==='' && q.d.filter(x=>x).length===3)"));

  /* répondre juste à la question 1 */
  const r1 = await page.evaluate("QUESTIONS[0].r");
  await page.locator("#qOptions .option").nth(r1).click();
  await page.click("#btnValider"); await page.waitForTimeout(200);
  const corr = await page.textContent("#corrBloc");
  ok("QCM : réponse correcte comptée + correction complète",
     corr.includes("Correct") && corr.includes("Explication") && corr.includes("Exemple") &&
     corr.includes("Erreur fréquente") && corr.includes("Pourquoi les autres") && corr.includes("À retenir"));
  await shot(page, "qcm_correction_complete");

  /* question illustrée */
  const idxImg = await page.evaluate("QUESTIONS.findIndex(q=>q.img)");
  await page.locator("#grille button").nth(idxImg).click(); await page.waitForTimeout(200);
  ok("QCM : la question illustrée affiche son document", await page.isVisible("#qFigure img"));
  await shot(page, "qcm_question_illustree");

  /* réponse fausse + marquage */
  const r2 = await page.evaluate(`(QUESTIONS[${idxImg}].r+1)%4`);
  await page.locator("#qOptions .option").nth(r2).click();
  await page.click("#btnValider"); await page.waitForTimeout(200);
  ok("QCM : réponse fausse comptée", (await page.textContent("#corrBloc")).includes("Incorrect"));
  await page.click("#btnMarquer");
  ok("QCM : marquage 🔖 à revoir", (await page.textContent("#dMarq")) === "1");
  await shot(page, "qcm_erreur_marquee");

  /* modes */
  await page.click('[data-mode="dix"]');
  ok("QCM : mode 10 questions", await page.locator("#grille button").count() === 10);
  await page.click('[data-mode="cible"]');
  await page.selectOption("#selComp", "C8.3"); await page.waitForTimeout(200);
  ok("QCM : révision ciblée C8.3 = 15 questions", await page.locator("#grille button").count() === 15);
  await page.click('[data-mode="erreurs"]');
  ok("QCM : mode « uniquement mes erreurs » = 1 question", await page.locator("#grille button").count() === 1);
  await shot(page, "qcm_modes");
  await page.click('[data-mode="complet"]');

  /* minuteur */
  ok("QCM : minuteur démarré automatiquement à la 1re validation", !(await page.isDisabled("#tPause")));
  await page.click("#tPause");
  const t1 = await page.textContent("#timerDisp");
  await page.waitForTimeout(700);
  ok("QCM : pause fige le minuteur", (await page.textContent("#timerDisp")) === t1);

  /* persistance QCM */
  await page.reload(); await page.waitForTimeout(500);
  ok("QCM : sauvegarde/reprise après rechargement (réponses + marquage)",
     (await page.textContent("#dRep")) === "2" && (await page.textContent("#dMarq")) === "1");

  /* scénario de notes n°1 : tout juste (30/30 → 20,0) */
  await page.evaluate(() => { localStorage.clear(); }); await page.reload(); await page.waitForTimeout(400);
  await page.evaluate(async () => {
    for (let i = 0; i < QUESTIONS.length; i++) {
      document.querySelectorAll("#grille button")[0]; /* garde le DOM vivant */
      etat.courante = i; rendreTout();
      document.querySelectorAll("#qOptions .option")[QUESTIONS[i].r].click();
      document.getElementById("btnValider").click();
    }
  });
  await page.click("#btnTerminer"); await page.waitForTimeout(300);
  ok("scénario 1 (30 justes) : 20,0 /20 · 100 %", (await page.textContent("#rNote")).includes("20,0") && (await page.textContent("#rPct")).includes("100"));
  ok("scénario 1 : bilan par compétence = 2 lignes maîtrisées",
     await page.evaluate(() => [...document.querySelectorAll("#tblBilan tbody tr")].length === 2 &&
       [...document.querySelectorAll("#tblBilan .maitrise-ok")].length === 2));
  await shot(page, "qcm_scenario_tout_juste");

  /* scénario 2 : 15 justes + 15 fausses → 10,0 /20 */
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
  ok("scénario 2 (15 justes / 15 fausses) : 10,0 /20 · 50 %", (await page.textContent("#rNote")).includes("10,0") && (await page.textContent("#rPct")).includes("50"));
  await shot(page, "qcm_scenario_mixte");

  /* scénario 3 : 6 justes + 6 fausses + 18 non répondues → 4,0 /20 */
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
  await shot(page, "qcm_scenario_non_repondues");
  ok("QCM : zéro erreur JS sur tout le parcours", erreursJS.length === 0, erreursJS.join(" | "));

  /* ════════ LE DÉCOUPAGE EN QUATRE PAGES (règle d'or n°116) ════════
     Trois exigences, et pas une de moins :
       1. aucune question perdue — l'union des 4 pages = la page tout-en-un ;
       2. les réponses sont PARTAGÉES : répondre page 1 puis aller page 4
          ne doit rien effacer (le piège de collect() qui écrase) ;
       3. chaque page mène à la suivante, et toutes ramènent au tout-en-un. */
  const P4 = ["sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html",
              "sequence_3e_C9.2-C8.3_station_2_programmer.html",
              "sequence_3e_C9.2-C8.3_station_3_interaction.html",
              "sequence_3e_C9.2-C8.3_station_4_recette.html"];

  /* champs interactifs de la page tout-en-un, référence de comparaison */
  const champs = f => page.evaluate(() =>
    [...document.querySelectorAll("input[id], select[id], textarea[id]")]
      .map(e => e.id).filter(id => !id.startsWith("sim") && !id.startsWith("id_")).sort());
  await page.goto(url(SEQ)); await page.waitForTimeout(500);
  const refChamps = await champs();

  const union = new Set();
  for (const f of P4) {
    await page.goto(url(f)); await page.waitForTimeout(450);
    (await champs()).forEach(id => union.add(id));
  }
  const perdus = refChamps.filter(id => !union.has(id));
  for (let i = 0; i < P4.length; i++) {
    await page.goto(url(P4[i])); await page.waitForTimeout(300);
    ok(`page ${i + 1} : pas de bouton d'onglet orphelin hérité du tout-en-un`,
       await page.locator("button.vers-seance").count() === 0);
  }

  /* Règle d'or n°136 — un sélecteur ne vaut que par ce qu'il sélectionne.
     Les pages 3 et 4 ne portent aucun bloc data-parcours : le sélecteur y
     changeait la classe du body et n'y masquait rien. Le test compare donc,
     page par page, la présence des boutons au nombre de blocs à filtrer. */
  for (let i = 0; i < P4.length; i++) {
    await page.goto(url(P4[i])); await page.waitForTimeout(300);
    const boutons = await page.locator(".parcours-btn").count();
    const cibles = await page.locator("[data-parcours]").count();
    ok(`page ${i + 1} : le sélecteur de parcours n'est présent QUE s'il a des blocs à masquer`,
       (boutons > 0) === (cibles > 0), `${boutons} boutons pour ${cibles} blocs`);
    if (boutons === 0) {
      const note = await page.locator("#parcoursRappel").textContent();
      ok(`page ${i + 1} : et l'élève est renvoyé à l'endroit où le choix se fait`,
         /page 1/i.test(note || ""), (note || "").trim().slice(0, 70));
    }
  }
  await page.goto(url(SEQ)); await page.waitForTimeout(300);
  ok("4 pages : AUCUNE question perdue par rapport au tout-en-un",
     perdus.length === 0, perdus.join(", ") || (refChamps.length + " champs couverts"));
  ok("4 pages : zéro erreur JS au chargement des quatre", erreursJS.length === 0, erreursJS.join(" | "));

  /* le billet de sortie (n°330, 26/11/2026) : à la dernière séance de la page tout-en-un, juste avant le Bonus, et sur
     la page 4 seulement (séances 7 et 8) ; deux réponses écrites, deux versions étayées, deux critères, aucun bouton. */
  const billet = () => page.evaluate(() => {
    const b = document.getElementById("billetSortie"); if (!b) return null;
    const c = b.querySelector("details.correction"), n = b.nextElementSibling, pan = b.closest(".seance-panel");
    return { zones: b.querySelectorAll("textarea[data-save]").length, etayees: b.querySelectorAll("details.etayage").length,
             criteres: c ? (c.textContent.match(/Critère/g) || []).length : 0, contre: c ? (c.textContent.match(/✘/g) || []).length : 0,
             avantBonus: !!(n && /Bonus/.test(n.textContent.slice(0, 300))), panneau: pan ? pan.id : "",
             boutons: b.querySelectorAll("button").length };
  });
  await page.goto(url(SEQ)); await page.waitForTimeout(300);
  const bs = await billet();
  ok("billet de sortie (n°330) : deux réponses écrites, deux versions étayées, deux critères, des contre-exemples, séance 8, avant le Bonus, aucun bouton",
     !!bs && bs.zones === 2 && bs.etayees === 2 && bs.criteres === 2 && bs.contre >= 2 && bs.avantBonus && bs.panneau === "s8" && bs.boutons === 0,
     JSON.stringify(bs));
  const surPages = [];
  for (const f of P4) { await page.goto(url(f)); await page.waitForTimeout(250); surPages.push(!!(await billet())); }
  ok("billet de sortie : sur la page 4 seulement, celle des séances 7 et 8", JSON.stringify(surPages) === "[false,false,false,true]",
     JSON.stringify(surPages));
  await page.goto(url(P4[3])); await page.waitForTimeout(300);
  await page.fill("#bs_3e_C9_2_1", "Répéter : lire ; si ≥ 32 alors rapide ; sinon si ≥ 28 alors lent ; sinon arrêt");
  await page.waitForTimeout(900);   /* sauvegarde différée */
  await page.goto(url(SEQ)); await page.waitForTimeout(400);
  ok("billet de sortie : la réponse écrite sur la page 4 se retrouve dans la page tout-en-un",
     /≥ 32 alors rapide/.test(await page.inputValue("#bs_3e_C9_2_1")), await page.inputValue("#bs_3e_C9_2_1"));

  /* liens : chaque page renvoie au tout-en-un et porte les 4 onglets-liens */
  for (let i = 0; i < P4.length; i++) {
    await page.goto(url(P4[i])); await page.waitForTimeout(300);
    const liens = await page.evaluate(() => [...document.querySelectorAll("a[href]")].map(a => a.getAttribute("href")));
    ok(`page ${i + 1} : ramène au tout-en-un`,
       liens.includes("sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html"));
    ok(`page ${i + 1} : porte les 4 onglets-liens`,
       await page.locator("nav.seance-tabs a.seance-tab").count() === 4);
    /* une page par grande étape : elle annonce SES deux séances de 55 min,
       chacune ancrée sous son en-tête, la première menant à la seconde */
    const [a, b] = [2 * i + 1, 2 * i + 2];
    const info = await page.evaluate(([a, b]) => ({
      sous: document.querySelector(".subtitle").textContent,
      ancres: [...document.querySelectorAll(".seance-bloc")].map(d => d.id),
      /* l'échauffement Vittascience précède le titre de la séance 3, comme dans le tout-en-un */
      titres: [...document.querySelectorAll(".seance-bloc")].map(d => [...d.querySelectorAll("h2")].map(h => h.textContent).join(" | ")),
      lien: !!document.querySelector(`#seance-${a} a.lien-seance[href="#seance-${b}"]`),
      coche: !!document.getElementById("done-p1"),
    }), [a, b]);
    ok(`page ${i + 1} : annonce les séances ${a} et ${b} (2 séances de 55 min) et les ancre sous leur en-tête`,
       info.sous.includes(`séances ${a} et ${b} (2 séances de 55 min)`) &&
       JSON.stringify(info.ancres) === JSON.stringify([`seance-${a}`, `seance-${b}`]) &&
       info.titres.every((t, k) => t.includes(`Séance ${[a, b][k]} —`)), JSON.stringify(info));
    ok(`page ${i + 1} : la séance ${a} mène à la séance ${b} par un lien interne (règle n°101)`, info.lien && info.coche);
  }
  /* le lien interne amène bien l'en-tête de la séance suivante à l'écran */
  await page.goto(url(P4[1])); await page.waitForTimeout(400);
  await page.click('a.lien-seance[href="#seance-4"]'); await page.waitForTimeout(400);
  ok("page 2 : le lien « Séance 4 » amène l'en-tête de la séance 4 en haut de l'écran",
     await page.evaluate(() => { const r = document.getElementById("seance-4").getBoundingClientRect().top; return r >= 0 && r < 200; }));

  /* persistance croisée : on répond page 1, on va page 4, on revient */
  await page.goto(url(P4[0])); await page.waitForTimeout(450);
  await page.evaluate(() => localStorage.clear());
  await page.reload(); await page.waitForTimeout(450);
  await page.fill("#hyp1", "Hypothèse écrite sur la PAGE 1, elle doit survivre au passage par la page 4.");
  await page.selectOption("#a1_e1", { index: 2 });
  await page.waitForTimeout(900);   /* sauvegarde différée */

  await page.goto(url(P4[3])); await page.waitForTimeout(500);
  await page.fill("#a6_redac", "Protocole écrit sur la PAGE 4 : 4 nominaux, 6 frontières (62, 63, 117, 118, 177, 178), chrono, 2 essais d'interaction.");
  await page.waitForTimeout(900);
  ok("4 pages : le rappel d'hypothèse de la page 1 remonte jusqu'à la page 4",
     (await page.textContent("#rappelHyp")).includes("PAGE 1"), (await page.textContent("#rappelHyp")).slice(0, 60));

  await page.goto(url(P4[0])); await page.waitForTimeout(500);
  ok("4 pages : la réponse de la page 1 a SURVÉCU au passage par la page 4",
     (await page.inputValue("#hyp1")).includes("PAGE 1") && (await page.inputValue("#a1_e1")) !== "");

  await page.goto(url(SEQ)); await page.waitForTimeout(500);
  ok("4 pages : le tout-en-un relit les réponses des DEUX pages",
     (await page.inputValue("#hyp1")).includes("PAGE 1") &&
     (await page.inputValue("#a6_redac")).includes("PAGE 4"));
  ok("tout-en-un : le chemin vers les 4 pages est proposé",
     await page.locator("#vers-quatre-pages a").count() === 4);
  await shot(page, "quatre_pages_persistance_croisee");
  await page.evaluate(() => localStorage.clear());

  /* ════════ Garde-fou : les seuils et broches d'avant ne reviennent pas ════════
     La séquence a connu deux seuils (100 / 150 km/h, trois niveaux, buzzer au
     niveau 2) et une « maquette » câblée A0 / D2 vert. Le programme de référence
     n'a plus qu'un montage (A1, D2 bouton, D3 orange, D4 rouge, D5 buzzer, D6 vert,
     D7 jaune, LCD I2C) et trois seuils (63 / 118 / 178, buzzer au niveau 3).
     Seules exceptions permises : la capture ArduBlock datée, qui montre « 100 et
     150 » et le dit — ses formulations ne tombent sous aucun motif ci-dessous. */
  const ANCIENS = [/\b100\s*\/\s*150\b/, /sous 100\b/, /au-dessus de 150/, /150 se teste avant 100/,
                   /* « (niveau = 2) » : le buzzer de l'ancienne version ; la trace de l'activité 5
                      « vent(km/h)=131  niveau=2 » est juste (131 km/h = ouragan = niveau 2) */
                   /seuils? (?:de )?100\b/, /\(niveau\s*=\s*2[),]/, /niveau vaut 2\b/, /passer à 2\b/,
                   /revient à 2\b/, /égale 2\b/, /\bA0\b/, /vert\s+D2\b/];
  for (const f of [SEQ, ...P4]) {
    await page.goto(url(f)); await page.waitForTimeout(300);
    const texte = await page.evaluate(() => {
      const c = document.body.cloneNode(true);
      c.querySelectorAll("script,style").forEach(e => e.remove());
      return c.textContent + " " + [...document.querySelectorAll("[alt]")].map(e => e.getAttribute("alt")).join(" ");
    });
    const trouves = ANCIENS.filter(r => r.test(texte)).map(String);
    ok(`garde-fou « anciens seuils » : ${f.replace("sequence_3e_C9.2-C8.3_", "")}`, trouves.length === 0, trouves.join(" · "));
  }
  /* 11/12/2026 : la planche dessinée du palier 4 est remplacée par une capture réelle de Vittascience (règle n°308) ;
     c'est son texte alternatif, dans la page, qui dit à quel niveau le buzzer sonne */
  const capture4 = "Images/vittascience/bloc_vitta_palier4_acquitter.png";
  const pageComplete = fs.readFileSync(path.join(LOT, "sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html"), "utf8");
  ok("garde-fou « anciens seuils » : la capture du palier 4 existe, et son texte alternatif fait sonner le buzzer au niveau 3",
     fs.existsSync(path.join(LOT, capture4)) && pageComplete.includes(capture4) &&
     pageComplete.includes("niveauAlerte = 3 (ouragan majeur) et non alarmeAcquittee"));
  ok("règle n°308 : plus aucune planche de blocs dessinée dans le lot (blocs_palier*.svg)",
     !fs.readdirSync(path.join(LOT, "Images")).some(f => /^blocs_palier/.test(f)) && !/blocs_palier\d/.test(pageComplete));
  /* le schéma de câblage : l'élève câble d'après lui — les huit branchements du
     programme de référence, et plus la DEL unique « rouge » sur D3 */
  const montage = fs.readFileSync(path.join(LOT, "Images/montage_station_grove.svg"), "utf8");
  const etiquettes = ["A1", "D2", "I2C", "D5", "D6", "D7", "D3", "D4"].filter(b => !montage.includes(`>${b}</text>`));
  ok("schéma de câblage : les huit branchements du programme (A1, D2, I2C, D5, D6, D7, D3, D4), title et desc",
     etiquettes.length === 0 && /<title id="t-montage">/.test(montage) && /<desc id="d-montage">[^<]{300,}/.test(montage),
     etiquettes.join(", "));
  ok("schéma de câblage : plus de DEL unique « rouge », ni « vigilance », ni « alerte rouge », ni secteur",
     !/DEL rouge|vigilance|alerte rouge/i.test(montage) && montage.includes("jamais de secteur 230 V"));
  /* le QCM : ses questions ne citent plus les anciens seuils, broches ni la DEL unique */
  const qcmTexte = fs.readFileSync(path.join(LOT, QCM), "utf8");
  const blocQ = qcmTexte.slice(qcmTexte.indexOf("const QUESTIONS"), qcmTexte.indexOf("\n];", qcmTexte.indexOf("const QUESTIONS")));
  const qcmAnciens = [...ANCIENS, /DEL sur D3/, /DEL rouge sur D3/, /DEL est commandée par D3/, /Vigilance → alerte/]
    .filter(r => r.test(blocQ)).map(String);
  ok("garde-fou « anciens seuils » : les 30 questions du QCM", qcmAnciens.length === 0, qcmAnciens.join(" · "));

  /* ════════ Synthèses + mobile ════════ */
  for (const f of ["Synthèses/synthese_eleve_3e_C9.2-C8.3.html", "Synthèses/synthese_professeur_3e_C9.2-C8.3.html"]) {
    await page.goto(url(f)); await page.waitForTimeout(300);
    ok("synthèse « " + path.basename(f) + " » : chargement sans erreur JS", erreursJS.length === 0);
  }
  await shot(page, "synthese_eleve");
  const mob = await ctx.browser().newContext({ viewport: { width: 390, height: 844 } });
  const pm = _groupesRadio(await mob.newPage());
  const errMob = []; pm.on("pageerror", e => errMob.push(String(e)));
  await pm.goto(url(SEQ)); await pm.waitForTimeout(600);
  const debordement = await pm.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  ok("mobile 390 px : pas de défilement horizontal, zéro erreur JS", debordement <= 1 && errMob.length === 0, "débord=" + debordement);
  await pm.screenshot({ path: path.join(CAP, String(++nCap).padStart(2, "0") + "_mobile_390px.png") });
  /* chaque séance atteinte à 390 px, par son onglet puis par le bouton de la séance précédente */
  const atteintes = [];
  for (let n = 1; n <= 8; n++) {
    await pm.click(`.seance-tab[data-panel="s${n}"]`); await pm.waitForTimeout(120);
    atteintes.push(await pm.evaluate(n => document.getElementById("s" + n).classList.contains("active") &&
      document.documentElement.scrollWidth - document.documentElement.clientWidth <= 1, n));
  }
  ok("mobile 390 px : les 8 séances s'ouvrent par leur onglet, sans débord", atteintes.every(Boolean), atteintes.join(","));
  const passages = [];
  await pm.click('.seance-tab[data-panel="s1"]');
  for (let n = 1; n < 8; n++) {
    await pm.locator(`#s${n} button.vers-seance`).click(); await pm.waitForTimeout(150);
    passages.push(await pm.locator(`#s${n + 1}.active`).count() === 1);
  }
  ok("mobile 390 px : de la séance 1 à la séance 8 par les boutons « séance suivante »", passages.every(Boolean), passages.join(","));
  await mob.close();

  await navigateur.close();

  /* ── bilan ── */
  const reussis = resultats.filter(r => r.ok).length;
  console.log(`\n══ ${reussis} / ${resultats.length} tests réussis · ${nCap} captures dans ${CAP} ══`);
  fs.writeFileSync(path.join(CAP, "resultats.json"), JSON.stringify(resultats, null, 2));
};
run().catch(e => { console.error("ÉCHEC de la suite :", e); process.exit(2); });
