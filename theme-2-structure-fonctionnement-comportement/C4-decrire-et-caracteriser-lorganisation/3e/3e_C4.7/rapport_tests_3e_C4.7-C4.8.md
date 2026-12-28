# Rapport de tests — LOT 02 « Internet jusqu'à Sainte-Luce » (3e_C4.7 → C4.8)

**Suite** : `tests_3e_C4.7-C4.8.mjs`, livrée dans ce dossier · **Outil** : Playwright
(Chromium headless), viewport téléphone 390 × 844 · **Rejouée le 31/08/2026** ·
**Verdict : 35 / 35 ✅**

```
cd theme-2-.../C4-.../3e/3e_C4.7 && node tests_3e_C4.7-C4.8.mjs
```

> **Ce que ce rapport disait avant le 31/08/2026.** Il portait 17 coches et ne citait
> **aucun** script : une dette honnête (règle d'or n°259). Son titre annonçait « 24/24 »
> pour 17 lignes — un nombre écrit en prose, hors de portée des contrôles de champs
> (règle n°264), corrigé ici. Les 17 lignes sont reprises, et dix-huit s'y ajoutent.

## Ce que cette suite éprouve en propre

Deux simulateurs qui ne se ressemblent pas :

- **le découpage en paquets** — le message de l'élève est coupé en trois, les paquets
  arrivent dans le désordre, et le verrou ne s'ouvre que si le réassemblage est **juste**.
  La suite se trompe d'abord d'ordre, vérifie le refus, puis remet en place ;
- **le réseau maillé** — cinq routeurs, un plus court chemin calculé par un parcours en
  largeur, des liaisons qu'on coupe au clic.

**Rien de tout cela n'est écrit dans le test** : ni le chemin initial, ni le chemin de
secours, ni les liaisons à couper. Le graphe est lu dans la page, les chemins sont ceux
qu'elle annonce, et la liaison à couper est choisie **dans le chemin réellement emprunté**.
Le rapport d'origine notait déjà qu'un chemin écrit à la main dans la correction (R1→R2→R4→R5)
était faux, le vrai étant R1→R3→R5 : un chemin recopié dans un test aurait le même sort.

## Deux verrous qui ne survivaient pas à un rechargement

Le contrôle 22 a trouvé ce que le rapport d'origine ne prétendait pas vérifier :
`window.__simOk` et `window.__rerouteVu` **n'étaient pas enregistrés**. La page sauvegardait
les réponses, les validations et jusqu'aux liaisons coupées — mais pas les deux traces
d'expérience. Un élève qui rechargeait sa page retrouvait tout, sauf le droit de valider :
les activités 3 et 5 le renvoyaient refaire une expérience qu'il avait faite.

Corrigé dans `collect()` et `restore()`, et vérifié à chaque exécution de la suite.

## Séquence — 26 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 1 | Chargement, titre « Internet jusqu'à Sainte-Luce », codes 3e_C4.7 / C4.8 | ✅ |
| 2 | 3 onglets de séance, bascule vers S3 puis retour S1 | ✅ |
| 3 | **Aucun verrou ouvert au chargement** : ni réassemblage, ni re-routage (n°226) | ✅ |
| 4 | 20 égalités, 7 préfixes, 1 nombre, 4 rédactions extraits des `CHECKS` | ✅ |
| 5 | Activité 1 validée **6 / 6** (terminaux, switch, routeur, adresse IP) | ✅ |
| 6 | Activité 2 validée **7 / 7** (le trajet en six étapes, les câbles sous-marins) | ✅ |
| 7 | **Activité 3 REFUSÉE** malgré 3 réponses justes — le simulateur n'a pas servi | ✅ |
| 8 | Le message est découpé en 3 paquets numérotés, **arrivés dans le désordre** | ✅ |
| 9 | **Un réassemblage dans le mauvais ordre est refusé**, le verrou reste fermé | ✅ |
| 10 | Remis dans l'ordre : message reconstitué à l'identique, verrou ouvert | ✅ |
| 11 | Activité 3 validée **3 / 3** une fois le réassemblage réussi | ✅ |
| 12 | Activité 4 validée **4 / 4** (le jeu du routeur R2) | ✅ |
| 13 | **Activité 5 REFUSÉE** : l'expérience de re-routage n'a pas été faite | ✅ |
| 14 | Premier envoi : le plus court chemin **R1→R3→R5**, sur un graphe de 5 routeurs | ✅ |
| 15 | Liaison **du chemin emprunté** coupée → le réseau trouve seul **R1→R2→R4→R5** | ✅ |
| 16 | Les 2 liaisons de R5 coupées → « livraison impossible » | ✅ |
| 17 | Tout réparé → le réseau **retrouve le chemin d'origine** | ✅ |
| 18 | Activité 5 validée **2 / 2** une fois l'expérience faite | ✅ |
| 19 | Activité 6 validée **6 / 6** (le défi de transfert) | ✅ |
| 20 | Toutes les activités validées (6 / 6) | ✅ |
| 21 | Rechargement : réponses, validations et **la liaison coupée** restaurées | ✅ |
| 22 | Rechargement : **les deux verrous d'expérience survivent** (corrigé ce jour) | ✅ |
| 23 | Les 4 liens internes existent | ✅ |
| 24 | Les 4 SVG référencés existent sur le disque | ✅ |
| 25 | Hors ligne : aucune ressource distante, aucune modale, aucune erreur JS | ✅ |
| 26 | Les 6 liaisons du réseau sont atteignables au clavier (`tabindex`, `role`, `aria-label`) | ✅ |

Le contrôle 26 remplace la mention d'accessibilité du rapport d'origine par une mesure :
une affirmation d'accessibilité qui ne se rejoue pas vaut ce que vaut la mémoire de qui l'a
écrite.

## QCM — 9 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 27 | Chargement, titre, taille annoncée exacte (badge et compteur) | ✅ |
| 28 | **30 questions, 2 compétences à 15 chacune** | ✅ |
| 29 | Bonnes réponses A/B/C/D = **8 / 7 / 8 / 7** et `d[r]` vide partout | ✅ |
| 30 | Aucune question illustrée dans cette banque, et rien ne le contredit | ✅ |
| 31 | Gabarit maison complet : 4 options, 4 réfutations, `expl`, `ex`, `err`, `ret` | ✅ |
| 32 | Parcours **30 / 30 joué question par question** → **20,0 / 20**, bilan 2 lignes | ✅ |
| 33 | La clé `localStorage` du QCM est écrite | ✅ |
| 34 | Le lien de retour vers la séquence pointe sur un fichier réel | ✅ |
| 35 | Aucune erreur JS sur le QCM | ✅ |

## Anomalie détectée et corrigée par les tests d'origine (22/07/2026)

Conservée telle quelle : la correction de l'activité 5 annonçait un chemin initial erroné
(R1→R2→R4→R5) là où le simulateur calcule R1→R3→R5. Texte corrigé avant remise. La suite
d'aujourd'hui rend cette vérification permanente : elle lit le chemin dans la page.

## Contrôles restant manuels

Appareils réels iOS/Android · séance Filius version 🅰 au labo · séance Packet Tracer
(version 🅱) en classe · relecture orthotypographique humaine.

## Limites connues

- Tests exécutés uniquement en Chromium/Playwright — aucune compatibilité non testée n'est
  revendiquée.
- Google Fonts inaccessible en sandbox : polices de repli, sans incidence (règle n°40).

## Reprise du 28/11/2026 — six questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_3e_C4.7-C4.8.mjs` : **41 / 41** (six tests neufs : le billet existe à la séance 3, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; au QCM, au moins six questions sur document, chaque document décrit, `documents_qcm.py --verifier` à
  jour). `node tests_regle_311_3e_C4.7.mjs` : **34 / 34**.
- Le moteur du QCM n'affichait aucune image : il reçoit la figure du gabarit maison (`#qFigure`).
  `balayer_questions_qcm.mjs --apres` : 30 questions, 6 illustrées, 0 écart.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). Contrôles des QCM (aides
  comprises), des schémas (0 ✘), de l'aération, des règles d'or, du squelette, du mode mission, des liens et des
  statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C4.7-C4.8.mjs →  41 / 41
- tests_regle_311_3e_C4.7.mjs →  ══ 3e_C4.7 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 04/12/2026 — animation pas à pas « Pourquoi ça lague ? L'aller-retour d'un message » (`#aller-retour-pas-a-pas`)

Branche `fable/animations-reseau-martinique`, partie de `main` du 04/12/2026 (056830b), avec Chromium.

- `_outils/animation_scenes/poser.py --verifier` → 4 animations lues, chaque bloc est celui que sa fiche engendre
- `_outils/controle_lecteur_pas_a_pas.py` → 415 pages lues, 10 avec une animation : lecteur commun, à jour
- `_outils/lecteur_pas_a_pas/banc_lecteur.py` (ce lot) → 9 étapes parcourues à 1 280 et 390 px et sous « moins de mouvement », impression, lien direct : ✅
- bancs du lot rejoués après la pose : tests_3e_C4.7-C4.8.mjs 41 / 41 ; tests_regle_311_3e_C4.7.mjs 34 / 34
- mode mission, 390 px : dernier écran de la séance 1 (16 sur 16), seule sur son écran ; « Suivant » y fait avancer l'animation
- comparés à `main`, page par page : `controle_axe.mjs`, `controle_page_ouverte.mjs`, `controle_squelette.mjs`, `controle_zoom_espacement.mjs`, `controle_schemas.mjs`, `controle_contraste_liens.mjs`, `audit_aeration.py --strict`, `controle_consignes_a_la_ligne.py --strict`, `eleve_qui_ne_lit_pas.py` → mêmes résultats, aucun refus nouveau
- chaque étape regardée à 390 px : `_generation/…/planche_390.webp`

Non exécuté : la voix (les prises SIWIS ne sont pas faites : voix de l'appareil, ou lecture) ; un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 05/12/2026 — activité « À toi de mesurer » (`#mesure-latence`, séance 1)

Branche `fable/mesure-latence-3e`, partie de `main` du 05/12/2026 (64c131b), avec Chromium.

- `_generation/mesure_latence/generer.py --verifier` → bloc à jour de ses mesures
- au navigateur, serveurs simulés (390 et 1 280 px) : les six barres vertes se posent, la valeur hors cadre passe dans la barre, aucune erreur JS, pas de défilement de côté
- au navigateur, réseau bloqué : « La mesure n'a pas abouti… Travaille avec les mesures de Fort-de-France » ; les barres jaunes restent
- `controle_hors_ligne.mjs` (cette page) : ✅ ; `controle_axe.mjs`, `controle_page_ouverte.mjs`, `controle_schemas.mjs`, `audit_aeration.py --strict`, `controle_consignes_a_la_ligne.py --strict` : ✅
- bancs du lot : 41 / 41 ; 34 / 34
- `audit_densite_lecture.py` : séance 1 de 904 à 1 038 mots (repère : 1 200)

Non exécuté : la mesure réelle depuis la salle C1 (le réseau du collège peut la bloquer : la page se replie sur les mesures de Fort-de-France).

## Relecture ligne à ligne du 22/12/2026

- `node tests_3e_C4.7-C4.8.mjs` : **42 / 42**. Avant cette relecture, la suite était à 38 / 41 : trois tests (13, 19, 20)
  attendaient d'anciennes phrases ou ne lisaient pas le nombre attendu de l'activité 6 dans la page ; ils sont remis à jour.
  Un test neuf (5 bis) vérifie que l'activité 1 bis est validée et comptée (progression sur 7).
- `node tests_regle_311_3e_C4.7.mjs` : **34 / 34**. `banc_generique.mjs` : aucun refus.
- Le `.pkt` a été lu (sans Packet Tracer) : topologie conforme à la capture, aucune adresse ni route enregistrée.

## 23/12/2026 — l'animation « Pourquoi ça lague ? » redessinée (`#aller-retour-pas-a-pas`)

Dessin engendré par `_generation/aller_retour/dessiner.py` (globe : `carte.json`, écrit par `carte.mjs`). Phrases, voix, étapes, prédiction et nombres inchangés.

- `_outils/animation_scenes/poser.py --verifier` → ce bloc est celui que sa fiche engendre
- `_outils/lecteur_pas_a_pas/banc_lecteur.py` (ce lot) → 9 étapes à 1 280 et 390 px et sous « moins de mouvement », impression, lien direct : ✅
- `controle_schemas.mjs` → 0 ✘, 0 ⚠ ; `controle_mouvement.py` → aucune boucle sans fin, repli « moins de mouvement »
- bancs du lot : 42 / 42 ; n°311 34 / 34
- étape 4 : la lumière et le compteur avancent à la même vitesse (4,4 s pour 69 millisecondes) ; étapes 6 et 7 : 1 seconde d'image pour 50 millisecondes (20 fois plus lent) ; étape 8 : la lampe répond après 20, 100 et 400 millisecondes, en durée vraie, à l'affichage près (une image d'écran dure 17 millisecondes)

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 2 vigilance(s) ; 0 lien(s) logique(s) ; 11 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 29 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **69 gras dans le fil du texte.** 61 gardés, dont 26 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **8 retirés** (le mot reste, la balise part) : « Sainte-Luce », « sur leur téléphone, en quelques secondes », « débranché », « Elles ne sont pas notées et ne… », « sortir », « représenter ce trajet », « câbles sous-marins », « la classe envoie une photo du jardin… ».
- **1 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« ne sert qu'à »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 11 lignes) ; identifier (ouverture, 2 lignes) ; décrire (s1, 7 lignes) ; relever (s3, 1 ligne). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 26/12/2026 — Internet jusqu’à Sainte-Luce (3e C4.7–C4.8) : relecture déclarée et preuves d’expérience

**Constat et décision (carte blanche, règles de non-régression et n°340).** A2, A4, A5 et A6 : une série de chiffres ou de mots répétés pouvait valider une production libre après les choix corrects ; A4 refusait une justification concise correcte (vrai Chrome : 4/4, « protocole » répété accepté, explication de la compatibilité des annonces rejetée). Les quatre grilles de deux critères, situées au pied du texte, demandent une relecture déclarée et une réponse non vide ; aucune appréciation automatique de la qualité. Seuils objectifs historiques inchangés : 7/7, 4/4, 2/2 et 6/6. A5 exige les trois preuves enregistrées (référence, trajet alternatif, absence de chemin) ; une ancienne validation sans preuve ne remplace plus un essai. Les textes, choix et traces authentiquement enregistrés sont conservés ; l'ancienne validation injustifiée est retirée, puis la nouvelle validation est réversible lors d’un changement. A3 et son réassemblage, réseau maillé, routeur, illustrations, corrections, aides, voix, films, relief et ressources communes inchangés.

**Recette.** Banc ciblé `banc_internet_relecture.mjs`, 15/24 avant, 24/24 candidat (fonctions du vérificateur réelles, DOM et preuves simulés). Vrai Chrome Windows en contexte isolé sur les deux HTML exacts, toutes requêtes hors HTML bloquées : A2/A4/A5/A6, réponses absurdes validées avant, refus sans déclaration après, dépôt relu accepté, rechargement, modification/decochage retirent l’état, calcul 2001 refusé/2000 accepté ; manipulation du réseau : R1→R3→R5 puis R1→R2→R4→R5 et absence de chemin ; vrai réassemblage des trois paquets conservé. A5 preuves préservées à la migration ; 390 px sans débordement horizontal et 0 erreur JavaScript. Captures avant/après. Une seule balise script modifiée ; suite historique adaptée et syntaxe vérifiée, pas de réexécution intégrale. Médias, Packet Tracer natif, hors-ligne complet, téléphone physique non testés. Publication uniquement après garde et vérification Pages.

### 28/12/2026 — Sentinelle : situation illustrée du réseau de Sainte-Luce

Avant → après : la station générique est remplacée uniquement dans la figure de situation par une station cohérente avec les séquences énergie/capteurs/programmation, dans un décor inspiré du collège (volumes bleu/crème et persiennes). Les capteurs et le boîtier restent bien identifiables, conduites protégées, aucune topologie ou réponse révélée. Illustration fictive signalée, photo source inspectée et référencée. L'original reste dans le dossier. Les captures authentiques de Packet Tracer et Filius restent intactes.

Recette avant fusion : avant/après contrôlés visuellement en taille native et à 640 px, unique figure substituée avec retour exact à l'original, 24 scripts identiques, 453 → 454 attributs src/href/poster/id (un src modifié et un lien de crédit). Aucune autre activité, simulation, voix, film, QCM, synthèse, ressource ou séquence modifiée. Recette intégrale historique, matériel, hors-ligne et tablette physique non retestés. Contrôle Pages après fusion.

Vigilance scientifique pour un lot séparé : une route de secours n'existe pas toujours, et la remise d'un message d'alerte dans le délai annoncé ne peut pas être garantie. La situation et la problématique sont conservées dans ce lot visuel ; revoir la nuance de la problématique au prochain audit de fiabilité.
