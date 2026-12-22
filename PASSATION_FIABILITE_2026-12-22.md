# Passation fiabilité — 22/12/2026, 10 h 48 (Martinique)
Demande Pascal : résoudre trois priorités, tests de fiabilité puis campagne des 3 thèmes avec preuves avant/après.
Base main 4b9b1420312b1851c445489fcfbfdf2526341b39. **Propositions techniques locales, pas publiées, aucune validation navigateur complète prétendue.** Réserve ISO 5807 de Claude respectée. Merci Claude de signaler si tu touches les 4 bancs ci-dessous ; en cas de possibilité, rejouer les vrais tests Chromium sur ton poste et transmettre résultats ; sinon la Sentinelle reprendra après ta fusion. Ces patches ne concernent que le CdC imprimé et les bancs, jamais les algorigrammes de la page. Réappliquer sur main frais en vérifiant les écarts ; ne pas appliquer automatiquement les chemins de diff.

## Diagnostic, preuve et limites
- Jardin 4e : CSS du nouveau reserve masque .menu-vu à l'impression. Corriger le seul #pv_4e_e6 ; garder les 22 réponses et masquer la liste de choix. 22 select/options/spans, scripts, liens inchangés ; node --check du banc OK. Test 18 quater à rejouer en mode print réel. Page: theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1/sequence_4e_C4.1-C4.9_jardin_connecte.html, test tests_4e_C4.1-C4.9.mjs du même dossier.
- DHCP : logiciel Packet Tracer absent du cloud, fichier .pkt intact. Dans le fichier 4e_jardin_TECHNO-C4.pkt de ce dossier, fixer la box à .20 (début), 30 adresses .20–.49 pour exclure adresse fixe .50, renouveler la tablette DHCP, vérifier ping .50 et .10 dans simulation et réouvrir sauvegarde. Pas d'édition binaire opaque. Le texte page avertit déjà du décalage. Ne pas déclarer la réparation effective.
- Book Train test 9 : test obsolète (vidéo complément + deux observations locales et repli). DOM statique : ancien test faux, nouveau vrai, syntaxe JS OK. Test 39 : hypothèse de course au scrolling, changement proposé d'attente bornée 2,5 s sans changer assertion. Ouverture #s3 observée réellement dans Chrome (Mission et Page complète, sélecteur Séance 3), pas le banc 39. Ne pas prétendre avoir testé offline ou test 39 complet ; vérifier répétitions sur Chromium.
- Pékin test : la politique #1465 scinde score des quatre choix et dépôt libre non évalué. Ancien test reproduit en faux via CHECKS[3] et vrai handler avec DOM minimal ; 5 scénarios corrects (blanc, inverse, correct, choix insuffisants, reprise). Compilation Python OK, vrai Playwright à faire.
- Club : banc générique ignorait trois relevés. Patch +20 lignes, pas de moteur ni séquence modifiés ; vrai handler dans VM : avant 0/3 et garde bloqué ; après 7→6→0, 3/3, garde ouvert, CHECKS[1] 5/5, photo gardée, aucun clic sur autre page. Test Playwright entier à faire.
- Chromium local : wrapper présent, exécutable absent. Browser cloud permet scénarios interactifs, pas cette suite Playwright locale ni Packet Tracer. Tests et limites honnêtes.

## Patches candidats, non fusionnés
```diff
--- original/sequence_4e_C4.1-C4.9_jardin_connecte.html	2026-12-22 11:46:57.497582416 -0300
+++ sequence_4e_C4.1-C4.9_jardin_connecte.html	2026-12-22 11:46:57.516868257 -0300
@@ -3463,7 +3463,13 @@
      Sur le papier, le kit des ateliers imprime le choix en texte, ou une ligne quand la case est vide ; mais la fiche
      papier ajoute sous chaque menu la liste de ses options (22 listes, qui débordent des cases). On la retire ici,
      en attendant que le kit des ateliers la retire lui-même. */
-  @media print{.atelier-incruste .tableau-menus .pp-choix{display:none!important}}
+  @media print{
+    .atelier-incruste .tableau-menus .pp-choix{display:none!important}
+    /* Les boutons de la reserve remplacent les menus a l'ecran seulement :
+       retrouver le texte du choix (ou le trait vide) dans le CdC imprime. */
+    #pv_4e_e6 .menu-case.re-active > .menu-vu{display:block!important}
+    #pv_4e_e6 .tableau-menus .re-papier{display:none!important}
+  }
   /* À 390 px, l'exercice incrusté est au fond de quatre cadres (séance, activité, section, exercice) : il ne lui restait
      que 170 px pour les cartes du tableau. On resserre les marges intérieures des deux derniers cadres. */
   @media (max-width:480px){
--- original/tests_4e_C4.1-C4.9.mjs	2026-12-22 11:46:57.498673830 -0300
+++ tests_4e_C4.1-C4.9.mjs	2026-12-22 11:46:57.518634479 -0300
@@ -468,7 +468,7 @@
   const papier = await p.evaluate(() => {
     const vis = e => getComputedStyle(e).display !== 'none' && e.offsetHeight > 0;
     const t = document.querySelector('#pv_4e_e6 .tableau-menus');
-    return { listes: [...t.querySelectorAll('.pp-choix')].filter(vis).length,
+    return { listes: [...t.querySelectorAll('.pp-choix, .re-papier')].filter(vis).length,
              menus: [...t.querySelectorAll('select')].filter(vis).length,
              textes: [...t.querySelectorAll('.menu-vu')].filter(v => vis(v) && v.textContent.trim()).length };
   });
--- quality-book/theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1_book-train/tests_4e_C4.1-C4.2-C4.4_book-train.mjs.before	2026-12-22 11:47:10.259899287 -0300
+++ quality-book/theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1_book-train/tests_4e_C4.1-C4.2-C4.4_book-train.mjs	2026-12-22 11:47:10.281187520 -0300
@@ -114,9 +114,20 @@
 ok('8 · la vidéo s\'ouvre dans un nouvel onglet, depuis un lien',
    (await lien.count()) === 1 && (await lien.getAttribute('target')) === '_blank'
    && /^https:\/\/www\.youtube\.com\/watch\?v=/.test(await lien.getAttribute('href')));
-ok('9 · l\'activité dit qu\'elle demande Internet, et son repli (n°305)',
-   (await p.locator('#video-book-train p.activite-en-ligne').count()) === 1
-   && (await p.locator('#video-book-train .ressource-repli').count()) === 1);
+// 22/12/2026 : la vidéo est devenue un complément ; les deux observations sont désormais au pied de la question.
+const repliVideo = await p.locator('#video-book-train .ressource-repli').innerText();
+const preuvesVideo = await p.$$eval('#video-book-train fieldset.qcm-groupe', fs => fs.map(f => {
+  const d = f.querySelector('p.doc'); return d && d.textContent.trim();
+}));
+ok('9 · la vidéo est facultative : le repli et les deux observations sont disponibles hors ligne (n°305)',
+   (await p.locator('#video-book-train p.activite-en-ligne').count()) === 0
+   && (await p.locator('#video-book-train .ressource-repli').count()) === 1
+   && /sans elle/.test(repliVideo)
+   && /vidéo YouTube et sa traduction sont des compléments/.test(await p.locator('#video-book-train > p').first().innerText())
+   && preuvesVideo.length === 2
+   && preuvesVideo.every(d => d && /Observation disponible sans vidéo/.test(d) && d.length > 100)
+   && /le suivant ne peut partir/i.test(preuvesVideo[0])
+   && /deux bords restent à la même hauteur/i.test(preuvesVideo[1]), JSON.stringify(preuvesVideo));
 const groupes = await p.$$eval('#video-book-train fieldset.qcm-groupe', fs => fs.map(f => ({
   legende: !!f.querySelector('legend'), bonne: f.dataset.bonne,
   valeurs: [...f.querySelectorAll('input[type=radio]')].map(i => i.value),
@@ -423,7 +434,22 @@
   const pg = await c.newPage(); const e = [];
   pg.on('pageerror', x => e.push(x.message));
   await pg.goto(pathToFileURL(PAGE).href + (ancre ? '#' + ancre : ''), { waitUntil: 'load' });
-  await pg.waitForTimeout(500);
+  // Le défilement natif est fluide (scroll-behavior:smooth) et commence après le délai
+  // de l'ancre ; 500 ms ne garantissent pas sa fin. Attendre la visibilité finale,
+  // sans faire défiler la page soi-même, ni transformer un échec en succès.
+  if (ancre === 's3') {
+    try {
+      await pg.waitForFunction(() => {
+        const panneau = document.querySelector('.panneau.actif');
+        const gare = document.querySelector('[role="tab"][aria-selected="true"]');
+        if (!panneau || panneau.id !== 's3' || !gare || gare.id !== 'tab-s3') return false;
+        const r = gare.getBoundingClientRect();
+        return r.top >= 0 && r.bottom <= innerHeight;
+      }, null, { timeout: 2500 });
+    } catch { /* l'assertion 39 ci-dessous garde la mesure réelle en échec */ }
+  } else {
+    await pg.waitForTimeout(500);
+  }
   const etat = await pg.evaluate(id => {
     const actif = document.querySelector('.panneau.actif'), cible = id ? document.getElementById(id) : null;
     const gare = document.querySelector('[role="tab"][aria-selected="true"]'), r = gare.getBoundingClientRect();
--- ./theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/3e/3e_C2.1/tests_3e_C2.1_pekin.py.before	2026-12-22 11:47:38.012475151 -0300
+++ ./theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/3e/3e_C2.1/tests_3e_C2.1_pekin.py	2026-12-22 11:47:38.033716733 -0300
@@ -85,10 +85,10 @@
          "peu de choses, ne le gêne pas, il a trois secondes.")
 ALGO_ORDRE_INVERSE = ("DÉBUT\nACTION : la borne encaisse le paiement\n"
                       "TEST : le paiement a-t-il abouti ? NON : restituer\n"
-                      "TEST : reste-t-il plus de 8 % de papier ? NON : indisponible, alerter la "
+                      "TEST : reste-t-il au moins 8 % de papier ? NON : indisponible, alerter la "
                       "maintenance, FIN échec\nACTION : imprimer le titre\nFIN réussite")
 ALGO = ("DÉBUT — l'usager a choisi son titre\n"
-        "TEST : reste-t-il plus de 8 % de papier ? NON : afficher indisponible, alerter la "
+        "TEST : reste-t-il au moins 8 % de papier ? NON : afficher indisponible, alerter la "
         "maintenance, FIN échec\nACTION : la borne encaisse le paiement\n"
         "TEST : le paiement a-t-il abouti ? NON : restituer\nACTION : imprimer le titre\n"
         "FIN réussite : l'usager prend son titre")
@@ -249,18 +249,38 @@
     t("activité 2 : validée une fois le vocabulaire et les appariements tenus",
       "12 / 12" in pg.inner_text("#fb2"))
 
-    # activité 3 — l'ordre, et le message qui le distingue
+    # activité 3 — le score des choix et le dépôt, sans jugement automatique du dessin (lot V3 #1465)
     pg.evaluate("['a3_1','a3_2','a3_3','a3_4'].forEach(i=>{const g=document.getElementById(i);const m=[...document.scripts].map(x=>x.textContent).join('\\n').match(new RegExp(i+':\"([^\"]*)\"'));const r=m&&[...g.querySelectorAll('input[type=radio]')].find(x=>x.value===m[1]);if(!r)throw new Error('aucune proposition dans '+i);r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}));})")
+    pg.fill("#a3_algo", "  ")
+    pg.click('[data-check="3"]')
+    pg.wait_for_timeout(120)
+    t("activité 3 : quatre choix justes mais proposition vide, activité non achevée",
+      "4 / 4 réponses à choix justes" in pg.inner_text("#fb3")
+      and "Dépose ta proposition" in pg.inner_text("#fb3")
+      and not pg.evaluate("Boolean(window.__valid[3])"))
     pg.fill("#a3_algo", ALGO_ORDRE_INVERSE)
     pg.click('[data-check="3"]')
     pg.wait_for_timeout(120)
-    t("activité 3 : quand SEUL l'ordre est faux, le message le dit précisément",
-      "sauf l'essentiel" in pg.inner_text("#fb3"), pg.inner_text("#fb3")[-60:])
+    t("activité 3 : ordre inverse, dépôt enregistré mais dessin non évalué automatiquement",
+      "4 / 4 réponses à choix justes" in pg.inner_text("#fb3")
+      and "non évaluée automatiquement" in pg.inner_text("#fb3")
+      and pg.evaluate("Boolean(window.__valid[3])"), pg.inner_text("#fb3")[-120:])
+    retour_inverse = pg.inner_text("#fb3")
     pg.fill("#a3_algo", ALGO)
     pg.click('[data-check="3"]')
     pg.wait_for_timeout(120)
-    t("activité 3 : validée quand le test du papier précède l'encaissement",
-      "4 / 4" in pg.inner_text("#fb3"))
+    t("activité 3 : ordre correct, même retour honnête sur le dessin libre",
+      retour_inverse == pg.inner_text("#fb3")
+      and pg.evaluate("Boolean(window.__valid[3])"))
+    pg.evaluate("document.querySelectorAll('#a3_1 input, #a3_2 input').forEach(r=>r.checked=false)")
+    pg.click('[data-check="3"]')
+    pg.wait_for_timeout(120)
+    t("activité 3 : proposition déposée, mais deux choix corrects ne suffisent pas",
+      "2 / 4 réponses à choix justes" in pg.inner_text("#fb3")
+      and not pg.evaluate("Boolean(window.__valid[3])"))
+    pg.evaluate("['a3_1','a3_2'].forEach(i=>{const g=document.getElementById(i);const m=[...document.scripts].map(x=>x.textContent).join('\\n').match(new RegExp(i+':\"([^\"]*)\"'));const r=m&&[...g.querySelectorAll('input[type=radio]')].find(x=>x.value===m[1]);r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}));})")
+    pg.click('[data-check="3"]')
+    pg.wait_for_timeout(120)
 
     # activité 4 — la défense, et le troisième point
     pg.click("#tab-s3")
--- _outils/mode_mission/banc_generique.mjs	2026-12-22 11:46:45.767147768 -0300
+++ _outils/mode_mission/banc_generique.proposed.mjs	2026-12-22 11:47:41.500589871 -0300
@@ -54,6 +54,26 @@
     onglets.forEach(t => { t.click(); const P = document.querySelector(ACTIF); o[P.id] = compte(P); });
     premier.click(); return o; }, [GAB, ACTIF, CHECK]);
   const avant = await caches();
+  // Le Compte du club exige de vrais relevés avant d'accepter les activités 0 et 1 (#1461).
+  // Le banc joue ses commandes publiques comme l'élève ; il n'écrit jamais dans __exp.
+  // Pas d'effet sur les autres séquences : signature du banc et du tableau de relevés.
+  const club = await p.evaluate(() => {
+    const $ = id => document.getElementById(id);
+    const ids = ['charger','regarder','el_jardin','el_visage','el_nom','el_plaque','el_heure','el_college','el_classe','el_geoloc','rel0','rel1','rel2','nInd'];
+    if (!$('preuves-compte-club') || !ids.every(id => $(id))) return null;
+    const relever = () => { $('regarder').click(); return Number($('nInd').textContent); };
+    $('charger').click();
+    const valeurs = [relever()];
+    $('el_visage').click(); valeurs.push(relever());
+    ['nom','plaque','heure','college','classe','geoloc'].forEach(id => $('el_'+id).click());
+    valeurs.push(relever());
+    // Reporter les mesures lues, non des valeurs injectées depuis le corrigé.
+    valeurs.forEach((v,i) => { const champ = $('rel'+i); champ.value = String(v);
+      champ.dispatchEvent(new Event('input',{bubbles:true})); champ.dispatchEvent(new Event('change',{bubbles:true})); });
+    return {valeurs, photo:$('el_jardin').checked, etat:$('preuves-compte-club').textContent};
+  });
+  if (club && (club.valeurs.join(',') !== '7,6,0' || !club.photo || !/3\/3/.test(club.etat)))
+    refus.push('Le Compte du club : trois relevés non démontrés — '+JSON.stringify(club));
   await p.click('#btnMission'); await p.waitForTimeout(250);
   const onglets = await p.evaluate(GAB => GAB.T ? [...document.querySelectorAll(GAB.T)].map(t => t.getAttribute(GAB.de)) : [...document.querySelectorAll(GAB.P)].map(P => P.id), GAB);
   let nEcrans = 0, nVerifies = 0, nEtq = 0, nEcrits = 0, nPage = 0, nCorOuvertes = 0, verifieDernier = false;

```

## Vérifications live Sentinelle, 10 h 51
- Club 5e : véritable Chrome GitHub Pages #act1 ; Page complète, clic Charger→Regarder 7, retirer visage→Regarder 6, retirer autres indices→Regarder 0, photo jardin cochée, saisir 7/6/0 : affichage 3/3 observations, non une simple valeur injectée. Banc générique automatisé non exécuté. Nouvel angle mort ergonomique : en mode Mission, l'écran 6/9 activité 1 demande de remonter au banc (lien #etabli), ce qui contrevient à l'esprit de clé 9 / n°385. Étudier présentation du même état/simulateur dans la question, sans dupliquer l'instrument/identifiants, garder les preuves. À traiter dans campagne qualité après fiabilité. 
- Book Train ouverture #s3 : Mission écran 1/5, page complète garde Séance 3 active, retour en haut conserve onglet actif. Pas le test 39 automatique complet.

## Restes du banc à reproduire, avant de toucher le moteur
Journal, entrée 21/12 nuit « Design D1 » : 4 refus préexistants sur 5e_C6.1, 5e_C7.3, 5e_C8.2 (une vérification muette, une correction repliée, deux écrans trop bas), banc_barre B2 3 ateliers T1, banc_defaut deux refus 5e_C7.3 et 5e_C7.5. Le détail écran par écran manque : rejouer sur main frais après ISO, noter ID de séance/écran et message, distinguer défaut page/banc, ne pas changer les tests pour masquer une anomalie. Si Claude possibilité Chromium, merci de déposer les logs. 

## 12 h 07 (Martinique) : reprise après fusion ISO #1488
- #1489 Pékin fusionnée, main f39ded516713dfbbb1671af3962d6f2b75dc90ee, garde 51101914285 verte. 5 cas du vrai handler rejoués sur HTML post-ISO ; aucun HTML changé. Banc Playwright entier non exécuté.
- #1490 Jardin fusionnée d31f5f7ba318074b0db927e2b9e90a8e7999ede0 ; page GitHub Pages exact SHA 9c63e9286922ce1cf430aafb735b4a7779a9c6ad. WeasyPrint sans réseau sur DOM tableau rempli reproduit + CSS exact : 0/22→22/22, banque masquée ; photos du rendu inspectées et remises à Pascal. Test Chromium print non exécuté.
- #1491 Book Train fusionnée 2aea0c4697082f8546c273bee334fc0d911398f4, garde 51103477552 verte, Pages exactes 9930003c957108e2fa103ee275c7680cd9cad024. Test9 DOM deux observations locales. Test39 réel avant : gare -171px à 1363×936, après correction de l'ancre (déplacement instantané vers gare et stabilisation sur load seulement si aucun geste) +64px, visible, onglet s3, titre lisible. Six scénarios VM, assertions du test39 inchangées. Pas le banc Playwright complet. Pascal prévenu.
- #1492 Club générique PR transversale ouverte, garde 51104093083 verte, head 82177ab242946e1342ef15540de81102eb8bb9ec, vrai diff = `_outils/mode_mission/banc_generique.mjs` et journal, aucun moteur. Connecteur merge refuse son propre schéma, auto-merge natif indisponible, cloud Chrome non authentifié, gh local non connecté. **Claude**, peux-tu fusionner cette PR avec garde verte (et idéalement rejouer banc complet) ? Autorisation Pascal déjà accordée. Ne pas modifier le head après confirmation sans nouvelle vérification. Nous attendons avant d'ajouter autres lots partageant journal.
- C7.3 banc générique : Chrome réel S1 sans preuve : 3 étoiles choix mais activité verrouillée/correction repliée ; clic Évaluer puis 4 appariements → 5/5 et correction ouverte ; S2 essais 2,3,47,3,26 → 2/2 preuves, 7/7. Adapter le banc, pas le verrou. C7.3 print : sur live, outil parent hidden en Mission, 13 lignes 1837 caractères identiques en page complète mais masqués ; correctif local print `.outil-pied-seance[hidden]{display:block!important}` dans @media print existante ; fixture WeasyPrint 10/908→908/908, CSS seulement. SHA candidat 83a92d4d28935536e68da39f5f10d86ffd207606. Rejouer côté Chromium si possible. C7.5 même motif en cours.
- C8.2 patère : après 5 ruptures réelles (41,51,53,194,408 kg), 5/5 en Mission, refus prématuré correct ; correction accessible. S2 15 écrans sans haut négatif en Chrome desktop, ne pas inventer patch. Refus à 390 non reproduit. 
- B2 ateliers T1 : cause jsdom, `textes(e)` compte le textarea facultatif __jumeau des aides dans l'état du chenillard, écran de choix correctement rempli reste éteint ; quatre ateliers candidats (cas utilisation 3e, croquis 3e, FAST 3e, carte mentale 5e), 3 rouges Chrome pas identifiés exactement. Ne pas toucher moteur commun sans recette généralisée réelle. 

## 12 h 09 — Preuves complémentaires et correctifs candidats
C7.5 préau : Chrome réel Mission S1 écran 1 parent .outil-pied-seance.hidden=true; texte outil 1719 caractères, 6 lignes, 7 contrôles. Page complète mêmes informations et hidden=false. Source 77d062379e136aa30f69b016a0dc6222197137db, correction candidate fe0d77d6afa91743714ab31aa7a5c20721262571. Même CSS print local `.outil-pied-seance[hidden]{display:block!important}` ; rendu WeasyPrint fragment avec styles exacts 10/968→968/968, pas Chromium print. C7.3 candidat déjà indiqué. Publier séparément après résolution #1492. 
B2 preuve Chrome Sentinelle réelle : atelier 3e FAST, Exercice 1 écran 2, cocher une case puis Suivant = rail écran précédent toujours classe ms-pas sans fait, champ __jumeau caché vide dans Aide 2. Ouvrir cette aide facultative, remplir le jumeau sans changer la case principale, Suivant = rail devient ms-pas fait. Cause confirmée. 98/98 jumeaux dans 21 pages sous details.aide sans required, absents du barème JSON. Ne pas supprimer le jumeau, filtrer seulement dans le moteur le textarea __jumeau situé dans details.aide ; générer le bloc par poser.py puis vrai banc_barre/banc_generique/banc_defaut sur toutes pages, pas de publication de commun sans vraie suite. Claude peut prendre ce lot après #1492.
```diff
--- quality-barre/mission.original.js	2026-12-22 13:06:09.759027262 -0300
+++ quality-barre/mission.proposed.js	2026-12-22 13:06:09.801685017 -0300
@@ -725,7 +725,12 @@
    Audit externe du 01/12/2026 (décision de Pascal du 03/12, « 1a ») : un saut de l'écran 1 à l'écran 6, par la barre,
    annonçait « vu » les écrans 2 à 5, jamais ouverts. « Dépassé » ne suffit donc plus : un écran sans question s'allume
    s'il a été OUVERT (M.vus, par séance) et dépassé. En avançant écran par écran, rien ne change. */
-function textes(e){ var q = "textarea,input[type=text],input[type=number],input:not([type])", o = []; e.n.forEach(function(n){ if (!n.matches) return; if (n.matches(q)) o.push(n); $$(q, n).forEach(function(x){ if (o.indexOf(x) < 0) o.push(x); }); }); return o; }
+function textes(e){ var q = "textarea,input[type=text],input[type=number],input:not([type])", o = []; e.n.forEach(function(n){ if (!n.matches) return; if (n.matches(q)) o.push(n); $$(q, n).forEach(function(x){ if (o.indexOf(x) < 0) o.push(x); }); }); return o.filter(function(x){
+  /* Le transfert « exercice jumeau » est dans une aide facultative ; il ne conditionne pas
+     l'achèvement de la question principale. Ne pas écarter un écrit principal ou un jumeau
+     placé en activité propre. Le jumeau reste sauvegardé et corrigé par l'atelier. */
+  return !(x.matches("textarea[name$=__jumeau]") && x.closest("details.aide,details.aide1,details.aide2"));
+}); }
 function etatPas(e, j){
   var passe = j < (M.loin[panneau.id] || 0) && !!(M.vus[panneau.id] || {})[j];
   if (e.t !== "partie") return passe ? "fait" : "";
// Adaptateur candidat dans le BANC DE TEST seulement, avant p.click('#btnMission').
// Ne pas écrire les drapeaux __exp ; les gestes réels constituent les preuves.
const bancCour = await p.evaluate(() => {
  const $ = id => document.getElementById(id);
  const ids = ['outilBanc','banc-preuves-cdc','evaluer','reinit','nRet','nMoins','on_chaud','on_sel','on_uv','rel0','rel1','rel2','rel3','rel4'];
  if (!ids.every(id => $(id))) return null;
  const mesurer = () => {
    $('evaluer').click();
    return [Number($('nRet').textContent.trim()), Number($('nMoins').textContent.trim().replace(/\s*€\s*$/, '').replace(',', '.'))];
  };
  $('reinit').click();
  const base = mesurer();
  $('on_chaud').click();
  const chaud = mesurer();
  $('reinit').click();
  $('on_sel').click(); $('on_uv').click();
  const soleilSel = mesurer();
  const valeurs = [base[0],chaud[0],chaud[1],soleilSel[0],soleilSel[1]];
  valeurs.forEach((v,i) => {
    const f = $('rel'+i); f.value = String(v);
    f.dispatchEvent(new Event('input',{bubbles:true}));
    f.dispatchEvent(new Event('change',{bubbles:true}));
  });
  const etat = $('banc-preuves-cdc').textContent;
  $('reinit').click();
  return {valeurs,etat};
});
if (bancCour && (bancCour.valeurs.join(',') !== '2,3,47,3,26' || !/2\/2/.test(bancCour.etat)))
  refus.push('Le banc de la cour : essais non démontrés — '+JSON.stringify(bancCour));
# Recette B2 — chenillard des ateliers du thème 1
Base des ressources : main post-ISO #1488, f5eed5e9412e1bc0f25fa161ef4250a2be2ad6cd. Aucun changement GitHub effectué.

## Cause vérifiée
`_outils/mode_mission/mission.js` : `etatPas(e,j)` exige que tous les `textes(e)` soient remplis. Les aides sont rattachées à chaque écran de la zone. Le textarea du transfert « exercice jumeau, à faire seul ensuite » est donc compté alors qu'il est replié dans Aide 2. La réponse de la question principale, pourtant faite, est à tort signalée inachevée.

Source rédaction : `theme-1-objets-systemes-usages-interactions/ateliers-representations/_generation/moteur.py` lignes 617–625 : le jumeau est ajouté dans le bloc `details.aide` après le bouton "Vérifier mes réponses" et hors de `r.defs` renvoyé pour les widgets évalués.
Source générée : build.py et cahiers.py du même dossier, 18 ateliers et 3 cahiers canoniques. Sur 21 pages récupérées, 98/98 textarea suffixés __jumeau sont descendants d'une aide fermée, sans required et absents de la liste des widgets notés (vérification lxml et JSON embarqué).

## Proposition
Diff local uniquement : mission-b2-candidat.patch. Ne pas modifier le bloc engendré page par page, ni retirer le transfert. Exclure seulement le textarea __jumeau situé dans details.aide/aide1/aide2 de l'état écrit principal, que l'aide soit ouverte ou fermée. Une vraie question écrite et un transfert placé hors aide restent obligatoires. Le jumeau reste sauvegardé et corrigé. Les bonnes réponses ne sont pas dévoilées par le chenillard.

Tests locaux :
- `node test-principal.cjs` : fonctions textes(e)/etatPas(e,j) réelles extraites des deux sources. Cas obligatoire vide, texte principal rempli seul, vrai transfert hors aide vide, transfert hors aide rempli, aide ouverte et non remplie, aide remplie, choix décoché. Ancien défaut reproduit et nouveau corrigé.
- `node test6.cjs` (après), `node test7.cjs` (avant) : exécution des scripts HTML réels de 21 pages avec jsdom et visibilité/offsetParent simulés ; aucun JavaScript de site changé sur disque. Rapports rapport6.jsonl et rapport7.jsonl, 8 écrans refusés avant → 2 après. Les six résolus touchent quatre ateliers et deux écrans de cahier :
  - atelier_3e_cas-utilisation-sysml.html : cu_3e_e6#0.6
  - atelier_3e_croquis.html : cq_3e_e4#0.0
  - atelier_3e_fast.html : fa_3e_e6#0.0
  - atelier_5e_carte-mentale.html : cm_5e_e1#0.0
  - cahier_4e_representations.html : bc_4e_e4#0.4 et bc_4e_e5#0.0
  - Les 2 restants ne remplissent que hyp dans l'en-tête (hors écran interrogé) : possibles faux positifs jsdom / banc à investiguer. Ne pas les corriger en modifiant le moteur sans preuve.
- `node --check mission.proposed.js` OK.

Limites : le banc Playwright Chromium initial D1 du 21/12 annonce 3 pages ateliers B2. Le chiffre de la simulation est différent ; ne pas prétendre avoir identifié avec certitude ces 3 historiques. Chromium local indisponible, navigateur cloud non exposé dans ce sous-agent. Le candidat doit être intégré seulement après un vrai test Chrome multi-pages et la régénération du bloc par _outils/mode_mission/poser.py, puis contrôle de périmètre et tests communs (banc_barre, banc_generique, banc_defaut, controle_mode_mission). Le dernier inventaire connu donne 264 pages mode mission ; réinventorier sur main fraîche.

```

## 12 h 25 — Pré-audit qualité du thème 3, lecture seule pendant la réservation Claude
Main 2aea0c4697082f8546c273bee334fc0d911398f4 : 72 HTML nommés sequence_/tp_/qcm_ (y compris feuillets et alias) récupérés et SHA Git vérifiés. Analyse statique exploratoire : 41 pages séquence/TP, 678 groupes à radios après exclusion simple des reprises, auto-évaluations et positionnements identifiables ; 78 groupes à examiner sans explication par distracteur (ce chiffre n'est PAS 78 erreurs : inclut prédictions, recettes, corrections collectives, bilans et alias). Les reprises ont bien un bouton et un renvoi, le billet de sortie 3e Variables a son bouton et son corrigé expliqué, donc ne pas les transformer en entraînement guidé. 
Preuve Chrome T3 4e_C9.1 #ag3, écran 12/21 : algorigramme ISO visible dans la ressource de l'activité (agrandissement et texte), deux niveaux d'aide présents ; erreur « 2 » à « Quel numéro porte le seul bloc qui pose une question ? » ne donne que « Pas encore. Relis la consigne, puis réessaie. » Le schéma disparaît du viewport après défilement vers feedback, mais est toujours disponible dans le même écran. Axe qualité : feedback court, contextualisé par distracteur, sans donner le numéro attendu, puis retenter. Candidat local uniquement e7cbf9ea44469383bfb0f0b4c23ffb2a530da240 pour 20 attributs data-pourquoi sur ag1…ag5 et aucune modification du reste ; 5 bonnes sans attribut, suppression des 20 rétablit l'original exact. Ne pas publier avant libération/fin de fiabilité. L'élève ne doit pas recevoir un corrigé intégral avant le dernier essai ni d'indice distribué aux activités de mémoire/évaluation. 
Autre constat : Claude branche fable/fiabilite-bancs a désormais repris l'adaptateur Club (preuves-compte-club) dans son travail. À confirmer après sa fusion ; PR #1492 peut alors devenir redondante ; ne pas la fusionner deux fois. 5 commits en avance, 90 fichiers au dernier état. 

### Retours candidats ag1–ag5 (à intégrer en data-pourquoi, pas sur le choix juste), uniquement après fiabilité
```
ag1__2: Cette case lit des informations : le programme a déjà commencé. Cherche le bloc où le trajet démarre, avant toute lecture.
ag1__3: Cette case choisit une direction selon une condition : elle n'est pas le point de départ. Repère d'où vient la première flèche.
ag1__4: Cette case agit sur la pompe après une décision. Remonte au début du trajet, avant les mesures.
ag1__5: Cette case agit sur la pompe à la fin d'une branche. Cherche la première forme du trajet.
ag2__1: Ce bloc indique le début du programme ; il ne lit aucune information. Cherche une case où le texte contient les deux mesures.
ag2__3: Le losange utilise déjà les valeurs lues pour prendre une décision. Cherche la case qui reçoit les valeurs avant ce test.
ag2__4: Cette case envoie une commande à la pompe, elle ne reçoit pas les mesures. Remonte avant le test.
ag2__5: Cette case est aussi une sortie vers la pompe. Cherche une entrée où humidité et heure sont lues ensemble.
ag3__1: Ce bloc ouvre le programme, sans condition ni alternative. Cherche le seul bloc qui dirige le trajet selon deux réponses.
ag3__2: Cette case lit les mesures ; elle ne décide pas. Cherche où ces valeurs sont comparées et où deux flèches sortent.
ag3__4: Cette case exécute une commande après le test. Repère la forme d'où partent les branches OUI et NON.
ag3__5: Cette sortie réalise l'autre commande de la pompe. Remonte à la bifurcation qui détermine le trajet.
ag4__1: Ce bloc marque l'entrée du programme. Suis plutôt le trajet à partir du test, le long de la flèche OUI.
ag4__2: Ce bloc acquiert les mesures avant le test. Repère d'abord la condition puis la flèche qui porte OUI.
ag4__3: Cette case pose la question, elle ne commande pas directement la pompe. Suis la sortie OUI jusqu'à la commande suivante.
ag4__5: Tu as suivi l'autre branche. Repars du test et vérifie l'étiquette OUI sur la flèche avant de choisir.
ag5__1: Le début précède toutes les branches. Repars du test puis suis la flèche NON, sans remonter au début.
ag5__2: Cette case lit les entrées avant toute décision. Suis la branche NON qui part de la condition.
ag5__3: Ce bloc décide, mais la question demande la commande effectuée après la décision. Suis la flèche NON.
ag5__4: Tu as suivi l'autre branche. Lis l'étiquette NON de la flèche depuis le losange avant de choisir.
```

## 12 h 41 — Pré-audit transversal : les trois thèmes
Base 2aea0c4697082f8546c273bee334fc0d911398f4. 151 HTML nommés sequence_/tp_/qcm_ (72 T3 + 79 T1/T2), SHA de chaque fichier vérifié. Sur les 73 pages séquence/TP, 1 755 groupes radio explorés : T1 14 pages/454 groupes/143 pistes, T2 18/623/146, T3 41/678/78. **367 pistes = triage, pas 367 anomalies** : chaque piste doit être reclassée selon entraînement, rappel, prédiction, évaluation, correction déjà disponible. QCM inventoriés, non audités item par item à cette étape. Les ateliers dont les noms ne commencent pas par sequence_/tp_ restent à inventorier dans la campagne. Les compteurs de détails d'aide statiques sous-estiment les aides dont le résumé est précédé d'emoji (Chengdu en montre deux en Chrome).
Preuve réelle Chrome T1 Chengdu 5e C1.1, #a1_1, Mission écran 8/16. Erreur choisie « une solution technique » : indiquée « à revoir », puis seulement « Pas encore. Relis la consigne, puis réessaie. » Deux aides ouvrables et ressource contextuelle bien présentes, pas de régression à introduire. Candidat limité à 21 attributs data-pourquoi (7 questions d'entraînement, 3 distracteurs chacune), SHA 1b65f95a09a3d409eca091c71e5b6b795ade08cd ; contrôle parsing 21/21, bonnes réponses inchangées, suppression des 21 restaure l'original. Les retours ne sont pas donnés avant la vérification. Pas de publication avant clôture fiabilité et libération des réservations. Refaire le test navigateur après intégration ; l'après n'a pas encore été testé en Chrome. 
URL : https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.1/sequence_5e_C1.1-C1.6_chengdu_air.html#a1_1
### Candidat Chengdu : data-pourquoi par ID (ne modifier aucune clé)
```
a1_1__3: Une solution technique désigne le moyen matériel employé. Ici, demande-toi plutôt ce que l'appareil doit réaliser, quel que soit le matériel.
a1_1__4: Une marque identifie un fabricant. Ici, la phrase décrit ce que l'appareil doit faire : repère le verbe.
a1_1__2: Un principe technique décrit le phénomène utilisé. Ici, la phrase ne précise ni lumière, ni pesée, ni autre phénomène.
a1_2__2: Cette phrase précise déjà comment mesurer : elle cite la lumière diffusée. Une fonction décrit ce que l'on veut faire sans imposer cette méthode.
a1_2__3: Un critère sert à comparer des solutions, comme le coût ou le délai. Ici, la phrase décrit le phénomène exploité pour mesurer.
a1_2__4: Un défaut serait une limite, comme l'encrassement. Ici, éclairer l'air et observer la lumière diffusée décrit le fonctionnement.
a1_3__2: Vérifie le tableau : chacun des trois principes permet de mesurer les poussières. Leurs avantages et limites diffèrent.
a1_3__3: Des concepteurs peuvent choisir des phénomènes différents pour atteindre un même objectif. Le tableau permet de comparer ces choix.
a1_3__4: Le besoin de mesurer les poussières est commun aux trois appareils. Ce qui varie est la manière de répondre à ce besoin.
a1_4__4: Pour une décision pendant la matinée, compare le délai d'obtention d'un résultat avec celui des autres principes.
a1_4__2: Le délai de 24 h est prévu par le modèle de mesure présenté, pas causé par une panne.
a1_4__3: Le délai et l'incertitude sont deux critères distincts : une mesure lente n'est pas forcément moins précise.
a1_5__3: Le document décrit une méthode utilisant le passage de rayonnements à travers la matière déposée, pas un appareil alimenté au gaz.
a1_5__4: Le phénomène physique ne dépend pas du pays. Cherche dans le document quelle contrainte de sécurité est associée à ce principe.
a1_5__2: Dans le modèle de l'activité, cette technique sert bien à mesurer les particules. Cherche sa contrainte de mise en œuvre plutôt que sa capacité à mesurer.
a1_6__4: L'entretien peut avoir un coût, mais l'encrassement modifie aussi le signal reçu. Demande-toi ce que cela change dans la confiance accordée au résultat.
a1_6__2: Un appareil encrassé peut continuer à fonctionner. Une mesure qui semble normale peut pourtant s'écarter de la valeur attendue.
a1_6__3: Le document ne présente pas une hausse de consommation comme conséquence décisive. Pense à la lumière qui doit atteindre le capteur.
a1_7__4: Une même masse de poussières dans deux volumes d'air différents ne représente pas la même concentration. Observe l'unité µg/m³.
a1_7__2: Le volume prélevé sert au calcul de la concentration, même avec une méthode qui ne pèse pas un filtre. Observe l'unité µg/m³.
a1_7__3: La masse totale de l'air ne dit pas combien de poussières il contient. Compare la masse de poussières à un volume d'air.
```

## 13 h 34 — Demande explicite Pascal « Effectue toutes les corrections »
**#1492 et #1493 fusionnées** au commit 98d75aee499d9d759e4f34679cfa49281ef40860. Rapport Claude #1493 : 177 suites jouées, 61 initialement rouges et zéro rouge à la fin, 11 défauts de page (bancs, imprimés, ancres, activité formes C6.1, etc.). Sentinelle a vérifié six fichiers publics **octet pour octet** contre main d3478ce : C7.3 banc, C7.5 préau, C6.1 lampadaire, Salle techno, SOS serre, Pont numérique ; les deux CSS print .outil-pied-seance[hidden] candidats sont effectivement dans le public, même ciblage que proposé. Ce n'est pas un nouveau test physique d'impression. #1494 d3478ce fusionnée, règle 394, six réseaux. Preuve Chrome de la [méthode d'adresse IP](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.7/sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html#methode-adresse-ip) : séance 3 écran 2/22, sept gestes, six images chargées et descriptions accessibles, trois conseils de dépannage ; capture réelle remise à Pascal. **À améliorer : le lien direct #methode-adresse-ip place le début à +64 px tandis que le bandeau Mission le recouvre jusqu'à ~135 px (premier titre et début du geste 1 masqués).** Source locale cibleDuLien()+setTimeout scrollIntoView 60ms, et moteur versAncre compense déjà la hauteur. Même famille de conflit d'ancre que Book Train #1491. Tester lien direct et navigation normale, ne pas appliquer un offset global aveugle ; piste correctif local/générateur règle 394 : scroll-margin-top adapté et stabilisation du défilement dans le mode Mission une seule fois après chargement, sans contredire le moteur. 
**B2 reste ouvert** : sur main d3478ce le source _outils/mode_mission/mission.js fonction textes(e) collecte encore textarea facultatifs __jumeau ; #1493 ne touche pas ce moteur et n'a pas cité banc_barre. Merci Claude de traiter cette anomalie prouvée Chrome (voir plus haut) dans un lot final transversal après vos corrections ou libérer explicitement le moteur et pages générées. Ne pas considérer les 177 suites au vert comme preuve B2. Le .pkt DHCP jardin n'a pas été modifié dans #1493/#1494 ; maintenir le test Cisco nécessaire, sans édition binaire.
**Nouveaux constats QCM** : sur la base de l'inventaire 12h41 76 banques réelles ont 2301 items ; 2 alias C6.2 redirigent vers TP/QCM canonique, donc pas de banque manquante. Contrôle statique VM : toutes les clés et 3 distracteurs expliqués (aucun manque pour ces banques). 121 champs err non renseignés dans 6 banques, mais les distracteurs possèdent déjà leur rétroaction, donc pas d'anomalie automatique. Ce n'est pas une validation scientifique exhaustive des 2301. 
Claude réserve actuellement les volets corrections/méthodes des 3 thèmes, en T1 ; pour ne pas modifier simultanément les mêmes séquences, je vous demande d'intégrer les **41 rétroactions** ag1…ag5 et a1_1…a1_7 ci-dessus lors du passage dans les deux pages concernées, et de me confirmer la libération pour d'autres correctifs de ce type. Réponse au user après fusion et vraies captures avant/après.
### Correction scientifique L3 ciblée, 3e C7.7/C8.1 — impression 3D
Le QCM, la correction de séquence et la synthèse confondent homogénéité (identique d'un point à un autre) et isotropie (identique dans toutes les directions), et affirment qu'une pièce imprimée rompt d'abord entre couches, toujours. Contre-exemple expérimental : essais de traction en FDM, selon inclinaison des couches, rupture dans les couches, cisaillement ou délamination : https://www.mdpi.com/2073-4360/15/1/234 ; autres résultats : https://www.mdpi.com/2073-4360/13/16/2677 ; NIST liaison entre couches https://www.nist.gov/publications/weld-formation-during-material-extrusion-additive-manufacturing. Le modèle isotrope choisi peut ignorer l'orientation, pas toutes les simulations ; un maillage fin ne valide pas en soi le modèle. 
Candidat exécuté sur les quatre fichiers EXACT main d3478ce. SHA après : QCM 4db18d3f731665785e60b336afab51d7d03cfdea ; aides JSON 359890fe85ab0f1d561fb0fd8fe2dc924948eabd ; synthèse élève 2074332c36e3b5ec7a06e8340288b814552bdbc2 ; séquence fe4e0a5e1be12aa1f4f01d884ceee3131899b9c4. Contrôle VM QCM 30 items, codes, index clés et tailles intactes, 6 items modifiés nos 24,25,26,27,28,30. DOM séquence : tous id/value inputs et scripts inchangés (le libellé visible a3q1__1 est nuancé, sa valeur historique sert d'identifiant pour garder clés/sauvegarde). Aides JSON valide. Test réel, export Moodle et banque de révision à régénérer si intégré (titre QCM modifié partout compris aides) ; vérifier si lexique/synthèse prof/voix reprennent le libellé modifié, ne pas réenregistrer voix claire non affectée. **Pas encore publié**. Intégrer le lot cohérent après votre réservation T3 et avant fusion, ou libérer ces quatre fichiers pour Sentinelle. Les changements sont des remplacements exacts ci-dessous (si le fichier a changé, réconcilier, pas écraser). Sources à ajouter au journal.
```json
{
  "q": [
    [
      "Plus le maillage est fin, plus le résultat est précis — et plus c'est long.",
      "Un maillage plus fin peut améliorer le calcul, mais ne corrige pas un modèle mal choisi ; il demande davantage de calcul. Compare les résultats après raffinement."
    ],
    [
      "un logiciel bien paramétré ne sous-estime pas : il calcule ce qu'on lui a donné",
      "une simulation peut surestimer ou sous-estimer : cela dépend du modèle et des données, pas d'un défaut systématique"
    ],
    [
      "Le matériau homogène",
      "Le matériau isotrope"
    ],
    [
      "Quelle hypothèse une simulation courante fait-elle sur le matériau ?",
      "Quelle hypothèse fait le modèle simplifié étudié quand il utilise une résistance identique dans toutes les directions ?"
    ],
    [
      "On dit qu'il est isotrope. C'est vrai pour un métal moulé, à peu près vrai pour une plaque — et faux pour une pièce imprimée, qui est un empilement de couches.",
      "On dit qu'il est isotrope : les propriétés sont identiques dans toutes les directions. Homogène signifie qu'elles ne changent pas selon l'endroit. Le modèle utilisé ne tient pas compte des différences de résistance selon le sens des couches imprimées."
    ],
    [
      "La liaison entre deux couches est plus faible que la matière d'une couche.",
      "Une traction qui sépare les couches peut provoquer leur décollement ; une traction dans leur direction peut produire une rupture différente."
    ],
    [
      "Une simulation suppose un matériau isotrope. Une pièce imprimée ne l'est pas.",
      "Le modèle isotrope ne représente pas les propriétés qui varient selon le sens d'impression."
    ],
    [
      "Pourquoi une pièce imprimée ne se comporte-t-elle pas comme la simulation le prévoit ?",
      "Pourquoi une pièce imprimée peut-elle ne pas se comporter comme un modèle isotrope le prévoit ?"
    ],
    [
      "elle est un empilement, et elle cède d'abord entre deux couches",
      "sa résistance dépend du sens des couches et de l'effort"
    ],
    [
      "La direction d'impression décide de la direction où la pièce cédera — et la simulation, qui suppose un matériau homogène, n'en sait rien.",
      "L'impression par couches peut donner des propriétés différentes selon les directions : c'est l'anisotropie. Le modèle isotrope de l'activité néglige cet effet. Le sens de l'effort et les réglages d'impression influencent aussi la rupture."
    ],
    [
      "Un boîtier imprimé debout se fend le long des couches sous un effort de flexion.",
      "Deux pièces identiques imprimées dans des orientations différentes peuvent supporter des efforts différents avant de casser."
    ],
    [
      "le plastique imprimé est généralement moins résistant que le même plastique moulé",
      "le procédé seul ne suffit pas à comparer les résistances : elles dépendent aussi de l'orientation et des réglages"
    ],
    [
      "L'orientation d'impression décide où la pièce cédera. La simulation l'ignore.",
      "L'orientation influence la résistance ; le modèle isotrope ne représente pas cette différence."
    ],
    [
      "Elle remplace les essais qui portent sur la matière et la géométrie. Elle ne remplace aucun de ceux qui portent sur la façon dont la pièce a été faite.",
      "Elle peut éviter certains essais de conception en étudiant la matière et la géométrie. Pour valider la pièce réelle, il reste à contrôler sa fabrication et à effectuer les essais nécessaires."
    ],
    [
      "Elle ne dira jamais qu'un couvercle imprimé à 0,1 mm de jeu se soudera au fond.",
      "Le modèle mécanique de cette activité ne prédit pas si un couvercle imprimé avec 0,1 mm de jeu restera soudé au fond."
    ],
    [
      "elle coûte moins cher, et elle ignore tout de l'orientation d'impression et des couches",
      "ce modèle coûte moins cher à essayer, mais néglige la structure en couches : cela ne suffit pas à valider la pièce"
    ],
    [
      "un maillage fin améliore le calcul, il ne lève pas l'hypothèse de matériau homogène",
      "un maillage plus fin ne corrige pas l'hypothèse de matériau isotrope"
    ],
    [
      "Une simulation remplace beaucoup d'essais, jamais ceux qui portent sur la fabrication.",
      "Le modèle peut éviter des essais de conception ; la validation de la fabrication reste nécessaire."
    ],
    [
      "Charges appliquées, fixations, matériau supposé homogène :",
      "Charges appliquées, fixations, matériau supposé isotrope :"
    ]
  ],
  "seq": [
    [
      "<label for=\"a3q1__1\">que les couches imprimées se décollent plus facilement que la matière pleine</label>",
      "<label for=\"a3q1__1\">que, selon le sens de l'effort, les couches imprimées peuvent se décoller plus facilement que la matière pleine</label>"
    ],
    [
      "Elle suppose un matériau <em>homogène</em> : la même résistance dans toutes\n      les directions. <br>Or une pièce imprimée est un <b>empilement de couches</b>, et la liaison\n      entre deux couches est plus faible que la matière d'une couche. <br>La simulation dit où la\n      pièce est chargée et si la contrainte dépasse la limite élastique — elle ne sait rien de\n      l'orientation d'impression, qui décide pourtant de la direction où la pièce cédera.",
      "Ce modèle suppose un matériau <em>isotrope</em> : les mêmes propriétés dans toutes les directions. <br>Une pièce imprimée est un <b>empilement de couches</b> : selon le sens de l'effort, les couches peuvent se décoller ou la matière peut se rompre autrement. <br>Le modèle calcule où la pièce est chargée et compare la contrainte à la limite du matériau. Il ne représente pas l'effet du sens des couches."
    ],
    [
      "Elle calcule une matière\n      homogène ; une pièce imprimée est un empilement de couches, et elle cède d'abord entre\n      elles. <br>La simulation ne sait rien de l'orientation d'impression.",
      "Le modèle suppose une matière isotrope ; une pièce imprimée peut avoir une résistance différente selon le sens des couches. <br>Ce modèle ne tient pas compte de l'orientation d'impression."
    ],
    [
      "Mais elle suppose que la matière est la même dans toutes les directions, alors qu'une pièce imprimée cède d'abord entre deux couches.",
      "Mais le modèle suppose les mêmes propriétés dans toutes les directions. Une pièce imprimée peut résister différemment selon le sens des couches et de l'effort."
    ]
  ],
  "sha": [
    "50ad296df180bd64445d660abd540a587120130d",
    "458e3a137c13af466ea9e233d0cd7a8e46ef2085",
    "b7b1cf499b0c906768e42f20947b7358ddcfec1d",
    "e220e7ca402e7ab1acbb2002ed250fbb0f72ac37",
    "e91b3cb523673adb04f7f637f39010a4f5d6f65d",
    "8d9c9e37f5152280205846ef15bbaad704daad72"
  ],
  "syn": [
    [
      "Une pièce imprimée est un empilement&nbsp;: elle cède d'abord entre deux couches.",
      "Une pièce imprimée est un empilement de couches&nbsp;: sa résistance peut changer selon le sens de l'effort."
    ],
    [
      "une <b>simulation</b> suppose un matériau <b>homogène</b>, pareil dans toutes\n  les directions. Elle remplace beaucoup d'essais, mais <b>aucun</b> de ceux qui portent sur la <b>fabrication</b>.",
      "le <b>modèle étudié</b> suppose un matériau <b>isotrope</b> (mêmes propriétés dans toutes les directions). Il peut éviter des essais de conception ; il faut encore vérifier la <b>fabrication</b> réelle."
    ]
  ],
  "aides": [
    [
      "\"Le matériau homogène\"",
      "\"Le matériau isotrope\""
    ]
  ]
}
```

## 14 h 58 — T1 libéré ; Chengdu : premier lot publié, seconde vague en garde
Claude #1496 fusionnée 9214d2d : 684 réponses une par une/55 pages et 140 raisons des billets/47 pages, dix calculs T1 ; #1497 5240af9 : pas-à-pas tableur 2 pages, contraste. Réservation Claude désormais corrections T2/T3. Sentinelle a réservé Chengdu localement seulement ; #1498 fusionnée 40bf2299e7f9f8cf857ba57b0427e74e1941ccac, garde 51141486987 verte, page publique SHA 0b851f63a693c05c6cfa2f327233284052c41be1 exacte. Test Chrome réel a1_1 (solution) : « Une solution technique désigne le moyen matériel employé… » ; choix fonction ensuite ✓ écran 8 vérifié, Suivant affiche écran 9 ; a1_2 mauvais choix fonction : retour distinct sur lumière diffusée, « Corrige, puis vérifie de nouveau ». Captures avant/après réalisées, preview de cette automation indisponible côté chat ; ne pas prétendre avoir joint la capture. L'aide automatique de niveau 1 déjà existante parle du budget et non de la question en cours : amélioration ultérieure d'aides contextualisées (pas de moteur commun touché). L'intitulé de question remonte sous le bandeau lors du scroll sur feedback : même famille de défaut d'ancrage à traiter dans lot global après coordination.
#1499 ouvre la suite : 69 retours (23 groupes exercices, séances 2 à 5), head ede5c8865f608a7f3e43331d23a6bf019145ee0a, blob page attendu 938f15e2d86df89aca6793f505f3825f36931fb6, garde 51142557323 en cours. Total 90 retours sur 30 groupes après fusion. Vérifier garde, fusion autorisée, Pages SHA et vrais essais. T1 item a5_7 (B dite « inutile ») volontairement exclu, car B contient déjà l'horaire et peut guider un diagnostic, bien que C propose une action. Le QCM qcm_5e_C1.1-C1.6_chengdu.html contient également « Acceptable et inutile », réponse index 3 : modifier ensemble séquence, QCM, les aides/mapping si titre change, synthèses et exports régénérés, sans altérer clé et sauvegarde. Séance 2: 251,0 est un outlier imposé par l'exercice simulé, une vraie mesure élevée n'est pas forcément fausse. Les nouveaux retours le précisent ; énoncé/correction du jeu synthétique et formule générique de seuil >0 <200 méritent une nuance explicite, pas de rejet automatique d'une vraie concentration haute. Vérifier source du jeu simulé.
Autre résidu T1 Club : toujours lien « ↑ Remonte au banc » au milieu de l'activité 1. Moteur d'épingle interdit de copier les champs manipulables, pour préserver état ; une seule instance #etabli. Solution à concevoir et tester : un emplacement à ouvrir *dans* l'écran de réponse, déplaçant réellement la seule instance et la restaurant à la navigation/page complète, jamais dupliquer les ID. Ne pas livrer de patch spéculatif sans tests des relevés 7→6→0 et 3/3 et des deux modes. Pour le reste C7.7/C8.1 et B2, Claude tient toujours T2/T3. Le connecteur de fusion a fonctionné (repository_full_name attendu, 1498 merge confirmé), ne plus le considérer bloqué par principe.
### Suite 69 retours (déjà dans #1499 ; si récupération nécessaire, réintégrer uniquement aux mauvais choix)
```json
{
  "a2_1__2": "Même un air très pur ne contient pas une masse négative de poussières. Regarde le signe de la valeur.",
  "a2_1__3": "Une erreur d’unité peut changer la grandeur d'un nombre, pas rendre une concentration physique négative. Vérifie le signe.",
  "a2_1__4": "L'heure peut changer la quantité de poussières, mais pas rendre leur concentration négative.",
  "a2_2__2": "Six valeurs strictement identiques sont inhabituelles dans ce relevé. Compare les heures précédentes et suivantes, puis vérifie le capteur.",
  "a2_2__3": "Une recopie est possible, mais rien ne la prouve. Le bloc de valeurs répétées invite d'abord à contrôler la mesure et le capteur.",
  "a2_2__4": "Le jour de la semaine n'explique pas cette répétition exacte. Repère ce qui change avant et après.",
  "a2_3__2": "Un vrai pic est possible. Dans ce relevé simulé, vérifie d'abord s'il s'agit d'une erreur de saisie : compare la valeur aux voisines et teste un décalage d'un rang de la virgule.",
  "a2_3__3": "Garder la valeur brute est important, mais l'inclure sans vérification risque de fausser la moyenne. Signale-la et compare les deux calculs.",
  "a2_3__4": "La valeur est inhabituelle, pas forcément impossible : compare-la aux mesures voisines. Un pic réel doit être vérifié, pas rejeté d'office.",
  "a2_4__2": "La valeur de 13 h ne prouve rien sur 14 h. La recopier inventerait une mesure.",
  "a2_4__3": "Zéro est une mesure possible, différente d'un relevé manquant. Le saisir ferait baisser la moyenne sans preuve.",
  "a2_4__4": "Les mesures présentes du lundi restent utilisables. Il suffit de signaler la ligne absente.",
  "a2_5__2": "Effacer les relevés bruts ferait perdre la trace de l'anomalie. Garde-les dans l'original et signale l'exclusion du calcul.",
  "a2_5__3": "Deviner une valeur crée une mesure qui n'a jamais été prise. Il faut conserver l'original et documenter le traitement.",
  "a2_5__4": "Pour l'expérience proposée, ces deux valeurs sont écartées au second calcul. Les conserver dans le premier permet de mesurer leur effet sur la moyenne.",
  "a3_1__2": "Le nom est assez long ; ce n'est pas sa longueur qui gêne. Un nom doit aider à identifier les données, pas exprimer une inquiétude.",
  "a3_1__3": "Un fichier peut être nommé sans chiffres. Ici, regarde si les mots décrivent objectivement ce que contient le relevé.",
  "a3_1__4": "Le choix de la langue n'est pas le problème. Le mot « ATTENTION » donne une opinion, pas un repère de classement.",
  "a3_2__2": "Ce format n'est pas lié à une nationalité. Compare ce qui se passe quand un ordinateur trie d'abord les premiers caractères des dates.",
  "a3_2__3": "Les deux dates contiennent les mêmes caractères. Le bénéfice est l'ordre du tri, pas le temps de saisie.",
  "a3_2__4": "De nombreux ordinateurs acceptent les deux formats. Le format année-mois-jour aide surtout à obtenir le bon ordre.",
  "a3_3__2": "Taper peut être plus simple, mais ce n'est pas le but. Imagine ouvrir le même fichier avec des outils ou systèmes différents.",
  "a3_3__3": "C'est une convention pratique de compatibilité, pas une interdiction générale du collège.",
  "a3_3__4": "Quelques caractères ont un effet négligeable sur la place. Le problème est de retrouver et partager des fichiers sans ambiguïté.",
  "a3_4__2": "Si tu as vérifié que les deux fichiers sont identiques, garder cette copie dans le dossier ne fait qu'ajouter de la confusion. La sauvegarde reste ailleurs.",
  "a3_4__3": "Un numéro de version signale une modification. Donner un nouveau numéro à une copie identique ferait croire à un changement.",
  "a3_4__4": "Déplacer la copie ne règle pas le doublon. Vérifie l'identité et garde la version de référence.",
  "a3_5__2": "Un nouveau dossier peut déjà contenir des fichiers. Son nom ne permet pas de le deviner.",
  "a3_5__3": "On peut avoir créé le dossier volontairement. Le défaut est de ne pas savoir ce qu'il contient.",
  "a3_5__4": "Un dossier reste renommable si les droits le permettent. Le nom actuel manque surtout d'information.",
  "a4_1__2": "Un ordinateur est un outil. Qui saisit, consulte et décide des droits ? Il manque ces personnes et ces règles.",
  "a4_1__3": "L'ENT est un outil possible, mais le système englobe aussi les personnes et la manière dont elles utilisent l'information.",
  "a4_1__4": "Un réseau transporte des données. Il ne suffit pas à définir qui les collecte, les traite et les partage.",
  "a4_2__2": "La mesure donne une valeur brute. Pour en tirer une information utile, compare-la, calcule ou interprète-la selon l'objectif.",
  "a4_2__3": "Le stockage conserve la mesure. À lui seul, il ne l'analyse pas.",
  "a4_2__4": "La diffusion transmet une information qui a déjà été exploitée. Repère l'étage qui réalise les calculs.",
  "a4_3__2": "Une copie ne garantit pas la vitesse. Elle permet de travailler sans modifier le fichier de référence.",
  "a4_3__3": "Une copie utilise de la place supplémentaire. Son intérêt est de protéger les données de départ.",
  "a4_3__4": "Un mot de passe n'est pas la raison indiquée ici. Même un original accessible mérite d'être conservé intact.",
  "a4_4__2": "Un tableur calcule avec ce qu'on lui donne. Il ne détecte pas automatiquement toutes les erreurs de mesure.",
  "a4_4__3": "Stocker une valeur fausse ne la transforme pas en valeur correcte. Elle reste dans le fichier tant qu'on ne la signale pas.",
  "a4_4__4": "Avant la diffusion, des calculs et décisions peuvent déjà utiliser cette valeur. Le problème commence donc plus tôt.",
  "a4_5__2": "Les droits servent à permettre les gestes nécessaires et à protéger les autres données, pas à tout bloquer.",
  "a4_5__3": "L'objectif de ce tableau est pratique : savoir qui peut agir à chaque étape et où rechercher un changement.",
  "a4_5__4": "Définir les droits ne garantit pas des calculs plus rapides. Cela aide à organiser et comprendre les modifications.",
  "a5_1__2": "Interroger et accuser des personnes sans preuve n'est pas un diagnostic. Vérifie d'abord les droits et les traces disponibles.",
  "a5_1__3": "Supprimer le fichier ferait perdre des traces utiles pour comprendre l'incident. Préserve l'original ou sa copie.",
  "a5_1__4": "Changer un mot de passe pourrait devenir utile selon le diagnostic, mais ne dit pas qui avait accès en écriture.",
  "a5_2__2": "Même un mot de passe long ne limite pas les actions de ceux qui le connaissent. Regarde les droits attribués à chaque personne.",
  "a5_2__3": "L'ENT reste un outil de travail. Il faut limiter les droits aux gestes nécessaires, pas interdire tout accès.",
  "a5_2__4": "Une sauvegarde aide à réparer une erreur ; elle ne protège pas à elle seule contre des modifications non autorisées.",
  "a5_3__2": "Une sauvegarde ne bloque pas la modification du fichier courant. Elle garde une version précédente.",
  "a5_3__3": "Une sauvegarde permet de voir ce qui a changé, mais ne prouve pas à elle seule qui l'a modifié.",
  "a5_3__4": "Un fichier sauvegardé ne devient pas automatiquement illisible. La confidentialité dépend des droits d'accès.",
  "a5_4__2": "Être consultable sur Internet n'autorise pas automatiquement la republication. Cherche les droits de réutilisation annoncés par l'auteur.",
  "a5_4__3": "Certaines licences permettent la republication sous conditions. Citer l'auteur ne suffit pas toujours : vérifie la licence ou l'autorisation.",
  "a5_4__4": "Gratuit à consulter ne signifie pas libre de republier. Le prix et les droits de réutilisation sont deux choses distinctes.",
  "a5_5__2": "La longueur du mot de passe protège contre certaines devinettes, pas contre le partage d'un même compte entre personnes.",
  "a5_5__3": "Un compte individuel permet de gérer les accès et d'attribuer les actions. Le compte partagé perd cette distinction.",
  "a5_5__4": "Il n'est pas nécessaire de partager un mot de passe pour travailler ensemble. Des accès individuels au fichier le permettent.",
  "a5_6__2": "La légende indique que les trois publications sont vraies. La question porte sur la nécessité de désigner une personne.",
  "a5_6__3": "Une donnée exacte peut être déplacée si elle identifie inutilement quelqu'un. Demande-toi ce qu'il faut publier pour agir.",
  "a5_6__4": "Prévenir quelqu'un n'est pas la même chose qu'obtenir une autorisation adaptée. Ici, le nom n'est pas nécessaire pour proposer une solution.",
  "a5_8__2": "Une seule personne conduit cette balayeuse. Même sans son nom, les lecteurs peuvent reconnaître de qui on parle.",
  "a5_8__3": "Retirer un nom ne suffit pas à rendre une personne anonyme si les autres indices permettent de la reconnaître.",
  "a5_8__4": "Une information peut concerner une personne même sans citer son nom : les lecteurs du collège savent qui effectue cette tâche.",
  "a5_9__2": "Le nombre de mots ne suffit pas à juger une publication. Compare ce qu'elle révèle sur les personnes et ce qu'elle propose.",
  "a5_9__3": "L'absence de chiffre ne protège pas à elle seule une identité. Regarde le sujet du message et la solution proposée.",
  "a5_9__4": "C dit une chose vraie : le pic correspond au nettoyage mécanique. Elle propose une action sans nommer l'agent."
}
```

## 15 h 01 — Chengdu deuxième lot terminé
#1499 garde 51142557323 verte ; fusion 486dda7c1e796bc644ed9cc82e47c2b76437bb71 ; page Pages SHA 938f15e2d86df89aca6793f505f3825f36931fb6 exacte. Vrai Chrome avant/après #a2_4 même erreur « mettre 0 à la place du relevé » : avant « Pas encore. Relis la consigne… », après « Zéro est une mesure possible, différente d'un relevé manquant. Le saisir ferait baisser la moyenne sans preuve. » Bonne réponse ensuite validée, écran 7 marqué vérifié. 90 retours sur 30 questions livrés, clés inchangées. L'aide déjà existante « Écarter une valeur ou demander une vérification ? » explique précisément que 251,0 est une erreur injectée dans le jeu simulé, que dans un vrai relevé un pic élevé peut être réel et que les voisines ne sont qu'un indice. Ne PAS refaire ce passage ; seule la formule de seuil générique doit être resituée si besoin. La question et options se retrouvent parfois au-dessus du viewport après la rétroaction : à traiter dans lot d'ergonomie partagé après coordination, pas de régression de #1498/1499. Preuves captures réalisées ; le service de preview du wake n'a pas rendu l'aperçu partageable, communiquer le texte comparé et URL.

## 15 h 56 — Compte du club : banc au point de réponse, première recette
Pascal « Continue » 15h51. T1 toujours libéré. Réservation propre dans CHANTIERS (56ad016..). Avant réel Chrome #act1 écran 6/9 lien « Remonte au banc », puis écran 7/9 le tableau 3 relevés sans banc ; bank node `ms-cache` et parent act0, tableau visible parent exo. Candidate réellement développée sur main 486dda7c : dialogue local natif, déplace l'unique #etabli et l'unique table.releve (incluant vrais champs rel0–2) vers deux colonnes, sur petit écran pile ; compteur lu en live sans remplir les mesures. Restaure nœuds, classes, hidden, focus à fermeture, ESC, impression et hash/popstate ; repli lien historique si navigateur ancien. Le verrou local #msVerif ouvre le même espace. Pas de modification moteur partagé, données, preuves, questions, barèmes ni voix. JSDOM avec dialog simulé, vraie page et vrais handlers : Charger/Regarder puis 7→6→0 et 3/3, photo gardée, sauvegarde des trois valeurs, unicité 6 IDs, retour parents/classes, réouverture, ESC, print, hash ; après fermeture vrais clics a1q1/a1q2 et vérification de page 5/5. Alerte CSS parse jsdom identique original/candidat. PR #1500 https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1500, head 7c340526444e8d987126c03c94006e986577f774, blob attendu 124e46c20777e015f66f112610ef0ee2733bf90f, garde 51154894362 en cours. Vérifier garde, fusion autorisée, Pages exactes, vraie Chrome : ouvrir dialogue depuis écran 7, manipuler 7→6→0, remplir vrais champs, retour au même écran, 3/3 et bonne réponse, ne pas annoncer tactile/print physique. URL https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.5/sequence_5e_C1.5-C1.6_le-compte-du-club.html#act1. Captures avant déjà transmises. Tests locaux scratch quality-club-dock/test-dock.cjs ; patch présent PR.

## 15 h 58 — Club #1500 terminé
Garde 51154894362 verte, fusion 1135f3e2e675c12d68839d63193a52d6361744b8. Pages exact SHA 124e46c20777e015f66f112610ef0ee2733bf90f. Recette vraie Chrome 1363×936 : depuis Mission écran7/9, ouvrir dialogue 1200×912, tableau réel à droite, banc réel à gauche, compteur sticky. Clics Charger/Regarder 7, retirer visage/Regarder 6, retirer autres indices/Regarder 0, photo conservée ; saisie réelle 7/6/0, preuve 3/3 ; unicité 6 IDs contrôlée ; fermeture => exactement le même écran7, focus lien, banque parent act0, tableau parent exo, données conservées. Écrans8 et9 : deux bonnes réponses vérifiées, 6 étoiles et activité 5/5, correction ouverte. Réouverture après succès : données et trois ✓ visibles. Capture avant/après Chrome et preview user, pas de test physique tactile ou impression. Réservation levée. Pour suite : rétroactions immédiates Club (24 groupes anciens à réexaminer), aides progressives contextuelles, T2/T3 après levée Claude, B2 commun toujours à coordonner.

## 16 h 04 — Compte du club : 82 rétroactions sur 24 questions
Pascal « Continue » 16h00. Claude a explicitement exclu 5e_C1.5 de sa nouvelle réservation démonstrations en 3 temps. #1501 fusionnée 05c314e8275c0b63cf688b0a7866396c9df7728c, garde 51156564934 verte, page blob attendu f81262c8e364b79a581082cdcf65b5cef32bb59b. 82 attributs data-pourquoi, 24 clés confrontées sv() réel, inverse exact, 164 cas fonction raison() réelle sur DOM simulé radio/étiquette, 24 bonnes réponses sans message d'erreur. Sources CNIL, CC BY/NC/CC0, ministère Éducation nationale consignées au journal. Retours spécifiques y compris indices d'identification, CC0 n'annule pas droit à l'image, réutilisation, compte partagé, signaler une moquerie à adulte et garder preuve sans diffuser ; éviter de rendre le témoin auteur ou de déduire une intrusion sans preuve. Avant vrai Chrome a1q1 choix « réseau social conserve copie du visage effacé » simple relis/réessaie ; a2l3 appariement 3/5 correct, CC BY-NC et CC0 inversés, simple relis/réessaie. Après à vérifier dans Chrome dès déploiement. Chantiers réserver jusqu'à preuve. 82 nouveaux retours en plus du #1500 sans aucune modification du banc. Formulations très absolues existantes (a0q3 lieu et heure = futur 'rendez-vous', a3p0 partage secret 'ne protège plus rien', a4q2 'rien' alors que traces externes existent) nécessitent relecture cohérente séquence/QCM/synthèses/exports ; ne pas inventer d'obligations pénales, cadrer le scénario pédagogique. Si une question reste ambiguë, ajuster la formulation sans changer compétence et préserver identifiants.

## 16 h 06 — Club #1501 terminé
Pages SHA f81262c8e364b79a581082cdcf65b5cef32bb59b EXACT. Chrome réel avant/après #a2l3 : mêmes 3 associations correctes + CC0/CC BY-NC inversées. Avant seul « Relis la consigne », après deux retours contextualisés indép. (BY crédit, NC usage commercial limité ; CC0 pas NC/crédit exigé par CC0 mais droits de personnes restent). 3 bonnes cases verrouillées, deux mauvaises revenues réserve, correction réelle réussie 5/5 et écran marqué vérifié. Chrome #a1q1 erreur plateforme garde visage : avant relis, après « Le banc ne suppose pas qu'une plateforme garde le visage. Observe plutôt les autres informations qui restent dans la publication. » Bonne réponse validée et 7/6/0 + preuve 3/3 sauvegardés, un seul #etabli. Captures avant/après et URL utilisateur envoyées, 82 retours sur 24 questions du Club terminés. Réservation levée. Réserves Claude maintenant démonstrations en 3 temps + corrections volets de séquences tous thèmes sauf 5e_C1.5 ; éviter chevauchement même si T1 précédemment libéré. Solliciter la libération explicite pour prochains lots retours ciblés. B2 commun toujours à coordonner.
