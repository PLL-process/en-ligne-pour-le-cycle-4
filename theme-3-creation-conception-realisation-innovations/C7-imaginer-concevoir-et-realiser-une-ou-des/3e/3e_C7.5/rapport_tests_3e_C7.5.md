# Rapport de tests — 3e_C7.5 « La station qu'il faut équiper »

> **Révision du 15/11/2026.** Grilles, réponses de trop, places mélangées, piqûre de rappel et Bonus repliés, aération. Bancs : séquence **54 / 54** (53 / 54 avant : la page ne dit plus « validée » pour une réponse libre, le banc la suit), QCM **32 / 32**, n°311 **34 / 34**. Mode mission (`banc_generique.mjs`) : 26 écrans, 21 / 21 pourquoi, aucun refus.

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Cette page est la sortie de la dernière exécution, recopiée telle quelle —
les scripts et le jeu de réponses sont dans ce dossier, on peut tout rejouer.

```bash
node tests_3e_C7.5_sequence.mjs "$PWD/sequence_3e_C7.5_station-a-equiper.html" 3e reponses_3e_C7.5.json
node tests_3e_C7.5_qcm.mjs      "$PWD/qcm_3e_C7.5_station-a-equiper.html" 3e_C7.5 3e_C4.3 sequence_3e_C7.5_station-a-equiper.html
```

---

## 1. Séquence — **54 / 54**

Dernière exécution : 25/10/2026, après le redécoupage en **4 séances de 55 min** (décision de
Pascal du 24/10/2026 : une heure de cours par semaine). Le banc compte désormais les séances :
bandeau « 4 séances de 55 min », quatre en-têtes dans l'ordre, minutes d'activités annoncées par
séance (25 · 35 · 55 · 35, chacune ≤ 55, total 150 conservé), place de chaque activité, clôture
après la dernière séance (synthèse → Bonus → Bilan → QCM), boutons « ➡ Séance N+1 » qui amènent
à leur en-tête sous la barre du haut, ligne de navigation du haut de page, renvoi de la séance 3
à l'encadré de sécurité, et relecture sans erreur d'une sauvegarde faite avec l'ancien découpage
(même clé, même forme `{inputs, checks, exp}`, relevée sur la page d'avant). Les 42 tests
d'avant sont tous gardés ; « bandeau de durée présent » est devenu « bandeau de durée : 4 séances
de 55 min ».

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ aucun constituant monté au départ
✅ aucune fonction tenue au départ
✅ les quatre fonctions sont tenues — 4
✅ le courant demandé est celui attendu — Courant demandé : 580 mA sur l'alimentation externe (2000 mA)
✅ le montage juste est accepté — ✔ Vent moyen à 104 km/h, au-delà des 90 km/h du cahier des c
✅ le verdict décrit le comportement obtenu — ✔ Vent moyen à 104 km/h, au-delà des 90 km/h du cahier des charges : le bandeau 
✅ « le capteur de pluie à la place de l'anémomètre » : le diagnostic est le bon — ✘ Rien ne mesure le vent. Le cahier des charges déclenche l'alerte « au-delà de 90 km/h de
✅ « le capteur de pluie à la place de l'anémomètre » : le verrou requis_anemo s’ouvre
✅ « l'écran LCD au lieu du bandeau » : le diagnostic est le bon — ✘ L'alerte n'est pas visible depuis la cour. Un écran LCD se lit à trente centimètres ; le
✅ « l'écran LCD au lieu du bandeau » : le verrou requis_bandeau s’ouvre
✅ « la station sans carte SD » : le diagnostic est le bon — ✘ Rien ne garde les mesures. La commission de sécurité demande l'historique : une station 
✅ « la station sans carte SD » : le verrou requis_sd s’ouvre
✅ « la station sans batterie » : le diagnostic est le bon — ✘ Le montage demande 580 mA et n'en a que 500. La carte s'effondre et redémarre en boucle 
✅ « la station sans batterie » : le verrou budget s’ouvre
✅ « le bandeau sur D2 » : le diagnostic est le bon — ✘ Le programme écrit sur D6, et Bandeau de 8 DEL de puissance est sur D2 : l'ordre et la m
✅ « le bandeau sur D2 » : le verrou attendu_bandeau s’ouvre
✅ le montage juste est de nouveau accepté — ✔ Vent moyen à 104 km/h, au-delà des 90 km/h du ca
✅ verrou « monte » ouvert
✅ verrou « teste » ouvert
✅ verrou « ok » ouvert
✅ verrou « panne » ouvert
✅ verrou « retire » ouvert
✅ bandeau de durée : 4 séances de 55 min — ⏱ 4 séances de 55 min
✅ 4 en-têtes de séance, dans l’ordre — seance-1, seance-2, seance-3, seance-4
✅ chaque séance tient dans ses 55 min d’activités annoncées — seance-1 = 25 min · seance-2 = 35 min · seance-3 = 55 min · seance-4 = 35 min
✅ le temps total des activités est conservé (150 min) — 150
✅ chaque activité est dans sa séance (0 | 1 | 2, 3 | 4, REFAIRE) — Activité 0 | Activité 1 | Activité 2+Activité 3 | Activité 4+REFAIRE
✅ la clôture suit la dernière séance : synthèse → Bonus → Bilan → QCM — {"s4":605,"refaire":676,"synthese":700,"bonus":713,"bilan":724,"qcm":739}
✅ chaque séance (sauf la dernière) mène explicitement à la suivante — #seance-2, #seance-3, #seance-4
✅ le haut de page mène à chacune des séances — #seance-1, #seance-2, #seance-3, #seance-4
✅ le bouton « Séance 2 » amène à son en-tête, sous la barre du haut — 60 px
✅ le bouton « Séance 3 » amène à son en-tête, sous la barre du haut — 60 px
✅ le bouton « Séance 4 » amène à son en-tête, sous la barre du haut — 60 px
✅ la séance 3 (montage) renvoie à l’encadré de sécurité
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ consigne de sécurité très basse tension présente
✅ le secteur est explicitement écarté
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ activité 0 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 1 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 2 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 3 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 4 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 5 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ une réponse fausse est refusée — 🟡 3/4 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a2q1 = parce que le programme écrit sur D6, et qu'on ne le modifie pas ici
✅ le montage survit au rechargement — SOCLE
✅ les verrous survivent au rechargement
✅ une sauvegarde de l’ancien découpage se relit sans erreur — A0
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
✅ 20 questions sur 3e_C7.5 — {"3e_C7.5":20,"3e_C4.3":10}
✅ 10 questions sur 3e_C4.3 — {"3e_C7.5":20,"3e_C4.3":10}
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
✅ le lien vers la séquence pointe le bon fichier — sequence_3e_C7.5_station-a-equiper.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Ce que ces tests ont attrapé pendant la fabrication

Deux défauts, trouvés par les tests et non par relecture :

* **l'établi était écrit deux fois.** Il figurait dans chaque activité qui l'utilise, si bien que
  la page portait deux jeux d'éléments avec les mêmes identifiants. La sauvegarde n'en retenait
  qu'un — le montage de l'élève était perdu au rechargement. L'établi n'est plus écrit qu'une
  fois, et les activités suivantes y renvoient ;
* **l'établi écrasait sa propre sauvegarde.** Il appelait sa mise à jour au chargement de la
  page, donc *avant* la restauration : chaque ouverture remplaçait la sauvegarde par un établi
  vide. C'est le squelette qui restaure d'abord et met à jour ensuite.

Les deux défauts avaient le même symptôme et deux causes différentes ; aucun ne se voit à la
lecture du code.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur un montage réel** : l'établi simule. La version 🅰 le fait avec la
  carte et les modules, et ce sont les branchements observés qui font foi.
* Ils ne prouvent rien sur la **qualité des phrases rédigées** : le vérificateur compte des
  caractères. C'est écrit dans la page, à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait ce
  qu'elle annonce, pas qu'un élève apprend.

## Reprise du 04/11/2026 — les séances passent à onglets (vague de la règle d'or n°311)

Découpage gardé (activité 0 | activité 1 | activités 2 et 3 | activité 4 et REFAIRE, puis la clôture) ; ouverture repliée dans le volet « 📖 Rappel » dès la séance 2. Voir la fiche pédagogique.

- `node tests_regle_311_3e_C7.5.mjs` : l'outil suit la séance 16 / 16, lignes de sécurité des séances 3 et 4, 4 / 4, relais 8 / 8, banc commun **34 / 34**.
- `tests_3e_C7.5_sequence.mjs` : **54 / 54**, comme avant ; le banc monte l'établi à la séance 3 et ouvre l'onglet avant d'agir. `tests_3e_C7.5_qcm.mjs` : 32 / 32.

Contrôles du dépôt, sur ce dossier ou sur tout le dépôt : `controle_squelette` 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement ; `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`, `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_navigation_seances`, `controle_hierarchie`, `controle_unites`, `controle_sigles`, `controle_impression_papier` : verts. `banc_papier.py` : une séance par fiche, 0 texte pâle, 0 champ d'écran imprimé. `verif_regles_audit.py` : les mêmes ✘ qu'avant, hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 08/11/2026 — V2 de la boucle d'audit : gabarit commun (n°306) et groupes de boutons radio (n°300)

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` qui porte sa valeur ; bouton « mode essentiel »
(n°29), bandeau des tâches (n°30), versions étayées `etayage_sequence_3e_C7.5_….json` (n°31), `aria-label` sur les zones de
texte (n°34). Les listes d'interface (`data-interface` : commandes du simulateur, ports de l'établi) restent des menus.

Les bancs n'ont pas changé de questions : un shim `_groupesRadio(page)` en tête de `tests_3e_C7.5_sequence.mjs` fait
porter `selectOption` / `fill` / `inputValue` sur le groupe (valeur ou libellé, `{index}` accepté), comme sur l'ancienne
liste.

Exécuté le 08/11/2026 (Chromium Playwright, session cloud) : `tests_3e_C7.5_sequence.mjs` **54 / 54** ; `tests_3e_C7.5_qcm.mjs`
**32 / 32** ; `tests_regle_311_3e_C7.5.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** sur la page ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 3e_C7.5`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_verrous`, `controle_rapports_tests` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_3e_2026-11-08/`. Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Reprise du 27/11/2026 — huit questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_3e_C7.5_sequence.mjs "$PWD/sequence_3e_C7.5_station-a-equiper.html" 3e reponses_3e_C7.5.json` : **59 / 59**
  (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des contre-exemples,
  aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_3e_C7.5_qcm.mjs "$PWD/qcm_3e_C7.5_station-a-equiper.html" 3e_C7.5 3e_C4.3 sequence_3e_C7.5_station-a-equiper.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, chaque
  document un `doc_` du lot présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier`
  à jour de la séquence).
- `node tests_regle_311_3e_C7.5.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (E1, D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `controle_unites.py` : 0 (le billet disait « batterie 5 V » sans le nom au premier jet ; corrigé).
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 0 écart. `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; les
  deux documents regardés à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, sigles, indices, cohérence, aides) : verts ; `verif_regles_audit.py`,
  `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`, `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C7.5_sequence.mjs (page, 3e, reponses_3e_C7.5.json) → 59 / 59
- tests_regle_311_3e_C7.5.mjs → ══ 3e_C7.5 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 2 notion(s) — cahier des charges, critère ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 1 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 25 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **116 gras dans le fil du texte.** 97 gardés, dont 49 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **17 retirés** (le mot reste, la balise part) : « Le carton du fournisseur contient dix constituants », « Aucun élève ne manipule le secteur », « Elles ne sont pas notées et ne… », « Complète ces deux lignes du cahier des… », « colonne par colonne », « exigence par exigence », « le même », « laquelle », « L'établi : le catalogue contient plus de… », « différents », « vingt-quatre fois », « Le bon choix a créé le problème… », « le même », « même carton », « le même », « le même », « le même ».
- **4 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« verbe à l'infinitif ») ; 2 vigilances (« et », « Aucun élève ne manipule ») ; 1 verbe de consigne (« Complète »).
- **Vocabulaire** : « verbe à l'infinitif ». Lexique régénéré.
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 7 lignes) ; décrire (ouverture, 5 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.

## 28/12/2026 : modernisation visuelle ciblée, journal de passage Sentinelle

**Mandat de Pascal :** modernisations d'images en autonomie, avec avant/après, rigueur et décor documenté, sans toucher aux voix et films. Implantation unique dans la situation déclenchante. Base main `a10166f0364ccf3b8ffb2923b551ca3bda6dfd2b`.

- Avant : carton en vue de dessus, pièces difficilement distinguables sous les sachets. Après : déballage en salle de technologie fictive, quatre exemples visibles et distincts, autres sachets au fond, pas de choix suggéré. L'image n'est pas le catalogue complet de dix constituants. Le shield présente 16 connecteurs blancs (4 + 3 × 4) après contrôle visuel et retouche ; le buzzer, le LCD éteint et le câble USB non branché sont distincts. Aucune image n'est assimilée à un schéma de raccordement. Vérifiés à 1536 × 1024 et aperçu 640 × 427 : anatomie, regard, absence de téléphone, éléments débranchés, pas de bourg ou de côte, aucune indication de bonne réponse.
- Substitution inverse de la seule figure : HTML de référence retrouvé exactement ; 24 scripts identiques, attributs src/href/poster/id 317 → 319 (un src remplacé, deux liens de provenance ajoutés) ; une occurrence de l'ancien src. Original conservé, ressources pédagogiques, QCM, synthèses, voix, films, autres séquences et codes inchangés. Voir SOURCES_MEDIAS.md.
- Vigilance de contenu distincte : le bandeau de puissance ne doit pas être interprété comme directement alimenté par une broche de la carte. Cette illustration est volontairement non câblée, ne modifie aucun texte ni le banc ; vérifier séparément que la version matérielle est clairement encadrée et conforme au matériel réellement disponible, sans présenter les valeurs du modèle comme une validation industrielle.
- Pas de test physique, de test sur tablette réelle ni de nouvelle exécution des bancs pédagogiques pour ce seul visuel. Contrôles de publication à effectuer après fusion : garde-périmètre, correspondance des blobs et rendu de la figure sur Pages.
