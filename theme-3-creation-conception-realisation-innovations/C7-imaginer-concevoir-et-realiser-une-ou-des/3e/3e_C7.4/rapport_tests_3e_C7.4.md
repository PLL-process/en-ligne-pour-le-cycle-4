# Rapport de tests — 3e_C7.4 « La station doit tenir 72 heures sans secteur »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Les scripts sont dans ce dossier : on peut les rejouer, et cette page est la
sortie de la dernière exécution, recopiée telle quelle.


> **Correction du 31/08/2026 — le verrou expérientiel s'ouvrait en partie au chargement.**
> `_outils/controle_verrous.mjs`, écrit ce jour-là, ouvre chaque séquence du dépôt dans un
> navigateur **neuf** et lit `window.__exp` juste après le chargement. Cette page en portait
> déjà `stock` et la source sélectionnée par défaut dans `src` **avant tout geste** : la fonction d'affichage du banc était appelée à
> l'initialisation, et elle enregistrait ce qu'elle affichait. Le verrou « les cinq sources » n'en réclamait donc plus que quatre. La fonction ne trace plus que
> sur un geste ; vérifié après correction : `__exp` est **vide** à l'ouverture, et le verrou
> s'ouvre normalement dès les manipulations réelles (règles d'or n°226 et n°265).
> **Découpage du 24/10/2026 — trois séances de 55 min au lieu de deux de 90.** La séquence se fait
> désormais en une heure de cours par semaine : séance 1 = activités 0 et 1 (45 min), séance 2 =
> activités 2 et 3 (55 min), séance 3 = activité 4 et REFAIRE (50 min), puis la clôture. Aucune
> activité n'est coupée ni raccourcie. Le banc de la séquence le vérifie (bandeau, trois en-têtes
> dans l'ordre, minutes par séance, clôture à la seule séance 3, boutons et liens de séance,
> 390 px sans défilement horizontal) et recharge la page sur une sauvegarde écrite au format de
> l'ancienne page : chaque réponse revient à sa place. Le QCM n'a pas changé ; son banc a été rejoué.

```bash
node tests_3e_C7.4_sequence.mjs "$PWD/sequence_3e_C7.4_energie-de-la-station.html" 3e reponses_3e_C7.4.json
node tests_3e_C7.4_qcm.mjs      "$PWD/qcm_3e_C7.4_energie-de-la-station.html" 3e_C7.4 3e_C3.2 sequence_3e_C7.4_energie-de-la-station.html
python3 energie.py          # recalcule toutes les valeurs du banc
```

---

## 1. Séquence — **54 / 54**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ le total du jour est juste — 6,04 Wh
✅ autant de lignes que de consommateurs — 7
✅ pile 9 V : énergie stockée 4,95 Wh — 4,95 Wh
✅ pile 9 V : rendement 56 % (5 V ÷ 9 V) — 56 %
✅ pile 9 V : énergie utile 2,8 Wh — 2,8 Wh
✅ pile 9 V : autonomie annoncée — 🔋 Autonomie : 11 heures  (2,8 Wh utiles ÷ 6,04 Wh par jour)
✅ 4 AA : rendement 83 % (5 V ÷ 6 V) — 83 %
✅ accu : énergie utile 9,4 Wh — 9,4 Wh
✅ secteur : autonomie illimitée — ⚡ Autonomie illimitée — tant qu'il y a du réseau.
✅ panneau : le verdict raisonne en Wh PAR JOUR — 3,7 Wh PAR JOUR
✅ panneau 1 W : il ne suffit pas — ☁ Il récolte 3,7 Wh par jour pour 6,04 consommés : il NE SUFFIT PAS. Il en manque 2,34 Wh chaqu
✅ éteindre la carte fait chuter le total — 6,04 Wh → 0,64 Wh
✅ la ligne éteinte est barrée
✅ la barre donne la part exacte de la carte — 89.404
✅ verrou des cinq sources ouvert
✅ verrou « un consommateur éteint » ouvert
✅ bandeau de durée présent — ⏱ 3 séances de 55 min
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ encadré de sécurité TBT présent
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ bandeau : 3 séances de 55 min — ⏱ 3 séances de 55 min
✅ le bandeau de durée a un title et un aria-label
✅ trois en-têtes de séance, dans l’ordre — seance-1,seance-2,seance-3
✅ seance-1 : 45 min d’activités annoncées, au plus 55 — 45 min — 🖐️ Activité 0 + 🔢 Activité 1
✅ seance-2 : 55 min d’activités annoncées, au plus 55 — 55 min — ☀ Activité 2 + ♻️ Activité 3
✅ seance-3 : 50 min d’activités annoncées, au plus 55 — 50 min — ✍️ Activité 4 + 🔄 REFAIRE
✅ aucune activité avant la séance 1, et 150 min en tout
✅ clôture à la dernière séance seulement : Bonus → Bilan → QCM — Bonus → Bilan → QCM
✅ un bouton vers la séance suivante au bas des séances 1 et 2 — #seance-2,#seance-3
✅ des liens vers les trois séances sous le titre — #seance-1,#seance-2,#seance-3
✅ chaque lien « banc » mène à un banc qui existe
✅ à 390 px, le bouton ➡ mène à la séance 2 — haut à 60 px
✅ à 390 px, le bouton ➡ mène à la séance 3 — haut à 60 px
✅ à 390 px, aucun défilement horizontal — 390
✅ verrou eteint ouvert après les gestes exigés
✅ verrou srcAll ouvert après les gestes exigés
✅ activité 0 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 1 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 2 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 3 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 4 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 5 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ un relevé approximatif est refusé (18) — 🟡 4/5 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a3piles = 788
✅ les verrous survivent au rechargement
✅ ancienne sauvegarde : la page se recharge sans erreur JS
✅ ancienne sauvegarde : chaque réponse revient à sa place, séance 3 comprise — hyp=Un panneau sol · src=Accu Li-ion 18 · a1besoin=18,12 · a3piles=788 · a4avis=Source normale · reinv=Sur l’îlet, il
✅ ancienne sauvegarde : l’idée de départ est rappelée au bilan
✅ ancienne sauvegarde : les verrous sont conservés
```

## 2. QCM — **32 / 32**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ 30 questions — 30
✅ 4 options par question
✅ 3 réfutations par question
✅ la bonne réponse n’a pas de réfutation
✅ tous les champs du gabarit remplis
✅ aucune image héritée du lot voisin
✅ 30 notions distinctes — 30
✅ 20 questions sur 3e_C7.4 — {"3e_C7.4":20,"3e_C3.2":10}
✅ 10 questions sur 3e_C3.2 — {"3e_C7.4":20,"3e_C3.2":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 2.2
✅ une bonne réponse est déclarée correcte
✅ la correction déplie les trois réfutations
✅ la correction porte un « À retenir »
✅ une mauvaise réponse est déclarée incorrecte
✅ valider sans réponse n’ouvre aucune boîte modale
✅ valider sans réponse annonce et ne valide pas encore — Tu n'as choisi aucune réponse : elle comptera comme non répondue. — clique une seconde fois pour confirmer.
✅ le second clic valide bien
✅ « recommencer » n’ouvre aucune boîte modale
✅ « recommencer » demande confirmation sans rien effacer — 30
✅ le second clic remet bien à zéro — 0
✅ le mode « marquées » vide n’ouvre aucune boîte modale
✅ il affiche un bandeau à la place — Aucune question marquée « à revoir ». Utilise le bouton 🔖 sur une question.
✅ 30 bonnes réponses donnent 100 % — 100 %
✅ la note affichée est 20/20 — 20,0 /20
✅ le lien vers la séquence pointe le bon fichier — sequence_3e_C7.4_energie-de-la-station.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Les valeurs du banc — recalculées, pas recopiées

Consommation du montage : **6,04 Wh par jour**.

```
6.04 Wh/jour
   Carte Arduino UNO                45 mA ×     24 h =  5.400 Wh  (89.4 %)
   Buzzer d'alerte                  30 mA ×      2 h =  0.300 Wh  ( 5.0 %)
   Anémomètre à impulsions           1 mA ×     24 h =  0.120 Wh  ( 2.0 %)
   Girouette                         1 mA ×     24 h =  0.120 Wh  ( 2.0 %)
   DEL indicatrice                  10 mA ×      2 h =  0.100 Wh  ( 1.7 %)
   autonomies :
      Pile 9 V alcaline                  0.46 jour(s) = 11 h
      4 piles AA alcalines               2.07 jour(s) = 50 h
      Accu Li-ion 18650 rechargeable     1.56 jour(s) = 37 h
      Secteur — adaptateur USB scellé    illimitée tant qu'il y a du réseau
      Panneau solaire 1 W crête + accu   NE SUFFIT PAS (3.7 Wh récoltés pour 6.04 consommés)
```

Le rendement d'un régulateur linéaire vaut V<sub>sortie</sub> ÷ V<sub>entrée</sub> : 56 % pour
la pile 9 V, 83 % pour les quatre piles AA. Ce n'est pas un réglage, c'est de la physique.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur le matériel réel** : le banc calcule à partir de valeurs
  constructeur usuelles. La version 🅰 mesure au multimètre, et ce sont ces mesures qui font foi.
* Ils ne prouvent rien sur la **qualité des justifications rédigées** : le vérificateur compte
  des caractères et des lignes. C'est écrit dans la page, à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait ce
  qu'elle annonce, pas qu'un élève apprend.

## Reprise du 04/11/2026 — les séances passent à onglets (vague de la règle d'or n°311)

Découpage gardé (activités 0 et 1 | activités 2 et 3 | activité 4 et REFAIRE, puis la clôture) ; ouverture repliée dans le volet « 📖 Rappel » dès la séance 2. Voir la fiche pédagogique.

- `node tests_regle_311_3e_C7.4.mjs` : l'outil suit la séance 14 / 14, ligne de sécurité 2 / 2, relais 8 / 8, banc commun **34 / 34**.
- `tests_3e_C7.4_sequence.mjs` : **54 / 54**, comme avant ; le banc ouvre l'onglet avant d'agir. `tests_3e_C7.4_qcm.mjs` : 32 / 32.

Contrôles du dépôt, sur ce dossier ou sur tout le dépôt : `controle_squelette` 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement ; `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`, `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_navigation_seances`, `controle_hierarchie`, `controle_unites`, `controle_sigles`, `controle_impression_papier` : verts. `banc_papier.py` : une séance par fiche, 0 texte pâle, 0 champ d'écran imprimé. `verif_regles_audit.py` : les mêmes ✘ qu'avant, hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 08/11/2026 — V2 de la boucle d'audit : gabarit commun (n°306) et groupes de boutons radio (n°300)

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` qui porte sa valeur ; bouton « mode essentiel »
(n°29), bandeau des tâches (n°30), versions étayées `etayage_sequence_3e_C7.4_….json` (n°31), `aria-label` sur les zones de
texte (n°34). Les listes d'interface (`data-interface` : commandes du simulateur, ports de l'établi) restent des menus.

Les bancs n'ont pas changé de questions : un shim `_groupesRadio(page)` en tête de `tests_3e_C7.4_sequence.mjs` fait
porter `selectOption` / `fill` / `inputValue` sur le groupe (valeur ou libellé, `{index}` accepté), comme sur l'ancienne
liste.

Exécuté le 08/11/2026 (Chromium Playwright, session cloud) : `tests_3e_C7.4_sequence.mjs` **54 / 54** ; `tests_3e_C7.4_qcm.mjs`
**32 / 32** ; `tests_regle_311_3e_C7.4.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** sur la page ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 3e_C7.4`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_verrous`, `controle_rapports_tests` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_3e_2026-11-08/`. Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 15/11/2026 — Révision des trois thèmes (ligne 33 du suivi)

Les cinq questions qui partageaient leurs réponses (le coût de chaque source) forment une grille lettrée
(`grilles_radio.py`) ; les autres groupes mélangent leurs propositions (`melanger_propositions.py` : la bonne réponse était
12 fois sur 16 la première). Le pourquoi de chaque erreur est posé pour le mode mission (`mission_3e_C7.4.json`).

Le banc de la séquence échouait sur `main` à 53 / 54 : depuis l'étape 2 de l'audit externe (commit 5430743), la page ne
dit plus « validée » pour une réponse libre (activité 5). Il suit maintenant la page.

```
node tests_3e_C7.4_sequence.mjs "$PWD/sequence_3e_C7.4_energie-de-la-station.html" 3e reponses_3e_C7.4.json   →  54 / 54
node tests_3e_C7.4_qcm.mjs "$PWD/qcm_3e_C7.4_energie-de-la-station.html" 3e_C7.4 3e_C3.2 sequence_3e_C7.4_energie-de-la-station.html   →  32 / 32
node tests_regle_311_3e_C7.4.mjs   →  34 / 34
```


## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_3e_C7.4_sequence.mjs "$PWD/sequence_3e_C7.4_energie-de-la-station.html" 3e reponses_3e_C7.4.json` : **59 / 59**
  (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des contre-exemples,
  aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_3e_C7.4_qcm.mjs "$PWD/qcm_3e_C7.4_energie-de-la-station.html" 3e_C7.4 3e_C3.2 sequence_3e_C7.4_energie-de-la-station.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, chaque
  document un `doc_` du lot présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier`
  à jour de `energie.py`).
- `node tests_regle_311_3e_C7.4.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 0 écart. `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; les
  deux documents regardés à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides) : verts ;
  `verif_regles_audit.py`, `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C7.4_sequence.mjs (page, 3e, reponses_3e_C7.4.json) → 59 / 59
- tests_regle_311_3e_C7.4.mjs → ══ 3e_C7.4 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 4 notion(s) — accu, autonome, dimensionner, secteur ; 1 vigilance(s) ; 1 lien(s) logique(s) ; 5 verbe(s) de consigne ; 3 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 17 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **91 gras dans le fil du texte.** 75 gardés, dont 38 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **16 retirés** (le mot reste, la balise part) : « le jour où elle sert », « le réseau électrique tombe », « jusqu'au bout », « très basse tension », « Côté élève, il n'y a que du… », « dehors, en Martinique », « Elles ne sont pas notées et ne… », « Compare les deux, puis passe les cinq… », « le même », « le même », « même station », « le même », « chaleur », « le même », « le même », « le même ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« que du 5 V ») ; 1 verbe de consigne (« Compare »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 13 lignes) ; décrire (s3, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 27/12/2026 : illustration de la situation déclenchante

Pascal valide le nouveau visuel après comparaison avec l'ancien. Modification limitée à la figure initiale : nouvelle image originale générée par IA (ChatGPT), texte alternatif et légende alignés sur l'image et le scénario. L'original Canva reste intact dans le dossier. Pas de modification des exercices, chiffres, réponses, barèmes, modèle de simulation, films ou voix.

- Contrôle exécuté sur la source exacte de main : restauration du fragment initial donne la page originale à l'identique ; les 19 scripts inline sont identiques ; sur 253 attributs src/href/poster/id, un seul diff (src de cette figure).
- Image PNG décodée et inspectée à 1 536 × 1 024, SHA256 `91b4efe9c62108ac3056f3ed08bf2baaf847d75757ef7342ea9f92304ce24892` ; source Canva préservée. Le coffre est fermé, aucun panneau ni batterie visible : pas de révélation de la solution énergétique.
- Le service worker lit les références littérales src du HTML lors de la sauvegarde d'une séquence ; le nouveau chemin est local. La liste complémentaire hors ligne reste inchangée, aucun moteur commun modifié.
- Contrôles non exécutés avant publication : navigateur élève complet (binaire local indisponible), bancs Playwright historiques et simulation réelle de coupure réseau. La recette de publication sera vérifiée séparément.
