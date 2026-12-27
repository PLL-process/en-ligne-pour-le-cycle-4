# Rapport de tests — 5e_C7.1 « Mini-projet : le voyant du hall » (5e_C7.1 · C8.3 · C9.3)

> **Mise à jour du 25/11/2026 — la règle de l'activité 3b jugée en l'exécutant (règle d'or n°333, `_outils/banc_eleve/`).** Avant : une exécution qui affichait n'importe quoi ouvrait le verrou. Après chaque ▶, la page rejoue la règle avec `occupee = True` puis `False` ; le premier écart s'écrit sous l'éditeur ; un programme changé après l'essai retire la validation. Suite du lot : `node tests_5e_C7.mjs .` → **61 / 61** (55 avant) ; banc n°311 : **34 / 34**. Non testé : un vrai téléphone, Safari, Firefox.

Date : 2026-08-26 (**harmonisation du lot**) · Agent : Fable ·
Environnement : Chromium headless (Playwright 1.55), viewport 1280×900 +
émulation téléphone 390×844 · Suite : `tests_5e_C7.mjs` (**committée dans ce dossier**,
rejouable : `node tests_5e_C7.mjs .`).

> Règle d'or n°136 : chaque dispositif est vérifié par la **mesure de son effet** —
> un nombre —, jamais par la présence de ses commandes.

> **Mise à jour du 05/11/2026 — l'éditeur Python intégré.** L'onglet Vittascience est remplacé par l'**éditeur Python intégré** (`_ressources-communes/editeur-python/`, moteur Skulpt chargé au premier ▶ Exécuter, hors ligne) ; Vittascience reste un lien facultatif sous chaque éditeur. L'encart des gestes devient « les quatre gestes de l'éditeur Python » (écrire et exécuter, nommer, sortir, retrouver — « Documents › ta classe » écrit aux gestes 3 et 4), avec cinq captures réelles de la page (`captures_gestes.mjs`) et les captures de l'Explorateur reprises. Un éditeur (activité 3b). Le passage blocs ↔ Python reste proposé dans Vittascience (facultatif, mode mixte). Six contrôles ajoutés (ROUGE, verrou ouvert par une exécution). Le contrôle de la note lit `.editeur-py-note` et « geste 3 » ; l'encart a 8 captures (11 avant).
> Suite du lot : `node tests_5e_C7.mjs .` → **54 / 54** (48 avant ; les 48 passent) ; banc n°311 : **34 / 34**, comme avant. Banc du composant : `node _ressources-communes/editeur-python/banc_editeur_python.mjs` → **54 / 54**. Non testé : un vrai téléphone, Safari, Firefox, une impression réelle, la fenêtre « Ouvrir » de Windows.

> **Mise à jour du 31/10/2026 — règle d'or n°317.** La grille de validation de l'activité 2 se complète dans le
> tableau : menus nommés (« Ligne 1, poser le sac — résultat attendu »), décision globale sur sa dernière ligne (elle
> était sous le tableau), un retour écrit sous chaque case fausse ou vide après « Vérifier », et une correction
> ligne par ligne qui réfute chaque piège. La suite compte **46 / 46** (42 avant) : les 6 menus dans leurs cases et
> nommés ; « ○ Sans réponse » à vide ; les 7 options fausses, chacune son retour ; la grille juste validée 6/6, sans
> retour restant.

## 1. Tests automatisés exécutés — 37/37 réussis

### Les dispositifs installés à l'harmonisation

| Règle | Vérification exécutée | Résultat |
|---|---|---|
| n°23 | cadre « 3 séances de 55 min » reconnaissable, durées à la convention `~n min` | ✅ |
| n°26 | billet d'entrée, **hors progression** — la progression reste à 0 | ✅ |
| n°29 | le mode essentiel masque la carte de référentiel **et toutes les corrections** ; un second clic rétablit | ✅ |
| n°30 | le tableau de bord liste les 6 activités, aucune cochée au départ | ✅ |
| n°31 | 2 versions étayées sur les rédactions qui comptent | ✅ |
| n°34 | aucun champ sans étiquette | ✅ |
| n°42 | les formulations de la carte sont celles du programme, au mot près | ✅ |
| n°122 · n°136 | choisir 🅲 masque **1 bloc 🅱 sur 1**, sans retirer aucun des 6 vérificateurs | ✅ |
| n°135 | aucun tableau visible sans séparation lisible | ✅ |

### Le parcours élève

| Test | Résultat |
|---|---|
| Chargement `file://` sans erreur JS | ✅ |
| Act. 3 : l'algorigramme validé 5/5 dans le bon ordre — et **refusé (4/5) sur un ordre faux** | ✅ |
| Tableau de bord complet, progression à 0 au départ | ✅ |
| **Sauvegarde / restauration** après rechargement | ✅ |
| La page ne sort pas sur le réseau (hors connexion complet) | ✅ |
| Mobile 390 px : débord horizontal = **0**, zéro erreur JS | ✅ |
| Zéro lien local cassé | ✅ |

### QCM

| Test | Résultat |
|---|---|
| 30 questions, 4 propositions `o` chacune (bonne réponse `r` de 0 à 3), une explication `expl` sur chacune | ✅ |
| Bonnes réponses réparties **8/7/7/8** sur les quatre positions | ✅ |
| État déclaré : chaque mauvaise réponse a sa réfutation (`d` : 4 entrées, vide sur la bonne) — 30 sur 30 | ✅ |

## 2. Contrôles statiques

- **Règles d'or mécanisées** : **0 manquement** (quatre avant l'harmonisation).
- **Aucun envoi réseau** : la page fonctionne entièrement hors connexion.

## 3. Ce que la campagne a trouvé

**Les 24 bonnes réponses du QCM étaient toutes en position B.** Un élève qui clique la
deuxième proposition à chaque question obtenait 24/24 sans rien savoir. Ce défaut n'existe
qu'au niveau de la **collection** : chaque question, prise seule, est irréprochable.
Aucune relecture question par question ne peut le voir — il faut compter. C'est la
règle d'or n°137, et la correction est faite par rotation des propositions (l'ordre
relatif des distracteurs est conservé), vers une suite de positions écrite en clair
dans `4e_C7.1/repartir_qcm.mjs` : reproductible, relisible, vérifiée après coup.

**Et une carte de référentiel en double.** Le lot en possédait déjà une, mieux écrite que
celle que j'allais poser : elle porte l'histoire de la correction des codes (« cette séquence
annonçait auparavant C7 · C8 · C9, c'est-à-dire douze compétences pour en servir trois »).
J'ai retiré la mienne et gardé la sienne — en déplaçant ses codes de `<th>` vers `<td>` pour
que le contrôle n°42 puisse les lire, et en la remontant avant l'en-tête pédagogique.

> **Pourquoi la remonter ?** Le contrôle n°42 cherche `referentiel-card`, puis le **premier
> `</table>` qui suit**. Comme le mot apparaît d'abord dans la feuille de style, c'est le
> premier tableau de la page qui était lu — pas la carte. Le raccourci est signalé à Pascal ;
> en attendant, la carte est placée avant tout autre tableau, ce qui est de toute façon sa
> place logique.

## 4. Ce qui reste à faire (déclaré, pas caché)

- **Le QCM est au standard actuel** : 30 questions, format `{q, o, r, expl, d}`, une
  réfutation par mauvaise réponse. Le banc le lit dans ce format, sans repli sur l'ancien
  (`opts`, `ok`, `exp`) : la mise à niveau n'est plus à faire (5 octobre 2026).
- **Le verrou expérientiel de l'activité 0 n'existe pas dans ce lot** : la suite le dit
  explicitement (« contrôle NON applicable, donc NON exécuté ») plutôt que de compter
  un succès qu'elle n'a pas obtenu.
- Relecture orthotypographique humaine ; rendu à l'impression ; appareils réels.

## 5. Échecs

Aucun test en échec à la remise (37/37).

## 6. Rejouée le 05/10/2026 (encart des gestes sans compte, mode mixte conservé, version 🅰 retirée)

La suite a été **rejouée après le lot du 05/10/2026** : **42 tests, 39 réussis** — les 5 contrôles ajoutés, préfixés « gestes », passent : les liens-boutons gardent l'éditeur
en `?mode=mixed` ; plus de version 🅰 (ni bouton, ni carte, ni « Avec le matériel ») ; l'activité 3 limite le volet Python et demande de nommer puis télécharger le projet (geste 4) ; les
11 captures de l'encart se chargent avec un texte alternatif ; un ancien choix « a » mémorisé retombe sur « tous ». **Les 3 échecs restants sont ceux du QCM**
(« chaque question a 4 propositions », « chaque question porte une explication », « état déclaré ») : la suite attend encore l'ancien format du QCM ; ils étaient déjà là sur `main`
(34 / 37), ne viennent pas de ce lot, et sont traités dans un lot « bancs » dédié. Ce que la fiche de remise annonçait (« 37 / 37 ») n'était donc plus exact avant ce lot.

Le contenu de Vittascience (blocs, Python, réouverture du fichier) a été mesuré à la main avec les programmes exacts de l'activité 3b et n'est pas rejoué ici : service externe.

## 7. Reprise du 04/11/2026 — la séquence passe à onglets (vague n°311, sur le modèle du pilote 4e_C8.1)

La page était d'un seul tenant. Elle a maintenant trois séances à onglets (squelette n°306) et le volet « 📖 Rappel » dès la
séance 2 (n°311) : séance 1 = ouverture + activités 0 et 1 ; séance 2 = activité 2, les gestes de Vittascience, activité 3 ;
séance 3 = réinvestissement, synthèse, Bonus, bilan, TP « Le dé », atelier de planification, QCM. Le billet d'entrée rejoint
sa place du squelette (après l'idée de départ). Le simulateur de place sert aux séances 1 et 2 : un seul nœud, rangé dans la
séance ouverte, sous son en-tête. La clôture est complétée : un corrigé replié par défi du Bonus, le retour à l'idée de départ,
« Comment j'ai travaillé » et « Je me positionne » sur 5e_C7.1, C8.3 et C9.3 aux quatre niveaux du livret. La page ne portait
ni la chaîne `rappel-ouverture` ni d'exercice incrusté des ateliers.

- `node tests_regle_311_5e_C7.1.mjs` (relais du thème 3 → banc commun) : **34 / 34**.
- `node tests_5e_C7.mjs .` : **47 / 47** (46 avant) — les durées se lisent dans toute la page, pas seulement à l'écran ;
  l'activité 3 et la grille s'ouvrent par l'onglet de la séance 2 ; un test ajouté (trois séances, le volet, le simulateur
  dans la séance ouverte).
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- Verts : `controle_impression.mjs`, `controle_verrous.mjs`, `controle_hors_ligne.mjs`, `controle_contraste_liens.mjs`,
  `controle_impression_papier.py`, `controle_regles_visibles.py`, `controle_liens.py`, `controle_hierarchie.py`,
  `controle_unites.py`, `controle_sigles.py`, `controle_navigation_seances.py`, `controle_mode_essentiel.py`,
  `controle_competences.py`. Fiche papier (`banc_papier.py`) : une fiche par séance, sans champ d'écran ni texte pâle.
- `verif_regles_audit.py` : les mêmes ✘ qu'avant la reprise (vérifié sur `main`), hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Reprise du 04/11/2026 — « 🗺 Où j'en suis » se replie à partir de la séance 2

La liste des activités poussait les onglets hors du premier écran dès la séance 2. Le bloc est maintenant un `<details>` :
ouvert à la séance 1 (rien ne change), replié dès la séance 2 derrière une ligne de 44 px qui garde le compte
(« 🗺 Où j'en suis — 2 / 6 activités validées », mis à jour avec la liste). Un clic ou le clavier le rouvre ; il reste ouvert
pendant la séance et se replie au changement de séance. Sans JavaScript, il est ouvert. La barre de progression ne change pas.
À la séance 2, en haut de page : onglets à 513 px et titre de la séance à 604 px à 1280 px (écran de 900 px) ; à 390 px,
les onglets commencent à 866 px pour un écran de 844 px (avant : 1377 px).

- `node tests_regle_311_5e_C7.1.mjs` : **34 / 34** ; `node tests_5e_C7.mjs .` : **48 / 48** (47 / 47 avant, un test ajouté : ouvert à la séance 1, replié
  à la séance 2, même compte que la progression).
- `controle_squelette` : 0 défaut, aucun « à rédiger ». Verts : `controle_impression`, `controle_verrous`, `controle_impression_papier`, fiche papier
  (`banc_papier.py`), `controle_hors_ligne`, `controle_contraste_liens`, `controle_unites`, `controle_hierarchie`, `controle_sigles`.

## Révision du 15/11/2026 (ligne 48 du suivi) — boutons radio, algorigramme mélangé, aération, mode mission

17 listes déroulantes deviennent des boutons radio (n°300) ; dans la grille de validation, chaque case se lit par sa
ligne. L'algorigramme ne se lit plus dans l'ordre de la réponse : ses blocs sont mélangés, chacun avec son groupe de
rangs nommé. Chaque énoncé est dans sa légende, aucun groupe dans un paragraphe. Les consignes de la grille et de
l'éditeur passent en lignes, la note Vittascience se replie sous l'éditeur. Aération : 17 écarts → 0. Le mode mission
reçoit 31 pourquoi (`mission_5e_C7.1.json`).

- `node tests_5e_C7.mjs .` : **55 / 55** (le test de la note de l'éditeur lit maintenant tout l'éditeur : la note
  Vittascience y est repliée).
- `node tests_regle_311_5e_C7.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0.
- `mesurer_charge.mjs` : 268 · 1 239 · 658 mots (séance 2 : 109 mots de légendes pour le lecteur d'écran, 1 130 vus).

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 27/11/2026 — Sept questions sur document, et un billet de sortie (n°345, n°330)

- QCM : q2 (le relevé de M. Alvarez) et q7 (le planning de l'équipe ; elle fait maintenant calculer le décalage) sur
  deux documents dessinés pour le téléphone, lus dans la séquence par `documents_qcm.py` ; la chaîne et l'algorigramme
  servent aussi aux q18 et q24. La q28 disait « sur le cahier » : « sur une feuille de brouillon ».
- Billet de sortie avant le Bonus de la séance 3 : le range-vélos du collège.

Exécuté : `node tests_5e_C7.mjs .` **65 / 65** (quatre tests neufs : six questions sur document au moins, présentes et
décrites ; `documents_qcm.py --verifier` ; la forme et la place du billet ; sa réponse relue après rechargement) ·
`tests_regle_311_5e_C7.1.mjs` **34 / 34** · `controle_question_seule.py --strict` 0 refus, D1 0, P1 0 ·
`balayer_questions_qcm.mjs --apres` 0 écart · `controle_schemas.mjs` 0 ✘ · contrôles des QCM, `verif_regles_audit.py`,
`audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py` : verts.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C7.mjs →  ═══ 65 / 65 tests réussis · captures dans /tmp/captures_5eC7 ═══
- tests_regle_311_5e_C7.1.mjs →  ══ 5e_C7.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## Audit du thème 3 (10/12/2026) — l'activité 1a fait suivre un planning (choix 4a de Pascal)

Constat de l'audit : l'activité 1a faisait remplir quatre cases dont le texte grisé donnait la réponse, sans correction,
sur un planning de quatre tâches en minutes qui n'était pas celui de l'atelier.
Désormais **1a — Suivre le planning du projet** : le planning A–G de l'indicateur (celui de l'atelier, lu dans
`atelier-planification/_corrige_calcule.json` par `documents_qcm.py`, qui refuse une séquence dont le tableau a divergé),
trois questions à boutons radio (tâches du jour, retard qui décale, tâche qui a de la marge), correction complète.
Le même planning est dans la synthèse (partie 2) et dans la question 7 du QCM (document redessiné). La carte de l'atelier
et le panneau disent le même moment : après la séance 1.

Exécuté : `node tests_5e_C7.mjs .` 92 / 92 ; `node tests_regle_311_5e_C7.1.mjs` 34 / 34 ; `python3 documents_qcm.py
--verifier` ; `_outils/qcm_aides/poser.py --verifier` ; `controle_propositions_indices.py` et `controle_longueurs.py` sur
le dossier (rien à signaler) ; l'activité jouée dans le navigateur à 390 px (une réponse fausse : 3/4 ; juste : validée).

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 7 notion(s) — algorigramme, boucle, capteur, critère, indicateur d'occupation, règle SI ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 4 verbe(s) de consigne ; 4 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 18 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).
- **Déjà rouge avant la passe, même résultat : epingle, trois-lignes.** Ces contrôles ont été rejoués sur la page d'avant la passe : même résultat, la passe n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **94 gras dans le fil du texte.** 85 gardés, dont 26 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **7 retirés** (le mot reste, la balise part) : « Mise en situation fictive : dans le… », « un petit voyant au-dessus de chaque case », « Elles ne comptent pas dans ta progression… », « dessin qui montre l'ordre des étapes d'un… », « de loin », « dessiner dans un logiciel de conception », « ce que tu dois voir ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« règle SI ») ; 1 vigilance (« deux sorties »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.
- **Déjà rouge avant la passe, même résultat : epingle, trois-lignes.** Ces contrôles ont été rejoués sur la page d'avant : même résultat, le tri n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 (soir) — Le planning suit ses questions

- Trois questions de « 1a — Suivre le planning du projet » étaient à plus d'un écran du planning (1 288 à 1 871 px au téléphone,
  pour 605 visibles) : l'épinglé « 📌 Revoir le document » est posé (n°375). `controle_contexte_fenetre.mjs` : 0 candidate.
- `tests_5e_C7.mjs` 92 / 92, n°311 34 / 34.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 5 lignes) ; décrire (s1, 2 lignes) ; relever (s1, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 27/12/2026 : illustration réaliste du hall de Brooklyn

Pascal valide la proposition avant/après. Modification limitée au visuel de la situation déclenchante, avec nouveau fichier PNG, texte alternatif et légende réalistes. L'original Canva reste dans le dossier, aucune capture réelle de Vittascience ni aucun média existant n'est remplacé ailleurs. Les questions, réponses, barèmes, moteurs et voix sont intacts.

- Source HTML avant/après vérifiée : la substitution inverse du fragment de figure restitue la page exacte, 23 scripts inline identiques, unique src modifié sur 271 attributs src/href/poster/id.
- PNG inspecté et décodé 1536 × 1024, SHA256 `c9d3418d2082ba47022c824b55a2967455dab557982f5a333c79204aaa9b1edb`, provenance indiquée. Personnages et lieu fictifs, pas de voyants ou capteurs révélant la solution.
- Le chemin est local et référencé directement via src, pris en compte par le mécanisme de sauvegarde hors ligne ; aucune modification d'un moteur commun.
- Non exécuté avant publication : recette navigateur intégrale à 390 px, réseau coupé, bancs Playwright historiques (binaire local indisponible). Vérification Pages après fusion.
