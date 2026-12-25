# Rapport de tests — 4e_C7.4 « De quoi vit le jardin connecté »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Les scripts sont dans ce dossier : on peut les rejouer, et cette page est la
sortie de la dernière exécution, recopiée telle quelle.


> **Correction du 31/08/2026 — le verrou expérientiel s'ouvrait en partie au chargement.**
> `_outils/controle_verrous.mjs`, écrit ce jour-là, ouvre chaque séquence du dépôt dans un
> navigateur **neuf** et lit `window.__exp` juste après le chargement. Cette page en portait
> déjà `stock` et la source sélectionnée par défaut dans `src` **avant tout geste** : la fonction d'affichage du banc était appelée à
> l'initialisation, et elle enregistrait ce qu'elle affichait. Le verrou « les cinq sources » n'en réclamait donc plus que quatre. La fonction ne trace plus que
> sur un geste ; vérifié après correction : `__exp` est **vide** à l'ouverture, et le verrou
> s'ouvre normalement dès les manipulations réelles (règles d'or n°226 et n°265).

> **Mise à jour du 30/10/2026 — le jardin est à New York.** Le banc comptait l'ensoleillement de
> la Martinique (5,3 heures équivalent plein soleil par jour) ; il compte désormais celui de New
> York, **4,5 heures** en moyenne annuelle pour un panneau fixe incliné de 20° plein sud (NREL,
> PVWatts v8). Le panneau 1 W récolte **3,2 Wh** par jour au lieu de 3,7 et il manque
> **2,67 Wh** chaque jour au lieu de 2,17 ; le panneau 2 W en récolte 6,3 et tient les 5,87 Wh, de
> peu. Les deux suites ont été rejouées : les sorties ci-dessous sont celles du 30/10/2026.
```bash
node tests_4e_C7.4_sequence.mjs "$PWD/sequence_4e_C7.4_energie-du-jardin.html" 4e reponses_4e_C7.4.json
node tests_4e_C7.4_qcm.mjs      "$PWD/qcm_4e_C7.4_energie-du-jardin.html" 4e_C7.4 4e_C3.1 sequence_4e_C7.4_energie-du-jardin.html
python3 energie.py          # recalcule toutes les valeurs du banc
```

---

## 1. Séquence — **35 / 35**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ le total du jour est juste — 5,87 Wh
✅ autant de lignes que de consommateurs — 7
✅ pile 9 V : énergie stockée 4,95 Wh — 4,95 Wh
✅ pile 9 V : rendement 56 % (5 V ÷ 9 V) — 56 %
✅ pile 9 V : énergie utile 2,8 Wh — 2,8 Wh
✅ pile 9 V : autonomie annoncée — 🔋 Autonomie : 11 heures  (2,8 Wh utiles ÷ 5,87 Wh par jour)
✅ 4 AA : rendement 83 % (5 V ÷ 6 V) — 83 %
✅ accu : énergie utile 9,4 Wh — 9,4 Wh
✅ secteur : autonomie illimitée — ⚡ Autonomie illimitée — tant qu'il y a du réseau.
✅ panneau : le verdict raisonne en Wh PAR JOUR — 3,2 Wh PAR JOUR
✅ panneau 1 W : il ne suffit pas — ☁ Il récolte 3,2 Wh par jour pour 5,87 consommés : il NE SUFFIT PAS. Il en manque 2,67 Wh chaqu
✅ éteindre la carte fait chuter le total — 5,87 Wh → 0,47 Wh
✅ la ligne éteinte est barrée
✅ la barre donne la part exacte de la carte — 91.9801
✅ verrou des cinq sources ouvert
✅ verrou « un consommateur éteint » ouvert
✅ bandeau de durée présent — ⏱ 2 séances de 55 min
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ encadré de sécurité TBT présent
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ verrou compare ouvert après les gestes exigés
✅ activité 0 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 1 validée (9/9) — 🎉 Activité validée — 9/9. Ouvre la correction pour comparer.
✅ activité 2 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 3 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 4 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 5 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ un relevé approximatif est refusé (100) — 🟡 5/6 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a2piles = 131
✅ les verrous survivent au rechargement
```

## 2. QCM — **32 / 32**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ 30 questions — 30
✅ 4 options par question
✅ 3 réfutations par question
✅ la bonne réponse n’a pas de réfutation
✅ tous les champs du gabarit remplis
✅ aucune image héritée du lot voisin
✅ 30 notions distinctes — 30
✅ 20 questions sur 4e_C7.4 — {"4e_C7.4":20,"4e_C3.1":10}
✅ 10 questions sur 4e_C3.1 — {"4e_C7.4":20,"4e_C3.1":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 1.9
✅ une bonne réponse est déclarée correcte
✅ la correction déplie les trois réfutations
✅ la correction porte un « À retenir »
✅ une mauvaise réponse est déclarée incorrecte
✅ valider sans réponse n’ouvre aucune boîte modale
✅ valider sans réponse annonce et ne valide pas encore — Tu n'as choisi aucune réponse : elle comptera comme non répondue. — clique une seconde fois pour confirmer.
✅ le second clic valide bien
✅ « recommencer » n’ouvre aucune boîte modale
✅ « recommencer » demande confirmation sans rien effacer — 30
✅ le second clic remet bien à zéro — 0
✅ le mode « marquées » vide n’ouvre aucune boîte modale
✅ il affiche un bandeau à la place — Aucune question marquée « à revoir ». Utilise le bouton 🔖 sur une question.
✅ 30 bonnes réponses donnent 100 % — 100 %
✅ la note affichée est 20/20 — 20,0 /20
✅ le lien vers la séquence pointe le bon fichier — sequence_4e_C7.4_energie-du-jardin.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Les valeurs du banc — recalculées, pas recopiées

Consommation du montage : **5,87 Wh par jour**.

```
5.87 Wh/jour
   Carte Arduino UNO                45 mA ×     24 h =  5.400 Wh  (92.0 %)
   Capteur d'humidité du sol         2 mA ×     24 h =  0.240 Wh  ( 4.1 %)
   Écran LCD RGB                    40 mA ×      1 h =  0.200 Wh  ( 3.4 %)
   Pompe immergée 5 V              300 mA × 0.0167 h =  0.025 Wh  ( 0.4 %)
   Module relais                    70 mA × 0.0167 h =  0.006 Wh  ( 0.1 %)
   autonomies :
      Pile 9 V alcaline                  0.48 jour(s) = 11 h
      4 piles AA alcalines               2.13 jour(s) = 51 h
      Accu Li-ion 18650 rechargeable     1.60 jour(s) = 38 h
      Secteur — adaptateur USB scellé    illimitée tant qu'il y a du réseau
      Panneau solaire 1 W crête + accu   NE SUFFIT PAS (3.2 Wh récoltés pour 5.87 consommés)
```

Le rendement d'un régulateur linéaire vaut V<sub>sortie</sub> ÷ V<sub>entrée</sub> : 56 % pour
la pile 9 V, 83 % pour les quatre piles AA. Ce n'est pas un réglage, c'est de la physique.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur le matériel réel** : le banc calcule à partir de valeurs
  constructeur usuelles. La version 🅰 mesure au multimètre, et ce sont ces mesures qui font foi.
* Ils ne prouvent rien sur la **qualité des justifications rédigées** : le vérificateur compte
  des caractères et des lignes. C'est écrit dans la page, à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait ce
  qu'elle annonce, pas qu'un élève apprend.

## Reprise du 04/11/2026 — la séquence passe à deux séances à onglets (vague C7 de la règle d'or n°311)

Découpage, volet « 📖 Rappel » et clôture complétée : voir la fiche pédagogique.

- `node tests_regle_311_4e_C7.4.mjs` : 16 / 16 « l'outil suit la séance » (un seul nœud ; à sa place à la séance 1 ; juste après l'en-tête à la séance 2, état gardé ; onglets et en-tête dans le premier écran à 1280 px ; retour à sa place ; rechargement ; sans JavaScript, à sa place), relais 8 / 8, banc commun **34 / 34**.
- `tests_4e_C7.4_sequence.mjs` : **35 / 35**, avant comme après (le banc ouvre la séance qui porte chaque champ, comme l'élève) ; `tests_4e_C7.4_qcm.mjs` : **32 / 32**.
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- `banc_papier.py` : une fiche par séance (deux fiches), aucun texte pâle, aucun champ d'écran imprimé.
- Sorties inchangées : `controle_impression`, `controle_impression_papier`, `controle_verrous`, `controle_hors_ligne`,
  `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_hierarchie`, `controle_unites`,
  `controle_sigles`, `controle_navigation_seances` ; `verif_regles_audit.py` : autant de ✘ qu'avant, aucun nouveau.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle. Non fait : le lexique par séance.

## 10/11/2026 — V2 de la boucle d'audit (4e) : gabarit commun (n°306), groupes de boutons radio (n°300), grilles

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` ; mode essentiel (n°29), bandeau des tâches
(n°30), versions étayées `etayage_sequence_4e_C7.4_….json` (n°31), `aria-label` des zones de texte (n°34). Les questions
qui partagent leurs réponses se lisent en grille (`_outils/grilles_radio.py` : 1 grille(s), 5 questions) — les
réponses une fois, lettrées ; chaque question, une rangée de lettres. Le lien de la licence (pied de page, #616) restait au bleu par défaut du navigateur (2,03:1) : la règle `a,a:where(:visited){color:#9ecbff}` des pages sœurs est posée (n°303).

Les bancs n'ont pas changé de questions : shim `_groupesRadio(page)` en tête de `tests_4e_C7.4_sequence.mjs`.

Exécuté le 10/11/2026 (Chromium Playwright, session cloud) : `tests_4e_C7.4_sequence.mjs` **35 / 35** ; `tests_4e_C7.4_qcm.mjs`
**32 / 32** ; `tests_regle_311_4e_C7.4.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 4e_C7.4`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_rapports_tests`, `controle_licence` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_4e_2026-11-10/`. Non exécuté : vrai téléphone, Firefox, Safari, impression réelle.

## Révision du 15/11/2026 (ligne 42 du suivi) — places, aération, mode mission

10 groupes mélangés ; les réponses chiffrées vont dans l'ordre croissant ; trois propositions fausses s'allongent ; la note
des sources du banc et le Bonus se replient ; l'aération passe de 23 écarts à 0. Le mode mission reçoit 29 pourquoi,
5 indices et une réponse de trop dans la grille (`mission_4e_C7.4.json`).

- `node tests_4e_C7.4_sequence.mjs "$PWD/sequence_4e_C7.4_energie-du-jardin.html" 4e reponses_4e_C7.4.json` : **35 / 35**.
- `node tests_4e_C7.4_qcm.mjs "$PWD/qcm_4e_C7.4_energie-du-jardin.html" 4e_C7.4 4e_C3.1 sequence_4e_C7.4_energie-du-jardin.html` : **32 / 32**.
- `node tests_regle_311_4e_C7.4.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0. `controle_impression_papier.py` : à jour.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_4e_C7.4_sequence.mjs "$PWD/sequence_4e_C7.4_energie-du-jardin.html" 4e reponses_4e_C7.4.json` : **40 / 40**
  (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des contre-exemples,
  aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement). Au premier essai, 39 / 40 : la réponse type
  écrivait « Critère 1 », « Critère 2 », que le banc comptait comme critères de correction ; elle dit « Premier critère ».
- `node tests_4e_C7.4_qcm.mjs "$PWD/qcm_4e_C7.4_energie-du-jardin.html" 4e_C7.4 4e_C3.1 sequence_4e_C7.4_energie-du-jardin.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, chaque
  document un `doc_` du lot présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier`
  à jour de `energie.py`).
- `node tests_regle_311_4e_C7.4.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 0 écart. `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; les
  deux documents regardés à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides) : verts ;
  `verif_regles_audit.py`, `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C7.4_sequence.mjs →  40 / 40
- tests_regle_311_4e_C7.4.mjs →  ══ 4e_C7.4 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 7 notion(s) — autonomie, critère, pile, secteur, très basse tension, veille profonde, énergie ; 4 vigilance(s) ; 1 lien(s) logique(s) ; 2 verbe(s) de consigne ; 4 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 29 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **115 gras dans le fil du texte.** 94 gardés, dont 59 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **21 retirés** (le mot reste, la balise part) : « au fond de la cour », « vacances d'été », « interrupteur que la carte actionne toute seule », « c'est l'adaptateur USB fermé », « Côté élève, il n'y a que du… », « Elles ne sont pas notées et ne… », « éteinte », « Éteins la pompe. Puis rallume-la et éteins… », « ici, pour ce jardin-là », « le même », « toutes les lignes rallumées », « C'est ça, comparer. », « le même », « à condition de dire le prix de… », « le même », « sur le toit-terrasse de l'annexe », « Ta grille de comparaison change-t-elle ? Et… », « le même », « le même », « le même », « le même ».
- **3 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 vigilances (« jamais la prise », « que du 5 V ») ; 1 verbe de consigne (« Éteins »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 26 lignes) ; identifier (ouverture, 2 lignes) ; décrire (ouverture, 6 lignes) ; relever (ouverture, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
