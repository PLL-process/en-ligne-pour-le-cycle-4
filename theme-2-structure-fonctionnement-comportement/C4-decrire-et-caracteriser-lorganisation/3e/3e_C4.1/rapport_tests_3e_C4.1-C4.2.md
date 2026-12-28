# Rapport de tests — Lot 3e_C4.1 + C4.2 « L'énergie de la station »

**Date** : 2026-07-23 · **Agent** : Fable (Thème 2) · **Outil** : Playwright
(Chromium headless), viewport mobile 390×844 · **Verdict global : 23 / 23 ✅**


> **Correction du 31/08/2026 — le verrou expérientiel s'ouvrait en partie tout seul.**
> `_outils/controle_verrous.mjs`, écrit ce jour-là, ouvre chaque séquence du dépôt dans un
> navigateur neuf et lit `window.__exp` juste après le chargement. Cette page en portait déjà
> la clé `suffisant` **avant tout geste** : la fonction d'affichage du simulateur était appelée à
> l'initialisation et enregistrait l'état affiché comme une observation. Le verrou de
> l'activité concernée s'ouvrait donc en partie sans que l'élève ait rien manœuvré, ce que la
> règle d'or n°226 interdit. La fonction ne trace plus que sur un geste ; vérifié : `__exp`
> est vide à l'ouverture, et se remplit dès le premier mouvement de curseur.
Conformément au prompt maître : tous les tests listés ont été **réellement
exécutés** le jour de la livraison (script `tests_lot06.js`). **Ce script n'est pas dans le dépôt et n'y a jamais été commité** (relevé du 31/08/2026).

> **La suite est écrite, et elle est ici.** `tests_3e_C4.1-C4.2.mjs`, **23 contrôles**, rejoue
> les vingt-trois lignes ci-dessous.
>
> Elle s'attarde sur ce que ce lot a d'unique : son verrou exige **deux essais de sens
> contraire**. La suite vérifie le refus (« fais VRAIMENT les deux essais »), puis règle le
> simulateur aux **bornes réelles de ses curseurs** — la plus petite batterie avec la plus
> grosse consommation, qui rend « ❌ Station muette après 12 h » ; puis l'inverse, qui rend
> « ✅ La station tient les 72 h ». Les deux clés `insuffisant` et `suffisant` apparaissent
> alors, et l'activité se valide.
>
> ```
> node tests_3e_C4.1-C4.2.mjs      →  23 / 23
> ```
>
> Les **35 champs** de réponse sont extraits des `CHECKS` de la page selon quatre conventions,
> dont celle des « intrus » : un `new Set` de deux champs et les deux valeurs qu'il doit
> contenir. Seule la justification en prose est rédigée par le test — et les contraintes
> qu'elle doit croiser sont lues dans le code de la page.

 Un défaut réel a été détecté par la
suite (lien inter-dossiers vers la séquence station) et corrigé avant livraison ;
la suite complète a été rejouée après correction.

## Séquence (13 tests)

| Test | Résultat |
|---|---|
| Chargement sans erreur JS | ✅ |
| Rappel d'hypothèse affiché | ✅ |
| Act. 1 élaboration (5 blocs + 4 natures + 2 intrus) : 11/11 | ✅ |
| **Verrou expérientiel** : refus de valider sans l'essai insuffisant | ✅ |
| Simulateur : 20 Ah → ❌ 40 h · 40 Ah → ✅ 72 h tenus | ✅ |
| Act. 2 validée (432 Wh, 36 Ah, choix 40 Ah + 2 essais réels) | ✅ |
| Act. 3 contraintes du site : 5/5 | ✅ |
| Act. 4 matériaux/procédés (8 choix + justification à 2 contraintes) | ✅ |
| Act. 5 réinvestissement borne du stade | ✅ |
| Progression 5/5 + coches des 2 séances | ✅ |
| Reprise après rechargement (réponses, validations, essais __exp) | ✅ |
| Zéro lien local cassé (défaut détecté puis corrigé, suite rejouée) | ✅ |
| Zéro erreur JS après l'ensemble des interactions | ✅ |

## QCM (5 tests)

| Test | Résultat |
|---|---|
| Chargement sans erreur JS · 30 questions | ✅ |
| Bonnes réponses réparties A/B/C/D = 8/8/7/7 | ✅ |
| 3 questions illustrées, SVG présents sur le disque | ✅ |
| Parcours 30/30 → 20,0/20 · bilan par 2 codes | ✅ |
| Zéro erreur JS après le scénario complet | ✅ |

## Synthèses (2) et index (3)

Synthèses élève/professeur : chargement sans erreur, schémas présents ✅.
Index : badge NEW sur 3e_C4.1 + compétence C4, ancre auto-ouverte/ciblée,
pointeur 3e_C4.2 badgé ✅.

## Limites connues

- Google Fonts inaccessible dans le bac à sable (polices de repli, sans incidence).
- Version 🅰 (panneau + batterie + multimètre réels) non testable en sandbox :
  annoncée comme option, très basse tension uniquement.

## Complément (v2, demande Pascal)

Activité bonus « Loi d'Ohm » ajoutée (I = P÷U, U = R×I, choix du fusible —
hors barre de progression) et correctif d'affichage du bouton QCM du bilan
(débordement multi-lignes, corrigé aussi sur les séquences 5e au même gabarit).
Tests rejoués : bonus validé 3/3, progression inchangée (5 activités), zéro
erreur JS, display:block confirmé sur le bouton.

## 15/11/2026 — Les chaînes sous les yeux (étiquettes posées dans le schéma)

Les questions de la chaîne se jouent dans le schéma lui-même (outil commun `_outils/chaine_a_completer/`) : l'élève
pose les étiquettes dans les blocs, sous les blocs et sur les flèches ; ce qu'il a trouvé reste écrit à l'étape suivante.

- Bancs du lot : verts (le banc de la séquence trouve un groupe posé dans le schéma à son schéma).
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus ; les schémas joués en étiquettes.
- `python3 _outils/controle_chaine_a_completer.py` : ✅.

Non exécuté : un vrai téléphone, une vraie tablette, Firefox, Safari.

## 15/11/2026 — le secteur entre par la gauche

Remarque de Pascal sur le schéma de l'alimentation : le secteur arrivait par la droite. Le bloc du secteur passe en haut
à gauche de la carte de basculement, sa flèche part du bord gauche ; au téléphone, le secteur à gauche, la batterie à
droite. `node tests_3e_C4.1-C4.2.mjs` : **23 / 23** ; `node tests_regle_311_3e_C4.1.mjs` : **34 / 34** ; banc générique
du mode mission : aucun refus.


## 18/11/2026 — L'activité 1 élaborée par l'élève, la séquence en trois séances

Décisions de Pascal sur l'audit externe du 17/11 :
- **L'activité 1 fait élaborer la chaîne, fonctions comprises.** Les blocs sont vides : a) l'élève place les composants
  d'après les branchements (les légendes nomment la place du bloc, et non plus sa fonction) ; b) il nomme la fonction de chaque
  bloc (CONVERTIR, ALIMENTER, STOCKER, DISTRIBUER, et TRANSMETTRE de trop) ; c) les natures ; d) les intrus. Le gabarit à
  imprimer est muet lui aussi (`Images/chaine_energie_a_elaborer_muet.svg`, engendré par
  `_outils/regenerer_chaines_energie.py gabarit_muet`). Le critère passe à 16 / 16 ; la correction donne, bloc par bloc,
  le composant et la fonction, et dessine la chaîne complète.
- **Trois séances** : S1 l'activité 1 (35 min) ; S2 les activités 2 et 3, le Bonus loi d'Ohm ; S3 les activités 4 et 5,
  puis Bonus, bilan et QCM.

Rejoué : `node tests_3e_C4.1-C4.2.mjs` **25 / 25** ; `node tests_regle_311_3e_C4.1.mjs` **34 / 34** ; banc générique du
mode mission : aucun refus (3 séances) ; `banc_mission.mjs` 50 / 50 ; `controle_squelette.mjs`,
`controle_chaine_a_completer.py`, `controle_schema_sous_les_yeux.py`, `controle_navigation_seances.py`,
`controle_correction_complete.py`, `controle_mode_essentiel.py`, `controle_hors_ligne.mjs`, `controle_axe.mjs` : verts ;
`mesurer_charge.mjs` : aucune séance au-delà de 1 200 mots ; `banc_papier.py` : chaque séance imprimée, sans champ d'écran.

## Reprise du 28/11/2026 — quatre questions sur document de plus, et un billet de sortie (n°345, n°330)

- `node tests_3e_C4.1-C4.2.mjs` : **30 / 30** (cinq tests neufs : le billet existe à la séance 3, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; au moins six questions sur document ; `documents_qcm.py --verifier` à jour de la séquence).
  `node tests_regle_311_3e_C4.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). La q30 citait le code du lot,
  la q11 renvoyait « au simulateur » : réécrites. `balayer_questions_qcm.mjs --apres` : 30 questions, 7 illustrées,
  0 écart. Contrôles des QCM (aides comprises), des schémas (0 ✘), de l'aération, des règles d'or, du squelette, du
  mode mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C4.1-C4.2.mjs →  30 / 30
- tests_regle_311_3e_C4.1.mjs →  ══ 3e_C4.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 1 notion(s) — OST ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 4 verbe(s) de consigne ; 1 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 8 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).
- **Déjà rouge avant la passe, même résultat : epingle.** Ces contrôles ont été rejoués sur la page d'avant la passe : même résultat, la passe n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_3e_C4.1.json`) : 28 mots — ouverture : 14, séance 1 : 2, séance 2 : 8, séance 3 : 4. 1 renvoient au vocabulaire commun, 19 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 8 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 14 posée(s) (chaîne d'énergie, contrainte, convertir, courant, dimensionner, distribuer, matériau, wattheure (Wh)). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).
- **Déjà rouge avant la passe, même résultat : epingle.** Ces contrôles ont été rejoués sur la page d'avant : même résultat, ce lot n'y change rien.

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **49 gras dans le fil du texte.** 40 gardés, dont 32 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **8 retirés** (le mot reste, la balise part) : « seule », « la station a bien un petit panneau… », « concevoir l'alimentation AUTONOME de la station », « Elles ne sont pas notées et ne… », « actionneurs de sortie », « Pourquoi la batterie se décharge-t-elle seulement pendant… », « Qu'est-ce qui les distingue ? Réponds avec… », « en série ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« jamais ») ; 1 verbe de consigne (« Réponds »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.
- **Déjà rouge avant la passe, même résultat : epingle.** Ces contrôles ont été rejoués sur la page d'avant : même résultat, le tri n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 11 lignes) ; identifier (s1, 1 ligne) ; décrire (ouverture, 1 ligne) ; relever (s3, 1 ligne). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot (déjà rouge avant la passe, même résultat : epingle — rejoué sur le lot avant la passe : même résultat).

## 25/12/2026 — L'épinglé « 📌 Revoir le document et la consigne » est posé (n°375)

Demande de Pascal (25/12/2026, 6 h 27 : « 1 ») : poser le bloc de l'épinglé dans les trois séquences qui ne l'avaient pas
(3e C4.1, 3e C8.1, 5e C7.5). En novembre, l'outil n'avait été posé que sur les pages qui avaient une question loin de son
contexte ; ces trois pages ont reçu depuis des reprises, des billets de sortie et des activités plus longues.

- **Ce que l'élève voit**, en page complète seulement : au-dessus d'une série de questions plus haute que l'écran, un dépliant collé en haut, qui rouvre le document et la consigne sans remonter. Rien en mode mission, rien à l'impression.
- **La page** : seul le bloc de `_outils/epingle_contexte/` est ajouté, avant `</head>` ; aucune ligne retirée, le texte lu par l'élève est le même (comparé, balises retirées).
- **Vérifié** : 16 épinglés fabriqués, 11 montrés à 390 px séance par séance, 10 à 1 280 px ; aucun défilement de côté, aucune erreur ; `banc_epingle.mjs` 23 / 23 ; mode mission joué écran par écran (mode mission : 1 page(s) jouées écran par écran, aucun refus) ; contrôles de la page et bancs du lot rejoués avant et après ; mesure n°375 : 0 question(s) sur 2, dans 0 page(s), dont le contexte sort de la fenêtre — candidates à relire (n°375, en essai : mesure, aucun refus).
- **Non vérifié** : un vrai téléphone ; ce qu'en font des élèves.


## 27/12/2026 — Visuel station en panne (validé par Pascal)

Avant : station peu identifiable, panneau et alerte peu visibles. Après : station de l'univers pédagogique déjà validé, voyant éteint, panneau modeste existant, gaine, relief littoral documenté. L'image ne démontre ni sécurité réelle ni autonomie. PNG 1536 × 1024 décodé et inspecté, original conservé. Vérification statique : rétablir l'ancienne figure restitue exactement le HTML ; 23 blocs script identiques ; 429 → 431 attributs src/href/poster/id, un src et deux liens de provenance. Aucun exercice, film, voix, schéma, composant partagé ou synthèse modifié. Recette Pages et navigateur à vérifier après fusion. Non testé sur appareil réel ni en classe.
