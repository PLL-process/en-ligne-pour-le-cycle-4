# Rapport de tests — Lot 3e_C9.2 + 3e_C8.3 « La station d'alerte cyclonique se programme »

Date : 2026-10-25 (**séances de 55 min** ; refonte v3 : 2026-08-26 ; v2 : 2026-08-21 ; 1re livraison : 2026-08-19) ·
Agent : Fable · Environnement : Chromium headless (Playwright 1.55),
viewport 1280×900 + émulation téléphone 390×844 · Suite : `tests_3e_C9.2-C8.3.mjs`
(committée dans ce dossier, rejouable : `node tests_3e_C9.2-C8.3.mjs .`).

> **Mise à jour du 05/11/2026 — le « fossé » entre ranger et rouvrir, comblé.** La reprise de la séance 4 disait « ouvre ton programme : son fichier est dans le dossier de ta classe » sans dire comment. Elle dit désormais le chemin, en trois gestes (Ouvrir → Depuis votre appareil → Ouvrir… ; Documents › ta classe, le même dossier qu'au geste 5 ; le fichier .ino, puis Oui) — le retour en blocs d'un .ino par ce chemin avait été vérifié le 04/10/2026 (journal) ; et la dernière capture du geste 5 rappelle de retenir ce chemin. Modifié dans la page tout-en-un, puis `python3 generer_les_quatre_pages.py`. `node tests_3e_C9.2-C8.3.mjs .` → **167 / 167** et `node tests_regle_311_3e_C9.2.mjs` → **34 / 34**, comme avant. Vittascience Arduino reste nécessaire ici (une vraie carte) : pas d'éditeur intégré.

> **Mise à jour du 31/10/2026 — règle d'or n°311, page tout-en-un : à partir de la séance 2, l'élève voit sa séance, pas le décor.**
> À partir de la séance 2 : titre, mission, le lien vers les quatre pages (navigation), barre d'outils, sélecteur de parcours, puis le
> volet replié « 📖 Rappel : la situation et ton hypothèse » (« Avant de commencer », billet d'entrée, étiquettes, identité, note du
> mode essentiel, situation et courrier de la mairie, problématique, hypothèses, choix de l'outil, façons de vivre la séquence).
> Restent dehors, outils des séances 3 à 8 : la progression, « 🌀 Le banc d'essai de la station » et le bandeau des tâches.
> Les quatre pages restent hors de la règle (pas d'onglets) : `generer_les_quatre_pages.py` a été adapté au nouvel ordre de la
> source et les redonne **à l'octet près** (vérifié avant et après, dans une copie).
> Banc `tests_regle_311_3e_C9.2.mjs` (relais du thème 3, puis banc commun du thème 1) : **9 / 9 + 34 / 34**.
> Suites du lot rejouées après le volet : `node tests_3e_C9.2-C8.3.mjs .` → **167 / 167** et `node tests_pont_en_h.mjs` → **37 / 37**, comme avant.

La suite **simule la séquence comme un élève** (méthode du « dé de 5e ») et prend
une **capture d'écran à chaque action** (35 captures : accueil, billet, chaque
activité validée, chaque état du banc — les quatre niveaux, les six frontières,
l'acquittement, le ré-armement, le chrono —, bilan, persistance croisée entre
pages, mode essentiel, loupe, QCM et ses scénarios, mobile). Les captures sont
livrées à part (non committées).

## 0. Redécoupage en huit séances de 55 min (24-25/10/2026) — 156/156 réussis

Décision de Pascal : une heure par semaine et par classe. Les quatre séances de
1 h 30 deviennent **huit séances de 55 min**, sans rien retirer : une activité par
séance (30 à 40 min annoncées), l'activité 3 (~70 min) coupée en deux parties
nommées entre le palier 2 et le palier 3 (« première partie » en séance 3, « suite »
en séance 4, avec une phrase de reprise). Les quatre pages découpées gardent leurs
noms de fichier et portent chacune deux séances (1-2, 3-4, 5-6, 7-8) ; elles sont
régénérées par `generer_les_quatre_pages.py`, réparé au passage (il ne tournait
plus sur la source depuis le passage du Bonus avant le bilan).

Suite rejouée en entier : **135/135 avant** le redécoupage, **156/156 après**. Les
tests qui ouvraient les onglets s2 à s4 ouvrent désormais s2 à s8 ; 21 tests
ajoutés :

| Test ajouté | Résultat |
|---|---|
| Activité 3 en deux parties nommées (première partie / suite), 35 + 35 min, panneaux s3 et s4 | ✅ |
| La coupe tombe entre le palier 2 et le palier 3 | ✅ |
| La suite s'ouvre sur une phrase de reprise, sans « tu as fait » (n°304) | ✅ |
| Règle n°101 : 7 boutons « séance suivante » (test existant, 3 → 7), chacun vers la séance suivante, aucun en séance 8 (ajouté) | ✅ |
| Passage séance 3 → séance 4 (de la première partie à la suite) | ✅ |
| Bandeau « 8 séances de 55 min », plus aucune trace de « 1 h 30 » ni « 90 min » | ✅ |
| 8 onglets, 8 panneaux · tableau de bord qui suit la séance ouverte | ✅ (2 tests) |
| Une sauvegarde écrite avec l'ancien découpage se relit sans erreur JS (réponses, progression 6/7, coches réparties sur les 8 séances) | ✅ (2 tests) |
| Chaque page découpée annonce ses deux séances (« 2 séances de 55 min »), les ancre sous leur en-tête, et la première mène à la seconde par un lien interne | ✅ (8 tests) |
| Page 2 : le lien « Séance 4 » amène l'en-tête de la séance 4 en haut de l'écran | ✅ |
| Mobile 390 px : les 8 séances s'ouvrent par leur onglet sans débord ; de la séance 1 à la 8 par les boutons | ✅ (2 tests) |

**Correction des seuils et broches d'avant (25/10/2026) — 164/164.** L'expérience ② de
l'activité 4 (« sous 100, puis au-dessus de 150 ») ne faisait jamais repartir le
buzzer, qui ne sonne qu'en ouragan majeur : elle dit désormais « redescends sous 178
(à 177), puis remonte à 178 ou plus ». Corrigés aussi : le critère de l'activité 2
(178 avant 118 avant 63), l'aide 2, les erreurs fréquentes et l'alt de l'activité 4
(buzzer au niveau 3), la planche `blocs_palier4_acquitter.svg` (« niveauAlerte = 3 »),
le corrigé du défi « anémomètre réel » (63, 118, 178), la fiche 🅰 de l'activité 3
(un seul montage, celui du programme de référence ; légende sous le schéma qui ne
dessine qu'un voyant), et deux renvois de la synthèse professeur (essai 13, 13
verdicts). 8 tests ajoutés : l'expérience ② rejouée telle qu'écrite (177 puis 178),
sa consigne, et un garde-fou qui refuse le retour des anciens seuils et broches
dans les cinq fichiers et dans la planche du palier 4.

**Schéma de câblage redessiné et QCM vérifié (25/10/2026) — 167/167.**
`Images/montage_station_grove.svg` ne montrait qu'une DEL « rouge » sur D3 : il est
redessiné d'après le programme de référence (A1, D2, I2C, D5, voyants D6 · D7 · D3 · D4),
en portrait pour le téléphone. Au QCM, cinq passages corrigés (question 2 « DEL sur D3 »,
alt de la question illustrée, question 10 « (niveau = 2) », exemple de la question 11
« vigilance → alerte », réfutation de la question 13 « DEL commandée par D3 ») et la
hauteur des figures plafonnée ; synthèse élève : buzzer au niveau 3. 3 tests ajoutés
(les huit branchements du schéma, plus de DEL unique, garde-fou sur les 30 questions).
`verif_qcm_coherence` : 30 q, 8/7/7/8, réfutations alignées · `controle_medias` vert.

Contrôles du dépôt après redécoupage : `controle_squelette` 0 refus (D1 à D6 : 0),
`controle_navigation_seances`, `controle_hierarchie`, `controle_regles_visibles`,
`controle_liens` (aucun lien mort), `controle_atteignabilite` (406/406),
`controle_debordement`, `controle_blocs_dessines`, `controle_impression` : verts.
`mesurer_temps_seances.py` : tout-en-un 8 × 55 = 440 min pour 285 min d'activités
(+155) ; chaque page découpée 2 × 55 = 110 min (+45, +40, +35, +35).
`verif_regles_audit.py` : 14 ✘ avant, 14 ✘ après, identiques ligne à ligne (n°298,
n°300, n°301 des pages 1 à 3 sans clôture, n°304, n°34 — tous antérieurs).
Playwright à 390 px sur les cinq fichiers : zéro erreur JS, débord 0, chaque séance
atteinte, passage d'une séance à la suivante, reprise après rechargement.

## 1. Tests automatisés exécutés — 113/113 réussis (refonte v3, 26/08/2026)

### Ce que la refonte v3 a ajouté à la suite (39 tests)

**L'échelle unique et les quatre niveaux (11 tests)**

| Test | Résultat |
|---|---|
| Act. 2 validée à **14/14** : trois seuils saisis (178, 118, 63) + le cas « sinon » + les 6 questions de lecture fine | ✅ |
| Banc : **VEILLE** à 40 km/h — vert seul, les trois autres voyants éteints | ✅ |
| Banc : **TEMPÊTE TROPICALE** à 90 — jaune seul, buzzer muet | ✅ |
| Banc : **OURAGAN** à 150 — orange seul, buzzer muet | ✅ |
| Banc : **OURAGAN MAJEUR** à 200 — rouge seul **+ buzzer** | ✅ |
| Invariant « un seul voyant à la fois » vérifié aux quatre paliers (vecteur des 4 DEL comparé à `[1,0,0,0]`, `[0,1,0,0]`, `[0,0,1,0]`, `[0,0,0,1]`) | ✅ |
| **Règle n°119** : le niveau est écrit **en toutes lettres** aux quatre paliers — jamais seulement une couleur | ✅ |
| Séance 2 : **une seule échelle**, affirmée dans la page ET vérifiée par l'absence de tout reste de la maquette 0-100 (`seuil_vigilance` introuvable) | ✅ |
| Séance 2 : les trois seuils Saffir-Simpson présents dans les paliers | ✅ |

**Les six frontières, une par une (6 tests)** — c'est le cœur de C8.3 :

| Frontière | Attendu | Résultat |
|---|---|---|
| 62 km/h | écran vert (veille) | ✅ |
| 63 km/h | écran jaune (tempête tropicale) | ✅ |
| 117 km/h | écran jaune | ✅ |
| 118 km/h | écran orange (ouragan) | ✅ |
| 177 km/h | écran orange | ✅ |
| 178 km/h | écran rouge (ouragan majeur) | ✅ |

**Les captures réelles Vittascience (16 tests)**

| Test | Résultat |
|---|---|
| Les **13 captures** sont référencées et chargées (7 de structure + 6 de frontières) | ✅ (13 tests) |
| **Règle n°117** : chaque capture porte un `alt` d'au moins 120 caractères | ✅ |
| La réserve est écrite noir sur blanc : le simulateur **dessine tous les voyants en vert** | ✅ |
| L'écart des **300 ms** du programme réel est expliqué dans la page, pas masqué | ✅ |

**Le découpage en quatre pages, règle d'or n°116 (14 tests)**

| Test | Résultat |
|---|---|
| **Aucune question perdue** : l'union des champs interactifs des 4 pages recouvre exactement les **76 champs** de la page tout-en-un | ✅ |
| Zéro erreur JS au chargement des quatre pages | ✅ |
| Chaque page ramène au tout-en-un, et porte les 4 onglets-liens | ✅ (8 tests) |
| **Persistance croisée** : une réponse écrite page 1, puis une autre page 4 — la page 1 relue ensuite a **conservé** la sienne | ✅ |
| Le rappel d'hypothèse écrit page 1 **remonte** jusqu'au bilan de la page 4 | ✅ |
| Le tout-en-un relit les réponses des **deux** pages | ✅ |
| Le tout-en-un propose les 4 pages (4 liens) | ✅ |

> Ce dernier groupe est celui qui compte le plus : le découpage introduit un risque
> réel de **perte de données**, une page pouvant écraser les réponses des autres en
> réécrivant la clé partagée. Le test a été écrit **avant** la livraison, et il a
> effectivement attrapé le défaut : la fonction de collecte ne fusionnait pas avec
> l'état déjà enregistré. Corrigé, puis re-vérifié dans les deux sens.

### Séquence — tests de fond, tous rejoués

| Test | Résultat |
|---|---|
| Chargement `file://` sans erreur JS (début et fin de parcours) | ✅ |
| Billet d'entrée sans note : feedback affiché, hors progression | ✅ |
| Activité 1 : 9/9 + justification exigée | ✅ |
| **Verrou expérientiel** : l'activité 3 est REFUSÉE tant que le banc n'a pas été manipulé (message explicite) | ✅ |
| Activité 3 validée après manipulations (verrous lecture + les 4 niveaux) | ✅ |
| Acquittement : buzzer muet, écran TOUJOURS rouge, voyant rouge TOUJOURS allumé | ✅ |
| Ré-armement : redescente à 50 puis remontée à 210 → le buzzer REPART sans appui | ✅ |
| Activités 4 et 5 validées (expériences tracées exigées pour la 4) | ✅ |
| Activité 6 : protocole rédigé exigé — 4 familles, dont **au moins 4 des 6 frontières** citées, + règle de décision | ✅ |
| Activité 7 : exécution réelle exigée — **6 frontières** + chrono tracés, **13 verdicts**, 6 attendus justes, PV | ✅ |
| Chrono de performance : franchissement de **178** mesuré, verdict CONFORME (< 1 s) | ✅ |
| Progression 7/7, coches ✔ des séances (8 depuis le 25/10/2026), rappel d'hypothèse au bilan | ✅ |
| **Sauvegarde/restauration** après rechargement : progression, réponses, verrous du banc | ✅ |
| Encadré jumelage : présent, replié par défaut (encadré interne compris), 5 ouragans cités (1938, Irene, Sandy, Henri, Ida), 2 tableaux, hors parcours obligatoire, limite du prototype nommée | ✅ (10 tests) |
| Règle n°4 : un SEUL bouton QCM · Règle n°86 : 3 défis bonus, 3 corrigés repliés | ✅ |
| Règle n°29 : mode essentiel masque référentiel + corrections | ✅ |
| Règle n°92 : loupe (clic → grand format, Échap → fermeture) | ✅ |
| Mobile 390 px : aucun défilement horizontal (débord = 0), zéro erreur JS | ✅ |
| Zéro lien local cassé (parcours `href/src/data` des **8 HTML** du lot) | ✅ |

### QCM (`qcm_3e_C9.2-C8.3_station_alerte_cyclonique.html`)

| Test | Résultat |
|---|---|
| 30 questions · 15 C9.2 / 15 C8.3 · 4 illustrées · grille complète | ✅ |
| Bonnes réponses réparties A/B/C/D = 8/7/7/8 ; `d[r]` vide et 3 réfutations non vides sur CHAQUE question (assertion sur les 30) | ✅ |
| Réponse correcte : correction complète (bonne réponse, explication, exemple, erreur fréquente, réfutation des distracteurs, à retenir) | ✅ |
| Question illustrée : le document s'affiche avec son alt | ✅ |
| Réponse fausse comptée · marquage 🔖 · modes 10 questions / ciblée C8.3 (15) / mes erreurs (1) | ✅ |
| Minuteur : démarrage auto à la 1re validation, pause qui fige | ✅ |
| Sauvegarde/reprise après rechargement (réponses + marquages) | ✅ |
| Zéro erreur JS sur tout le parcours | ✅ |

### Scénarios de notes (attendus calculés à la main, puis vérifiés en machine)

| Scénario | Attendu | Obtenu |
|---|---|---|
| S1 : 30/30 correctes | 20,0/20 · 100 % · 2 compétences « maîtrisées » | ✅ identique |
| S2 : 15 correctes + 15 incorrectes | 10,0/20 · 50 % | ✅ identique |
| S3 : 6 correctes + 6 incorrectes + 18 non répondues | 4,0/20 · 18 NR | ✅ identique |

### Synthèses

Chargement des deux synthèses (élève, professeur) sans erreur JS : ✅.

## 2. Contrôles statiques

- **Syntaxe JavaScript** : `new Function()` sur chaque bloc `<script>` de la
  séquence, des quatre pages et du QCM → OK.
- **Poids des médias** : 10 SVG originaux de 3,7 à 10,4 Ko + 15 captures PNG
  réelles (2 ArduBlock de 223 et 328 Ko ; 13 Vittascience de 34 à 129 Ko, soit
  924 Ko au total pour le dossier `Images/vittascience/`). Les captures doivent
  rester lisibles : leur poids est assumé et déclaré ;
  `<title>/<desc>` accessibles dans chaque SVG.
- **Matrice de couverture** : les 30 questions rattachées à une notion enseignée ;
  aucune notion essentielle sans question ; aucune question hors séquence.
- **Aucun envoi réseau** : sauvegardes localStorage uniquement
  (`seq_3eC92-3eC83_station-alerte` / `qcm_3eC92-3eC83_station-alerte`), pages
  autonomes hors ligne. Seul l'`iframe` Vittascience sort, et son absence est
  prévue (repli déplié).

## 3. Programme de référence — ce qui a été vérifié, et ce qui ne l'a pas été

- **Vérification syntaxique C++ complète, faite dans cette session** :
  `station_alerte_cyclonique.ino` compilé avec `g++ -std=c++17 -fsyntax-only
  -Wall -Wextra` sur des bouchons Arduino (`pinMode`, `digitalWrite`, `map`,
  `millis`, LCD Grove) → **zéro erreur, zéro avertissement**. Cela prouve la
  syntaxe et la cohérence des types, **pas** la taille en mémoire AVR.
- **Compilation AVR : NON refaite dans cette session.** Le chiffre du 19/08/2026
  (`text 6764 · data 176 · bss 393` pour `arduino:avr:uno`) porte sur la version
  **v2** du programme. La v3 a renommé les seuils (`SEUIL_JAUNE / SEUIL_ORANGE /
  SEUIL_ROUGE`, pour coller aux blocs réels) et **ajouté la pulsation** des
  voyants : le binaire a donc changé. `arduino-cli` n'est pas atteignable depuis
  l'environnement de production de ce lot (téléchargement refusé) ; la
  recompilation reste **à faire sur le poste enseignant** avec le banc Docker
  fourni. C'est consigné ici plutôt que déclaré fait.

## 4. Contrôles restant manuels (non exécutés — à faire par un humain)

- `docker compose build && docker compose run --rm compile station_alerte_cyclonique`
  sur le poste enseignant, pour re-prouver la compilation AVR de la v3 ;
- test sur appareils réels (iOS/Android, tablette) — seul le viewport a été émulé ;
- **version 🅰 au labo** : le montage Grove complet (A1 potentiomètre, D2 bouton,
  D3 orange, D4 rouge, D5 buzzer, D6 vert, D7 jaune, LCD I2C) et le téléversement
  depuis Vittascience ;
- **accès réseau** : vérifier que `fr.vittascience.com` n'est pas filtré par le
  réseau du collège AVANT la séance 3 (sinon, le repli hors-ligne prend le relais) ;
- le **formulaire `/learn/form`** de Vittascience (déclaration publique de la
  ressource) : contenu rédigé et prêt, **non soumis** ;
- relecture orthotypographique humaine ; rendu GitHub Pages après publication.

## 5. Échecs

Aucun test exécuté en échec au moment de la remise (113/113). La suite complète a
été rejouée intégralement, pas seulement les tests ajoutés.

**Deux défauts ont été trouvés et corrigés pendant cette campagne**, tous deux par
des tests écrits avant la livraison :

1. **Le chrono de performance ne franchissait plus aucun seuil.** Il passait de
   140 à 160 km/h — deux valeurs qui, sur la nouvelle échelle, appartiennent au
   MÊME niveau (ouragan). La mesure ne se déclenchait donc jamais et restait
   bloquée sur « mesure en cours ». Corrigé : 170 → 185, de part et d'autre de 178.
   *Un changement de seuils avait rendu muet un dispositif qui, lui, n'avait pas
   changé d'une ligne.*
2. **La trace d'exécution de l'activité 5 était incohérente** avec sa propre
   question : la question parlait de 71 et 95 km/h, la trace affichait 97, 103,
   126, 161, et le niveau annoncé ne correspondait à aucun seuil de la v3.
   Réécrite pour porter un diagnostic exact et vérifiable (58 → 186, niveau bloqué
   à 0 sur toute la plage 63-117, niveaux 2 et 3 corrects), ce qui isole le défaut
   sur le seul test « ≥ 63 ».

## Reprise du 31/10/2026 — le lien vers les quatre pages replié dans le volet « Rappel » (règle d'or n°311)

Sur la page tout-en-un, le bloc « 📚 Cette page contient la séquence entière … les quatre pages » restait visible sous le titre à
toutes les séances. Il fait désormais partie de l'ouverture : dans le volet `details.rappel-ouverture`, visible à la séance 1,
replié dès la séance 2, jamais supprimé ; il ne s'imprime pas. Sur les pages 2 à 4, le lien miroir « 📄 La séquence entière en une
seule page » se replie dans un `details` fermé (la page 1 le garde visible) : `generer_les_quatre_pages.py`, pages régénérées.

- `node tests_regle_311_3e_C9.2.mjs` : **34 / 34** (`#vers-quatre-pages` n'est plus déclaré parmi les outils hors volet).
- `node tests_3e_C9.2-C8.3.mjs` : **167 / 167** (le compte des quatre liens tient, visibles ou repliés).
- `controle_squelette.mjs` sur les cinq pages : 0 refus, D6 à 0. `controle_impression.mjs` : 0 page refusée ; `controle_impression_papier.py` à jour.
- Contrôles Python verts : liens, hiérarchie, règles visibles, unités, sigles, compétences, navigation des séances.
- Regardé dans Chromium : séance 1 (bloc visible dans le volet ouvert), séance 2 et 8 (replié), page 2 à 390 px.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Révision du 15/11/2026 (ligne 39 du suivi) — boutons radio, replis, aération

Les 62 listes déroulantes qui posaient une question sont des groupes de boutons radio (règle d'or n°300) ; les quatre pages
engendrées les reçoivent par `generer_les_quatre_pages.py`, avec le script qui donne sa valeur au groupe (il passe avant le
premier `<style>`, dans la partie recopiée). Le rappel du cahier des charges, les captures des gestes, le programme de
référence, le tableau du montage et le Bonus sont repliés ; l'aération passe de 48 écarts à 0.

Les bancs n'ont pas changé de questions : un shim `_groupesRadio(page)` en tête de `tests_3e_C9.2-C8.3.mjs` et de
`tests_pont_en_h.mjs` traduit `selectOption` en un clic sur le bouton radio ; un choix par rang (`{index: n}`) suit l'ordre
d'origine des propositions (`ORIGINE`), puisque le mélange change leur place.

- `node tests_3e_C9.2-C8.3.mjs .` : **167 / 167**, comme avant.
- `node tests_regle_311_3e_C9.2.mjs` : **34 / 34**.
- `node tests_pont_en_h.mjs` : **37 / 37**.
- `node _outils/mode_mission/banc_generique.mjs` sur les cinq pages : jouées écran par écran, aucun refus.
- `verif_regles_audit.py` : 0 ✘ sur la page tout-en-un ; les pages 1 à 3 gardent leur ✘ n°301 (le bilan est à la page 4).
- `audit_aeration.py --strict` : 0 sur les cinq pages. `controle_impression_papier.py` : à jour.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Révision du 15/11/2026, suite — la longueur des bonnes réponses, le pourquoi des erreurs

85 propositions fausses s'allongent d'une raison plausible (la bonne réponse était la plus longue dans 33 questions sur 48) ;
le mode mission reçoit 135 pourquoi (`mission_3e_C9.2.json`), recopiés dans les quatre pages. Le banc garde ses questions :
l'ordre d'origine (`ORIGINE`) suit les nouveaux libellés.

- `node tests_3e_C9.2-C8.3.mjs .` : **167 / 167**.
- `node tests_regle_311_3e_C9.2.mjs` : **34 / 34**.
- `node tests_pont_en_h.mjs` : **37 / 37**.
- `node _outils/mode_mission/banc_generique.mjs --detail` sur les cinq pages : chaque mauvaise proposition jouée a son
  pourquoi (135 / 135 sur la page tout-en-un ; 60, 15, 27 et 33 sur les quatre pages), aucun refus.
- `audit_aeration.py --strict` : 0 sur les cinq pages.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 26/11/2026 — Quatre questions de plus sur document, et un billet de sortie (n°345, n°330)

**Ce qui a changé.** Le QCM avait 4 questions illustrées sur 30 (chantier D1) : les questions 15 (la trace du moniteur
série), 19 et 20 (le courrier de la mairie) et 26 (la recette d'un groupe) se lisent maintenant sur un document dessiné
pour le téléphone, calculé depuis `station_alerte_cyclonique.ino` par `documents_qcm.py`. La q15 avait un pourquoi faux
(« 103 et 126 sont bien mesurés », pour une trace qui affiche 71, 95 et 131) : il dit « 71, 95 et 131 ». Le sigle CAN de
son explication est écrit en clair. La séquence n'avait pas de billet de sortie (chantier P1) : il est posé dans la page
tout-en-un, à la séance 8, juste avant le Bonus — le ventilateur automatique de la salle de technologie — et
`generer_les_quatre_pages.py` le reporte sur la page 4 (les pages 1 à 3 n'ont pas changé).

**Exécuté.**
- `node tests_3e_C9.2-C8.3.mjs .` : **172 / 172** (167 avant ; le test « 4 illustrées » passe à 8 ; quatre tests neufs :
  les documents du lot, présents et décrits ; `documents_qcm.py --verifier` ; la forme et la place du billet, sur la page
  4 seulement ; la réponse écrite page 4 relue dans le tout-en-un).
- `node tests_regle_311_3e_C9.2.mjs` : **34 / 34** · `node tests_pont_en_h.mjs` : **37 / 37**.
- `controle_question_seule.py --strict` : 0 refus, D1 0 ; P1 reste signalé sur les pages 1 à 3, qui ne portent pas la
  dernière séance (l'outil lit chaque page à part : corrigé dans `_outils/` par une PR transversale).
- `balayer_questions_qcm.mjs --apres` : 30 questions à 390 px, 0 écart ; `controle_schemas.mjs` : 0 ✘, aucun ⚠ sur un
  `doc_…` ; les trois documents regardés à 312 px.
- `controle_entete_qcm`, `controle_banque_qcm`, `controle_effectifs_qcm` (le manifeste dit 8 illustrées),
  `controle_unites`, `controle_sigles`, `controle_indices_qcm`, `controle_longueurs` (comme `main`), `verif_qcm_coherence`,
  `poser.py --verifier`, `poser_entrainement_melange --verifier`, `verif_regles_audit.py`, `audit_aeration.py --strict`,
  `controle_squelette.mjs`, `mode_mission/banc_generique.mjs`, `enrichir.py --verifier-tout`,
  `controle_impression_papier.py`, `controle_liens.py` : verts.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C9.2-C8.3.mjs →  ══ 172 / 172 tests réussis · 35 captures dans /tmp/captures_station ══
- tests_pont_en_h.mjs →  ══ 37 / 37 tests réussis ══
- tests_regle_311_3e_C9.2.mjs →  ══ 3e_C9.2 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ | S5:vu,lien ok,l=390,✔ | S6:vu,lien ok,l=390,✔ | S7:vu,lien ok,l=390,✔ | S8:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 11/12/2026 — les planches des paliers sont des captures réelles (règle d'or n°308)

Les quatre planches dessinées `Images/blocs_palier1…4_*.svg` sont retirées ; six captures réelles de Vittascience
(`Images/vittascience/bloc_vitta_palier*.png`) les remplacent dans la page complète et, par
`generer_les_quatre_pages.py`, dans les stations 2 et 3. Les consignes des paliers nomment les blocs par leur vrai
libellé. Le test « la planche du palier 4 fait sonner le buzzer au niveau 3 » lit désormais le texte alternatif de la
capture ; un test de plus refuse tout retour d'un `blocs_palier*.svg`.

- `node tests_3e_C9.2-C8.3.mjs .` : **173 / 173**.
- `node tests_regle_311_3e_C9.2.mjs` : **34 / 34**.
- `python3 _outils/controle_blocs_dessines.py` : aucun dessin hors registre ; les trois lignes du lot sont sorties du
  registre `EN_ATTENTE`.
- Lu à 390 px et à 1 280 px : sur un écran étroit, chaque capture garde la taille de l'écran de Vittascience et défile
  dans son cadre ; la page ne défile pas de côté.
- Non exécuté : les quatre programmes de palier n'ont pas été joués au simulateur de Vittascience ni téléversés ; le code
  Arduino que Vittascience engendre pour chacun a été lu.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 20 notion(s) — algorithme, cahier des charges, capteur, critère, non-régression, procès-verbal, prototype, recette, seuil, sous-programme, trace, élaborer, événement ; 6 vigilance(s) ; 2 lien(s) logique(s) ; 23 verbe(s) de consigne ; 11 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 139 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **451 gras dans le fil du texte.** 407 gardés, dont 83 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **39 retirés** (le mot reste, la balise part) : « commandes », « système réel », « humain », « la station », « seuils du cahier des charges fictif », « scénario pédagogique fictif inspiré de situations réelles », « la pluie, la houle et la trajectoire », « avec les consignes de sécurité », « qui engage », « remontent la côte Est », « métro et bus arrêtés par précaution », « Ce n'est pas le vent qui a… », « restes », « le danger n'était pas la force du… », « notre », « mêmes », « mêmes », « construire et éprouver ton programme », « vivre la station complète », « Même échelle des deux côtés », « mêmes seuils », « pulsent », « Complète cette ligne du cahier des charges… », « colonne par colonne », « compte sur le dessin », « on teste le seuil le plus haut… », « Seules ces formes-là sont des symboles », « toujours écrit en toutes lettres », « tout reste faisable », « Chacun impose l'état des SEPT sorties », « en toutes lettres », « moitié », « toutes », « deux », « testant chaque palier au simulateur », « Trois lignes de trace ont suffi à… », « trois seuils × deux essais chacun », « algorigramme », « palier par palier ».
- **7 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 3 notions (« verbe à l'infinitif », « événement », « sous-programme ») ; 3 vigilances (« et », « avant », « le plus haut d'abord ») ; 1 verbe de consigne (« Complète »).
- **Vocabulaire** : « verbe à l'infinitif ». Lexique régénéré.
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 (nuit) — La page entière et ses quatre pages disent la même chose

- **La page entière** reçoit ce que seule la page 3 avait : les gestes dans Vittascience pour le palier 4 (captures, « Tu dois voir », « Pourquoi »), avec la mention « Internet, sinon le banc de la page », et le programme attendu dans la correction. Une seule donnée : `demonstrations_3e_C9.2.json`.
- **Les quatre pages**, régénérées : mots en relief et leurs définitions, reprise au début de la séance (n°369), numéro d'exercice juste, retour sur les nombres à jour.
- **Le générateur** pose aussi la feuille des démonstrations et le bloc des reliefs. Une correction de script qui ne trouve plus sa ligne l'arrête : `simSetVent` avait changé de forme le 22/12, et la page 1 aurait levé une erreur.
- `tests_3e_C9.2-C8.3.mjs` 175 / 175 ; n°311 34 / 34 ; lecture de l'algorigramme 112 ; mini-labo 377 ; pont en H 37 / 37. Deux bancs lisaient aussi le QCM et s'arrêtaient : corrigés, association 248, ergonomie 320. Relancé deux fois, le générateur écrit les mêmes pages.
- Papier : 37 pages A4 pour les quatre, comme avant ; la page entière, 7.

Non exécuté : Vittascience en ligne, un vrai téléphone, Safari, un lecteur d'écran, une classe.

## 25/12/2026 — six valeurs de frontière réellement repérées, activité 6 (Sentinelle, n°334 et 340)

- Avant : 4 sous-chaînes sur 6 suffisaient (même des valeurs 162, 163, 1117, 1118, 1177, 1178). Reproduit dans Chrome, page 4 : 5/5 et activité validée malgré ces six faux nombres. Banc 40/80 sur les cinq pages.
- Après : le contrôle cherche les six valeurs numériques entières distinctes du scénario (62, 63, 117, 118, 177, 178), pas leurs sous-chaînes. Retours 0 à 6/6, nombres proches/négatifs/décimaux voisins et notations exponentielles rejetés ; ordre libre, paires avec / ou tiret, décimaux entiers et unités accolées acceptés. Les mentions de performance et interaction demeurent requises. Le texte concis n'est plus refusé pour sa longueur et la rédaction du protocole reste à relire : résultats attendus, quatre familles et règle de décision. Les 13 essais RÉELS de l'activité 7 dans le banc simulé restent inchangés.
- Seuil des cinq réponses à choix 5/5 intact. La page affiche séparément le résultat des choix, le contrôle des six valeurs et le statut du texte. Une ancienne validation incorrecte est retirée sur la page qui contient le protocole, sans effacer les saisies.
- Générateur original : baseline 4/4 pages à l'octet près ; régénération du candidat, puis 4/4 reposes exactes. Les banques de voix (24 fichiers audio lus pour vérification, SHA tous exacts), les blocs Mission/voix, les médias et les autres scripts sont inchangés. Syntaxe Node sur chaque page et sur test existant, réussie.
- Banc `node banc_six_frontieres_protocole.mjs` : 80/80 contrôles (16 × 5), contre 40/80 avant. Le test Playwright existant est aligné sur ce nouveau contrôle ; son exécution intégrale locale reste non réalisée, binaire Chromium absent. Chrome avant ; recette après déploiement.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 28 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot (déjà rouge avant la passe, même résultat : tests_3e_C9.2-C8.3.mjs — rejoué sur le lot avant la passe : même résultat).
