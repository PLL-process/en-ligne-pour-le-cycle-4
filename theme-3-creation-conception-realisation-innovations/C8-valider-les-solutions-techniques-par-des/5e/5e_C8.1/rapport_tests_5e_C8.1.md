# Rapport de tests — 5e_C8.1

Ce rapport ne déclare que des tests **réellement exécutés**, sous Chromium (Playwright), le
31/08/2026. Les attendus ne sont pas recopiés à la main : ils sont **engendrés par
`attendus.py`** depuis les modèles Python du lot. Un chiffre corrigé dans le modèle change
l'attendu ; si la page ne suit pas, le test tombe.

## Séquence — `tests_5e_C8.1_sequence.mjs`

    node tests_5e_C8.1_sequence.mjs sequence_5e_C8.1_patere-du-hall.html attendus_5e.json 5e

**39 / 39**. Ce que la suite vérifie :

- chargement sans erreur JavaScript, sans requête échouée, sans boîte modale ;
- **aucun verrou expérientiel ouvert à l'ouverture de la page** (règle d'or n°226) ;
- chaque activité verrouillée **refuse** avant le geste, et l'écrit à l'élève ;
- aucun identifiant HTML en double ; un seul bouton vers le QCM ; hypothèse d'entrée présente ;
- le bandeau de durée annonce **plus** de temps que les activités n'en demandent (110 min annoncés, 85 demandés, +25) ;
- la formulation officielle du code **et celle du code d'appui** sont recopiées exactement —
  comparées au référentiel `_outils/data_competences.py`, pas à ma mémoire ;
- la consigne de sécurité et l'écartement explicite du secteur sont présents ;
- les trois versions 🅰 🅱 🅲 sont annoncées ; aucun marqueur de gabarit ne subsiste ;
- **le simulateur calcule ce que le modèle Python calcule**, valeur par valeur ;
- les 5 activités se valident intégralement avec les réponses attendues ;
- une réponse fausse est refusée et le dit ;
- réponses, verrous et état du simulateur survivent au rechargement ; l'hypothèse est rappelée
  au bilan.

## QCM — `tests_5e_C8.1_qcm.mjs`

    node tests_5e_C8.1_qcm.mjs qcm_5e_C8.1_patere-du-hall.html 5e_C8.1 5e_C3.1 sequence_5e_C8.1_patere-du-hall.html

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
| `_outils/controle_echantillonnage.py` | `5e_C8.1` : 20 q · code d'appui : 10 q — les deux au-dessus du seuil |
| `_outils/mesurer_temps_seances.py` | 110 min annoncés, 85 demandés, +25 |
| `_outils/controle_couverture.py` | `5e_C8.1` → **ÉVALUÉ** |

## Ce qui n'a pas été testé

- Le rendu à l'impression A4 n'a pas été vérifié automatiquement.
- Les lecteurs d'écran n'ont pas été essayés : l'accessibilité repose sur les `label`, les
  `title`/`desc` des SVG et le signalement non chromatique, contrôlés à la lecture.
- Aucun essai avec des élèves n'a encore eu lieu.

## Reprise du 04/11/2026 — la séquence passe à onglets (vague de la règle d'or n°311)

Deux séances à onglets, sur le modèle du pilote 4e_C8.1 : séance 1 = ouverture + activités 1 et 2 ; séance 2 =
activités 3 et 4, réinvestissement, synthèse, Bonus, bilan, QCM. L'ouverture est repliée dans le volet « 📖 Rappel » dès
la séance 2. Le simulateur, qui sert aux deux séances, sort de l'activité 1 ; le script des onglets le place dans la séance ouverte,
juste après son en-tête. Clôture
complétée : un corrigé par défi du Bonus, « Comment j'ai travaillé », « Je me positionne » sur 5e_C8.1 (quatre niveaux
du livret) et 5e_C3.1.

- `node tests_regle_311_5e_C8.1.mjs` : l'outil suit la séance 12 / 12, puis relais 8 / 8 et banc commun **34 / 34**.
- `node tests_5e_C8.1_sequence.mjs … attendus_5e.json 5e` : **39 / 39**, comme avant (même adaptation qu'en 3e).
  `tests_5e_C8.1_qcm.mjs` : 32 / 32.

Contrôles du dépôt, sur ce dossier ou sur tout le dépôt : `controle_squelette` 0 défaut (D1 à D6), aucun « à rédiger »,
aucun signalement ; `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`,
`controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_navigation_seances`,
`controle_hierarchie`, `controle_unites`, `controle_sigles`, `controle_impression_papier` : verts. `banc_papier.py` :
2 fiches, 7 pages, une séance par fiche, 0 texte pâle, 0 champ d'écran imprimé. `verif_regles_audit.py` : les mêmes ✘ qu'avant
(n°29, 30, 31, 34, 300), hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Révision du 15/11/2026 (ligne 52 du suivi) — gabarit commun, places, propositions, mode mission

Migration au gabarit commun (`migrer_gabarit_306.py`, étayage dans `etayage_sequence_5e_C8.1_patere-du-hall.json`) :
16 listes en boutons radio, le choix du matériau du simulateur déclaré commande (`data-interface`). La réponse en double
de la question des heures d'atelier devient « 24,0 h ». 16 groupes mélangés, 18 propositions fausses allongées. Le mode
mission reçoit 47 pourquoi (`mission_5e_C8.1.json`). Bonus replié ; aération 13 → 0.

- `node tests_5e_C8.1_sequence.mjs sequence_5e_C8.1_patere-du-hall.html attendus_5e.json 5e` : **39 / 39** (shim
  `_groupesRadio(page)` en tête du banc ; le pas de la réponse fausse lit aussi les boutons radio d'un groupe).
- `node tests_5e_C8.1_qcm.mjs "$PWD/qcm_5e_C8.1_patere-du-hall.html" 5e_C8.1 5e_C3.1 sequence_5e_C8.1_patere-du-hall.html` : **32 / 32**.
- `node tests_regle_311_5e_C8.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `controle_ordre_propositions.py`, `controle_unites.py` : verts. `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 25/11/2026 — sept questions sur document, et le billet de sortie

Trois documents pour le téléphone (`documents_qcm.py` → `documents_qcm_5e_C8.1.json` → `_outils/document_qcm.py`) :
les deux coefficients (questions 8 et 9), « quand le crochet plie, quand il casse » (10, 11, 12), « marge, coût, délai »
(25, 30). La question 11 perd un leurre sans lecture possible (« environ 60 kg ») pour une mauvaise lecture du tableau
(46 kg, la ligne du PLA et du PVC) ; la question 13 ne renvoie plus à « l'an dernier ». Le billet de sortie ferme la
séance 2, avant le Bonus : le crochet du carbet, deux questions écrites, deux versions étayées, une correction complète.

| Commande | Résultat |
|---|---|
| `node tests_5e_C8.1_qcm.mjs qcm_5e_C8.1_patere-du-hall.html 5e_C8.1 5e_C3.1 sequence_5e_C8.1_patere-du-hall.html` | **34 / 34** — trois tests nouveaux : six questions sur document au moins ; chaque image est un document du lot, présent et décrit ; `documents_qcm.py --verifier` (les nombres sont ceux de `patere.py`) |
| `node tests_5e_C8.1_sequence.mjs sequence_5e_C8.1_patere-du-hall.html attendus_5e.json 5e` | **41 / 41** — deux tests nouveaux : la forme du billet ; la réponse survit au rechargement |
| `node tests_regle_311_5e_C8.1.mjs .` | 34 / 34 |
| `python3 _outils/document_qcm.py documents_qcm_5e_C8.1.json --verifier` · `node _outils/controle_schemas.mjs <lot>` | 0 écart · 0 ✘, 0 ⚠ |
| `python3 _outils/controle_question_seule.py --chantiers <lot>` | S1 à S4, E1 : 0 ; D1 : 0 (7 questions sur document) ; P1 : 0 |
| `node _outils/balayer_questions_qcm.mjs --apres <lot>` · `banc_aides.mjs` | 30 questions, 7 illustrées, 0 écart · 0 refus |
| `controle_squelette`, `banc_generique.mjs` (mode mission), `banc_papier.py`, `audit_aeration.py --strict` | verts |
| `controle_unites`, `controle_indices_qcm`, `verif_qcm_coherence`, `controle_entete_qcm`, `controle_banque_qcm`, `controle_effectifs_qcm`, `controle_hierarchie`, `controle_sigles`, `controle_liens`, `poser.py --verifier` | sans écart |

Regardé à 312 px (les trois documents seuls) et à 390 px (les questions 11 et 25, le billet) : lisible, aucun
défilement de côté, 0 erreur JavaScript.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C8.1_sequence.mjs →  41 / 41
- tests_regle_311_5e_C8.1.mjs →  ══ 5e_C8.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 2 vigilance(s) ; 0 lien(s) logique(s) ; 2 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 20 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **55 gras dans le fil du texte.** 45 gardés, dont 16 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **9 retirés** (le mot reste, la balise part) : « avant », « simulation », « éliminer vite », « Elles ne sont pas notées et ne… », « combien de fois la charge prévue avant… », « même question », « le même », « le même », « le même ».
- **1 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« tous »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Le vocabulaire de la séquence

Réponse de Pascal du 25/12/2026 (« 2. réécris ») : cette séquence n'avait pas de vocabulaire ; son lexique ne portait que les notions du QCM.
Skill `lexique-sequence` : les mots techniques et les mots simplement difficiles, chacun à la séance où l'élève le rencontre d'abord.
Un mot déjà défini dans un autre lexique du dépôt garde **la même définition** (l'exemple propre à l'autre séquence est retiré) ;
un mot neuf est défini d'après la page elle-même, citée en source.

- **Ce lot** : 26 mots : 16 repris d'un lexique du dépôt, même définition ; 5 écrits pour ce lot (patère, charge, banc d'essai, PLA, newton) ; 5 par renvoi au vocabulaire commun (OST, comparer, relever, système technique, décrire).
- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est bien dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `tests_generer_lexique.py` 34/34 ; `controle_relief.py --strict` sans écart ; contrôles de la page et bancs du lot.
- **Non vérifié** : la lecture par des élèves ; le choix des mots reste à relire par Pascal (en cas de doute, le mot est entré).

## 25/12/2026 — Le vocabulaire aligné sur le lexique écrit à la main

**Erreur de ma part, corrigée ici.** La PR de ce matin disait « lexique régénéré » : c'est faux pour ce lot. Son lexique est **écrit à la main** depuis le 30/08/2026 (tableau « Mot / Ce qu'il veut dire ») et `generer_lexique.py` ne l'écrit pas (liste `EXCLUS`, règle n°279). Le vocabulaire livré ce matin donnait donc à plusieurs mots une autre définition que celle que l'élève lit dans ce lexique.

**Ce qui change.** Chaque mot du lexique écrit à la main entre au vocabulaire avec **sa** définition, mot pour mot — c'est ce que demande la note de `EXCLUS` (« faire entrer ses définitions dans un vocabulaire »). 11 mots du lexique écrit à la main entrés au vocabulaire : « Contrainte » (définition remplacée) ; « Mégapascal » (définition remplacée) ; « Limite élastique » (ajouté, ouverture) ; « Résistance à la rupture » (ajouté, s2) ; « Déformation permanente » (ajouté, s2) ; « Coefficient de sécurité » (ajouté, ouverture) ; « Charge de service » (ajouté, ouverture) ; « Module de flexion » (ajouté, s1) ; « Flexion » (définition remplacée) ; « Simulation fournie » (ajouté, ouverture) ; « Réserve » (ajouté, s2). Non entrés : « Galvanisation » (le mot n'est écrit dans aucune séance de la page). Les autres mots du vocabulaire restent.

**Ce qui ne change pas.** La page du lexique : elle montre toujours ses douze mots écrits à la main. Les autres mots du vocabulaire n'y paraîtront que le jour où le lot sortira de `EXCLUS` — décision laissée à Pascal.

- **Vérifié** : `controle_definition_circulaire.py --strict` : 0 ; le lexique du lot n'est pas modifié (`git diff` vide sur ce fichier).

## 25/12/2026 — Le lexique est engendré comme les autres

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche ») — décision prise sur la carte blanche du 05/12/2026 : le lot sort de la liste `EXCLUS` de `generer_lexique.py`. Raison : la note laissée dans cette liste le 09/09/2026 disait comment faire (« faire entrer ses définitions dans un vocabulaire, pas l'effacer ») et c'était fait depuis ce matin ; tant que le lot restait exclu, la page du lexique ne montrait que douze mots, alors que le vocabulaire en portait 34.

**Ce qui change.** `lexique_5e_C8.1.html` est engendré comme les 58 autres : 34 mots de l'ouverture et des séances, chacun à la séance où l'élève le rencontre, puis les 30 notions du QCM. Les définitions écrites à la main le 30/08/2026 y sont **mot pour mot** (contrainte, mégapascal, limite élastique, résistance à la rupture, déformation permanente, coefficient de sécurité, charge de service, module de flexion, flexion, simulation fournie, réserve).

- **« galvanisation » n'est pas repris du tableau** : la séquence écrit « galvanisé », qui a sa définition, la même que dans les autres lexiques (« Couvert de zinc pour moins rouiller »). Le surcoût de 1,60 € que le tableau ajoutait est écrit dans la séquence, au tableau de décision.
- Relecture emploi par emploi des mots repris : rien à changer dans ce lot.
- La barre du haut devient celle des autres lexiques : « ← Revenir à la séquence ».

- **Vérifié** : `generer_lexique.py` sans refus ; `tests_generer_lexique.py` 34/34 (le banc prouve maintenant l'exclusion sur un lot inscrit pour l'épreuve, et que ces deux lots s'engendrent) ; `controle_lexique_a_jour.py` : 60 lexiques comparés, 0 périmé, 0 écrit à la main ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart ; la page de la séquence n'est pas modifiée.
- **Non vérifié** : la lecture par des élèves.
