# Rapport de tests — 3e_C8.2 « Le mât de la station »

> **Révision du 15/11/2026.** Propositions fausses allongées (la bonne réponse se devinait à sa longueur), places changées, grille avec une réponse de trop, piqûre de rappel et Bonus repliés, aération. Bancs : séquence **44 / 44** (43 / 44 avant : la réponse libre du REFAIRE n'est plus « validée », le banc suit la page), QCM **32 / 32**, n°311 **34 / 34**. Mode mission (`banc_generique.mjs`) : 41 écrans, 42 / 42 pourquoi, aucun refus.

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot
tels qu'ils sont livrés. Les deux scripts sont dans ce dossier : on peut les rejouer.

```bash
node tests_3e_C8.2_sequence.mjs "$PWD/sequence_3e_C8.2_mat-de-la-station.html"
node tests_3e_C8.2_qcm.mjs      "$PWD/qcm_3e_C8.2_mat-de-la-station.html"
python3 profils_3e_C8.2.py      # recalcule toutes les valeurs du banc
```

---

## 1. Séquence — **44 / 44**

Dernière exécution : 25/10/2026, après le redécoupage en **4 séances de 55 min** (décision de
Pascal du 24/10/2026 : une heure de cours par semaine). Les 32 tests d'avant sont gardés ; le
n°21 lit désormais « 4 séances de 55 min », et douze tests s'ajoutent (tableau « Séances de 55 min »
ci-dessous).

### Chargement
| # | Test | Résultat |
|---|---|---|
| 1 | charge sans erreur JS | ✅ |
| 2 | aucune requête réseau échouée (page 100 % hors ligne) | ✅ |
| 3 | aucune boîte modale | ✅ |

### Le banc de flexion
| # | Test | Mesuré |
|---|---|---|
| 4 | à 100 N, la flèche du tube alu vaut 31,0 mm | `31,0` |
| 5 | le banc signale la charge d'essai atteinte | ✅ |
| 6 | le tube alu casse au pied | `CASSÉ AU PIED` |
| 7 | la rupture annonce 467 N | ✅ |
| 26 | le tracé du mât se courbe sous la charge | le `d` du path change |
| 27 | le tracé se rompt au pied (deux tronçons) | `M80,230 L80,208 M91,213 L198,229` |
| 28 | le point de rupture est marqué | rayon > 0 |

### Le banc de traction
| # | Test | Mesuré |
|---|---|---|
| 12 | les pas passent en kN au changement de mode | `+ 25 kN` |
| 13 | verrou des 5 profilés rompus en traction ouvert | ✅ |

### Verrous expérientiels
| # | Test | Résultat |
|---|---|---|
| 8 | l'activité 0 refuse de se valider tant que 3 profilés ne sont pas cassés | 🔒 |
| 9 | `__exp.flex3` s'ouvre à 3 ruptures en flexion | ✅ |
| 10 | `__exp.flex5` s'ouvre à 5 ruptures en flexion | ✅ |
| 13 | `__exp.trac5` s'ouvre à 5 ruptures en traction | ✅ |

### Vérificateurs — et ce qu'ils refusent
| # | Test | Mesuré |
|---|---|---|
| 11 | activité 0 validée | `2/2` |
| 14 | activité 1 validée avec les 5 relevés de traction justes | `9/9` |
| 15 | **un relevé approximatif est refusé** (84 au lieu de 84,2) | `8/9` |
| 16 | activité 2 validée | `7/7` |
| 17 | **un seuil faux est refusé** (500 au lieu de 300) | `6/7` |
| 18 | activité 3 validée avec les 10 relevés justes | `10/10` |
| 19 | **une flèche arrondie est refusée** (41 au lieu de 41,1) | `9/10` |
| 29 | activité 4 validée — 5 angles morts associés | `5/5` |
| 24 | activité 5 validée | `4/4` |
| 25 | réinvestissement validé | `1/1` |

Les trois tests en gras sont ceux qui comptent : ils prouvent qu'un chiffre **recopié à peu
près** est rejeté. C'est le cœur du code — on évalue la mise en œuvre, pas la capacité à
retrouver un ordre de grandeur.

### Structure de la page
| # | Test | Mesuré |
|---|---|---|
| 20 | les cinq listes de l'activité 4 offrent les mêmes 5 angles morts | 5 listes × 6 options |
| 21 | bandeau de durée : 4 séances de 55 min | `⏱ 4 séances de 55 min` |
| 22 | **un seul** bouton de QCM | `1` |
| 23 | hypothèse d'entrée présente | `#hyp` |
| 30 | grille de relecture du binôme : 7 critères | `7` |

### Séances de 55 min (24/10/2026)
| # | Test | Mesuré |
|---|---|---|
| 33 | 4 en-têtes de séance, dans l'ordre | `seance-1, seance-2, seance-3, seance-4` |
| 34 | chaque séance tient dans ses 55 min d'activités annoncées | `40 · 35 · 50 · 35` |
| 35 | le temps total des activités est conservé | `160` |
| 36 | chaque activité est dans sa séance | `0+1 · 2 · 3+4 · 5+REFAIRE` |
| 37 | la clôture suit la dernière séance : synthèse → Bonus → Bilan → QCM | ordre des titres dans la page |
| 38 | chaque séance (sauf la dernière) mène explicitement à la suivante | `#seance-2, #seance-3, #seance-4` |
| 39 | le haut de page mène à chacune des séances | 4 liens |
| 40 | la séance 3 renvoie au protocole rédigé et au banc | `#a2proto`, `#banc` |
| 41–43 | chaque bouton « ➡ Séance N » amène à son en-tête, sous la barre du haut | `60 px` |

### Persistance
| # | Test | Mesuré |
|---|---|---|
| 31 | les relevés survivent au rechargement | `467` |
| 32 | les verrous survivent au rechargement | `flex5` toujours ouvert |
| 44 | une sauvegarde faite avec l'ancien découpage se relit sans erreur | même clé, même forme `{inputs, exp, flex, trac}` ; `a2q4 = 300`, `flex3` ouvert |

---

## 2. QCM — **32 / 32**

### La banque
| # | Test | Mesuré |
|---|---|---|
| 3 | 30 questions | `30` |
| 4 | 4 options par question | ✅ |
| 5 | 3 réfutations par question | ✅ |
| 6 | la bonne réponse n'a pas de réfutation (`d[r] === ""`) | ✅ |
| 7 | tous les champs du gabarit remplis (`q`, `expl`, `ex`, `err`, `ret`) | ✅ |
| 8 | aucune image héritée du lot voisin | ✅ |
| 9 | 30 notions distinctes | `30` |

### Échantillonnage des compétences
| # | Test | Mesuré |
|---|---|---|
| 10 | 20 questions sur 3e_C8.2 | `20` |
| 11 | 10 questions sur 3e_C3.4 | `10` |
| 12 | les deux codes dépassent le seuil de 5 questions évaluables | ✅ |
| 13 | bonnes réponses réparties sur les 4 positions | `8/7/7/8` |

### Le biais de longueur
| # | Test | Mesuré |
|---|---|---|
| 14 | aucune bonne réponse détachée de plus de 8 caractères | `0` sur 30 |
| 15 | écart moyen de longueur de la bonne réponse | **+1,7 caractère** |

Surveillé **dès l'écriture**, comme pour le lot 5e : une seule question a dû être resserrée
avant la première génération (« ce que reconnaît le coefficient de sécurité », 49 → 46
caractères), et le contrôle du script a refusé de livrer tant qu'elle ne l'était pas.

### Le parcours réel
| # | Test | Mesuré |
|---|---|---|
| 16 | une bonne réponse est déclarée correcte | `✔ Correct` |
| 17 | la correction déplie les trois réfutations | `3` |
| 18 | la correction porte un « À retenir » | ✅ |
| 19 | une mauvaise réponse est déclarée incorrecte | `✘ Incorrect` |
| 28 | 30 bonnes réponses donnent 100 % | `100 %` |
| 29 | la note affichée est 20/20 | `20,0 /20` |
| 30 | le lien vers la séquence pointe le bon fichier | ✅ |
| 31 | la progression survit au rechargement | `30` répondues |

### Règle d'or n°188 — une page d'élève ne s'arrête pas pour parler
| # | Test | Mesuré |
|---|---|---|
| 26 | le mode « marquées » vide n'ouvre **aucune** boîte modale | `0` |
| 27 | il affiche un bandeau `aria-live` à la place | texte lu dans `#savedNote` |
| 32 | aucune boîte modale sur tout le parcours | `0` |

Le gabarit hérité du lot 4e_C8.1 ouvrait **trois** `alert()`. Le script de génération les
compte, refuse de continuer s'il n'en trouve pas exactement trois, et les remplace par le
bandeau `#savedNote`, qui portait déjà `role="status"` et `aria-live="polite"`.

#### Ce que cette section affirmait à tort — corrigé le 29/08/2026

Le même gabarit ouvre aussi **deux boîtes de confirmation** : valider une question sans avoir
choisi de réponse, et « Recommencer ». Elles n'avaient jamais été comptées, parce que la règle
n°188 avait été appliquée au seul mot `alert`. Le test n°26 ci-dessus — « aucune boîte modale sur
tout le parcours » — était donc **vert sans rien prouver** : il ne passait par aucun de ces deux
chemins. Six tests l'ont remplacé, qui les empruntent :

| # | Test | Mesuré |
|---|---|---|
| 20 | valider sans réponse n'ouvre aucune boîte modale | `0` |
| 21 | valider sans réponse annonce et **ne valide pas encore** | texte lu dans `#savedNote` |
| 22 | le second clic valide bien | `true` |
| 23 | « recommencer » n'ouvre aucune boîte modale | `0` |
| 24 | « recommencer » demande confirmation **sans rien effacer** | `30` validées intactes |
| 25 | le second clic remet bien à zéro | `0` |

Une confirmation ne se supprime pas : elle pose une question dont la réponse change ce qui
arrive. Elle est remplacée par une confirmation **en deux temps** — premier clic : le bandeau
annonce ; second clic dans les six secondes : l'action s'exécute. Le remplacement est fait par
`_outils/sans_modale.py`, qui refuse tout motif qu'il ne reconnaît pas plutôt que de deviner.

*Règle d'or n°216 : un test qui affirme qu'il ne se passe rien doit passer par les chemins où
quelque chose pourrait se passer. Sinon il mesure son propre silence.*

> **Mesure à porter au journal.** Comptage fait hors `_archive-anciennes-versions/`, sur les
> seuls appels situés dans un `<script>` : **46 QCM sur 51** en ouvrent au moins une (224 appels
> au total) et **35 séquences sur 46** (38 appels). Ce lot en corrige trois, dans le seul fichier
> qu'il produit. Le reste demande une passe dédiée, mesurée, et hors du périmètre d'un lot du
> thème 3.
>
> *Premier comptage, faux : « 49 QCM sur 68 ». Le glob ramassait les copies archivées, et le
> motif attrapait aussi les `.alert(` d'un commentaire. Corrigé avant publication — mais c'est
> la même famille d'erreur que les règles n°184 et n°194 : je comptais le fichier, pas l'appel.*

---

## 3. Les valeurs du banc — recalculées, pas recopiées

`profils_3e_C8.2.py` rejoué au moment d'écrire ce rapport :

```
profilé                             flexion   flèche   traction     masse  verdict
Tube aluminium Ø50 × 3                467 N   31.0 mm    84.2 kN   2.39 kg  RETENU
Barre pleine acier Ø20                157 N  161.7 mm   125.7 kN   4.93 kg  rupture
Tube PVC Ø50 × 3                      128 N  723.8 mm    23.0 kN   1.24 kg  rupture
Poutre bois 40 × 40                   213 N  113.6 mm    64.0 kN   1.60 kg  rupture
Tube acier galvanisé Ø33,7 × 2,6      367 N   41.1 mm   101.6 kN   3.99 kg  flèche

exigé : rupture ≥ 300 N · flèche ≤ 40 mm sous 100 N
rang traction : Barre pleine acier > Tube acier galvanisé > Tube aluminium > Poutre bois > Tube PVC
rang flexion  : Tube aluminium > Tube acier galvanisé > Poutre bois > Barre pleine acier > Tube PVC
```

**L'inversion sur laquelle repose la séquence est donc vérifiée par le calcul et par le banc :**
la barre pleine acier est 1<sup>re</sup> en traction et 4<sup>e</sup> en flexion.

---

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur la matière** : le banc est une simulation, et son modèle
  (poutre encastrée, domaine élastique) est cité dans la page comme dans cette page-ci.
* Ils ne prouvent rien sur la **qualité du protocole rédigé** par l'élève : le vérificateur
  compte des lignes et une longueur. La page le dit à l'élève, et c'est pourquoi la grille
  de relecture croisée en binôme existe.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait
  ce qu'elle annonce, pas qu'un élève apprend.

## Reprise du 04/11/2026 — les quatre séances passent à onglets (vague de la règle d'or n°311)

Le découpage du 25/10/2026 est gardé ; chaque en-tête « 🗓 Séance N » devient la tête de son onglet, chaque bouton de fin
de séance ouvre la suivante (et mène toujours à son en-tête). L'ouverture est repliée dans le volet « 📖 Rappel » dès la
séance 2. Le banc d'essai, qui sert aux séances 1 et 3, sort de l'activité 0 ; le script des onglets le place dans la séance
ouverte, juste après son en-tête ; le
protocole rédigé à la séance 2 est recopié sous l'en-tête de la séance 3. Clôture complétée : un corrigé par défi du
Bonus, « Comment j'ai travaillé », « Je me positionne » sur 3e_C3.4.

- `node tests_regle_311_3e_C8.2.mjs` : l'outil suit la séance 12 / 12, puis relais 8 / 8 et banc commun **34 / 34**.
- `node tests_3e_C8.2_sequence.mjs "$PWD/sequence_3e_C8.2_mat-de-la-station.html"` : **44 / 44**, comme avant ; le banc
  ouvre l'onglet de la séance avant d'y agir (activités 2 à 5, boutons de fin de séance). `tests_3e_C8.2_qcm.mjs` : 32 / 32.

Contrôles du dépôt, sur ce dossier ou sur tout le dépôt : `controle_squelette` 0 défaut (D1 à D6), aucun « à rédiger »,
aucun signalement ; `controle_impression` (0 page refusée), `controle_verrous`, `controle_hors_ligne`,
`controle_contraste_liens`, `controle_regles_visibles`, `controle_liens`, `controle_navigation_seances`,
`controle_hierarchie`, `controle_unites`, `controle_sigles`, `controle_impression_papier` : verts. `banc_papier.py` :
4 fiches, 10 pages, une séance par fiche, 0 texte pâle, 0 champ d'écran imprimé. `verif_regles_audit.py` : les mêmes ✘ qu'avant
(n°29, 30, 31, 34, 300), hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 08/11/2026 — V2 de la boucle d'audit : gabarit commun (n°306) et groupes de boutons radio (n°300)

Page migrée par `_outils/migrer_gabarit_306.py` (rejouable depuis `main`, résultat identique octet pour octet) : chaque
question posée par une liste déroulante devient un `fieldset.qcm-groupe` qui porte sa valeur ; bouton « mode essentiel »
(n°29), bandeau des tâches (n°30), versions étayées `etayage_sequence_3e_C8.2_….json` (n°31), `aria-label` sur les zones de
texte (n°34). Les listes d'interface (`data-interface` : commandes du simulateur, ports de l'établi) restent des menus.

Les bancs n'ont pas changé de questions : un shim `_groupesRadio(page)` en tête de `tests_3e_C8.2_sequence.mjs` fait
porter `selectOption` / `fill` / `inputValue` sur le groupe (valeur ou libellé, `{index}` accepté), comme sur l'ancienne
liste. Adaptations du banc : le repli « `#a2q2` index 2 » (qui comptait l'invite de l'ancienne liste) tombe, l'apostrophe droite suit ; les cinq listes de l'activité 4 se comptent en propositions non vides (5) sur `select` ou `fieldset`.

Exécuté le 08/11/2026 (Chromium Playwright, session cloud) : `tests_3e_C8.2_sequence.mjs` **44 / 44** ; `tests_3e_C8.2_qcm.mjs`
**32 / 32** ; `tests_regle_311_3e_C8.2.mjs` **34 / 34** ; `verif_regles_audit.py` **0 ✘** sur la page ; `controle_squelette`,
`controle_hors_ligne`, `controle_contraste_liens`, `controle_impression_papier`, `banc_papier.py --filtre 3e_C8.2`,
`controle_impression --muet`, `controle_regles_visibles`, `controle_liens`, `controle_tactile`, `controle_mode_essentiel`,
`controle_navigation_seances`, `controle_verrous`, `controle_rapports_tests` : 0 refus. Captures 390 px avant/après/essentiel
dans `_outils/captures_v2_3e_2026-11-08/`. Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 26/11/2026 — Sept questions sur document, un billet de sortie, et plus rien d'une autre année (n°345, n°330, n°304)

**Ce qui a changé.**
- **QCM** : sept questions se lisent sur trois documents dessinés pour le téléphone (`documents_qcm.py` depuis
  `profils_3e_C8.2.py`, puis `_outils/document_qcm.py`) : le relevé du banc en flexion (q11, q26), les deux essais
  traction et flexion des cinq mêmes mâts (q5, q8, q14), le protocole d'un groupe (q17, q20). Bonnes réponses à leur
  place ; chaque mauvaise proposition renvoie à la ligne ou à la colonne à relire.
- **n°304** : la page disait « Tu as déjà éprouvé des matériaux en 5e », « le protocole de 5e », « comme en 5e ». Elle
  dit « l'essai de traction », « le protocole de traction » (séquence, synthèse élève, mission, étayage, QCM q1, q14,
  q15, q22, q25). La q1 ne dit plus « En 3ᵉ, sur ce code » : elle cite la compétence. Notions renommées : « Le verbe de
  la compétence », « Lire les deux critères », « Lire deux classements » (pièges reposés par `poser.py`, lexique
  régénéré). « 1<sup>e</sup> » devient « 1<sup>er</sup> » dans le tableau des rangs.
- **Billet de sortie** avant le Bonus de la séance 4 : le bras de la poulie du jardin (1 000 mm, sacs de 25 kg,
  coefficient 3). Deux réponses écrites, deux versions étayées, une correction à deux critères et quatre ✘ ; aucun
  bouton.

**Exécuté.**
- `node tests_3e_C8.2_sequence.mjs "$PWD/sequence_3e_C8.2_mat-de-la-station.html"` : **46 / 46** — deux tests neufs
  (le billet : sa forme, sa place, et sa réponse relue après rechargement) ; le total des durées passe à 165 min
  (160 d'activités, 5 de billet) et la séance 4 compte « Activité 5 + REFAIRE + Billet de sortie ».
- `node tests_3e_C8.2_qcm.mjs "$PWD/qcm_3e_C8.2_mat-de-la-station.html"` : **34 / 34** — le test « aucune image
  héritée du lot voisin » devient : au moins six questions sur document, chacune un `Images/doc_…` du lot, présent et
  décrit (plus de 80 caractères), et `documents_qcm.py --verifier` à jour.
- `node tests_regle_311_3e_C8.2.mjs` : **34 / 34**.
- `controle_question_seule.py --strict` sur le lot : 0 refus ; D1 0, P1 0. `balayer_questions_qcm.mjs --apres` :
  30 questions jouées à 390 px, 7 illustrées, 90 écrans d'aide, 0 écart. `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; les trois
  documents regardés à 312 px.
- `controle_entete_qcm`, `controle_banque_qcm`, `controle_effectifs_qcm`, `controle_indices_qcm`, `controle_unites`,
  `controle_sigles`, `controle_longueurs` (0 bonne réponse détachée), `mesures_qcm` (8/7/7/8),
  `verif_qcm_coherence`, `poser.py --verifier`, `poser_entrainement_melange --verifier`, `controle_lexique_a_jour`,
  `verif_regles_audit.py` (n°23 : 165 min pour 220), `audit_aeration.py --strict`, `controle_squelette.mjs`,
  `mode_mission/banc_generique.mjs`, `enrichir.py --verifier-tout` : verts.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C8.2_sequence.mjs (sequence) → 46 / 46
- tests_regle_311_3e_C8.2.mjs →  ══ 3e_C8.2 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 8 notion(s) — critère, fatigue, flèche, protocole, sollicitation ; 3 vigilance(s) ; 1 lien(s) logique(s) ; 7 verbe(s) de consigne ; 6 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 21 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **111 gras dans le fil du texte.** 95 gardés, dont 40 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **14 retirés** (le mot reste, la balise part) : « toi », « Elles ne sont pas notées et ne… », « le même », « Complète cette ligne du cahier des charges… », « colonne par colonne », « suite de décisions prises avant l'essai », « le même », « simulées », « le même », « Quelles lignes de ton protocole changent, et… », « le même », « le même », « le même », « le même ».
- **3 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« verbe à l'infinitif ») ; 1 vigilance (« et ») ; 1 verbe de consigne (« Complète »).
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

- **Ce lot** : comparer (ouverture, 10 lignes) ; décrire (s4, 2 lignes) ; relever (ouverture, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 25/12/2026 — Mât 3e C8.2 : contrôler les décisions, puis relire le protocole (A2)

- Avant : six décisions correctes et six lignes de 99 répétés donnaient 7/7 ; une production concise et pertinente était refusée (6/7), et le bandeau validé persistait après un nouveau seuil faux.
- Après : six décisions objectives inchangées, sept critères de relecture déjà existants maintenant au pied du protocole ; texte non vide et relecture déclarée pour l'étape de dépôt, sans jugement de qualité automatique. Modification du texte, d'une décision ou d'une case invalide A2 ; migration des anciens états sans perte du texte ni des autres activités. Règle n°340 ; pas de changement de barème, médias, voix, relief, ressources communes.
- Banc protocole : 4/12 avant, 12/12 après ; banc de sauvegarde (DOM minimal) 5/5. Chrome Windows en contexte isolé avec les deux HTML exacts servis localement, requêtes externes bloquées : avant répétitions acceptées et concis refusé ; après migration conserve texte/décisions, 0/7 déclaration refusée, protocole concis relu accepté, rechargement, seuil 999 refusé, restauration 300, décochage et changement du texte invalident, 390 px sans débordement, zéro erreur JS. Suite historique adaptée et syntaxe vérifiée, non rejouée intégralement ; ni matériel physique, ni médias externes, ni tablette réelle testés.
