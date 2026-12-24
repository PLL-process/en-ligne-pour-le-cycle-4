# Audit du relief dans les séquences des trois thèmes — 24/12/2026

Demande de Pascal, 24/12/2026 : « On pourrait le déclencher pour une revue et un audit général des séquences des trois
thèmes ». Le skill est `mots-en-relief`, validé le même jour (règle d'or n°398, en essai).

**Ce qui a été lu** : les 60 pages `sequence*.html` des trois thèmes, sur `main` au commit `a2136b11`, par
`python3 _outils/relief/proposer_relief.py audit <les trois thèmes>` (6 secondes ; banc 32 / 32). Les tableaux
ci-dessous sont engendrés par l'option `--md` : relancer la commande les refait.

## L'essentiel

1. **Un mot sur dix est en gras** : 19 170 passages, 10,1 % des 579 066 mots lus. Aucun relief n'est codé.
2. **Ce gras fait trois métiers.** 2 192 passages sont des titres, des boutons ou des légendes. 10 733 sont des repères en
   tête de ligne (« À retenir : », « Pourquoi ? »), prévus par la règle n°307. 6 245 sont dans le fil du texte.
3. **Le fil du texte, c'est d'abord des réponses et des libellés.** Sur les 6 012 passages qu'on peut reprendre à la main :
   1 542 dans une correction, 716 dans une aide, 629 dans une fiche, 359 dans un geste de logiciel. L'outil propose d'en
   garder 3 289 tels quels.
4. **2 293 passages restent à juger** : une insistance, ou une phrase entière en gras. C'est le tri que le skill demande,
   séquence par séquence. L'outil n'y propose que 120 notions, 125 vigilances et 4 consignes : le reste est un jugement.
5. **2 145 repères de tête de ligne sont des phrases** de plus de quatre mots. La règle n°307 dit « trois mots au plus ».
   Ce n'est pas l'objet du skill ; c'est le plus gros volume de gras du site après les repères courts.
6. **2 773 mots sont écrits en CAPITALES** pour insister (compte approché, sigles connus retirés). Beaucoup d'encadrés
   « À retenir » marquent leurs notions ainsi, pas en gras. Le skill ne réécrit pas le texte : ces capitales restent.
7. **25 séquences sur 60 n'ont pas de vocabulaire** (`vocabulaire_<lot>.json`) : 9 du thème 1 sur 14, 14 du thème 2 sur
   17, 2 du thème 3 sur 29. Or une notion (n) ne s'ouvre que sur une définition du lot. Ces séquences passent d'abord par
   le skill `lexique-sequence`.
8. **Les consignes n'ont pas de forme à elles** : 427 lignes de consigne commencent par un verbe d'action, aucune ne le
   signale.

## Ce que cela change pour l'élève : la séquence pilote

Pilote : `3e_C9.1` (variables et types), thème 3. Avant : 293 gras (9,4 % des mots), aucun n'a de fonction dite. Après la revue :

| | Avant | Après |
|---|---:|---:|
| Notions à retenir (n), définition au toucher | 0 | 19 (14 notions différentes) |
| Vigilances (v), encadrées | 0 | 6 |
| Verbes de consigne (c), en étiquette | 0 | 19 |
| Liens logiques (l) | 0 | 0 (les « À retenir » de cette page n'en écrivent pas) |
| Encadrés « À retenir » avec mots cachés | 0 | 5 |
| Gras sans fonction retirés | — | 6 |
| Gras devenus des notions | — | 3 |
| Gras sans code restants | 293 | 284 (9,2 % des mots) |
| Part du texte en relief codé | 0 % | 0,7 % |
| Mots du texte modifiés | — | 0 (vérifié par l'outil, même empreinte) |

Chaque notion vient du vocabulaire du lot. Les contrôles du dépôt rejoués avant et après sur la page donnent les mêmes
résultats (22 contrôles, dont le squelette, la page ouverte à 390 px, le zoom à 200 %, les voix, le mode mission).

**Ce que le pilote apprend.**
- Le relief ne fait presque pas baisser la quantité de gras (293 → 284) : il donne une fonction à 44 mots ou groupes de mots. La baisse
  viendrait des repères de tête de ligne, qui ne sont pas dans le périmètre du skill.
- Le vocabulaire d'un lot mêle des notions à retenir et des mots simplement difficiles (« stagiaire », « ventilation »).
  Seules les premières reçoivent un relief. Le choix reste un jugement : l'objectif de chaque séance est écrit d'abord.
- Un encadré de vigilance se coupe en deux quand la ligne passe à la suivante sur un téléphone. Il reste lisible.
- Non vérifié : l'effet sur des élèves. La règle est en essai jusqu'à un passage en classe.

## Les tableaux, par thème

Lire les colonnes : « à trier à la main » = les gras du fil du texte hors des blocs posés par un outil ; « à juger » =
ceux pour qui l'outil n'a pas de proposition ; « écrans chargés » = écrans d'au moins 40 mots où le gras du fil du texte
dépasse 10 % des mots, sur le nombre d'écrans ; « vocabulaire » = nombre de mots définis pour le lot.

### Thème 1 — 14 séquence(s)

| Séquence | Mots | Gras | dont repères | dont fil du texte | à trier à la main | n · v · c proposés | à juger | phrases en tête | capitales | écrans chargés | vocabulaire |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 3e_C1.1 | 11982 | 422 | 174 | 121 | 121 | 4 · 4 · 0 | 46 | 27 | 17 | 1 / 27 | 106 |
| 3e_C1.5 | 15775 | 415 | 239 | 152 | 152 | 1 · 5 · 0 | 75 | 63 | 24 | 2 / 24 | 12 |
| 3e_C2.1 | 9841 | 405 | 204 | 138 | 138 | 0 · 8 · 0 | 59 | 30 | 13 | 2 / 25 | — |
| 3e_C3.1 | 13832 | 494 | 265 | 203 | 203 | 0 · 7 · 1 | 73 | 49 | 7 | 1 / 33 | — |
| 4e_C1.1 | 14985 | 605 | 260 | 233 | 233 | 16 · 5 · 1 | 80 | 49 | 16 | 3 / 39 | 93 |
| 4e_C1.4 | 11975 | 273 | 192 | 63 | 63 | 1 · 6 · 0 | 25 | 65 | 17 | 1 / 21 | 8 |
| 4e_C2.1 | 13830 | 558 | 258 | 242 | 242 | 0 · 8 · 0 | 111 | 52 | 11 | 3 / 28 | — |
| 4e_C3.1 | 10325 | 331 | 183 | 123 | 123 | 0 · 3 · 0 | 49 | 33 | 6 | 0 / 28 | — |
| 5e_C1.1 | 12948 | 570 | 252 | 172 | 172 | 0 · 4 · 0 | 70 | 45 | 18 | 1 / 28 | — |
| 5e_C1.2 | 11983 | 526 | 197 | 202 | 202 | 0 · 1 · 0 | 99 | 35 | 1 | 5 / 30 | — |
| 5e_C1.3 | 6771 | 202 | 121 | 62 | 61 | 0 · 1 · 0 | 24 | 19 | 14 | 1 / 21 | — |
| 5e_C1.5 | 7189 | 223 | 129 | 59 | 59 | 0 · 0 · 0 | 23 | 57 | 3 | 1 / 29 | — |
| 5e_C2.1 | 14915 | 595 | 305 | 235 | 235 | 13 · 3 · 0 | 88 | 46 | 16 | 0 / 30 | 27 |
| 5e_C3.1 | 12933 | 502 | 217 | 141 | 141 | 0 · 1 · 0 | 56 | 34 | 13 | 0 / 28 | — |
| **Total** | 169284 | 6121 | 2996 | 2146 | 2145 | | | 604 | 176 | 21 / 391 | 5 lot(s) |

### Thème 2 — 17 séquence(s)

| Séquence | Mots | Gras | dont repères | dont fil du texte | à trier à la main | n · v · c proposés | à juger | phrases en tête | capitales | écrans chargés | vocabulaire |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 3e_C4.1 | 9021 | 229 | 175 | 38 | 38 | 0 · 2 · 0 | 8 | 18 | 79 | 1 / 29 | — |
| 3e_C4.3 | 9855 | 350 | 203 | 111 | 110 | 0 · 2 · 0 | 44 | 14 | 38 | 0 / 30 | — |
| 3e_C4.7 | 11383 | 398 | 256 | 119 | 61 | 0 · 2 · 0 | 31 | 21 | 20 | 2 / 35 | 8 |
| 3e_C4.8 | 14995 | 441 | 300 | 108 | 82 | 0 · 1 · 0 | 34 | 27 | 77 | 0 / 40 | — |
| 3e_C5.1 | 8470 | 229 | 150 | 63 | 63 | 0 · 1 · 0 | 27 | 14 | 33 | 1 / 30 | — |
| 3e_C6.1 | 9853 | 285 | 191 | 73 | 73 | 4 · 1 · 1 | 31 | 25 | 42 | 0 / 29 | 15 |
| 3e_C6.2 | 7506 | 252 | 171 | 53 | 53 | 0 · 3 · 0 | 36 | 32 | 24 | 0 / 24 | — |
| 4e_C4.1 | 13032 | 426 | 270 | 139 | 127 | 0 · 2 · 0 | 56 | 27 | 170 | 1 / 30 | — |
| 4e_C4.1_book-train | 15860 | 547 | 324 | 173 | 138 | 0 · 2 · 1 | 48 | 50 | 130 | 0 / 21 | — |
| 4e_C4.7 | 16901 | 495 | 305 | 157 | 112 | 0 · 3 · 0 | 49 | 63 | 102 | 0 / 36 | — |
| 4e_C5.1 | 6543 | 157 | 128 | 20 | 20 | 0 · 1 · 0 | 6 | 22 | 67 | 0 / 20 | — |
| 4e_C6.1 | 7109 | 200 | 141 | 49 | 49 | 0 · 1 · 0 | 21 | 25 | 82 | 1 / 21 | — |
| 4e_C6.2 | 10011 | 334 | 202 | 104 | 104 | 0 · 0 · 0 | 26 | 42 | 75 | 2 / 30 | — |
| 5e_C4.1 | 17167 | 589 | 337 | 200 | 194 | 0 · 2 · 0 | 81 | 33 | 291 | 0 / 52 | — |
| 5e_C4.7 | 14208 | 461 | 269 | 168 | 128 | 0 · 6 · 0 | 69 | 54 | 83 | 0 / 31 | 8 |
| 5e_C5.1 | 6977 | 164 | 107 | 38 | 38 | 0 · 1 · 0 | 12 | 36 | 51 | 2 / 17 | — |
| 5e_C6.1 | 5507 | 167 | 110 | 34 | 34 | 0 · 0 · 0 | 13 | 14 | 104 | 1 / 20 | — |
| **Total** | 184398 | 5724 | 3639 | 1647 | 1424 | | | 517 | 1468 | 11 / 495 | 3 lot(s) |

### Thème 3 — 29 séquence(s)

| Séquence | Mots | Gras | dont repères | dont fil du texte | à trier à la main | n · v · c proposés | à juger | phrases en tête | capitales | écrans chargés | vocabulaire |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 3e_C7.1 | 13217 | 531 | 277 | 227 | 227 | 13 · 0 · 0 | 90 | 51 | 47 | 2 / 42 | 30 |
| 3e_C7.3 | 9299 | 289 | 162 | 102 | 102 | 2 · 4 · 0 | 29 | 50 | 5 | 3 / 33 | 21 |
| 3e_C7.4 | 7734 | 221 | 146 | 47 | 47 | 0 · 3 · 0 | 17 | 46 | 4 | 0 / 30 | 22 |
| 3e_C7.5 | 8220 | 265 | 169 | 66 | 66 | 2 · 1 · 0 | 25 | 54 | 14 | 1 / 30 | 26 |
| 3e_C7.7 | 9340 | 278 | 158 | 85 | 85 | 2 · 3 · 0 | 40 | 56 | 8 | 2 / 32 | 25 |
| 3e_C7.8 | 8026 | 234 | 154 | 38 | 38 | 0 · 1 · 0 | 20 | 55 | 8 | 0 / 28 | 23 |
| 3e_C8.1 | 9797 | 257 | 146 | 96 | 96 | 0 · 2 · 0 | 25 | 28 | 3 | 1 / 35 | — |
| 3e_C8.2 | 9760 | 272 | 167 | 72 | 72 | 1 · 0 · 0 | 21 | 42 | 19 | 1 / 35 | 18 |
| 3e_C9.1 | 9963 | 293 | 197 | 65 | 65 | 3 · 0 · 0 | 3 | 40 | 133 | 0 / 27 | 59 |
| 3e_C9.2 · 1_besoin-et-algorithme | 0 | 0 | 0 | 0 | 0 | 0 · 0 · 0 | 0 | 0 | 0 | 0 / 0 | 34 |
| 3e_C9.2 · 3_station_2_programmer | 0 | 0 | 0 | 0 | 0 | 0 · 0 · 0 | 0 | 0 | 0 | 0 / 0 | 34 |
| 3e_C9.2 · _station_3_interaction | 0 | 0 | 0 | 0 | 0 | 0 · 0 · 0 | 0 | 0 | 0 | 0 / 0 | 34 |
| 3e_C9.2 · C8.3_station_4_recette | 0 | 0 | 0 | 0 | 0 | 0 · 0 · 0 | 0 | 0 | 0 | 0 / 0 | 34 |
| 3e_C9.2 · tion_alerte_cyclonique | 23565 | 944 | 372 | 416 | 411 | 9 · 5 · 0 | 143 | 62 | 237 | 4 / 41 | 34 |
| 4e_C7.1 | 8062 | 254 | 150 | 96 | 96 | 11 · 0 · 0 | 39 | 33 | 39 | 1 / 27 | 32 |
| 4e_C7.3 | 7778 | 240 | 143 | 76 | 76 | 2 · 1 · 0 | 30 | 44 | 2 | 2 / 27 | 19 |
| 4e_C7.4 | 7260 | 231 | 123 | 76 | 76 | 2 · 0 · 0 | 30 | 43 | 7 | 0 / 26 | 24 |
| 4e_C7.5 | 7289 | 233 | 143 | 73 | 73 | 1 · 0 · 0 | 25 | 41 | 59 | 1 / 27 | 27 |
| 4e_C7.7 | 6305 | 183 | 110 | 46 | 46 | 3 · 1 · 0 | 19 | 37 | 11 | 0 / 25 | 22 |
| 4e_C7.8 | 6970 | 204 | 135 | 33 | 33 | 1 · 0 · 0 | 17 | 41 | 6 | 0 / 26 | 21 |
| 4e_C8.1 | 11804 | 407 | 217 | 172 | 172 | 3 · 6 · 0 | 48 | 44 | 38 | 1 / 35 | 30 |
| 4e_C9.1 | 19400 | 764 | 374 | 326 | 322 | 13 · 8 · 0 | 98 | 64 | 287 | 1 / 33 | 54 |
| 5e_C7.1 | 6050 | 214 | 108 | 82 | 82 | 6 · 2 · 0 | 18 | 20 | 47 | 5 / 27 | 24 |
| 5e_C7.3 | 6125 | 178 | 109 | 46 | 46 | 2 · 2 · 0 | 18 | 40 | 3 | 0 / 26 | 18 |
| 5e_C7.4 | 5877 | 171 | 108 | 47 | 47 | 1 · 0 · 0 | 13 | 37 | 6 | 0 / 25 | 23 |
| 5e_C7.5 | 4850 | 134 | 78 | 37 | 37 | 2 · 0 · 0 | 14 | 31 | 41 | 1 / 23 | 19 |
| 5e_C8.1 | 6131 | 140 | 93 | 40 | 40 | 0 · 0 · 0 | 20 | 17 | 1 | 0 / 28 | — |
| 5e_C8.2 | 5729 | 152 | 102 | 30 | 30 | 1 · 0 · 0 | 14 | 23 | 12 | 0 / 24 | 16 |
| 5e_C9.1 | 6833 | 236 | 157 | 58 | 58 | 1 · 0 · 0 | 6 | 25 | 92 | 2 / 25 | 38 |
| **Total** | 225384 | 7325 | 4098 | 2452 | 2443 | | | 1024 | 1129 | 28 / 737 | 27 lot(s) |

### Où vit le gras du fil du texte (hors blocs d'outil)

| Zone | Passages |
|---|---:|
| correction | 1542 |
| texte | 903 |
| aide | 716 |
| fiche | 629 |
| à retenir | 523 |
| geste | 359 |
| question | 317 |
| ouverture | 291 |
| consigne | 291 |
| cours | 288 |
| prof | 87 |
| piège | 53 |
| volet | 13 |

### Ce que l'outil propose pour ce gras (une proposition, pas une décision)

| Proposition | Passages |
|---|---:|
| garder — libellé, réponse d'une correction, valeur, fiche, question | 3290 |
| à juger — insistance, phrase entière | 2292 |
| à la source — posé par un outil | 150 |
| v — négation ou restriction courte | 125 |
| n — mot du vocabulaire du lot, à sa première rencontre | 120 |
| retirer — notion déjà marquée plus haut | 31 |
| c — verbe d'une consigne | 4 |

## Ce qui ne se reprend pas dans la page

- **233 gras vivent dans un bloc posé par un outil** (entre « nom : début » et « nom : fin » : questions de la règle
  n°394, démonstrations, ateliers de représentation, films). Ils se corrigent à la source, puis le poseur est rejoué.
- **« exactement le même »** (166 fois) vient de `_outils/poser_versions_etayees.py` : même chose.
- **Quatre pages de `3e_C9.2`** (`station_1` à `station_4`) sont engendrées par `generer_les_quatre_pages.py` : aucun gras
  lu par le lecteur dans leur corps ; elles se reprennent par leur générateur.
- **Un soulignement hors code** : `<u>avant</u>`, `sequence_4e_C9_jardin-programme.html` (écart R11 du contrôle).

## L'ordre des vagues (une séquence par PR)

1. **Les pilotes**, un par thème, pour voir en classe : `3e_C9.1` (thème 3, livré avec cet audit) ; puis une séquence du
   thème 2 et une du thème 1.
2. **Les 34 autres séquences qui ont leur vocabulaire**, le thème 3 d'abord (26 séquences prêtes).
3. **Les 25 séquences sans vocabulaire** : `lexique-sequence` d'abord, dans la même PR que la revue.
4. Les séquences tenues par une autre session au moment d'une vague sont sautées, puis reprises (règle n°383).

Le suivi, séquence par séquence : `docs/chantiers/SUIVI_RELIEF.md`.

## Ce que l'audit ne mesure pas

- **Le choix des mots.** « n — mot du vocabulaire, à sa première rencontre » ne dit pas si le mot sert l'objectif de l'écran.
- **Les zones** sont lues d'après les classes des blocs (`retenir`, `correction`, `consigne`…). Une page qui nomme ses
  blocs autrement tombe dans « texte ». La zone « question » inclut les énoncés d'exercice (`.exo`, `.exercice`) : l'outil
  y garde tout, par prudence.
- **Le texte fabriqué par un script** (corrections écrites par `const QUESTIONS`, QCM) n'est pas lu.
- **Les capitales** : compte approché (mots de quatre lettres et plus, tout en capitales, hors une liste de sigles).
- **L'effet sur l'apprentissage.** Ce que la recherche établit et n'établit pas : `.claude/skills/mots-en-relief/references/recherche.md`.

## Depuis l'audit (24/12/2026, soir)

Trois séquences pilotes sont en ligne, une par thème : `3e_C9.1` (#1572), `3e_C6.1` (#1574), `3e_C1.1` (#1576). Leurs chiffres et
ce qu'elles ont appris sont au journal du 24/12/2026 et dans le skill. Les 57 autres attendent un passage en classe.

