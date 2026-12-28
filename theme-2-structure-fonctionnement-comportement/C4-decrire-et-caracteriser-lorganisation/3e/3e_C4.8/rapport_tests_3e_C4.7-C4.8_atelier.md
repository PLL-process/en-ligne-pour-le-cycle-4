# Rapport de tests — Lot 3e_C4.7 · C4.8 « Le pont numérique Martinique → New York »

**Exécution réelle** le 07/08/2026, suite Playwright (Chromium headless) : **37/37 verts**.
**Rétrofit audit externe du 08/08/2026** : suite dédiée de **25 vérifications, 25/25 vertes** — domaine 1 du
socle explicité, CRCN 2.3 présent, repère CRCN 5.1 verbatim et niveau 3 maintenus, variante 🅰 sur réseau
ISOLÉ, mode essentiel qui masque puis réaffiche le référentiel et persiste après rechargement, billet
d'entrée qui refuse le vide / oriente à 2 sur 3 / valide à 3 sur 3, capsule de révision de 4e, indicateur
« prochaine étape ». Le rétrofit ne touche NI le fichier `.pkt`, NI les figures, NI le QCM : les preuves de
la v1 restent valables telles quelles.
Seuls des tests réellement exécutés sont déclarés ici (barre qualité du dépôt).

## Séquence (23 tests)

| Test | Vérifie | Résultat |
|---|---|---|
| SEQ-01 | chargement sans erreur JS | ✔ |
| SEQ-02 | titre conforme à la charte (`Thème 2 · Martinique — 3e · Atelier : …`) | ✔ |
| SEQ-03/04/05 | blocs règle n°4 : « 🧠 Prêt·e à t'entraîner ? », UN SEUL bouton QCM, « 🎁 Bonus » | ✔ |
| SEQ-06 | navigation règle n°11 (⌂ Accueil, lien relatif) | ✔ |
| SEQ-07 | les 7 figures SVG de la page se chargent (naturalWidth > 0) | ✔ |
| SEQ-07b | libellés intégraux du socle (D2/D4) présents | ✔ |
| SEQ-07c | CRCN 5.1 en toutes lettres + repère officiel verbatim | ✔ |
| SEQ-07d | les 2 libellés officiels 3e_C4.7/C4.8 cités en entier (dont « activité débranchée, table de routage donnée ») | ✔ |
| SEQ-08/09 | bascule des onglets séance 2 et séance 3 | ✔ |
| SEQ-10a | **règle n°22** : act. 1 refusée sans le schéma de concepteur rédigé | ✔ |
| SEQ-10b | vérificateur act. 1 : 7/7 (4 étapes-recette de conception + 3 de lecture) + production | ✔ |
| SEQ-10c | act. 2 refusée avec 5 bonnes réponses mais SANS la justification rédigée du protocole | ✔ |
| SEQ-10d | act. 2 validée avec la justification (l'argument « à la main vs échelle d'Internet ») | ✔ |
| SEQ-11 | **VERROU** : act. 5 refusée avec 4 bonnes réponses mais SANS les 2 expériences du poste-frontière | ✔ |
| SEQ-12 | **VERROU** : act. 5 validée après le voyage complet (Successful) ET le voyage sans route (détruit à R-MQ) réellement joués | ✔ |
| SEQ-13 | sauvegarde locale : champ restauré après rechargement (clé `seq_3e_C4.7-C4.8_pont_numerique_pt`) | ✔ |
| SEQ-14 | rappel de l'hypothèse de départ au bilan | ✔ |
| SEQ-15 | trace `__exp` du verrou persistante après rechargement | ✔ |
| SEQ-16 | le bouton QCM pointe un fichier existant | ✔ |
| SEQ-17 | le fichier maître `3e_routage_MQ_NY_TECHNO-C4.pkt` existe dans le lot | ✔ |

## QCM (11 tests)

| Test | Vérifie | Résultat |
|---|---|---|
| QCM-01 | chargement sans erreur JS | ✔ |
| QCM-02 | 30 questions | ✔ |
| QCM-03 | bonnes réponses réparties **8/7/7/8** sur A/B/C/D (`fix_r.js`, graine 3987) | ✔ |
| QCM-04 | répartition par code : 3e_C4.7 = 12 · 3e_C4.8 = 18 | ✔ |
| QCM-05 | 6 questions illustrées (règle images v2) | ✔ |
| QCM-06 | chaque question : 4 options, réfutation de CHAQUE distracteur, expl + exemple + erreur classique + à retenir | ✔ |
| QCM-07/08 | validation d'une réponse → correction détaillée affichée + tableau de bord mis à jour | ✔ |
| QCM-09 | sauvegarde locale restaurée après rechargement (clé `qcm_3e_C4.7-C4.8_pont_numerique_pt`) | ✔ |
| QCM-10 | navigation « ← Séquence » (règle n°11) | ✔ |
| QCM-11 | les 6 images des questions existent sur le disque | ✔ |

## Synthèses (3 tests)

Chargement sans erreur JS des deux synthèses ; le schéma embarqué (`<object>`) existe. ✔

## Environnement et limites (honnêteté)

- Tests exécutés hors ligne : l'appel à la police Google Fonts échoue alors proprement
  (repli sur la police système) — non bloquant, identique aux autres lots du dépôt ;
  cet échec de ressource est journalisé mais non compté comme erreur.
- Non testé automatiquement : l'impression A4 (vérifiée visuellement), le rendu dans
  Packet Tracer lui-même. Le fichier `3e_routage_MQ_NY_TECHNO-C4.pkt` a été construit
  et validé EN CONDITIONS RÉELLES dans Packet Tracer 8.2 (session du 07/08/2026 sur le
  poste enseignant, pilotage à distance) : deux réseaux complets (192.168.10 / 192.168.30),
  deux routeurs 1941 reliés en câble croisé sur la rue-pont 10.0.0.0/30, 2×2 interfaces
  configurées (Port Status On), routes statiques miroir écrites (`192.168.30.0/24 via
  10.0.0.2` et retour), preuves mesurées : ping (2 `Request timed out` puis `Reply…
  TTL=126`), second ping 4/4 (0% loss, 0-4 ms), tracert 3 sauts (`192.168.10.1 →
  10.0.0.2 → 192.168.30.10`, `Trace complete`), Event List 0.000 → 0.010 s, verdict
  Successful.
- Script de test : suite Playwright du lot (37 vérifications), rejouable.

## 22/11/2026 — Trois explications écrites après l'activité 5 (règle d'or n°346)

La séance 3 finissait sans aucune réponse écrite (0 zone de texte, 9 groupes de boutons radio). Après l'activité 5, une
carte « ✍️ Explique comme au brevet — sans propositions » (~10 min, faisable à la maison sans matériel) : une
transcription imaginée (un ping puis un tracert depuis le CDI vers le serveur de la médiathèque, TTL=125, quatre sauts),
trois questions — le nombre de routeurs justifié par le TTL et vérifié par le tracert ; le « Request timed out » du
premier ping, qui n'est pas une panne ; le tracert d'un routeur en panne et ce qu'il localise —, une version étayée par
question, deux aides repliées (un indice, puis la démarche, n°367), une correction repliée avec trois phrases de copie
(n°356), une grille à trois critères. Rien n'est noté (n°340) ; la carte est hors de la zone de vérification de
l'activité 5. Les sigles du bloc sont écrits en clair (TTL, CDI ; n°44, consigne de Pascal du 22/11/2026).

| Contrôle | Sortie | Résultat |
|---|---|---|
| `_outils/tests_ecrit_brevet.py` (banc commun des écrits, nouveau) | 0 | 11 / 11 |
| `tests_regle_311_3e_C4.8.mjs` | 0 | 34 / 34 |
| `mode_mission/banc_generique.mjs` | 0 | aucun refus |
| `controle_page_ouverte.mjs`, `controle_impression.mjs`, `controle_hors_ligne.mjs`, `controle_squelette.mjs` | 0 | rien à signaler |
| `controle_regles_visibles`, `controle_hierarchie`, `controle_consignes_a_la_ligne`, `controle_propositions_indices`, `controle_tactile`, `controle_validations`, `eleve_qui_ne_lit_pas.py` | 0 | rien à signaler |

Revue d'écran à 390 px : deux tours ; au premier, les lignes de la transcription se coupaient (« TTL=125 » seul sur sa
ligne, « Request timed / out ») : lignes raccourcies, plus aucune ligne coupée.

**Non vérifié** : la durée réelle (~10 min annoncées) ; un essai en classe.


## Reprise du 28/11/2026 — un billet de sortie (n°330)

- `node tests_3e_C4.8_billet.mjs` (banc neuf) : **5 / 5** — le billet existe à la séance 3, juste avant le Bonus ; deux
  zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; il tient à 390 px ; la
  réponse survit au rechargement ; aucune erreur JS. `node tests_regle_311_3e_C4.8.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (P1 était à 1). `balayer_questions_qcm.mjs --apres` :
  30 questions, 0 écart. Contrôles des QCM, des schémas (0 ✘), de l'aération, des règles d'or, du squelette, du mode
  mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle, Packet Tracer.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C4.8_billet.mjs → ✅ aucune erreur JS 5 / 5
- tests_regle_311_3e_C4.8.mjs →  ══ 3e_C4.8 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px :  console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C4.8_billet.mjs → ✅ aucune erreur JS 5 / 5
- tests_regle_311_3e_C4.8.mjs →  ══ 3e_C4.8 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 2 vigilance(s) ; 0 lien(s) logique(s) ; 4 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 31 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_3e_C4.8.json`) : 20 mots — ouverture : 12, séance 1 : 5, séance 2 : 2, séance 3 : 1. 0 renvoient au vocabulaire commun, 8 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 12 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 11 posée(s) (commutateur, route statique, routeur, table de routage, tracert, ttl). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **88 gras dans le fil du texte.** 76 gardés, dont 19 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **10 retirés** (le mot reste, la balise part) : « construis », « M. Firmin arrive avec un défi », « table de routage donnée », « C'est exactement le sujet de cet atelier. », « conçois d'abord », « intégrale et réelle », « Cette seule observation prouve-t-elle que le message… », « table », « protocole de routage », « nécessaire ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« routeur ») ; 1 vigilance (« réseau ISOLÉ »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 10 lignes) ; identifier (ouverture, 11 lignes) ; décrire (ouverture, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.

## 26/12/2026 — Pont numérique 3e : fiabilité des productions A1 et A2

**Constat reproduit.** Les vérificateurs A1 et A2 acceptaient des répétitions de « routeur » et « protocole » avec les bons choix objectifs alors que la réponse pertinente et concise « À deux quartiers, la saisie est facile. À grande échelle, les réseaux changent sans cesse ; les équipements doivent échanger leurs mises à jour. » était refusée en A2. La longueur et les mots ne constituent pas une preuve de raisonnement.

**Correction.** Conserver 7/7 et 5/5 pour les choix objectifs ; distinguer la production écrite et la relecture déclarée (A1 : trois critères contextualisés ; A2 : deux). Le texte doit être non vide et les critères cochés. Cette déclaration ne note pas le contenu : la qualité relève de l'enseignant. La migration conserve choix, textes, traces de simulation A5 et les cases existantes ; elle retire les validations antérieures injustifiées de ces activités. Toute modification d'une réponse ou d'une déclaration invalide l'état concerné ; les modifications des textes réinitialisent leurs déclarations. Aucun changement de la simulation A5, des exercices écrits brevet non notés (n°346), des corrections, des voix, des films, du relief ou des ressources partagées.

**Recette.** Banc ciblé `banc_pont_relecture.mjs` : 10/14 avant, 14/14 après (vrai CHECKS, DOM minimal ; quatre permutations de preuves A5 conservées). Chrome Windows en contexte isolé, HTML exacts, service worker désactivé et requêtes hors HTML bloquées : A1 et A2 répétitions acceptées avant ; A2 justification juste refusée avant ; après, 0/3 et 0/2 refusés, les textes pertinents et les déclarations permettent le dépôt ; rechargement, migration, contrôle des modifications, erreurs de choix et cases décochées ; vraie simulation A5 avec livraison puis route absente et 4/4 conservée. À 390 px, aucun débordement horizontal constaté ni erreur JS. Captures avant/après. Une seule balise script modifiée. Les deux suites historiques ont été consultées et laissées intactes ; non rejouées intégralement. Médias, Packet Tracer natif, hors-ligne complet, téléphone physique non testés. Publication uniquement après garde et vérification Pages.


## 28/12/2026 — modernisation de l'image de situation

Avant : ordinateur et carte nocturne abstraite ; la liaison lumineuse ambiguë peut laisser croire à un chemin unique. Après : mission de classe et destination identifiable, deux scènes séparées, aucune topologie donnée. Correction de la première génération : enseignant conforme au récit, retrait de l'icône sur le capot et d'un capteur non nécessaire. Contrôle visuel 1536 × 1024 puis 640 × 427 : personnes, décor, lisibilité, absence de téléphone, aucune donnée ou réponse. Références et limites dans SOURCES_MEDIAS.md. Original préservé. Test statique réel : une seule figure remplacée ; substitution inverse restitue le HTML à l'octet, 21 scripts identiques, 385 → 387 attributs src/href/poster/id (une source et deux liens de crédit). Aucune capture Packet Tracer, simulation, exercice, voix, film ou synthèse modifiée. Les anciens bancs ne sont pas déclarés rejoués. Vérification du déploiement et du chargement réel après fusion à consigner dans le relais.
