# Rapport de tests — Lot 5e_C5.1 → C5.3 « Dépanner le lampadaire »

**Environnement réel d'exécution** : Chromium (Playwright), viewport mobile 390×844,
pages chargées en `file://` (mode hors ligne — polices Google absentes, filtrées comme
attendu). Suite : `tests_lot08.js` — 22 tests, **tous réellement exécutés** le 24/07/2026.

> **Ce script n'est pas dans le dépôt et n'y a jamais été commité** (relevé du 31/08/2026 par
> `_outils/controle_rapports_tests.py`).
>
> **Suite du même jour — elle est écrite, et elle est ici.** `tests_5e_C5.1-C5.3.mjs`,
> **26 contrôles**, rejoue les vingt-deux lignes ci-dessous : l'inspecteur visuel cliqué zone
> par zone, le simulateur de réparation conduit étape par étape — y compris une étape jouée
> trop tôt, qui doit tout remettre à zéro —, les quatre activités remplies avec les réponses
> **lues dans la page**, le rechargement verrous compris, puis le QCM ouvert et joué.
>
> ```
> node tests_5e_C5.1-C5.3.mjs      →  26 / 26
> ```
>
> Quatre contrôles s'ajoutent au tableau d'origine : aucun verrou ouvert au chargement
> (n°226), les réponses extraites de la page et non recopiées, les réfutations parallèles
> vérifiées question par question, et l'absence de boîte modale sur tout le parcours.

> **Révision du 14/11/2026** (révision des trois thèmes, ligne 29 du suivi). Les trente questions sont des groupes de
> boutons radio (règle d'or n°300) ; les réponses attendues se lisent dans les tables `ATT1` à `ATT4` de la page. Le banc
> coche les boutons et gagne **quatre contrôles** : aucune liste déroulante et chaque réponse attendue présente une seule
> fois ; la bonne réponse change de place (aucune place n'en porte plus de 40 %) ; en séance 2, le protocole est replié
> pendant qu'on range les étapes et les boutons du simulateur ne sont pas dans l'ordre ; une seule erreur donne 7 / 8, ne
> valide pas l'activité et marque cette seule question « à revoir ».
>
> ```
> node tests_5e_C5.1-C5.3.mjs      →  30 / 30
> node tests_regle_311_5e_C5.1.mjs →  34 / 34
> ```

**Résultat : 22 / 22 réussis · aucune erreur JavaScript sur les deux pages.**

## Séquence (14 tests)

| # | Test | Résultat |
|---|---|---|
| 1 | Chargement, titre « Dépanner » + sous-titre en tête (règle d'or n°4 §1) | ✅ |
| 2 | Badges des 3 codes 5e_C5.1 / C5.2 / C5.3 | ✅ |
| 3 | Onglets séances : bascule vers S2 fonctionnelle | ✅ |
| 4 | Inspecteur visuel : clic des 6 zones → compteur 6/6 + verrou `__exp.inspection` | ✅ |
| 5 | Activité 1 : 8/8 avec verrou d'inspection actif | ✅ |
| 6 | Simulateur de réparation : étape jouée trop tôt → remise à zéro (0/6) | ✅ |
| 7 | Simulateur : les 6 étapes dans l'ordre → « 6/6 RÉPARÉ » + verrou `__exp.repare` | ✅ |
| 8 | Activité 2 : 8/8 (ordre du protocole + questions) avec verrou | ✅ |
| 9 | Activités 3 et 4 : 7/7 et 4/4 | ✅ |
| 10 | Barre de progression : 4/4 activités validées | ✅ |
| 11 | Sauvegarde localStorage puis rechargement : état intégralement restauré (verrous compris) | ✅ |
| 12 | Blocs règle d'or n°4 (« Prêt·e à t'entraîner ? » + « Bonus facultatif ») présents, après le bilan, avant le pied de page | ✅ |
| 13 | Tous les liens internes de la page pointent vers des fichiers existants | ✅ |
| 14 | Les 3 SVG référencés existent sur le disque | ✅ |

## QCM (8 tests)

| # | Test | Résultat |
|---|---|---|
| 15 | Chargement, titre « Dépanner », 30 questions annoncées | ✅ |
| 16 | Banque : 30 questions exactement, 10 par code | ✅ |
| 17 | Répartition des bonnes réponses A/B/C/D = 8/7/7/8 et `d[r]` vide pour chaque question | ✅ |
| 18 | 3 questions illustrées (règle images v2), fichiers SVG présents | ✅ |
| 19 | Chaque question : 4 options, explication, « à retenir », 3 distracteurs expliqués | ✅ |
| 20 | Une partie démarre et une réponse se joue réellement | ✅ |
| 21 | Clé localStorage `qcm_5e_C5.1-C5.3_depanner_lampadaire` | ✅ |
| 22 | Lien de retour vers la séquence valide | ✅ |

## Limites du rapport

Tests exécutés uniquement dans l'environnement ci-dessus (Chromium/Playwright).
Aucune compatibilité non testée n'est revendiquée (autres navigateurs : non testés).
La version 🅰 (maquette réelle) relève de l'enseignant et n'est pas testable ici.

## Reprise du 28/11/2026 — quatre questions sur document de plus, et un billet de sortie (n°345, n°330)

- `node tests_5e_C5.1-C5.3.mjs` : **36 / 36** (six tests neufs : le billet existe à la séance 3, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; au QCM, au moins six questions sur document, chaque document décrit, `documents_qcm.py --verifier` à
  jour). `node tests_regle_311_5e_C5.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `balayer_questions_qcm.mjs
  --apres` : 30 questions, 7 illustrées, 0 écart. Contrôles des QCM (aides comprises), des schémas (0 ✘), de
  l'aération, des règles d'or, du squelette, du mode mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C5.1-C5.3.mjs →  36 / 36
- tests_regle_311_5e_C5.1.mjs →  ══ 5e_C5.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 04/12/2026 — Le film du lampadaire, version sans numéros (activité 1)

Décision de Pascal du 04/12/2026 (« 1 et 2 OUI »). Le film de `5e_C4.1`, dans sa version sans numéros, posé sans copie
avant le dessin des six zones. Branche `fable/theme-2/lampadaire-3d-ailleurs`, partie de `main` du 04/12/2026. Lancé dans cette
session, avec Chromium, le 04/12/2026.

- `python3 tests_lampadaire_3d_depanner.py` (neuf) : **18 / 18** — la pose (adresses vers les fichiers sans numéros de `5e_C4.1`, qui existent ;
  aucune légende numérotée ; le texte dit un lampadaire qui marche, à comparer avec le lampadaire n°3 ; ce que le modèle simplifie) ; le lecteur (muet, sans boucle ni lecture
  automatique, `preload="none"`) ; dans Chromium : rien de demandé à l'ouverture, le film joué une fois jusqu'à sa
  dernière image, seul le `.mp4` demandé, l'épinglé qui ne copie pas le film, aucune erreur ni ressource distante, aucun
  débordement à 390 et 1 280 px, « mouvement réduit », mode mission ; à l'impression : bloc caché, **3 pages comme avant**.
- **Le banc sait échouer** (essai fait puis défait) : une source vers un fichier absent et une légende numérotée ajoutée
  donnent 16 / 18 et la sortie 1.
- `node tests_5e_C5.1-C5.3.mjs` : 36 / 36 · `node tests_regle_311_5e_C5.1.mjs` : 34 / 34.
- Contrôles verts : `controle_medias.py`, `controle_liens.py`, `controle_licence.py` ; sur la page :
  `controle_impression.mjs`, `controle_page_ouverte.mjs`, `controle_hors_ligne.mjs`, `controle_squelette.mjs`,
  `controle_mouvement.py` (M1 0, M2 0), `controle_debordement.py`.
- Captures avant/après à 390 px : `_generation/captures_film_lampadaire/`.

Non vérifié : que le film aide l'élève (cela se regarde en classe) ; sa lecture sur les postes du collège, sous Safari et
sur tablette.

## 05/12/2026 — Passe n°378 : la séance 3 découpée, les pièges repliés

Branche `fable/theme-2/cle378-lampadaire-c51`, partie de `main` du 05/12/2026 ; Chromium, 390 px.

**Ce qui change.** La séance 3 annonçait 64 minutes (reprise 3, essai 6, atelier 30, vélo 10, billet 5, bilan 10) : la
n°378 la découpe. **Séance 3** : reprise, essai « D'où vient le trou ? », atelier (39 min). **Séance 4** (nouvelle) :
une reprise de deux questions (la sécurité à l'atelier ; l'état normal qui sert de repère — choisies pour ne souffler ni
le vélo ni le billet : un premier jet, « la pièce en volume » et « la première étape », les soufflait, il a été
remplacé), le vélo, le billet de sortie, le Bonus, le bilan, le QCM. Les trois « ⚠ Pièges classiques » passent dans un
volet titré, ouvert à l'impression.

**Mesures** (`mesurer_charge.mjs`, mots visibles à 390 px), avant → après : S1 583 → 554 · S2 680 → 662 ·
**S3 1 714 → 805** · S4 → 1 068. Aucune séance au-delà de 1 200.

**Bancs** : `tests_cle378_5e_C5.1.py` (neuf) **11 / 11**, et il sait échouer (un volet ouvert : 10 / 11) ;
`tests_5e_C5.1-C5.3.mjs` 36 / 36 (le vélo et le billet attendus en séance 4) ; `tests_regle_311_5e_C5.1.mjs` 34 / 34 ;
`tests_lampadaire_3d_depanner.py` 18 / 18. **Contrôles** verts : squelette, reprise espacée (--strict), page ouverte,
élève qui ne lit pas, aération (--strict), impression, débordement, tactile, palette, mode mission (site).
Captures à 390 px dans `_generation/captures_cle378/` (le vélo avant ; la séance 4 après), regardées.

**Non fait** : la voix des consignes (n°379, sur le poste de Pascal) ; la séance 4 en classe ; le classeur de
progression de 5e (non modifié).

## 24/12/2026 — Le lampadaire qui marche, en film réaliste (n°397)

- `python3 tests_lampadaire_3d_depanner.py` (réécrit) : **20 / 20**, dont le banc commun des films **70 / 70** (deux pages, 1 366 et 390 px).
- Séquence 36 / 36, cle378 11 / 11, règle 311 34 / 34. Page imprimée : toujours trois pages A4.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 12 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 8 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_5e_C5.1.json`) : 23 mots — ouverture : 6, séance 1 : 12, séance 2 : 1, séance 3 : 2, séance 4 : 2. 1 renvoient au vocabulaire commun, 9 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 13 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 6 posée(s) (atelier de fabrication, impression 3d, inspection visuelle, protocole, état). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; « Ok » à 12 h 01 pour commencer par le lampadaire). Skill
`mots-en-relief`, « Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **69 gras dans le fil du texte.** 59 gardés : 51 sont la réponse d'une correction, les autres un titre de bloc, un numéro ou
  les trois verbes de la mission (« repérer », « réparer », « découvrir l'atelier » — trois consignes sur une ligne dépassent le
  repère de deux, ils restent en gras ordinaire).
- **10 retirés** (le mot reste, la balise part) : la première phrase de la situation, le long message cité du technicien (les
  guillemets suffisent), « qui marche », la question entière de l'activité sur la fabrication, le nom de la lampe torche,
  le comportement attendu d'une aide, et quatre phrases d'avertissement réduites à leurs mots décisifs.
- **5 mots codés** là où une phrase entière était en gras : quatre vigilances (« ne touche jamais », « jamais le secteur »
  deux fois, « ne branche pas ») et un verbe de consigne (« Explique »).
- **Vérifié** : texte inchangé (empreinte de l'outil) ; `controle_relief.py --strict` sans écart ; bloc et définitions à jour ;
  voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ; bancs du lot ; essai
  au doigt ; la situation et le billet de sortie regardés à 390 px.

Non fait : les notions du vocabulaire écrites sans relief à leur première rencontre hors des encadrés (elles sont souvent
dans une question de reprise, où un relief soufflerait). Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 7 lignes) ; décrire (s4, 1 ligne). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
