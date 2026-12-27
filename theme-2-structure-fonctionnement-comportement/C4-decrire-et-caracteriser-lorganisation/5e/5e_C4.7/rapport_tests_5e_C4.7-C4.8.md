# Rapport de tests — Lot 5e_C4.7 · C4.8 « Le réseau de la salle techno »

**Exécution réelle** le 05/08/2026, suite Playwright (Chromium headless).
v1.0 (lot initial) : 30/30 verts · v1.1 (rétrofit règle n°22, étape de conception act. 2) : 31/31 verts ·
**v1.2 (rétrofit audit externe, 08/08/2026) : suite dédiée de 24 vérifications, 24/24 vertes** — elle
contrôle les apports du rétrofit : domaine 1 du socle explicité, CRCN 2.3 présent, encadré « premier ping :
ne panique pas » visible en séance 3, valeurs annoncées comme réellement observées, variante 🅰 sur réseau
ISOLÉ, repère CRCN 5.1 verbatim conservé, bouton mode essentiel qui masque puis réaffiche le référentiel et
persiste après rechargement, billet d'entrée qui refuse le vide / oriente à 2 sur 3 / valide à 3 sur 3,
capsule de rattrapage présente, indicateur « prochaine étape ».
La v1.1 disait :
la suite vérifie désormais aussi le REFUS sans description de conception (SEQ-10a) et la validation 11/11
avec conception (SEQ-10b) · **v1.2 (finitions : recette illustrée en 4 vignettes, correctif de chevauchement
du schéma du facteur, socle et CRCN en toutes lettres) : 33/33 verts** — dont la présence des 8 figures,
des libellés intégraux du socle (D2/D4) et du repère CRCN verbatim (SEQ-07/07b/07c).
Seuls des tests réellement exécutés sont déclarés ici (barre qualité du dépôt).

> **Révision du 14/11/2026** (révision des trois thèmes, ligne 31 du suivi). Les questions posées par une liste déroulante
> sont des groupes de boutons radio (règle d'or n°300) et leurs propositions sont réécrites (n°144 : la bonne réponse
> était la plus longue 23 fois sur 35). La suite Playwright de 2026 n'est pas dans le dépôt ; un banc neuf l'est :
> `tests_5e_C4.7_questions.mjs` lit les réponses attendues dans la page (tables `ATT0` à `ATT5`) et vérifie que chaque
> réponse est une proposition unique, que sa place varie, qu'elle n'est jamais visiblement la plus longue, qu'une erreur
> est marquée « à revoir » sur sa seule question, que tout juste valide le billet et les activités 1 à 4, et que les
> réponses reviennent après rechargement.
>
> ```
> node tests_5e_C4.7_questions.mjs   →  20 / 20
> node tests_regle_311_5e_C4.7.mjs   →  34 / 34
> ```

## Séquence (16 tests)

| Test | Vérifie | Résultat |
|---|---|---|
| SEQ-01 | chargement sans erreur JS | ✔ |
| SEQ-02 | titre conforme à la charte (`Thème 2 · Martinique — 5e · Atelier : …`) | ✔ |
| SEQ-03/04/05 | blocs règle n°4 : « 🧠 Prêt·e à t'entraîner ? », UN SEUL bouton QCM, « 🎁 Bonus » | ✔ |
| SEQ-06 | navigation règle n°11 (⌂ Accueil, lien relatif) | ✔ |
| SEQ-07 | les 6 figures SVG de la page se chargent (naturalWidth > 0) | ✔ |
| SEQ-08/09 | bascule des onglets séance 2 et séance 3 | ✔ |
| SEQ-10a | **règle n°22** : act. 2 refusée sans la description de SA conception | ✔ |
| SEQ-10b | vérificateur act. 2 : 11/11 (4 questions-recette de conception + 7 de lecture) | ✔ |
| SEQ-11 | **VERROU** : act. 5 refusée avec 5 bonnes réponses mais SANS les 2 expériences du mini-simulateur | ✔ |
| SEQ-12 | **VERROU** : act. 5 validée après livraison normale + livraison en doublon réellement jouées | ✔ |
| SEQ-13 | sauvegarde locale : champ restauré après rechargement (clé `seq_5e_C4.7-C4.8_reseau_pt`) | ✔ |
| SEQ-14 | rappel de l'hypothèse de départ au bilan | ✔ |
| SEQ-15 | trace `__exp` du verrou persistante après rechargement | ✔ |
| SEQ-16 | le bouton QCM pointe un fichier existant | ✔ |

## QCM (11 tests)

| Test | Vérifie | Résultat |
|---|---|---|
| QCM-01 | chargement sans erreur JS | ✔ |
| QCM-02 | 30 questions | ✔ |
| QCM-03 | bonnes réponses réparties **8/7/7/8** sur A/B/C/D (`fix_r.js`, graine 5478) | ✔ |
| QCM-04 | répartition par code : 5e_C4.7 = 16 · 5e_C4.8 = 14 | ✔ |
| QCM-05 | 6 questions illustrées (règle images v2) | ✔ |
| QCM-06 | chaque question : 4 options, réfutation de CHAQUE distracteur, expl + exemple + erreur classique + à retenir | ✔ |
| QCM-07/08 | validation d'une réponse → correction détaillée affichée + tableau de bord mis à jour | ✔ |
| QCM-09 | sauvegarde locale restaurée après rechargement (clé `qcm_5e_C4.7-C4.8_reseau_pt`) | ✔ |
| QCM-10 | navigation « ← Séquence » (règle n°11) | ✔ |
| QCM-11 | les 6 images des questions existent sur le disque | ✔ |

## Synthèses (3 tests)

Chargement sans erreur JS des deux synthèses ; le schéma embarqué (`<object>`) existe. ✔

## Environnement et limites (honnêteté)

- Tests exécutés hors ligne : l'appel à la police Google Fonts échoue alors proprement
  (repli sur la police système) — non bloquant, identique aux autres lots du dépôt ;
  cet échec de ressource est journalisé mais non compté comme erreur.
- Non testé automatiquement : l'impression A4 (vérifiée visuellement), le rendu dans
  Packet Tracer lui-même (le fichier `5e_reseau_local_TECHNO-C4.pkt` a été construit et
  validé EN CONDITIONS RÉELLES dans Packet Tracer 8.2 : câblages verts, SSID TECHNO-C4,
  5 terminaux adressés, ping filaire < 1 ms et WiFi « Reply from » 4/4 (temps affichés dans la page : capture du
  11/12/2026, 5 à 133 ms),
  enveloppe PDU suivie en mode Simulation — session de pilotage du 05/08/2026 sur le
  poste enseignant).
- Script de test : suite Playwright du lot (30 vérifications v1) + suite dédiée du rétrofit audit
  (24 vérifications v1.2), toutes deux rejouables.
- Le rétrofit v1.2 ne touche NI le fichier `.pkt`, NI les figures, NI le QCM : ce sont des ajouts de
  texte, un bouton et un billet d'entrée. Les preuves de la v1.0 restent valables telles quelles.

## Reprise du 28/11/2026 — un billet de sortie (n°330)

- `node tests_5e_C4.7_questions.mjs` : **25 / 25** (cinq tests neufs : le billet existe à la séance 3 ; deux zones
  gardées et deux versions étayées ; deux critères, des contre-exemples, aucun bouton ; juste avant le Bonus ; la
  réponse survit au rechargement). `node tests_regle_311_5e_C4.7.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (P1 était à 1). `balayer_questions_qcm.mjs --apres` :
  30 questions, 0 écart. Contrôles des QCM, des schémas (0 ✘), de l'aération, des règles d'or, du squelette, du mode
  mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle, Packet Tracer.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C4.7_questions.mjs →  25 / 25
- tests_regle_311_5e_C4.7.mjs →  ══ 5e_C4.7 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 04/12/2026 — animation pas à pas « Une adresse pour la salle, une adresse pour le monde » (`#deux-adresses-pas-a-pas`)

Branche `fable/animations-reseau-martinique`, partie de `main` du 04/12/2026 (056830b), avec Chromium.

- `_outils/animation_scenes/poser.py --verifier` → 4 animations lues, chaque bloc est celui que sa fiche engendre
- `_outils/controle_lecteur_pas_a_pas.py` → 415 pages lues, 10 avec une animation : lecteur commun, à jour
- `_outils/lecteur_pas_a_pas/banc_lecteur.py` (ce lot) → 9 étapes parcourues à 1 280 et 390 px et sous « moins de mouvement », impression, lien direct : ✅
- bancs du lot rejoués après la pose : tests_5e_C4.7_questions.mjs 25 / 25 ; tests_regle_311_5e_C4.7.mjs 34 / 34
- mode mission, 390 px : écran 9 sur 22 de la séance 3, seule sur son écran ; « Suivant » y fait avancer l'animation
- comparés à `main`, page par page : `controle_axe.mjs`, `controle_page_ouverte.mjs`, `controle_squelette.mjs`, `controle_zoom_espacement.mjs`, `controle_schemas.mjs`, `controle_contraste_liens.mjs`, `audit_aeration.py --strict`, `controle_consignes_a_la_ligne.py --strict`, `eleve_qui_ne_lit_pas.py` → mêmes résultats, aucun refus nouveau
- chaque étape regardée à 390 px : `_generation/…/planche_390.webp`

Non exécuté : la voix (les prises SIWIS ne sont pas faites : voix de l'appareil, ou lecture) ; un vrai téléphone, Firefox, Safari ; l'essai en classe.

## Relecture ligne à ligne du 22/12/2026

- `node tests_5e_C4.7_questions.mjs` : **25 / 25**. `node tests_regle_311_5e_C4.7.mjs` : **34 / 34**.
  `banc_generique.mjs` : aucun refus. Activité 5 validée 5 / 5 après les deux essais du mini-simulateur.
- Le `.pkt` a été lu (sans Packet Tracer) : adresses, masques, SSID et ports conformes à la page.
- **Non vérifié dans Packet Tracer 8.2** : ce que répond exactement le ping pendant le doublon d'adresse, et la couleur
  des triangles à chaque bout du câble.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 1 vigilance(s) ; 0 lien(s) logique(s) ; 12 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 67 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **171 gras dans le fil du texte.** 168 gardés, dont 54 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **2 retirés** (le mot reste, la balise part) : « reçoit », « Relance le même ping une deuxième fois ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« réseau ISOLÉ ») ; 1 verbe de consigne (« Relance »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 10 lignes) ; identifier (ouverture, 13 lignes) ; décrire (s1, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 27/12/2026 : illustration de la salle réseau, validée par Pascal

- Contrôle ciblé : remplacement réversible de l'unique figure au byte près ; 21 scripts inchangés ; un seul src modifié sur 371 attributs src/href/poster/id. Alt et légende décrivent l'illustration fictive, source IA indiquée ; les 16 ordinateurs restent dans le scénario et non un inventaire visuel. Capture authentique Packet Tracer, questions, exercices, corrections, scripts et voix restent inchangés.
- PNG validé par Pascal : 1536 × 1024, SHA256 d013b8078f2fe007eb107cdf8f4ea86c88d89bff2ca8c97469b61186b913f3f4. Ancien fichier préservé. Nouvelle référence locale littérale dans la figure ; aucun changement moteur commun.
- Tests 390 px, coupure réseau, bancs Playwright historiques et Packet Tracer natif non exécutés avant fusion. Contrôle du déploiement à la suite.
