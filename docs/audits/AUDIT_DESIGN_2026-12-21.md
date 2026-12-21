# Audit du design des trois thèmes — 21/12/2026 (neuf regards, 57 séquences et 12 TP)

*Demandé par Pascal le 21/12/2026 : « Installe tout cela [le plugin `ux-design` de `wondelai/skills`] et après fais un audit
du design et autres pour les trois thèmes pour toutes les séquences et TP. » Installation : skill
`audit-design-neuf-regards` et outil `_outils/audit_design.mjs` (réécrits de zéro, idées des neuf skills, MIT), banc 17 cas.
Ce rapport mesure et classe ; il propose des chantiers, il ne corrige rien. Mesure sur `main` à #1394, Chromium 158,
69 pages (57 `sequence_*.html`, dont la page tout-en-un et les quatre pages de la station de 3e_C9.2 ; 12 `tp_*.html`),
chacune ouverte à 390 px puis 1280 px, page complète (ce que l'élève voit en mission est lu à part, sur six témoins).*

## Résumé

| Mesure (`audit_design.mjs`) | Résultat | Lecture |
|---|---|---|
| T1 — corps sous 16 px (médiane des paragraphes visibles, 390 px) | **17 pages sur 69** (14,0 à 15,7 px) | pas un corps trop petit : des **textes secondaires à 0,84–0,92 em** (notes, « comme », « idée », légendes) plus nombreux que les paragraphes de 16 px |
| T2 — lignes de plus de 90 caractères au poste | 517 paragraphes dans 69 pages ; **médiane 74 caractères par ligne** (52 à 92) | la colonne de 940 px donne 70–75 caractères : dans la fourchette de la n°331 (45–90) ; les dépassements sont des paragraphes d'une ligne (pire : 223, Book Train) |
| T3 — interligne sous 1,4 | **0** | — |
| T4 — plus de 8 tailles de police | **57 pages sur 69** (médiane 11, jusqu'à 15) | **une hiérarchie sans échelle** : le gabarit commun pose .75, .82, .86, .88, .9, .92, .95, 1, 1.14, 1.45 em… |
| T5 — plus de deux familles | 1 (TP mBot2 : Verdana + deux monospaces) | — |
| H1 — pas exactement un `h1` | **0** | — |
| H2 — niveau de titre inversé | **3** (`sequence_C1.3-C1.4_SI_gestion_donnees`, Book Train, `tp_algorigrammes_domotique`) | un `h3` plus gros qu'un `h2` |
| C1 — cibles sous 44 × 44 px au téléphone | **1 669 sur 6 325 commandes (26 %)**, toutes les pages | **six familles de composants** (voir ci-dessous), pas 69 pages |
| M1 — commande sans nom | **0** | — |
| L1 — lien de la couleur du texte sans souligné | **0** | — |
| S1 — « Vérifier » sans zone d'état | **0** | chaque page a son `role="status"` |
| D1 — commandes au premier écran du téléphone | médiane 8 ; **21 pages au-delà de 10** (jusqu'à 18) | **l'en-tête des séquences** : jusqu'à 4 boutons d'outils et 12 étiquettes avant la première carte |
| E1 — espacements hors échelle de 4 px | **63 pages** : 14, 10, 6 px partout ; 18, 22, 11, 2, 7 | le gabarit commun (`.card{padding:14px 18px}`, marges 6 et 10) |

**Par thème** : thème 1 (12 pages) — T1 5, T4 10, 256 petites cibles, 2 pages à plus de 10 commandes ; thème 2 (17) — T1 5,
T4 16, 447, 8 ; thème 3 (40) — T1 7, T4 31, 966, 11. Les TP : 240 petites cibles sur 12 pages, **5 à 6 commandes au premier
écran** (14 pour `tp_algorigrammes_domotique`) — les TP en mission forcée (n°391) ont le premier écran le plus sobre du site.

## Les familles (ce qu'il faut corriger dans la source commune, pas page par page)

| Famille | Composant ou gabarit | Pages | Regard qui le voit |
|---|---|---|---|
| **F1 — champs de 34 px** | `input` de réponse (170 × 34 px), `input.q-ligne`, `select` : 383 cibles | toutes | HIG (44 pt), Norman (signifiant) |
| **F2 — résumés de volets à 25 px** | `summary` des aides, corrections, ressources : 236 cibles | toutes | HIG, Krug (« où cliquer ») |
| **F3 — liens de navigation à 32 px** | `#navharm a` (⌂ Accueil, 📖 Lexique…) et `a.btn` : 126 | toutes | HIG |
| **F4 — étiquettes de compétence à 31 px** | `span.badge[role=button]` (n°388, la bulle) : 77 | 60 séquences | HIG, Krug (une étiquette qui est un bouton) |
| **F5 — repères de 16 px dans les figures** | `button.fr-rep` (n°392, les numéros d'un film ou d'un objet 3D) : 62 ; `button.cac-fonction` 99 × 30, `cac-et` 24 px (chaîne à compléter) : 34 | 10 pages | HIG, n°370 (sous 24 px !) |
| **F6 — l'en-tête des séquences** | nav + 2 à 4 boutons (Imprimer, Sauvegarder, Effacer, Mode essentiel) + 8 à 12 étiquettes + CRCN + socle + durée avant la première carte | 60 séquences | Krug, Jobs, Refactoring UI (hiérarchie) |
| **F7 — l'échelle des tailles et des espaces** | 11 tailles de police en médiane, `padding` 14 / marges 6 et 10 | 63 pages | Refactoring UI, typographie |
| **F8 — textes secondaires à 0,84–0,92 em** | `.saved-note`, `.p3comme`, `.p3idee`, `.note-relue`, `figcaption`, `.version` | 17 pages sous 16 px de médiane | typographie (16 px au moins sur téléphone) |

## Six témoins, à 390 px, en mission (ce que l'élève voit vraiment)

*Un score sur 10 par regard, comme les skills d'origine (questions satisfaites, ramené sur 10) ; il ne sert qu'à comparer
d'une semaine à l'autre. Captures jouées dans Chromium (`navigator.webdriver` masqué : la page s'ouvre en mission).*

| Témoin | 1 Refactoring UI | 2 Typo | 3 Krug/Nielsen | 4 Norman | 5 HIG | 6 Micro | 7 Intention | 9 Jobs | Ce qui saute aux yeux |
|---|---|---|---|---|---|---|---|---|---|
| T1 · 5e_C1.1 Chengdu (séquence) | 6 | 8 | 6 | 8 | 6 | 8 | 7 | 6 | premier écran : 3 boutons d'outils, 11 étiquettes, la ligne CRCN, **puis** le titre de la carte ; l'élève ne lit « Ce que tu vas apprendre » qu'après 600 px |
| T1 · 3e_C3.1 Shenzhen (séquence) | 6 | 8 | 6 | 8 | 6 | 8 | 7 | 6 | même en-tête ; la carte « Avant de commencer » est bien la première chose lisible |
| T2 · 4e_C4.1 Jardin connecté (séquence) | 5 | 7 | 5 | 8 | 5 | 8 | 6 | 5 | **4 boutons d'outils et 12 étiquettes** avant la première carte ; écran 4 : un titre qui se coupe (« sans note ) » seul sur sa ligne, espace avant la parenthèse), 58 mots d'explication avant la première question |
| T2 · TP mBot2 (TP) | 7 | 6 | 8 | 8 | 5 | 8 | 7 | 8 | en-tête sobre (5 étiquettes), « écran 1 sur 48 » ; T5 : trois familles ; 169 cibles sous 44 px sur 370 (les champs de réponse) |
| T3 · 3e_C7.1 Capteur confort NY (séquence) | 8 | 8 | 8 | 7 | 7 | 9 | 8 | 8 | **l'écran d'activité est exemplaire** : une question, quatre choix, « Vérifier » orange et « Suivant » ; mais Q1 demande la température « du simulateur » sans le simulateur sur l'écran (gouffre d'évaluation, n°380) |
| T3 · TP du dé Onshape (TP) | 8 | 8 | 8 | 8 | 7 | 9 | 8 | 9 | **le meilleur premier écran du site** : titre, « écran 1 sur 83 », une phrase, un visuel ; le titre est écrit deux fois (barre de mission et `h1`) |

**Ce qui revient sur les six** : (1) l'en-tête des séquences est une page de fabrique avant d'être une page d'élève — codes,
CRCN, socle, outils — là où les TP forcés ouvrent sur le titre et un visuel ; (2) tout ce qui se touche sous 44 px vient de
six composants communs ; (3) les écrans d'activité en mission sont bons : une question, un bouton, un retour ; c'est le
premier écran et les textes secondaires qui pèsent. Les regards 7 (top design) et 8 (Lean UX) ne donnent pas de score par
page : le premier dit « chaque valeur se justifie » (T4, E1), le second est posé aux chantiers.

## Chantiers proposés, dans l'ordre (source commune d'abord)

- [ ] **Chantier D1 — le premier écran d'une séquence, à l'image d'un TP** : en mission, le premier écran montre le titre,
  une phrase et la carte « Avant de commencer » ; les étiquettes de codes, le CRCN, le socle et les boutons d'outils
  passent **après** (ou dans un volet « Pour le professeur » replié, ou dans la barre de mission comme les TP). Source :
  `_outils/mode_mission/mission.js` (ce que le premier écran montre) et les gabarits de séquence. *Hypothèse Lean* : si le
  premier écran ne montre qu'une chose, l'élève atteint la première consigne en deux gestes au lieu de quatre ; mesure :
  D1 (médiane 8 → 4) et le temps au premier « Vérifier » dans `banc_mission`. Une PR transversale, puis les 60 séquences
  régénérées ou reposées.
- [ ] **Chantier D2 — 44 px pour ce qui se touche, dans six composants** : `summary` (25 → 44 px : `min-height`, padding),
  `input`/`select` de réponse (34 → 44 px), `#navharm a` et `a.btn` (32 → 44), `span.badge[role=button]` (31 → 44 : ou
  **ne plus en faire un bouton** et ouvrir la bulle au toucher de la ligne), les repères `button.fr-rep` de 16 px
  (n°392 : 16 → 44 px de zone de toucher, trait inchangé : un `::before` transparent), `cac-fonction`/`cac-et` (30/24
  → 44). Sources : `_ressources-communes/`, `_outils/infobulle_competences/`, `_outils/film_2d/`, `chaine_a_completer/`,
  les gabarits. *Hypothèse* : moins de ratés au doigt ; mesure : C1 (1 669 → sous 200), `controle_zoom_espacement.mjs`
  (293 pages à cible < 24 px → 0 pour `fr-rep`). Une PR par composant.
- [x] **Chantier D3 — une échelle de tailles et d'espaces** *(fait le 21/12 au soir : § 5 du skill)* dans `identite-visuelle-commune` : cinq tailles (0,85 / 1 /
  1,15 / 1,35 / 1,6 em) et six espaces (4 / 8 / 12 / 16 / 24 / 32 px), **pour toute page neuve** ; les pages existantes
  ne bougent que quand un lot les reprend (T4 11 → 5, E1 → 0 sur les pages neuves). Une PR de skill ; pas de page.
- [ ] **Chantier D4 — 16 px au moins sur téléphone pour ce qui se lit** : les textes secondaires à 0,84–0,92 em (notes,
  « comme », « idée », légendes, `.version`) passent à 1 em sur téléphone (`@media (max-width: 480px)`) et gardent leur
  taille au poste. Source : les gabarits et `lisibilite_ecran/`. *Hypothèse* : la n°378 (l'élève qui lit mal) ; mesure :
  T1 (17 → 0).
- [x] **Chantier D5 — trois pages** *(fait le 21/12 au soir pour Book Train, le TP algorigrammes et le TP mBot2 — le défaut mesuré était un `h2` plus gros que le `h1` au téléphone ; la page du thème 1, réservée par Codex, reste à faire)* : les `h3` plus gros que les `h2` de `sequence_C1.3-C1.4_SI_gestion_donnees`, Book Train et
  `tp_algorigrammes_domotique` ; Book Train, un paragraphe de 223 caractères sur une ligne ; le TP mBot2, une famille de
  police en trop. Trois PR de thème.
- [ ] **Chantier D6 — les détails vus sur les témoins** : les titres qui se coupent sur un mot (« sans note ) ») —
  `text-wrap: balance` sur les `h2`/`h3` dans le gabarit commun, et l'espace avant la parenthèse ; le titre doublé des TP
  (barre de mission + `h1`) ; 3e_C7.1 Q1 qui parle du simulateur sans le montrer (n°380).
- [ ] **Règle en essai (Lean UX)** : l'outil `audit_design.mjs` entre dans la liste de `rapport_audit.py` (mesure, sortie 0)
  pour que D1, C1, T4 se lisent chaque dimanche ; la règle d'or « 44 px pour ce qui se touche » n'est proposée qu'après
  le chantier D2, mesurée.

## Avant / après (demande de Pascal du 21/12 : « constater les changements »)

Les captures « avant » des six témoins (premier écran et un écran d'activité, 390 px, en mission) sont dans
`docs/audits/design-2026-12-21/avant/`, et les mesures complètes dans `mesures_avant.json`. Après les chantiers, les mêmes
captures et la même mesure sont refaites dans `apres/` et `mesures_apres.json`, et la page `AVANT_APRES.html` du même
dossier met chaque paire côte à côte, avec l'écart chiffré sur les 69 pages et par témoin (chantiers D1, D2, D4 et D6
menés le 21/12 dans les composants communs : PR `fable/design-2026-12-21-premier-ecran`).

## Ce qui a tourné, ce qui n'a pas tourné (règle n°299)

**Exécuté** : `node _outils/audit_design.mjs --json` sur 69 pages (deux largeurs, 4 min) ; `tests_audit_design.mjs` 17 cas ;
six témoins ouverts en mission à 390 px (webdriver masqué), premier écran et un écran d'activité, lus à l'œil ; les familles
de petites cibles comptées par sélecteur ; les causes de T1 lues sur deux pages (tailles par élément).
**Non exécuté** : les 63 autres pages à l'œil ; le poste (1280 px) à l'œil ; un vrai téléphone ; un lecteur d'écran ; les
contrôles du site (contraste, zoom, focus, mouvement : leurs chiffres sont dans le rapport hebdomadaire du 20/12) ;
aucune correction.

## Tableau par page

| Page | Thème | Corps (px, médiane 390) | Car./ligne (médiane, poste) | Tailles | Cibles < 44 px / commandes | Commandes 1er écran | Hors échelle |
|---|---|---|---|---|---|---|---|
| `sequence_3e_C1.1-C1.4_tsinghua_feux` | 1 | 15.2 ⚠ | 72 | 8 | 25 / 90 | 10 | 6, 10, 14 |
| `sequence_4e_C1.1-C1.3_tsinghua_feux` | 1 | 16 | 74 | 8 | 19 / 85 | 7 | 6, 10, 14, 18 |
| `sequence_5e_C1.1-C1.6_chengdu_air` | 1 | 14.72 ⚠ | 74 | 12 ⚠ | 24 / 83 | 7 | 6, 10, 14 |
| `sequence_5e_C1.2_sainte_luce_freinage` | 1 | 16 | 64 | 11 ⚠ | 21 / 87 | 7 | 6, 10, 14, 18 |
| `sequence_C1.3-C1.4_SI_gestion_donnees` | 1 | 16 | 76 | 9 ⚠ | 21 / 128 | 9 | 2, 6, 7, 10, 11, 14 |
| `sequence_5e_C1.5-C1.6_le-compte-du-club` | 1 | 14.88 ⚠ | 83 | 10 ⚠ | 32 / 77 | 8 | 6, 10, 14, 18 |
| `sequence_3e_C2_pekin_borne` | 1 | 16 | 66 | 9 ⚠ | 17 / 66 | 7 | 6, 10, 14 |
| `sequence_4e_C2_hangzhou_borne` | 1 | 16 | 73 | 12 ⚠ | 19 / 114 | 8 | 6, 10, 14 |
| `sequence_5e_C2_shenzhen_station_velos` | 1 | 16 | 60 | 9 ⚠ | 13 / 60 | 9 | 2, 6, 7, 10, 11, 14 |
| `sequence_3e_C3.1-C3.4_shenzhen` | 1 | 15.2 ⚠ | 64 | 10 ⚠ | 23 / 83 | 11 ⚠ | 6, 10, 14 |
| `sequence_4e_C3.1-C3.3_hangzhou` | 1 | 15.2 ⚠ | 77 | 10 ⚠ | 22 / 82 | 10 | 6, 10, 14 |
| `sequence_5e_C3.1-C3.4_shanghai` | 1 | 16 | 81 | 10 ⚠ | 20 / 80 | 11 ⚠ | 6, 10, 14 |
| `sequence_3e_C4.1-C4.2_energie_station` | 2 | 16 | 65 | 11 ⚠ | 31 / 106 | 10 | 6, 10, 14, 22 |
| `sequence_3e_C4.3-C4.6_station_alerte_cyclonique` | 2 | 16 | 71 | 13 ⚠ | 45 / 140 | 12 ⚠ | 6, 10, 14, 22 |
| `sequence_3e_C4.7-C4.8_internet_sainte_luce` | 2 | 15.2 ⚠ | 62 | 13 ⚠ | 25 / 171 | 10 | 6, 10, 14, 22 |
| `sequence_3e_C4.7-C4.8_pont_numerique_packet_tracer` | 2 | 14.88 ⚠ | 64 | 13 ⚠ | 22 / 108 | 10 | 6, 10, 14, 22 |
| `sequence_4e_C4.1-C4.9_jardin_connecte` | 2 | 16 | 66 | 11 ⚠ | 52 / 114 | 18 ⚠ | 6, 10, 14, 22 |
| `sequence_4e_C4.1-C4.2-C4.4_book-train` | 2 | 16.32 | 77 | 11 ⚠ | 17 / 65 | 7 | 9, 10, 11, 14, 18, 26 |
| `sequence_4e_C4.7-C4.9_sos_serre_packet_tracer` | 2 | 16 | 78 | 13 ⚠ | 18 / 104 | 10 | 6, 10, 14, 22 |
| `sequence_5e_C4.1-C4.8_lampadaire_intelligent` | 2 | 16 | 65 | 15 ⚠ | 33 / 150 | 16 ⚠ | 6, 10, 11, 14, 18, 22 |
| `sequence_5e_C4.7-C4.8_reseau_local_packet_tracer` | 2 | 14.4 ⚠ | 83 | 13 ⚠ | 20 / 120 | 10 | 6, 10, 14, 22 |
| `sequence_3e_C5.1-C5.4_sos_station_reparer` | 2 | 15.2 ⚠ | 65 | 13 ⚠ | 39 / 119 | 12 ⚠ | 6, 10, 14, 22 |
| `sequence_4e_C5.1-C5.3_depanner_jardin` | 2 | 16 | 72 | 11 ⚠ | 18 / 105 | 11 ⚠ | 6, 10, 14, 22 |
| `sequence_5e_C5.1-C5.3_depanner_lampadaire` | 2 | 16 | 68 | 11 ⚠ | 17 / 69 | 11 ⚠ | 6, 10, 14, 22 |
| `sequence_3e_C6.1-C6.3_programmer_alerte` | 2 | 14.88 ⚠ | 72 | 13 ⚠ | 26 / 106 | 10 | 6, 10, 14, 22 |
| `sequence_3e_C6.2_auto_test_station` | 2 | 16 | 60 | 13 ⚠ | 22 / 104 | 9 | 6, 10, 14, 22 |
| `sequence_4e_C6.1-C6.3_ajuster_programme_jardin` | 2 | 16 | 78 | 12 ⚠ | 32 / 168 | 10 | 6, 10, 14, 22 |
| `tp_algorigrammes_domotique` | 2 | 16 | 88 | 8 | 15 / 37 | 14 ⚠ | 6, 14, 18 |
| `sequence_5e_C6.1-C6.3_programmer_lampadaire` | 2 | 16 | 69 | 11 ⚠ | 15 / 51 | 11 ⚠ | 2, 6, 7, 10, 11, 14, 22 |
| `sequence_3e_C7_capteur-confort-ny` | 3 | 16 | 69 | 11 ⚠ | 25 / 91 | 16 ⚠ | 6, 10, 14, 18 |
| `tp_3e_boitier_etanche` | 3 | 16 | 72 | 5 | 4 / 8 | 5 | — |
| `sequence_3e_C7.3_boitier-de-la-station` | 3 | 16 | 76 | 13 ⚠ | 35 / 85 | 8 | 6, 10, 14, 18 |
| `sequence_3e_C7.4_energie-de-la-station` | 3 | 16 | 74 | 11 ⚠ | 24 / 77 | 8 | 6, 10, 14, 18 |
| `sequence_3e_C7.5_station-a-equiper` | 3 | 16 | 72 | 9 ⚠ | 12 / 71 | 8 | 6, 10, 14, 18 |
| `tp_3e_boitier_etanche` | 3 | 16 | 75 | 5 | 4 / 8 | 5 | — |
| `sequence_3e_C7.7_produire-le-boitier` | 3 | 16 | 80 | 12 ⚠ | 22 / 73 | 8 | 6, 10, 14, 18 |
| `sequence_3e_C7.8_deux-stations` | 3 | 16 | 74 | 10 ⚠ | 25 / 96 | 8 | 6, 10, 14, 18 |
| `sequence_4e_C7_jardin-conception` | 3 | 16 | 78 | 9 ⚠ | 33 / 99 | 17 ⚠ | 6, 10, 14, 18 |
| `tp_4e_socle_assemblage` | 3 | 16 | 74 | 5 | 4 / 8 | 5 | — |
| `sequence_4e_C7.3_bac-du-jardin` | 3 | 16 | 65 | 11 ⚠ | 30 / 96 | 8 | 6, 10, 14, 18 |
| `sequence_4e_C7.4_energie-du-jardin` | 3 | 16 | 79 | 10 ⚠ | 24 / 121 | 8 | 6, 10, 14, 18 |
| `sequence_4e_C7.5_jardin-incomplet` | 3 | 16 | 74 | 9 ⚠ | 33 / 85 | 8 | 6, 10, 14, 18 |
| `tp_4e_socle_assemblage` | 3 | 16 | 77 | 5 | 4 / 8 | 5 | — |
| `sequence_4e_C7.7_support-du-capteur` | 3 | 16 | 75 | 11 ⚠ | 18 / 87 | 8 | 6, 10, 14, 18 |
| `sequence_4e_C7.8_le-jardin-publie` | 3 | 16 | 68 | 9 ⚠ | 25 / 86 | 8 | 6, 10, 14, 18 |
| `sequence_5e_C7_mini-projet-objet` | 3 | 16 | 78 | 8 | 20 / 63 | 13 ⚠ | 6, 10, 14, 18 |
| `tp_5e_de_calottes` | 3 | 16 | 62 | 5 | 4 / 8 | 5 | — |
| `sequence_5e_C7.3_banc-de-la-cour` | 3 | 16 | 77 | 11 ⚠ | 27 / 111 | 8 | 6, 10, 14, 18 |
| `sequence_5e_C7.4_indicateur-du-hall` | 3 | 16 | 78 | 10 ⚠ | 26 / 73 | 8 | 6, 10, 14, 18 |
| `sequence_5e_C7.5_eclairage-du-preau` | 3 | 15.2 ⚠ | 84 | 9 ⚠ | 26 / 65 | 8 | 6, 10, 14, 18 |
| `tp_5e_de_onshape` | 3 | 16 | 89 | 5 | 4 / 8 | 5 | — |
| `tp_3e_boitier_etanche` | 3 | 16 | 81 | 8 | 10 / 32 | 6 | 6, 9, 10, 14 |
| `tp_4e_socle_assemblage` | 3 | 16 | 71 | 9 ⚠ | 13 / 86 | 6 | 6, 9, 10, 14 |
| `tp_5e_de_calottes` | 3 | 16 | 80 | 9 ⚠ | 9 / 30 | 5 | 6, 9, 10, 14 |
| `tp_5e_de_onshape` | 3 | 16 | 70 | 8 | 8 / 81 | 5 | 6, 9, 10, 14 |
| `sequence_3e_C8.1_mat-de-la-station` | 3 | 16 | 66 | 10 ⚠ | 17 / 53 | 7 | 6, 10, 14, 18 |
| `sequence_3e_C8.2_mat-de-la-station` | 3 | 16 | 75 | 11 ⚠ | 26 / 86 | 8 | 6, 10, 14, 18 |
| `sequence_4e_C8_jardin-validation` | 3 | 16 | 75 | 10 ⚠ | 36 / 103 | 14 ⚠ | 6, 10, 14, 18 |
| `sequence_5e_C8.1_patere-du-hall` | 3 | 16 | 72 | 9 ⚠ | 20 / 80 | 7 | 6, 10, 14, 18 |
| `sequence_5e_C8.2_patere-du-hall` | 3 | 16 | 71 | 10 ⚠ | 24 / 84 | 7 | 6, 10, 14, 18 |
| `sequence_3e_C9.1_variables_types_systemes` | 3 | 15.68 ⚠ | 73 | 15 ⚠ | 19 / 106 | 12 ⚠ | 6, 10, 14, 22 |
| `tp_mbot2_python` | 3 | 14 ⚠ | 52 | 12 ⚠ | 161 / 359 | 5 | 9, 10, 13, 14 |
| `sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme` | 3 | 15.2 ⚠ | 74 | 13 ⚠ | 35 / 180 | 9 | 2, 6, 7, 10, 11, 14, 22 |
| `sequence_3e_C9.2-C8.3_station_2_programmer` | 3 | 16 | 70 | 11 ⚠ | 27 / 107 | 12 ⚠ | 6, 10, 14, 22 |
| `sequence_3e_C9.2-C8.3_station_3_interaction` | 3 | 14.4 ⚠ | 92 ⚠ | 11 ⚠ | 27 / 111 | 12 ⚠ | 6, 10, 14, 22 |
| `sequence_3e_C9.2-C8.3_station_4_recette` | 3 | 16 | 79 | 12 ⚠ | 28 / 163 | 12 ⚠ | 6, 10, 14, 22 |
| `sequence_3e_C9.2-C8.3_station_alerte_cyclonique` | 3 | 14.88 ⚠ | 76 | 13 ⚠ | 19 / 108 | 14 ⚠ | 2, 6, 7, 10, 11, 14, 22 |
| `sequence_4e_C9_jardin-programme` | 3 | 14.72 ⚠ | 68 | 13 ⚠ | 40 / 168 | 15 ⚠ | 6, 10, 14, 22 |
| `sequence_5e_C9.1-C9.3_boite_etiquetee` | 3 | 16 | 83 | 12 ⚠ | 18 / 89 | 14 ⚠ | 6, 10, 14, 22 |

## Suite du 21/12 au soir (« Oui continue » de Pascal)

| Chantier | Ce qui a été fait | Mesure |
|---|---|---|
| D5, thème 2 | Book Train et TP algorigrammes : au téléphone le `h1` reste plus gros que le `h2` ; pied de page à 75 caractères ; boutons dans la police de la page | H2 2 → 0 ; pire ligne de Book Train 223 → 139 |
| D5, thème 3 | TP mBot2 : consignes de 14,5 à 16 px ; une seule pile à chasse fixe ; boutons hérités | T1 14,5 → 16 px ; T5 3 → 2 familles |
| F5, chaîne à compléter | zone de toucher de 44 px autour des cases, dessin inchangé ; 8 séquences reposées | cibles sous 44 px 114 → 50 sur ces 8 pages, plus aucune case de chaîne |
| D3 | l'échelle (5 tailles, 6 espaces, 44 px au doigt) écrite dans `identite-visuelle-commune` § 5, pour les pages neuves | — (les pages existantes ne bougent pas pour cela seul) |

Reste : `sequence_C1.3-C1.4_SI_gestion_donnees` (thème 1, réservée par Codex) ; D1 sur les TP à jetons (54 commandes au
premier écran du TP mBot2) ; T4 et E1 sur les pages existantes, au fil des reprises.
