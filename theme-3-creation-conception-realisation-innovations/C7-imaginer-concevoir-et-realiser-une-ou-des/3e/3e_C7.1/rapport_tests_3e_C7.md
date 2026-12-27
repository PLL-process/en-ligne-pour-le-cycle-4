# Rapport de tests — 3e_C7.1 « Capteur de confort — New York » (3e_C7.1 · 3e_C8.1)

> **Mise à jour du 25/11/2026 — la décision de l'activité 3b et le Bonus jugés en les exécutant (règle d'or n°333, `_outils/banc_eleve/`).** Avant : une exécution qui affichait n'importe quoi ouvrait le verrou (`print("x")` validait l'activité). Après chaque ▶, la page rejoue la décision sur sept températures (seuil 28 : 27, 28, 29, 32 °C ; seuil 26 : 25, 26, 27 °C) et le Bonus sur six (20 à 30 °C, 26 et 28 pile) ; le premier écart s'écrit sous l'éditeur ; un programme changé après l'essai retire la validation. L'énoncé du Bonus dit « plus grand que 26 / 28 », comme son corrigé. Le lien Vittascience ne prouve plus rien.
> Suite du lot : `node tests_3e_C7.mjs .` → **93 / 93** (82 avant ; le test « une exécution qui affiche quelque chose ouvre le verrou » est remplacé par six programmes justes ou faux, deux pour le Bonus, et l'activité de bout en bout) ; banc n°311 : **34 / 34**. Non testé : un vrai téléphone, Safari, Firefox.

> **Mise à jour du 15/11/2026 — une séance 4.** L'activité 7, la synthèse et la clôture passent en séance 4 ; les deux cartes de la suite du projet remontent avant le Bonus (n°301).
> Suite du lot : `node tests_3e_C7.mjs .` → **82 / 82** (80 avant : l'ordre des cartes, le bouton vers la séance 4) ; banc n°311 : **34 / 34** (`#activite-7` ouvre la séance 4). Mode mission (`banc_generique.mjs`) : 36 écrans, aucun refus.

> **Mise à jour du 05/11/2026 — l'éditeur Python intégré.** L'onglet Vittascience est remplacé par l'**éditeur Python intégré** (`_ressources-communes/editeur-python/`, moteur Skulpt chargé au premier ▶ Exécuter, hors ligne) ; Vittascience reste un lien facultatif sous chaque éditeur. L'encart des gestes devient « les quatre gestes de l'éditeur Python » (écrire et exécuter, nommer, sortir, retrouver — « Documents › ta classe » écrit aux gestes 3 et 4), avec cinq captures réelles de la page (`captures_gestes.mjs`) et les captures de l'Explorateur reprises. Deux éditeurs (activité 3b, Bonus). Le passage blocs ↔ Python reste proposé dans Vittascience (facultatif, mode mixte). Huit contrôles ajoutés (ALERTE, PRÉ-ALERTE pour T = 27, verrou ouvert par une exécution). Le contrôle de la note lit `.editeur-py-note` et « geste 3 » ; l'encart a 9 captures (12 avant).
> Suite du lot : `node tests_3e_C7.mjs .` → **79 / 79** (71 avant ; les 71 passent) ; banc n°311 : **34 / 34**, comme avant. Banc du composant : `node _ressources-communes/editeur-python/banc_editeur_python.mjs` → **54 / 54**. Non testé : un vrai téléphone, Safari, Firefox, une impression réelle, la fenêtre « Ouvrir » de Windows.

Date : 2026-08-26 (**harmonisation du lot**) · Agent : Fable ·
Environnement : Chromium headless (Playwright 1.55), viewport 1280×900 +
émulation téléphone 390×844 · Suite : `tests_3e_C7.mjs` (**committée dans ce dossier**,
rejouable : `node tests_3e_C7.mjs .`).

> Règle d'or n°136 : chaque dispositif est vérifié par la **mesure de son effet** —
> un nombre —, jamais par la présence de ses commandes.

## 1. Tests automatisés exécutés — 37/37 réussis

### Les dispositifs installés à l'harmonisation

| Règle | Vérification exécutée | Résultat |
|---|---|---|
| n°23 | cadre « 2 séances de 55 min » reconnaissable, durées à la convention `~n min` | ✅ |
| n°26 | billet d'entrée, **hors progression** — la progression reste à 0 | ✅ |
| n°29 | le mode essentiel masque la carte de référentiel **et toutes les corrections** ; un second clic rétablit | ✅ |
| n°30 | le tableau de bord liste les 6 activités, aucune cochée au départ | ✅ |
| n°31 | 4 versions étayées sur les rédactions qui comptent | ✅ |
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

**Les 26 bonnes réponses du QCM étaient toutes en position B.** Un élève qui clique la
deuxième proposition à chaque question obtenait 26/26 sans rien savoir. Ce défaut n'existe
qu'au niveau de la **collection** : chaque question, prise seule, est irréprochable.
Aucune relecture question par question ne peut le voir — il faut compter. C'est la
règle d'or n°137, et la correction est faite par rotation des propositions (l'ordre
relatif des distracteurs est conservé), vers une suite de positions écrite en clair
dans `4e_C7.1/repartir_qcm.mjs` : reproductible, relisible, vérifiée après coup.

Le balayage des 40 QCM du dépôt, déclenché par cette découverte, a trouvé le même défaut
dans quatre autres fichiers — deux dans le Thème 3 (corrigés), trois dans le Thème 2
(signalés à Pascal, hors de mon périmètre).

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

La suite a été **rejouée après le lot du 05/10/2026** : **43 tests, 40 réussis** — les 6 contrôles ajoutés, préfixés « gestes », passent : les liens-boutons gardent l'éditeur
en `?mode=mixed` ; plus de version 🅰 (ni bouton, ni carte, ni « Avec le matériel ») ; l'activité 3 limite le volet Python et demande de nommer puis télécharger le projet (geste 4) ; les
12 captures de l'encart se chargent avec un texte alternatif ; un ancien choix « a » mémorisé retombe sur « tous » ; le Bonus de 3e porte la mise en garde « un seul élément par print, pas d'addition de textes ». **Les 3 échecs restants sont ceux du QCM**
(« chaque question a 4 propositions », « chaque question porte une explication », « état déclaré ») : la suite attend encore l'ancien format du QCM ; ils étaient déjà là sur `main`
(34 / 37), ne viennent pas de ce lot, et sont traités dans un lot « bancs » dédié. Ce que la fiche de remise annonçait (« 37 / 37 ») n'était donc plus exact avant ce lot.

Le contenu de Vittascience (blocs, Python, réouverture du fichier) a été mesuré à la main avec les programmes exacts de l'activité 3b et du Bonus (`elif`, `PRÉ-ALERTE`) et n'est pas rejoué ici : service externe.

## 7. Rejouée le 24/10/2026 — une séance 3 ajoutée (exercices des ateliers des représentations)

**Demande du professeur** : aucune des deux séances n'avait le temps d'accueillir un exercice des ateliers (séance 1 :
55 min annoncées pour 55 ; séance 2 : 45). La séquence passe à **3 séances de 55 min** :

| Séance | Contenu | Avant | Après |
|---|---|---|---|
| 1 — Faire, concevoir, valider | activités 0, 1, 2 | 55 | 55 |
| 2 — L'algorigramme, puis le code | gestes Vittascience, activité 3, REFAIRE | 45 | 45 |
| 3 — Représenter les solutions | activité 6 (FAST 3e e6, 13) · activité 7 (croquis 3e e4 + e6, 25) · bilan (7) | — | 45 |

Les trois exercices tiennent (45 min pour 55) : aucun n'a été retiré. La page défile d'un seul tenant (elle n'a jamais eu
d'onglets) : chaque séance s'ouvre par un en-tête `.seance-entete#seance-N` et se ferme par un bouton vers la suivante ;
la clôture (synthèse → Bonus → bilan → QCM) vient après la séance 3. Les exercices sont posés par
`theme-1-objets-systemes-usages-interactions/ateliers-representations/_generation/incrustations_lots/capteur_ny_s3.py`
(`python3 incrustations.py --seq 3e_C7.1/sequence_3e_C7_capteur-confort-ny`).

**Suite : 71 / 71 tests réussis** (`node tests_3e_C7.mjs .`). Ajouts au banc : 3 séances et 8 activités ; le total annoncé par l'en-tête (145 min) égal au total écrit ; minutes par
séance (55 · 45 · 45, chacune ≤ 55) ; ordre REFAIRE → séance 3 → activités 6, 7 → Bonus → Bilan → QCM ; les boutons
« Séance 2 », « Séance 3 » amènent à leur en-tête ; les deux blocs d'atelier posés, chacun annonçant la station d'alerte
cyclonique et la reliant au capteur ; activités 6 et 7 refusées (🔒) tant que leurs exercices ne sont pas réussis, puis
validées ; exercices vérifiés à vide (🔴) puis remplis juste (« Tout est juste ») avec les réponses lues dans leur
définition JSON ; champs des exercices insérés exclus de la sauvegarde de la page ; reprise après rechargement (3 / 8,
réponses des exercices, positionnement en boutons radio) ; reprise d'une sauvegarde faite AVANT l'ajout (6 / 8, sans
erreur) ; les trois séances ouvertes à 390 px sans défilement horizontal. Le banc lisait déjà le format actuel du QCM
`{q, o, r, expl, d}` : rien à changer de ce côté.

**Contrôles du dépôt** (dernière ligne) :

- `controle_squelette.mjs` : ✅ ouverture au premier écran, clôture à la dernière séance, dans l'ordre — « à rédiger » :
  aucun (avant : Bonus sans corrigé, bilan sans retour à l'hypothèse, sans métacognition, sans positionnement) ;
- `controle_navigation_seances.py` : ✅ (la page, sans onglets, n'entre pas dans son périmètre ; navigation éprouvée au banc) ;
- `controle_hierarchie.py`, `controle_regles_visibles.py`, `controle_liens.py`, `controle_debordement.py` : ✅ ;
- `mesurer_temps_seances.py` : 3 × 55 min = 165, 145 min d'activités, marge +20 min.

**Restent déclarés, antérieurs à l'ajout** (`verif_regles_audit.py`, 4 ✘ inchangés) : le bloc « 🔄 Ce que tu as déjà
fait » affirme le passé (n°304) ; 20 questions en listes déroulantes (n°300) ; la carte du référentiel en toutes lettres
sur la page élève (n°298) ; une « image sans alternative » qui est un faux positif (le texte alternatif d'une capture
contient « > »). Deux zones de rédaction de l'activité 3 (pseudo-code, correction du clignotement) n'ont pas de version
étayée propre (n°31). Le contenu de Vittascience n'est pas rejoué (service externe).

## Reprise du 04/11/2026 — les séances passent à onglets (vague de la règle d'or n°311)

Découpage gardé (activités 0, 1 et 2 | gestes de Vittascience, activité 3 et REFAIRE | activités 6 et 7, puis la clôture) ; ouverture repliée dans le volet « 📖 Rappel » dès la séance 2. Voir la fiche pédagogique.

- `node tests_regle_311_3e_C7.1.mjs` : « Où j'en suis » 18 / 18, relais 9 / 9, banc commun **34 / 34**.
- `node tests_3e_C7.mjs .` : **71 / 71**, comme avant ; le banc lit les durées dans toute la page (scripts et styles exclus), ouvre l'onglet avant d'agir (billet, activité 3, séance 3) et, à 390 px, ouvre chaque séance par son onglet.

Contrôles du dépôt, sur ce dossier ou sur tout le dépôt : `controle_squelette` 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement ; `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`, `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_navigation_seances`, `controle_hierarchie`, `controle_unites`, `controle_sigles`, `controle_impression_papier` : verts. `banc_papier.py` : une séance par fiche, 0 texte pâle, 0 champ d'écran imprimé. `verif_regles_audit.py` : les mêmes ✘ qu'avant, hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Correction du 15/11/2026 (avec la révision de `5e_C7.1`) — l'algorigramme et les légendes

L'algorigramme se lisait dans l'ordre de la réponse : ses blocs sont mélangés, chacun avec son groupe de rangs nommé.
Les énoncés des deux questions de l'activité 0, de la décision globale et de la confiance du bilan passent dans leur
légende ; plus aucun groupe dans un paragraphe.

- `node tests_3e_C7.mjs .` : **82 / 82**. `node tests_regle_311_3e_C7.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0.

## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_3e_C7.mjs .` : **102 / 102** (93 avant ; neuf tests neufs : six questions sur document au moins, chaque
  image présente, chaque description, `documents_qcm.py --verifier` à jour de la séquence ; le billet présent, deux zones
  gardées et deux versions étayées, deux critères et des contre-exemples sans bouton, juste avant le Bonus, la réponse
  qui survit au rechargement).
- `node tests_regle_311_3e_C7.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1 ; la q1 réécrite disait d'abord
  « Dans ce projet », que S2 lit comme un renvoi : elle dit « Pour concevoir un objet »). `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 0 écart. `controle_schemas.mjs` : 0 ✘ ; les trois ⚠
  « minuscule » sont ceux des trois planches d'avant, inchangés ; le document neuf regardé à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides, entraînement mélangé) : verts ;
  `verif_regles_audit.py` (n°23 : 145 minutes pour 220), `audit_aeration.py --strict`, `controle_squelette.mjs`, mode
  mission, `controle_liens.py`, `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C7.mjs →  ═══ 102 / 102 tests réussis · captures dans /tmp/captures_3eC7 ═══
- tests_regle_311_3e_C7.1.mjs →  ══ 3e_C7.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## Audit du thème 3 (10/12/2026) — le repère 3e_C7.1 travaillé dans la séquence (choix 4a de Pascal)

Constat de l'audit : aucune des quatre séances ne faisait élaborer un planning ; le billet de sortie l'évaluait pourtant.
Ajout : **activité 6b, « Élaborer le planning du capteur »** (séance 3, 25 min, vérificateur n°8). L'élève écrit ses
tâches, estime les durées, pose les contraintes ; la page **calcule** son planning (dates au plus tôt, au plus tard,
marges, chemin le plus long — le calcul de l'atelier de planification) et ne valide que ce qui tient debout : six tâches
complètes, des contraintes, un jalon à la fin, au moins une tâche qui avance en même temps qu'une autre. Aucun mot-clé
n'est cherché (n°347). Un planning changé après le calcul n'est plus validé (n°340). La correction montre le planning
d'une équipe, lu dans `atelier-planification/_corrige_calcule.json`. Le tableau « Où, dans cette séquence », le bilan, la
carte de l'atelier et le panneau `atelier_C7.1_planification_taches.html` disent le même moment : après la séance 3.

Exécuté :
- `node tests_3e_C7.mjs .` : 106 / 106 (4 contrôles neufs : planning à la file refusé, planning en parallèle validé avec
  durée et chemin calculés, changement après calcul, contrainte vers une tâche absente) ;
- `node tests_regle_311_3e_C7.1.mjs` : 34 / 34 (compte des activités passé de 8 à 9) ;
- captures à 390 et 1 280 px regardées ; l'épinglé du contexte (n°375) ne se glisse plus dans les lignes du planning
  (le bloc porte la classe `constructeur-planning`).

## Vague 3 de l'audit du 10/12/2026 (11/12/2026)

- **QCM.** Les trois questions du TP boîtier (« La coque du boîtier », « Le vrai point faible », « La vue en coupe »,
  déjà évaluées par le QCM de `3e_C7.6`) et « Une compétence numérique » laissent la place à quatre questions
  d'élaboration du planning : « Une tâche ou un jalon », « La somme et la date de fin », « La marge d'une tâche »,
  « Ce qu'une tâche attend ». Banque : 30 questions, 10 par bloc, positions 8 / 7 / 7 / 8. Le piège « Le boîtier
  étanche » devient « Élaborer un planning ». « Sur le cahier » devient « sur une feuille » ; la phrase sur
  « la première version de cette question » est retirée.
- **Planning (activité 6b).** La durée de chaque tâche se tape dans un champ numérique (n°300 : plus de liste
  déroulante pour poser une question) ; la page la ramène à un entier positif.
- **Tableau « Où j'en suis ».** Il porte les numéros des titres : 3a, 3b, REFAIRE.
- **Séance 2.** L'en-tête dit la reprise (environ 3 min) et que le REFAIRE qui déborde se finit au début de la
  séance 3 (dont l'en-tête le prévoyait déjà).
- `mission_3e_C7.1.json` remis d'accord avec la page (le pourquoi du repère 5).
- Bancs : `tests_3e_C7.mjs` **106 / 106**, `tests_regle_311_3e_C7.1.mjs` 34 / 34 ; QCM rejoué à 390 px
  (`balayer_questions_qcm.mjs --apres`, 0 écart) ; aides reposées et à jour ; lexique régénéré.
- Reste : les deux exercices d'algorigramme gardent leurs listes déroulantes (n°300) — la session « FAST et
  algorigrammes dans le schéma » reprend ces exercices (n°385, n°386) ; la piqûre de rappel du cahier des charges
  (activité 7) part dans un lot à part, par l'outil des rappels intégrés (`donnees_rappel_cdc.py`).
- **Piqûre de rappel du cahier des charges (11/12/2026, lot transversal).** Posée repliée juste avant l'activité 7 par
  `incrustations.py` (entrée `capteur-confort-3e` de `donnees_rappel_cdc.py`) : une ligne du cahier des charges de la
  fixation de la sirène, cinq menus à pièges. `banc_rappels_cdc.py` : 321 / 321 ; `tests_3e_C7.mjs` : **107 / 107**
  (un test neuf : rappel posé, replié, avant l'activité 7, cinq menus). Le même passage remet le bloc FAST incrusté au
  dernier état du générateur (la note « Ces exercices viennent de l'atelier… » passe dans le volet replié).

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 21 notion(s) — FAST, algorigramme, algorithme, boucle, capteur, capteur de confort thermique, cas frontière, critère, fonction d'usage, fonction technique, hypothèse, justifier, modélisation 3D, résultat attendu, seuil, variante, élaborer ; 2 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 9 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 90 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **260 gras dans le fil du texte.** 241 gardés, dont 78 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **15 retirés** (le mot reste, la balise part) : « quelles salles », « à quelle heure », « Voilà ce que tu vas construire :… », « Elles ne comptent pas dans ta progression… », « dessin qui montre l'ordre des étapes d'un… », « Coche les trois endroits du FAST qui… », « choisis la correction », « ce qui peut avancer en même temps », « Complète cette ligne du cahier des charges… », « colonne par colonne », « plusieurs façons », « Dis laquelle tu gardes, et pourquoi », « Nomme chacune des quatre vues de la… », « Choisis la représentation qui convient à chaque… », « premier ».
- **8 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 notions (« fonction d'usage », « verbe à l'infinitif ») ; 2 vigilances (« deux sorties », « et ») ; 4 verbes de consigne (« Coche », « Nomme », « Choisis », « Complète »).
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

- **Ce lot** : comparer (ouverture, 10 lignes) ; décrire (s3, 3 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## Journal ciblé — illustration du confort scolaire (27/12/2026)

Avant : salle vide et dominante jaune ; la couleur ne constitue pas une mesure. Après : quatre élèves fictifs dans une salle new-yorkaise inspirée de photographies réelles datées, contexte d'inconfort visible mais aucune température ni solution donnée. Pascal a validé le visuel à 17 h 10. Les sources et le caractère fictif sont indiqués en légende et dans SOURCES_MEDIAS.md.

Contrôles prépublication : PNG décodé 1536 × 1024, SHA256 `386d2305d26173b56945a6cafd0a0920994e21026bf848cafd60974b389758ec`; comparaison HTML réversible à l'identique, 29 scripts inchangés, un src remplacé et trois liens de provenance ajoutés, aucun autre attribut des ressources modifié. Ancien PNG `14424e7a324e47fa413482a7943dbc590f847e5b` conservé. Aucune modification du scénario, questions, QCM, voix, synthèses, moteurs ni autres séquences. Bancs historiques et hors ligne non rejoués dans ce lot visuel. Le journal global n'est pas réécrit suite au contrôle de sécurité précédent ; ce journal ciblé et la PR assurent la traçabilité.

### Retouche V2, 27 décembre 2026 à 17 h 15

À la demande de Pascal, inconfort mieux perceptible (gestes naturels, expressions de fatigue); le robot décoratif est retiré. Le décor documenté, les crédits, l'intention cognitive et le caractère fictif restent identiques. Pascal valide explicitement à 17 h 15. PNG décodé 1536 × 1024, SHA256 `259be45faa3faa2cf448102924013f01931aed24675ec735887f806d06aee4c9`. Différence réversible à l'identique, 29 scripts inchangés, un src et alt seulement. V0 et V1 conservées. Pas de modification des exercices, films, voix, synthèses, autres séquences ni ressources communes. Tests historiques, hors ligne et matériels non rejoués. V1 PR #1844 garde 52172270624 et Pages 52172429356 succès, quatre fichiers exacts sur main et deux ressources en ligne exactes.
