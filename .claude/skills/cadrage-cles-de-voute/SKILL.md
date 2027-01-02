---
name: cadrage-cles-de-voute
description: "Cadrer une séquence du dépôt en-ligne-pour-le-cycle-4 avant de l'écrire, puis l'auditer avant de la valider, avec les vingt clés de voûte (n°306, 87/311, 337, 343, 346, 347, 348, 378, 385, 386, 387, 389, 391, 392, 394, 395, 397, 400, 401, 402), vingt-huit questions à réponse vérifiable et une grille sur 100 points où un zéro aux critères 1 ou 2 bloque. À utiliser au début de tout lot, à chaque révision, et pour noter une page après un audit externe."
---

# Cadrer, puis auditer, avec vingt clés de voûte

Décision de Pascal du 21/11/2026, sur l'audit de l'entraînement DNB de `3e_C6.2` : 360 règles ne se lisent plus ; sept
principes cadrent une séquence, et les autres règles se rangent sous eux. Grille reprise en tête de `_outils/METHODE.md`.

## 1. Au début du lot : cadrer (dix minutes)

Écrire, avant toute page, une ligne par clé de voûte :

1. **Squelette (n°306)** : combien de séances de 55 min, où vont Bonus, Bilan, QCM.
2. **Rappel (n°87, n°311)** : quels prérequis, quel exemple guidé, quel cas neuf. Pascal change de collège chaque année :
   aucun élève n'a fait sa séquence précédente (n°304). **En vigueur depuis le 03/12/2026 (n°369, « Ce qui compte
   revient »)** : à partir de la séance 2, quelles deux ou trois questions l'élève résout **de mémoire**, avant le rappel
   déplié, sur les acquis 🔑 des séances d'avant (skill `reprise-espacee`).
3. **Trois lignes (n°337)** : ce que l'élève apprend, sait faire, et le seuil chiffré de réussite.
4. **Question seule (n°343)** : quels nombres et quel état de départ chaque question devra donner (n°350), et quel
   schéma elle affichera avec elle quand elle en parle (n°331, « l'élève répond le schéma sous les yeux »).
5. **Preuve écrite (n°346)** : le document inédit et ses quatre questions rédigées (skill `tache-finale-redigee`).
6. **Retour (n°347)** : comment l'élève saura quoi reprendre après « Vérifier ».
7. **Langue du cours (n°348)** : la planche de référence des formes, des mots et des nombres.
8. **Moins à lire, plus à voir et à entendre (n°378, en essai depuis le 05/12/2026)** : combien de mots visibles par
   séance (≤ 1 200, soit 9 min de lecture pure à 128 mots/min) et par écran (≤ 150, n°377) ; quel visuel pour chaque
   écran qui parle d'un objet (n°380) ; quelles consignes ont leur 🔊 (n°379) ; la palette commune (n°381). Skill
   `moins-lire-voir-entendre`.
9. **Algorigramme dans l’exercice (n°385)** : quel schéma est visible dès la consigne, quelles cases restent vierges,
   quels champs leur correspondent, et quelle production déjà saisie se retrouve sans refaire la saisie.
10. **Le schéma est la question (n°386)** : quelles cases l'élève remplit DANS le dessin (sans fenêtre modale), quel
    jumeau exécute sa production et sur quels cas limites, ce qui se met côte à côte, quel numéro relie chaque question
    à sa correction, quelle capture Packet Tracer montre un réseau. Skill `schema-a-completer`.
11. **Une animation parle (n°387, en essai depuis le 10/12/2026)** : chaque animation pas à pas a sa voix (.ogg et .mp3, 1…N), la voix de l'étape se joue au geste (Suivant, Précédent, chapitre), s'arrête d'un bouton ou d'Échap ; un film qui explique porte sa piste son. Jamais d'autolecture au chargement. `python3 _outils/controle_animations_son.py`.
12. **Un réseau se montre tel que Packet Tracer le dessine (n°389, en vigueur depuis le 11/12/2026)** : quel réseau la séance montre, construit dans Packet Tracer (ou Filius, si l'activité s'y fait) avec ses noms et ses adresses ; quels gestes du logiciel (palette, câble, IP, ping, Simulation) sont des captures réelles ; le `.pkt` proposé ; l'arrière-plan premium des lieux de la séance (Canva ou mieux), posé dans Packet Tracer, chaque appareil dans son lieu ; le crédit © Cisco ; ce qui reste un dessin (conception au cahier, concept, table), et pourquoi. Skill `reseau-packet-tracer`, `python3 _outils/controle_reseau_packet_tracer.py`.
13. **Une question par écran (n°391, en vigueur depuis le 20/12/2026)** : la page s'ouvre en mode mission — une
    séquence à chaque visite (« 📄 Page complète » ne vaut que pour la visite en cours), un TP en mission forcée
    (`<meta name="mode-mission" content="force">`, sans bouton « Page complète ») ; chaque écran tient une question, et
    dans un TP une étape (`ol.etapes > li` : « étape 3 sur 12 », le titre du palier en tête, « ce que tu dois obtenir »
    au dernier écran). Contrôles : `python3 _outils/controle_mode_mission.py` (M6), `node _outils/mode_mission/banc_defaut.mjs`.
14. **Les numéros d'un film se touchent (n°392, en vigueur depuis le 20/12/2026)** : tout film qui numérote des pièces
    finit sur son image complète numérotée ; ses pastilles sont relevées dans `_outils/film_reperes/reperes.json`, la page
    porte la légende numérotée et le bloc posé par `poser.py` ; l'élève touche un numéro, le nom s'affiche. Skill
    `film-reperes-touchables`, contrôle `python3 _outils/controle_film_reperes.py`. Un film se règle aussi à la vitesse
    d'un élève : ×1,3 sur tous les films le 20/12/2026 (Pascal : « légèrement » trop rapide).
15. **La correction démontre, le logiciel est guidé, tout le monde comprend (n°394, en vigueur depuis le 22/12/2026)** :
    quelles questions demandent une démonstration (on cherche, on sait, étapes avec leur « Pourquoi ? », résultat, on
    vérifie) et lesquelles une ligne de raison ; quels gestes de logiciel ou de site l'élève fait, et leur méthode
    illustrée (fais, tu dois voir, pourquoi, capture au cadre jaune, si ça bloque). Dès le premier geste, l’URL exacte de l’outil web et le fichier de départ nécessaire sont accessibles, sans recherche ni saut d’écran ; pour un logiciel installé, préciser comment l’ouvrir. Skill `correction-demontree`,
    contrôle `python3 _outils/controle_correction_demontree.py`.
16. **Le losange pose une question ; ses branches donnent les réponses (n°395, décision de Pascal du 23/12/2026)** :
    tout test binaire présenté à l'élève de cycle 4 s'écrit comme une question fermée, explicite et terminée par « ? »,
    y compris les propositions de bonne réponse et de distracteurs d'une case à compléter. Les deux sorties portent Oui/Non
    (ou Vrai/Faux), chacune correspond à la valeur de vérité. Les actions s'écrivent à l'infinitif ; une case vide peut rester
    vierge ou indiquer « À compléter » sans souffler la réponse. Cette exigence didactique précise la n°393 et va au-delà de
    la norme ISO 5807 §9.2.2.4, qui demande l'évaluation d'une condition, pas sa ponctuation. Une syntaxe de code, un sujet
    officiel reproduit ou une décision à plusieurs sorties garde sa forme authentique ; on explique sans pénaliser une
    expression booléenne équivalente. Ne jamais modifier valeurs internes, seuils, branchements ou barèmes pour ajouter
    un signe de ponctuation. Contrôle ciblé : `python3 _outils/controle_questions_losanges.py` ; compléter par revue graphique
    des dessins statiques, des autres moteurs et des aides, puis cas limites en vrai navigateur.

17. **Un film montre l'objet en train de fonctionner (n°397, décision de Pascal du 23/12/2026)** : pour chaque film ou
    objet 3D de la séquence, quelle cause et quel effet l'élève voit ; une pièce n'est nommée qu'au moment où elle agit, avec
    le numéro et le mot de la légende ; la page dit que l'image réaliste est calculée par un ordinateur, pas filmée. Skill
    `film-3d-comment-ca-marche`. Pas de film dans la séquence : la clé est sans objet, on ne l'ajoute pas pour elle.

18. **L’identité visuelle indique le thème et le parcours (n°400, en essai, décision de Pascal du 02/01/2027)** : vérifier l’identité réelle des ressources et le même gabarit pour un même rôle. Trois thèmes et leurs jetons ; liseré combinant exactement les thèmes réels pour les groupes mixtes, trois pour les outils transversaux. Platine exclusivement au bouton/pastille CRCN ; fonds neutres et couleurs scientifiques/code/états conservés. Une lueur intérieure/latérale est facultative, sans effet illisible ni troncature. Contrôler les états ouverts/fermés, au clavier, en impression, à 390 et 1 280 px. Ce contrôle transversal complète n°381 et n°378 ; ne pas changer les points de la grille sur 100.

19. **On doit pouvoir comprendre la page au premier coup d’œil, même sans tout lire (n°401, en essai, décision de Pascal du 02/01/2027)** : au premier regard, identifier sujet, question, geste ou leçon et informations indispensables ; une idée par unité de lecture, titres courts, mots-clés dotés d'un rôle, espaces cohérents et aides non indispensables dépliables. Ne pas cacher le cours ni séparer question, réponses et retour ; pas de cartes décoratives systématiques ni texte utile tronqué. Capturer avant/après à 390/1280, mesurer repérage, densité, contrastes et distances, rejouer les états et le clavier. Cible de 5 secondes pour observation du premier regard (à éprouver, non imposée aux élèves) ; comparer sans changer les contenus pédagogiques. Skill `premium-moodboard-editorial`. Grille sur 100 inchangée.

20. **Une phrase se lit comme un enseignant qui explique naturellement à un élève (n°402, en essai, décision de Pascal du 02/01/2027)** : dans titres, consignes, légendes et retours visibles, remplacer les tirets longs de prose par une ponctuation adaptée. Préserver mots composés, codes et plages structurantes, signe moins, données, URL, commandes et citations authentiques ; ne jamais remplacer à l'aveugle dans code ni modifier question/réponse/barème. Chercher la source de génération, relire chaque changement, comparer les textes visibles (dont ceux générés), contrôler les états, clavier, 390/1280 et hors connexion si concerné. Skill `premium-ponctuation-naturelle`. Grille sur 100 inchangée.

Sept, pas neuf (22/11/2026, audit #867) : la n°331 se range sous la clé 4, la n°369 sous la clé 2 ; la n°361
(un contrôle regarde la page ouverte) est une règle de fabrique — elle dit comment on vérifie, pas ce qu'une
séquence doit être. Une règle nouvelle qui se dit « clé de voûte » précise l'une des sept, ou se justifie
contre elles.

**Huit depuis le 05/12/2026 (n°378, en essai ; carte blanche de Pascal sur les décisions de l'audit premium).** La n°378
ne précise aucune des sept : elle se justifie contre elles. Les sept supposent que l'élève lit — une question qui se lit
seule, trois lignes, un rappel, un document. Or 38,9 % des élèves entrent en 6e fragiles ou à besoins en fluence
(43,5 % à l'entrée en 4e, DEPP 2025), et une séance du site demandait en médiane 7 minutes de lecture pure. La n°378
garde l'accès au texte que les sept exigent ; ses règles (n°377, 379, 380, 381) et les n°331, 342, 375 se rangent sous
elle. La neuvième (n°385, décision de Pascal du 08/12/2026) fixe l’emplacement du schéma de travail et préserve ce que
l’élève doit effectivement compléter, même quand la représentation est réemployée dans une autre activité.

**Côté fabrique, une clé à part (n°383, 05/12/2026)** : elle ne dit pas ce qu'une séquence doit être, mais comment on
travaille à plusieurs sessions — lire qui touche quoi à l'ouverture (automatique), réserver avant de toucher
(`_outils/chantiers_en_cours.py`, `CLAUDE.md`). Elle ne compte pas dans la grille sur 100.

**Si la séquence fait programmer dans la page** (C6, C8, C9) : écrire aussi les versions du programme et leur table
(n°373), les entrées du banc (sous, à, au-dessus de chaque seuil), et où l'élève écrit sa prévision avant d'essayer
(n°374) — skill `banc-essai-programme`. La n°333 (« une réussite affichée prouve la production réelle ») se range sous
la **clé 6** : un score ne dit quoi reprendre que s'il juge ce que l'élève a vraiment produit — un programme exécuté,
pas son texte ; un essai, pas une prévision (`3e_C6.1` ; décision de Pascal du 22/11/2026). Elle se vérifie par la
question 18 ci-dessous.

Ajouter le critère de recette demandé par Pascal (« avec 6 justes et 2 blancs, la page affiche… »). Sans critère, on
ne sait pas quand c'est fini.

## 2. Avant de valider : vingt-huit questions

Chacune se répond par un nombre ou un oui/non constaté.

1. Où l'élève rédige-t-il une réponse, sans propositions, sur un document jamais vu ?
2. Combien d'activités `eleve_qui_ne_lit_pas.py` valide-t-il ? (attendu : 0, skill `eleve-qui-ne-lit-pas`)
3. Avec des cases vides, la tâche « répondre à tous » reste-t-elle non cochée ?
4. Après une erreur, le message cite-t-il le numéro sans la bonne réponse ?
5. Chaque symbole des documents a-t-il la forme de la planche du rappel ?
6. Un document d'exercice, ou sa description, contient-il la réponse ?
7. Chaque énoncé donne-t-il état de départ, unité, type de nombre, capteur ?
8. Chaque seuil est-il joué sous la valeur, à la valeur et au-dessus (n°351) ?
9. Fiche, trois lignes et code portent-ils les mêmes seuils (`controle_memes_nombres.py`) ?
10. À partir de la séance 2, le rappel est-il replié, avec exemple guidé et cas neuf ?
11. La page s'ouvre-t-elle seule, dans un dossier vide, réseau coupé, sans erreur ?
12. À 390 px : défilement horizontal ? texte des schémas d'au moins 13 px à l'écran ?
13. Combien de pages A4 pour la partie ouverte ? un schéma séparé de sa question ?
14. Chaque lien de l'accès rapide ouvre-t-il l'onglet qu'il nomme (n°359) ?
15. Le rapport de tests écrit-il ce qui n'a pas été vérifié ?
16. Chaque chiffre du journal, de la fiche et du rapport a-t-il été recalculé ?
17. Chaque sigle de la page est-il écrit en clair au moins une fois, à sa première apparition si possible
    (`controle_sigles_expliques.py` ; n°44, consigne de Pascal du 22/11/2026) ?
18. Si l'élève écrit un programme : chaque vérification l'exécute-t-elle, et une écriture juste différente (apostrophes,
    `is True`) obtient-elle le même verdict ? (`controle_verification_execute.py` : 0 ✘ T ; n°333, skill
    `banc-essai-programme`)
19. Combien de séances dépassent 1 200 mots visibles, et combien d'écrans 150 ? (`audit_densite_lecture.py`,
    `mesurer_charge.mjs` ; n°377, n°378)
20. Combien de blocs de 60 mots et plus ne montrent rien, et chacun a-t-il été jugé à l'œil ? (`audit_densite_lecture.py` ;
    n°380)
21. Combien de consignes s'écoutent, et la page parle-t-elle sans la synthèse du navigateur ? Les couleurs sont-elles
    celles de la palette ? (`controle_voix_consignes.py`, `controle_jetons_couleurs.py` ; n°379, n°381)

22. Pour chaque exercice qui demande un algorigramme donné : le schéma de travail est-il visible dans son bloc
    avant l’essai, à 390 px, en mode essentiel/mission, hors ligne et sur papier (si prévu), sans révéler les cases
    attendues ni déplacer l’élève vers un autre écran (n°385) ?
23. Combien d'animations pas à pas restent muettes, et la voix de chaque étape se joue-t-elle au premier geste sans second clic ? (`controle_animations_son.py` ; audit `docs/chantiers/AUDIT_ANIMATIONS_SON.md`)
24. Chaque étiquette de compétence (5e_C4.1…) s'ouvre-t-elle au survol, au clavier et au toucher, avec la compétence, celle du programme dont elle dépend et les domaines du socle ? (n°388 ; `controle_infobulle_competences.py`, banc `infobulle_competences/banc_infobulle.py`)

25. Au premier geste d’un logiciel ou site, l’URL officielle exacte (bon éditeur, mode/carte si connus) est-elle visible et cliquable en Mission à 390 px ? Le document de départ requis est-il accessible sans révéler de réponse, avec alternative locale honnête ? (`controle_acces_logiciels.py` pour les méthodes web connues et scénarios Onshape, puis contrôle réel de l’écran.)

26. Chaque losange binaire et toutes ses étiquettes (bonnes **et** fausses) sont-ils des questions fermées, lisibles dans le
    dessin, avec des sorties Oui/Non ou Vrai/Faux explicites, sans modification des valeurs logiques ni indice typographique
    de la réponse ? (n°395 ; `controle_questions_losanges.py` + revue humaine SVG, autres moteurs et sujets de référence).

27. Une consigne de manipulation reste-t-elle entièrement réalisable seul ? Si plusieurs élèves travaillent ensemble,
    leur organisation est-elle libre, chacun manipulant, observant, justifiant et vérifiant, sans rôle ou permutation
    imposés ? Les preuves sont-elles individuelles ou explicitement attribuables ? Si la coopération elle-même est un
    objectif, l'activité indique-t-elle une alternative d'entraînement seul et distingue-t-elle la preuve de collaboration
    effective ? (n°396, complément aux clés 4 et 7 ; relecture des consignes, titres d'étapes, voix et fiches professeur).

28. Chaque film montre-t-il une cause puis son effet, et la page dit-elle que l'image est calculée ? (n°397 ; relecture à
    l'œil, film joué jusqu'au bout)

## 3. Noter sur 100

Paliers seulement — zéro, la moitié ou le plein — pour ne pas inventer une précision. **Un zéro aux critères 1 ou 2
bloque la séquence**, quel que soit le total.

| Critère | Points | Plein si… | Zéro si… |
|---|---|---|---|
| 1. Preuve de compétence | 15 | réponse rédigée sur document inédit, avec grille | tout se coche |
| 2. Questions qui ne soufflent pas | 15 | n°360 à 0, places réparties, documents sans réponse | la plus longue ou une place fixe valide |
| 3. Retour qui dit quoi reprendre | 12 | numéros à revoir, indice avant corrigé, corrections exhaustives | un score seul |
| 4. Cohérence cours, document, énoncé | 12 | mêmes formes, mots, nombres ; aucune hypothèse tue | un document contredit le rappel |
| 5. Rappel et progression | 10 | prérequis rappelés, exemple guidé, cas neuf, transfert | rien n'est rappelé |
| 6. Lire peu, voir, entendre ; téléphone (n°378) | 10 | séances ≤ 1 200 mots, écrans muets jugés, consignes 🔊, 390 px sans défilement, schémas lisibles | illisible au téléphone, ou une séance qui demande plus de 10 min de lecture pure sans voix ni image |
| 7. Accessibilité | 8 | axe-core sans défaut, contour ≥ 3:1, mode allégé complet (n°29) | le clavier est bloqué |
| 8. Usage de classe | 8 | 55 min tenues, impression courte, hors ligne, sauvegarde qui avertit | dépend du réseau |
| 9. Vérification déclarée | 5 | bancs rejouables, revue d'écran, non-vérifié écrit | aucun test rejouable |
| 10. Preuve en classe | 5 | durée mesurée, trois copies comparées | aucun passage en classe |

Lecture : 85 et plus, publiable ; 70 à 84, publiable avec la liste des corrections ; 50 à 69, à reprendre avant la
classe ; moins de 50, à refaire. Étalonnage (21/11/2026) : l'ancienne page de l'entraînement DNB était bloquée (zéro
aux critères 1 et 2) ; la nouvelle obtient environ 86, faute de mesure en classe.

## 4. Les anti-patterns à reconnaître

La bonne réponse « bien expliquée » (plus longue) · le schéma généreusement annoté · le rappel qui donne une partie
pour le tout · le score global flatteur · le bandeau tout coché · ajouter des questions avant de corriger · vingt
contrôles verts sans regarder · mélanger les réponses au hasard · la durée écrite au jugé · le mode allégé qui retire
les corrections · imprimer toute la page · « le brevet se joue dans les distracteurs » · la règle d'or du soir sans
contrôle · le « premium » sans critère.

**Avant la PR** (audit du 10/12/2026) : les contrôles du site que toute vague rejoue — tableau « Les contrôles du site qu'une vague ou une page neuve rejoue » du skill `controle-qualite-lot` (`verif_regles_audit.py` pour les n°23 et n°54, `controle_mode_mission.py`, `hors_ligne/poser.py --verifier --tout`, `controle_contraste_liens.mjs`, `controle_code_colore.mjs`, `controle_hierarchie.py`…) ; « règles d'or : vertes » ne s'écrit au journal qu'après `verif_regles_audit.py` (n°299).
