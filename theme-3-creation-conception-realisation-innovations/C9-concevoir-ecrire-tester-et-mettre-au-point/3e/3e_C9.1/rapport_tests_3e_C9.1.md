# Rapport de tests — Atelier « Variables, types et systèmes » (3e_C9.1)

> **État au 17/11/2026 — ce qui fait foi aujourd'hui.** Les sections plus bas sont l'historique du lot, de la plus
> récente à la plus ancienne : leurs nombres (35/35, 42/42, 53/53) sont ceux de leur date. Rejoué ce jour :
> - suite du lot : `node tests_3e_C9.1.mjs .` → **89 / 89** ;
> - banc n°311 : `node tests_regle_311_3e_C9.1.mjs` → **34 / 34** ;
> - éditeur Python intégré : `node _ressources-communes/editeur-python/banc_editeur_python.mjs` → **76 / 76** ;
> - mode mission, page jouée écran par écran (`_outils/mode_mission/banc_generique.mjs`) : aucun refus.
> Restent manuels (section 4) : une impression papier réelle — élève et corrigé —, le clavier seul de bout en bout.

Date : 2026-08-26 (**harmonisation du lot** ; campagne initiale : 2026-07-30) ·
Agent : Fable · Environnement : Chromium headless (Playwright 1.55),
viewport 1280×900 + émulation téléphone 390×844 · Suite : `tests_3e_C9.1.mjs`
(**committée dans ce dossier**, rejouable : `node tests_3e_C9.1.mjs .`).

> **Mise à jour du 05/11/2026 — l'éditeur Python intégré.** L'onglet Vittascience est remplacé par l'**éditeur Python intégré** (`_ressources-communes/editeur-python/`, moteur Skulpt chargé au premier ▶ Exécuter, hors ligne) ; Vittascience reste un lien facultatif sous chaque éditeur. L'encart des gestes devient « les quatre gestes de l'éditeur Python » (écrire et exécuter, nommer, sortir, retrouver — « Documents › ta classe » écrit aux gestes 3 et 4), avec cinq captures réelles de la page (`captures_gestes.mjs`) et les captures de l'Explorateur reprises. Quatre éditeurs (activités 3, 4, 5, Bonus). Les verrous des activités 3 et 4 s'ouvrent aussi par une exécution menée au bout. Onze contrôles ajoutés : Skulpt absent à l'ouverture ; les quatre blocs posés ; le verrou de l'activité 3 (refusé, puis 8/8 après ▶) ; pour chaque exercice, le code de départ s'exécute et donne la sortie attendue (activité 4 : la `TypeError` de la ligne 7, expliquée) et le programme de la correction donne la sortie de la correction (« Q - 96 St 2 min | 25.0 C », 3 2 1 3, le marathon) ; aucun réseau.
> Suite du lot : `node tests_3e_C9.1.mjs .` → **53 / 53** (42 avant ; les 42 passent) ; banc n°311 : **34 / 34**, comme avant. Banc du composant : `node _ressources-communes/editeur-python/banc_editeur_python.mjs` → **54 / 54**. Non testé : un vrai téléphone, Safari, Firefox, une impression réelle, la fenêtre « Ouvrir » de Windows.

> **Mise à jour du 31/10/2026 — règle d'or n°311 : à partir de la séance 2, l'élève voit sa séance, pas le décor.**
> À partir de la séance 2 : titre, mission, barre d'outils, sélecteur de parcours, puis le volet replié « 📖 Rappel : la situation
> et ton hypothèse » (« Avant de commencer », étiquettes, identité, note du mode essentiel, billet d'entrée, situation et lecture du
> plan, problématique et hypothèse, façons de vivre l'atelier). Restent dehors, outils de chaque séance : la progression et
> « 🗺 Où en suis-je ? ». Deux corrections au passage : le volet ne se replie qu'au chargement complet de la page (le plan de la
> ligne Q est un `<object>` : replié plus tôt, il ne se chargeait pas et la page n'achevait jamais son chargement — vu sur le lien
> direct `#act5`) ; à 390 px, les blocs de code des séances 3 et 4 faisaient défiler la page en largeur (109 et 32 px, déjà le cas
> avant) : ils défilent désormais dans leur cadre.
> Banc `tests_regle_311_3e_C9.1.mjs` (relais du thème 3, puis banc commun du thème 1) : **9 / 9 + 34 / 34**.
> Suite du lot rejouée après le volet : `node tests_3e_C9.1.mjs .` → **42 / 42**, comme avant.

> **Ce qui a changé le 26 août, et qu'il faut dire.** La campagne du 30 juillet
> annonçait 30/30. Elle avait bien eu lieu — mais **aucune suite n'était
> committée** : personne, pas même moi, ne pouvait la rejouer pour vérifier que
> le lot n'avait pas dérivé depuis. Un rapport qu'on ne peut pas rejouer est une
> affirmation, pas une preuve. La suite ci-dessous ferme ce trou.

## 1. Tests automatisés exécutés à la remise du 26/08/2026 — 35/35 réussis (état actuel : en tête)

### Les six dispositifs installés à l'harmonisation

Ces six-là n'existaient pas avant le 26 août. Chacun est vérifié **par son
effet à l'écran**, pas par la présence de sa classe CSS (règle n°135).

| Règle | Vérification exécutée | Résultat |
|---|---|---|
| n°23 | des durées ⏱ sont annoncées (6 mentions, 185 min pour 220 disponibles) | ✅ |
| n°26 | le billet d'entrée rend un feedback, **se déclare hors progression**, et la progression reste à 0 | ✅ |
| n°29 | le mode essentiel **masque réellement** la carte de référentiel — et un second clic la rétablit | ✅ |
| n°30 | le tableau de bord liste les 5 activités, aucune cochée au départ | ✅ |
| n°31 | 2 versions étayées pour 2 zones de rédaction | ✅ |
| n°34 | aucun champ de saisie sans étiquette (39 champs) | ✅ |

### Les règles d'or déjà acquises, re-vérifiées

| Règle | Vérification exécutée | Résultat |
|---|---|---|
| n°101 | 3 boutons « séance suivante », et le clic **bascule vraiment** de panneau | ✅ |
| n°122 | choisir 🅲 applique `parcours-c`, masque les blocs 🅱, **sans retirer aucun des 5 vérificateurs** | ✅ |
| n°135 | aucun tableau visible sans séparation lisible (2 tableaux mesurés au rendu) | ✅ |

### Le parcours élève

| Test | Résultat |
|---|---|
| Chargement `file://` sans erreur JS | ✅ |
| Act. 1 : les 6 étapes du simulateur de mémoire délivrent le badge 🔓 | ✅ |
| Act. 1 : validée 4/4 avec le vérificateur exact | ✅ |
| Act. 5 : **refusée** tant que les 4 tests du banc ne sont pas exécutés | ✅ |
| Audit du 12/11/2026 — act. 5 : `return 0`, un `print(3, 2, 1, 3)`, la fonction avec `>`, le train testé avant la pollution, un code modifié après le test : **refusés**, chacun avec son message ; la fonction juste : validée, 7 cases ✔ | ✅ |
| Audit — act. 4 : Vittascience seul, la ligne recopiée dans un `print` (rejeu à 95 °F), un bug restant : **refusés** ; une autre correction juste (`minutes = 3`) : acceptée | ✅ |
| Audit — act. 3 : Vittascience seul, une seule expérience : **refusés** ; les trois expériences vues, même en deux fois : validée | ✅ |
| Audit — une ancienne validation de l'act. 5, sans fonction testée, est retirée à l'ouverture, avec un message | ✅ |
| Audit — onglets au clavier (→, Fin, Début), pastilles nommées et annoncées, crédits des photos ≥ 4,5:1, plus de « le + exige le même type » | ✅ |
| Progression 1/5 · la tâche 1 cochée au tableau de bord | ✅ |
| **Sauvegarde / restauration** après rechargement (progression + réponses) | ✅ |
| Aucune sortie réseau hors iframe Vittascience | ✅ |
| Mobile 390 px : débord horizontal = **0**, zéro erreur JS | ✅ |
| Zéro lien local cassé (7 HTML parcourus) | ✅ |

### QCM

| Test | Résultat |
|---|---|
| 30 questions chargées | ✅ |
| Bonne réponse **sans** réfutation, 3 réfutations non vides, sur **chacune** des 30 | ✅ |
| Répartition des bonnes réponses A/B/C/D = **8/7/7/8** | ✅ |
| Chargement sans erreur JS | ✅ |

## 2. Contrôles statiques

- **Règles d'or mécanisées** (`python3 _outils/verif_regles_audit.py …/3e_C9.1/`) :
  **0 manquement**. Avant l'harmonisation, le lot en comptait **six** — n°23, n°26,
  n°29, n°30, n°31 et n°34.
- **n°42 — formulation du référentiel** : la formulation de la carte est celle du
  programme 2024, au mot près.
- **Aucun envoi réseau** : sauvegarde localStorage seule
  (`seq_3e_C9.1_variables_types_systemes`). Seuls les `iframe` Vittascience
  sortent, et leur absence est prévue et annoncée dans la page.

## 3. Ce que la campagne a trouvé

**Le sélecteur de parcours ne masquait rien.** Les trois boutons 🅰/🅱/🅲
étaient bien là, la classe `parcours-c` s'appliquait bien au `body`, la note
annonçait bien le parcours choisi — et **aucun élément de la page ne portait
`data-parcours`**. Le dispositif était complet et sans effet : zéro bloc masqué
sur zéro bloc concerné. Un contrôle qui aurait cherché « le sélecteur est-il
présent ? » aurait répondu oui.

C'est exactement le défaut que décrit la règle n°135, transposé : *on avait posé
le sélecteur, pas ce qu'il sélectionne*. Corrigé en rattachant les trois
descriptions de parcours à leur lettre, et en ajoutant devant chaque éditeur
embarqué la consigne propre à 🅰 et à 🅲.

> **Ce qui n'a délibérément PAS été masqué** : les barres 🧪 des éditeurs
> Vittascience restent visibles dans les trois parcours, parce que ce sont
> **elles qui portent le verrou d'expérience** des activités 3 et 4. Les masquer
> en 🅲 aurait retiré deux validations — ce qu'interdit la règle n°122.

## 4. Contrôles restant manuels (non exécutés — à faire par un humain)

- le contenu **interne** des iframes Vittascience (service externe) : seuls
  l'embarquement et le suivi d'ouverture sont testés, pas l'exécution Python
  côté Vittascience ;
- **accès réseau du collège** : vérifier que `fr.vittascience.com` n'est pas
  filtré avant la séance 2 ;
- le TP mBot2 sur robot réel (version 🅰) ;
- test sur appareils réels — seul le viewport a été émulé ;
- relecture orthotypographique humaine ; rendu à l'impression.

## 5. Échecs

Aucun test en échec à la remise (35/35). Les deux échecs rencontrés en cours de
campagne — le sélecteur de parcours sans effet, et un contrôle QCM qui exigeait
à tort que le tableau `QUESTIONS` soit exposé sur `window` — ont été corrigés,
l'un dans la séquence, l'autre dans la suite elle-même.

## 6. Rejouée le 20/10/2026 (relecture pour le distanciel)

**Ce que la relecture a trouvé, et que la suite ne voyait pas.** Le programme corrigé de l'activité 4, **exécuté avec
Python 3**, affiche `Q - 96 St 2 min | 25.0 C` (`print` sépare par des espaces) ; la page attendait
`Q - 96 St - 2 min | 25.0 C`, et sa consigne annonçait « 3 min ». La suite ne validait que l'activité 1 et le verrou de
l'activité 5 : elle n'ouvrait jamais l'activité 4. Les menus des activités avaient leur bonne réponse la plus longue
17 fois sur 26.

**Ce qui change dans la suite** (sept contrôles ajoutés) : les menus mesurés à partir des vérificateurs `sv()` de la page
(27 menus : réponse attendue présente, en tête 2 fois, aucune détachée de plus de 8 caractères) ; l'activité 4 validée
**6/6** avec la sortie réelle de Python, le lien de l'éditeur cliqué sans quitter la page ; plus aucune trace de
« Q - 96 St - 2 min » ni de « - 3 min » dans le texte ; plus de bouton ni de bloc 🅰 ; une sauvegarde d'avant le retrait,
qui mémorise le parcours « a », retombe sur « tous ». Les choix de l'activité 1 suivent les nouvelles formulations.
**Résultat : 42 / 42** (35 avant).

Le TP mBot2 n'est plus la « version 🅰 » de l'atelier, mais le prolongement sur robot réel, au collège : il reste
**non testé** ici, comme le disait la section 4.

## Reprise du 27/11/2026 — six questions sur document dans chaque QCM (n°345)

- `node tests_3e_C9.1.mjs .` : **96 / 96** (sept tests neufs : pour chaque QCM, au moins six questions sur document,
  chaque document un `doc_` du lot présent dans `Images/`, une description complète ; et `documents_qcm.py --verifier`
  à jour des pages du lot).
- `node tests_tp_mbot2_3e_C9.1.mjs` : **104 / 104** ; `node tests_regle_311_3e_C9.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 était à 3 et 0 questions sur document ; la q25
  citait le code `3e_C9.1` dans son énoncé, et l'exemple de la q28 renvoyait à « en 4e » : réécrits).
- `balayer_questions_qcm.mjs --apres` : 60 questions jouées à 390 px, 12 illustrées, 0 écart.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides) : verts ;
  `controle_schemas.mjs` : 0 ✘ (les 4 ⚠ sont sur des schémas anciens du lot, à 800 px, inchangés) ;
  `audit_aeration.py --strict`, `verif_regles_audit.py`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ controle_reprise_espacee.py --strict : chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C9.1.mjs → 96 / 96 tests réussis
- tests_regle_311_3e_C9.1.mjs → 34 / 34 tests réussis
- tests_tp_mbot2_3e_C9.1.mjs → 104 / 104 points
- ══ mode mission : 1 page jouée écran par écran, aucun refus ══
- ✅ audit_aeration.py --strict : aéré
- navigateur 390 px : S2, S3, S4 visibles, lien vers l'activité à relire valide, 390 px de large, bonne réponse « ✔ Retrouvé », console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## Vague 3 de l'audit du 10/12/2026 (11/12/2026)

- « Je me positionne » : les quatre niveaux du livret scolaire (insuffisante, fragile, satisfaisante, très bonne),
  comme en 5e et en 4e ; lignes imprimées accordées. Le QCM est annoncé avec ses 6 questions illustrées.
- Restes de l'ancienne version : le lexique dit l'éditeur Python de la page ; la synthèse dit que la capture vient de
  Vittascience et que la séquence fait quatre essais ; la page de redirection dit « immédiate ».
- Les pointes de flèche de l'essai prédit du TP mBot2 sont en unités du dessin (`markerUnits="userSpaceOnUse"`).
- Bancs : `tests_3e_C9.1.mjs` **96 / 96**, `tests_regle_311_3e_C9.1.mjs` 34 / 34, TP mBot2 104 / 104.

## 24/12/2026 — Mots en relief (n°398, en essai) : la séquence pilote du thème 3

Skill `mots-en-relief`, validé par Pascal le 24/12/2026. Aucun mot du texte n'a changé (empreinte du texte identique
avant et après, vérifiée par `_outils/relief/proposer_relief.py`).

- **Objectifs écrits avant de choisir** — ouverture : savoir ce qu'on va apprendre (variable, types, mise au point) ;
  séance 1 : dire ce que contient une variable après chaque instruction ; séance 2 : prédire ce que fait `+` selon le
  type ; séance 3 : trouver les trois familles de bugs ; séance 4 : élaborer, traduire, mettre au point.
- **Posé** : 18 notions (14 différentes, chacune avec la définition de `vocabulaire_3e_C9.1.json`), 6 vigilances,
  19 verbes de consigne ; mots cachés dans les 5 encadrés « À retenir » ; une légende repliée sous la carte
  « Avant de commencer ». 6 gras sans fonction retirés. Aucun lien logique : ces encadrés n'en écrivent pas.
- **Laissé tel quel** : la carte « Avant de commencer » (posée par `trois_lignes.py` d'après ses données), les blocs
  entre marqueurs, les mots en capitales, les noms de types du code (`int`, `float`, `str`).
- `controle_relief.py --strict` : 43 reliefs, 0,7 % du texte, aucun écart ; `poser_relief.py --verifier` : à jour.
- 48 contrôles, poseurs et bancs rejoués **avant et après** sur la page : mêmes résultats (seule la moyenne de mots par
  phrase d'un bloc passe de 6,3 à 6,4). Dont : `tests_3e_C9.1.mjs` 96 / 96, `tests_regle_311_3e_C9.1.mjs` 34 / 34,
  billets 270 combinaisons, squelette, page ouverte à 390 px, zoom à 200 %, voix des consignes (10 boutons, à jour),
  mode mission, hors-ligne, trois lignes (à jour).
- Navigateur, 390 px, au doigt : la définition s'ouvre près du mot et se ferme par Échap (le focus revient au mot) ;
  en mode mission elle passe au-dessus des barres et se ferme par « Suivant » ; « Cacher les mots à retenir » (bouton de
  44 px de haut), un mot touché → « 1 mot retrouvé sur 2 » ; aucune erreur de script ; 390 px de large.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **93 gras dans le fil du texte.** 91 gardés, dont 30 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **2 retirés** (le mot reste, la balise part) : « Elles ne comptent pas dans ta progression… », « « Nos élèves n'ont pas trouvé les… ».
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — L'objet 3D à tourner, en rendu réaliste (n°397)

- `python3 tests_objet3d_mbot.py` : **68/68**, à 1 280 et 390 px : modèle dans ses limites de poids, rien de chargé avant le clic, page ouverte sans réseau, numéros, « Interroge-moi », zoom, retour, impression, sans WebGL.
- Au téléphone (390 px), l'objet et les films prennent maintenant 352 px de large, quels que soient les cadres autour d'eux.

Non exécuté : une vraie carte graphique, les postes du collège, un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 12 lignes) ; décrire (s1, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
