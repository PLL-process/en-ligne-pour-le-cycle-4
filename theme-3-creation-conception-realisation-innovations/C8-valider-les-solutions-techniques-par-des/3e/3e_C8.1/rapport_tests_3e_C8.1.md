# Rapport de tests — 3e_C8.1

> **Révision du 15/11/2026.** Propositions fausses allongées (la bonne réponse se devinait à sa place et à sa longueur), places changées, piqûre de rappel et Bonus repliés, aération. Bancs : séquence **62 / 62**, QCM **32 / 32**, n°311 **34 / 34**. Mode mission (`banc_generique.mjs`) : 28 écrans, 44 / 44 pourquoi, aucun refus.

Ce rapport ne déclare que des tests **réellement exécutés**, sous Chromium (Playwright), le
31/08/2026. Les attendus ne sont pas recopiés à la main : ils sont **engendrés par
`attendus.py`** depuis les modèles Python du lot. Un chiffre corrigé dans le modèle change
l'attendu ; si la page ne suit pas, le test tombe.

## Séquence — `tests_3e_C8.1_sequence.mjs`

    node tests_3e_C8.1_sequence.mjs sequence_3e_C8.1_mat-de-la-station.html attendus_3e.json 3e

**62 / 62**. Ce que la suite vérifie :

- chargement sans erreur JavaScript, sans requête échouée, sans boîte modale ;
- **aucun verrou expérientiel ouvert à l'ouverture de la page** (règle d'or n°226) ;
- chaque activité verrouillée **refuse** avant le geste, et l'écrit à l'élève ;
- aucun identifiant HTML en double ; un seul bouton vers le QCM ; hypothèse d'entrée présente ;
- le bandeau de durée annonce **plus** de temps que les activités n'en demandent (165 min annoncés, 135 demandés, +30) ;
- la formulation officielle du code **et celle du code d'appui** sont recopiées exactement —
  comparées au référentiel `_outils/data_competences.py`, pas à ma mémoire ;
- la consigne de sécurité et l'écartement explicite du secteur sont présents ;
- les trois versions 🅰 🅱 🅲 sont annoncées ; aucun marqueur de gabarit ne subsiste ;
- **le simulateur calcule ce que le modèle Python calcule**, valeur par valeur ;
- les 5 activités se valident intégralement avec les réponses attendues ;
- une réponse fausse est refusée et le dit ;
- réponses, verrous et état du simulateur survivent au rechargement ; l'hypothèse est rappelée
  au bilan.

## QCM — `tests_3e_C8.1_qcm.mjs`

    node tests_3e_C8.1_qcm.mjs qcm_3e_C8.1_mat-de-la-station.html 3e_C8.1 3e_C3.4 sequence_3e_C8.1_mat-de-la-station.html

**32 / 32**. Ce que la suite vérifie : 30 questions, 4 options et 3 réfutations chacune,
la bonne réponse sans réfutation, tous les champs du gabarit remplis, la répartition des bonnes
réponses (8/7/7/8), aucune bonne réponse détachée par sa longueur, la correction qui déplie les
trois réfutations et porte un « à retenir », les deux confirmations sans boîte modale, la note
20/20 sur un parcours complet, le lien vers la séquence, et la persistance au rechargement.

## Outils du dépôt

| Outil | Résultat |
|---|---|
| `_outils/fix_r.js` | répartition 8/7/7/8, `d[r]` vide partout |
| `_outils/sans_modale.py` | rien à faire — aucune boîte modale |
| `_outils/controle_longueurs.py` | 0 bonne réponse détachée (0 %) |
| `_outils/controle_echantillonnage.py` | `3e_C8.1` : 20 q · code d'appui : 10 q — les deux au-dessus du seuil |
| `_outils/mesurer_temps_seances.py` | 165 min annoncés, 135 demandés, +30 |
| `_outils/controle_couverture.py` | `3e_C8.1` → **ÉVALUÉ** |

## Ce qui n'a pas été testé

- Le rendu à l'impression A4 n'a pas été vérifié automatiquement.
- Les lecteurs d'écran n'ont pas été essayés : l'accessibilité repose sur les `label`, les
  `title`/`desc` des SVG et le signalement non chromatique, contrôlés à la lecture.
- Aucun essai avec des élèves n'a encore eu lieu.

## Reprise du 04/11/2026 — la séquence passe à onglets (vague de la règle d'or n°311)

Trois séances à onglets (squelette n°306), sur le modèle du pilote 4e_C8.1 : séance 1 = ouverture + activité 1 ;
séance 2 = activités 2 et 3 ; séance 3 = activité 4, réinvestissement, synthèse, Bonus, bilan, QCM. L'ouverture est
repliée dans le volet « 📖 Rappel » dès la séance 2. Le simulateur, qui sert aux activités 1 à 4, sort de l'activité 1 ;
le script des onglets le place dans la séance ouverte, juste après son en-tête. Clôture complétée : un corrigé par défi du Bonus, « Comment j'ai travaillé », « Je me
positionne » sur 3e_C8.1 (quatre niveaux du livret) et 3e_C3.4.

- `node tests_regle_311_3e_C8.1.mjs` : l'outil suit la séance 12 / 12 (un seul nœud, après l'en-tête, état gardé,
  onglets et en-tête dans le premier écran, sans JavaScript à sa place), puis relais 8 / 8 et banc commun **34 / 34**.
- `node tests_3e_C8.1_sequence.mjs … attendus_3e.json 3e` : **62 / 62**, comme avant ; le banc ouvre la séance qui porte
  chaque champ, comme l'élève (`ouvrirSeanceDe`). `tests_3e_C8.1_qcm.mjs` : 32 / 32, comme avant.

Contrôles du dépôt, sur ce dossier ou sur tout le dépôt : `controle_squelette` 0 défaut (D1 à D6), aucun « à rédiger »,
aucun signalement ; `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`,
`controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_navigation_seances`,
`controle_hierarchie`, `controle_unites`, `controle_sigles`, `controle_impression_papier` : verts. `banc_papier.py` :
3 fiches, 6 pages, une séance par fiche, 0 texte pâle, 0 champ d'écran imprimé. `verif_regles_audit.py` : les mêmes ✘ qu'avant
(n°29, 30, 31, 34, 300), hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 08/11/2026 — V2 de la boucle d'audit : gabarit commun (n°306) et groupes de boutons radio (n°300)

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` qui porte sa valeur ; bouton « mode essentiel »
(n°29), bandeau des tâches (n°30), versions étayées `etayage_sequence_3e_C8.1_….json` (n°31), `aria-label` sur les zones de
texte (n°34). Les listes d'interface (`data-interface` : commandes du simulateur, ports de l'établi) restent des menus.

Les bancs n'ont pas changé de questions : un shim `_groupesRadio(page)` en tête de `tests_3e_C8.1_sequence.mjs` fait
porter `selectOption` / `fill` / `inputValue` sur le groupe (valeur ou libellé, `{index}` accepté), comme sur l'ancienne
liste. Adaptations du banc : la liste des propositions se lit sur `option` **ou** `input[type=radio]` (la réponse fausse est prise parmi les boutons).

Exécuté le 08/11/2026 (Chromium Playwright, session cloud) : `tests_3e_C8.1_sequence.mjs` **62 / 62** ; `tests_3e_C8.1_qcm.mjs`
**32 / 32** ; `tests_regle_311_3e_C8.1.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** sur la page ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 3e_C8.1`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_verrous`, `controle_rapports_tests` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_3e_2026-11-08/`. Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 22/11/2026 — Trois explications écrites après le réinvestissement (règle d'or n°346)

La séance 3 finissait sans aucune réponse écrite (0 zone de texte, 6 groupes de boutons radio). Après le réinvestissement
du quai du port, une carte « ✍️ Explique comme au brevet — sans propositions » (~10 min, faisable à la maison) : les
données sous les yeux (le tube aluminium Ø50 × 3 à 150 km/h, coefficient 3,4 et flèche 27 mm ; le cahier des charges,
coefficient d'au moins 3 et flèche de 40 mm au plus ; le vent de 180 km/h au port ; la formule de la pression, ses
lettres expliquées), trois questions — pourquoi la pression est multipliée par 1,44 et non 1,2 ; le coefficient
(3,4 ÷ 1,44 ≈ 2,4, sous 3) et la flèche (27 × 1,44 ≈ 39 mm, sous 40) au port, et la conclusion : le tube ne convient plus ;
ce qu'on dit à la mairie, et la fatigue qui reste à étudier —, une version étayée par question, deux aides (n°367),
une correction avec trois phrases de copie (n°356), une grille à trois critères. Rien n'est noté (n°340) ; la carte est
hors de la zone de vérification du réinvestissement ; les cases de la grille sont sauvegardées avec le travail.

| Contrôle | Sortie | Résultat |
|---|---|---|
| `_outils/tests_ecrit_brevet.py` (banc commun des écrits) | 0 | 11 / 11 |
| `node tests_3e_C8.1_sequence.mjs sequence_3e_C8.1_mat-de-la-station.html attendus_3e.json 3e` | 0 | 62 / 62 |
| `tests_regle_311_3e_C8.1.mjs` | 0 | 34 / 34 |
| `mode_mission/banc_generique.mjs` | 0 | aucun refus |
| `controle_page_ouverte.mjs`, `controle_impression.mjs`, `controle_hors_ligne.mjs`, `controle_squelette.mjs` | 0 | rien à signaler |
| `controle_regles_visibles`, `controle_hierarchie`, `controle_consignes_a_la_ligne`, `controle_propositions_indices`, `controle_tactile`, `controle_validations`, `controle_debordement`, `eleve_qui_ne_lit_pas.py` | 0 | rien à signaler |

Revue d'écran à 390 px : le texte d'exemple de la question 1 donnait la réponse (« 1,44 ») : retiré (n°341) ; la lettre
ρ de la formule est expliquée.

**Non vérifié** : la durée réelle (~10 min annoncées) ; un essai en classe.


## Reprise du 26/11/2026 — sept questions sur document, et le billet de sortie

Trois documents pour le téléphone (`documents_qcm.py` → `documents_qcm_3e_C8.1.json` → `_outils/document_qcm.py`) :
le moment au pied, banc et vent (questions 5, 6, 7) ; le mât sous le vent, profilé par profilé (15, 27) ; combien de
profilés passent selon le réglage (8, 10). Questions 1 (une autre année, n°304), 3 (un code de séquence) et 23 (une
faute) reprises. Le billet de sortie ferme la séance 3, avant le Bonus : le poteau du panneau d'affichage. Le
réinvestissement et l'écrit « comme au brevet » passent à la maison. Une correction de l'écrit coupée en deux lignes
(53 mots d'un seul tenant).

| Commande | Résultat |
|---|---|
| `node tests_3e_C8.1_qcm.mjs qcm_3e_C8.1_mat-de-la-station.html 3e_C8.1 3e_C3.4 sequence_3e_C8.1_mat-de-la-station.html` | **34 / 34** — trois tests nouveaux : six questions sur document au moins ; des documents du lot, présents et décrits ; `documents_qcm.py --verifier` |
| `node tests_3e_C8.1_sequence.mjs sequence_3e_C8.1_mat-de-la-station.html attendus_3e.json 3e` | **64 / 64** — deux tests nouveaux : la forme du billet ; la réponse survit au rechargement |
| `node tests_regle_311_3e_C8.1.mjs .` | 34 / 34 |
| `python3 _outils/document_qcm.py documents_qcm_3e_C8.1.json --verifier` · `node _outils/controle_schemas.mjs <lot>` | 0 écart · 0 ✘, 0 ⚠ |
| `python3 _outils/controle_question_seule.py --chantiers <lot>` | 0 partout (avant : D1 1, P1 1) |
| `node _outils/balayer_questions_qcm.mjs --apres <lot>` · `banc_aides.mjs` · `poser.py --verifier` | 0 écart · 0 refus · à jour |
| `controle_squelette`, `banc_generique.mjs` (mode mission), `banc_papier.py`, `audit_aeration.py --strict` | verts (aération : 1 bloc de 53 mots sur `main`, 0 ici) |
| `controle_unites`, `controle_indices_qcm`, `verif_qcm_coherence`, `controle_entete_qcm`, `controle_banque_qcm`, `controle_effectifs_qcm`, `controle_sigles`, `controle_hierarchie`, `controle_liens`, `verif_regles_audit` | sans écart |

Regardé à 312 px (les trois documents) et à 390 px (le billet) : lisible, aucun défilement de côté, 0 erreur JavaScript.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 26/11/2026 — Séance 2 ramenée à 55 min

Décision de Pascal (carte blanche) : l'activité 2 (le vent ne pousse pas comme le banc) passe de 35 à 30 min ; la séance 2
annonce 30 + 25 = 55 min. La fiche pédagogique dit la nouvelle durée (115 min d'activités en classe, 30 à la maison ou en
classe s'il reste du temps).

Exécuté :
- `node tests_3e_C8.1_sequence.mjs sequence_3e_C8.1_mat-de-la-station.html attendus_3e.json 3e` : **64 / 64**.
- `verif_regles_audit.py` sur le lot : n°23 « 145 min annoncés (+10 de service) pour 165 disponibles », sortie 0.
- `audit_aeration.py --strict`, `controle_squelette.mjs`, `mode_mission/banc_generique.mjs`, `controle_liens.py` : verts.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C8.1_sequence.mjs (sequence, attendus_3e.json, 3e) → 64 / 64
- tests_regle_311_3e_C8.1.mjs →  ══ 3e_C8.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## Audit du thème 3 (10/12/2026) — « mettre en œuvre », pas seulement « paramétrer » (choix 4a de Pascal)

Constat de l'audit : l'élève réglait trois menus d'un simulateur fourni (le niveau de 4e). Ajout de l'**activité 5,
« Le mât du quai, c'est toi qui le construis »** (séance 3, 20 min, vérificateur n°6) : le même calcul, ouvert. L'élève
saisit la matière, le diamètre, l'épaisseur, la hauteur et la vitesse du vent, pour le quai du port (180 km/h, 2000 mm,
coefficient 3, flèche 40 mm, 3,5 kg au plus). La page calcule le cas saisi et ne valide que ce qui tient le cahier des
charges du quai ; chaque essai s'inscrit dans un journal ; une valeur changée après la validation la retire (n°340).
Le modèle est dans `mat_station.py` (`MATIERES`, `cas_libre`, `tient_au_quai`, `solutions_du_quai`) : onze tubes du
fournisseur conviennent, tous en aluminium ; épaissir seulement (Ø50 × 6, 4,48 kg) ou passer à l'acier (Ø60 × 3,
8,43 kg) échoue sur la masse. Les nombres de la correction sont lus dans le modèle, pas tapés.

Exécuté :
- `node tests_3e_C8.1_sequence.mjs sequence_3e_C8.1_mat-de-la-station.html attendus_3e.json 3e` : **72 / 72** (8 contrôles
  neufs : sans calcul, rien ne se vérifie ; 7 cas calculés comme le modèle Python — k, flèche, masse, verdict ; tube trop
  lourd refusé ; bon tube au vent du toit refusé ; valeurs changées ; validation ; journal ; retrait n°340) ;
- `node tests_3e_C8.1_qcm.mjs …` : 34 / 34 ; `node tests_regle_311_3e_C8.1.mjs .` : 34 / 34 ;
- `python3 mat_station.py` : le tableau du quai ; captures à 390 et 1 280 px regardées (aucun débordement).

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 3 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 24 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).
- **Déjà rouge avant la passe, même résultat : epingle.** Ces contrôles ont été rejoués sur la page d'avant la passe : même résultat, la passe n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **119 gras dans le fil du texte.** 109 gardés, dont 51 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **8 retirés** (le mot reste, la balise part) : « c'est toi qui la règles », « Elles ne sont pas notées et ne… », « par rapport à quelle limite », « Complète cette ligne du cahier des charges… », « colonne par colonne », « le même », « le même », « le même ».
- **3 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 vigilances (« et », « une seule ») ; 1 verbe de consigne (« Complète »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.
- **Déjà rouge avant la passe, même résultat : epingle.** Ces contrôles ont été rejoués sur la page d'avant : même résultat, le tri n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — L'épinglé « 📌 Revoir le document et la consigne » est posé (n°375)

Demande de Pascal (25/12/2026, 6 h 27 : « 1 ») : poser le bloc de l'épinglé dans les trois séquences qui ne l'avaient pas
(3e C4.1, 3e C8.1, 5e C7.5). En novembre, l'outil n'avait été posé que sur les pages qui avaient une question loin de son
contexte ; ces trois pages ont reçu depuis des reprises, des billets de sortie et des activités plus longues.

- **Ce que l'élève voit**, en page complète seulement : au-dessus d'une série de questions plus haute que l'écran, un dépliant collé en haut, qui rouvre le document et la consigne sans remonter. Rien en mode mission, rien à l'impression.
- **La page** : seul le bloc de `_outils/epingle_contexte/` est ajouté, avant `</head>` ; aucune ligne retirée, le texte lu par l'élève est le même (comparé, balises retirées).
- **Vérifié** : 12 épinglés fabriqués, 11 montrés à 390 px séance par séance, 10 à 1 280 px ; aucun défilement de côté, aucune erreur ; `banc_epingle.mjs` 23 / 23 ; mode mission joué écran par écran (mode mission : 1 page(s) jouées écran par écran, aucun refus) ; contrôles de la page et bancs du lot rejoués avant et après ; mesure n°375 : 0 question(s) sur 2, dans 0 page(s), dont le contexte sort de la fenêtre — candidates à relire (n°375, en essai : mesure, aucun refus).
- **Non vérifié** : un vrai téléphone ; ce qu'en font des élèves.

## 25/12/2026 — Le vocabulaire de la séquence

Réponse de Pascal du 25/12/2026 (« 2. réécris ») : cette séquence n'avait pas de vocabulaire ; son lexique ne portait que les notions du QCM.
Skill `lexique-sequence` : les mots techniques et les mots simplement difficiles, chacun à la séance où l'élève le rencontre d'abord.
Un mot déjà défini dans un autre lexique du dépôt garde **la même définition** (l'exemple propre à l'autre séquence est retiré) ;
un mot neuf est défini d'après la page elle-même, citée en source.

- **Ce lot** : 41 mots : 29 repris d'un lexique du dépôt, même définition ; 7 écrits pour ce lot (mât, banc d'essai, charge, cas de charge, pression dynamique, profilé, hauban) ; 5 par renvoi au vocabulaire commun (OST, comparer, décrire, relever, système technique).
- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est bien dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `tests_generer_lexique.py` 34/34 ; `controle_relief.py --strict` sans écart ; contrôles de la page et bancs du lot.
- **Non vérifié** : la lecture par des élèves ; le choix des mots reste à relire par Pascal (en cas de doute, le mot est entré).

## 25/12/2026 — Le vocabulaire aligné sur le lexique écrit à la main

**Erreur de ma part, corrigée ici.** La PR de ce matin disait « lexique régénéré » : c'est faux pour ce lot. Son lexique est **écrit à la main** depuis le 30/08/2026 (tableau « Mot / Ce qu'il veut dire ») et `generer_lexique.py` ne l'écrit pas (liste `EXCLUS`, règle n°279). Le vocabulaire livré ce matin donnait donc à plusieurs mots une autre définition que celle que l'élève lit dans ce lexique.

**Ce qui change.** Chaque mot du lexique écrit à la main entre au vocabulaire avec **sa** définition, mot pour mot — c'est ce que demande la note de `EXCLUS` (« faire entrer ses définitions dans un vocabulaire »). 9 mots du lexique écrit à la main entrés au vocabulaire : « Cas de charge » (définition remplacée) ; « Pression dynamique » (définition remplacée) ; « Coefficient de forme » (ajouté, s2) ; « Encastrement » (définition remplacée) ; « Flèche » (définition remplacée) ; « Limite élastique » (définition remplacée) ; « Coefficient de sécurité » (définition remplacée) ; « Fatigue » (définition remplacée) ; « Angle mort » (ajouté, s3). Non entrés : « Mettre en œuvre une simulation » (notion du QCM, de même nom) ; « Moment de flexion » (le mot n'est écrit dans aucune séance de la page) ; « Hauteur de mesure » (le mot n'est écrit dans aucune séance de la page). Les autres mots du vocabulaire restent.

**Ce qui ne change pas.** La page du lexique : elle montre toujours ses douze mots écrits à la main. Les autres mots du vocabulaire n'y paraîtront que le jour où le lot sortira de `EXCLUS` — décision laissée à Pascal.

- **Vérifié** : `controle_definition_circulaire.py --strict` : 0 ; le lexique du lot n'est pas modifié (`git diff` vide sur ce fichier).

## 25/12/2026 — Le lexique est engendré comme les autres

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche ») — décision prise sur la carte blanche du 05/12/2026 : le lot sort de la liste `EXCLUS` de `generer_lexique.py`. Raison : la note laissée dans cette liste le 09/09/2026 disait comment faire (« faire entrer ses définitions dans un vocabulaire, pas l'effacer ») et c'était fait depuis ce matin ; tant que le lot restait exclu, la page du lexique ne montrait que douze mots, alors que le vocabulaire en portait 43.

**Ce qui change.** `lexique_3e_C8.1.html` est engendré comme les 58 autres : 43 mots de l'ouverture et des séances, chacun à la séance où l'élève le rencontre, puis les 30 notions du QCM. Les définitions écrites à la main le 30/08/2026 y sont **mot pour mot** (flèche, cas de charge, pression dynamique, coefficient de forme, encastrement, limite élastique, coefficient de sécurité, fatigue, angle mort).

- **« moment de flexion » entre au vocabulaire**, avec sa définition écrite à la main (« Force × bras de levier, en N·m. Maximal à l'encastrement. ») : la séquence écrit « moment » une trentaine de fois et aucun lexique du site ne le définissait.
- **« hauteur de mesure » et « mettre en œuvre une simulation » ne sont pas repris du tableau** : ce sont deux notions du QCM, et le lexique porte leur « à retenir », mot pour mot (un mot, une seule définition). Ce que le tableau ajoutait — « 2000 mm au-dessus du toit : en dessous, l'anémomètre lit les turbulences » — est écrit dans la séquence, au cahier des charges.
- **« coefficient » retiré** (relecture des mots repris, sur leurs premiers emplois puis un emploi par séance) : dans cette séquence le mot désigne toujours « coefficient de sécurité » ou « coefficient de forme », même écrit seul (« le coefficient passe de 1,2 à 2 »), et ces deux-là ont chacun leur définition ; la définition reprise d'un autre lexique (« un nombre par lequel on multiplie une grandeur pour la convertir ») ne convenait pas au premier.
- La barre du haut devient celle des autres lexiques : « ← Revenir à la séquence ».

- **Vérifié** : `generer_lexique.py` sans refus ; `tests_generer_lexique.py` 34/34 (le banc prouve maintenant l'exclusion sur un lot inscrit pour l'épreuve, et que ces deux lots s'engendrent) ; `controle_lexique_a_jour.py` : 60 lexiques comparés, 0 périmé, 0 écrit à la main ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart ; la page de la séquence n'est pas modifiée.
- **Non vérifié** : la lecture par des élèves.
