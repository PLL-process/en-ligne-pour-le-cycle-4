# Rédiger un atelier de représentation — consignes communes

Ce document fixe la forme des fichiers `donnees_<module>.py` et `q_<module>.py`. Le modèle à suivre,
ligne à ligne, est l'atelier pilote : `donnees_interacteurs.py` et `q_interacteurs.py`.

## Ce qu'on écrit, et ce qu'on ne touche pas

- On écrit **seulement** `donnees_<module>.py` et `q_<module>.py`. Un dessin propre à l'atelier
  (scène, croquis) s'écrit dans `donnees_<module>.py`, avec les aides de `figures.py` (`svg`, `texte`,
  `fleche_def`, `e`).
- On ne modifie jamais le moteur : `moteur.py`, `kit.js`, `kit.css`, `figures.py`, `dessins.py`,
  `build.py`, `build_qcm.py`, `syntheses.py`, `cahiers.py`, `qbanque.py`, `gabarit_qcm.tpl`.
  Un manque du moteur se signale, il ne se contourne pas.
- On assemble avec `python3 build.py <module>` puis `python3 build_qcm.py <module>` (jamais `build.py`
  sans argument : il réécrit les cahiers communs).
- Une page qui porte ce qu'un autre outil y a posé depuis (voix, mots en relief, exercice de transfert, démonstration)
  n'est **pas réécrite** si elle devait le perdre : l'outil la nomme et dit ce qui manquerait (`_outils/couches_posees.py`,
  24/12/2026). On corrige alors la page **et** sa source, ensemble. `incrustations.py` va plus loin : un bloc dont la source
  n'a pas bougé reste tel quel dans la séquence, avec sa voix et ses reliefs ; `--verifier` ne signale que de vrais retards.

## Les constantes du module de données

`SLUG`, `COURT` (2 lettres, unique), `EMOJI`, `TITRE` (le mot du programme), `TITRE_COURT`,
`TITRE_COMPLET`, `ETIQUETTE`, `ETIQUETTE_COURTE`, `MENTION_FICTION`, `NIVEAUX`, `MODULE`,
`NOM_PANNEAU`, `PANNEAU_TEXTE`, `IMAGES`, `VOCAB_EN`, `VERBES`, `CHAINE`,
`NOTES_PROF`, `DEUX_NOMS`, `QCM_SOUS_TITRE`. Voir le pilote pour le rôle de chacune.

**Identifiants uniques** : tout identifiant de SVG (`ident`) et toute case vivante (`vivant`,
`vivants`, `cible`) commence par `COURT` suivi d'un tiret (`bc-…`). Les cahiers de niveau mettent
tous les ateliers dans une même page : deux identifiants égaux s'y écraseraient.

## Le cours (`COURS`)

`COURS = {"5e": html, "4e": html, …}` (un niveau = un bloc) : ce qu'il faut savoir, en clair, pour faire les
exercices de ce niveau. Le moteur le pose deux fois : dans la page d'atelier (encadré replié « 📘 Le cours », sous
l'ouverture), et dans chaque bloc d'exercices inséré dans une séquence. La synthèse élève ne le recopie plus
depuis la règle d'or n°316 : elle a son propre texte (voir plus bas). Forme : de courts intertitres `<h3>`, des listes `<ul>`, au besoin un petit tableau dans
`<div class="defile">` ; pas de pavé. Le cours ne remplace pas « à retenir » (trois à cinq phrases) : il le détaille.

Il s'inspire du cahier « 123 Techno » (Bordas 2021) que le professeur utilise — inventaires de lecture dans
`/tmp/claude-0/-home-claude/d6298444-879c-5293-88ba-e1819d5abba1/scratchpad/inventaire_*.md` — **sans jamais le
recopier** : nos mots, nos exemples (objets-fils), nos schémas. Le site est public ; aucun énoncé, aucune image,
aucune tournure reconnaissable de l'éditeur. Ne jamais citer Bordas dans une page élève (n°309) ; la source
d'inspiration se dit dans `NOTES_PROF`.

## La synthèse élève (`synthese_<module>.py`, règle d'or n°316 révisée)

Depuis le 29/10/2026, la synthèse élève suit le skill `synthese-vulgarisee` et le pilote `5e_C1.1` : une fiche de
révision qu'un élève de 6e lit seul, sur **deux pages A4**. Son texte est dans `_generation/synthese_<module>.py`
(modèle : `synthese_besoin.py`) :

- `H1`, `PB` (la ligne sous le titre), `QUESTION` (la question de l'atelier, au centre de la carte) ;
- `PARTIES` : cinq à sept parties, rangées 5e → 4e → 3e, chacune avec `niveau`, `emoji`, `titre` (une question),
  `titre_court`, `carte` (la réponse en une phrase), `exemple` (l'exemple de l'atelier en une ou deux lignes, au plus
  une rangée de cases `div.chaine`, sans schéma SVG), `retenir` et `piege` (une ligne, celui que vise le QCM) ;
- `LEXIQUE` [(français, anglais, définition d'une ligne)] : 15 à 19 mots. Son titre porte l'ancre `#les-mots`, la
  cible des liens « @synthese#les-mots » des ouvertures.

« Ce que dit le programme » est tiré du référentiel (`moteur.formulation`), jamais recopié. Avant de livrer :
`python3 _outils/mesurer_impression.py <synthèse>`, puis avec `--police 'Liberation Sans'` : deux pages, aucun titre
seul. Phrases de 25 mots au plus ; unités en toutes lettres dans chaque partie (n°312) ; sigles expliqués (n°313).

## Les exercices

- 3 à 7 exercices **pour toute la représentation**, répartis sur les niveaux prévus au plan.
- Chaque exercice : `id`, `titre`, `code` (un code du référentiel, vérifié dans
  `_outils/data_competences.py`), `duree`, `objectif`, `production`, `mots` (le lexique de
  l'exercice : tout mot technique ou un peu difficile), `documents` (facultatif), `intro`
  (facultatif), `consigne`, `critere`, `widgets`, `aides` (deux), `jumeau` (après l'aide 2),
  `correction` (lignes de démonstration, la dernière en `("conclusion", …)`), `retenir`, `piege`.
- Types de questions (`widgets`) : `choix`, `cases`, `classer`, `liste`, `texte`, `slots`
  (cases d'un schéma vivant), `croquis` (dessin à l'écran, avec relecture), `tableau` (un tableau qui
  se complète dans ses cases, par menus déroulants). Les options d'un choix s'écrivent une par ligne :
  le moteur les met en colonne.
- **Un cahier des charges, ou un tableau de critères, que l'élève complète se fait avec `tableau`**
  (demande du professeur, 31/10/2026) : jamais un tableau déjà rempli suivi de questions séparées. Chaque
  case est un texte donné (une chaîne) ou un menu `dict(options=[(valeur, libellé)…] ou menu="<liste de
  menus>", bonne=…, retours={valeur fausse: pourquoi}, indice=…, avant=…, apres=…)` ; une ligne,
  `dict(nom="Ligne 3, la cuve", cases=[…])` — le menu se lit « Ligne 3, la cuve — Critère ». Champs du
  widget : `colonnes`, `lignes`, `menus` (listes partagées), `largeurs` (en %), `legende`, `intro` (au-dessus
  du tableau : ce qui décide des réponses, par exemple les paroles du client pour la flexibilité), `note`.
  Un menu seulement là où la case fait réfléchir ; les pièges sont des formes que les élèves écrivent
  vraiment (une désignation qui est un nom, une phrase avec un sujet, une solution). **Un retour dans
  `retours` pour chaque option fausse de chaque menu** (✘ et pourquoi, une ou deux phrases) : `indice`
  n'est qu'un filet. Modèles : exercice 6 de `donnees_interacteurs.py`, exercice 3 de
  `donnees_exigences.py` (le banc les vérifie option par option : `RETOURS_PAR_OPTION`).
  Le moteur ne coupe jamais un mot : une colonne trop étroite pour le plus long mot de ses options
  s'élargit, et un tableau qui ne tient plus dans son cadre passe en cartes ; `largeurs` reste une
  proportion, pas une contrainte. À l'impression, le choix s'écrit en texte (la liste d'options de la
  fiche papier est retirée).
- **Un défi Bonus se fait à l'écran, ou il dit « sur ta feuille »** : jamais « dessine » sans dire où. Un
  Bonus qui construit un schéma porte `champs` (`name`, `label`, `cible` : l'identifiant d'une case vivante
  du schéma, `groupe` : le nom d'une branche, `exemple` pour le banc), `schema` (le SVG, ses cases vivantes
  en pointillés), `legende`, `ecran` (le geste à l'écran) et `papier` (la consigne sans JavaScript et sur la
  feuille imprimée, « Sur ta feuille : … ») : ce que l'élève écrit se dessine dans le schéma, à mesure, et se
  sauvegarde. Modèle : Bonus 4e de `donnees_carte_mentale.py` (le badge de la salle de technologie).
- **Des menus posés dans les cases d'un schéma** (`menus`, demande du professeur du 04/11/2026, sur le modèle de 5e_C2.1
  a) : `schema` (le SVG et ses cases vivantes), `cadre` (le viewBox), `cases` [dict(`name`, `cible`, `x`, `y`, `l` — centre
  et largeur du menu en unités du dessin —, `repere`, `legende`, `options`, `bonne`, `ok`, `retours`)], `papier` (« Sur ta
  feuille : … »). Quand le dessin a la place, chaque menu est dans sa case ; sinon il passe dessous et le mot choisi
  s'écrit dans la case. **Un retour par option fausse de chaque menu**, exigé par le moteur ; ils s'écrivent sous le
  dessin, avec le repère de la case. Modèle : `menus_mots()` de `donnees_besoin.py` (les mots de référence de la bête à
  cornes).
- **Un exercice à `etiquette`** (« Pour commencer », « 🧠 Rappel ») garde ce nom dans son onglet et son titre et ne prend
  pas de numéro : les autres gardent « Exercice 1 », « Exercice 2 »… que les ouvertures et les séquences citent. Un
  exercice propre à une séquence (une piqûre de rappel sur son objet) va dans `RAPPELS` du module, pas dans les onglets ;
  `incrustations.py` et les panneaux (`RAPPEL_PANNEAU`) le trouvent là.
- Une page de niveau totalise 30 à 40 minutes d'exercices.
- **Pour le banc de tests automatique** : chaque widget `texte` porte un champ `exemple` — une réponse juste qui
  satisfait tous ses critères et aucun interdit (le moteur l'ignore, le banc la saisit). Un widget `liste` dont les
  `nom` des attendus ne satisfont pas leurs propres motifs porte aussi `exemple` (les lignes justes, séparées par
  `\n`).

## Les règles du site, celles qui pèsent ici

- **Deux noms** : le mot du programme d'abord, le nom courant ensuite (« diagramme des interacteurs
  extérieurs, souvent appelé diagramme pieuvre »).
- **Une action par ligne** (règle d'or n°342, 18/11/2026) : la définition qui ouvre la consigne a sa ligne,
  puis chaque action la sienne, numérotée ① ② ③ (`<br>` entre elles), sans « ; », « , puis » ni « Enfin, »
  pour les coudre. Une précision (« Tes choix s'écrivent dans le schéma ») reste avec son action. Vérifier :
  `python3 _outils/controle_consignes_a_la_ligne.py --strict` sur les pages construites.
- **Une consigne explique les mots qu'elle emploie** (on redit dans la consigne ce qu'est un critère,
  une fonction technique…). Chaque mot difficile a aussi sa ligne dans `mots`.
- **On parle à l'élève** : « tu » pour guider, « je » dans le positionnement. Jamais « tu as fait »
  (ni l'an dernier, ni plus tôt) : l'ouverture (`avant`) nomme des compétences, avec leur code, et un
  lien pour les rattraper.
  Liens de rattrapage : `"@synthese#les-mots"`, `"@niveau:5e#<COURT>_5e_e1"` (page d'un autre niveau
  du même atelier), `"@atelier:<module>:<niv>#<ancre>"` (page d'un autre atelier).
- **Aucune trace de la fabrique** dans ce que lit l'élève : ni numéro de règle, ni « dépôt », ni nom
  d'agent, de lot, de Pascal. (Permis dans `NOTES_PROF`, `CHAINE`, `VERBES`.)
- **Correction exhaustive**, même quand tout est juste ; **mise en page de démonstration** : une idée
  par ligne, « → » entre les étapes ; chaque piège réfuté.
- **Aide 2 = le raisonnement**, suivie d'un **exercice jumeau** à valeurs différentes, avec sa correction.
- **Aucun sigle nu** : un sigle s'écrit en toutes lettres la première fois, et entre dans `mots`.
- **Fiction déclarée** : `MENTION_FICTION` dit ce qui est imaginé. Un chiffre réel se source.
- **Très basse tension** seulement ; le 230 V n'apparaît que comme danger.
- **Contextes** : Martinique (Sainte-Luce, cyclones, eau, soleil), collège, objets-fils —
  5e : vélo-cargo, lampadaire intelligent ; 4e : jardin connecté (système d'arrosage), dans une école de Brooklyn, à New York ;
  3e : station d'alerte cyclonique.
- **Jamais la couleur seule** dans un schéma : chaque couleur est doublée d'un mot.
- **Décisions du professeur du 24/10/2026** : le diagramme pieuvre montre ses fonctions dès la 5e — la fonction
  principale (FP) relie deux éléments extérieurs **en passant par l'objet**, chaque fonction contrainte (FC) relie
  l'objet à **un seul** élément ; une fonction s'écrit avec un verbe à l'infinitif. Le cahier des charges fonctionnel
  est un tableau Fonction · Désignation · Critère · Niveau · Flexibilité, la flexibilité notée par classe : F0
  (nulle : impératif), F1 (faible : peu négociable), F2 (moyenne : négociable), F3 (forte : très négociable). Les
  normes et règles restent des exigences, jamais des bulles de la pieuvre. Le pilote (`donnees_interacteurs.py`,
  exercices 3 et 6) montre la forme.
- **Mécaniques d'exercice variées** : compléter, relier (`classer`), trouver l'intrus, corriger une erreur dans un
  schéma, construire, justifier un choix — pas seulement des choix successifs.

## Le QCM (`q_<module>.py`)

- 30 questions fixes, réparties par code comme le dit le plan ; au moins 5 par code évalué ;
  au moins 3 illustrées (images du dossier `Images/`, déclarées dans `IMAGES`).
- Chaque question : 4 propositions, **la bonne en premier** ; `expl`, `ex`, `err`, une réfutation par
  distracteur (dans le cas étudié, pas une loi générale), `ret`.
- Un distracteur est plausible ; le meilleur est **vrai mais hors sujet**.
- **La bonne réponse ne se devine pas à sa longueur** : `qbanque.Banque.fin` refuse plus de 2 bonnes
  réponses détachées (± 8 caractères) et plus de 40 % de bonnes réponses les plus longues.
- `Q = B.fin(30, {code: nombre, …})` à la fin du fichier.

## Avant de rendre

1. `python3 build.py <module>` et `python3 build_qcm.py <module>` sans erreur.
2. Depuis la racine du dépôt :
   `python3 _outils/controle_longueurs.py <dossier de l'atelier>`,
   `node _outils/verif_qcm_coherence.mjs <qcm>`,
   `python3 _outils/controle_hierarchie.py <dossier de l'atelier>`,
   `python3 _outils/controle_regles_visibles.py <dossier de l'atelier>`,
   `python3 _outils/controle_medias.py <dossier de l'atelier>`.
3. `python3 banc_ateliers.py <module>` (depuis `_generation/`) : il doit finir sur « N / N tests passés ».
   Il ouvre chaque page à 390 px, vérifie chaque exercice à vide puis rempli juste (avec les `exemple`),
   la sauvegarde, le QCM et les synthèses.
4. Ouvrir chaque page de niveau dans Chromium (Playwright) : zéro erreur JavaScript, pas de défilement
   horizontal à 390 px, chaque exercice vérifié une fois juste et une fois faux.
5. Regarder chaque dessin rendu (capture PNG) : aucun texte qui déborde, aucune flèche qui vise à côté.
6. Écrire au fur et à mesure : une session peut être interrompue ; un fichier écrit à moitié vaut mieux que rien.
