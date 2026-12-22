/* tests_tp_algorigrammes_4e_C6.2.mjs — banc du « TP — Algorigrammes de domotique », rejouable.
 *
 * POURQUOI CE FICHIER
 * -------------------
 * Les PR #832 et #833 (20/11/2026) annonçaient un banc Playwright de 28 puis 29 points pour ce TP ; il n'a jamais
 * été commité (règles d'or n°259 et n°266 : un rapport qui cite un script absent ne prouve rien). Ce banc reprend
 * leurs points et ajoute ceux de la suite de l'audit en 12 axes (21/11/2026) : corrections expliquées, aides à deux
 * niveaux, simulation qui joue les sorties de l'élève, bilan qui montre ses constructions, date du poste, aucun bloc
 * dessiné (n°308), listings en couleurs (n°13), réponses gardées au rechargement (n°15), lien depuis la séquence.
 *
 * Usage, depuis ce dossier :  node tests_tp_algorigrammes_4e_C6.2.mjs
 * Sortie 0 si tout passe, 1 si un point échoue, 2 si le banc n'a rien pu vérifier (n°299).
 */
import path from 'node:path';
import fs from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';

let chromium;
try { ({ chromium } = await import('playwright')); }
catch (e) { console.error('⛔ Playwright introuvable : banc non exécuté (sortie 2).'); process.exit(2); }

const ICI = path.dirname(fileURLToPath(import.meta.url));
const TP = path.join(ICI, 'tp_algorigrammes_domotique.html');
const SEQ = path.join(ICI, 'sequence-jardin-connecte-arrosage-automatique.html');
const URL = pathToFileURL(TP).href;

const T = []; const ok = (n, c, d = '') => T.push({ n, ok: !!c, d: c ? '' : d });
let b;
try { b = await chromium.launch(process.env.CHROMIUM_PATH ? {executablePath:process.env.CHROMIUM_PATH} : {}); }
catch (e) { console.error('⛔ Chromium ne démarre pas : banc non exécuté (sortie 2). ' + e.message); process.exit(2); }

const essais = (p, item) => p.evaluate(i => state.tries[i] || 0, item);
const statut = (p, item) => p.evaluate(i => state.st[i] || 0, item);
const corrOuverte = (p, item) => p.evaluate(i => [...document.querySelectorAll(`[data-corr="${i}"]`)].every(x => !x.hidden), item);
const vider = async p => { await p.evaluate(() => Object.keys(localStorage).forEach(k => localStorage.removeItem(k))); await p.reload(); await p.waitForTimeout(150); };

/* ════════════════ ORDINATEUR, réseau coupé, horloge de Martinique à 22 h 30 ════════════════ */
{
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, timezoneId: 'America/Martinique' });
  const reseau = []; const err = [];
  await ctx.route('**/*', r => { const u = r.request().url(); if (/^https?:/i.test(u)) { reseau.push(u); return r.abort(); } return r.continue(); });
  const p = await ctx.newPage();
  p.on('pageerror', e => err.push(String(e)));
  // 21/11/2026 à 22 h 30 en Martinique = 22/11 à 2 h 30 en temps universel : l'ancienne date UTC donnait le lendemain.
  await p.clock.install({ time: new Date('2026-11-22T02:30:00Z') });
  await p.goto(URL); await p.waitForTimeout(200);
  await vider(p);

  ok('date du jour : celle du poste (21/11 à 22 h 30 en Martinique), pas la date UTC du lendemain',
     await p.inputValue('#studentDate') === '2026-11-21', await p.inputValue('#studentDate'));
  ok('au départ, toutes les corrections sont fermées', await p.evaluate(() => [...document.querySelectorAll('[data-corr]')].every(x => x.hidden)));
  // l'essai prédit des deux stores (Bonus, 05/12/2026) a ses propres aides, sous sa question écrite : comptées à part
  ok('aides : deux niveaux pour les 5 exercices construits, un indice pour chacune des 2 questions, un exemple pour le mini-projet, toutes repliées',
     await p.evaluate(() => { const a = [...document.querySelectorAll('details.aide')].filter(d => !d.closest('.ep-question-ecrite')); return a.length === 13 && !!document.getElementById('projectHelp').closest('details.aide') && a.every(d => !d.open)
       && a.filter(d => /niveau 1/.test(d.querySelector('summary').textContent)).length === 5 && a.filter(d => /niveau 2/.test(d.querySelector('summary').textContent)).length === 5; }));
  ok('notes d\'auteur retirées (« Précision pédagogique », « Phrase élève », « Pour un débutant »)',
     await p.evaluate(() => !/Précision pédagogique|Phrase élève|Pour un débutant/.test(document.body.innerText)));

  // Norme ISO 5807 (règle d'or n°393, 22/12/2026) : les formes à compléter et celles que le script dessine
  const iso = await p.evaluate(() => {
    const type = e => e.tagName === 'rect' ? 'rect' : e.tagName === 'ellipse' ? 'ovale' : (() => { const q = [...e.points].slice(0, 4), ys = q.map(a => a.y).sort((a, b) => a - b);
      if (Math.abs(ys[0] - ys[1]) > 1) return 'losange'; const g = h => Math.min(...q.filter(a => Math.abs(a.y - h) < 1).map(a => a.x)); return Math.abs(g(ys[0]) - g(ys[3])) < 1 ? 'rect' : 'para'; })();
    const cases = [...document.querySelectorAll('.ag-atelier')].flatMap(a => { const c = JSON.parse(a.querySelector('script[type="application/json"]').textContent);
      return Object.entries(c.noeuds).filter(([, n]) => n.forme !== 'oval' && n.forme !== 'diamond').map(([id, n]) => { const t = (c.etiquettes[n.texte] || [n.texte])[0];
        return [t, type(a.querySelector('[data-noeud="' + id + '"] polygon')), n.forme]; }); });
    const boite = document.createElement('div'); document.body.append(boite); const dessins = [];
    for (const h of [svgLinear(), svgCondition(), svgSequenceTests(), svgCompactET(), svgArrosage(), blocCorrection(), document.querySelector('#bonusCorrection svg').outerHTML]) { boite.innerHTML = h;
      const f = [...boite.querySelectorAll('svg > polygon, svg > rect')];
      f.forEach(e => dessins.push([e.nextElementSibling.textContent, type(e)])); }
    boite.remove(); return cases.map(([t, f, j]) => [t, f, j === (f === 'para' ? 'parallelogram' : 'box')]).concat(dessins.map(x => [...x, true])); });
  const attendu = t => /\?\s*$/.test(t) ? 'losange' : /^Attendre/.test(t) ? 'rect' : 'para';
  ok('norme ISO 5807 : entrées et sorties en parallélogramme, attente en rectangle, questions en losange (ateliers et corrections)',
     iso.length > 25 && iso.every(([t, f, j]) => f === attendu(t) && j), JSON.stringify(iso.filter(([t, f, j]) => f !== attendu(t) || !j)));

  // Phase 0
  await p.click('button[onclick="checkPhase0()"]');
  ok('phase 0 : « Vérifier » sans choix ne compte pas d\'essai', await essais(p, 'p0') === 0);
  for (const [n, v] of [['mEllipse', 'interne'], ['mRectangle', 'interne'], ['mLosange', 'condition'], ['mPara', 'es']]) await p.check(`input[name=${n}][value=${v}]`);
  await p.click('button[onclick="checkPhase0()"]');
  const ferme1 = !(await corrOuverte(p, 'p0'));
  await p.click('button[onclick="checkPhase0()"]');
  ok('phase 0 : la correction reste fermée après la 1re erreur et s\'ouvre après la 2e', ferme1 && await corrOuverte(p, 'p0'));
  await p.click('[data-corr=p0]');
  await p.check('input[name=mEllipse][value=debut]'); await p.click('button[onclick="checkPhase0()"]');
  ok('phase 0 : réussie après lecture de la correction = statut 1, aucun point', await statut(p, 'p0') === 1 && await p.evaluate(() => state.score === 0));

  // Construire au clavier et lire exactement le chemin de chaque montage.
  async function choisir(code, id, label){ // Sélectionner une étiquette dans la forme.
    const a=p.locator('[data-ag="'+code+'"]'); // Limiter la manipulation à la phase courante.
    await a.locator('[data-place="'+id+'"]').focus();await p.keyboard.press('Enter'); // Ouvrir la palette au clavier.
    await a.locator('.ag-palette').getByRole('button',{name:label,exact:true}).click(); // Poser l'étiquette.
  } // Fin du choix.
  async function jouer(code){ // Parcourir les vraies flèches jusqu'au bilan du cas.
    const a=p.locator('[data-ag="'+code+'"]');await a.locator('.ag-prevision').fill('Prévision pour cet essai'); // Écrire avant de tester.
    for(let i=0;i<30 && !await a.locator('.ag-bilan').textContent();i++)await a.locator('.ag-pas').click(); // Respecter la lecture par étapes.
    await a.locator('.ag-verifier').click(); // Déclencher le barème historique.
  } // Fin de l'essai.
  await p.click('#btnP1');await p.locator('[data-ag=couloir] .ag-verifier').click(); // Une page vide ne vaut aucun point.
  ok('phase 1 : vide refusé sans essai',await essais(p,'p1')===0);
  for(const [id,v] of [['a','Allumer la lampe'],['b','Attendre 10 s'],['c','Éteindre la lampe']])await choisir('couloir',id,v); // Construire la minuterie.
  await jouer('couloir');ok('phase 1 : séquence validée à 2,5 points',await statut(p,'p1')===2 && await p.evaluate(()=>state.score===2.5));
  await p.click('#btnP2');for(const [id,v] of [['t0','Au plus 50 lux ?'],['oui','Allumer la lampe'],['non','Éteindre la lampe']])await choisir('lumiere',id,v); // Faire une erreur de seuil.
  await p.locator('[data-ag=lumiere] .ag-cas input').nth(1).check();await jouer('lumiere'); // Exécuter le cas à la borne.
  ok('phase 2 : à 50 lux, le mauvais montage allume réellement et compte un essai',await essais(p,'p2')===1 && await p.locator('[data-ag=lumiere] .ag-lampe').innerText()==='Lampe allumée');
  await choisir('lumiere','t0','Moins de 50 lux ?');await jouer('lumiere'); // Réparer uniquement le test fautif.
  ok('phase 2 : réparation à 50 lux, lampe éteinte et points obtenus',await statut(p,'p2')===2 && await p.locator('[data-ag=lumiere] .ag-lampe').innerText()==='Lampe éteinte');
  await p.click('#btnP3');for(const [id,v] of [['t0','Moins de 50 lux ?'],['t1','Présence détectée ?'],['oui','Allumer la lampe'],['non','Éteindre la lampe']])await choisir('presence',id,v); // Construire la double décision.
  await jouer('presence');ok('phase 3 : six cas de nuit et présence validés',await statut(p,'p3')===2);
  // Débogage : listing en couleurs
  ok('débogage : l\'algorithme est en couleurs façon IDE (n°13)', await p.evaluate(() => !!document.querySelector('#phase3 pre.programme .py-kw')));
  await p.check('.bug[value=ou]'); await p.check('.bug[value=sinon]');
  await p.click('button[onclick="checkBugs()"]'); await p.click('button[onclick="checkBugs()"]');

  // Phase 4
  await p.click('#btnP4');
  await p.check('input[name=q0][value="0"]'); await p.click('button[onclick^="checkQcm(0"]');
  ok('question 1 : un seul essai, puis la correction s\'ouvre', await corrOuverte(p, 'q0'));
  await p.check('input[name=q1][value="2"]'); await p.click('button[onclick^="checkQcm(1"]');
  await p.fill('#projectCondition', 'aaaaa'); await p.fill('#projectYes', 'bbbbb'); await p.fill('#projectNo', 'ccccc');
  await p.click('button[onclick="checkProject()"]');
  const refus = await statut(p, 'p4') === 0;
  await p.selectOption('#projectType', 'arrosage');
  await p.fill('#projectCondition', 'humidité du sol < 30 % ET pluie = non ?');
  await p.fill('#projectYes', 'ouvrir l\'électrovanne du potager pendant 30 secondes'); await p.fill('#projectNo', 'laisser l\'électrovanne fermée');
  await p.click('button[onclick="checkProject()"]');
  const proj = await p.evaluate(() => { const s = document.querySelector('#projectAlgo svg'); return { st: state.st.p4, multi: [...s.querySelectorAll('text')].some(t => t.querySelectorAll('tspan').length > 1), dbl: /\?\s*\?/.test(s.textContent) }; });
  ok('mini-projet : « aaaaa » refusé ; une vraie condition validée ; libellé long coupé sur plusieurs lignes ; pas de « ? ? »',
     refus && proj.st === 2 && proj.multi && !proj.dbl, JSON.stringify(proj));

  // Corrections : toutes ouvertes, toutes expliquées, marqueurs uniques, aucun bloc dessiné
  const types = ['bases', 'lineaire', 'condition', 'sequence2tests', 'complexe', 'bug', 'bloc', 'arrosage'];
  const corr = await p.evaluate(ts => ts.map(ty => { showCorrection('corr0', ty); const z = document.getElementById('corr0');
    return { ty, pq: !!z.querySelector('.pourquoi'), pg: !!z.querySelector('.piege'), coul: /couleurs ne sont ici/.test(z.textContent) }; }), types);
  ok('les 8 corrections disent pourquoi et le piège fréquent ; plus aucune ne répète la phrase sur les couleurs',
     corr.every(c => c.pq && c.pg && !c.coul), JSON.stringify(corr.filter(c => !c.pq || !c.pg || c.coul)));
  await p.evaluate(() => { showCorrection('corr1', 'condition'); showCorrection('corr2', 'condition'); showCorrection('corr3', 'sequence2tests'); showCorrection('corr3b', 'complexe'); showCorrection('qcorr0', 'bloc'); showCorrection('qcorr1', 'arrosage'); });
  const marq = await p.evaluate(() => { const ids = [...document.querySelectorAll('marker')].map(m => m.id); const refs = [...document.querySelectorAll('[marker-end]')].map(e => e.getAttribute('marker-end').slice(5, -1));
    return { uniques: new Set(ids).size === ids.length, n: ids.length, orphelins: refs.filter(r => !ids.includes(r)).length }; });
  ok('pointes de flèches : un identifiant par schéma, aucune référence orpheline', marq.uniques && marq.orphelins === 0 && marq.n >= 6, JSON.stringify(marq));
  ok('correction de la phase 3 : deux losanges', await p.evaluate(() => document.querySelectorAll('#corr3 svg polygon[fill="#fb923c"]').length === 2));
  ok('question 1 : aucun bloc dessiné (n°308) ; la décision est montrée en Python coloré',
     await p.evaluate(() => !/si\s*<condition>/.test([...document.querySelectorAll('svg')].map(s => s.textContent).join(' ')) && typeof svgScratch === 'undefined'
       && !!document.querySelector('#qcorr0 pre[data-code-colore=python] .py-kw')));

  // Bilan
  await p.click('#btnP5');
  await p.fill('#studentName', 'Sarah Pierre'); await p.fill('#studentClass', '4e A');
  await p.click('button[onclick="finalReport()"]');
  const bil = await p.evaluate(() => ({ t: document.getElementById('report').innerText, code: document.getElementById('validationCode').textContent.replace('Code de validation : ', '') }));
  ok('bilan : date au format français et trace des constructions (ordre de la phase 1, sorties, mini-projet, essais ratés)',
     /Date : 21\/11\/2026/.test(bil.t) && /Mes constructions et mes réponses/.test(bil.t) && /A · Allumer la lampe \/ B · Attendre 10 s \/ C · Éteindre la lampe/.test(bil.t)
       && /ouvrir l'électrovanne/.test(bil.t) && /essais ratés/.test(bil.t), bil.t.slice(0, 300));
  await p.click('.verif-code summary');
  await p.fill('#vNom', 'Sarah Pierre'); await p.fill('#vClasse', '4e A'); await p.fill('#vDate', '2026-11-21'); await p.fill('#vCode', bil.code);
  await p.click('button[onclick="verifierCode()"]');
  const vrai = /Code cohérent/.test(await p.innerText('#vRes'));
  await p.fill('#vCode', bil.code.replace(/^[\d,]+/, '20')); await p.click('button[onclick="verifierCode()"]');
  const retouche = /ne correspond pas/.test(await p.innerText('#vRes'));
  ok('code de validation : le vrai est reconnu, une note retouchée est refusée', vrai && retouche, bil.code);

  // Rechargement : tout ce que l'élève a écrit ou coché revient
  await p.reload(); await p.waitForTimeout(200);
  const garde = await p.evaluate(() => ({ nom: document.getElementById('studentName').value, classe: document.getElementById('studentClass').value,
    p0: (document.querySelector('input[name=mEllipse]:checked') || {}).value, bug: [...document.querySelectorAll('.bug:checked')].map(c => c.value).sort().join(','),
    q0: (document.querySelector('input[name=q0]:checked') || {}).value, type: document.getElementById('projectType').value, c: document.getElementById('projectCondition').value,
    z1: document.querySelectorAll('[data-ag=couloir] .ag-rempli').length, gris: document.querySelector('[data-ag=couloir]').agTrace().includes('Attendre 10 s') }));
  ok('rechargement : nom, classe, phase 0, débogage, question 1, mini-projet et constructions sont gardés (n°15)',
     garde.nom === 'Sarah Pierre' && garde.classe === '4e A' && garde.p0 === 'debut' && garde.bug === 'ou,sinon' && garde.q0 === '0'
       && garde.type === 'arrosage' && /pluie/.test(garde.c) && garde.z1 === 3 && garde.gris, JSON.stringify(garde));

  // Effacement complet (n°322)
  await p.click('#btnP5'); await p.click('#btnReset'); await p.click('#btnReset'); await p.waitForTimeout(300);
  // Au rechargement qui suit l'effacement, la page repose un état vierge (phase 0, rien de réussi) : c'est la seule clé
  // qui doit rester, sans nom, sans essai, sans construction.
  const apres = await p.evaluate(() => { const k = Object.keys(localStorage).filter(x => x.startsWith('algoDomotiqueV12')); const s = JSON.parse(localStorage.getItem('algoDomotiqueV12State') || '{}');
    return { k: k.join(','), vierge: !Object.keys(s.st || {}).length && !Object.keys(s.tries || {}).length && !(s.ident || {}).nom && !Object.keys(s.br || {}).length, nom: document.getElementById('studentName').value }; });
  ok('« Effacer toute ma progression » : il ne reste qu\'un état vierge, sans nom, sans essai, sans construction',
     apres.k === 'algoDomotiqueV12State' && apres.vierge && apres.nom === '', JSON.stringify(apres));
  ok('ordinateur : aucune requête réseau, zéro erreur JavaScript', reseau.length === 0 && err.length === 0, reseau.concat(err).slice(0, 3).join(' | '));
  await ctx.close();
}

/* ════════════════ TÉLÉPHONE 390 px ════════════════ */
{
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const p = await ctx.newPage(); const err = []; p.on('pageerror', e => err.push(String(e)));
  await p.goto(URL); await p.waitForTimeout(200);
  const deb = [];
  for (let i = 0; i <= 5; i++) { await p.click(`#btnP${i}`); if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)) deb.push(i); }
  ok('390 px : aucune des six phases ne déborde en largeur', deb.length === 0, 'phases ' + deb.join(', '));
  await p.click('#btnP1');await p.locator('[data-ag=couloir] [data-place=a]').tap(); // Choisir une forme au doigt.
  const cib=await p.locator('[data-ag=couloir] .ag-palette .ag-options button').evaluateAll(bs=>bs.map(x=>Math.min(x.offsetWidth,x.offsetHeight))); // Mesurer la palette réellement ouverte.
  ok('écran tactile : trois étiquettes actives de 44 px au moins',cib.length===3 && cib.every(v=>v>=44),JSON.stringify(cib));
  await p.locator('[data-ag=couloir] .ag-fermer').click(); // Retrouver la forme.
  /* n°188 et n°386 : la palette s'ouvre SOUS le dessin, sans fenêtre modale ; la case ouverte reste visible au-dessus d'elle */
  await p.locator('[data-ag=couloir] [data-place=b]').tap();
  const nonModal = await p.evaluate(() => { const pal = document.querySelector('[data-ag=couloir] .ag-palette'), g = document.querySelector('[data-ag=couloir] [data-place=b]');
    return { dialogs: document.querySelectorAll('dialog').length, modal: !!document.querySelector(':modal'), visible: !pal.hidden && pal.getBoundingClientRect().height > 0,
             ouverte: g.classList.contains('ag-ouverte') && g.getAttribute('aria-expanded') === 'true' }; });
  await p.keyboard.press('Escape');
  const fermee = await p.evaluate(() => document.querySelector('[data-ag=couloir] .ag-palette').hidden && document.activeElement === document.querySelector('[data-ag=couloir] [data-place=b]'));
  ok('palette non modale : aucune <dialog>, rien de modal, la case ouverte marquée ; Échap referme et rend le focus à la case',
     nonModal.dialogs === 0 && !nonModal.modal && nonModal.visible && nonModal.ouverte && fermee, JSON.stringify(nonModal) + ' fermée=' + fermee);
  ok('téléphone : zéro erreur JavaScript', err.length === 0, err.join(' | '));
  await ctx.close();
}

/* ════════════════ BONUS : boutons radio (n°300, 28/11/2026 — c'étaient deux listes déroulantes) ════════════════ */
{
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  const p = await ctx.newPage(); const err = []; p.on('pageerror', e => err.push(String(e)));
  await p.goto(URL); await vider(p); await p.click('#btnP4');
  const forme = await p.evaluate(() => ({
    selects: document.querySelectorAll('#bonus select').length,
    groupes: ['bonusOrdre', 'bonusCas'].map(id => { const f = document.getElementById(id);
      return f && f.tagName === 'FIELDSET' && !!f.querySelector(':scope > legend') && f.querySelectorAll(`input[type=radio][name=${id}]`).length; }),
  }));
  ok('Bonus : ① et ② sont des groupes de trois boutons radio sous une légende, aucune liste déroulante (n°300)',
     forme.selects === 0 && forme.groupes.every(n => n === 3), JSON.stringify(forme));
  // sans les boutons radio, les points suivants ne se jouent pas : ils échouent, nommés, au lieu de faire planter le banc
  if (!forme.groupes.every(n => n === 3)) ['vérificateur', 'rechargement'].forEach(x => ok(`Bonus : ${x}`, false, 'pas de boutons radio à cocher'));
  else {
  await p.click('#bonusVerifier');
  const vide = await p.textContent('#bonusRetour');
  await p.check('#bonusOrdre input[value=lumiere]'); await p.check('#bonusCas input[value=remonte]'); await p.click('#bonusVerifier');
  const faux = await p.evaluate(() => ({ t: document.getElementById('bonusRetour').textContent, err: !!document.querySelector('#bonusRetour .error') }));
  await p.check('#bonusOrdre input[value=vent]'); await p.click('#bonusVerifier');
  const juste = await p.evaluate(() => !!document.querySelector('#bonusRetour .success'));
  ok('Bonus : rien de coché → « Choisis une réponse » ; luminosité d\'abord → réfuté ; vent puis remonte → juste',
     /Choisis une réponse/.test(vide) && faux.err && /personne ne regarde le vent/.test(faux.t) && juste, JSON.stringify({ vide, faux, juste }));
  await p.fill('#bonusPourquoi', 'Le vent passe avant le soleil.');
  await p.reload(); await p.waitForTimeout(150);
  const garde = await p.evaluate(() => ({ o: (document.querySelector('#bonusOrdre input:checked') || {}).value, c: (document.querySelector('#bonusCas input:checked') || {}).value,
    t: document.getElementById('bonusPourquoi').value, voir: !document.getElementById('bonusVoir').hidden }));
  ok('Bonus : au rechargement, les boutons cochés et la phrase reviennent (n°15)',
     garde.o === 'vent' && garde.c === 'remonte' && /vent passe/.test(garde.t) && garde.voir, JSON.stringify(garde));
  }
  // 22/12/2026 : sans règle, « luminosité d'abord » avait une solution juste (le vent posé sur sa sortie Oui) ; la règle lève le doute
  ok('Bonus : la règle (Oui → action, Non → second losange) est écrite dans l\'énoncé et dans le cas, et l\'autre solution est dite dans la correction',
     await p.evaluate(() => { const b = document.getElementById('bonus').textContent.replace(/\s+/g, ' ');
       return b.split('Règle de cet algorigramme').length === 3 && /autre solution juste/.test(document.getElementById('bonusCorrection').textContent); }));
  ok('Bonus : zéro erreur JavaScript', err.length === 0, err.join(' | '));
  await ctx.close();
}

/* ════════════════ LA SÉQUENCE MÈNE AU TP ════════════════ */
{
  const s = fs.readFileSync(SEQ, 'utf8');
  ok('la séquence 4e_C6.2 renvoie au TP, à côté de sa définition de l\'algorigramme', /un algorigramme est un dessin[^]*?href="tp_algorigrammes_domotique\.html"/.test(s) && fs.existsSync(TP));
}

// Chronométrer la lampe avec une horloge réelle dans la page que les élèves ouvrent.
{
  const page = await b.newPage(); // Isoler la copie de cette mesure.
  await page.goto(URL); // Charger le TP hors connexion.
  await page.click('#btnP1'); // Entrer dans la minuterie.
  const atelier = page.locator('[data-ag="couloir"]'); // Utiliser les commandes de l’atelier.
  for (const [id, label] of [['a','Allumer la lampe'],['b','Attendre 10 s'],['c','Éteindre la lampe']]) { // Construire le programme attendu.
    await atelier.locator('[data-place="'+id+'"]').click(); // Ouvrir la forme.
    await atelier.getByRole('button',{name:label,exact:true}).click(); // Placer l’étiquette.
  } // La minuterie est prête à être essayée.
  await atelier.locator('.ag-prevision').fill('La lampe reste allumée dix secondes.'); // Formuler la prévision.
  const duree = await atelier.evaluate(a => new Promise(resolve => { // Mesurer le changement de classe réellement affiché.
    const lampe = a.querySelector('.ag-lampe'); // Observer le voyant.
    let debut; // Retenir l’instant de l’allumage.
    const garde = setTimeout(()=>{observateur.disconnect();resolve(-1)},18000); // Détecter un trajet bloqué.
    const observateur = new MutationObserver(()=>{ // Lire les changements d’état du voyant.
      if(lampe.classList.contains('ag-allumee')) debut ??= performance.now(); // Démarrer à la première lumière.
      else if(debut !== undefined){clearTimeout(garde);observateur.disconnect();resolve(performance.now()-debut)} // Arrêter à l’extinction.
    }); // Fin de l’observation des transitions.
    observateur.observe(lampe,{attributes:true,attributeFilter:['class']}); // Mesurer la simulation à vitesse normale.
    a.querySelector('.ag-lire').click(); // Lancer la lecture continue.
  })); // Durée mesurée en millisecondes.
  ok('minuterie réelle entre allumage et extinction',duree >= 9990 && duree < 11000,Math.round(duree)+' ms'); // Tolérer la précision de l’horloge du navigateur.
  console.log('Lampe allumée pendant '+Math.round(duree)+' ms'); // Donner la mesure observée.
  const orthogonal = await page.locator('[data-ag="lumiere"],[data-ag="presence"]').evaluateAll(ateliers=>ateliers.every(a=>Array.from(a.querySelectorAll('.ag-edge path')).every(p=>{ // Vérifier chaque segment des deux schémas.
    const pts=p.getAttribute('d').match(/-?\d+(?:\.\d+)?/g).map(Number); // Relire les coordonnées du SVG livré.
    return !/[CQASTHV]/i.test(p.getAttribute('d')) && pts.every((v,i)=>i<2 || i%2===1 || v===pts[i-2] || pts[i+1]===pts[i-1]); // Exiger une ligne horizontale ou verticale.
  }))); // Fin du contrôle géométrique.
  ok('les liaisons des phases 2 et 3 sont orthogonales',orthogonal); // Détecter la réintroduction d’une courbe ou d’une diagonale.
  await page.close(); // Libérer la copie de vérification.
}

const n = T.filter(t => t.ok).length;
console.log(T.map(t => `${t.ok ? '✅' : '❌'} ${t.n}${t.d ? ' — ' + t.d : ''}`).join('\n'));
console.log(`\n${n} / ${T.length}`);
await b.close();
process.exit(n === T.length ? 0 : 1);
