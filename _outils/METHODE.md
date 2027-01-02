# Méthode Fable — production pédagogique harmonisée

Méthode éprouvée sur les LOTs 01-09 du Thème 2 (juillet 2026). Trois piliers :
produire un lot · livrer et gouverner · rédiger une progression annuelle.
Référence des décisions : `JOURNAL_DES_DECISIONS.md` à la racine du dépôt.

> **Mis à jour le 23/10/2026** (inventaire des skills) : les passages contredits par
> des règles d'or postérieures sont corrigés — n°5 et n°66 amendées, n°300, 301, 302,
> 305, 306, 308, 310, 311, et les cadres Vittascience devenus des liens (13/09/2026).
> Ce document ne recopie pas les 311 règles du registre : **le journal fait foi**.
>
> **Mis à jour le 24/10/2026** (décision de Pascal) : une séance dure **55 min**, une par
> semaine et par classe, à tous les niveaux (1 h 30 réglementaires, une heure dans la
> pratique) — pilier 3 corrigé (il disait une séance de 1 h 30), et toute séquence s'écrit
> en séances de 55 min.

## La grille de cadrage : vingt clés de voûte (sept le 21/11/2026, les trois dernières le 02/01/2027, en essai)

Avant d'écrire une séquence, et avant de valider une révision, on vérifie ces vingt principes ; les autres règles du
registre se rangent sous eux (décision de Pascal du 21/11/2026, sur l'audit de l'entraînement DNB de `3e_C6.2`).
Méthode et grille d'audit sur 100 points : skill `cadrage-cles-de-voute`.

| # | Clé de voûte | Règle | Ce qu'on vérifie |
|---|---|---|---|
| 1 | Un squelette unique | n°306 | ouverture, séances en onglets, Bonus → Bilan → QCM à la dernière séance |
| 2 | On rappelle avant d'exiger | n°87, n°311, n°369 | rappel court (règle, exemple guidé, cas neuf), replié à partir de la séance 2 ; en vigueur depuis le 03/12/2026 : une « 🔁 Reprise » de deux ou trois questions résolues de mémoire AVANT le rappel (skill `reprise-espacee`, `controle_reprise_espacee.py`) |
| 3 | Trois lignes avant de commencer | n°337 | apprendre, savoir faire, réussir — avec les mêmes seuils que le code (n°338) |
| 4 | Une question se lit seule | n°343 (n°331) | objet nommé, nombres, état de départ, unité sous les yeux (n°350) ; le schéma dont elle parle affiché avec elle, à chaque question de la série (n°331 : `controle_schema_chaque_question.mjs`) |
| 5 | Choisir n'est pas expliquer | n°346 | une réponse rédigée, sans propositions, sur un document inédit |
| 6 | Un score dit quoi reprendre | n°347 (n°333) | rempli, réussi et à reprendre séparés ; numéros sans la solution ; le score juge la production réelle — un programme exécuté, pas son texte ; un essai, pas une prévision (n°333, rangée ici le 22/11/2026) |
| 7 | Le document parle la langue du cours | n°348 | mêmes formes, mots, nombres que le rappel ; aucun document qui porte sa réponse |
| 8 | Moins à lire, plus à voir et à entendre (en essai) | n°378 (n°377, 379, 380, 381 ; n°331, 342, 375) | séance ≤ 1 200 mots visibles (9 min de lecture pure à 128 mots/min), écran ≤ 150 ; chaque écran qui parle d'un objet le montre, mots posés sur l'image ; chaque consigne s'écoute (Piper) ; la palette commune — skill `moins-lire-voir-entendre`, suivi `docs/chantiers/SUIVI_CLE_378.md` |
| 9 | L’algorigramme se travaille là où la consigne se lit | n°385 | schéma exact visible dans chaque exercice concerné ; champs et repères associés ; production reprise sans seconde saisie ; pas de corrigé révélé |
| 10 | Le schéma est la question, le jumeau la met à l'essai | n°386 (n°188, 300, 333, 376) | l'élève complète DANS le FAST ou l'algorigramme, sans fenêtre modale ; un jumeau réaliste exécute sa production sur les cas limites ; dessin et banc côte à côte ; chaque question retrouve sa correction par son numéro ; un réseau montré comme Packet Tracer le dessine — skill `schema-a-completer`, registre `docs/chantiers/AUDIT_SCHEMA_A_COMPLETER.md` |
| 11 | Une animation parle, et la voix suit chaque geste (en essai) | n°387 | chaque animation pas à pas a sa voix ; la voix de l'étape se joue au geste, s'arrête d'un bouton ou d'Échap ; un film qui explique porte sa piste son ; jamais d'autolecture — `controle_animations_son.py` (ligne ajoutée ici le 11/12/2026) |
| 12 | Un réseau se montre tel que Packet Tracer le dessine | n°389 (amende n°1 ; n°22, 32, 308) | un réseau montré à l'élève est une capture réelle de Packet Tracer (ou de Filius quand l'activité s'y fait), construite avec les noms et adresses de la séance, lisible au téléphone, chaque appareil posé dans son lieu sur un arrière-plan premium de la situation (Canva ou mieux, posé dans le logiciel) ; les gestes du logiciel aussi ; le `.pkt` proposé ; crédit © Cisco, capture non retouchée — skill `reseau-packet-tracer`, `controle_reseau_packet_tracer.py`, suivi `docs/chantiers/AUDIT_RESEAUX_PACKET_TRACER.md` |
| 13 | Une question par écran | n°391 | la page s'ouvre en mode mission ; dans un TP, une étape par écran : `controle_mode_mission.py` |
| 14 | Les numéros d'un film se touchent | n°392 | l'élève touche un numéro du film ou de l'objet 3D et lit le nom de la pièce : `controle_film_reperes.py`, skill `film-reperes-touchables` |
| 15 | La correction démontre, le logiciel est guidé | n°394 | on cherche, on sait, étapes avec leur « Pourquoi ? », résultat, on vérifie ; accès exact au logiciel dès le premier geste : `controle_correction_demontree.py`, `controle_acces_logiciels.py`, skill `correction-demontree` |
| 16 | Le losange pose une question | n°395 | test binaire écrit en question fermée, sorties Oui/Non ou Vrai/Faux : `controle_questions_losanges.py` |
| 17 | Un film montre l'objet en train de fonctionner | n°397 | une cause, puis son effet ; une pièce nommée quand elle agit, avec le mot de la légende ; la page dit que l'image est calculée, pas filmée : skill `film-3d-comment-ca-marche` |
| 18 | L’identité visuelle indique le thème et le parcours (en essai) | n°400 (complète n°381) | Trois identités de la palette ; mixte = liseré des thèmes réels ; Platine bouton/pastille CRCN seul ; gabarit commun, titres lisibles, contrôle du rendu ouvert/fermé à 390 et 1 280 px. |
| 19 | On doit pouvoir comprendre la page au premier coup d’œil, même sans tout lire (en essai) | n°401 | Sujet, question, première action, information utile repérables au premier regard ; une idée par unité de lecture, titres courts, aides non indispensables repliées, leçon accessible ; comparer 390/1280 et test de repérage (skill `premium-moodboard-editorial`). |
| 20 | Une phrase se lit comme un enseignant qui explique naturellement à un élève (en essai) | n°402 | Ponctuation naturelle ; retirer U+2014/U+2013 de prose sans modifier notation scientifique, codes, citations, mots composés ni programmes ; corriger source et sortie, mesurer textes visibles. Skill `premium-ponctuation-naturelle`. |

**Côté fabrique, une clé de voûte (n°383, 05/12/2026)** : à l'ouverture, une session lit qui touche quoi — les
réservations de `CHANTIERS_EN_COURS.md` (branche `relais`) et les lots en cours sur GitHub, automatiquement par le
crochet de `.claude/settings.json` — et réserve ce qu'elle prend avant d'y toucher (`_outils/chantiers_en_cours.py`,
`_outils/qui_touche_quoi.py`, `CLAUDE.md`).

Et, côté fabrique : **une règle n'existe que mesurée sur tout le site** (n°95, n°211), **et le contrôle regarde la
page ouverte** (n°361 : corrections, aides, bilan, onglets, ce qu'un script dessine). L'ancienne page de
l'entraînement DNB enfreignait quatre règles en vigueur (n°137, 144, 300, 340) parce qu'aucun outil ne la relisait.

**Sept, pas neuf** (décision du 22/11/2026, audit #867, carte blanche de Pascal). Les règles marquées « clé de voûte »
avant le 21/11 (n°91, n°93, n°95, n°104, n°109, n°297…) se rangent sous les sept ; les deux plus récentes aussi :
la **n°331** (l'élève répond le schéma sous les yeux) précise la clé 4 — une question qui renvoie à un schéma
ne se lit pas seule s'il est ailleurs ; la **n°361** (un contrôle regarde la page ouverte) est une règle de
fabrique, à côté des n°95 et n°211 : elle dit comment on vérifie, pas ce qu'une séquence doit être. La n°369
(« Ce qui compte revient ») précise déjà la clé 2 de la même façon.

**Huit depuis le 05/12/2026** (n°378, en essai ; carte blanche de Pascal sur les décisions de l'audit premium). La
huitième ne précise aucune des sept : elle se justifie contre elles. Les sept supposent que l'élève lit ; 38,9 % des
élèves entrent en 6e fragiles ou à besoins en fluence (DEPP 2025), et une séance du site demandait en médiane 7 minutes
de lecture pure. Elle garde l'accès au texte que les sept exigent.

**Neuf depuis le 08/12/2026 (n°385, décision de Pascal).** La question donne le contexte (clé 4), le texte s’appuie sur le visible (clé 8), et le schéma de travail se trouve désormais dans chaque exercice où l’élève doit s’en servir : à compléter sur place, ou repris avec sa production, sans révéler la correction.

**Dix depuis le 10/12/2026 (n°386, décision de Pascal).** La neuvième dit où est le schéma ; la dixième dit ce que l'élève en fait : il répond dedans, puis un jumeau numérique fait tourner sa production (skill `schema-a-completer`).

**Douze depuis le 11/12/2026 (n°387 le 10/12, n°389 le 11/12, décisions de Pascal).** La dixième dit ce que l'élève fait du schéma ; la douzième dit d'où vient le schéma d'un réseau : du logiciel que l'élève ouvrira, capturé, et non d'un dessin qui l'imite.

**Complément de la clé de voûte 15 (n°394, 23/12/2026, décision de Pascal).** Le logiciel est guidé et son accès se trouve au premier geste : URL officielle directe, visible, en nouvel onglet pour l'outil web, nom et lancement précis pour le logiciel local, fichier de départ nécessaire accessible sur le même écran sans révéler de correction. La grille complète des dix-sept clés est dans le skill `cadrage-cles-de-voute` ; le contrôle des accès web connus et des scénarios Onshape est `controle_acces_logiciels.py` et le rapport d'audit complète la revue humaine.

**Clé de voûte 16 (n°395, décision de Pascal du 23/12/2026).** Le losange pose une question ; ses branches donnent les réponses. Dans un algorigramme pédagogique de cycle 4, chaque test binaire et toutes ses propositions sont des questions fermées terminées par « ? » (Oui/Non ou Vrai/Faux) ; les actions restent des verbes d'action. Les cases vierges, sujets officiels, syntaxes de code et branchements multiples ne sont pas altérés artificiellement. Les valeurs techniques, seuils et clés restent identiques. Précision didactique de la n°393, non une exigence de ponctuation ISO 5807. `controle_questions_losanges.py` contrôle les sources structurées connues ; revue graphique humaine et tests de cas limites obligatoires pour les autres supports.

**Dix-sept depuis le 23/12/2026 (n°391 et n°392 le 20/12, n°394 le 22/12, n°395 et n°397 le 23/12, décisions de Pascal ; tableau mis à jour le 31/12).** La n°383 (plusieurs sessions) est une clé de fabrique et ne compte pas ici. La n°398 n’est pas une dix-huitième clé.

**Dix-huit depuis le 02/01/2027 (n°400, en essai, décision de Pascal).** L’identité thématique rend le chemin de navigation prévisible : les trois couleurs sont les repères réels, leurs liserés se combinent uniquement pour les ressources transversales. Le Platine reste au bouton/pastille CRCN ; lueurs douces, texte lisible, gabarit commun. Cette clé complète n°381 et n°378 ; elle ne change pas la grille sur 100 points.

**Dix-neuf depuis le 02/01/2027 (n°401, en essai, décision de Pascal).** Hiérarchie et rythme éditoriaux : le premier regard situe le sujet, la question et le geste, sans réduire la leçon. Une idée par unité de lecture et un titre qui guide ; pas de cartes décoratives systématiques. Cibles de repérage à éprouver en classe ; grille sur 100 inchangée.

**Vingt depuis le 02/01/2027 (n°402, en essai, décision de Pascal).** Les textes visibles du site suivent une ponctuation naturelle, sans tirets longs de prose systématiques, avec des exceptions de sens documentées. Aucun remplacement automatique dans code ou notation scientifique. La grille sur 100 ne change pas.

**Règle d'or n°396 (23/12/2026, décision de Pascal).** Une manipulation se réalise seul ou à plusieurs. Écrire d'abord les étapes que l'élève peut exécuter seul : lire, réaliser, observer, vérifier et garder sa preuve. Si plusieurs élèves travaillent ensemble, ils choisissent librement leur organisation pour que chacun participe, manipule, comprenne et explique. Les exemples « pilote/copilote », répartitions de tâches et relectures croisées sont facultatifs, pas une condition d'accès ou de réussite ; aucune permutation imposée. L'objectif de coopération réel (CRCN 2.3) ne s'évalue pas fictivement en solo : prévoir l'entraînement individuel distinct lorsque possible et l'observation de la coopération réelle par l'enseignant. Synchroniser textes, titres, voix, fiches, sources et rendus.


## Pilier 1 — Produire un lot pédagogique premium

### Avant de concevoir (préalables obligatoires)

1. **Lire le journal depuis un main à jour** (règle d'or n°10 : le journal
   fait foi) et consulter le registre central des règles d'or en tête de
   fichier — 311 règles au 23/10/2026 ; toute règle postérieure à ce document
   l'emporte sur lui.
2. **Lire `_ressources-communes/`** : documents institutionnels (programme
   2024, socle, CRCN, cahiers Pix, guides matériels) et sources d'inspiration
   déposés par Pascal. Toute séquence s'y adosse ; tout CRCN déclaré suit la
   règle n°7 (compétence exacte + niveau + repère verbatim + action
   observable + trace).
3. **Doctrine logicielle : « obligatoire sur classique, bonus sur
   trouvaille »** — le parcours obligatoire d'une activité repose sur les
   logiciels classiques que les élèves ont réellement (Tinkercad, ArduBlock,
   Blockly@rduino, Vittascience, Filius, Cisco Packet Tracer, mBlock,
   Arduino IDE, Sweet Home 3D, FreeCAD) ; les trouvailles et pilotes
   (Velcio, Flowcode, Blender, CADAM…) n'apparaissent qu'en bloc 🎁 Bonus.
4. **Skills externes = FOND, règles d'or = FORME** : les skills
   pédagogiques installés (explicit-instruction, questioning-discussion,
   curriculum-assessment-cycle4, self-regulated-learning, k12…) nourrissent
   la conception ; en cas d'écart de forme, le journal fait foi (n°10), puis
   le présent document.

### Le lot est un ensemble INDIVISIBLE

Un lot = séquence HTML interactive + QCM séparé (~30 q) + synthèse élève +
synthèse professeur + fiche pédagogique + matrice de couverture (notions ↔
activités ↔ questions QCM) + SOURCES_MEDIAS.md + rapport de tests + manifest
JSON + README pointeurs pour les codes mutualisés + entrées nouveautes.json +
mise à jour OVERLAY (audit) + entrée au journal. On ne livre jamais une
séquence sans son QCM ni ses synthèses.

### Les règles d'or (registre complet en tête du journal — 311 au 23/10/2026)

Les six fondatrices sont détaillées ci-dessous ; s'y ajoutent :
**7** CRCN observable, tracé, justifié (5 éléments obligatoires) ·
**8/9** représentations technologiques utiles, progressives, traçables
(principe Fable + cadre Codex) · **10** le journal fait foi (lecture avant
travail, entrée par lot, réservation des numéros au registre) ·
**11** navigation persistante ⌂ Accueil (+ ← Séquence) sur toute page ·
**12** cycle de vie des héritées : badge 🛠 « modernisation prévue »
(`_outils/heritees.json`) tant que le remplaçant n'existe pas, archivage
dans `_archive-anciennes-versions/` DANS LE MÊME COMMIT que la livraison du
remplaçant, avec mise à jour de tous les câblages — jamais de suppression.

Parmi les plus récentes, celles qui changent la forme de toute séquence :
**298** la page élève ne se lit pas comme un référentiel (ligne d'étiquettes
sous le titre ; le référentiel complet va dans la synthèse professeur ; depuis
l'amendement du 07/11/2026, sa copie revient sur la page, **repliée** dans un
`details.referentiel-replie` fermé sous les étiquettes — outil
`_outils/replier_referentiel.py` ; depuis le 15/11/2026, la fiche de chaque
activité se replie aussi, `_outils/replier_fiches_activite.py`) ·
**299** un contrôle qui n'a rien vérifié est en panne, pas vert (codes 0/1/2) ·
**300** une question à choix est un groupe de boutons radio dans un
`<fieldset>`, jamais une liste déroulante · **301** le bilan clôt la séquence ·
**304** l'ouverture ne dit pas le passé (compétences attendues + moyen de les
rattraper) · **305** une page se lit sans Internet · **306** squelette unique
(ouverture → séances → clôture Bonus → Bilan → QCM), contrôlé par
`_outils/controle_squelette.mjs` · **308** un bloc ne se dessine pas, il se
capture · **310** chaînes d'énergie : les blocs disent la fonction, les
flèches la forme d'énergie (skill `chaine-energie-fonctionnelle`) · **311** à
partir de la séance 2, l'ouverture est repliée dans le volet « 📖 Rappel » ·
**312** une unité se lit en toutes lettres : « 1,2 W (watts) » à sa première
apparition dans chaque activité, chaque tableau et chaque question de QCM ; dans
un tableau, le nom peut aller dans l'intitulé (« Courant (en milliampères) ») ;
dans un choix où une seule option porte l'unité, elle s'y écrit en toutes lettres
(« 5 volts ») ; un schéma porte la ligne « Unités : V (volts) » sous le dessin
(`_outils/legende_unites.py`) ; contrôlé par `_outils/controle_unites.py` (25/10/2026) ·
**313** un sigle garde ses capitales — FAST, jamais « fast », jusque dans
l'index ; contrôlé par `_outils/controle_sigles.py` (25/10/2026).

### Les 6 règles d'or fondatrices (texte complet au journal)

1. **Images v2** : chaque image est un document à LIRE (jamais décorative),
   SVG original CC0 avec title/desc accessibles. Jamais Google Images, jamais
   de scan, jamais de hotlinking.
2. **En-tête QCM standard** (gabarit LOT 01) : badges niveau/codes/thème,
   tableau de bord de progression, modes, sauvegarde locale.
3. **Versions 🅰/🅱/🅲** quand c'est possible : matériel réel (très basse
   tension UNIQUEMENT — jamais le secteur) / simulation intégrée / sans
   matériel.
4. **Blocs élève obligatoires** : titre `<h1>` + sous-titre-mission EN
   PREMIER ; bloc « 🧠 Prêt·e à t'entraîner ? » (nb de questions, nb
   d'illustrées, UN SEUL bouton QCM de toute la séquence) ; bloc « 🎁 Bonus
   (facultatif — hors parcours obligatoire) » avec **champs de réponse ET
   corrigé**. La clôture n'est visible qu'à la **dernière séance**, dans cet
   ordre : **Bonus → Bilan → renvoi au QCM** (règles n°301 et n°306, 20 et
   22/09/2026). *Texte d'origine remplacé : « défis sans vérificateur », « après
   le bilan ».*
5. **Gouvernance** : voir pilier 2.
6. **Convention des chaînes** : information EN HAUT, énergie EN BAS, flèche
   d'ORDRE qui descend. À toute consigne de traçage, insérer l'encadré
   canonique : « 📐 Règle d'or du schéma : l'INFORMATION en haut, l'ÉNERGIE
   en bas, la flèche d'ORDRE qui descend — le cerveau au-dessus des muscles,
   la commande au-dessus de la puissance. La disposition EST une leçon :
   elle montre qui commande, sans un mot. » Le contenu des blocs suit la
   **représentation fonctionnelle** de la règle n°310 (21/10/2026) : skill
   `chaine-energie-fonctionnelle`.

### Titres et navigation (charte harmonisée, juillet 2026)

- **Charte des titres** (h1 + `<title>`) pour séquences, QCM et ateliers,
  généralisée aux trois thèmes (§IV du projet pédagogique, lecture PAR THÈME
  validée par Pascal le 30/07/2026 : chaque année, les trois villes) :
  `Thème <n> · <ville> — <niveau> · S<n> : <nom court>` avec Thème 1 ·
  Chine, Thème 2 · Martinique, Thème 3 · New York ; pour une ressource sans
  créneau de classeur, remplacer `S<n>` par `Atelier`. Pour le Thème 2 : le
  `S<n>` est ALIGNÉ sur l'onglet du classeur de progression du niveau
  (S4-S5 quand la séquence couvre deux créneaux ; le `<title>` ajoute les
  codes entre parenthèses). Les NOMS DE FICHIERS et URLs ne changent
  JAMAIS (liens déjà câblés).
- **Navigation (règle d'or n°11)** : chaque page porte une barre collante
  `⌂ Accueil` (lien RELATIF vers l'index racine — relatif et non absolu
  pour préserver le fonctionnement hors ligne, esprit de la règle conservé)
  et, sur les QCM, synthèses et ateliers, `← Séquence`. Clavier, focus
  visible, masquée à l'impression.

### La séquence

- **Situation déclenchante ancrée** : un objet réel de la vie du collège ou
  de la commune (Martinique), un problème posé par une personne (gardien,
  mairie, club) — l'élève devient l'expert qu'on appelle. Objet-fil par
  niveau (5e : lampadaire intelligent · 4e : jardin connecté · 3e : station
  d'alerte cyclonique) : le même objet se décrit, se programme, se dépanne.
- **Structure** : le squelette unique de la règle n°306 — ouverture
  (hypothèse de départ, rappelée au bilan ; repliée dans le volet « 📖 Rappel »
  à partir de la séance 2, n°311) → séances en onglets → activités avec méta
  (objectif/compétence/production/ressources), consigne, questions à choix en
  **groupe de boutons radio dans un `<fieldset>`** dont la `<legend>` porte
  l'énoncé — jamais en liste déroulante (règle n°300, 20/09/2026, qui remplace
  « listes déroulantes exclusivement ») —, aides à 2 niveaux, vérificateur,
  correction complète repliée, « à retenir », pièges classiques, critère de
  réussite → clôture à la dernière séance : Bonus → Bilan (auto-positionnement
  par code) → renvoi au QCM.
- **Programmation : éditeur Vittascience OUVERT DANS UN NOUVEL ONGLET**.
  Le cadre embarqué du 30/07/2026 a été abandonné le 13/09/2026 : le site
  répond `X-Frame-Options: SAMEORIGIN`, le cadre restait blanc (gabarit
  `_outils/gabarits/vittascience_embed.html`). L'activité l'annonce à son
  début : « 🌐 Cette activité demande une connexion Internet » (règle n°305).
  Le verrou suit le motif **prédire → tester dans l'éditeur → reporter** :
  l'élève prédit (boutons radio, n°300), exécute, puis reporte la valeur
  observée — une valeur que seule l'exécution révèle. Les programmes en blocs
  montrés à l'élève sont des **captures réelles** (règle n°308).
- **Verrous expérientiels** : les manipulations obligatoires (simulateur,
  exploration) sont tracées (`window.__exp`) et EXIGÉES par le vérificateur —
  l'élève doit vraiment faire l'expérience, pas seulement répondre.
- **Technique** : page unique hors-ligne, sauvegarde localStorage (clé
  `seq_<codes>_<slug>`), accessible (aria, clavier, reduced-motion),
  imprimable A4, aucune donnée envoyée.

### Le QCM

30 questions (réparties équitablement entre les codes), chaque question =
4 options + explication de la bonne réponse + exemple + erreur classique +
réfutation de CHAQUE distracteur + « à retenir ». 3+ questions illustrées
(images v2). Bonnes réponses RÉPARTIES sur A/B/C/D (l'assembler écrit tout
en r:0 puis exécute `fix_r.js <fichier> <graine>` — permutation déterministe).
Clé localStorage `qcm_<codes>_<slug>`.

### La barre qualité (non négociable)

- Ne déclarer QUE des tests réellement exécutés (suite Playwright : verrous,
  sauvegarde/restauration, liens, blocs règle n°4, zéro erreur JS ; puis les
  contrôles de `_outils/`, dont `controle_squelette.mjs`). Un contrôle qui n'a
  rien vérifié est en panne, pas vert (règle n°299).
- Jamais de corrigé d'évaluation sommative dans le dépôt public.
- Très basse tension uniquement ; le secteur 230 V est nommé comme interdit.
- **On ouvre le dossier avant d'y écrire** (règle n°66, premier volet). Une
  ressource qui fonctionne ne s'écrase jamais sans laisser de trace, même
  quand elle nous appartient : la lire, en tirer ce qui vaut, l'archiver avec
  le motif, écrire ce qu'on a repris (n°66 amendée, 08/08/2026, qui remplace
  « ne jamais modifier les fichiers d'un autre auteur »).
- Statuts d'audit : dossier principal = COMPLET ET VALIDABLE ; autres codes
  de la séquence mutualisée = COUVERT + README pointeur.

## Pilier 2 — Livrer et gouverner

1. **Une branche = un lot**, créée depuis un main TOUT FRAIS, nommée avec le
   motif du thème : `<agent>/theme-N/<slug-du-lot>`. La garde-périmètre
   (GitHub Actions) refuse toute PR dont les fichiers sortent du périmètre :
   dossier du thème + fichiers communs (index.html, README.md,
   audit_couverture.*, nouveautes.json, JOURNAL_DES_DECISIONS.md,
   `_progressions/`). `_outils/` = Thème 2 ; `.github/` = Pascal.
   Un lot **transversal** (plusieurs thèmes, `_outils/`, `.claude/`, fichiers
   hors périmètre) se livre par une branche **sans motif de thème**,
   `fable/<slug>` : la garde l'accepte avec un avertissement, et l'entrée du
   journal dit, thème par thème, ce qui a été touché (règles n°302 et n°307).
2. **Fichiers générés** (index, README racine, audit) : JAMAIS édités à la
   main, JAMAIS fusionnés manuellement. On régénère, toujours sur un arbre à
   jour de main : `python _outils/build_audit.py` puis
   `python _outils/make_index.py`. En cas de conflit : prendre n'importe
   quelle version puis régénérer. **Pages élèves engendrées** : leur générateur
   passe par `_outils/couches_posees.py` avant d'écrire — il refuse d'effacer
   ce qu'un autre outil y a posé depuis (voix, reliefs, démonstrations…) et le
   nomme (24/12/2026). Un nouveau générateur de pages l'appelle aussi.
3. **Avant livraison** : rebaser sur le main du jour, RE-régénérer, tester,
   commiter. Une PR = un lot, fusion rapide, branche supprimée.
   **Tous les contrôles d'un coup** : `python3 _outils/rapport_audit.py
   --complet` lance chaque `controle_*` et `verif*` de `_outils/`, inscrit ou
   non (24/12/2026 : six étaient rouges sans être dans aucune liste). Un
   contrôle rouge sur `main` se traite dans le lot suivant : laissé rouge, il
   ne prévient plus de rien.
4. **Main est protégé** : tout passe par PR + contrôle `perimetre` vert.
   Un refus de la garde ne se contourne jamais. Faux « non fusionnable » de
   GitHub : recharger la page ou fermer/rouvrir la PR. Un « Re-run » rejoue
   l'ANCIENNE version d'un workflow — pour prendre une correction, il faut
   un nouveau déclenchement (close/reopen).
5. **Circuits de livraison** : Fable pousse ses branches et ouvre ses PR en
   autonomie quand la session en a le droit (règle n°5 amendée, 30/07/2026) ;
   sinon, plan B : colis git (bundle) déposé chez Pascal, qui le pousse avec
   `pousser-lots.ps1` — détail dans le skill `livraison-depot-cycle4`.
   ChatGPT → push direct + PR. Grok (sans réseau) → script autonome + JSON via
   Pascal. La fusion reste la validation de Pascal.
6. **Capture avant/après à 390 px** pour toute PR qui change la FORME d'un
   champ de réponse ou d'un bloc lu par l'élève (conversion n°300, refonte de
   gabarit, changement de composant). Deux images de la MÊME question, à la
   même position de défilement, dans la description de la PR. Motif : lors du
   pilote `3e_C1.1` (20/09/2026), un bord de `<fieldset>` coupé en deux par une
   `<legend>` passée à la ligne n'a été vu par AUCUN contrôle — ni le banc du
   lot à 50/50, ni `controle_impression`, ni les rendus sans erreur. Seul l'œil
   l'a vu, sur la capture. Un contrôle mesure ce qu'on lui a appris à mesurer ;
   une capture montre ce à quoi personne n'avait pensé.
7. **Banc d'essai obligatoire** pour tout script qui touche aux classeurs
   `_progressions/` : exécution sur COPIE, vérification que seuls les
   onglets cibles changent et que les formules (Calendrier, Moteur, Frise)
   sortent intactes, AVANT toute exécution réelle. openpyxl sans
   `data_only=True` (sinon les formules sont détruites à la sauvegarde),
   écriture uniquement sur les ancres de cellules fusionnées.

## Pilier 3 — Rédiger une progression annuelle (réutilisable chaque année)

Un classeur PAR CLASSE (`_progressions/<niveau>/Progression_Techno_<niveau>_
<année>_Martinique.xlsx`), construit avec openpyxl. Structure :

1. **🏠 Accueil** : tuiles de synthèse, navigation cliquable, mode d'emploi.
2. **📅 Calendrier** : UNE ligne par semaine réelle de l'année scolaire de
   l'académie (Martinique : rentrée, Toussaint, Noël, Carnaval, Pâques —
   vérifier les fériés TOMBANT EN PÉRIODE DE CLASSE, ex. 11 nov., Vendredi
   saint, lundi de Pâques), périodes P1-P5 teintées. **1 séance de 55 min
   par semaine et par classe, à tous les niveaux** — c'est la contrainte
   reine : tout le volume annuel s'y plie (≈ 30 séances utiles + tampons), et
   chaque séquence s'écrit en séances de 55 min. Réglementairement, la
   technologie a 1 h 30 par semaine au cycle 4 ; dans la pratique, Pascal voit
   chaque classe une heure par semaine, toujours une heure, jamais 1 h 30 ni
   deux heures (Pascal, 24 et 25/10/2026). *Texte d'origine remplacé :
   « 1 séance de 1 h 30 par semaine ».*
3. **Le moteur d'imprévus** (le cœur réutilisable) : la colonne
   « Affectation » du calendrier est calculée par formule
   (INDEX sur la liste ordonnée des créneaux de l'onglet ⚙ Moteur, via un
   rang cumulé qui SAUTE les semaines marquées d'un imprévu). Poser un
   imprévu (menu déroulant : 12 types — absence, sortie, ERASMUS, Fête de la
   science, cyclone, remplacement…) décale automatiquement TOUTES les
   séances suivantes ; l'effacer les fait revenir. Des **semaines tampons**
   en fin de période absorbent le retard (« on prend du retard, rarement de
   l'avance ») ; en 3e, réserver en plus des créneaux 🎓 RÉVISIONS DNB.
   Version .xlsm facultative : macros installées par script PowerShell/COM
   (fenêtres insérer/effacer un imprévu, aller à aujourd'hui, copier le
   cahier de texte).
4. **🗓 Frise** : gantt par formules + mise en forme conditionnelle.
5. **📚 Référentiels** : cycle 4 complet (114 codes) + référentiel du niveau.
6. **🧭 Progression** : 7-9 séquences, Début/Fin calculés AUTOmatiquement
   depuis le calendrier (INDEX/MATCH) — jamais saisis à la main.
7. **Générateurs S1-S7** (un onglet par séquence, rempli par l'IA du thème
   responsable) : identification (problématique, situation déclenchante,
   prérequis, objectifs, évaluation, DOMAINES DU SOCLE, CRCN/Pix, versions
   A/B/C, liens EPI, repères manuel, ressources en ligne) + tableau des
   compétences officielles + déroulé séance par séance avec blocs
   **📋 CAHIER DE TEXTE prêts à coller dans Pronote** (contenu de séance +
   travail à faire, **20 min au plus de travail maison par semaine**) + ligne
   de suivi enseignant (jamais pré-remplie). Le travail maison ne prend que
   des activités sans matériel, sans logiciel en ligne, sans tableur et sans
   travail de groupe, faisables sur téléphone. Il est repérable dans la
   colonne 🏠 du ⚙ Moteur et du 📅 Calendrier, qui suit les imprévus (Pascal,
   25/10/2026 : « il faudra que les séquences maison soient identifiables »).
   *Texte d'origine remplacé : « 1 h 30 max de travail maison par semaine ».*
8. **Règles de remplissage** : chaque IA ne remplit QUE ses onglets ;
   vérification croisée des compétences écrites entre thèmes (« parfois on
   se trompe ») ; les liens des générateurs se câblent sur les ressources
   PUBLIÉES au fil des lots.

**Pour l'année suivante** : régénérer le calendrier avec les nouvelles dates
de l'académie, reconduire la structure telle quelle, réaffecter les
séquences aux semaines — le moteur d'imprévus et les générateurs se
réutilisent sans modification.

## Skills spécialisés du dépôt (compléments)

Ce document est le chapeau ; pour le détail opérationnel, sept skills
spécialisés existent dans `.claude/skills/` du dépôt (mis à jour sur le
journal le 23/10/2026 ; registre : `SKILLS_AUDIT.md`) :
`sequence-pedagogique-engageante` (squelette de séquence),
`qcm-html-accessible` (QCM), `controle-qualite-lot` (revue de fin de
lot), `licences-medias-education` (médias et SOURCES_MEDIAS.md),
`audit-couverture-cycle4` (matrice des 114 codes),
`arduino-grove-college` (activités carte/capteurs, versions A/B/C, TBT),
`chaine-energie-fonctionnelle` (schémas des chaînes, règle n°310).
En cas d'écart entre un skill et les règles d'or du journal, LE JOURNAL FAIT
FOI.

## Code coloré façon IDE (règle d'or n°13)

Tout LISTING de programme affiché dans une ressource (simulateur de mémoire,
`pre.code`, valeurs des boîtes) est colorisé comme dans un vrai IDE, avec la
palette commune du site — sans dépendance externe (aucun CDN : les pages
restent 100 % hors ligne) :

| Famille | Classe | Couleur |
|---|---|---|
| variables | `.py-var` | cyan `var(--hl)` |
| chaînes `"…"` | `.py-str` | vert `var(--ok)` |
| nombres | `.py-num` | orange `var(--energie)` |
| mots-clés (`print`, `def`, `if`…) | `.py-kw` | violet `var(--head)`, gras |
| `=`, `←` et opérateurs | `.py-op` | jaune `var(--warn)`, gras |
| commentaires `#` | `.py-com` | gris bleu, italique |
| numéros de ligne pédagogiques | `.py-lno` | bleu discret |

Le colorisateur était d'abord la petite fonction `pyc()` embarquée dans la page
(elle tokenise : chaînes → commentaires → nombres → identifiants → opérateurs),
appliquée au chargement à `pre.code` et `#memCode > div`. Depuis le 05/11/2026,
**un colorisateur commun** sert tout le site : `_ressources-communes/code-colore/`
(`code-colore.js` + `.css`, trois langages : `python`, `arduino`, `algo` pour le
pseudo-code en français). Un listing le demande par `data-code-colore="…"` ;
**l'éditeur Python intégré** (règle n°320) s'en sert pour colorer sa zone de saisie,
comme un IDE (Pascal, le 05/11/2026 : « sa zone de code est monochrome. À l'avenir,
il faudrait changer ceci »). Une légende 🎨 accompagne le PREMIER listing de la page.
Le `<code>` en ligne dans la prose reste monochrome (la couleur est réservée aux
listings, pour garder sa force). **Contrôle** : `node _outils/controle_code_colore.mjs`.
Référence : règle d'or n°13 au journal (entrées du 30/07/2026 et du 05/11/2026).

## L'exercice vivant (règles d'or n°14, 15, 17)

Aucun exercice muet : encoches ✔/✘ par question, messages gradués
(🎉 / 🟡 / 🔴) qui encouragent à re-vérifier, verrous expérientiels pour les
gestes. Toute production demandée a son champ sauvegardé dans la page — Bonus
et défis compris (zéro papier obligatoire ; le cahier reste une option 🅲).
Une séance remplit ses 55 minutes : chronométrage indicatif par activité,
au moins un geste de code vérifié (ordonner / compléter / écrire) par séance
de programmation, Bonus outillé pour les rapides.

## Blocs ↔ Python (règle d'or n°16)

L'éditeur Vittascience (mode mixte), ouvert dans un nouvel onglet depuis le
13/09/2026, est le pont : construire en blocs → LIRE le Python généré ;
modifier le Python → OBSERVER les blocs. Gabarit canonique :
`_outils/gabarits/vittascience_embed.html` — à INJECTER à la conception,
jamais à inclure dynamiquement (chaque page reste monofichier hors ligne).

## Typographie française des titres et problématiques

Espace insécable (`&nbsp;`) avant « ? ; : ! » dans les titres, problématiques
et phrases mises en avant — jamais de ponctuation orpheline en bout de ligne.

## L'esprit de la méthode

Ultra premium, ultra pédagogique : l'élève vit une histoire vraie, manipule
réellement (verrous), reçoit des corrections qui enseignent, et retrouve les
mêmes conventions partout. L'enseignant reçoit des outils finis, testés,
honnêtes sur ce qui a été vérifié. Et chaque leçon apprise devient une règle
écrite — le journal d'abord, le gabarit ensuite, les trois thèmes enfin.
