# Rapport de tests — Lot 4e_C9 « Le jardin connecté se programme »

> **Mise à jour du 05/12/2026 — quatre séances (« Oui » de Pascal).** L'enquête ouvre la séance 3, en classe, et compte
> dans la progression (7 activités) ; « À 40 % », l'activité 6 et la clôture forment la séance 4, ouverte par une reprise.
> Suite du lot : `node tests_4e_C9.mjs` → **170 / 170** ; banc n°311 : **34 / 34**. Scénarios — progression : « 0 / 7 »
> au départ, « 4 / 7 » après la séance 2, « 5 / 7 » avec l'enquête, « 7 / 7 » et quatre onglets cochés à la fin ; le billet
> de sortie est visible à la séance 4. Mode mission : générique sans refus, 75 écrans (21 · 16 · 23 · 15).
> **Non exécuté** : un vrai téléphone ; la séance 4 jouée en classe.

> **Mise à jour du 25/11/2026 — le programme de l'activité 3 enfin jugé (règle d'or n°333, `_outils/banc_eleve/`).** L'élève y écrit sa décision dans l'éditeur ; aucune vérification ne la lisait : l'activité se validait sur les menus, le journal et le banc du haut de page. Elle exige maintenant aussi le programme, rejoué sur huit cas (40 % pile, 6 h et 10 h pile, avant et après la plage). Suite du lot : `node tests_4e_C9.mjs .` → **161 / 161** (153 avant ; le parcours écrit et exécute la décision avant de valider l'activité 3) ; banc n°311 : **34 / 34**. Non testé : un vrai téléphone, Safari, Firefox.

Date : 2026-08-26 (**réécriture complète** ; v1 : 2026-07-25, agent Grok) ·
Agent : Fable · Environnement : Chromium headless (Playwright 1.55),
viewport 1280×900 + émulation téléphone 390×844 · Suite : `tests_4e_C9.mjs`
(committée dans ce dossier, rejouable : `node tests_4e_C9.mjs .`).

> **Mise à jour du 19/11/2026 (soir) — l'enquête facultative, les deux chaînes du lampadaire.**
> L'enquête ferme la séance 2, facultative et hors progression ; l'activité 6 commence par cinq étiquettes à poser sur
> les deux chaînes du lampadaire. Détail : `JOURNAL_DES_DECISIONS.md`, même date.
> Suite du lot : `node tests_4e_C9.mjs .` → **153 / 153** (146 avant) ; banc n°311 : **34 / 34**.
> Scénarios joués par la suite — progression : quatre activités validées sans l'enquête → « 4 / 6 », séance 2 cochée ;
> avec l'enquête → « 4 / 6 · enquête facultative ✔ » ; tout validé → « 6 / 6 · enquête facultative ✔ ».
> Activité 6 : bon programme et une étiquette juste sur cinq → 2 / 6, refusée ; quatre étiquettes justes → 5 / 6,
> validée ; cinq → 6 / 6.
> Mode mission : générique sans refus — 68 écrans (séance 2 : 24, dont les 10 de l'enquête à la fin ; séance 3 : 22),
> 29 vérifiés par le mode, 200 pourquoi sur 200 ; pilote 50 / 50 ; éditeur vert.
> **Non exécuté** : un vrai téléphone ; un lecteur d'écran sur la chaîne à compléter.

> **Mise à jour du 19/11/2026 — audit du jardin connecté : les deux chaînes se bâtissent, l'enquête.**
> Activité 1 refaite (chaîne à compléter : six fonctions, sept flèches), activités 2 et 4 corrigées, banc à 250 %,
> enquête « POMPE ON… et l'eau ne coule pas » en tête de la séance 3. Détail : `JOURNAL_DES_DECISIONS.md`, même date.
> Suite du lot : `node tests_4e_C9.mjs .` → **146 / 146** (124 avant) ; banc n°311 : **34 / 34**, comme avant.
> Ajoutés à la suite : une étiquette posée dans le schéma coche son groupe ; activité 1 refusée à 14 / 15 avec une
> erreur sur le relais, validée à 15 / 15, correction qui porte le schéma complet ; activité 2 à 6 / 6 ; activité 4
> refusée avec six « observé » faux, puis avec des essais non exécutés, validée après les six essais (250 % donné tel
> quel au banc, écran « H: 250 », POMPE OFF) ; à 390 px, une fiche par essai et le bouton qui mène au banc ; enquête
> refusée avec un maillon faux, puis sans l'écrit, validée ; progression 7 / 7 et persistance.
> Mode mission (`_outils/mode_mission/`) : générique sans refus — 67 écrans, 28 vérifiés par le mode, 170 pourquoi
> sur 170 ; pilote 50 / 50 ; éditeur, barre, défaut : verts. Contrôles de `_outils/` joués sur le lot : voir le journal.
> **Non exécuté** : un vrai téléphone (émulation 390 × 844 seulement) ; un lecteur d'écran sur la chaîne à compléter ;
> l'impression papier de l'enquête relue à l'œil (le banc papier passe : aucun texte pâle, aucun champ d'écran).
> **Scénarios de la vérification, joués par la suite** — activité 1 : 15 justes → 15 / 15, validée ; 14 dont une erreur de relais →
> 14 / 15, refusée ; 14 dont une erreur de flèche → 14 / 15, validée. Enquête : 6 justes + écrit → validée ; 5 dont un
> maillon faux → refusée ; 5 dont « la décision » fausse, les trois maillons justes + écrit → validée.

> **Mise à jour du 05/11/2026 — l'éditeur Python intégré.** L'onglet Vittascience est remplacé par l'**éditeur Python intégré** (`_ressources-communes/editeur-python/`, moteur Skulpt chargé au premier ▶ Exécuter, hors ligne) ; Vittascience reste un lien facultatif sous chaque éditeur. L'encart des gestes devient « les quatre gestes de l'éditeur Python » (écrire et exécuter, nommer, sortir, retrouver — « Documents › ta classe » écrit aux gestes 3 et 4), avec cinq captures réelles de la page (`captures_gestes.mjs`) et les captures de l'Explorateur reprises. Activité 3 : l'éditeur (réglages et entrées écrits, la décision à écrire) remplace le cadre Vittascience et son repli « Pas de connexion ? », hors des blocs de parcours. L'atelier des blocs de l'activité 5 n'est pas touché. Huit contrôles ajoutés (code de départ, décision de la correction : POMPE ON, puis POMPE OFF avec H = 55, aucun champ dans un bloc de parcours, aucun réseau). La consigne dit désormais « Nomme ton fichier 4e-JARDIN-TON NOM, puis télécharge-le (geste 3) », et le contrôle qui la lit avec elle.
> Suite du lot : `node tests_4e_C9.mjs .` → **113 / 113** (105 avant ; les 105 passent) ; banc n°311 : **34 / 34**, comme avant. Banc du composant : `node _ressources-communes/editeur-python/banc_editeur_python.mjs` → **54 / 54**. Non testé : un vrai téléphone, Safari, Firefox, une impression réelle, la fenêtre « Ouvrir » de Windows.

> **Mise à jour du 31/10/2026 (2) — l'atelier du programme, activité 5 c et d.** Sous l'animation, l'élève construit son
> programme en blocs, lit son Python et l'exécute sur le même tremblement que le banc, puis sur une vraie matinée ; la page
> le juge par cette exécution. Suite du lot : **105 / 105** (77 avant). Détail au §10.

> **Mise à jour du 31/10/2026 — règle d'or n°311 : à partir de la séance 2, l'élève voit sa séance, pas le décor.**
> À la séance 1, l'ouverture est complète (la barre d'outils passe juste sous la mission, la progression juste après l'ouverture).
> À partir de la séance 2 : titre, mission, barre d'outils, sélecteur de parcours, puis le volet replié « 📖 Rappel : la situation
> et ton hypothèse » (étiquettes, « Avant de commencer », billet d'entrée, identité, note du mode essentiel, situation, problématique,
> hypothèse, façons de vivre la séquence). Restent dehors, parce que ce sont des outils des séances 2 et 3 : la progression,
> « 🗺 Où en suis-je ? » et « 🧪 Le banc d'essai du jardin ». Le lien direct `#pompe-pas-a-pas` ouvre toujours la séance 3.
> Banc `tests_regle_311_4e_C9.1.mjs` (relais du thème 3, puis banc commun du thème 1) : **9 / 9 + 34 / 34**.
> Suite du lot rejouée après le volet : `node tests_4e_C9.mjs .` → **77 / 77**, comme avant.


> **Correction du 31/08/2026 — le verrou expérientiel s'ouvrait en partie au chargement.**
> `_outils/controle_verrous.mjs`, écrit ce jour-là, ouvre chaque séquence du dépôt dans un
> navigateur **neuf** et lit `window.__exp` juste après le chargement. Cette page en portait
> déjà `vuSec` **avant tout geste** : la fonction d'affichage du banc était appelée à
> l'initialisation, et elle enregistrait ce qu'elle affichait. Le verrou « j'ai fait varier l'humidité » exige d'avoir vu la pompe des DEUX côtés du seuil : il n'en attendait plus qu'un. La fonction ne trace plus que
> sur un geste ; vérifié après correction : `__exp` est **vide** à l'ouverture, et le verrou
> s'ouvre normalement dès les manipulations réelles (règles d'or n°226 et n°265).
La suite **simule la séquence comme un élève** et prend une capture d'écran à
chaque action (23 captures). Elle ne déclare que ce qu'elle exécute.

## 1. Tests automatisés exécutés — 60/60 réussis

### La démonstration centrale : un seuil contre deux seuils

C'est le test dont dépend toute la séance 3. Il exécute la démonstration **comme
un élève la fera**, avec le même tremblement de mesure dans les deux modes.

| Test | Résultat |
|---|---|
| Banc : en **UN seuil**, la mesure qui tremble affole la pompe | ✅ 8 basculements |
| Banc : en **DEUX seuils**, le **même** tremblement n'affole plus la pompe | ✅ 0 basculement |
| La démonstration est probante (au moins 4 basculements évités) | ✅ 8 → 0 |

> Le tremblement est une suite de valeurs **figée dans le code**
> (41, 39, 41, 40, 39, 40, 39, 41, 40, 39, 41, 40), pas un tirage aléatoire.
> Sans cela, la comparaison entre les deux modes ne prouverait rien : on
> comparerait deux mesures différentes. C'est aussi ce qui rend la démonstration
> **reproductible d'un poste à l'autre** — un élève qui la rejoue obtient
> exactement les mêmes nombres, et peut donc les inscrire dans son compte rendu.

### Le banc d'essai — le comportement, valeur par valeur

| Entrées | Attendu | Résultat |
|---|---|---|
| H = 25 %, 8 h | POMPE ON | ✅ |
| H = 55 %, 8 h | POMPE OFF | ✅ |
| H = 25 %, **23 h** | POMPE OFF — le ET exige les deux conditions | ✅ |
| H = **39 %**, 7 h | POMPE ON (frontière basse) | ✅ |
| H = **40 %** pile, 7 h | POMPE OFF — `40 < 40` est **faux** | ✅ |

### Les verrous : la page refuse de valider ce qui n'a pas été fait

| Test | Résultat |
|---|---|
| Act. 1 refusée tant que la justification écrite manque | ✅ |
| Act. 3 refusée tant que le journal ne cite pas de **valeurs** (3 nombres exigés) | ✅ |
| Act. 3 refusée tant que les essais au banc ne sont pas faits | ✅ |
| Act. 4 refusée tant que les deux frontières ne sont pas exécutées au banc | ✅ |
| Act. 5 refusée tant que la démonstration au banc n'est pas jouée dans les deux modes | ✅ |
| Act. 6 refusée tant que le programme du lampadaire n'a pas **deux seuils distincts** | ✅ |

### Le parcours élève, de bout en bout

| Test | Résultat |
|---|---|
| Chargement `file://` sans erreur JS (début et fin de parcours) | ✅ |
| Billet d'entrée : feedback affiché, **déclaré hors progression**, et la progression reste à 0 | ✅ |
| Tableau de bord : les 6 activités listées, puis les 6 cochées en fin de parcours | ✅ |
| Activités 1 à 6 validées avec leurs vérificateurs exacts | ✅ |
| Progression 6/6 · les 3 séances cochées ✔ | ✅ |
| Rappel de l'hypothèse de départ affiché au bilan | ✅ |
| **Sauvegarde / restauration** après rechargement : progression, réponses, verrous du banc | ✅ |
| Zéro lien local cassé | ✅ |
| Mobile 390 px : aucun défilement horizontal (débord = 0), zéro erreur JS | ✅ |

### Les règles d'or vérifiables à l'écran

| Règle | Vérification | Résultat |
|---|---|---|
| n°4 | un **seul** bouton QCM dans la séquence | ✅ |
| n°29 | le mode essentiel masque réellement le référentiel | ✅ |
| n°92 | la loupe ouvre l'image en grand, Échap referme | ✅ |
| n°101 | 2 boutons « séance suivante », et le clic bascule vraiment | ✅ |
| n°117 | chaque figure a un `alt` ≥ 120 caractères **et** une description dépliable rattachée par `aria-describedby` | ✅ |
| n°122 | sélecteur de parcours actif ; choisir 🅲 masque les blocs 🅱 **sans retirer aucune question** | ✅ |

### QCM

| Test | Résultat |
|---|---|
| 30 questions · **10 par code** (C9.1 / C9.2 / C9.3) · 4 illustrées | ✅ |
| Bonnes réponses réparties A/B/C/D = **8/7/7/8** | ✅ |
| `d[r]` vide et 3 réfutations non vides sur **chacune** des 30 questions | ✅ |
| Chaque question porte explication, exemple, erreur fréquente et à-retenir | ✅ |
| Correction complète affichée · question illustrée · marquage 🔖 | ✅ |
| Révision ciblée 4e_C9.3 = 10 questions · mode « mes erreurs » = 1 | ✅ |
| Scénario 30/30 → **20,0 /20 · 100 %** · bilan à 3 lignes maîtrisées | ✅ |
| Scénario 15 justes / 15 fausses → **10,0 /20 · 50 %** | ✅ |
| Scénario 6 justes, 6 fausses, 18 non répondues → **4,0 /20 · 18 NR** | ✅ |
| Zéro erreur JS sur tout le parcours | ✅ |

## 2. Contrôles statiques

- **Règles d'or mécanisées** (`python3 _outils/verif_regles_audit.py …/4e_C9.1/`) :
  **0 manquement**, et **aucune alerte**. La v1 en comptait **cinq** — n°23 (aucune
  durée annoncée), n°26 (pas de diagnostic d'entrée), n°29 (pas de mode essentiel),
  n°30 (5 tâches sans tableau de bord), n°31 (6 zones de rédaction, aucune version
  étayée), n°34 (16 champs sans étiquette).
- **n°42 — formulations du référentiel** : les 3 formulations de la carte sont
  celles du programme, **au mot près**. C'est ce contrôle qui a révélé l'erreur de
  fond du lot (voir §4).
- **Poids des médias** : 4 SVG originaux de 7 à 9 Ko. `<title>` et `<desc>`
  accessibles dans chacun.
- **Matrice de couverture** : 31 lignes, 8 colonnes normalisées ; les 30 questions
  du QCM sont rattachées à une notion enseignée.
- **Aucun envoi réseau** : sauvegardes localStorage uniquement
  (`seq_4e_C9_jardin-connecte` / `qcm_4eC9_jardin-connecte`). Seul l'`iframe`
  Vittascience sort, et son absence est prévue.

## 3. Contrôles restant manuels (non exécutés — à faire par un humain)

- la version 🅰 (matériel réel, téléversement) n'existe plus depuis le 05/10/2026 : plus
  de test au labo à prévoir ;
- **accès réseau** : vérifier que `fr.vittascience.com` n'est pas filtré par le
  réseau du collège avant la séance 2 (sinon, le banc d'essai prend le relais) ;
- test sur appareils réels (tablette, téléphone) — seul le viewport a été émulé ;
- relecture orthotypographique humaine ; rendu GitHub Pages après publication.

## 4. Ce que la campagne a trouvé

**Une erreur de fond, héritée de la v1 : les mauvais verbes en face des codes.**
Le lot annonçait « concevoir » pour 4e_C9.1 et « réinvestir » pour 4e_C9.3. Le
programme 2024 dit **modifier**, **traduire**, **réaliser et mettre au point** — et
« concevoir » est un verbe de **3e**. Ce n'est pas un détail de rédaction : cela
change ce qu'on demande à l'élève. « Modifier » interdit la page blanche, et
impose de fournir l'algorithme amputé d'une exigence.

Ce défaut est resté invisible pendant un mois parce qu'il ne se voit ni à l'écran,
ni à l'exécution : la page fonctionnait parfaitement. Il a fallu un contrôle qui
compare **mot à mot** la carte de référentiel au texte officiel (règle n°42) pour
qu'il apparaisse.

**Deux défauts de lisibilité**, trouvés en cours de campagne :

1. Le verrou « avoir fait varier l'humidité » comptait le **nombre de valeurs
   touchées** (six distinctes). Un élève qui saisit directement 25 puis 55 dans le
   champ de valeur exacte n'en touchait que deux, et restait bloqué sans comprendre
   pourquoi. Remplacé par une exigence qui a du sens : **avoir vu la pompe des deux
   côtés du seuil**.
2. Dans l'encadré des trois niveaux (lot 3e, corrigé au passage), les trois bords
   colorés sortaient tous de la même couleur : `.trois-niveaux .niv` (deux classes)
   l'emportait sur `.niv-mesure` (une seule). Invisible à l'œil sur fond sombre ;
   trouvé par un test qui **compare les trois couleurs entre elles**.

## 5. Échecs

Aucun test exécuté en échec au moment de la remise (60/60). La suite complète a été
rejouée intégralement, pas seulement les tests ajoutés.

## 6. Rejouée le 05/10/2026 (lot des gestes, mode mixte conservé)

La suite a été **rejouée après le lot du 05/10/2026** : **66 / 66** (61 avant le lot). Le contrôle « sélecteur de parcours » compte
désormais **trois** boutons (🅱, 🅲, tout afficher) au lieu de quatre, et **cinq contrôles** sont ajoutés, préfixés « gestes » : l'unique
lien-bouton garde l'éditeur en `?mode=mixed` ; plus de version 🅰 (ni bouton, ni carte, ni « matériel réel ») ; la consigne de l'activité 3
dit « Nomme ton projet 4e-JARDIN-TON NOM, puis télécharge-le (geste 4) » ; les douze captures de l'encart se chargent avec un texte
alternatif ; un ancien choix « a » mémorisé retombe sur « tous ». Le contenu de Vittascience (blocs, Python, réouverture du fichier)
a été mesuré à la main avec le programme exact de l'activité 3 et n'est pas rejoué ici : service externe.

## 7. Rejouée le 05/10/2026 (phrase ajoutée à l'activité 3)

La consigne de l'activité 3 porte maintenant « Dans le volet Python, change seulement ce que la consigne demande. Le reste, fais-le avec les blocs. » : elle limite ce qu'on tape dans le volet Python, pour que le programme reste traduisible en blocs. Un contrôle ajouté : **67 / 67** (66 avant).


## 8. Rejouée le 19/10/2026 (relecture pour le distanciel)

**Ce que la relecture a trouvé, et que la suite ne voyait pas.** La suite choisissait les bonnes réponses par leur **rang**
(`{ index: 1 }`) : elle passait parce que la bonne réponse était **toujours la première** — 23 menus vérifiés sur 23, et 22 fois la
plus longue. Elle validait aussi l'activité 6 avec « le sens », la réponse attendue par la page, alors que l'aide de niveau 2 et la
correction disaient que le sens ne s'inverse pas.

**Ce qui change dans la suite.** Les réponses sont choisies par leur **texte** (table `BONNE`), et trois contrôles sont ajoutés :
chaque bonne réponse existe dans son menu ; elle n'est en tête que dans moins d'un tiers des menus (5 / 22) ; aucune n'est détachée
par sa longueur de plus de 8 caractères (même seuil que `controle_longueurs.py`, règle n°198). **Résultat : 70 / 70** (67 avant).

**Mutation, elle mord** : la bonne réponse de `a5_q4` remise à sa formulation d'avant (« RIEN : la pompe garde son état précédent, et
c'est exactement ce qui supprime le clignotement ») → le contrôle de longueur échoue et nomme `a5_q4` (exécuté sur une copie du lot).

Non rejoué ici : le lexique régénéré (48 mots par séance) est vérifié par `generer_lexique.py` lui-même (formes présentes dans leur
panneau, sources présentes, aucun conflit avec un « à retenir ») et par le banc de l'outil, dans le dossier des outils du dépôt (28 / 28).

## 9. Rejouée le 30/10/2026 (l'animation « la pompe qui s'affole »)

L'activité 5 b) porte une animation pas à pas (bloc `#pompe-pas-a-pas`, neuf étapes) à la place du chronogramme fixe, qui reste
dans un volet replié dessous et s'imprime à sa place. **Résultat : 77 / 77** (70 avant) : `node tests_4e_C9.mjs . <dossier_captures>`.
Les sept contrôles ajoutés, préfixés « animation » :

| Test | Résultat |
|---|---|
| 9 étapes, et ses 18 fichiers de voix (`Audio/pompe_etape1…9`, .ogg et .mp3) | ✅ |
| « Regarder » s'arrête à la prédiction (étape 6) tant que l'élève n'a pas répondu (voix remplacée par un fichier qui finit tout de suite) | ✅ |
| La réponse mène à l'étape 7, qui rappelle la prédiction | ✅ |
| Un seul seuil : 6 basculements, et la console finit sur « 10:32:12  H=41  POMPE OFF », la dernière ligne de la trace (étape 3) | ✅ |
| Deux seuils : 0 basculement sur la même trace (étape 7), puis 1 quand le sol passe sous 35, console « 10:32:42  H=34  POMPE ON » (étape 8) | ✅ |
| À l'impression, l'animation se retire et le chronogramme fixe s'imprime (son volet s'ouvre) | ✅ |
| Zéro erreur JavaScript | ✅ |

**Mutation, elle mord** : sur une copie du lot où la prédiction n'arrête plus « Regarder », le contrôle de la prédiction échoue
(« Étape 9 / 9 » au lieu de « Étape 6 / 9 »).

**Le reste n'est pas propre à ce lot** et tourne ailleurs : le banc commun `_outils/lecteur_pas_a_pas/banc_lecteur.py` parcourt
l'animation à 1280 et 390 px et sous « mouvement réduit », vérifie la voix sur le disque, l'impression et le lien direct
`#pompe-pas-a-pas` (vert, 5 animations) ; `_outils/controle_lecteur_pas_a_pas.py` vérifie que le lecteur posé est celui de la source.
**Non vérifié** : l'écoute des neuf prises (à faire par Pascal) ; Safari, iPad, téléphone réel.

## 10. Rejouée le 31/10/2026 (l'atelier du programme, activité 5 c et d)

*Pascal, le 31/10/2026, sur l'étape 9 de l'animation (« écris le programme à deux seuils, puis prouve au banc ») :
« L'élève ne sait pas s'il doit le faire sur papier, parce qu'il n'y a aucun écran intégré, aucun compilateur
intelligible — exemple, celui de Vittascience. Il n'y a pas d'espace pour sa réponse. »* La zone `prog3` était un texte
libre que rien n'exécutait, et d) renvoyait au banc du haut, qui n'applique que deux règles préréglées.

**Ce qui change.** Sous l'animation, à la place de c) et d), **l'atelier du programme** (`#atelier`) : des blocs
(réglages à un ou deux seuils, la mesure, SI / + SINON SI / + SINON et leurs actions), le Python qu'ils écrivent tout
seuls, et l'exécution sur **le tremblement** (la suite `TREMBLEMENT` du banc, une seule source) et sur **une vraie
matinée** figée, où le sol répond à la pompe. `prog3` est caché, en lecture seule, et porte le Python ; `CHECKS[5]` juge le
programme par son exécution ; les verrous `clignote` et `hysteres` se cochent dans l'atelier (plus au banc) ; l'étape 9
dit « juste en dessous, dans l'atelier » (nouvelle prise de voix, à réécouter).

**Résultat : 105 / 105** (77 avant) : `node tests_4e_C9.mjs . <dossier_captures>`. Les 77 tests d'avant passent tous ;
celui de l'activité 5 valide désormais par l'atelier (« programme qui passe les deux essais de l'atelier »), et les trois
tests du banc un seuil / deux seuils sont gardés tels quels (le banc garde son rôle). Les 28 contrôles ajoutés, préfixés
« atelier », dont :

| Programme construit au clavier | Le tremblement | La vraie matinée | Ce que vérifie le banc |
|---|---|---|---|
| Départ : un seul seuil, 40 | 8 basculements | 20 | au moins 4 sur le tremblement ; « s'affole » |
| Deux seuils, mais SINON éteindre | 0 | 16 | le tremblement passe ; la matinée bat, et le sol ne dépasse jamais 37 % après le premier arrosage |
| Seuils inversés (SI H > SEUIL_BAS allumer) | 1 | 1 | allumée dès 41 %, jamais éteinte, le sol monte au-dessus de 55 % |
| Bornes croisées (SI H < 45 allumer, SINON SI H > 35 éteindre) | 1 | 24 | allumée dans la bande dès la 1re mesure ; la matinée bat autour de 45 |
| Le bon programme (35 / 45, ne rien changer) | 0 | 2 | allumée à la mesure 11 (33 %), allumée de la 11 à la 23, éteinte à la 24 (48 %) |

Et aussi : `prog3` n'est plus une zone d'écriture ; `CHECKS[5]` refuse « SINON éteindre » (qui contient 35, 45 et `elif`)
en nommant la vraie matinée ; la sauvegarde rend le programme tel quel (blocs, Python, verrous) ; l'ordre de tabulation
suit les blocs et chaque champ a un nom lisible ; chaque bloc porte sa catégorie écrite ; « 🪜 Me donner la structure »
pose les trois branches vides, « ↶ » rend le programme d'avant ; « ⏭ » avance d'une mesure et éclaire la ligne Python ;
sous « mouvement réduit », ▶ avance d'une mesure par clic ; ▶ joue les 12 mesures et coche « pompe affolée » ; 390 px sans
débordement, blocs puis Python puis console, cibles de 44 px ; impression (la fiche remplie, l'atelier retiré) ; sans
JavaScript (la fiche à lignes) ; l'étape 9 et son bouton, qui donne le focus à l'atelier ; aucun appel réseau, zéro erreur JS.

**Mutations, elles mordent** (sur des copies du lot) : `CHECKS[5]` remis au jugement par les chaînes « 35 », « 45 », « elif »
→ le contrôle « CHECKS[5] juge le programme par son exécution » échoue ; une matinée qui ne répond plus à la pompe (la
suite toute faite du bon programme) → trois contrôles échouent, dont « SINON éteindre » (le sol y montait à 48 %).

**Le reste, rejoué avant et après, mêmes résultats** : `tests_regle_311_4e_C9.1.mjs` **34 / 34** (relais 9 / 9 compris) ;
`banc_lecteur.py` vert (6 animations, dont la pompe, 9 étapes) ; `controle_lecteur_pas_a_pas.py` sortie 0 ;
`controle_squelette`, `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`,
`controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_hierarchie`, `controle_unites`,
`controle_sigles`, `controle_medias`, `controle_impression_papier` : sortie 0. `controle_schemas` sur la page : 3 schémas
(le chronogramme de l'atelier en plus), 0 ✘, 0 ⚠. `generer.py --verifier` : les 9 phrases sont celles de la page. Le lexique,
régénéré sur une copie : identique. `verif_regles_audit.py` : le ✘ n°300 d'avant (listes déroulantes) reste, de 43 à 54 :
les onze menus des blocs, qui ne sont pas des questions mais les champs d'un éditeur, comme dans Vittascience.

**Non vérifié** : l'écoute de la nouvelle prise de l'étape 9 (à faire par Pascal) ; un vrai téléphone, Safari, Firefox ;
une impression sur papier.

## Révision du 15/11/2026 (ligne 47 du suivi) — boutons radio, replis, aération, mode mission

Les 43 listes déroulantes qui posaient une question sont des groupes de boutons radio (règle d'or n°300) ; les 11 commandes
de l'atelier de programmation restent des listes, déclarées `data-interface="commande"`. 25 groupes mélangés ; l'échauffement,
le rappel de l'algorigramme, les rôles, la nuit simulée et le Bonus se replient ; l'aération passe de 34 écarts à 0 ; le mode
mission reçoit 91 pourquoi (`mission_4e_C9.1.json`).

Le banc garde ses questions : un shim `_groupesRadio(page)`, posé sur le prototype de la page, coche le bouton de la valeur
demandée pour toutes les pages du banc ; la vérification « ni le rang ni la longueur ne désignent la bonne réponse » lit
les boutons.

- `node tests_4e_C9.mjs .` : **124 / 124**.
- `node tests_regle_311_4e_C9.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs --detail` : chaque mauvaise proposition jouée a son pourquoi (91 / 91), aucun refus.
- `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0. `controle_impression_papier.py` : à jour.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — deux questions sur document de plus, et un billet de sortie (n°345, n°330)

- `node tests_4e_C9.mjs .` : **169 / 169** (neuf tests neufs ou mis à jour : le billet existe à la séance 3 ; deux zones
  gardées et deux versions étayées ; deux critères, des contre-exemples, aucun bouton ; juste avant le Bonus ; la
  réponse survit au rechargement ; au QCM, six questions illustrées, chaque `doc_` présent et décrit, et
  `documents_qcm.py --verifier` à jour de la séquence).
- `node tests_regle_311_4e_C9.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1, P1 et E1 étaient à 1 ; la q26 annonçait « deux
  chronogrammes » au-dessus d'une réponse à trois éléments). La q1 citait « le programme officiel de 4e » et sa
  réfutation « la 3e » : réécrites. `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 6 illustrées, 0 écart.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides) : verts ;
  `controle_schemas.mjs` : 0 ✘ ; `audit_aeration.py --strict`, `verif_regles_audit.py`, `controle_squelette.mjs`, mode
  mission, `controle_liens.py`, `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C9.mjs →  ══ 169 / 169 tests réussis · 30 captures dans /tmp/captures_jardin ══
- tests_regle_311_4e_C9.1.mjs →  ══ 4e_C9.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — « Comment le jardin s'arrose tout seul », film réaliste (n°397)

- Banc commun des films : **35 / 35**, à 1 366 et 390 px (question, bande d'images, mots, dernière image = affiche).
- `node tests_4e_C9.mjs` : **170 / 170** (il était rouge depuis le 22/12 : il touchait l'étiquette avant la case ; il suit
  maintenant le geste de l'élève). Règle 311 34 / 34, vue 3D 35 / 35.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 18 notion(s) — algorigramme, boucle, broche, cas nominal, constante, distribuer, entrée, exécuter, jeu d'essais, maillon, mise au point, plage horaire, programme, relais, réinvestir, terminal ; 4 vigilance(s) ; 0 lien(s) logique(s) ; 17 verbe(s) de consigne ; 7 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 95 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

**Un geste à la main, en plus de la vague** : dans la consigne de l'activité 3, « <u>avant</u> de toucher au banc » était
souligné — la seule mise en relief par soulignement du site, que le contrôle refusait (R11). Le mot dit le piège (écrire
l'attendu après avoir vu le résultat) : il est codé en vigilance, `<strong data-relief="v">avant</strong>`. Le texte ne change pas.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **368 gras dans le fil du texte.** 341 gardés, dont 157 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **25 retirés** (le mot reste, la balise part) : « écris », « Elles ne comptent pas dans ta progression… », « Le jardin du collège a soif —… », « quelqu'un doit décider », « Ce jardin pourrait être celui de ton… », « valeurs de départ », « mêmes », « mêmes », « hors connexion », « toutes tes manipulations sont tracées », « ton », « compare », « ET vit à l'intérieur du losange », « rien à réécrire », « dessin qui montre l'ordre des étapes d'un… », « est », « son écran affiche », « et », « dans l'atelier », « interrupteur que la carte actionne toute seule », « re-tester dans les mêmes conditions », « en vrai », « en dessin », « re-tester dans les mêmes conditions », « réfutation de chaque mauvaise réponse ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 vigilances (« aucun bloc FIN », « deux sorties »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — L'objet 3D à tourner, en rendu réaliste (n°397)

- `python3 tests_objet3d_jardin.py` : **68/68**, à 1 280 et 390 px : modèle dans ses limites de poids, rien de chargé avant le clic, page ouverte sans réseau, numéros, « Interroge-moi », zoom, retour, impression, sans WebGL.
- Au téléphone (390 px), l'objet et les films prennent maintenant 352 px de large, quels que soient les cadres autour d'eux.

Non exécuté : une vraie carte graphique, les postes du collège, un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 15 lignes) ; identifier (s3, 1 ligne) ; relever (s1, 7 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.

### 25/12/2026 — Sentinelle : Jardin programmé 4e C9.1, A3/A6 — relecture déclarée et validation objective (n°334, 340)

**Constat et décision.** Avec quatre choix A3, essais d'humidité/plage et banc Python 8/8, ou les cinq étiquettes A6, QCM et nuit exécutée, le texte « 99. » répété 30 fois était accepté et une rédaction concise pertinente refusée. Les seuils de longueur et le comptage de chiffres ne démontrent pas la qualité de la production. Après : trois critères de relecture A3, deux A6, texte non vide et déclaration explicite ; l'enseignant juge le fond. Les choix, seuils et essais réellement joués sont conservés (A3 4/4 + deux essais + Python 8/8 ; A6 1 QCM + au moins 4/5 étiquettes + nuit conforme). La migration conserve les textes, choix et traces, et retire uniquement l'ancienne validation non relue ; changer le texte, le code ou décocher une déclaration invalide l'activité concernée.

**Vérifié avant PR.** Banc ciblé 13/18 avant, 18/18 après ; banc de collecte, restauration et invalidation 7/7 avec DOM minimal et fonctions réelles extraites. Chrome Windows en contexte isolé : HTML avant et après exacts (SHA256 eb934113… / 54826baa…), les 12 fichiers JS/CSS nécessaires (dont Skulpt) contrôlés par SHA Git et servis depuis les copies publiques locales ; autres requêtes bloquées à cause de la connexion. Essais réels : anciens textes absurdes validés, textes concis refusés avant ; migration, relecture non cochée refusée, vrais essais A3/A6 réussis, texte concis et déclarations acceptés, sauvegarde/rechargement restaurés ; décochage ou changement de texte/programme invalide. Page complète, viewport 390 px sans débordement horizontal, aucune erreur JavaScript. Captures avant/après. Suite historique adaptée et syntaxe Node vérifiée, suite intégrale non exécutée ; médias externes, vrai appareil tactile, Firefox, terrain non testés. Aucun changement de programme, voix, film, relief, moteur ou autres séquences. Recette Pages après fusion.


### 26/12/2026 — Sentinelle : Jardin programmé 4e C9.1, A5 — vérifier les compteurs relevés et les traces du programme courant (n°334, 340)

**Avant → après.** L'atelier réellement exécuté donne 8 basculements sur les 12 mesures du tremblement avec le programme de départ, puis 0 avec le programme à deux seuils 35/45 et 2 lors de la matinée. Le film illustre une série différente (6 basculements) : il reste intact. Le contrôle ancien acceptait 99/-7, 999/-1, des décimaux et un diagnostic constitué de répétitions ; une réponse concise exacte pouvait être refusée. Désormais les deux champs exigent des entiers non négatifs exacts selon le modèle réellement utilisé, les deux traces (tremblement et matinée) doivent correspondre à la signature du programme courant, et le diagnostic non vide doit faire l'objet de deux déclarations de relecture, sans jugement automatique du fond. Les cinq choix, les essais et la progression sont conservés ; l'ancienne validation A5 est retirée sans perdre les saisies, et le changement de compteurs/texte/programme ou la relecture décochée invalide A5.

**Recette.** Banc A5 (fonctions du modèle et du vérificateur réelles, DOM et traces simulés) : 7/21 avant, 21/21 après. Vrai Chrome Windows, contexte isolé et service worker bloqué, HTML avant/après exacts SHA256 54826baae9dd203c0bb3e2fd611fb847830e059178ccfb1e173a1c81136a429a / b9bbf409c6f2ac4bb1b5cd01a40fbe13f6991027f749ef956cce4b47e8f135db ; 12 JS/CSS publics vérifiés par SHA Git sur main et servis depuis les copies locales (autres requêtes bloquées). Avant : cinq choix exacts, vrais essais, compteurs 99/-7 acceptés, diagnostic concis refusé. Après : migration/données intactes, 99/-7 refusés, 8/0 et relecture acceptés, sauvegarde/rechargement, compteur erroné et modification du seuil retirent validation, matinée manquante refusée, nouvel essai rétablit la validation, décochage ou édition du diagnostic invalident ; 390 px sans débordement, zéro erreur JS. Quatre captures. Suite historique adaptée et syntaxe Node vérifiée, suite intégrale non exécutée. Aucun test de matériel, de médias externes, de Firefox, ni de tablette physique. Un seul script sur 34 modifié, aucun nouvel ID dupliqué. Aucun film, voix, relief, ressource commune ni autre séquence modifié.

### 28/12/2026 — Sentinelle : continuité visuelle du jardin programmable

**Avant → après.** L'image précédente était lisible mais présentait le jardin sans personnes. Le nouveau cadrage reprend le même univers que le jardin connecté modernisé (4e C4.1-C4.9) : un bac, la sonde, la pompe, le boîtier, l'élève et son enseignante confrontés à la décision d'arrosage. Le fil de la sonde et les conduites sont visuellement distincts. Aucune valeur ni solution. Décor documenté, image fictive explicitement indiquée, crédits dans SOURCES_MEDIAS et légende. Original conservé.

**Recette avant fusion.** Inspection de l'avant/après et du rendu 640 px ; substitution réversible au caractère près de l'unique figure, 34 blocs script strictement identiques, 723 → 724 attributs src/href/poster/id (un src modifié, un href de crédit ajouté). Aucun exercice, film, voix, programme, QCM, synthèse ou ressource commune modifié. Pas de nouveau test fonctionnel intégral, ni de matériel ou tablette physique. Contrôle Pages après fusion.

**Point distinct à instruire lors de l'audit scientifique :** les formulations « la moitié de l'eau en vapeur » à midi dans la situation et dans la justification d) ne sont pas une proportion universelle ; préciser que les pertes dépendent des conditions et de la méthode d'arrosage. Le risque de gel en hiver est conditionnel. Ne pas modifier le scénario ou le corrigé dans ce lot d'illustration.
