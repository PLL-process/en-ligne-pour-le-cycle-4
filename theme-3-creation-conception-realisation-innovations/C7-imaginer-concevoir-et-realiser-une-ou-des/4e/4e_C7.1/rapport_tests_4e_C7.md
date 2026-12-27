# Rapport de tests — 4e_C7 « Jardin connecté : concevoir » (4e_C7.1 · C7.2 · C7.3)

Date : 2026-08-26 (**harmonisation du lot** ; versions antérieures : 2026-07, agent Grok) ·
Agent : Fable · Environnement : Chromium headless (Playwright 1.55),
viewport 1280×900 + émulation téléphone 390×844 · Suite : `tests_4e_C7.mjs`
(**committée dans ce dossier**, rejouable : `node tests_4e_C7.mjs .`).

> Règle d'or n°136 : chaque dispositif est vérifié par la **mesure de son effet** — un
> nombre —, jamais par la présence de ses commandes.

> **Mise à jour du 24/10/2026.** L'exercice « Ajouter une fonction au jardin » (atelier FAST, 4e) est inséré en tête du REFAIRE, qui passe à ~30 min et exige sa réussite. La suite compte désormais **47 contrôles, 44 / 47** : les six nouveaux (REFAIRE refusé sans l'exercice, exercice à vide puis juste, fonction écrite dans le FAST, REFAIRE validé, réponses retrouvées au rechargement) passent ; les trois échecs portent sur le QCM, passé au format maison actuel (`o`, `r`, `d`, `expl`) alors que la suite lit encore l'ancien (`opts`, `exp`, sans réfutation).

## 1. Tests automatisés exécutés — 41/41 réussis

### Les dispositifs installés à l'harmonisation

| Règle | Vérification exécutée | Résultat |
|---|---|---|
| n°23 | cadre « 2 séances de 55 min » reconnaissable, 5 durées à la convention `~n min`, total 85 min pour 110 | ✅ |
| n°26 | billet d'entrée (acquis de 5e), **hors progression** — la progression reste à 0 | ✅ |
| n°29 | le mode essentiel masque la carte de référentiel **et les 6 corrections** ; un second clic rétablit | ✅ |
| n°30 | le tableau de bord liste les 6 activités, aucune cochée au départ | ✅ |
| n°31 | 3 versions étayées (hypothèse, choix de solution, réinvestissement) | ✅ |
| n°34 | aucun champ sans étiquette (38 champs) | ✅ |
| n°42 | les 3 formulations de la carte sont celles du programme, au mot près | ✅ |
| n°122 · n°136 | choisir 🅲 masque **1 bloc 🅱 sur 1**, sans retirer aucun des 6 vérificateurs | ✅ |
| n°135 | aucun des 4 tableaux visibles sans séparation lisible | ✅ |

### Le parcours élève

| Test | Résultat |
|---|---|
| Chargement `file://` sans erreur JS | ✅ |
| Act. 0 : **refusée** tant que 3 combinaisons n'ont pas été soumises au banc météo | ✅ |
| Act. 0 : le banc rend un verdict pour l'essai joué, puis l'activité se valide 2/2 | ✅ |
| Act. 1 : diagramme validé 5/5 dans le bon ordre — et **refusé (4/5) sur un ordre faux** | ✅ |
| Progression 1/6 · tâche cochée au tableau de bord · barre à 17 % | ✅ |
| **Sauvegarde / restauration** après rechargement | ✅ |
| La page ne sort pas sur le réseau (hors connexion complet) | ✅ |
| Mobile 390 px : débord horizontal = **0**, zéro erreur JS | ✅ |
| Zéro lien local cassé (5 HTML parcourus) | ✅ |

### QCM

| Test | Résultat |
|---|---|
| 28 questions, 4 propositions chacune, une explication sur chacune | ✅ |
| Bonnes réponses réparties **7/7/7/7** sur les quatre positions | ✅ |
| État déclaré : génération ancienne, sans réfutation par distracteur | ✅ (0 réfutation, conforme à ce qui est déclaré) |

## 2. Contrôles statiques

- **Règles d'or mécanisées** (`python3 _outils/verif_regles_audit.py …`) : **0 manquement**.
  Avant l'harmonisation : cinq — n°23, n°26, n°29, n°30, n°31 et n°34.
- **Aucun envoi réseau** : la page fonctionne entièrement hors connexion, sauvegarde
  `localStorage` comprise. La suite le vérifie en écoutant les requêtes sortantes.

## 3. Ce que la campagne a trouvé — le défaut le plus grave du lot

**Les 28 bonnes réponses du QCM étaient toutes en position B.**

Un élève qui clique la deuxième proposition à chaque question obtenait **28/28** sans
rien savoir. Le QCM ne mesurait plus rien : il récompensait la découverte d'un motif,
pas la connaissance. Et cela ne se voyait ni à l'écran, ni à l'usage — il faut
**compter les positions** pour que ça saute aux yeux.

Corrigé : les propositions de chaque question ont été **tournées** (l'ordre relatif des
distracteurs est conservé) pour amener la bonne réponse sur une position voulue. La
suite de positions est écrite en clair dans l'outil `repartir_qcm.mjs` : équilibrée
(7 par lettre), sans cycle apparent, et **reproductible** — ce n'est pas un tirage au
hasard qui donnerait un fichier différent à chaque exécution. L'outil vérifie après
rotation que `opts[nouvelle position]` est bien le texte de l'ancienne bonne réponse ;
sans cette assertion, une erreur de rotation aurait faussé silencieusement tout le QCM.

> **Le balayage qui a suivi.** Le même contrôle passé sur les 40 QCM du dépôt a trouvé
> **deux autres cas dans le Thème 3** (5e_C7 : 24 questions toutes en B ; 3e_C7 :
> 26 questions toutes en B) — corrigés au passage — et **trois cas dans le Thème 2**,
> hors de mon périmètre, signalés à Pascal sans y toucher.

## 4. Ce qui reste à faire (déclaré, pas caché)

- **Le QCM est de la génération ancienne du dépôt** : 28 questions au lieu de 30, format
  `{q, opts, ok, exp}`, et **aucune réfutation par distracteur**. Le standard actuel
  (voir les lots C9) explique pourquoi chaque mauvaise réponse est fausse. La mise à
  niveau n'est pas faite ici — la dire est plus utile que de la laisser croire.
- Relecture orthotypographique humaine ; rendu à l'impression ; appareils réels.

## 5. Une décision à valider par Pascal

La page annonçait « **4 × 55 min** » pour **85 minutes** d'activités. Les deux séances
manquantes ne sont pas perdues : elles se passent **ailleurs**, sur le TP « Le dé sur son
socle » (modélisation Onshape) et sur l'atelier de planification, tous deux liés en bas de
page. L'en-tête dit désormais « **2 séances de 55 min sur cette page** (+ 2 séances sur le
TP et l'atelier) — soit 4 au total pour le lot ».

C'est une formulation, pas un changement de contenu. Mais elle engage la lecture du lot :
si le découpage réel est différent, c'est à corriger d'un mot.

## 6. Échecs

Aucun test en échec à la remise (41/41). Trois échecs rencontrés en cours de campagne :
le QCM concentré en position B (corrigé, §3), trois champs de bilan sans étiquette
(corrigés), et deux critères de la suite elle-même mal calibrés — elle attendait
six durées là où l'activité 1 en porte deux vérificateurs sous une seule durée annoncée,
et elle exigeait un tableau `QUESTIONS` alors que ces QCM le nomment `questions`.

## Reprise du 04/11/2026 — la séquence passe à deux séances à onglets (vague C7 de la règle d'or n°311)

Découpage, volet « 📖 Rappel » et clôture complétée : voir la fiche pédagogique.

- `node tests_regle_311_4e_C7.1.mjs` : 15 / 15 « Où j'en suis » (ouvert à la séance 1, replié dès la séance 2 en une ligne qui garde le compte, 44 px, clavier, sans JavaScript ouvert ; à la séance 2, onglets et en-tête de la séance dans le premier écran à 1280 px, onglets dans le premier écran à 390 px : bas à 830 px pour 844), relais 9 / 9, banc commun **34 / 34**.
- `node tests_4e_C7.mjs .` : **47 / 47**, avant comme après ; deux pas adaptés (les durées se lisent dans toute la page, pas seulement à l'écran ; le réinvestissement s'ouvre par son onglet).
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- `banc_papier.py` : une fiche par séance (deux fiches), aucun texte pâle, aucun champ d'écran imprimé.
- Sorties inchangées : `controle_impression`, `controle_impression_papier`, `controle_verrous`, `controle_hors_ligne`,
  `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_hierarchie`, `controle_unites`,
  `controle_sigles`, `controle_navigation_seances` ; `verif_regles_audit.py` : autant de ✘ qu'avant, aucun nouveau.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle. Non fait : le lexique par séance.

## Révision du 15/11/2026 (ligne 40 du suivi) — boutons radio, replis, aération

Les 20 listes déroulantes qui posaient une question sont des groupes de boutons radio (règle d'or n°300) ; les deux listes du
banc météo restent des commandes (`data-interface`). La piqûre de rappel du cahier des charges est repliée à sa source, le
Bonus et la description des deux pages suivantes aussi ; l'aération passe de 28 écarts à 0.

Les bancs n'ont pas changé de questions : un shim `_groupesRadio(page)` en tête de `tests_4e_C7.mjs` et de
`tests_regle_311_4e_C7.1.mjs` coche le bouton radio de la valeur demandée ; un choix par rang (`{index: n}`, billet d'entrée)
suit l'ordre d'origine des propositions (`ORIGINE`), puisque le mélange change leur place.

- `node tests_4e_C7.mjs .` : **47 / 47**, comme avant.
- `node tests_regle_311_4e_C7.1.mjs` : « Où j'en suis » **14 / 15**. Le pas en défaut, à 390 px, est celui des onglets de la
  séance 2, attendus dans le premier écran : ils descendent à 1 063 px pour 844. **Il est en défaut sur `main` aussi**
  (même page avant la révision : 1 063 px ; 1 005 px dès le 08/11/2026). Le banc s'arrête alors avant son relais ;
  le relais `lancerBanc311Theme3`, lancé à part avec les mêmes réglages : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus ; 42 pourquoi.
- `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0. `controle_impression_papier.py` : à jour.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — neuf questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_4e_C7.mjs .` : **56 / 56** (47 avant ; neuf tests neufs : six questions sur document au moins, chaque
  image présente, chaque description, `documents_qcm.py --verifier` à jour de la séquence ; le billet présent, deux zones
  gardées et deux versions étayées, deux critères et des contre-exemples sans bouton, juste avant le Bonus, la réponse
  qui survit au rechargement). Les durées du billet s'écrivent sans parenthèses : le banc et `verif_regles_audit.py`
  (n°23) comptent « (40 min) » comme une activité, et le premier jet faisait monter la séquence à 200 minutes.
- `node tests_regle_311_4e_C7.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 9 illustrées, 90 écrans d'aide, 0 écart.
- `controle_schemas.mjs` : 0 ✘ ; les deux ⚠ « minuscule » sont ceux des deux planches d'avant (`contrainte_assemblage.svg`,
  `demarche_projet_boucle.svg`), inchangés ; les deux documents neufs regardés à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides, entraînement mélangé) : verts ;
  `verif_regles_audit.py` : 0 ✘ ; `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C7.mjs →  ═══ 56 / 56 tests réussis · captures dans /tmp/captures_4eC7 ═══
- tests_regle_311_4e_C7.1.mjs →  ══ 4e_C7.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## Vague 3 de l'audit du 10/12/2026 (11/12/2026)

- **QCM.** Les deux questions du TP (« La révolution », « Une contrainte d'assemblage »), comptées en `4e_C7.1`, laissent
  la place à deux questions d'organisation : « Ce qu'on évalue » (venue du bloc `4e_C7.2`) et « La durée du projet »
  (sur le document des quatre tâches). Trois questions `4e_C7.2` portent maintenant sur l'ajout d'une fonction au FAST,
  le geste du REFAIRE : « La fonction qui manque », « Réutiliser ce qui existe », « Ce qui change ailleurs » (à la
  place de « Ouvrir pour la pile », « Ce qu'on évalue » et « Une seule idée »). Les questions de CAO restent évaluées
  dans le QCM de `4e_C7.6`.
- **Contexte dans la fenêtre.** La question sur Mme Ortiz cite ses mots ; « La flèche qui remonte » montre le diagramme.
- **Pièges.** Le piège « En CAO » devient « Ajouter une fonction » ; « Le croquis » rejoint « Deux vraies solutions ».
- **Séquence.** Le tableau « Où j'en suis » porte les numéros des titres (1a, 1b, 2, 3, REFAIRE) ; l'encadré du
  programme ne parle plus des élèves à la troisième personne ; le QCM est annoncé avec ses dix questions illustrées.
- Banque : 30 questions, 10 par code, bonnes réponses en position 8 / 7 / 7 / 8. `tests_4e_C7.mjs` : **56 / 56** ;
  `tests_regle_311_4e_C7.1.mjs` : 34 / 34 ; aides reposées (`qcm_aides/poser.py --verifier` : à jour) ; lexique régénéré.
- `Images/contrainte_assemblage.svg` n'est plus appelée par aucune page (sa question a quitté la banque) : le fichier
  reste en place, provenance inchangée dans `SOURCES_MEDIAS.md`.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 17 notion(s) — besoin, boîtier d'exposition extérieure, capteur, contrainte, critère, démarche de projet, fonction technique, indice de protection (IP), matériau, planning, réemploi, solution technique, tâche ; 1 vigilance(s) ; 0 lien(s) logique(s) ; 2 verbe(s) de consigne ; 7 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 39 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **116 gras dans le fil du texte.** 99 gardés, dont 43 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **15 retirés** (le mot reste, la balise part) : « ça s'arrose tout seul quand la terre… », « tienne dehors », « nue », « Elles ne comptent pas dans ta progression… », « Complète ces deux lignes du cahier des… », « colonne par colonne », « nommés », « nouvelle fonction », « Écris la fonction technique qui manque », « ce qui doit changer », « que doit savoir le système », « envoyer », « deux pièces », « creuse sa place », « organiser ».
- **4 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« verbe à l'infinitif ») ; 1 vigilance (« et ») ; 2 verbes de consigne (« Écris », « Complète »).
- **Vocabulaire** : « verbe à l'infinitif ». Lexique régénéré.
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 16 lignes) ; identifier (ouverture, 4 lignes) ; décrire (s2, 1 ligne) ; relever (s2, 1 ligne). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.

## Journal ciblé du 27/12/2026 — Illustration du jardin de Brooklyn

- Avant : six bacs desséchés, aucun protagoniste. Après : situation d'investigation plus lisible, six bacs individualisés en deux rangées, élèves fictifs et enseignante, sans montrer la solution ni ajouter de mesure. Décor documenté, légende et crédits explicites (voir SOURCES_MEDIAS.md). Validation de Pascal à 19 h 57 ; ancien PNG conservé.
- Contrôles effectués : original vérifié à l'octet (blob 8446fb1a6c8012169ac103bb6ccfa8db390e01d7), nouveau PNG décodé 1536 × 1024 et inspecté, SHA256 correspondant au fichier approuvé ; remplacement limité à la figure, retour à l'ancien fragment reproduit exactement le HTML ; 23 scripts identiques, 268 attributs src/href/poster/id avant, 271 après (un src modifié et trois href de provenance ajoutés), aucune activité ou voix modifiée. Les tests de CI, déploiement et lecture sur navigateur sont à réaliser avant clôture, pas déclarés réussis ici.
