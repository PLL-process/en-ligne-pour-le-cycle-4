# Rapport de tests — 5e_C7.5 « L'éclairage du préau »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Cette page est la sortie de la dernière exécution, recopiée telle quelle —
les scripts et le jeu de réponses sont dans ce dossier, on peut tout rejouer.

```bash
node tests_5e_C7.5_sequence.mjs "$PWD/sequence_5e_C7.5_eclairage-du-preau.html" 5e reponses_5e_C7.5.json
node tests_5e_C7.5_qcm.mjs      "$PWD/qcm_5e_C7.5_eclairage-du-preau.html" 5e_C7.5 5e_C4.5 sequence_5e_C7.5_eclairage-du-preau.html
```

---

## 1. Séquence — **39 / 39**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ aucun constituant monté au départ
✅ aucune fonction tenue au départ
✅ les quatre fonctions sont tenues — 4
✅ le courant demandé est celui attendu — Courant demandé : 68 mA sur 500 mA disponibles par l'USB
✅ le montage juste est accepté — ✔ Il fait sombre (le capteur lit 180) : la DEL s'allume. Il 
✅ le verdict décrit le comportement obtenu — ✔ Il fait sombre (le capteur lit 180) : la DEL s'allume. Il fait jour (820) : el
✅ « le capteur sur D4 » : le diagnostic est le bon — ✘ Capteur de luminosité Grove est sur D4, et il lui faut une entrée analogique (A0 à A3). 
✅ « le capteur sur D4 » : le verrou port_lum s’ouvre
✅ « le capteur sur A1 » : le diagnostic est le bon — ✘ Le programme lit A0, et Capteur de luminosité Grove est sur A1 : l'ordre et la mesure se
✅ « le capteur sur A1 » : le verrou attendu_lum s’ouvre
✅ « la DEL retirée » : le diagnostic est le bon — ✘ La fonction « Agir » n'est tenue par aucun constituant. Sans actionneur, la décision res
✅ « la DEL retirée » : le verrou fonction_agir s’ouvre
✅ « la carte retirée » : le diagnostic est le bon — ✘ Rien ne s'exécute : il n'y a pas de carte. Le programme n'a nulle part où tourner.
✅ « la carte retirée » : le verrou sans_carte s’ouvre
✅ le montage juste est de nouveau accepté — ✔ Il fait sombre (le capteur lit 180) : la DEL s'a
✅ verrou « monte » ouvert
✅ verrou « teste » ouvert
✅ verrou « ok » ouvert
✅ verrou « panne » ouvert
✅ verrou « retire » ouvert
✅ bandeau de durée présent — ⏱ 2 séances de 55 min
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ consigne de sécurité très basse tension présente
✅ le secteur est explicitement écarté
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ activité 0 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 1 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 2 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 3 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 4 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ une réponse fausse est refusée — 🟡 5/6 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a1q1 = sa sortie varie continûment : une entrée numérique ne lirait que 0 ou 1
✅ le montage survit au rechargement — SOCLE
✅ les verrous survivent au rechargement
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
✅ 20 questions sur 5e_C7.5 — {"5e_C7.5":20,"5e_C4.5":10}
✅ 10 questions sur 5e_C4.5 — {"5e_C7.5":20,"5e_C4.5":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 3.3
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
✅ le lien vers la séquence pointe le bon fichier — sequence_5e_C7.5_eclairage-du-preau.html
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

## 5. Reprise du 04/11/2026 — la séquence passe à onglets (vague n°311, sur le modèle du pilote 4e_C8.1)

Deux séances à onglets : séance 1 = ouverture + activités 0 et 1 ; séance 2 = activités 2 et 3, réinvestissement, synthèse,
Bonus, bilan, QCM. L'ouverture, dont l'encadré Sécurité, est repliée dans le volet « 📖 Rappel » dès la séance 2 ; l'en-tête de
la séance 2 rappelle qu'en 🅰 on rebranche hors tension. L'établi sert aux deux séances : un seul nœud (`#etabli`), rangé dans
la séance ouverte, sous son en-tête. Une barre d'outils (« 🖨 Imprimer / PDF ») est posée. La clôture est complétée : le corrigé
replié du Bonus (la phrase exacte de l'établi pour le capteur sur A1, relue sur la page), « Comment j'ai travaillé », et
« Je me positionne » aux quatre niveaux du livret sur 5e_C7.5 et 5e_C4.5.

- `node tests_regle_311_5e_C7.5.mjs` (relais du thème 3 → banc commun) : **34 / 34**.
- `node tests_5e_C7.5_sequence.mjs …` : **40 / 40** (39 avant) — les activités de la séance 2 s'ouvrent par leur onglet ; un
  test ajouté (deux séances, le volet). `node tests_5e_C7.5_qcm.mjs …` : **32 / 32** (inchangé).
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- Verts : `controle_impression.mjs`, `controle_verrous.mjs`, `controle_hors_ligne.mjs`, `controle_contraste_liens.mjs`,
  `controle_impression_papier.py`, `controle_regles_visibles.py`, `controle_liens.py`, `controle_hierarchie.py`,
  `controle_unites.py`, `controle_sigles.py`, `controle_navigation_seances.py`, `controle_mode_essentiel.py`,
  `controle_competences.py`. Fiche papier (`banc_papier.py`) : une fiche par séance, sans champ d'écran ni texte pâle.
- `verif_regles_audit.py` : les mêmes ✘ qu'avant la reprise (vérifié sur `main`), hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Révision du 15/11/2026 (ligne 51 du suivi) — gabarit commun, schéma du prototype, ordre du montage, mode mission

Migration au gabarit commun (`migrer_gabarit_306.py`, étayage dans `etayage_sequence_5e_C7.5_eclairage-du-preau.json`) :
17 listes en boutons radio, les cinq listes de ports de l'établi déclarées commandes (`data-interface`). L'activité 0 se
joue dans le schéma du prototype (`_outils/chaine_a_completer/`, dessin `preau`). L'activité 3 affiche les gestes dans
le désordre ; les deux branchements réunis, un geste de vérification avant la mise sous tension. La grille des retraits
est lettrée, avec une réponse de trop. Le mode mission reçoit 63 pourquoi et 4 indices (`mission_5e_C7.5.json`).
Phrase de la fabrique retirée ; Bonus replié ; aération 8 → 0.

- `node tests_5e_C7.5_sequence.mjs "$PWD/sequence_5e_C7.5_eclairage-du-preau.html" 5e reponses_5e_C7.5.json` : **40 / 40**
  (39 / 40 sur `main` : le banc attendait « 1/1 » sous le réinvestissement, la page dit « Réponse enregistrée » pour
  une réponse libre. Shim `_groupesRadio(page)` en tête du banc, qui joue un vrai clic : `input`, puis `change`).
- `node tests_5e_C7.5_qcm.mjs …` : **32 / 32**.
- `node tests_regle_311_5e_C7.5.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `controle_chaine_a_completer.py`, `controle_ordre_propositions.py`, `controle_unites.py` : verts. `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_5e_C7.5_sequence.mjs "$PWD/sequence_5e_C7.5_eclairage-du-preau.html" 5e "$PWD/reponses_5e_C7.5.json"` :
  **45 / 45** (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des
  contre-exemples, aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_5e_C7.5_qcm.mjs "$PWD/qcm_5e_C7.5_eclairage-du-preau.html" 5e_C7.5 5e_C4.5 sequence_5e_C7.5_eclairage-du-preau.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, chaque
  document un `doc_` du lot présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier`
  à jour de la séquence).
- `node tests_regle_311_5e_C7.5.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `controle_unites.py` : 0 (la description d'un document disait « Câble USB 5 V » ; corrigé).
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 7 illustrées, 90 écrans d'aide, 0 écart.
- `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; les deux documents regardés à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, sigles, indices, cohérence, aides) : verts ; `verif_regles_audit.py`,
  `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`, `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C7.5_sequence.mjs →  45 / 45
- tests_regle_311_5e_C7.5.mjs →  ══ 5e_C7.5 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 2 notion(s) — analogique, numérique ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 2 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 14 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).
- **Déjà rouge avant la passe, même résultat : epingle, trois-lignes.** Ces contrôles ont été rejoués sur la page d'avant la passe : même résultat, la passe n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **64 gras dans le fil du texte.** 50 gardés, dont 35 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **12 retirés** (le mot reste, la balise part) : « Tout est là. Rien n'est monté. », « Aucun élève ne manipule le secteur », « retirer un constituant d'un montage qui marchait », « Elles ne sont pas notées et ne… », « L'établi : place chaque constituant sur un… », « quatre fonctions », « l'éclairage doit aussi s'allumer la nuit quand… », « le même », « volontairement », « Comment un dépanneur peut-il la trouver ? », « le même », « le même ».
- **3 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 3 vigilances (« en dernier », « Sur la table, si. », « Aucun élève ne manipule »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.
- **Déjà rouge avant la passe, même résultat : epingle, trois-lignes.** Ces contrôles ont été rejoués sur la page d'avant : même résultat, le tri n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — L'épinglé « 📌 Revoir le document et la consigne » est posé (n°375)

Demande de Pascal (25/12/2026, 6 h 27 : « 1 ») : poser le bloc de l'épinglé dans les trois séquences qui ne l'avaient pas
(3e C4.1, 3e C8.1, 5e C7.5). En novembre, l'outil n'avait été posé que sur les pages qui avaient une question loin de son
contexte ; ces trois pages ont reçu depuis des reprises, des billets de sortie et des activités plus longues.

- **Ce que l'élève voit**, en page complète seulement : au-dessus d'une série de questions plus haute que l'écran, un dépliant collé en haut, qui rouvre le document et la consigne sans remonter. Rien en mode mission, rien à l'impression.
- **La page** : seul le bloc de `_outils/epingle_contexte/` est ajouté, avant `</head>` ; aucune ligne retirée, le texte lu par l'élève est le même (comparé, balises retirées).
- **Vérifié** : 6 épinglés fabriqués, 5 montrés à 390 px séance par séance, 5 à 1 280 px ; aucun défilement de côté, aucune erreur ; `banc_epingle.mjs` 23 / 23 ; mode mission joué écran par écran (mode mission : 1 page(s) jouées écran par écran, aucun refus) ; contrôles de la page et bancs du lot rejoués avant et après ; mesure n°375 : 0 question(s) sur 1, dans 0 page(s), dont le contexte sort de la fenêtre — candidates à relire (n°375, en essai : mesure, aucun refus).
- **Non vérifié** : un vrai téléphone ; ce qu'en font des élèves.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 8 lignes) ; identifier (ouverture, 2 lignes) ; décrire (s2, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 27/12/2026 : nouvelle illustration du préau validée par Pascal

- Contrôle ciblé : remplacement de l'unique figure réversible à l'identique ; 22 scripts inchangés ; un seul src modifié sur 242 attributs src/href/poster/id. Alt adapté, situation-problème et légende descriptive conservées, provenance IA actualisée. Le nouveau dessin rend les personnages et le contraste entre préau non éclairé et rue éclairée perceptibles ; ne dévoile pas le montage.
- PNG validé par Pascal : 1536 × 1024, SHA256 a36ad903f9a8ff7dc7609875c5d433f5a6a080dc90d7fc0977151026def2b215. Ancienne image Canva intacte. Aucune modification des exercices, des réponses, du simulateur de montage, des règles de sécurité, des schémas ou des voix ; référence locale littérale, aucun changement de moteur commun.
- Tests 390 px, coupure réseau, bancs Playwright historiques non effectués avant fusion. Contrôle du déploiement ensuite.
