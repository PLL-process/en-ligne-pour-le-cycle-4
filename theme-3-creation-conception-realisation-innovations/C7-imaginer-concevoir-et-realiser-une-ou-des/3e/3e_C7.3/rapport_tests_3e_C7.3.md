# Rapport de tests — 3e_C7.3 « Le boîtier de la station »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Cette page est la sortie de la dernière exécution, recopiée telle quelle —
les scripts et le jeu de réponses sont dans ce dossier, on peut tout rejouer.

```bash
node tests_3e_C7.3_sequence.mjs "$PWD/sequence_3e_C7.3_boitier-de-la-station.html" 3e reponses_3e_C7.3.json
node tests_3e_C7.3_qcm.mjs      "$PWD/qcm_3e_C7.3_boitier-de-la-station.html" 3e_C7.3 3e_C4.2 sequence_3e_C7.3_boitier-de-la-station.html
```

---

## 1. Séquence — **68 / 68**

Rejoué le 24/10/2026 après le redécoupage en **quatre séances de 55 min** (une heure de cours par semaine) : le banc vérifie désormais le bandeau « 4 séances de 55 min », les quatre en-têtes de séance, les minutes de chaque séance (50, 50, 35, 25 — chacune au plus 55, total 160, plus les 10 min de service), le bouton de fin de chaque séance, les liens du haut de page, la vérification de la première partie de l'activité 1, la relecture d'une sauvegarde faite avec l'ancien découpage, et, à 390 px, l'absence de défilement horizontal, chaque séance atteinte, le passage d'une séance à la suivante et la reprise après rechargement.

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ aucun verrou ouvert à l’ouverture de la page
✅ un seul établi dans la page
✅ aucun identifiant en double
✅ les seuils sont écrits à la française — 30 10 5 60 1,2
✅ « le cahier des charges tel qu'il est écrit » : 0 retenu(s) — lu 0
✅ « le cahier des charges tel qu'il est écrit » : ce sont les bons
✅ « le cahier des charges tel qu'il est écrit » : le verdict le dit — Aucun matériau ne tient ce cahier des charges. Ce n'est pas une panne du banc : 
✅ « le cahier des charges tel qu'il est écrit » : le verrou zero s’ouvre
✅ « sortie A — tenue au sel 5 → 4 » : 1 retenu(s) — lu 1
✅ « sortie A — tenue au sel 5 → 4 » : ce sont les bons — Aluminium anodisé
✅ « sortie A — tenue au sel 5 → 4 » : le moins cher est 2,90 € — 2,90 €
✅ « sortie A — tenue au sel 5 → 4 » : le verrou unSeul s’ouvre
✅ « sortie B — masse 1,2 → 1,4 kg » : 1 retenu(s) — lu 1
✅ « sortie B — masse 1,2 → 1,4 kg » : ce sont les bons — Acier inoxydable 316 (dit « marine »)
✅ « sortie B — masse 1,2 → 1,4 kg » : le moins cher est 8,58 € — 8,58 €
✅ « sortie B — masse 1,2 → 1,4 kg » : le verrou unSeul s’ouvre
✅ « sortie C — tenue au soleil 10 → 5 ans » : 3 retenu(s) — lu 3
✅ « sortie C — tenue au soleil 10 → 5 ans » : ce sont les bons — PETG (filament d'impression 3D technique) · PVC rigide (stabilisé anti-UV) · Polypropylène
✅ « sortie C — tenue au soleil 10 → 5 ans » : le moins cher est 1,27 € — 1,27 €
✅ « sortie C — tenue au soleil 10 → 5 ans » : le verdict le dit — 3 candidats tiennent : PETG (filament d'impression 3D technique) (12,74 €) · PVC
✅ bandeau de durée présent — ⏱ 4 séances de 55 min
✅ le bandeau annonce plus de temps que les activités n’en demandent — 220 contre 160
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ consigne de sécurité d’atelier présente
✅ le secteur est explicitement écarté
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ la formulation officielle est recopiée — Choisir un matériau constitutif d’un obj
✅ activité 0 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 1 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 2 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 3 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 4 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ le verrou fermé refuse la validation — 🔒 Amène d'abord le banc à retenir EXACTEMENT UN matériau, e
✅ une réponse fausse est refusée — 🟡 5/6 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a3j = Je retiens ce matériau parce qu'il tient toutes les exigences écrites du cahier des charges, et parce que le critère que j'ajoute pour trancher entre les derniers candidats est le coût sur la durée que nous avons fixée, et non le prix d'achat. Je dis aussi ce que ce choix engage ailleurs dans le projet, et qui en porte la charge. Je retiens ce matériau parce qu'il tient toutes les exigences écrites du cahier des charges, et parce que le critère que j'ajoute pour trancher entre les derniers candidats est le coût sur la durée que nous avons fixée, et non le prix d'achat. Je dis aussi ce que ce choix engage ailleurs dans le projet, et qui en porte la charge.
✅ les seuils du banc survivent au rechargement — 5
✅ les verrous survivent au rechargement
✅ le tableau est reconstruit au rechargement
✅ le bandeau annonce « 4 séances de 55 min » — ⏱ 4 séances de 55 min
✅ activités + 10 min de service (lancement, transitions, bilan) tiennent dans les séances annoncées — 160 + 10 pour 4 × 55 = 220
✅ 4 en-têtes de séance, dans l’ordre — seance-1 seance-2 seance-3 seance-4
✅ séance 1 : 50 min d’activités annoncées, au plus 55 — 25 + 25 = 50
✅ séance 1 : finit par le bouton vers la séance 2 — #seance-2
✅ séance 2 : 50 min d’activités annoncées, au plus 55 — 10 + 40 = 50
✅ séance 2 : finit par le bouton vers la séance 3 — #seance-3
✅ séance 3 : 35 min d’activités annoncées, au plus 55 — 35 = 35
✅ séance 3 : finit par le bouton vers la séance 4 — #seance-4
✅ séance 4 : 25 min d’activités annoncées, au plus 55 — 25 = 25
✅ la somme des séances égale les activités annoncées (160 min)
✅ la clôture (Bonus, puis QCM) est dans la dernière séance seulement
✅ le haut de page mène à chaque séance — #seance-1 #seance-2 #seance-3 #seance-4
✅ activité 1a (première partie) validée seule (4/4) — 🎉 Première partie validée — 4/4. La suite de l'activité, et
✅ une sauvegarde de l’ancien découpage se relit sans erreur
✅ à 390 px : aucun défilement horizontal
✅ à 390 px : le lien du haut atteint la séance 1
✅ à 390 px : le lien du haut atteint la séance 2
✅ à 390 px : le lien du haut atteint la séance 3
✅ à 390 px : le lien du haut atteint la séance 4
✅ à 390 px : « ➡ Séance 2 » mène à son en-tête
✅ à 390 px : « ➡ Séance 3 » mène à son en-tête
✅ à 390 px : « ➡ Séance 4 » mène à son en-tête
✅ à 390 px : après rechargement, la page reste sur la séance 4
✅ à 390 px : zéro erreur JS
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
✅ 20 questions sur 3e_C7.3 — {"3e_C7.3":20,"3e_C4.2":10}
✅ 10 questions sur 3e_C4.2 — {"3e_C7.3":20,"3e_C4.2":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 1.7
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
✅ le lien vers la séquence pointe le bon fichier — sequence_3e_C7.3_boitier-de-la-station.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Ce que ces tests ont attrapé pendant la fabrication

* **un verrou expérientiel s'ouvrait tout seul.** Le boîtier ne retient aucun matériau tel
  que le cahier des charges est écrit : le drapeau « l'élève a vu zéro candidat » se posait donc
  au chargement de la page, avant tout geste. Le banc distingue maintenant une mise à jour venue
  d'une action et une mise à jour venue de l'ouverture — et un test vérifie qu'aucun verrou
  n'est ouvert à l'arrivée ;
* **les masses s'affichaient au dixième de kilo.** 0,545 kg de PVC et 0,557 kg d'aluminium
  devenaient « 0,5 » et « 0,6 » : la page affichait le contraire de ce qu'elle démontre. La
  précision se règle désormais sur l'ordre de grandeur de l'objet.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur les valeurs elles-mêmes**. Elles sont cohérentes entre elles et
  calculées par `materiaux.py` ; ce sont des ordres de grandeur, pas des fiches fournisseurs.
  La version 🅰 les remplace par des mesures ou des devis réels, et l'écart se commente.
* Ils ne prouvent rien sur la **qualité des phrases rédigées** : le vérificateur compte des
  caractères. C'est écrit dans la page, à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait ce
  qu'elle annonce, pas qu'un élève apprend.

## Reprise du 04/11/2026 — les séances passent à onglets (vague de la règle d'or n°311)

Découpage gardé (activité 0 et activité 1a | activité 1b et activité 2 | activité 3 | REFAIRE, puis la clôture) ; ouverture repliée dans le volet « 📖 Rappel » dès la séance 2. Voir la fiche pédagogique.

- `node tests_regle_311_3e_C7.3.mjs` : l'outil suit la séance 19 / 19, ligne de sécurité 2 / 2, relais 8 / 8, banc commun **34 / 34**.
- `tests_3e_C7.3_sequence.mjs` : **68 / 68**, comme avant (63 / 68 une fois sous charge avant la vague, 68 / 68 au second passage) ; le banc ouvre l'onglet avant d'agir, prend les liens « Aller à » à la séance 1 et va de séance en séance depuis la première. `tests_3e_C7.3_qcm.mjs` : 32 / 32.

Contrôles du dépôt, sur ce dossier ou sur tout le dépôt : `controle_squelette` 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement ; `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`, `controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_navigation_seances`, `controle_hierarchie`, `controle_unites`, `controle_sigles`, `controle_impression_papier` : verts. `banc_papier.py` : une séance par fiche, 0 texte pâle, 0 champ d'écran imprimé. `verif_regles_audit.py` : les mêmes ✘ qu'avant, hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 08/11/2026 — V2 de la boucle d'audit : gabarit commun (n°306) et groupes de boutons radio (n°300)

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` qui porte sa valeur ; bouton « mode essentiel »
(n°29), bandeau des tâches (n°30), versions étayées `etayage_sequence_3e_C7.3_….json` (n°31), `aria-label` sur les zones de
texte (n°34). Les listes d'interface (`data-interface` : commandes du simulateur, ports de l'établi) restent des menus.

Les bancs n'ont pas changé de questions : un shim `_groupesRadio(page)` en tête de `tests_3e_C7.3_sequence.mjs` fait
porter `selectOption` / `fill` / `inputValue` sur le groupe (valeur ou libellé, `{index}` accepté), comme sur l'ancienne
liste.

Exécuté le 08/11/2026 (Chromium Playwright, session cloud) : `tests_3e_C7.3_sequence.mjs` **68 / 68** ; `tests_3e_C7.3_qcm.mjs`
**32 / 32** ; `tests_regle_311_3e_C7.3.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** sur la page ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 3e_C7.3`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_verrous`, `controle_rapports_tests` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_3e_2026-11-08/`. Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 14/11/2026 — Révision des trois thèmes (ligne 32 du suivi)

Les questions qui partagent leurs réponses (le verdict des quatre matériaux, les trois sorties) sont rangées en grilles
lettrées (`grilles_radio.py`) ; les autres groupes mélangent leurs propositions (`melanger_propositions.py` : la bonne
réponse était 9 fois sur 14 la première). Le pourquoi de chaque erreur est posé pour le mode mission
(`mission_3e_C7.3.json`, 27 pourquoi, 7 indices). La piqûre de rappel du cahier des charges se replie (générateur
`donnees_rappel_cdc.py`, option `replie`).

Le banc de la séquence échouait sur `main` à 67 / 68 depuis l'étape 2 de l'audit externe (commit 5430743) : la page ne dit
plus « validée » pour une réponse libre (activité 4), elle dit qu'elle l'a enregistrée et qu'elle n'est pas corrigée
automatiquement. Le banc suit maintenant la page.

```
node tests_3e_C7.3_sequence.mjs "$PWD/sequence_3e_C7.3_boitier-de-la-station.html" 3e reponses_3e_C7.3.json   →  68 / 68
node tests_3e_C7.3_qcm.mjs "$PWD/qcm_3e_C7.3_boitier-de-la-station.html" 3e_C7.3 3e_C4.2 sequence_3e_C7.3_boitier-de-la-station.html   →  32 / 32
node tests_regle_311_3e_C7.3.mjs   →  34 / 34
```


## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_3e_C7.3_sequence.mjs "$PWD/sequence_3e_C7.3_boitier-de-la-station.html" 3e reponses_3e_C7.3.json` : **73 / 73**
  (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des contre-exemples,
  aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_3e_C7.3_qcm.mjs "$PWD/qcm_3e_C7.3_boitier-de-la-station.html" 3e_C7.3 3e_C4.2 sequence_3e_C7.3_boitier-de-la-station.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, le document
  présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier` à jour de `materiaux.py`).
- `node tests_regle_311_3e_C7.3.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (E1, D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 0 écart. `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; le
  document regardé à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides) : verts ;
  `verif_regles_audit.py`, `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`,
  `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C7.3_sequence.mjs (page, 3e, reponses_3e_C7.3.json) → 73 / 73
- tests_regle_311_3e_C7.3.mjs → ══ 3e_C7.3 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 2 notion(s) — cahier des charges, critère ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 1 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 29 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script). Banc(s) rouge(s) avant aussi : tests_3e_C7.3_qcm.mjs .

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **148 gras dans le fil du texte.** 123 gardés, dont 63 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **21 retirés** (le mot reste, la balise part) : « personne », « Aucun ne passe. », « chlorure d'hydrogène », « très basse tension », « secteur », « déplacer un seuil », « Elles ne sont pas notées et ne… », « Complète ces deux lignes du cahier des… », « colonne par colonne », « extérieures », « deux », « Le banc des matériaux : six candidats,… », « retirer », « un seul seuil déplacé à la fois », « et de son procédé de mise en… », « le même », « le même », « avant », « le même », « le même », « le même ».
- **6 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« verbe à l'infinitif ») ; 4 vigilances (« qu'un seul », « et », « aucune », « un seul seuil ») ; 1 verbe de consigne (« Complète »).
- **Vocabulaire** : « verbe à l'infinitif ». Lexique régénéré.
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.
- **Déjà rouge avant la passe, même résultat : tests_3e_C7.3_qcm.mjs.** Ces contrôles ont été rejoués sur la page d'avant : même résultat, le tri n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 (soir) — Une réponse de QCM remise à la longueur des autres

- QCM, « Impression et couches » : une mauvaise réponse complétée (« …toujours la plus fragile des deux »), pour que la bonne ne
  se détache plus. Ordre et bonne réponse inchangés.
- `tests_3e_C7.3_qcm.mjs` : 35 / 35 (il était rouge sur ce point). Séquence 73 / 73, n°311 34 / 34.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 10 lignes) ; décrire (s4, 2 lignes) ; relever (s2, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.

## 28/12/2026 — modernisation de la situation déclenchante (Sentinelle)
Avant : carte nue sur une plage visuelle générique. Après : composants et fils nettement visibles sur mât provisoire, arrière-plan de collège inspiré de la référence photographique 2015. L'image n'est ni un document réel ni un plan de montage. Original conservé. Uniquement figure, PNG, sources et ce rapport.
Contrôles prépublication : fichier PNG décodé, comparaison visuelle 1536 × 1024 et aperçu 640 px ; substitution inverse de la figure restitue le HTML initial exactement ; 23 scripts identiques, attributs src/href/poster/id 292 → 293 (un remplacement src et un lien de crédit). Aucune intervention sur activités, schémas scientifiques, voix, films, QCM. SHA256 PNG : `8ff731a8e101ce5e5a33cc2aced006b512531d9260218fb968960f4e9fc0d252`.
Vigilance distincte hors périmètre : récit « fixer d'une main en haut d'une échelle » à revoir dans un audit de sécurité ; la situation n'est pas une procédure de travail en hauteur, aucune manipulation proposée. Le visuel n'établit pas une tenue au vent ou aux embruns. Les tests de garde, déploiement et lecture navigateur sont vérifiés après PR et consignés dans le relais ; pas de test physique.
