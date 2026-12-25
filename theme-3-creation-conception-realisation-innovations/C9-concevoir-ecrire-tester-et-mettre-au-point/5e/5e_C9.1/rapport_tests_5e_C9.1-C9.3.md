# Rapport de tests — Atelier « La boîte étiquetée » (5e_C9.1 → C9.3)

Date : 2026-08-26 (**harmonisation du lot** ; campagne initiale : 2026-07-30) ·
Agent : Fable · Environnement : Chromium headless (Playwright 1.55),
viewport 1280×900 + émulation téléphone 390×844 · Suite : `tests_5e_C9.1-C9.3.mjs`
(**committée dans ce dossier**, rejouable : `node tests_5e_C9.1-C9.3.mjs .`).

> **Mise à jour du 05/11/2026 — l'éditeur Python intégré.** L'onglet Vittascience est remplacé par l'**éditeur Python intégré** (`_ressources-communes/editeur-python/`, moteur Skulpt chargé au premier ▶ Exécuter, hors ligne) ; Vittascience reste un lien facultatif sous chaque éditeur. L'encart des gestes devient « les quatre gestes de l'éditeur Python » (écrire et exécuter, nommer, sortir, retrouver — « Documents › ta classe » écrit aux gestes 3 et 4), avec cinq captures réelles de la page (`captures_gestes.mjs`) et les captures de l'Explorateur reprises. Trois éditeurs (activité 3, activité 5 partie ③, Bonus). **Le programme de la barrière (`progBarr`, même identifiant) devient l'éditeur, et la vérification le juge en l'EXÉCUTANT** trois fois (places = 10, 32, 0 → OUVERTE, OUVERTE, FERMÉE) ; l'ancienne lecture des mots ne sert plus que si le moteur manque. Dix contrôles ajoutés, dont : un programme aux bons mots mais aux messages inversés est refusé (l'ancienne lecture l'acceptait). Le n°31 compte les zones de rédaction hors zones de code.
> Suite du lot : `node tests_5e_C9.1-C9.3.mjs .` → **65 / 65** (55 avant ; les 55 passent, trois après une attente de l'exécution) ; banc n°311 : **34 / 34**, comme avant. Banc du composant : `node _ressources-communes/editeur-python/banc_editeur_python.mjs` → **54 / 54**. Non testé : un vrai téléphone, Safari, Firefox, une impression réelle, la fenêtre « Ouvrir » de Windows.

> **Mise à jour du 31/10/2026 — règle d'or n°311 : à partir de la séance 2, l'élève voit sa séance, pas le décor.**
> À partir de la séance 2 : titre, mission, barre d'outils, sélecteur de parcours, puis le volet replié « 📖 Rappel : la situation
> et ton hypothèse » (étiquettes, identité, note du mode essentiel, billet d'entrée, situation, problématique et hypothèse, « Où tu en
> es dans le cycle », façons de vivre l'atelier). Restent dehors, outils de chaque séance : la progression et « 🗺 Où j'en suis ».
> Banc `tests_regle_311_5e_C9.1.mjs` (relais du thème 3, puis banc commun du thème 1) : **9 / 9 + 34 / 34**.
> Suite du lot rejouée après le volet : `node tests_5e_C9.1-C9.3.mjs .` → **54 / 54**, comme avant.

> Comme pour le lot 3e_C9.1, la campagne du 30 juillet avait bien eu lieu (27/27) mais
> **aucune suite n'était committée** : rien n'était rejouable, et le lot pouvait dériver
> sans que personne ne le voie. Ce fichier ferme ce trou. Chaque dispositif est vérifié
> par la **mesure de son effet** — un nombre —, jamais par la présence de ses commandes
> (règle d'or n°136).

## 1. Tests automatisés exécutés — 44/44 réussis

### Les dispositifs installés à l'harmonisation

| Règle | Vérification exécutée | Résultat |
|---|---|---|
| n°23 | 5 durées d'activité à la convention `⏱ ~n min`, total 130 min pour 165 disponibles | ✅ |
| n°26 | le billet d'entrée rend un feedback, **se déclare hors progression**, la progression reste à 0 | ✅ |
| n°29 | le mode essentiel masque la carte de référentiel **et les 5 corrections** ; un second clic rétablit | ✅ |
| n°30 | le tableau de bord liste les 5 activités, aucune cochée au départ | ✅ |
| n°31 | une version étayée pour chacune des 2 zones de rédaction | ✅ |
| n°34 | aucun champ sans étiquette, et **24 listes déroulantes sur 24** portent un `for=` explicite | ✅ |
| n°42 | les **3 formulations** de la carte sont celles du programme 2024, au mot près | ✅ |
| n°101 | 2 boutons « séance suivante », et le clic bascule vraiment de panneau | ✅ |
| n°122 · n°136 | choisir 🅲 masque **1 bloc 🅱 sur 1**, sans retirer aucun des 5 vérificateurs | ✅ |
| n°135 | aucun tableau visible sans séparation lisible (2 tableaux mesurés au rendu) | ✅ |

### Le cœur pédagogique : un programme qui tourne, et qui ment

C'est la démonstration dont dépend tout l'atelier, et elle est exécutée telle qu'un élève
la vivra.

| Test | Résultat |
|---|---|
| Act. 4 — **T1 et T2 passent** : le programme fourni a l'air correct | ✅ 24 ✔ |
| Act. 4 — **T3 échoue** et démasque le bug des descendus | ✅ 19 ✘ (attendu 23) |
| Act. 4 — les 3 essais délivrent le badge de test | ✅ |
| Act. 5 — le **cas frontière** (0 place pile) ferme bien la barrière | ✅ FERMÉE ✔ |
| Act. 5 — les 3 essais de barrière délivrent le badge de réglage | ✅ |

> Deux essais sur trois passent. C'est exactement ce qui rend l'activité honnête : un
> programme qui échouerait partout n'apprendrait rien. Ici, il faut **choisir le bon
> essai** — celui où quelqu'un descend — pour que le défaut apparaisse.

### Le parcours élève

| Test | Résultat |
|---|---|
| Chargement `file://` sans erreur JS | ✅ |
| Act. 1 : les 4 étapes du simulateur de mémoire délivrent le badge 🔓 | ✅ |
| Act. 1 : validée 3/3 avec le vérificateur exact | ✅ |
| Act. 5 : **refusée** tant que les 3 tests de barrière ne sont pas exécutés | ✅ |
| Progression 1/5 · la tâche 1 cochée au tableau de bord | ✅ |
| **Sauvegarde / restauration** après rechargement (progression + réponses) | ✅ |
| Aucune sortie réseau hors iframe Vittascience | ✅ |
| Mobile 390 px : débord horizontal = **0**, zéro erreur JS | ✅ |
| Zéro lien local cassé (4 HTML parcourus) | ✅ |

### QCM

| Test | Résultat |
|---|---|
| 30 questions chargées | ✅ |
| Bonne réponse **sans** réfutation, 3 réfutations non vides, sur **chacune** des 30 | ✅ |
| Répartition des bonnes réponses A/B/C/D = **8/7/7/8** | ✅ |
| Chargement sans erreur JS | ✅ |

## 2. Contrôles statiques

- **Règles d'or mécanisées** (`python3 _outils/verif_regles_audit.py …/5e/`) : **0 manquement**.
  Avant l'harmonisation : quatre — n°29, n°30, n°31, n°34, plus une durée non reconnue (n°23).
- **Aucun envoi réseau** : sauvegarde localStorage seule
  (`seq_5e_C9.1-C9.3_boite_etiquetee`). Seuls les `iframe` Vittascience sortent, et leur
  absence est prévue et annoncée dans la page.

## 3. Ce que la campagne a trouvé

**Un README qui renvoyait ailleurs.** `5e_C9.1/README.md` annonçait encore
« **COUVERT** — mutualisé dans le mini-projet Thème 3 », état antérieur à la création de
l'atelier. Un collègue arrivant dans le dossier était renvoyé vers une autre ressource
alors que celle qu'il cherchait était sous ses yeux, complète. Réécrit.

**Deux erreurs commises pendant l'harmonisation, et corrigées :**

1. La feuille de style des nouveaux dispositifs a d'abord été insérée **hors de toute
   balise `<style>`**. Résultat : le bouton « mode essentiel » basculait bien, la classe
   `parcours-c` s'appliquait bien au `body` — et rien ne se masquait. Encore un mécanisme
   complet branché sur rien ; encore trouvé par un test qui **compte** les blocs masqués
   plutôt que de constater la présence du bouton.
2. L'ajout automatique des `for=` sur les étiquettes a d'abord mangé le `>` fermant de la
   balise `<label>`, avalant les listes déroulantes dans leur propre étiquette. La page
   se chargeait sans erreur ; c'est Playwright qui a refusé de sélectionner une option
   « dans un élément qui n'est pas un `<select>` ». Le remplacement a été réécrit pour
   préserver la balise, et l'avertissement est inscrit en commentaire dans le script.

## 4. Contrôles restant manuels (non exécutés — à faire par un humain)

- le contenu **interne** des iframes Vittascience (service externe) : seuls l'embarquement
  et le suivi d'ouverture sont testés, pas l'exécution Python côté Vittascience ;
- **accès réseau du collège** : vérifier que `fr.vittascience.com` n'est pas filtré ;
- la version 🅰 (carte réelle, LED) n'existe plus depuis le 04/10/2026 : rien à contrôler de ce côté ;
- test sur appareils réels — seul le viewport a été émulé ;
- relecture orthotypographique humaine ; rendu à l'impression.

## 5. Échecs

Aucun test en échec à la remise (44/44). Les trois échecs rencontrés en cours de campagne —
la feuille de style hors balise, les étiquettes mal réécrites, et un critère de test qui
comptait à tort la mention d'en-tête « 3 séances de 55 min » comme une durée d'activité —
ont été corrigés : les deux premiers dans la séquence, le troisième dans la suite elle-même.

## 6. Rejouée le 04/10/2026 (lot des gestes en mode code)

La suite a été **rejouée après le lot du 04/10/2026** et complétée de quatre contrôles, préfixés « gestes » : les trois
liens-boutons en `?mode=code` ; plus de version 🅰 (ni bouton, ni phrase sur la carte réelle ou la LED, ni « blocs à gauche ») ;
un ancien choix « a » mémorisé retombe sur « tous » ; les onze captures de l'encart se chargent, avec un texte alternatif.
**Résultat : 47 / 48.** Le contenu de Vittascience (le collage, l'exécution) a été mesuré à la main avec le texte exact et n'est
pas rejoué ici.

**L'échec est antérieur à ce lot.** Le contrôle n°31 (« une version étayée pour chaque zone de rédaction ») donne
« 2 étayages pour 3 zones » ; **il donne le même résultat sur `main` avant ce lot** (43 / 44 : la suite comptait alors 44 contrôles).
Les trois zones de rédaction sont l'hypothèse (`hyp1`), la réponse au Bonus (`bonusRep`) et le bilan (`bilanTxt`) ; les deux
versions étayées couvraient l'hypothèse et le bilan, **pas** la réponse au Bonus. Le rapport ci-dessus, daté du 26/08/2026, parlait de
deux zones.

**Corrigé le 05/10/2026** (sur décision de Pascal) : une version étayée courte (trois débuts de phrase) est ajoutée à la zone
« Ma réponse au Bonus ». Le contrôle n°31 donne désormais « 3 étayages pour 3 zones » : **48 / 48** à la rejouée du 05/10/2026.

## 7. Rejouée le 19/10/2026 (relecture pour le distanciel)

**Ce que la relecture a trouvé.** Dans les menus des activités, la bonne réponse était en tête 12 fois sur 19 et la plus longue
15 fois sur 19 ; l'option « large : 24 » (scorie) remplaçait « 24 » ; au geste 4, « entre dans le dossier, puis Ctrl + V » venait
**après** « Comment savoir que c'est fait » ; et 5e_C9.3 (*réaliser* un programme commandant un OST) n'avait plus de production
depuis le retrait de la version 🅰 : l'élève cliquait trois tests, il n'écrivait aucun programme.

**Ce qui change dans la suite.** Le choix de `a1q2` suit sa nouvelle formulation ; trois contrôles mesurent les menus à partir des
vérificateurs `sv("id","réponse")` de la page (19 menus : en tête 2 / 19, aucune réponse détachée de plus de 8 caractères) ; trois
contrôles portent sur la partie ③ de l'activité 5 : sans programme, **5/6** et pas de validation ; avec `if places > 0` / `else`,
**6/6** et validée ; avec `places >= 0` (frontière fausse), refusée. **Résultat : 54 / 54** (48 avant).

Non rejoué ici : l'exécution dans Vittascience (service externe) ; le lexique régénéré (35 mots par séance), vérifié par
`generer_lexique.py` et son banc (28 / 28).

## Reprise du 04/11/2026 — « 🗺 Où j'en suis » se replie à partir de la séance 2

La liste des activités poussait les onglets hors du premier écran dès la séance 2. Le bloc est maintenant un `<details>` :
ouvert à la séance 1 (rien ne change), replié dès la séance 2 derrière une ligne de 44 px qui garde le compte
(« 🗺 Où j'en suis — 2 / 5 activités validées », mis à jour avec la liste). Un clic ou le clavier le rouvre ; il reste ouvert
pendant la séance et se replie au changement de séance. Sans JavaScript, il est ouvert. La barre de progression ne change pas.
À la séance 2, en haut de page : onglets à 541 px et titre de la séance à 653 px à 1280 px (écran de 900 px) ; à 390 px,
les onglets commencent à 837 px pour un écran de 844 px (avant : 1314 px).

- `node tests_regle_311_5e_C9.1.mjs` : **34 / 34** ; `node tests_5e_C9.1-C9.3.mjs .` : **55 / 55** (54 / 54 avant, un test ajouté : ouvert à la séance 1, replié
  à la séance 2, même compte que la progression).
- `controle_squelette` : 0 défaut ; le signalement d'ordre de l'ouverture et les trois « à rédiger » de la clôture sont ceux de `main`, hors de ce changement. Verts : `controle_impression`, `controle_verrous`, `controle_impression_papier`, fiche papier
  (`banc_papier.py`), `controle_hors_ligne`, `controle_contraste_liens`, `controle_unites`, `controle_hierarchie`, `controle_sigles`.

## Révision du 15/11/2026 (ligne 54 du suivi) — boutons radio, replis, mode mission

24 listes en boutons radio (`migrer_gabarit_306.py --n300`) ; 22 groupes mélangés, 5 propositions fausses allongées.
Repliés : le pas à pas de l'Explorateur de Windows, les notes Vittascience (échauffement et éditeurs), le Bonus. Le mode
mission reçoit 55 pourquoi (`mission_5e_C9.1.json`). Aération 5 → 0.

- `node tests_5e_C9.1-C9.3.mjs .` : **66 / 66** (shim `_groupesRadio(page)` sur les trois pages ouvertes ; la lecture
  des propositions et de la valeur restaurée passe par le groupe ; le Bonus replié est ouvert avant d'éprouver son éditeur).
- `node tests_regle_311_5e_C9.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `controle_ordre_propositions.py`, `controle_unites.py`, `controle_mode_mission.py` : verts. `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — cinq questions sur document de plus, et un billet de sortie (n°345, n°330)

- `node tests_5e_C9.1-C9.3.mjs .` : **75 / 75** (neuf tests neufs : le billet existe à la séance 3 ; deux zones
  gardées et deux versions étayées ; deux critères, des contre-exemples, aucun bouton ; juste avant le Bonus ; la
  réponse survit au rechargement ; au QCM, au moins six questions sur document, chaque `doc_` présent, décrit, et
  `documents_qcm.py --verifier` à jour de la séquence).
- `node tests_regle_311_5e_C9.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). La q11 renvoyait à
  « l'atelier » : réécrite. `controle_annee_precedente.py` : 0.
- `audit_aeration.py --strict` : 0 (une ligne de la correction du Bonus cousait deux idées par « ; » : coupée).
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 8 illustrées, 0 écart.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides) : verts ;
  `controle_schemas.mjs` : 0 ✘ ; `verif_regles_audit.py`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C9.1-C9.3.mjs →  ═══ 75 / 75 tests réussis · captures dans /tmp/captures_5eC91 ═══
- tests_regle_311_5e_C9.1.mjs →  ══ 5e_C9.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## Vague 3 de l'audit du 10/12/2026 (11/12/2026)

- « Je me positionne » reprend les quatre niveaux du livret scolaire, comme les autres lots de 5e : chaque pastille porte son
  mot (🔴 insuffisante · 🟡 fragile · 🟢 satisfaisante · ⭐ très bonne), le groupe est nommé, le choix est annoncé
  (`aria-pressed`) ; la valeur gardée reste la pastille (`data-v`), ce qui rend aussi leur case cochée aux lignes imprimées.
- Le sous-titre dit « presque centenaire » (1927) ; le QCM est annoncé avec ses 8 questions illustrées ; le tableau du
  programme rattache 5e_C9.3 à l'activité 5 ② et ③.
- `node tests_5e_C9.1-C9.3.mjs .` : **77 / 77** (deux tests neufs : les quatre niveaux à 390 px, et le niveau choisi qui
  survit au rechargement) ; `tests_regle_311_5e_C9.1.mjs` : 34 / 34.

## La barrière simulée (11/12/2026, audit du 10/12, constat A29)

5e_C9.3 demande de « modifier un programme commandant un OST » : jusqu'ici, la barrière du Cyclone n'était pas branchée,
`print("OUVERTE")` en tenait lieu. Sous l'éditeur de l'activité 5 ③, une barrière dessinée attend trois boutons
(`places = 10`, `32`, `0`) : la page **exécute** le programme de l'élève avec ce nombre (le même `avecPlaces` que la
vérification) et la barrière fait ce qu'il **affiche** — levée pour OUVERTE, baissée pour FERMÉE, immobile et dite
« pas d'ordre » sans condition, sur une erreur ou une boucle sans fin, « deux ordres » s'il affiche les deux. Elle ne
dit pas si c'est juste : la phrase finit par « Est-ce ce que demande la règle ? » (n°333). Un code modifié remet la
barrière au repos (n°373) ; une panne du moteur est dite comme telle, jamais comme une erreur de l'élève (n°374).
Le corrigé renvoie à la barrière (le `>= 0` la laisse levée à zéro place).

- `node tests_5e_C9.1-C9.3.mjs .` : **82 / 82** (cinq tests neufs : programme juste levé à 10 et baissé à 0 ;
  `>= 0` levé à 0 ; sans condition, aucun ordre ; code modifié → essai qui ne vaut plus ; 390 px sans erreur ni
  débordement) ; `tests_regle_311_5e_C9.1.mjs` : 34 / 34.
- Captures regardées à 390 et 1 280 px, barrière levée et baissée.
- Non vérifié : l'impression de la page avec la barrière (les trois boutons sont masqués à l'impression).

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 11 notion(s) — attendu, frontière, guillemets, instruction, prédire, table de suivi, tester, variable, éditeur, étiquette ; 1 vigilance(s) ; 0 lien(s) logique(s) ; 11 verbe(s) de consigne ; 6 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 5 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **78 gras dans le fil du texte.** 73 gardés, dont 18 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **5 retirés** (le mot reste, la balise part) : « Elles ne comptent pas dans ta progression… », « Coney Island, au bout de la ligne… », « « Le programme est court, il est… », « la variable, une simple boîte étiquetée », « de la page ».
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 11 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
