# Rapport de tests — Lot 4e_C5.1 → C5.3 « SOS jardin connecté »

**Environnement réel d'exécution** : Chromium (Playwright), viewport mobile 390×844,
pages chargées en `file://` (mode hors ligne — polices Google absentes, filtrées comme
attendu). Suite d'origine : `tests_lot10.js` — 23 tests, exécutés le 24/07/2026, **mais ce
script n'a jamais été commité**.

> **Correction du 31/08/2026 — la suite existe, et elle est dans ce dossier.**
> `tests_5e…` non : `tests_4e_C5.1-C5.3.mjs`, **26 contrôles**, rejoue les vingt-trois lignes
> ci-dessous pour de vrai — le poste de diagnostic conduit test par test, le simulateur de
> remplacement geste par geste, les quatre activités remplies avec les réponses **lues dans la
> page**, le rechargement, puis le QCM ouvert et joué.
>
> ```
> node tests_4e_C5.1-C5.3.mjs      →  26 / 26
> ```
>
> **Ce qu'elle a trouvé en naissant** : la ligne 19 du tableau annonçait « 3 questions
> illustrées ». La banque en porte **quatre** (`jardin_symptomes`, `capteur_humidite_croute`,
> `remplacement_capteur`, `choix_procedes_support`). Le nombre était écrit à la main dans un
> tableau que rien ne relançait — personne ne pouvait s'en apercevoir. La ligne est corrigée.

**Résultat : 23 / 23 réussis · aucune erreur JavaScript sur les deux pages.**

## Séquence (15 tests)

| # | Test | Résultat |
|---|---|---|
| 1 | Chargement, titre « SOS jardin connecté » + sous-titre en tête (règle d'or n°4 §1) | ✅ |
| 2 | Badges des 3 codes 4e_C5.1 / C5.2 / C5.3 | ✅ |
| 3 | Onglets séances : bascule vers S2 fonctionnelle | ✅ |
| 4 | Poste de diagnostic : test joué trop tôt → remise à zéro (0/6) | ✅ |
| 5 | Diagnostic : les 6 tests dans l'ordre → cause isolée + verrou `__exp.diag` | ✅ |
| 6 | Activité 1 : 8/8 avec verrou de diagnostic actif | ✅ |
| 7 | Simulateur de remplacement : geste joué trop tôt → remise à zéro (0/6) | ✅ |
| 8 | Remplacement : les 6 gestes dans l'ordre, SANS protocole affiché → verrou `__exp.remplace` | ✅ |
| 9 | Activité 2 : 8/8 (ordre construit + questions) avec verrou | ✅ |
| 10 | Activités 3 et 4 : 7/7 et 4/4 | ✅ |
| 11 | Barre de progression : 4/4 activités validées | ✅ |
| 12 | Sauvegarde localStorage puis rechargement : état intégralement restauré (verrous compris) | ✅ |
| 13 | Blocs règle d'or n°4 (« Prêt·e » + « Bonus ») après le bilan, avant le pied de page, UN SEUL bouton QCM | ✅ |
| 14 | Tous les liens internes de la page pointent vers des fichiers existants (synthèses comprises) | ✅ |
| 15 | Les 3 SVG référencés existent sur le disque | ✅ |

## QCM (8 tests)

| # | Test | Résultat |
|---|---|---|
| 16 | Chargement, titre « SOS jardin connecté », 30 questions annoncées | ✅ |
| 17 | Banque : 30 questions exactement, 10 par code | ✅ |
| 18 | Répartition des bonnes réponses A/B/C/D = 8/7/7/8 (graine 42) et `d[r]` vide pour chaque question | ✅ |
| 19 | **4** questions illustrées (règle images v2), fichiers SVG présents — le tableau disait « 3 » | ✅ |
| 20 | Chaque question : 4 options, explication, exemple, erreur, « à retenir », 3 distracteurs expliqués | ✅ |
| 21 | Une partie démarre et une réponse se joue réellement (correction affichée) | ✅ |
| 22 | Clé localStorage `qcm_4e_C5.1-C5.3_depanner_jardin` | ✅ |
| 23 | Lien de retour vers la séquence valide | ✅ |

## Note sur l'outillage

La répartition des bonnes réponses a été produite par `_outils/fix_r.js` (graine 42).
L'outil, cité par la méthode mais absent du dépôt (non commité lors des LOTs 01-09),
a été **recréé et commité dans ce lot** : permutation déterministe mulberry32 +
Fisher-Yates, échange `o[0]↔o[t]` et `d[0]↔d[t]`, quotas 8/7/7/8.

## Limites du rapport

Tests exécutés uniquement dans l'environnement ci-dessus (Chromium/Playwright).
Aucune compatibilité non testée n'est revendiquée (autres navigateurs : non testés).
La version 🅰 (maquette réelle) relève de l'enseignant et n'est pas testable ici.

## Reprise du 28/11/2026 — trois questions sur document de plus, et un billet de sortie (n°345, n°330)

- `node tests_4e_C5.1-C5.3.mjs` : **32 / 32** (six tests neufs : le billet existe à la séance 3, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; au QCM, au moins six questions sur document, chaque document décrit, `documents_qcm.py --verifier` à
  jour). `node tests_regle_311_4e_C5.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `audit_aeration.py --strict` :
  0 (une ligne d'erreurs fréquentes cousait trois idées par « ; » : une par ligne). `balayer_questions_qcm.mjs
  --apres` : 30 questions, 7 illustrées, 0 écart. Contrôles des QCM (aides comprises), des schémas (0 ✘), des règles
  d'or, du squelette, du mode mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C5.1-C5.3.mjs →  32 / 32
- tests_regle_311_4e_C5.1.mjs →  ══ 4e_C5.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 1 vigilance(s) ; 0 lien(s) logique(s) ; 4 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 6 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_4e_C5.1.json`) : 21 mots — ouverture : 9, séance 1 : 8, séance 3 : 4. 0 renvoient au vocabulaire commun, 9 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 12 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 7 posée(s) (alimentation, cause, matériau, procédé, protocole). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **39 gras dans le fil du texte.** 34 gardés, dont 25 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **5 retirés** (le mot reste, la balise part) : « chercher », « Mardi matin, la présidente du club jardin… », « c'est VOUS qui allez le proposer. », « très basse tension uniquement — jamais le… », « Elles ne sont pas notées et ne… ».
- **1 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« jamais le secteur »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 18 lignes) ; identifier (s3, 1 ligne) ; décrire (s3, 1 ligne) ; relever (s1, 4 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
