# Rapport de tests — 4e_C7.5 « Le jardin qui n'arrose pas encore »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Cette page est la sortie de la dernière exécution, recopiée telle quelle —
les scripts et le jeu de réponses sont dans ce dossier, on peut tout rejouer.

```bash
node tests_4e_C7.5_sequence.mjs "$PWD/sequence_4e_C7.5_jardin-incomplet.html" 4e reponses_4e_C7.5.json
node tests_4e_C7.5_qcm.mjs      "$PWD/qcm_4e_C7.5_jardin-incomplet.html" 4e_C7.5 4e_C4.4 sequence_4e_C7.5_jardin-incomplet.html
```

---

## 1. Séquence — **39 / 39**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ aucun constituant monté au départ
✅ aucune fonction tenue au départ
✅ les quatre fonctions sont tenues — 4
✅ le courant demandé est celui attendu — Courant demandé : 800 mA sur l'alimentation externe (2000 mA)
✅ le montage juste est accepté — ✔ Le sol est à 28 %, sous le seuil de 35 % : le relais colle
✅ le verdict décrit le comportement obtenu — ✔ Le sol est à 28 %, sous le seuil de 35 % : le relais colle, la pompe tourne si
✅ « cas 1, la pompe ne part jamais » : le diagnostic est le bon — ✘ La pompe est raccordée, mais rien ne la commande. Une sortie de la carte fournit 20 mA a
✅ « cas 1, la pompe ne part jamais » : le verrou exige_relais s’ouvre
✅ « cas 2, la carte redémarre » : le diagnostic est le bon — ✘ Le montage demande 800 mA et n'en a que 500. La carte s'effondre et redémarre en boucle 
✅ « cas 2, la carte redémarre » : le verrou budget s’ouvre
✅ « cas 3, la pompe ne s'arrête plus » : le diagnostic est le bon — ✘ Aucune mesure d'humidité du sol n'arrive à la carte. Le programme compare toujours la mê
✅ « cas 3, la pompe ne s'arrête plus » : le verrou requis_hum s’ouvre
✅ le montage juste est de nouveau accepté — ✔ Le sol est à 28 %, sous le seuil de 35 % : le re
✅ verrou « monte » ouvert
✅ verrou « teste » ouvert
✅ verrou « ok » ouvert
✅ verrou « panne » ouvert
✅ verrou « cas1 » ouvert
✅ verrou « cas2 » ouvert
✅ verrou « cas3 » ouvert
✅ bandeau de durée présent — ⏱ 2 séances de 55 min
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ consigne de sécurité très basse tension présente
✅ le secteur est explicitement écarté
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ activité 0 validée (7/7) — 🎉 Activité validée — 7/7. Ouvre la correction pour comparer.
✅ activité 1 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 2 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 3 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 4 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ une réponse fausse est refusée — 🟡 2/3 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a1q2 = le module relais
✅ le montage survit au rechargement — SOCLE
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
✅ 20 questions sur 4e_C7.5 — {"4e_C7.5":20,"4e_C4.4":10}
✅ 10 questions sur 4e_C4.4 — {"4e_C7.5":20,"4e_C4.4":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 2.2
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
✅ le lien vers la séquence pointe le bon fichier — sequence_4e_C7.5_jardin-incomplet.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Ce que ces tests ont attrapé pendant la fabrication

Deux défauts, trouvés par les tests et non par relecture :

* **l'établi était écrit deux fois.** Il figurait dans chaque activité qui l'utilise, si bien que
  la page portait deux jeux d'éléments avec les mêmes identifiants. La sauvegarde n'en retenait
  qu'un — le montage de l'élève était perdu au rechargement. L'établi n'est plus écrit qu'une
  fois, et les activités suivantes y renvoient ;
* **l'établi écrasait sa propre sauvegarde.** Il appelait sa mise à jour au chargement de la
  page, donc *avant* la restauration : chaque ouverture remplaçait la sauvegarde par un établi
  vide. C'est le squelette qui restaure d'abord et met à jour ensuite.

Les deux défauts avaient le même symptôme et deux causes différentes ; aucun ne se voit à la
lecture du code.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur un montage réel** : l'établi simule. La version 🅰 le fait avec la
  carte et les modules, et ce sont les branchements observés qui font foi.
* Ils ne prouvent rien sur la **qualité des phrases rédigées** : le vérificateur compte des
  caractères. C'est écrit dans la page, à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait ce
  qu'elle annonce, pas qu'un élève apprend.

## Reprise du 04/11/2026 — la séquence passe à deux séances à onglets (vague C7 de la règle d'or n°311)

Découpage, volet « 📖 Rappel » et clôture complétée : voir la fiche pédagogique.

- `node tests_regle_311_4e_C7.5.mjs` : 16 / 16 « l'outil suit la séance » (un seul nœud ; à sa place à la séance 1 ; juste après l'en-tête à la séance 2, état gardé ; onglets et en-tête dans le premier écran à 1280 px ; retour à sa place ; rechargement ; sans JavaScript, à sa place), relais 8 / 8, banc commun **34 / 34**.
- `tests_4e_C7.5_sequence.mjs` : **41 / 41** (39 / 39 avant ; le banc ouvre la séance qui porte chaque champ, comme l'élève). Deux pas ajoutés : un montage sans pompe ne reçoit pas ✔ et l'établi dit que la pompe manque — joués sur la page d'avant la correction, ils échouent tous les deux. `tests_4e_C7.5_qcm.mjs` : **32 / 32**.
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- `banc_papier.py` : une fiche par séance (deux fiches), aucun texte pâle, aucun champ d'écran imprimé.
- Sorties inchangées : `controle_impression`, `controle_impression_papier`, `controle_verrous`, `controle_hors_ligne`,
  `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_hierarchie`, `controle_unites`,
  `controle_sigles`, `controle_navigation_seances` ; `verif_regles_audit.py` : autant de ✘ qu'avant, aucun nouveau.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle. Non fait : le lexique par séance.

## 10/11/2026 — V2 de la boucle d'audit (4e) : gabarit commun (n°306), groupes de boutons radio (n°300), grilles

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` ; mode essentiel (n°29), bandeau des tâches
(n°30), versions étayées `etayage_sequence_4e_C7.5_….json` (n°31), `aria-label` des zones de texte (n°34). Les questions
qui partagent leurs réponses se lisent en grille (`_outils/grilles_radio.py` : 1 grille(s), 6 questions) — les
réponses une fois, lettrées ; chaque question, une rangée de lettres. Les neuf menus de l'établi (`pt_*`) et le chargeur de prototype (`#cas`) sont des commandes d'interface, marqués `data-interface` avant le passage : ils restent des listes.

Les bancs n'ont pas changé de questions : shim `_groupesRadio(page)` en tête de `tests_4e_C7.5_sequence.mjs`.

Exécuté le 10/11/2026 (Chromium Playwright, session cloud) : `tests_4e_C7.5_sequence.mjs` **41 / 41** ; `tests_4e_C7.5_qcm.mjs`
**32 / 32** ; `tests_regle_311_4e_C7.5.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 4e_C7.5`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_rapports_tests`, `controle_licence` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_4e_2026-11-10/`. Non exécuté : vrai téléphone, Firefox, Safari, impression réelle.

## Révision du 15/11/2026 (ligne 43 du suivi) — replis, aération, mode mission

La piqûre de rappel du cahier des charges et le Bonus sont repliés ; 8 groupes mélangés, 4 propositions fausses allongées ; l'aération passe de 25 écarts à 0.
Le mode mission reçoit 18 pourquoi, 6 indices et une réponse de trop dans la grille (`mission_4e_C7.5.json`).

- `node tests_4e_C7.5_sequence.mjs "$PWD/sequence_4e_C7.5_jardin-incomplet.html" 4e reponses_4e_C7.5.json` : **41 / 41**.
- `node tests_4e_C7.5_qcm.mjs "$PWD/qcm_4e_C7.5_jardin-incomplet.html" 4e_C7.5 4e_C4.4 sequence_4e_C7.5_jardin-incomplet.html` : **32 / 32**.
- `node tests_regle_311_4e_C7.5.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0. `controle_impression_papier.py` : à jour.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Les chaînes sous les yeux, 15/11/2026 — l'activité 0 dans le schéma du prototype

La grille de l'activité 0 (six constituants, sept réponses lettrées) devient la chaîne à compléter commune
(`_outils/chaine_a_completer/`) : l'élève pose la fonction de chaque constituant dans son bloc. Six étiquettes, dont
STOCKER de trop ; AGIR sert deux fois. Le mode mission reçoit 30 pourquoi, case par case.

- `node tests_4e_C7.5_sequence.mjs "$PWD/sequence_4e_C7.5_jardin-incomplet.html" 4e reponses_4e_C7.5.json` : **41 / 41**
  (`reponses_4e_C7.5.json` : les réponses de l'activité 0 sont maintenant les étiquettes, ACQUÉRIR, TRAITER…).
- `node tests_regle_311_4e_C7.5.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `python3 _outils/controle_chaine_a_completer.py` : vert. `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — huit questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_4e_C7.5_sequence.mjs "$PWD/sequence_4e_C7.5_jardin-incomplet.html" 4e reponses_4e_C7.5.json` : **46 / 46**
  (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des contre-exemples,
  aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_4e_C7.5_qcm.mjs "$PWD/qcm_4e_C7.5_jardin-incomplet.html" 4e_C7.5 4e_C4.4 sequence_4e_C7.5_jardin-incomplet.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, chaque
  document un `doc_` du lot présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier`
  à jour de la séquence).
- `node tests_regle_311_4e_C7.5.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `controle_unites.py` : 0 (un pourquoi disait « 700 mA » sans le nom ; corrigé). `controle_schemas.mjs` : 0 ✘, 0 ⚠ (une
  ligne trop près du bord au premier jet, « Symptôme : … » ; réécrite « On observe : … »).
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 0 écart.
- Contrôles des QCM (banque, en-tête, effectifs, sigles, indices, cohérence, aides) : verts ; `verif_regles_audit.py`
  (n°23 : 95 minutes pour 110), `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C7.5_sequence.mjs →  46 / 46
- tests_regle_311_4e_C7.5.mjs →  ══ 4e_C7.5 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 2 notion(s) — cahier des charges, critère ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 2 verbe(s) de consigne ; 1 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 25 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **111 gras dans le fil du texte.** 95 gardés, dont 44 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **14 retirés** (le mot reste, la balise part) : « aucun des trois ne fonctionne », « Aucun élève ne manipule le secteur. », « interrupteur que la carte actionne toute seule », « refaire un cas autant de fois qu'on… », « Elles ne sont pas notées et ne… », « Complète ces deux lignes du cahier des… », « colonne par colonne », « L'établi : charge un cas, lis le… », « le même », « quatrième cas incomplet », « Un bon symptôme est celui qui permet… », « le même », « le même », « le même ».
- **4 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« verbe à l'infinitif ») ; 2 vigilances (« et », « Aucun élève ne manipule ») ; 1 verbe de consigne (« Complète »).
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

- **Ce lot** : comparer (ouverture, 11 lignes) ; identifier (ouverture, 4 lignes) ; décrire (ouverture, 3 lignes) ; relever (ouverture, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
