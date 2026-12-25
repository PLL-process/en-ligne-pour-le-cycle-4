# Rapport de tests — 4e_C7.7 « Le support du capteur »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Cette page est la sortie de la dernière exécution, recopiée telle quelle —
les scripts et le jeu de réponses sont dans ce dossier, on peut tout rejouer.

```bash
node tests_4e_C7.7_sequence.mjs "$PWD/sequence_4e_C7.7_support-du-capteur.html" 4e reponses_4e_C7.7.json
node tests_4e_C7.7_qcm.mjs      "$PWD/qcm_4e_C7.7_support-du-capteur.html" 4e_C7.7 4e_C4.3 sequence_4e_C7.7_support-du-capteur.html
```

---

## 1. Séquence — **38 / 38**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ aucun verrou ouvert à l’ouverture de la page
✅ un seul atelier dans la page
✅ aucun identifiant en double
✅ « quatre supports » : 2 moyen(s) capable(s) — lu 2
✅ « quatre supports » : seconde jauge à 2 — lu 2
✅ « quatre supports » : ce sont les bons — Découpe laser CO₂ (plaque à plat) · Fraiseuse numérique 3 axes (fraise Ø 3 mm)
✅ « quatre supports » : la colonne d’état dit exactement cela — epaisseur:✔ tol:✔ traversant:✔
✅ « quatre supports » : le verdict le dit — 2 moyen(s) savent la produire : Découpe laser CO₂ (plaque à plat) · Fraiseuse nu
✅ « quatre supports » : le verrou evalue s’ouvre
✅ « trente supports » : 2 moyen(s) capable(s) — lu 2
✅ « trente supports » : seconde jauge à 1 — lu 1
✅ « trente supports » : ce sont les bons — Découpe laser CO₂ (plaque à plat) · Fraiseuse numérique 3 axes (fraise Ø 3 mm)
✅ « trente supports » : le verdict le dit — Mais pour 30 pièces, 1 d'entre eux dépassent les 3 h de machine disponibles : Fr
✅ « trente supports » : le verrou quantite s’ouvre
✅ bandeau de durée présent — ⏱ 2 séances de 55 min
✅ le bandeau annonce plus de temps que les activités n’en demandent — 110 contre 95
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ consigne de sécurité d’atelier présente
✅ le secteur est explicitement écarté
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ la formulation officielle est recopiée — Choisir les moyens et produire la forme 
✅ le code d’appui est cité — 4e_C4.3
✅ activité 0 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 1 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 2 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 3 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 4 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ le verrou fermé refuse la validation — 🔒 Change d'abord la quantité sur l'atelier (le menu « Nombr
✅ une réponse fausse est refusée — 🟡 4/5 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a3j = Je retiens ce moyen parce que son domaine contient la pièce à produire, et parce que le temps machine dont nous disposons avant la date le permet pour la série demandée. Je dis aussi ce que la machine fera de mon dessin, et ce que j'ai corrigé pour cela.
✅ l’état de l’atelier survit au rechargement — qte = 30
✅ les verrous survivent au rechargement
✅ le tableau est reconstruit au rechargement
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
✅ 20 questions sur 4e_C7.7 — {"4e_C7.7":20,"4e_C4.3":10}
✅ 10 questions sur 4e_C4.3 — {"4e_C7.7":20,"4e_C4.3":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 0.1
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
✅ le lien vers la séquence pointe le bon fichier — sequence_4e_C7.7_support-du-capteur.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Ce que ces tests ont attrapé pendant la fabrication

* **la colonne d'état des cotes ne disait rien.** Elle affichait un point sur presque
  toutes les lignes, parce qu'elle se lisait « au moins un moyen bloque » — une information vraie
  et inutilisable. Elle se lit désormais pour le moyen que le cahier des charges a déjà retenu,
  ou, à défaut, pour l'ensemble de l'atelier ;
* **un distracteur du jeu de réponses ne correspondait pas à la page.** Le fichier d'attendus
  portait « seuls ses coins sont adoucis » quand la séquence écrivait « seuls les coins ». Le
  test a refusé de continuer plutôt que de valider approximativement — c'est exactement ce qu'on
  lui demande.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur les valeurs elles-mêmes**. Elles sont cohérentes entre elles et
  calculées par `moyens.py` ; ce sont des ordres de grandeur d'atelier, pas des fiches
  constructeur. La version 🅰 les remplace par des temps et des mesures réels, et l'écart se
  commente.
* Ils ne prouvent **rien sur une pièce réellement produite** : l'atelier simule. Ce sont les
  pièces sorties de la machine, mesurées au pied à coulisse, qui font foi.
* Ils ne prouvent rien sur la **qualité des phrases rédigées** : le vérificateur compte des
  caractères. C'est écrit dans la page, à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait ce
  qu'elle annonce, pas qu'un élève apprend.

## Reprise du 04/11/2026 — la séquence passe à deux séances à onglets (vague C7 de la règle d'or n°311)

Découpage, volet « 📖 Rappel » et clôture complétée : voir la fiche pédagogique.

- `node tests_regle_311_4e_C7.7.mjs` : 16 / 16 « l'outil suit la séance » (un seul nœud ; à sa place à la séance 1 ; juste après l'en-tête à la séance 2, état gardé ; onglets et en-tête dans le premier écran à 1280 px ; retour à sa place ; rechargement ; sans JavaScript, à sa place), relais 8 / 8, banc commun **34 / 34**.
- `tests_4e_C7.7_sequence.mjs` : **38 / 38**, avant comme après (le banc ouvre la séance qui porte chaque champ, comme l'élève) ; `tests_4e_C7.7_qcm.mjs` : **32 / 32**.
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- `banc_papier.py` : une fiche par séance (deux fiches), aucun texte pâle, aucun champ d'écran imprimé.
- Sorties inchangées : `controle_impression`, `controle_impression_papier`, `controle_verrous`, `controle_hors_ligne`,
  `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_hierarchie`, `controle_unites`,
  `controle_sigles`, `controle_navigation_seances` ; `verif_regles_audit.py` : autant de ✘ qu'avant, aucun nouveau.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle. Non fait : le lexique par séance.

## 10/11/2026 — V2 de la boucle d'audit (4e) : gabarit commun (n°306), groupes de boutons radio (n°300), grilles

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` ; mode essentiel (n°29), bandeau des tâches
(n°30), versions étayées `etayage_sequence_4e_C7.7_….json` (n°31), `aria-label` des zones de texte (n°34). Les questions
qui partagent leurs réponses se lisent en grille (`_outils/grilles_radio.py` : 2 grille(s), 7 questions) — les
réponses une fois, lettrées ; chaque question, une rangée de lettres.

Les bancs n'ont pas changé de questions : shim `_groupesRadio(page)` en tête de `tests_4e_C7.7_sequence.mjs`.

Exécuté le 10/11/2026 (Chromium Playwright, session cloud) : `tests_4e_C7.7_sequence.mjs` **38 / 38** ; `tests_4e_C7.7_qcm.mjs`
**32 / 32** ; `tests_regle_311_4e_C7.7.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 4e_C7.7`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_rapports_tests`, `controle_licence` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_4e_2026-11-10/`. Non exécuté : vrai téléphone, Firefox, Safari, impression réelle.

## Révision du 15/11/2026 (ligne 44 du suivi) — places, aération, mode mission

10 groupes mélangés ; le Bonus se replie ; l'aération passe de 19 écarts à 0 ; la correction de l'activité 2 réfute aussi
« allonger la fente à 23 mm ». Le mode mission reçoit 21 pourquoi, 7 indices et une réponse de trop dans chacune des deux
grilles (`mission_4e_C7.7.json`).

- `node tests_4e_C7.7_sequence.mjs "$PWD/sequence_4e_C7.7_support-du-capteur.html" 4e reponses_4e_C7.7.json` : **38 / 38**.
- `node tests_4e_C7.7_qcm.mjs "$PWD/qcm_4e_C7.7_support-du-capteur.html" 4e_C7.7 4e_C4.3 sequence_4e_C7.7_support-du-capteur.html` : **32 / 32**.
- `node tests_regle_311_4e_C7.7.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0. `controle_impression_papier.py` : à jour.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_4e_C7.7_sequence.mjs "$PWD/sequence_4e_C7.7_support-du-capteur.html" 4e reponses_4e_C7.7.json` : **43 / 43**
  (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des contre-exemples,
  aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_4e_C7.7_qcm.mjs "$PWD/qcm_4e_C7.7_support-du-capteur.html" 4e_C7.7 4e_C4.3 sequence_4e_C7.7_support-du-capteur.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, chaque
  document un `doc_` du lot présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier`
  à jour de `moyens.py`).
- `node tests_regle_311_4e_C7.7.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 0 écart. `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; les
  deux documents regardés à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides) : verts ;
  `verif_regles_audit.py`, `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C7.7_sequence.mjs →  43 / 43
- tests_regle_311_4e_C7.7.mjs →  ══ 4e_C7.7 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 3 notion(s) — PMMA, domaine, dégagement d'angle ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 2 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 19 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **78 gras dans le fil du texte.** 61 gardés, dont 39 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **16 retirés** (le mot reste, la balise part) : « infabricable ici », « chlorure d'hydrogène », « On ne regarde pas le faisceau », « très basse tension », « secteur », « changer la quantité », « Elles ne sont pas notées et ne… », « L'atelier du collège : cinq moyens, un… », « Tu ne la modifies pas », « Ils ne donnent pas la même pièce. », « le même », « le même », « Le dessin est ce qu'on a demandé,… », « le même », « le même », « le même ».
- **4 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 4 vigilances (« aucun gant », « ne regarde pas », « ne la modifies pas », « ne donnent pas »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 8 lignes) ; décrire (ouverture, 2 lignes) ; relever (s2, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
