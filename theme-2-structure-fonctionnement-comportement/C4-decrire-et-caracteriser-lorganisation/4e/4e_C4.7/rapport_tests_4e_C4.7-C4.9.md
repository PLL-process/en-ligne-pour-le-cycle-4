# Rapport de tests — Lot 4e_C4.7 · C4.8 · C4.9 « SOS serre : l'objet connecté muet »

**Version 2** (refonte après audit pédagogique externe).
**Exécution réelle** le 08/08/2026, suite Playwright (Chromium headless) : **54/54 verts**.
Seuls des tests réellement exécutés sont déclarés ici (barre qualité du dépôt).

> **Révision du 14/11/2026** (révision des trois thèmes, ligne 30 du suivi). Les questions posées par une liste déroulante
> sont des groupes de boutons radio (règle d'or n°300) et leurs propositions sont réécrites (n°144 : la bonne réponse
> était la plus longue 32 fois sur 40). La suite Playwright de 2026 n'est pas dans le dépôt ; un banc neuf l'est :
> `tests_4e_C4.7_questions.mjs` lit les réponses attendues dans la page (tables `ATT0` à `ATT5`) et vérifie que chaque
> réponse est une proposition unique, que sa place varie, qu'elle n'est jamais visiblement la plus longue, qu'une erreur
> est marquée « à revoir » sur sa seule question, que tout juste valide le passeport et les activités 1 à 3, et que les
> réponses reviennent après rechargement.
>
> ```
> node tests_4e_C4.7_questions.mjs   →  20 / 20
> node tests_regle_311_4e_C4.7.mjs   →  34 / 34
> ```
La v1 déclarait 36/36 le 07/08/2026 ; la suite a été étendue de 18 vérifications pour couvrir
les nouveautés de la v2 (4e séance, passeport, mode essentiel, fichiers .pkt, défi).

## Séquence (36 tests)

| Test | Vérifie | Résultat |
|---|---|---|
| SEQ-01 | chargement sans erreur JS | ✔ |
| SEQ-02 | titre conforme à la charte (`Thème 2 · Martinique — 4e · Atelier : …`) | ✔ |
| SEQ-03/04/05 | blocs règle n°4 : « 🧠 Prêt·e à t'entraîner ? », UN SEUL bouton QCM, « 🎁 Bonus » | ✔ |
| SEQ-06 | navigation règle n°11 (⌂ Accueil, lien relatif) | ✔ |
| SEQ-07 | les **14** figures SVG de la page se chargent (naturalWidth > 0) | ✔ |
| SEQ-07b | libellés intégraux du socle (D2/D4) présents | ✔ |
| SEQ-07c | CRCN 5.1 en toutes lettres + repère officiel verbatim | ✔ |
| SEQ-07e | CRCN **2.3 et 5.2** (compétences citées par le programme) présentes | ✔ |
| SEQ-07f | **domaine 1** du socle explicité dans la page | ✔ |
| SEQ-07g | durée annoncée « 4 séances de 55 min » | ✔ |
| SEQ-07d | les 3 libellés officiels 4e_C4.7/C4.8/C4.9 cités en entier | ✔ |
| SEQ-08/09 | bascule des onglets séance 2 et séance 3 | ✔ |
| SEQ-09b/09c | l'onglet **séance 4** s'active ; la page expose bien 4 onglets de séance | ✔ |
| SEQ-09d/09e | **mode essentiel** : le bouton masque puis réaffiche référentiel/corrections/approfondissements | ✔ |
| SEQ-09f | **passeport réseau** : le vérificateur refuse les réponses vides et oriente | ✔ |
| SEQ-10a | **règle n°22** : act. 1 refusée sans le plan d'adressage rédigé | ✔ |
| SEQ-10b | vérificateur act. 1 : 9/9 (4 étapes-recette de conception + 5 de lecture) + production | ✔ |
| SEQ-11 | **VERROU** : act. 4 refusée avec 5 bonnes réponses + diagnostic rédigé mais SANS les 2 consultations de la clinique | ✔ |
| SEQ-12 | **VERROU** : act. 4 validée après ping réussi + cas « mauvaise rue » réellement joués | ✔ |
| SEQ-13 | sauvegarde locale : champ restauré après rechargement (clé `seq_4e_C4.7-C4.9_sos_serre_pt`) | ✔ |
| SEQ-14 | rappel de l'hypothèse de départ au bilan | ✔ |
| SEQ-15 | trace `__exp` du verrou persistante après rechargement | ✔ |
| SEQ-16 | le bouton QCM pointe un fichier existant | ✔ |
| SEQ-17 | le lien de téléchargement du fichier fourni `4e_serre_TECHNO-C4.pkt` existe | ✔ |

## QCM (11 tests)

| Test | Vérifie | Résultat |
|---|---|---|
| QCM-01 | chargement sans erreur JS | ✔ |
| QCM-02 | 30 questions | ✔ |
| QCM-03 | bonnes réponses réparties **8/7/7/8** sur A/B/C/D (`fix_r.js`, graine 4789) | ✔ |
| QCM-04 | répartition par code : 4e_C4.7 = 10 · 4e_C4.8 = 10 · 4e_C4.9 = 10 | ✔ |
| QCM-05 | 7 questions illustrées (règle images v2) | ✔ |
| QCM-06 | chaque question : 4 options, réfutation de CHAQUE distracteur, expl + exemple + erreur classique + à retenir | ✔ |
| QCM-07/08 | validation d'une réponse → correction détaillée affichée + tableau de bord mis à jour | ✔ |
| QCM-09 | sauvegarde locale restaurée après rechargement (clé `qcm_4e_C4.7-C4.9_sos_serre_pt`) | ✔ |
| QCM-10 | navigation « ← Séquence » (règle n°11) | ✔ |
| QCM-11 | les 7 images des questions existent sur le disque | ✔ |

## Synthèses (4 tests)

Chargement sans erreur JS des deux synthèses ; les schémas embarqués (`<object>`) existent. ✔

## Fichiers Packet Tracer et séance 4 (tests ajoutés en v2)

| Test | Vérifie | Résultat |
|---|---|---|
| SEQ-17-* | les 4 nouveaux fichiers `.pkt` (DEPART, PANNE_A, PANNE_B, PANNE_C) sont présents dans le dossier | ✔ |
| SEQ-17b | **tous** les liens `.pkt` de la page pointent un fichier réellement présent | ✔ |
| SEQ-18 | le défi sans tutoriel expose bien `e5_defi` (choix du test) et `e5_preuve` (justification) | ✔ |
| SEQ-19 (×4) | le défi **accepte les trois preuves honnêtes** (ping, PDU, « l'un ou l'autre ») et **refuse** « aucun test : si les câbles sont verts, c'est forcément bon » | ✔ |

## Environnement et limites (honnêteté)

- Tests exécutés hors ligne : l'appel à la police Google Fonts échoue alors proprement
  (repli sur la police système) — non bloquant, identique aux autres lots du dépôt ;
  cet échec de ressource est journalisé mais non compté comme erreur.
- Non testé automatiquement : l'impression A4 (vérifiée visuellement), le rendu dans
  Packet Tracer lui-même. La suite vérifie la **présence** des cinq fichiers `.pkt` et la
  validité de leurs liens, pas leur contenu — celui-ci a été validé à la main, dans le
  logiciel, sur le poste enseignant.
- **Validation EN CONDITIONS RÉELLES dans Packet Tracer 8.2** (sessions des 06, 07 et
  08/08/2026, poste enseignant, pilotage à distance) :
  - `4e_serre_TECHNO-C4.pkt` — 5 équipements adressés (plan .10→.100, passerelle
    192.168.20.1), pings mesurés (`<1ms`→`12ms`, TTL=128, 0% loss) ;
  - `4e_serre_DEPART.pkt` — les 4 terminaux vidés un par un (IP, masque, passerelle),
    état vérifié fenêtre par fenêtre par capture avant l'enregistrement, câblage intact
    (liens verts) ;
  - `4e_serre_PANNE_A.pkt` — capteur en 192.168.21.50, `ping 192.168.20.50` → **100% loss
    vérifié** ;
  - `4e_serre_PANNE_B.pkt` — Port Status de l'imprimante sur Off, **triangle rouge observé** ;
  - `4e_serre_PANNE_C.pkt` — capteur au masque 255.255.255.240, `ping 192.168.20.50` →
    **100% loss vérifié**.
- **Ce qui n'a PAS pu être fait** (et qui est donc absent du lot) : la panne « doublon
  d'adresse IP ». L'interface de Packet Tracer 8.2 refuse la saisie d'une adresse déjà
  utilisée sur le réseau (« This address is already used in the network. ») et vide le
  champ ; le doublon est donc traité à l'oral et en bonus, pas en fichier. La panne
  « adressage (masque) » l'a remplacée.
- Script de test : suite Playwright du lot (54 vérifications), rejouable.

## Reprise du 28/11/2026 — neuf questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_4e_C4.7_questions.mjs` : **28 / 28** (huit tests neufs : le billet existe à la séance 4, juste avant le
  Bonus ; deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse
  survit au rechargement ; pour chacun des QCM d'adressage et de Zigbee, au moins six questions sur document, chaque
  document décrit ; `documents_qcm.py --verifier` à jour). `node tests_regle_311_4e_C4.7.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 à 2, P1 et E1 à 1). La q28 du QCM Zigbee annonçait
  « ces quatre liaisons » au-dessus d'une réponse à trois critères : réécrite, et sa notion renommée (piège reposé).
- `controle_unites.py` : 0 (les unités de débit nommées dans le sous-titre du document et dans sa description).
- `audit_aeration.py --strict` : 0 (une phrase de technicien de l'activité 5 cousait trois idées par « ; » : coupée).
- `balayer_questions_qcm.mjs --apres` : 120 questions des quatre QCM, 0 écart. Contrôles des QCM (aides comprises),
  des schémas (0 ✘), des règles d'or, du squelette, du mode mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle, Packet Tracer.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C4.7_questions.mjs →  28 / 28
- tests_regle_311_4e_C4.7.mjs →  ══ 4e_C4.7 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 04/12/2026 — animation pas à pas « Trois adresses, trois diagnostics » (`#trois-adresses-pas-a-pas`)

Branche `fable/animations-reseau-martinique`, partie de `main` du 04/12/2026 (056830b), avec Chromium.

- `_outils/animation_scenes/poser.py --verifier` → 4 animations lues, chaque bloc est celui que sa fiche engendre
- `_outils/controle_lecteur_pas_a_pas.py` → 415 pages lues, 10 avec une animation : lecteur commun, à jour
- `_outils/lecteur_pas_a_pas/banc_lecteur.py` (ce lot) → 8 étapes parcourues à 1 280 et 390 px et sous « moins de mouvement », impression, lien direct : ✅
- bancs du lot rejoués après la pose : tests_4e_C4.7_questions.mjs 28 / 28 ; tests_regle_311_4e_C4.7.mjs 34 / 34
- mode mission, 390 px : dernier écran de la séance 3 (11 sur 11), seule sur son écran ; « Suivant » y fait avancer l'animation
- comparés à `main`, page par page : `controle_axe.mjs`, `controle_page_ouverte.mjs`, `controle_squelette.mjs`, `controle_zoom_espacement.mjs`, `controle_schemas.mjs`, `controle_contraste_liens.mjs`, `audit_aeration.py --strict`, `controle_consignes_a_la_ligne.py --strict`, `eleve_qui_ne_lit_pas.py` → mêmes résultats, aucun refus nouveau
- chaque étape regardée à 390 px : `_generation/…/planche_390.webp`

Non exécuté : la voix (les prises SIWIS ne sont pas faites : voix de l'appareil, ou lecture) ; un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 1 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 48 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_4e_C4.7.json`) : 16 mots — ouverture : 11, séance 1 : 2, séance 2 : 2, séance 3 : 1. 0 renvoient au vocabulaire commun, 9 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 7 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 8 posée(s) (adresse ip, commutateur, masque, panne, passerelle, ping, plan d'adressage). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **169 gras dans le fil du texte.** 148 gardés, dont 44 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **20 retirés** (le mot reste, la balise part) : « dépanne », « aucune mesure n'arrive », « Firmin, le gestionnaire du réseau », « adresse IP fixe », « simulation », « conçois d'abord », « surligne la partie « rue » et… », « prévue au plan mais non installée », « Ton point de départ dépend du geste… », « objet connecté qu'on doit pouvoir joindre à… », « Relance une deuxième fois le même ping… », « valeurs réellement observées pendant notre simulation Packet… », « vrai métier », « une panne différente », « Tu ne sais pas laquelle tu reçois. », « l'adresse de l'imprimante est parfaite », « ajouter le test qui manque », « validé », « choisir soi-même le bon test », « rouges ».
- **4 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 vigilances (« regarder seulement », « non installée ») ; 2 verbes de consigne (« surligne », « Relance »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 11 lignes) ; identifier (ouverture, 2 lignes) ; décrire (s1, 3 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 27/12/2026 — Situation déclenchante, illustration premium

- Comparaison avant/après présentée et explicitement validée par Pascal à 15 h 53. Image originale préservée.
- PNG final effectivement décodé (1536 × 1024), SHA256 `ef6cf35a720eb9a42abfb163156a95dd9f30046f9442cdd2e72dad16b678edd2`. Contrôle visuel : capteur, imprimante et ordinateur distincts, élèves fictifs, pas de téléphone ni d'indice de la cause de la panne. La scène n'est pas une photographie réelle de l'établissement.
- Comparaison textuelle réversible : seule la figure d'ouverture change (src, alt, source en légende) ; 21 scripts strictement identiques, 436 attributs src/href/poster/id, un seul src différent. Questions, manipulations, données, corrigés, simulations, fichiers .pkt, captures et voix préservés.
- Non rejoués dans cette passe avant publication : bancs historiques, hors ligne et tablette réelle.
