# Rapport de tests — Lot 4e_C6.1 · C6.3 « Ajuster le programme du jardin »

> **Mise à jour du 22/12/2026 — relecture ligne à ligne.** Relevés redessinés sans verdict, 4 verdicts à prédire avant le banc, remise en ordre des blocs facultative, QCM à 6 questions sur document. Suite rejouée : 36 / 36 (les 3 contrôles du QCM sur document, faits après le bilan, n'étaient jusque-là ni comptés ni montrés, et la suite sortait en 1) ; `tests_frontieres_arrosage_4e_C6.mjs` : 54 contrôles ; `tests_regle_311` : 34 / 34 ; mode mission : aucun refus.

**Environnement réel d'exécution** : Chromium (Playwright), viewport mobile 390×844,
pages chargées en `file://` (mode hors ligne — polices Google absentes, filtrées comme
attendu). Suite : `tests_lot11.js` — 23 tests, **tous réellement exécutés** le 24/07/2026.

> **Ce script n'est pas dans le dépôt et n'y a jamais été commité** (relevé du 31/08/2026 par
> `_outils/controle_rapports_tests.py`).
>
> **La suite est écrite, et elle est ici.** `tests_4e_C6.1-C6.3.mjs`, **29 contrôles**, rejoue
> les vingt-trois lignes ci-dessous : le **banc de scénarios** conduit scénario par scénario —
> en commençant volontairement par le nº2, pour vérifier que l'ordre est bien libre —, le refus
> de l'activité 3 tant que les quatre scénarios ne sont pas joués, les quatre activités et
> l'algorigramme remplis avec les réponses **lues dans la page**, le rechargement verrou compris,
> puis le QCM ouvert et joué.
>
> ```
> node tests_4e_C6.1-C6.3.mjs      →  29 / 29
> ```
>
> Six contrôles s'ajoutent au tableau d'origine : aucun verrou ouvert au chargement (n°226), les
> 27 champs extraits de la page et non recopiés, l'algorigramme remis dans l'ordre, les coches
> des onglets, les réfutations parallèles vérifiées question par question, et l'absence de boîte
> modale ou de requête échouée.
>
> *Le pilote n'y devine pas dans quel onglet vit un champ : il ouvre les onglets jusqu'à ce que
> le champ soit visible. Une première version avait supposé la répartition, et s'est trompée.*

**Résultat : 23 / 23 réussis · aucune erreur JavaScript · aucune requête locale échouée.**

## Séquence (15 tests)

| # | Test | Résultat |
|---|---|---|
| 1 | Chargement, titre « Ajuster le programme du jardin » + sous-titre en tête (règle d'or n°4 §1) | ✅ |
| 2 | Badges des 2 codes 4e_C6.1 / 4e_C6.3 | ✅ |
| 3 | Onglets séances : bascule vers S2 fonctionnelle | ✅ |
| 4 | Activité 1 : 5/5 (anomalies + causes logicielles) | ✅ |
| 5 | Activité 2 : 5/5 (algorithme corrigé : hystérésis + plage horaire) | ✅ |
| 6 | Vérificateur 3 SANS scénarios joués : refus + rappel du banc (verrou actif) | ✅ |
| 7 | Banc de test : ordre LIBRE accepté (scénario 2 joué en premier → 1/4) | ✅ |
| 8 | Banc : les 4 scénarios joués → programme validé en simulation + verrou `__exp.scen` | ✅ |
| 9 | Activité 3 : 6/6 (verdicts + sauvegarde + non-régression) avec verrou | ✅ |
| 10 | Activité 4 : 4/4 (transfert lampadaire) | ✅ |
| 11 | Barre de progression : 4/4 activités validées + coches des 2 onglets | ✅ |
| 12 | Sauvegarde localStorage puis rechargement : état intégralement restauré (verrou compris) | ✅ |
| 13 | Blocs règle d'or n°4 (« Prêt·e » + « Bonus ») après le bilan, avant le pied de page, UN SEUL bouton QCM | ✅ |
| 14 | Tous les liens internes (dont LOT 10, 4e_C6.2 et 4e_C4.1) pointent vers des fichiers existants | ✅ |
| 15 | Les 3 SVG référencés existent sur le disque | ✅ |

## QCM (8 tests)

| # | Test | Résultat |
|---|---|---|
| 16 | Chargement, titre « Ajuster le programme du jardin », 30 questions annoncées | ✅ |
| 17 | Banque : 30 questions exactement, 15 par code | ✅ |
| 18 | Répartition des bonnes réponses A/B/C/D = 8/7/7/8 (graine 57, `_outils/fix_r.js`) et `d[r]` vide pour chaque question | ✅ |
| 19 | 3 questions illustrées (règle images v2) | ✅ |
| 20 | Chaque question : 4 options, explication, exemple, erreur, « à retenir », 3 distracteurs expliqués | ✅ |
| 21 | Une partie démarre et une réponse se joue réellement (correction affichée) | ✅ |
| 22 | Clé localStorage `qcm_4e_C6.1-C6.3_ajuster_programme_jardin` | ✅ |
| 23 | Lien de retour vers la séquence valide | ✅ |

## Limites du rapport

Tests exécutés uniquement dans l'environnement ci-dessus (Chromium/Playwright).
Aucune compatibilité non testée n'est revendiquée (autres navigateurs : non testés).
La version 🅰 (programme réel Vittascience/mBlock + maquette) relève de l'enseignant
et n'est pas testable ici. La séquence modèle 4e_C6.2 n'a pas été modifiée et n'entre
pas dans le périmètre de ce rapport.

## Reprise du 28/11/2026 — quatre questions sur document de plus, et un billet de sortie (n°345, n°330)

- `node tests_4e_C6.1-C6.3.mjs` : **32 / 32** (six tests neufs : le billet existe à la séance 2, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; au QCM, au moins six questions sur document, chaque document décrit, `documents_qcm.py --verifier` à
  jour). `node tests_regle_311_4e_C6.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `balayer_questions_qcm.mjs
  --apres` : 30 questions, 7 illustrées, 0 écart. Contrôles des QCM (aides comprises : `poser.py --verifier` à jour),
  des schémas (0 ✘, 0 ⚠), de l'aération, des règles d'or, du squelette, du mode mission, des liens et des statuts :
  verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.



## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C6.1-C6.3.mjs →  32 / 32
- tests_regle_311_4e_C6.1.mjs →  ══ 4e_C6.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 4 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 20 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_4e_C6.1.json`) : 26 mots — ouverture : 15, séance 1 : 10, séance 2 : 1. 0 renvoient au vocabulaire commun, 15 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 11 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 9 posée(s) (algorigramme, battement, comportement, donnée, programme, sauvegarder, seuil, spécifier). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **71 gras dans le fil du texte.** 59 gardés, dont 36 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **11 retirés** (le mot reste, la balise part) : « modifies », « Trois semaines après le remplacement du capteur… », « Cette fois, le défaut est dans le… », « TESTEZ-les en simulation avant de toucher au… », « interrupteur que la carte actionne toute seule », « très basse tension uniquement — jamais le… », « Elles ne sont pas notées et ne… », « éclairement », « capteur étalonné », « valeur relative », « hystérésis (comparaison à deux seuils) ».
- **4 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 notions (« lux », « hystérésis ») ; 1 vigilance (« jamais le secteur ») ; 1 verbe de consigne (« TESTEZ-les »).
- **Vocabulaire** : « lux ». Lexique régénéré.
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 8 lignes) ; relever (ouverture, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
