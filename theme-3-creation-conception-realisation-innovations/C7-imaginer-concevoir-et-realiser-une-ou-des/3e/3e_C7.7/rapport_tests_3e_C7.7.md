# Rapport de tests — 3e_C7.7 « Produire le boîtier »

> **Correction du 11/12/2026 (audit du 10/12, constat C13).** Le boîtier (≈ 455 g de PETG) ne s'imprime pas en 55 min : `moyens.py` lui donne une vingtaine d'heures (1 p. : 20 h 15 · 12 p. : 240 h 15, pour 24 h de machine par semaine) ; la séquence, le QCM et les synthèses suivent. Bancs rejoués : séquence **82 / 82**, QCM **35 / 35**, relais n°311 **34 / 34** ; atelier rejoué dans le navigateur à 390 et 1 280 px, à 1 puis 12 pièces. Les sorties recopiées plus bas datent des exécutions précédentes.

> **Révision du 15/11/2026.** Grilles avec une réponse de trop, places mélangées, deux bonnes réponses raccourcies, piqûre de rappel et Bonus repliés, aération, n°304. Bancs : séquence **77 / 77** (76 / 77 avant : la page ne dit plus « validée » pour une réponse libre, le banc la suit), QCM **32 / 32**, n°311 **34 / 34**. Mode mission (`banc_generique.mjs`) : 31 écrans, 34 / 34 pourquoi, aucun refus.

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Cette page est la sortie de la dernière exécution, recopiée telle quelle —
les scripts et le jeu de réponses sont dans ce dossier, on peut tout rejouer.

```bash
node tests_3e_C7.7_sequence.mjs "$PWD/sequence_3e_C7.7_produire-le-boitier.html" 3e reponses_3e_C7.7.json
node tests_3e_C7.7_qcm.mjs      "$PWD/qcm_3e_C7.7_produire-le-boitier.html" 3e_C7.7 3e_C8.1 sequence_3e_C7.7_produire-le-boitier.html
```

---

## 1. Séquence — **77 / 77**

Rejoué le 24/10/2026 après le redécoupage en **quatre séances de 55 min** (une heure de cours par semaine) : le banc vérifie désormais le bandeau « 4 séances de 55 min », les quatre en-têtes de séance, les minutes de chaque séance (50, 50, 35, 25 — chacune au plus 55, total 160, plus les 10 min de service), le bouton de fin de chaque séance, les liens du haut de page, la vérification de la première partie de l'activité 1, la relecture d'une sauvegarde faite avec l'ancien découpage, et, à 390 px, l'absence de défilement horizontal, chaque séance atteinte, le passage d'une séance à la suivante et la reprise après rechargement.

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ aucun verrou ouvert à l’ouverture de la page
✅ un seul atelier dans la page
✅ aucun identifiant en double
✅ les cotes sont écrites à la française — 2,9 70,0 0,3 0,1 0,0
✅ « le dessin tel qu'il sort de la modélisation » : 0 moyen(s) capable(s) — lu 0
✅ « le dessin tel qu'il sort de la modélisation » : seconde jauge à 0 — lu 0
✅ « le dessin tel qu'il sort de la modélisation » : ce sont les bons
✅ « le dessin tel qu'il sort de la modélisation » : la colonne d’état dit exactement cela — epaisseur:✔ surplomb:✘ res_z:✘ tol:✘ r_int:✔
✅ « le dessin tel qu'il sort de la modélisation » : le verdict le dit — Aucun moyen de l'atelier ne sait produire cette forme. Ce n'est pas une panne : 
✅ « le dessin tel qu'il sort de la modélisation » : le verrou zero s’ouvre
✅ « la casquette seule corrigée » : 0 moyen(s) capable(s) — lu 0
✅ « la casquette seule corrigée » : seconde jauge à 0 — lu 0
✅ « la casquette seule corrigée » : ce sont les bons
✅ « la casquette seule corrigée » : la colonne d’état dit exactement cela — epaisseur:✔ surplomb:✔ res_z:✘ tol:✘ r_int:✔
✅ « les deux premières corrigées » : 0 moyen(s) capable(s) — lu 0
✅ « les deux premières corrigées » : seconde jauge à 0 — lu 0
✅ « les deux premières corrigées » : ce sont les bons
✅ « les deux premières corrigées » : la colonne d’état dit exactement cela — epaisseur:✔ surplomb:✔ res_z:✔ tol:✘ r_int:✔
✅ « les trois corrections » : 1 moyen(s) capable(s) — lu 1
✅ « les trois corrections » : seconde jauge à 0 — lu 0
✅ « les trois corrections » : ce sont les bons — Impression 3D (dépôt de fil, buse 0,4 mm, couche 0,2 mm)
✅ « les trois corrections » : la colonne d’état dit exactement cela — epaisseur:✔ surplomb:✔ res_z:✔ tol:✔ r_int:✔
✅ « les trois corrections » : le verdict le dit — 1 moyen(s) savent la produire : Impression 3D (dépôt de fil, buse 0,4 mm, couche
✅ « les trois corrections » : le verrou unSeul s’ouvre
✅ « les trois, plus deux cotes touchées sans nécessité » : 1 moyen(s) capable(s) — lu 1
✅ « les trois, plus deux cotes touchées sans nécessité » : seconde jauge à 2 — lu 2
✅ « les trois, plus deux cotes touchées sans nécessité » : ce sont les bons — Impression 3D (dépôt de fil, buse 0,4 mm, couche 0,2 mm)
✅ « les trois, plus deux cotes touchées sans nécessité » : le verdict le dit — 2 cote(s) modifiée(s) sans nécessité : Paroi étanche de 2,9 mm · Angles internes
✅ bandeau de durée présent — ⏱ 4 séances de 55 min
✅ le bandeau annonce plus de temps que les activités n’en demandent — 220 contre 160
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ consigne de sécurité d’atelier présente
✅ le secteur est explicitement écarté
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ la formulation officielle est recopiée — Choisir les moyens et produire la forme 
✅ le code d’appui est cité — 3e_C8.1
✅ activité 0 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 1 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 2 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 3 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 4 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ le verrou fermé refuse la validation — 🔒 Amène d'abord l'atelier à retenir UN moyen, en corrigeant
✅ une réponse fausse est refusée — 🟡 5/6 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a3j = Je retiens ce moyen parce que son domaine contient la pièce à produire, et parce que le temps machine dont nous disposons avant la date le permet pour la série demandée. Je dis aussi ce que la machine fera de mon dessin, et ce que j'ai corrigé pour cela. Je retiens ce moyen parce que son domaine contient la pièce à produire, et parce que le temps machine dont nous disposons avant la date le permet pour la série demandée. Je dis aussi ce que la machine fera de mon dessin, et ce que j'ai corrigé pour cela.
✅ l’état de l’atelier survit au rechargement — tr_surplomb = 45
✅ les verrous survivent au rechargement
✅ le tableau est reconstruit au rechargement
✅ le bandeau annonce « 4 séances de 55 min » — ⏱ 4 séances de 55 min
✅ activités + 10 min de service (lancement, transitions, bilan) tiennent dans les séances annoncées — 160 + 10 pour 4 × 55 = 220
✅ 4 en-têtes de séance, dans l’ordre — seance-1 seance-2 seance-3 seance-4
✅ séance 1 : 50 min d’activités annoncées, au plus 55 — 25 + 25 = 50
✅ séance 1 : finit par le bouton vers la séance 2 — #seance-2
✅ séance 2 : 50 min d’activités annoncées, au plus 55 — 10 + 40 = 50
✅ séance 2 : finit par le bouton vers la séance 3 — #seance-3
✅ séance 3 : 35 min d’activités annoncées, au plus 55 — 35 = 35
✅ séance 3 : finit par le bouton vers la séance 4 — #seance-4
✅ séance 4 : 25 min d’activités annoncées, au plus 55 — 25 = 25
✅ la somme des séances égale les activités annoncées (160 min)
✅ la clôture (Bonus, puis QCM) est dans la dernière séance seulement
✅ le haut de page mène à chaque séance — #seance-1 #seance-2 #seance-3 #seance-4
✅ activité 1a (première partie) validée seule (3/3) — 🎉 Première partie validée — 3/3. La suite de l'activité, et
✅ une sauvegarde de l’ancien découpage se relit sans erreur
✅ à 390 px : aucun défilement horizontal
✅ à 390 px : le lien du haut atteint la séance 1
✅ à 390 px : le lien du haut atteint la séance 2
✅ à 390 px : le lien du haut atteint la séance 3
✅ à 390 px : le lien du haut atteint la séance 4
✅ à 390 px : « ➡ Séance 2 » mène à son en-tête
✅ à 390 px : « ➡ Séance 3 » mène à son en-tête
✅ à 390 px : « ➡ Séance 4 » mène à son en-tête
✅ à 390 px : après rechargement, la page reste sur la séance 4
✅ à 390 px : zéro erreur JS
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
✅ 20 questions sur 3e_C7.7 — {"3e_C7.7":20,"3e_C8.1":10}
✅ 10 questions sur 3e_C8.1 — {"3e_C7.7":20,"3e_C8.1":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 0.5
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
✅ le lien vers la séquence pointe le bon fichier — sequence_3e_C7.7_produire-le-boitier.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Ce que ces tests ont attrapé pendant la fabrication

* **la colonne d'état contredisait le texte de l'activité.** La séquence annonce
  « trois lignes portent une croix » ; l'instrument n'en affichait aucune, parce qu'il lisait
  l'état d'une cote sur *l'ensemble* des moyens au lieu de le lire sur celui que le cahier des
  charges a retenu. Le texte était juste, l'instrument racontait autre chose ;
* **la paroi contredisait le lot précédent.** Le dessin d'origine portait une paroi de 1,2 mm —
  alors que `3e_C7.3` avait calculé **2,9 mm** pour le PETG. Deux lots voisins auraient affirmé
  deux épaisseurs différentes pour la même pièce. La cote a été remise à sa valeur calculée, et
  le défaut déplacé sur le **jeu du couvercle**, qui est un vrai défaut de dessin d'impression.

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

## Reprise du 04/11/2026 — les séances passent à onglets (vague de la règle d'or n°311)

Découpage gardé (activité 0 et activité 1a | activité 1b et activité 2 | activité 3 | REFAIRE, puis la clôture) ; ouverture repliée dans le volet « 📖 Rappel » dès la séance 2. Voir la fiche pédagogique.

- `node tests_regle_311_3e_C7.7.mjs` : l'outil suit la séance 22 / 22, ligne de sécurité 2 / 2, relais 8 / 8, banc commun **34 / 34**.
- `tests_3e_C7.7_sequence.mjs` : **77 / 77**, comme avant ; mêmes adaptations qu'en 3e_C7.3. `tests_3e_C7.7_qcm.mjs` : 32 / 32.

Contrôles du dépôt, sur ce dossier ou sur tout le dépôt : `controle_squelette` 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement ; `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`, `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_navigation_seances`, `controle_hierarchie`, `controle_unites`, `controle_sigles`, `controle_impression_papier` : verts. `banc_papier.py` : une séance par fiche, 0 texte pâle, 0 champ d'écran imprimé. `verif_regles_audit.py` : les mêmes ✘ qu'avant, hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 08/11/2026 — V2 de la boucle d'audit : gabarit commun (n°306) et groupes de boutons radio (n°300)

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` qui porte sa valeur ; bouton « mode essentiel »
(n°29), bandeau des tâches (n°30), versions étayées `etayage_sequence_3e_C7.7_….json` (n°31), `aria-label` sur les zones de
texte (n°34). Les listes d'interface (`data-interface` : commandes du simulateur, ports de l'établi) restent des menus.

Les bancs n'ont pas changé de questions : un shim `_groupesRadio(page)` en tête de `tests_3e_C7.7_sequence.mjs` fait
porter `selectOption` / `fill` / `inputValue` sur le groupe (valeur ou libellé, `{index}` accepté), comme sur l'ancienne
liste.

Exécuté le 08/11/2026 (Chromium Playwright, session cloud) : `tests_3e_C7.7_sequence.mjs` **77 / 77** ; `tests_3e_C7.7_qcm.mjs`
**32 / 32** ; `tests_regle_311_3e_C7.7.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** sur la page ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 3e_C7.7`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_verrous`, `controle_rapports_tests` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_3e_2026-11-08/`. Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_3e_C7.7_sequence.mjs "$PWD/sequence_3e_C7.7_produire-le-boitier.html" 3e reponses_3e_C7.7.json` : **82 / 82**
  (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des contre-exemples,
  aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_3e_C7.7_qcm.mjs "$PWD/qcm_3e_C7.7_produire-le-boitier.html" 3e_C7.7 3e_C8.1 sequence_3e_C7.7_produire-le-boitier.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, le document
  présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier` à jour de `moyens.py`).
- `node tests_regle_311_3e_C7.7.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 0 écart. `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; le
  document regardé à 312 px de large (au premier jet, la colonne « Imprimante » débordait ; ses valeurs s'écrivent
  « 1,6 mm min. », « 45° max. »).
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides) : verts ;
  `verif_regles_audit.py`, `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C7.7_sequence.mjs (page, 3e, reponses_3e_C7.7.json) → 82 / 82
- tests_regle_311_3e_C7.7.mjs → ══ 3e_C7.7 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 2 notion(s) — critère, empreinte ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 7 verbe(s) de consigne ; 1 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 40 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).
- **Déjà rouge avant la passe, même résultat : tests_3e_C7.7_qcm.mjs.** Ces contrôles ont été rejoués sur la page d'avant la passe : même résultat, la passe n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **136 gras dans le fil du texte.** 108 gardés, dont 40 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **23 retirés** (le mot reste, la balise part) : « et », « version d'étude », « elle ne part pas », « Et ce n'est pas le geste de… », « inutilisable », « La machine a fait exactement ce qu'on… », « très basse tension », « secteur », « essayer une correction et la défaire », « L'atelier : cinq moyens, et un dessin… », « Le cahier des charges, lui, ne bouge… », « Complète cette ligne du cahier des charges… », « colonne par colonne », « L'objectif est double », « douze », « lycée voisin », « le même », « le même », « première pièce », « aucun », « le même », « le même », « le même ».
- **7 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« verbe à l'infinitif ») ; 5 vigilances (« avec des lunettes », « depuis la verticale », « et », « une seule », « ne bouge pas ») ; 1 verbe de consigne (« Complète »).
- **Vocabulaire** : « verbe à l'infinitif ». Lexique régénéré.
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.
- **Déjà rouge avant la passe, même résultat : tests_3e_C7.7_qcm.mjs.** Ces contrôles ont été rejoués sur la page d'avant : même résultat, le tri n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 (soir) — Le QCM dit 45° « dans ce profil », comme la séquence

- QCM, « Le surplomb à 45 degrés » : énoncé, exemple (0,45 mm de fil, décalage 0,20 mm, 0,25 mm d'appui), piège du
  refroidissement et phrase à retenir. « Corriger le dessin » : la protection réelle se vérifie sur la pièce produite.
  « L'anisotropie de l'impression » : la bonne réponse à la longueur des autres. Ordre et bonnes réponses inchangés.
- `tests_3e_C7.7_qcm.mjs` : 35 / 35 (il était rouge). Séquence 82 / 82, n°311 34 / 34. Exports Éléa et parcours à jour.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 6 lignes) ; décrire (s4, 2 lignes) ; relever (s2, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
