# Rapport de tests — lot 4e_C1.1 à C1.3 « Tsinghua »

## 21/12/2026 — les équivalences recalculées, six documents neutres au QCM

`python3 tests_4e_C1.1-C1.3_tsinghua.py` → **77 contrôles, 77 verts** (60 sur la séquence, 17 sur le QCM) ·
`node tests_regle_311_4e_C1.1.mjs` → **34 / 34**. Cinq contrôles ajoutés : un calcul exact est accepté écrit en entier, arrondi
au plus juste, sans le mot « milliards » ou en puissances de dix ; un résultat faux d'un facteur mille est refusé.

## 04/11/2026 (nuit) — la piqûre de rappel des mots de référence de la bête à cornes

`python3 tests_4e_C1.1-C1.3_tsinghua.py` → **65 contrôles, 65 verts** (63 avant : un test adapté, deux ajoutés) ·
`node tests_regle_311_4e_C1.1.mjs` → **34 / 34**. En tête de l'activité 5, un exercice « 🧠 Rappel » (non numéroté) : les
quatre mots de référence à placer dans le gabarit vide, puis la matière d'œuvre et la fonction d'usage du système de
détection des feux ; le test vérifie son rang (avant les exercices 1 à 3, qui gardent leurs numéros), son refus à vide et
sa réussite remplie juste. Ses retours mot par mot, son miroir et sa sauvegarde partagée avec le panneau
`4e_C1.3/atelier_bete_a_cornes.html` sont vérifiés par `banc_ateliers.py`.


**Dernière exécution : 24 octobre 2026** (ajout de la séance 5) · Chromium via Playwright ·
`python3 tests_4e_C1.1-C1.3_tsinghua.py` → **63 contrôles, 63 verts** (46 sur la séquence, 17 sur le QCM),
aucune erreur JavaScript · `node tests_regle_311_4e_C1.1.mjs` → **33 / 33**.
Première exécution : 9 août 2026, 42 contrôles sur 42 (détail plus bas, inchangé).

## 24/10/2026 — la séance 5

La séquence passe à **5 séances de 55 min**. La séance 5 accueille trois exercices des ateliers des
représentations (besoin 4e e4, carte mentale 4e e3 et e4), sur un autre objet — le jardin partagé d'un
collège —, puis la clôture (Bonus → Bilan → QCM), qui quitte la séance 4.

| Séance | Avant | Après |
|---|---|---|
| 1 | 50 min | 50 min |
| 2 | 50 min | 50 min |
| 3 | 45 min | 45 min |
| 4 | 55 min (activité 4 + bilan) | 45 min (activité 4) |
| 5 | — | 52 min (activité 5 : 12 + 15 + 15, puis bilan 10) |

**Ajouté au banc (21 contrôles)** : le sixième verrou (activité 5) fermé à vide, avec un message qui
nomme les exercices à réussir, puis ouvert ; chaque exercice inséré refusé à vide puis réussi rempli juste
(réponses lues dans la définition embarquée) ; leur numérotation 1 à 3 ; la clôture en séance 5 et plus en
séance 4 ; le bouton de la séance 4 vers la séance 5 ; la sauvegarde de la page qui laisse les champs des
exercices à leur propre sauvegarde ; leur travail retrouvé après rechargement ; la reprise d'une
sauvegarde d'avant la séance 5 (4 / 5, réponses restaurées, activité 5 fermée) ; la cible du QCM après la
seule activité 5 (`#codes=C1.2,C1.3`) ; à 390 px, les cinq séances ouvertes sans défilement horizontal,
le passage de séance en séance par les boutons, et la reprise après rechargement. Le banc 311 vise
désormais la séance 5 (`panneauSN: 's5'`, ancre `activite-5`).

**Contrôles du dépôt (24/10/2026)** — code de sortie et dernière ligne :

| Contrôle | Code | Dernière ligne |
|---|---|---|
| `node _outils/controle_squelette.mjs` | 0 | ✅ chaque séquence montre son ouverture au premier écran et sa clôture à la dernière séance, dans l'ordre |
| `python3 _outils/controle_navigation_seances.py` | 0 | ✅ chaque séance (hors la dernière de sa page) mène explicitement à la suivante |
| `python3 _outils/controle_hierarchie.py` | 0 | ✅ aucune énumération en ligne, aucun mur sans repère… |
| `python3 _outils/controle_regles_visibles.py` | 0 | ✅ aucune page lue par un élève ne laisse voir la fabrique (règle d'or n°309) |
| `python3 _outils/controle_liens.py` | 0 | ✅ aucun lien mort, aucune ancre introuvable dans le périmètre regardé |
| `python3 _outils/controle_debordement.py` | 0 | ✅ aucun tableau de 3 colonnes ou plus sans filet mobile |
| `python3 _outils/mesurer_temps_seances.py` | 0 | 5 × 55 min · 275 · 242 annoncées · marge +33 min |
| `python3 _outils/verif_regles_audit.py` | 0 | 1 manquement, **antérieur** : n°298 (la carte « référentiel en toutes lettres » et la légende des étiquettes sont encore sur la page élève) |
| `python3 _outils/generer_lexique.py` | 0 | 33 notions → lexique (section « Séance 5 », 13 mots) |

**Non exécuté** : la lecture par un lecteur d'écran réel, l'impression papier, l'essai en classe.

## Périmètre déclaré (règle n°47)

**Vérifié** — les cinq verrous, fermés à vide et ouverts sur une production complète ; les **deux
refus argumentés** ; la progression, la sauvegarde et sa restauration ; la cible du bouton
d'entraînement aux trois moments ; les blocs de la règle n°4, les garde-fous humains et le bloc
CRCN ; le rendu effectif des deux corrigés graphiques ; pour le QCM, le titre affiché, le
sous-titre, les nombres, la répartition, les réfutations, la formulation du référentiel,
l'ouverture ciblée, les images et le lien de retour.

**Non vérifié** — l'exactitude pédagogique des corrigés, le rendu à l'impression, l'ergonomie en
classe, et **la faisabilité de la mesure de température**, qui se vérifie dans une cour.

## 9 août 2026 — séquence : 25 contrôles · QCM : 17 contrôles

| Contrôle notable | Résultat |
|---|---|
| Les cinq verrous refusent une page vide, puis s'ouvrent sur une production complète | ✅ 10/10 |
| **Une exigence nommant un composant est refusée, et le message dit « c'est une solution »** | ✅ |
| **L'oubli du mot « passager » est refusé, et le message cite le nombre de places du train** | ✅ |
| Le bouton d'entraînement : parcours court → `#codes=` ciblés → parcours complet | ✅ 3/3 |
| Les deux corrigés graphiques sont réellement rendus (441 px et 450 px) | ✅ |
| Garde-fous humains et bloc CRCN présents avec leur trace | ✅ |
| QCM : titre affiché, 30 questions, 6 illustrées, 8/7/7/8, graine 404 | ✅ |
| QCM : `#codes=C1.1,C1.2` ouvre 21 questions (12 + 9) | ✅ |
| Zéro erreur JavaScript, sur les deux fichiers | ✅ |

## Vérificateur de règles : 8 sur 8

n°23 (200 min pour 220), n°26, n°29, n°30, n°31 (5 versions étayées pour 11 zones), n°33, n°34,
n°42 (les trois formulations sont celles du référentiel).

## Trois incidents, tous instructifs

**1. Cinq boutons muets, et aucune erreur pour le dire.** Le découpage du script de référence
coupait entre les vérificateurs et la progression — or le bloc qui **attache les écouteurs** se
trouve entre les deux. Les vérificateurs existaient, rien ne les appelait. Aucune erreur JavaScript
n'est levée dans ce cas : la page se charge parfaitement et ne répond simplement à rien. **Une
relecture ne l'aurait pas vu ; le premier test l'a vu immédiatement.**

**2. Trois contrôles rouges à tort.** Les corrigés graphiques sont dans des `<details>` repliés
**et** dans des panneaux de séance inactifs. Un objet non affiché a une hauteur nulle. Il fallait
lever **les deux** obstacles ; n'en lever qu'un laissait le contrôle accuser une page qui rendait
parfaitement (règle n°50).

**3. Dix minutes comptées deux fois.** Le bloc d'annonce de la manipulation affichait « ~10 min »
alors que ce temps est compris dans l'activité 1. Le vérificateur additionnait les deux et concluait
à un dépassement. Ni la page ni le contrôle n'avaient tort : c'était **l'annonce** qui laissait
croire à un temps supplémentaire.

## 21/11/2026 — Une question se lit seule : le QCM relu question par question, et le billet de sortie

- Sept questions renvoyaient à la séquence ou à la question précédente : « À la fin de cette séquence… » (12), « Le ratio 20 000 000 ÷ 504 002 » sans dire d'où il vient (13), « Appliqué à 50 000 ha, ce ratio… » (14), « Cette estimation… » (15), « Autant que 14 milliards de km » sans dire de quoi (19), « en séance 4 » et « le Thème 2 » (28, 30). Chacune dit maintenant ce qu'il faut pour répondre ; les notions 12 et 28 sont renommées, avec leurs pièges.

- Questions 31 à 33 : la bonne réponse se reconnaissait à sa longueur (n°144) ; elle est raccourcie, sans rien perdre.

- **Billet de sortie** (n°330), à la fin de la dernière séance, juste avant le Bonus : le pluviomètre connecté de la commune. Deux réponses écrites, chacune sa version étayée ; une correction avec ses deux critères et ses contre-exemples ; aucun bouton. Le banc le vérifie.

Exécuté : Banc 72 / 72 ; n°311 34 / 34. `node _outils/balayer_questions_qcm.mjs --apres` sur les huit QCM de C1 : 247 questions jouées à 390 px, 741 écrans d'aide après une réponse fausse, 0 écart. `controle_question_seule.py --strict` : 0 refus ; le thème 1 n'a plus de chantier D1 ni P1. Mode mission joué (`banc_generique.mjs`) : aucun refus. La dernière séance compte maintenant 1212 mots visibles (repère : 1 200 ; `mesurer_charge.mjs`).

Non fait : les questions n'ont pas été essayées en classe.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_regle_311_4e_C1.1.mjs →  ══ 4e_C1.1 : 34 / 34 tests réussis ══
- tests_4e_C1.1-C1.3_tsinghua.py →  ═══ 72 / 72 contrôles passés ═══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ | S5:vu,lien ok,l=390,✔ | S6:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 15 notion(s) — avantage, besoin, bête à cornes, carte mentale, estimation, exigence, justifier, matière d'œuvre, mot-clé, réversibilité, seuil, tableur, utilisateur, Évolution technologique, équivalence ; 2 vigilance(s) ; 1 lien(s) logique(s) ; 10 verbe(s) de consigne ; 10 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 74 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **273 gras dans le fil du texte.** 260 gardés, dont 82 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **11 retirés** (le mot reste, la balise part) : « les faire parler », « Tsinghua », « comprendre le besoin », « Aucune note », « chaque facteur a son périmètre », « écrire ce que le système devra faire », « Dans chaque case du dessin vide, choisis… », « Reconnais-les sur le système de détection des… », « Compare les deux bêtes à cornes partie… », « inconvénient », « est-ce que l'arrosage connecté change quelque chose,… ».
- **3 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« bêtes à cornes ») ; 1 vigilance (« sans nommer de solution ») ; 1 verbe de consigne (« Compare »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 13 lignes) ; identifier (ouverture, 2 lignes) ; décrire (s1, 3 lignes) ; relever (ouverture, 3 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py` : 4 définition(s) circulaire(s) déjà dans ce vocabulaire avant la passe, les mêmes après (aucune ne vient des mots de consigne) ; contrôles de la page et bancs du lot.

## 25/12/2026 — Définitions qui nommaient leur sigle : réécrites

Réponse de Pascal du 25/12/2026 (« 3. Carte Blanche ») à la question des définitions circulaires du thème 1.
Ici, la première phrase de la définition nommait le sigle ou le symbole du mot (« (symbole Mt) », « noté CO₂ », « (EFFIS : …) ») :
le contrôle `controle_definition_circulaire.py` le compte comme « le mot dans sa définition ». La définition dit la même chose,
en phrases plus courtes : le sens d'abord, le sigle ou le symbole dans la phrase suivante. Pour JRC/EFFIS, le sigle JRC est expliqué lui aussi.

- **JRC/EFFIS** — avant : « Le service de la Commission européenne qui suit les feux de forêt en Europe (EFFIS : système européen d'information sur les feux de forêt). » — après : « Le service de la Commission européenne qui suit les feux de forêt en Europe. Le sigle EFFIS veut dire : système européen d'information sur les feux de forêt. Le sigle JRC désigne le Centre commun de recherche de la Commission. »
- **mégatonne** — avant : « Un million de tonnes (symbole Mt). » — après : « Un million de tonnes. Son symbole : Mt. »

- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py` : 4 D1 avant, 2 après. Les 2 qui restent ont pour sujet le mot défini (« Une évolution technologique améliore… ») : ce n'est pas une définition circulaire, et leur texte est celui du QCM et de la page ; le contrôle sera corrigé dans un lot à part. `tests_generer_lexique.py` 34/34 ; la page de séquence ne change pas ; contrôles de la page et bancs du lot.

## 25/12/2026 — Le vocabulaire relu, emploi par emploi

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche »). Ce matin, le sens de chaque mot repris d'un autre lexique n'avait été jugé que sur son **premier** emploi. Chaque mot repris est relu ici sur ses premiers emplois (trois à six, dans l'ordre de la page), puis, pour les mots simples, sur un emploi dans chaque séance où il revient ; un mot dont la définition ne dit pas le sens de la page est retiré, rangé à la bonne séance ou redéfini.

- **« vérifiable » redéfini** : « Qu'on peut vérifier. » ne faisait qu'enlever la fin du mot. Avant : « Qu'on peut vérifier. » ; maintenant : « Qu'on peut vérifier : on peut aller voir, mesurer ou retrouver la source pour savoir si c'est vrai. »

La page de la séquence n'est pas modifiée.

- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart.
- **Non vérifié** : la lecture par des élèves.
