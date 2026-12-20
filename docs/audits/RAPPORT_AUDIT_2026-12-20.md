# Rapport d'audit des trois thèmes — 2026-12-20

*Écrit par `_outils/rapport_audit.py` (complet). Il mesure et classe ; il ne corrige rien. Les décisions sont à la fin.*

## Résumé

| | Compte | Priorité |
|---|---|---|
| Contrôles bloquants rouges | 1 (controle_tactile.py) | P1 |
| Codes À VÉRIFIER / ABSENT | 0 | P1 |
| Codes COUVERT sans preuve au QCM (0 question marquée, QCM marqué par code) | 0 sur 59 | P1 |
| Codes COUVERT dont la preuve n'est pas mesurable (QCM non marqué par code, ou absent de la racine) | 8 sur 59 | décision |
| ✘ de règles d'or (à cribler) | 1 sur 1 pages | P2 |
| Codes EXISTANT À AMÉLIORER | 0 | P2 |
| Fichiers qu'une régénération changerait | 35 | P2 |
| Anomalies notées dans la matrice | 110 codes | P3 |

## Depuis la semaine dernière

*Rapport précédent : `RAPPORT_AUDIT_2026-12-18.md` (main à #1275, mesuré le vendredi 18/12 à 7 h 20 Martinique). Celui-ci : **la tâche du dimanche a tourné à son heure** — dimanche 20/12/2026, 17 h 35 (Martinique, 21 h 35 UTC), `--complet --generateurs` sur `main` à #1376 (`63311dcc6`). **Pendant la mesure** (17 h 36 → 18 h 02), #1377 (journal) et #1378 (la veille de ce rapport) ont été fusionnées : toutes les lignes du résumé valent pour `main` à #1376. Chromium 158 ; `axe-core` 4.10.2 installé dans le bac à sable (outil de contrôle, non versionné) : `controle_axe.mjs` a tourné. Durée : 26 minutes. La dérive des générateurs a été rejouée à part dans une seconde copie, générateur par générateur, pour lire le sens de chaque écart (voir le crible). Un rapport porte la date de sa mesure (décision du 03/12).*

| Ligne du résumé | 18/12 | 20/12 | Lecture |
|---|---|---|---|
| Contrôles bloquants rouges | 2 (`controle_regles_visibles.py`, `controle_tactile.py`) | **1** (`controle_tactile.py`) | `regles_visibles` réglé (#1292, le tableau de bord exempté) ; **`tactile` 6 → 1** : les pages Copilot et les quatre maquettes sont réglées (#1289, #1292) ; **un neuf** : `5e_C1.2/activite_crcn_donnees_freinage_5e_C1.2.html`, un champ sans la règle des 16 px (iOS zoome) — thème 1, sous réservation de Codex |
| Codes À VÉRIFIER / ABSENT | 0 | **0** | — |
| Codes COUVERT sans preuve au QCM | 0 sur 59 | **0 sur 59** | — |
| Codes COUVERT dont la preuve n'est pas mesurable | 8 sur 59 | **8 sur 59** | les mêmes huit ; chantier 6 du 03/12 toujours non fait |
| ✘ de règles d'or | 4 sur 4 pages (n°300 : 3, n°54 : 1) | **1 sur 1 page** (n°33 : 4e_C4.1) | **les quatre du 18/12 sont réglés** (n°300 : #1293, #1294 ; n°54 : #1291) ; **un neuf** : le jardin connecté 4e_C4.1 porte quatre corrections écrites en un seul paragraphe de 149 à 313 mots (voir le crible) |
| Séquences propres sur 56 (`bilan_revision.py`) | 50 | **49** | 4e_C4.1 sort (n°33) ; les quatre pages du 18/12 rentrent, mais 5e_C2.1, 3e_C7.1, 3e_C7.3, 3e_C7.4, 3e_C7.5 et 5e_C7.1 gardent des écarts d'aération |
| Codes EXISTANT À AMÉLIORER | 0 | **0** | — |
| Fichiers qu'une régénération changerait | 0 | **35** | **une seule cause pour 28 d'entre eux** : le bloc des voix (n°379, #1373 « toutes les consignes s'écoutent ») a été posé dans toutes les pages par `voix_consignes/poser.py`, et aucun générateur ne le connaît — comme `__horsLigne384` le 05/12. Les sept autres : **le générateur de 3e_C9.2 prend un commentaire pour le titre** (quatre pages, voir le crible) et trois pages du thème 1 en retard d'un identifiant d'épingle |
| Contrôles rouges non bloquants | 18 | **3** | **réglés** (#1289 à #1297, les sept chantiers du 18/12) : `hierarchie`, `unites`, `sigles`, `fichiers_telechargeables`, `atteignabilite`, `licence`, `mode_mission`, `flux_animes`, `schema_sous_les_yeux`, `schemas`, `regle4`, `verrous` (120 → 0), `contraste_liens`, `impression` (les deux du 18/12) ; **restent** : `sauvegarde_locale` (2 TP de CAO, **contrôle périmé par le bloc des voix**), `impression.mjs` (un neuf : `ipconfig` dans la synthèse professeur de 4e_C4.1), `axe` (3 reculs, la démo des étiquettes, la même qu'au 18/12) |
| `controle_axe.mjs` | ✘ 7 reculs (425 pages) | **✘ 3 reculs** (426 pages) | les quatre maquettes sont réglées ; reste `_ressources-communes/etiquettes/demo-etiquettes.html` (contraste 2, `main`, 20 régions) |
| Anomalies notées dans la matrice | 110 codes | **110** | — |
| Registre | 378 numéros, prochain n°391 | **380 numéros, prochain n°393** | **n°391 clé de voûte** (une question par écran : TP en mission forcée, séquences ouvertes en mission, #1344), **n°392 clé de voûte** (les numéros d'un film ou d'un objet 3D se touchent, #1348, #1351) |

**Règles en essai, mesurées aujourd'hui** (elles ne refusent rien) :

| Règle | 18/12 | 20/12 | Lecture |
|---|---|---|---|
| n°369 · n°372 — « Ce qui compte revient » (`controle_reprise_espacee.py`) | 0 sur 138 séances ; 0 bilan | **0 sur 138 séances ; 0 bilan** — ✅ | inchangé ; la mesure en classe reste à faire |
| n°371 — le QCM entrelace (`mesurer_entrelacement.py`) | 70 sur 70 ; 69 par blocs | **70 sur 70 ; 69 par blocs** (médiane 2) | inchangé, par décision |
| n°370 — lisible à 200 % et lettres espacées (`controle_zoom_espacement.mjs`) | 0 défilent ; 18 coupent ; 293 cibles < 24 px | **0 ; 5 ; 293** (398 pages) | **18 → 5** : le chantier 6 du 18/12 (#1297, le contrôle ne compte plus un texte qui n'est pas coupé) ; les cinq restants sont tous `div.cac-dessin` (le dessin de la chaîne à compléter) — un seul composant commun |
| n°377 · n°378 — densité de lecture (`audit_densite_lecture.py`) | médiane 948 mots (7,4 min) ; 62 séances sur 200 > 1 200 ; 45 % | **médiane 950 (7,4 min) ; 64 sur 200 > 1 200 ; 45 %** | **+2 séances** : les activités « adresse IP » (#1338, #1340, #1341) ajoutent du texte à 5e_C4.1 séance 5 et 3e_C4.7 séance 1 ; les cinq plus lourdes : 3e_C7.1 séance 4 (2 258), 3e_C8.1 séance 3 (2 060), 5e_C1.2 séance 4 (1 925), 5e_C4.1 séance 6 (1 892), 3e_C4.7-C4.8 séance 3 (1 853). Banc : 10 cas verts |
| n°380 — l'écran montre ce dont il parle | 81 % (883 sur 1 087) | **81 % (885 sur 1 091)** | même lecture |
| n°379 — une consigne s'écoute (`controle_voix_consignes.py`) | 67 sur 572 (11,7 %) ; 13 pages à voix naturelle | **576 sur 576 (100 %)** ; 92 pages à voix naturelle ; 2 à la synthèse du navigateur seule | **#1373 : 426 voix Piper en une PR**, le « dit » écrit par `dire.py` ; les deux pages à synthèse seule sont les deux dont la voix n'a pas été produite — à lire |
| n°381 — une couleur dit la même chose partout (`controle_jetons_couleurs.py`) | J1 : 0 | **J1 : 0** | — |
| lisibilité dys (`controle_lisibilite_dys.mjs`) | I1 397 dans 57 pages (188 dans les TP CAO), M1 44, J1 0, L1 1, S1 1 ; interligne 1,55 | **I1 204 dans 53 pages**, M1 44, J1 0, L1 1, S1 1 ; interligne 1,55 (336 pages) | **397 → 204** : les quatre TP de CAO sans italique (#1293, chantier « ce que tu dois voir » réglé dans `build_tp.py`) ; le reste épars |
| **propositions jumelles** (`controle_propositions_jumelles.py`, neuf, veille du jour) | — | **J1 0 · J2 32 dans 16 pages · J3 0** (76 banques, 2 301 questions) | première mesure : aucune proposition en double ; les 32 « à un mot près » sont des choix réels (« topologie en ligne / en étoile ») |

**Suivi des chantiers de l'audit premium du 05/12** : consignes à voix Piper — **53 séquences sur 60** citent un fichier `.ogg` (5 sur 60 au 18/12 ; #1373) ; séance pilote 4e_C9.1 séance 2 — **1 774 mots visibles**, inchangé depuis le 10/12 (2 696 au départ, −34 %), les quatre séances toujours au-dessus des 1 200 (1 432 / 1 774 / 1 661 / 1 393).

**PR fusionnées dans l'intervalle** (#1283 → #1378, **95 PR** en deux jours et demi). Les grandes lignes : le **18/12** — **les sept chantiers de l'audit du 18/12 faits le jour même** (#1289 à #1297 : les pages Copilot et les maquettes aux gabarits communs, les synthèses réseaux reposées, la n°300 appliquée, les TP de CAO sans italique, les liens, unités et repères, le contrôle du zoom), puis **« le mode mission dit quoi faire ensuite »** sur 26 séquences (#1300 à #1326) ; le **19/12** — le **Smart City Lab** du lampadaire à hauteur de 5e (#1327, #1328), **le fichier autonome** devient un outil commun avec son banc et deux skills (#1329, #1332), l'algorigramme et la voix de 5e_C6.1 (#1333 à #1335), **trois activités « adresse IP » sur et sans Packet Tracer** (#1338, #1340, #1341), **111 images allégées** (208 Mo → 67 Mo, #1343) ; le **20/12** — **deux clés de voûte** (n°391 une question par écran, #1344 ; n°392 les numéros se touchent, #1348, #1351), **Manim** pour les films 2D (#1346, #1352), **les animations uniformes en six vagues** (chaque objet 3D parle et a son film 2D, #1353 à #1364), les gestes Packet Tracer en film narré (#1366 à #1370), **toutes les consignes s'écoutent** (#1373), la révision pointilleuse (#1372), **37 situations « À toi de décider » du thème 1** (#1376, Codex), la veille de ce rapport (#1378).

**Ce que ça veut dire.** La semaine est la plus courte (deux jours et demi) et la plus nette : **les sept chantiers du 18/12 ont été faits dans la journée**, et le tableau des rouges passe de vingt à quatre. Ce qui remonte aujourd'hui vient **d'un seul geste** — la pose du bloc des voix dans toutes les pages (#1373) — lu par trois endroits qui ne le connaissent pas : la dérive des générateurs (28 fichiers « changeraient » parce qu'une régénération perdrait leurs voix), `controle_sauvegarde_locale.py` (la préférence « Plus lent » lue comme une sauvegarde d'élève) et le générateur de 3e_C9.2 (une phrase de `mission.js` qui contient `<h1>` est prise pour le titre : **une régénération effacerait le titre des quatre pages**). C'est la même histoire que `__horsLigne384` (05/12) et `__infobulleComp` (18/12) : **un bloc commun posé partout doit, le jour même, être connu des générateurs, des contrôles et de la dérive**. Côté élève : rien ne bloque une séquence ; un champ qui zoome sur une activité de 5e, quatre corrections en pavé, un mot de code qui disparaît sur le papier. La voix est passée de 11,7 % à 100 % des consignes.

## 1. Couverture (pédagogie) — 114 codes

| Thème | COMPLET ET VALIDABLE | COUVERT PAR UNE SÉQUENCE MUTUALISÉE |
|---|---|---|
| 1 | 14 | 17 |
| 2 | 16 | 28 |
| 3 | 25 | 14 |

### Codes non complets

| Code | Statut | Priorité | Ce que dit la matrice |
|---|---|---|---|

### Codes COUVERT par mutualisation : la preuve au QCM

Preuve retenue : au moins deux questions du QCM du lot principal marquées du code (`c:"Cx.y"`). Zéro = couvert sans preuve (P1). La mesure ne vaut que pour les QCM qui marquent leurs questions par code (convention des lots du thème 1) ; ailleurs elle dit « non marqué » — ce qui est une décision à prendre, pas un défaut.

| Code | Thème | Lot principal | Questions marquées | Note de la matrice |
|---|---|---|---|---|
| 3e_C7.6 | 3 | atelier-cao | *pas de QCM à la racine du lot* | atelier CAO — TP nº4 « Le boîtier étanche », mutualisé entre les trois niveaux |
| 4e_C7.6 | 3 | atelier-cao | *pas de QCM à la racine du lot* | atelier CAO — TP nº2 « Le dé sur sa pointe », mutualisé entre les trois niveaux |
| 4e_C8.2 | 3 | 4e_C8.1 | *QCM non marqué par code* | 4e_C8.1 |
| 4e_C8.3 | 3 | 4e_C8.1 | *QCM non marqué par code* | 4e_C8.1 |
| 5e_C7.2 | 3 | atelier-cao | *pas de QCM à la racine du lot* | atelier CAO — TP nº1 bis « Le dé, en mieux » |
| 5e_C7.6 | 3 | atelier-cao | *pas de QCM à la racine du lot* | atelier CAO — TP nº1 « Le dé », mutualisé entre les trois niveaux |
| 5e_C9.2 | 3 | 5e_C9.1 | *QCM non marqué par code* |  |
| 5e_C9.3 | 3 | 5e_C9.1 | *QCM non marqué par code* |  |
| 3e_C1.2 | 1 | 3e_C1.1 | 7 | 3e_C1.1 |
| 3e_C1.3 | 1 | 3e_C1.5 | 10 | 3e_C1.1 |
| 3e_C1.4 | 1 | 3e_C1.5 | 10 | 3e_C1.1 |
| 3e_C3.2 | 1 | 3e_C3.1 | 7 |  |
| 3e_C3.3 | 1 | 3e_C3.1 | 8 |  |
| 3e_C3.4 | 1 | 3e_C3.1 | 7 |  |
| 3e_C4.2 | 2 | 3e_C4.1 | 15 | 3e_C4.1 |
| 3e_C4.4 | 2 | 3e_C4.3 | 8 | 3e_C4.3 |
| 3e_C4.5 | 2 | 3e_C4.3 | 8 | 3e_C4.3 |
| 3e_C4.6 | 2 | 3e_C4.3 | 8 | 3e_C4.3 |
| 3e_C5.2 | 2 | 3e_C5.1 | 8 | 3e_C5.1 |
| 3e_C5.3 | 2 | 3e_C5.1 | 8 | 3e_C5.1 |
| 3e_C5.4 | 2 | 3e_C5.1 | 8 | 3e_C5.1 |
| 3e_C6.3 | 2 | 3e_C6.1 | 15 | 3e_C6.1 |
| 3e_C7.2 | 3 | 3e_C7.1 | 3 | 3e_C7.1 (enseigné, activités 6 et 7) · 3e_C7.6 (évalué, 10 questions) |
| 3e_C8.3 | 3 | 3e_C9.2 | 15 |  |
| 4e_C1.2 | 1 | 4e_C1.1 | 9 | 4e_C1.1 |
| 4e_C1.3 | 1 | 4e_C1.1 | 12 | 4e_C1.1 |
| 4e_C2.2 | 1 | 4e_C2.1 | 30 |  |
| 4e_C3.2 | 1 | 4e_C3.1 | 10 |  |
| 4e_C3.3 | 1 | 4e_C3.1 | 9 |  |
| 4e_C4.2 | 2 | 4e_C4.1 | 4 | 4e_C4.1 |
| 4e_C4.3 | 2 | 4e_C4.1 | 3 | 4e_C4.1 |
| 4e_C4.4 | 2 | 4e_C4.1 | 8 | 4e_C4.1 |
| 4e_C4.5 | 2 | 4e_C4.1 | 4 | 4e_C4.1 |
| 4e_C4.6 | 2 | 4e_C4.1 | 4 | 4e_C4.1 |
| 4e_C4.8 | 2 | 4e_C4.7 | 10 | 4e_C4.7 |
| 4e_C4.9 | 2 | 4e_C4.7 | 10 | 4e_C4.7 |
| 4e_C5.2 | 2 | 4e_C5.1 | 10 | 4e_C5.1 |
| 4e_C5.3 | 2 | 4e_C5.1 | 10 | 4e_C5.1 |
| 4e_C6.3 | 2 | 4e_C6.1 | 15 | 4e_C6.1 |
| 4e_C7.2 | 3 | 4e_C7.1 | 4 | 4e_C7.1 |
| 4e_C9.2 | 3 | 4e_C9.1 | 10 | 4e_C9.1 |
| 4e_C9.3 | 3 | 4e_C9.1 | 10 | 4e_C9.1 |
| 5e_C1.4 | 1 | 5e_C1.3 | 14 | Mutualisé avec 5e_C1.3 (README pointeur en place). |
| 5e_C1.6 | 1 | 5e_C1.5 | 15 | Croisement déclaré avec 4e_C1.4 (cybersécurité V16) — pointeur manquant. |
| 5e_C2.2 | 1 | 5e_C2.1 | 15 |  |
| 5e_C3.2 | 1 | 5e_C3.1 | 7 |  |
| 5e_C3.3 | 1 | 5e_C3.1 | 8 |  |
| 5e_C3.4 | 1 | 5e_C3.1 | 7 |  |
| 5e_C4.2 | 2 | 5e_C4.1 | 5 | 5e_C4.1 |
| 5e_C4.3 | 2 | 5e_C4.1 | 5 | 5e_C4.1 |
| 5e_C4.4 | 2 | 5e_C4.1 | 4 | 5e_C4.1 |
| 5e_C4.5 | 2 | 5e_C4.1 | 4 | 5e_C4.1 |
| 5e_C4.6 | 2 | 5e_C4.1 | 5 | 5e_C4.1 |
| 5e_C4.8 | 2 | 5e_C4.1 | 18 | 5e_C4.7 |
| 5e_C5.2 | 2 | 5e_C5.1 | 10 | 5e_C5.1 |
| 5e_C5.3 | 2 | 5e_C5.1 | 10 | 5e_C5.1 |
| 5e_C6.2 | 2 | 5e_C6.1 | 10 | 5e_C6.1 |
| 5e_C6.3 | 2 | 5e_C6.1 | 10 | 5e_C6.1 |
| 5e_C8.3 | 3 | 5e_C7.1 | 10 | 5e_C7.1 |

## 2. Règles d'or (`verif_regles_audit.py`, sortie 0)

| Règle | ✘ | Pages | Thèmes | Exemple de message | Lecture |
|---|---|---|---|---|---|
| n°33 | 1 | 1 | T2:1 | 4 pavés de plus de 110 mots — texte à aérer | à lire page par page |

### Par page

| Page | Thème | Règles en ✘ |
|---|---|---|
| 4e_C4.1/sequence_4e_C4.1-C4.9_jardin_connecte.html | 2 | n°33 |

### Crible du 20/12/2026 (vrai défaut / contrôle périmé) (Fable, après la sortie complète de `verif_regles_audit.py`, `bilan_revision.py`, et chaque contrôle rouge relancé à part ; chaque ✘ lu sur sa page et dans son historique `git log` ; la dérive rejouée à part dans une copie, générateur par générateur, puis les poseurs rejoués dans la copie pour lire ce qui reste)

*Ce qui tenait au 18/12 : les deux lignes de règles d'or sont réglées, barrées avec leur PR. Les ✘ neufs sont datés des 19 et 20/12 — les activités « adresse IP », le bloc des voix, les films et objets 3D.*

| Règle | Verdict | Ce qu'il faut faire | Taille |
|---|---|---|---|
| **n°33** (4e_C4.1 jardin connecté : 4 pavés de 149 à 313 mots) | **Vrai défaut, petit.** Les quatre sont des « Correction complète » écrites en un seul `<p>` à retours `<br>` (activités 2, 3, 4 et 4 bis : les chaînes, l'humidité, les trois pannes, l'adresse IP). Le 18/12 jugeait la même forme « corrections en bloc » (hiérarchie H2) ; ici le pavé passe le seuil des 110 mots de la n°33 depuis que l'activité 4 bis « Même rue ou pas ? » (#1340) a grossi la correction des pannes. | Chaque correction devient une liste (un item par question ou par panne) ; une PR thème 2. | 1 page |
| ~~**n°300** (3e_C7.1, 5e_C7.1, 5e_C2.1)~~ | **Réglé** : #1293 (thème 3), #1294 (Shenzhen). | — | 0 |
| ~~**n°54** (3e_C6.2)~~ | **Réglé** : #1291. | — | 0 |

**Hors règles d'or, criblé aussi.** Trois contrôles non bloquants, un bloquant, et la dérive ; **la moitié vient du bloc des voix (#1373)**.

- **Dérive des générateurs : 35 fichiers, trois causes.** (1) **28 fichiers ne changeraient que par la perte du bloc des voix** (n°379 : les 21 ateliers et 3 cahiers des représentations, les 4 TP de CAO, les 3 ateliers de planification — vérifié : `voix_consignes/poser.py` rejoué dans la copie après les générateurs, ces 24 + 4 redeviennent identiques, les trois ateliers aussi). **Sens : une pose d'outil que la source ignore** — comme `__horsLigne384` le 05/12 (réglé en appelant `hors_ligne/poser.py` depuis `build.py` et après les générateurs dans `rapport_audit.py`). À faire pareil : `build_tp.py`, `build_atelier.py` et `generer_les_quatre_pages.py` appellent `voix_consignes.poser` (thème 3, aujourd'hui) ; `build.py` du thème 1 aussi, **après la fin de Codex** (thème 1 réservé) ; et `rapport_audit.py` repose les voix et les contre-épreuves du thème 1 (`_transfert/poser.py`, #1376 : « après régénération, relancer ») dans sa copie, comme il repose la n°384. (2) **Les quatre pages de 3e_C9.2 : le générateur est cassé par #1373.** `generer_les_quatre_pages.py` cherche le titre par `ligne("<h1>")`, la première ligne qui *contient* `<h1>` ; depuis #1373, `mission.js` (posé dans la source tout-en-un) porte un commentaire « … ouvrait sous son `<h1>`, l'élève ne lisait jamais le nom de sa séquence » **avant** le vrai titre : **une régénération remplacerait le `<h1>` des quatre pages par ce bout de commentaire**. Et la source porte depuis #1325 des « Relis la phrase du cahier des charges… » (le mode mission dit quoi faire ensuite) que les quatre pages n'ont pas : **pages en retard sur leur source**. Sens : corriger le générateur (le titre est la ligne qui *commence* par `<h1>`), y appeler le poseur des voix, puis régénérer. (3) **Trois pages du thème 1** (`cahier_3e`, `cahier_5e`, `atelier_3e_fast`) en retard d'un identifiant de schéma épinglé (`fa-stat2-epingle` → `fa-stat2-bis-epingle`, deux lignes chacune) : **pages en retard sur leur source**, à régénérer — **après la fin de Codex** (thème 1 réservé, `CHANTIERS_EN_COURS.md`). | Deux PR (thème 3 ; outils), une en attente (thème 1).
- **`controle_tactile.py` ✘ 1 (P1)** — `5e_C1.2/activite_crcn_donnees_freinage_5e_C1.2.html`, un champ sans la règle des 16 px : la page a reçu un champ avec les 37 situations « À toi de décider » (#1376, Codex, 20/12). **Vrai défaut d'une ligne**, thème 1 — **réservé par Codex (en cours)** : en attente de sa fin, ou à lui signaler. | Une ligne, en attente.
- **`controle_sauvegarde_locale.py` ✘ 2** — `tp_3e_boitier_etanche.html` et `tp_5e_de_onshape.html` « stockent sans moyen d'effacer, sans note poste partagé ». Les deux TP n'enregistrent **rien** de l'élève (pas de clé `atelier-cao:`) ; ce que le contrôle lit, c'est `localStorage.setItem("voix-consignes-lent", …)` — la préférence « 🐢 Plus lent » du bloc des voix (#1373), le même bloc dans toutes les pages. Les deux autres TP passent parce qu'ils ont une sauvegarde et son bouton. **Contrôle périmé** : le bloc des voix se retire avant la mesure, comme le bloc du mode mission depuis le 25/11 (« ce contrôle juge ce que LA PAGE enregistre »). | Une ligne d'outil + banc.
- **`controle_impression.mjs` ✘ 1** — `4e_C4.1/Synthèses/synthese_professeur_4e_C4.1-C4.9.html`, un `code` « ipconfig » sombre sur fond sombre à l'impression (1,02 : 1). Le mot est arrivé avec l'activité 4 bis (#1340, 19/12) dans une synthèse professeur qui n'a pas la règle `code` de la palette papier. **Vrai défaut, un jeton.** | Une ligne, thème 2 (avec la n°33 : même lot 4e_C4.1).
- **`controle_axe.mjs` ✘ 3 reculs** — `_ressources-communes/etiquettes/demo-etiquettes.html`, **la même qu'au 18/12** (contraste 2 nœuds, pas de `main`, 20 régions) : le chantier 1 du 18/12 a pris les pages Copilot et les maquettes, pas la démo. Une page de démonstration des étiquettes n°388 : elle sert de modèle, autant qu'elle soit propre. **Vrai défaut, trois retouches.** | Une page, transversale.
- **Règles en essai (n°370), 5 textes coupés** : tous `div.cac-dessin` (la chaîne à compléter dessinée), 18 → 5 depuis #1297. Un seul composant commun (`_outils/chaine_a_completer/`). | Une PR d'outil, à part.
- **Codes COUVERT non mesurables (8)** : inchangés ; chantier 6 du 03/12 non fait (décision pour Pascal).
- **Registre** : `registre_regles.py` ✅ — 380 numéros, aucun en double, prochain n°393. Deux clés de voûte en un jour : n°391 (une question par écran), n°392 (les numéros se touchent). Quinze règles en essai.

**Lecture d'ensemble.** Les chantiers du 18/12 ont été faits dans la journée (#1289 à #1297), et c'est la première semaine où **aucune ligne du crible précédent ne tient encore**. Les quatre rouges du jour ont **une cause pour trois d'entre eux** : le bloc des voix (#1373) — posé partout par un poseur, ignoré des générateurs (28 fichiers de dérive), lu par `controle_sauvegarde_locale.py` comme une sauvegarde (2 TP), et dont une phrase casse le générateur de 3e_C9.2 (4 pages). La règle de fabrique écrite le 18/12 pour les témoins `window.__…` vaut pour tout bloc commun : **le jour où un poseur pose un bloc dans toutes les pages, la même PR l'inscrit dans les générateurs (ou dans la liste des poseurs rejoués après eux), dans les contrôles qui lisent le `localStorage`, et dans la dérive de `rapport_audit.py`** — à écrire dans `controle-qualite-lot`. Le reste est petit et neuf : quatre corrections en pavé et un mot de code sur le papier (4e_C4.1, l'activité « adresse IP »), un champ sans 16 px (thème 1, Codex), la démo des étiquettes.

## 3. Contrôles du site (technique)

| Contrôle | Sortie | Dernière ligne | Priorité si rouge |
|---|---|---|---|
| `controle_liens.py` | ✅ 0 | ✅ aucun lien mort, aucune ancre introuvable dans le périmètre regardé | P1 |
| `controle_regles_visibles.py` | ✅ 0 | ✅ aucune page lue par un élève ne laisse voir la fabrique (règle d'or n°309) | P1 |
| `controle_tactile.py` | ✘ 1 | ✘ 1 écart(s) : 185 pages à champs, 24 pages à lien d'évitement, 5 gabarits | P1 |
| `controle_hierarchie.py` | ✅ 0 | 199 page(s) lues · ✅ aucune énumération en ligne, aucun mur sans repère, aucun paragraphe tout en gras, aucune cellule-pavé, aucun item-pavé, aucun pavé hors séquence | P2 |
| `controle_mode_essentiel.py` | ✅ 0 | ✅ en mode essentiel, aucune carte ne se réduit à son titre | P2 |
| `controle_debordement.py` | ✅ 0 | 199 page(s) lues · ✅ aucun tableau de 3 colonnes ou plus sans filet mobile | P2 |
| `controle_competences.py` | ✅ 0 | ✅ chaque compétence du CRCN se lit en toutes lettres, et chaque étiquette la détaille au survol — intitulé, cadre, « Ici : » (règle d'or n°314) | P2 |
| `controle_formulations.py` | ✅ 0 | Toute autre façon d'écrire une formulation échappe à ce contrôle. | P2 |
| `controle_impression_papier.py` | ✅ 0 | ✅ chaque séquence s'imprime en fiche papier, à jour | P2 |
| `controle_boutons_vivants.py` | ✅ 0 | ✅ chaque bouton appelle une fonction qui existe dans sa page | P2 |
| `controle_longueurs.py` | ✅ 0 | Aucune banque signalée. | P2 |
| `controle_regle4.py` | ✅ 0 | ✅ toute séquence close par « Prêt·e à t'entraîner » puis « Bonus », un seul bouton QCM | P2 |
| `controle_medias.py` | ✅ 0 | ✅ chaque image du dépôt a une provenance écrite, et aucune n'est promise en vain | P1 |
| `controle_sigles.py` | ✅ 0 | ✅ chaque sigle garde ses capitales (règle d'or n°313) | P2 |
| `controle_unites.py` | ✅ 0 | ✅ chaque unité est nommée en toutes lettres dans son activité, son tableau, sa question ou son schéma (règle d'or n°312) | P2 |
| `controle_fichiers_telechargeables.py` | ✅ 0 | ✅ chaque fichier nommé dans une séquence se prend d'un clic | P2 |
| `controle_atteignabilite.py` | ✅ 0 | ✅ toute page du dépôt est atteignable depuis l'index, hors tolérées déclarées | P2 |
| `controle_rapports_tests.py` | ✅ 0 | ✅ aucun rapport n'attribue ses résultats à un script absent | P2 |
| `controle_blocs_dessines.py` | ✅ 0 | 510 page(s) lues · 2 dessin(s) en attente · ✅ aucun dessin de blocs hors registre | P2 |
| `controle_schemas.mjs` | ✅ 0 | charge (mesure, hors score) : 123 schéma(s) sur 721 au-dessus du repère (9 entités ou 12 flèches) · médiane 4 entité(s), 38 mot(s) | P2 |
| `controle_sauvegarde_locale.py` | ✘ 1 | ✘ une page qui garde les réponses de l'élève doit savoir les effacer et prévenir du poste partagé | P2 |
| `controle_gestes_outil.py` | ✅ 0 | ✅ chaque encart « les N gestes » nomme l'outil de sa page et se tient à sa porte | P2 |
| `controle_licence.py` | ✅ 0 | ✓ licence : 433 pages portent la mention, LICENSE.md présent | P2 |
| `controle_ordre_propositions.py` | ✅ 0 | ✅ nulle part la bonne réponse ne se devine à sa place | P2 |
| `controle_mode_mission.py` | ✅ 0 | ✅ chaque page élève porte le mode mission, celui de la source, une fois | P2 |
| `controle_schema_sous_les_yeux.py` | ✅ 0 | 0 ✘ (renvoi explicite vers un schéma qui n'est pas dans le bloc) · 26 ⚠ (schéma nommé sans figure : à juger) · 3 ⚠ S3 (schéma replié) · 17 page(s) concernées · 18 bloc(s) jugés justes (--juges pour les lire) | P2 |
| `controle_flux_animes.py` | ✅ 0 | 753 fichier(s) lus, 68 portent un nom de fonction · ✅ chaque chaîne a ses flux animés | P2 |
| `controle_correction_complete.py` | ✅ 0 | 4 K1 (aucune correction) · 3 K2 (correction sans la production) · 5 K3 (fichier non donné) · 6 page(s) | P2 |
| `controle_correction_illustree.py` | ✅ 0 | 0 D1 (schéma muet sans le complet) · 0 D2 (dessin attendu non montré) · 5 D3 (sans correction) · 5 page(s) · 11 bloc(s) jugés justes | P2 |
| `controle_chaine_a_completer.py` | ✅ 0 | ✅ chaque chaîne à compléter utilise l'outil commun, à jour, et ses étapes sont complètes | P2 |
| `registre_regles.py` | ✅ 0 | ✅ aucun numéro de règle d'or n'est défini deux fois (380 numéros lus, prochain n°393) | P2 |
| `controle_consigne_question.py` | ✅ 0 | 14 C1 (énoncé sans consigne) · 9 C2 (tableau ou grille sans consigne) · 18 page(s) | P2 |
| `controle_mouvement.py` | ✅ 0 | 361 page(s) animée(s), 1109 animation(s) · ⚠ M1 0 sans repli « moins de mouvement » · ⚠ M2 0 page(s) dont une boucle sans fin ne s'arrête pas · 22 image(s) SVG en boucle | P2 |
| `controle_consignes_a_la_ligne.py` | ✅ 0 | 281 page(s) lues · 579 consigne(s) · N1 étapes numérotées sur une ligne : 0 · N2 actions enchaînées : 8 · N3 actions jointes par « et » (à juger) : 28 · 4 page(s) à reprendre | P2 |
| `audit_densite_lecture.py` | ✅ 0 | Bilan n°378 (en essai) : séances > 1200 mots 64/200 · blocs > 150 mots 45 % · blocs ≥ 60 mots sans visuel 81 % | P2 |
| `controle_voix_consignes.py` | ✅ 0 | Bilan n°379 (en essai) : consignes avec 🔊 576/576 (100.0 %) · voix du navigateur seule 2 · V 0 · A 0 | P2 |
| `controle_jetons_couleurs.py` | ✅ 0 | Bilan n°381 (en essai) : J1 0 dans 0 pages · sans palette 78 · couleurs distinctes 688 · isolées 460 | P2 |
| `controle_site_garde.py` | ✅ 0 | hors-ligne (n°384) : 428 page(s) lue(s) · 428 à jour · 0 posée(s) ou mise(s) à jour · 0 en attente (autres sessions) · 0 refus | P2 |
| `controle_cle_reponses.py` | ✅ 0 | 📏 mesure (en essai) : aucune clé n'est refusée ; un ⚠ désigne une habitude d'écriture à relire, pas un hasard | P2 |
| `controle_definition_circulaire.py` | ✅ 0 | 📏 mesure (en essai) : rien n'est refusé sans --strict | P2 |
| `controle_focus_visible.py` | ✅ 0 | 📏 mesure (en essai) : rien n'est refusé sans --strict | P2 |
| `controle_labos.py` | ✅ 0 | ✅ chaque séance s'ouvre sur ses activités ; chaque labo annonce « facultatif » et sa durée | P2 |
| `controle_squelette.mjs` | ✅ 0 | ✅ chaque séquence montre son ouverture au premier écran et sa clôture à la dernière séance, dans l'ordre | P1 |
| `controle_hors_ligne.mjs` | ✅ 0 | ✅ aucune page ne dépend du réseau pour s'afficher, et chaque activité en ligne le dit | P1 |
| `controle_impression.mjs` | ✘ 1 |      s'imprime pas : il disparaît, et la laser dépense sa cartouche à le cacher. | P2 |
| `controle_verrous.mjs` | ✅ 0 | ✅ aucun verrou expérientiel ouvert au chargement | P2 |
| `controle_contraste_liens.mjs` | ✅ 0 | ✅ chaque lien de chaque page se lit sur son fond réel | P2 |
| `controle_code_colore.mjs` | ✅ 0 | ✅ chaque listing de code est en couleurs, comme dans un IDE (194 listing(s), 18 page(s) ; règle d'or n°13) | P2 |
| `controle_indices_qcm.mjs` | ✅ 0 | ✅ aucune banque ne livre sa bonne réponse par un mot absolu ou par l'écho de l'énoncé (76 banque(s), 2301 questions). | P2 |
| `controle_axe.mjs` | ✘ 1 | ✘ 3 recul(s) sur 426 page(s). Le détail des nœuds : --json <fichier>. | P2 |
| `controle_lisibilite_dys.mjs` | ✅ 0 | 📏 mesure (en essai) : rien n'est refusé sans --strict | P2 |

## 4. Dérive des générateurs

| Générateur | Sortie | Dernière ligne |
|---|---|---|
| `build.py` | ✅ 0 | cahiers : 3 page(s) |
| `build_atelier.py` | ✅ 0 | écrit : atelier_3e_C7.1_planification_taches.html (259024 o) |
| `build_tp.py tp_5e_de_onshape.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_5e_de_onshape.html |
| `build_tp.py tp_5e_de_calottes.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_5e_de_calottes.html |
| `build_tp.py tp_4e_socle_assemblage.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_4e_socle_assemblage.html |
| `build_tp.py tp_3e_boitier_etanche.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_3e_boitier_etanche.html |
| `generer_les_quatre_pages.py` | ✅ 0 | écrit : sequence_3e_C9.2-C8.3_station_4_recette.html 400 Ko |
| `_outils/generer_lexique.py --tous theme-1-objets-systemes-usages-interactions theme-2-structure-fonctionnement-comportement theme-3-creation-conception-realisation-innovations` | ✅ 0 | 5e_C9.1                                                     30 notions → lexique_5e_C9.1.html |
| `poser.py --tout (le bloc n°384 reposé après les générateurs)` | ✅ 0 | hors-ligne (n°384) : 428 page(s) lue(s) · 428 à jour · 0 posée(s) ou mise(s) à jour · 0 en attente (autres sessions) · 0 refus |

Fichiers qu'une régénération changerait (35) — une retouche faite à la main sur ces pages sera écrasée :

- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/4e/4e_C1.3/atelier_bete_a_cornes.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/3e/3e_C3.1/atelier_bete_a_cornes.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/4e/4e_C3.1/atelier_bete_a_cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/besoin-bete-a-cornes/atelier_3e_besoin-bete-a-cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/besoin-bete-a-cornes/atelier_4e_besoin-bete-a-cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/besoin-bete-a-cornes/atelier_5e_besoin-bete-a-cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_3e_representations.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_4e_representations.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_5e_representations.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/carte-mentale/atelier_3e_carte-mentale.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/carte-mentale/atelier_4e_carte-mentale.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/carte-mentale/atelier_5e_carte-mentale.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cas-utilisation-sysml/atelier_3e_cas-utilisation-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cas-utilisation-sysml/atelier_4e_cas-utilisation-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cas-utilisation-sysml/atelier_5e_cas-utilisation-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/croquis/atelier_3e_croquis.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/croquis/atelier_4e_croquis.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_3e_exigences-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_4e_exigences-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/atelier_3e_fast.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/atelier_4e_fast.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/atelier_5e_fast.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/interacteurs-pieuvre/atelier_4e_interacteurs-pieuvre.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/interacteurs-pieuvre/atelier_5e_interacteurs-pieuvre.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/tp_3e_boitier_etanche.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/tp_4e_socle_assemblage.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/tp_5e_de_calottes.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/tp_5e_de_onshape.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-planification/atelier_3e_C7.1_planification_taches.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-planification/atelier_4e_C7.1_planification_taches.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-planification/atelier_5e_C7.1_planification_taches.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_2_programmer.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_3_interaction.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_4_recette.html`

## 5. Anomalies notées dans la matrice (pratique de classe, médias, différenciation) — P3

| Famille | Codes concernés |
|---|---|
| QCM | 23 |
| images lourdes | 3 |
| licence | 2 |
| manipulation réelle (n°58) | 1 |
| provenance des médias | 1 |

<details><summary>Le détail, code par code (110)</summary>

| Code | Statut | Anomalie |
|---|---|---|
| 5e_C1.1 | COMPLET ET VALIDABLE | Aucune manipulation d'un objet réel (règle n°58) — geste manquant identifié et déclaré dans la fiche, la synthèse professeur et le README. La donnée est traitée, jamais produite. |
| 5e_C1.2 | COMPLET ET VALIDABLE | Les quinze mesures sont fournies, non relevées par les élèves. Le prix d'achat est volontairement absent. L'état antérieur — page sans aucun champ de saisie annonçant trois « productions attendues », et définition de la fonction technique confondue avec la fon |
| 5e_C1.3 | COMPLET ET VALIDABLE | L'image de la situation (situation_fichiers_melanges.png, 2,1 Mo) est une image générée par IA (Canva), gardée telle quelle : ses métadonnées de provenance (C2PA, XMP) ne se retirent pas (conditions de Canva) — elle est l'exception à la limite de taille. Compr |
| 5e_C1.4 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C1.5 | COMPLET ET VALIDABLE | Aucune publication reelle : le banc simule avec des personnes inventees, et la version A le fait avec le compte du college. Le droit est presente, pas enseigne : droit a l'image, donnees personnelles et licences sont donnes au niveau utile a une decision d'ele |
| 5e_C1.6 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. Le pointeur qui renvoyait ce code vers 4e_C1.4 est archive le 30/08/2026. |
| 5e_C2.1 | COMPLET ET VALIDABLE | CORRIGÉ EN v1.1 : la v1.0 nommait « esthétique » le troisième domaine de conception, alors que le référentiel dit « ou en lien avec des objectifs de développement durable ». Une dimension du programme avait été remplacée par une dimension inventée, et enseigné |
| 5e_C2.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 5e_C2.1 : dossier principal du lot. |
| 5e_C3.1 | COMPLET ET VALIDABLE | Aucune : les 7 règles mécanisables sont au vert. Les données du fichier CSV sont ENTIÈREMENT SIMULÉES et annoncées comme telles dès la situation déclenchante (règle n°27) — aucun véhicule commercialisé n'est décrit. |
| 5e_C3.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 5e_C3.1 : dossier principal du lot. |
| 5e_C3.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 5e_C3.1 : dossier principal du lot. |
| 5e_C3.4 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 5e_C3.1 : dossier principal du lot. |
| 5e_C4.1 | COMPLET ET VALIDABLE | Quatre des huit codes n'ont que 4 questions DANS cette banque (C4.4, C4.5, C4.7, C4.8) : ils sont renforcés ailleurs, et le manifeste nomme la banque de renfort pour chacun (règle n°250). Les quatre autres — C4.1, C4.2, C4.3, C4.6 — n'étaient renforcés nulle p |
| 5e_C4.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C4.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C4.4 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C4.5 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C4.6 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C4.7 | COMPLET ET VALIDABLE | Aucune. |
| 5e_C4.8 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C5.1 | COMPLET ET VALIDABLE | Aucune. Version A en très basse tension uniquement — le secteur est explicitement interdit. |
| 5e_C5.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C5.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C6.1 | COMPLET ET VALIDABLE | Aucune. Version A en très basse tension uniquement. |
| 5e_C6.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C6.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 5e_C7.1 | COMPLET ET VALIDABLE | Le QCM étiquette ses questions par famille (CON, VAL, PRG), pas par code : la matrice porte le lien notion → code. Le manifeste du lot revendique 5e_C8.1 et 5e_C9.1 ; la séquence, elle, écrit 5e_C8.3 et 5e_C9.3, et c'est ce qu'elle fait (5e_C8.1 est la simulat |
| 5e_C7.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Reclassé par contrôle : le dossier ne porte pas séquence. Le geste est porté ailleurs (voir « atelier CAO — TP nº1 bis « Le dé, en mieux » »). Gestes Onshape déroulés sur poste le 03/12/2026 : la mise de côté s'appelle Exclure (« Supprimer » efface), et la cal |
| 5e_C7.3 | COMPLET ET VALIDABLE | Les valeurs sont des ordres de grandeur d'usage pedagogique, tirees de plages courantes en construction — c'est le CLASSEMENT qui doit etre juste, pas la troisieme decimale, et la sequence le dit. Aucune mesure n'est faite par l'eleve : la version A releve les |
| 5e_C7.4 | COMPLET ET VALIDABLE | Aucune mesure reelle : courants constructeur usuels et capacites du commerce, la version A (multimetre en serie) les remplace par des mesures et ce sont elles qui font foi. Le banc ignore l'eclairement interieur, ce qui est exactement le ressort de l'activite  |
| 5e_C7.5 | COMPLET ET VALIDABLE | Aucun assemblage reel : l'etabli simule, et la version A le fait avec la carte, le Base Shield et deux modules Grove — c'est elle qui fait foi. Le programme est donne, charge et lu, jamais modifie : le modifier releve de C6.2. Le catalogue est reduit au strict |
| 5e_C7.6 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Reclassé par contrôle : le dossier ne porte pas séquence. Le geste est porté ailleurs (voir « atelier CAO — TP nº1 « Le dé », mutualisé entre les trois niveaux »). Aucun parcours hors connexion pour le geste de modélisation : Onshape n'a pas de mode hors ligne |
| 5e_C8.1 | COMPLET ET VALIDABLE | Aucune manipulation d'objet réel sur le parcours 🅱 : le geste sur la matière est celui de 5e_C8.2, dont ce lot est la suite. Fatigue et vieillissement hors modèle — déclaré à l'élève dans la synthèse, pas tu. Depuis le 25/11/2026 : sept questions du QCM se lis |
| 5e_C8.2 | COMPLET ET VALIDABLE | Aucun essai physique : le banc est une simulation, et la page le dit a l'eleve (une question du QCM porte precisement la-dessus). La version A renvoie au « laboratoire des materiaux » du Reseau National Technologie College (eduscol STI, gratuit, sans compte, C |
| 5e_C8.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. Dossier sans séquence propre : son README pointe vers la séquence qui porte le code. |
| 4e_C1.1 | COMPLET ET VALIDABLE | Aucune donnée n'est produite par les élèves sauf la température. Les chiffres sont datés de juillet 2026 et vieilliront — c'est déclaré, et posé comme un prolongement possible plutôt que comme un défaut. |
| 4e_C1.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C1.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C1.4 | COMPLET ET VALIDABLE | Les quatre questions du QCM qui évaluaient des rappels de 5e sans que la séquence les enseigne (9, 10, 24, 29) ont chacune leur ligne de cours « 📘 À savoir » depuis le 25/11/2026 (décision de Pascal). Les durées par activité ne sont pas affichées (règle n°23 n |
| 4e_C2.1 | COMPLET ET VALIDABLE | Aucune : 8 règles mécanisables au vert. PREMIÈRE APPLICATION des règles n°43 étendue (le Bonus a son corrigé), n°44 (aucun sigle ni bouton nu) et n°45 (l'entraînement s'ouvre sur ce qui a été fait). Le QCM hérité qcm_fonctionnement_objet.html (25 questions, au |
| 4e_C2.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 4e_C2.1 : dossier principal du lot. |
| 4e_C3.1 | COMPLET ET VALIDABLE | Aucune : 7 règles mécanisables au vert. La marche depuis la 5e est explicite et tenue : en 5e le cahier des charges et le protocole sont FOURNIS, en 4e l'élève les ÉCRIT et choisit les appareils de mesure. Données simulées annoncées comme telles, et bilan carb |
| 4e_C3.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 4e_C3.1 : dossier principal du lot. |
| 4e_C3.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 4e_C3.1 : dossier principal du lot. |
| 4e_C4.1 | COMPLET ET VALIDABLE | Aucune sur le lot. L'ancien QCM automatisation conserve son gabarit ${q.img} non résolu (consolidation post-Conseil). |
| 4e_C4.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Reclassé par contrôle : le dossier ne porte pas séquence, QCM au gabarit maison, fiche pédagogique, matrice de couverture, synthèses, rapport de tests. Le geste est porté ailleurs (voir « 4e_C4.1 »). Aucune. Règle n°30 (tableau de bord des tâches) non applicab |
| 4e_C4.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C4.4 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Reclassé par contrôle : le dossier ne porte pas séquence, fiche pédagogique, matrice de couverture, synthèses, rapport de tests. Le geste est porté ailleurs (voir « 4e_C4.1 »). Aucune. |
| 4e_C4.5 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C4.6 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C4.7 | COMPLET ET VALIDABLE | Héritées du QCM XXL existant : licences des images *_hd.jpg non documentées — LICENCE À VÉRIFIER (consolidation post-Conseil) ; doc3_schema_parcours.png (2,6 Mo) à trier. |
| 4e_C4.8 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C4.9 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C5.1 | COMPLET ET VALIDABLE | Aucune. Version A en très basse tension uniquement — le secteur est explicitement interdit (y compris au réinvestissement). |
| 4e_C5.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C5.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C6.1 | COMPLET ET VALIDABLE | Aucune. Version A en très basse tension uniquement — le secteur est explicitement interdit. |
| 4e_C6.2 | COMPLET ET VALIDABLE | Le programme n'est pas ecrit de zero : il est fourni, remis en ordre puis complete — ecrire un programme entier releve de 4e_C9.3, et la sequence le dit a l'eleve. L'execution est SIMULEE dans l'editeur embarque : elle prouve la logique, pas le montage. Le QCM |
| 4e_C6.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 4e_C7.1 | COMPLET ET VALIDABLE | Le QCM etiquette ses questions par MOT-CLE THEMATIQUE (ORG, SOL, MAT) et non par code de competence : c'est une convention des premiers lots du depot. La matrice porte le lien notion → code, et elle seule. Une harmonisation des etiquettes rendrait le controle  |
| 4e_C7.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Le dossier ne porte aucune ressource propre, et c'est voulu : le geste est travaille dans le lot voisin. Le README precedent disait « Voir le lot 01 dans 4e_C7.1 » — une reference interne que personne ne pouvait resoudre, et sans lien cliquable. |
| 4e_C7.3 | COMPLET ET VALIDABLE | Tout le raisonnement repose sur les durees de vie annoncees, et le bonus demande justement a l'eleve d'ou elles viennent ; la version A les remplace par des garanties de fournisseurs reels. Le banc ne compte que la matiere : ni l'energie de fabrication, ni les |
| 4e_C7.4 | COMPLET ET VALIDABLE | Aucune mesure reelle. Les 5 mA de la carte sobre sont une hypothese d'etude, et la correction dit explicitement qu'une UNO complete ne descend pas sous 30 mA a cause de sa DEL d'alimentation et de son composant USB : c'est la carte qu'il faudrait changer, pas  |
| 4e_C7.5 | COMPLET ET VALIDABLE | Aucun montage reel : l'etabli charge les trois cas, et la version A les prepare sur trois plateaux. Le programme n'est ni ecrit ni modifie — il est correct dans les trois cas, ce qui est justement ce qui rend la recherche du manque interessante. Le quatrieme c |
| 4e_C7.6 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Reclassé par contrôle : le dossier ne porte pas séquence. Le geste est porté ailleurs (voir « atelier CAO — TP nº2 « Le dé sur sa pointe », mutualisé entre les trois niveaux »). Aucun parcours hors connexion pour le geste de modélisation (voir 5e_C7.6). Le lot |
| 4e_C7.7 | COMPLET ET VALIDABLE | Les temps sont des ordres de grandeur d'atelier de college, pas des fiches constructeur : ce qui doit etre vrai est QUEL MOYEN SAIT FAIRE QUOI, pas la seconde pres. Aucune piece n'est reellement produite — la version A lance les deux moyens sur une chute et me |
| 4e_C7.8 | COMPLET ET VALIDABLE | Aucune liaison reelle : le banc simule l'echange, et la version A le fait avec deux cartes et le moniteur serie — ce sont alors les trames observees qui font foi. Le format JSON est impose par le banc ; le choix d'un format est traite en question de QCM et en  |
| 4e_C8.1 | COMPLET ET VALIDABLE | La question 1 du QCM est la seule qui porte sur le geste de paramétrer ; le QCM reste à 30 questions fixes (choix du 23/10/2026). Depuis le 25/11/2026, trois questions portent sur l'essai de la console (4e_C8.2) ; six se lisent sur un document dessiné pour le  |
| 4e_C8.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Depuis le 25/11/2026, l'activité 2 ter de 4e_C8.1 fait PROPOSER le protocole de l'essai réel de la console (tenue mécanique d'un matériau : 33 kg par paliers, flèche lue à la règle, critère écrit avant, trois consoles) — l'écart relevé le 22/11 par l'audit #86 |
| 4e_C8.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. Dossier sans séquence propre : son README pointe vers la séquence qui porte le code. |
| 4e_C9.1 | COMPLET ET VALIDABLE | L'execution est simulee dans l'editeur embarque : elle prouve la logique, pas le montage. Le lot couvre trois codes a lui seul, ce qui est coherent avec la sequence — six activites, dont trois consacrees a C9.3 — mais laisse peu de place a chacun : 10 question |
| 4e_C9.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Le dossier ne porte aucune ressource propre, et c'est voulu. |
| 4e_C9.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Le dossier ne porte aucune ressource propre, et c'est voulu. |
| 3e_C1.1 | COMPLET ET VALIDABLE | Aucune. |
| 3e_C1.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C1.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C1.4 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C1.5 | COMPLET ET VALIDABLE | Les huit questions du QCM qui évaluaient des notions absentes de la séquence (1, 9, 14, 16, 20, 21, 22, 29) ont leur ligne de cours « 📘 À savoir » depuis le 25/11/2026 (décision de Pascal) ; la synthèse élève est écrite le même jour (deux pages A4), et la synt |
| 3e_C2.1 | COMPLET ET VALIDABLE | Aucune : 8 règles mécanisables au vert. AMBIGUÏTÉ DU RÉFÉRENTIEL DÉCLARÉE : « à l'aide de modes de représentation CHOISIS » ne dit pas par qui. La séquence retient « par l'élève » et le dit comme une lecture, à l'élève comme au professeur (règle n°42, troisièm |
| 3e_C3.1 | COMPLET ET VALIDABLE | Aucune : 7 règles mécanisables au vert. CONTRAINTE D'USAGE à respecter : le tableau des six solutions ne se distribue pas en séance 1, sinon l'élève lit une liste au lieu de l'établir et 3e_C3.1 n'est pas couvert. C'est écrit au README, à la fiche et à la synt |
| 3e_C3.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 3e_C3.1 : dossier principal du lot. |
| 3e_C3.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 3e_C3.1 : dossier principal du lot. |
| 3e_C3.4 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Voir 3e_C3.1 : dossier principal du lot. |
| 3e_C4.1 | COMPLET ET VALIDABLE | Aucune. Version A en très basse tension uniquement. |
| 3e_C4.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C4.3 | COMPLET ET VALIDABLE | Compatibilité LCD Grove ↔ UNO R4 Minima non testée au labo (MATÉRIEL À CONFIRMER — alternative VittaScience prévue). Évaluation sommative laissée à l'enseignant (non publiée, conforme). |
| 3e_C4.4 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C4.5 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C4.6 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C4.7 | COMPLET ET VALIDABLE | Packet Tracer 8.2 CONFIRMÉ en conditions réelles (session du 07/08/2026, atelier 3e_C4.8) — version B débloquée. Évaluation sommative laissée à l'enseignant. |
| 3e_C4.8 | COMPLET ET VALIDABLE | Aucune. Évaluation sommative laissée à l'enseignant. |
| 3e_C5.1 | COMPLET ET VALIDABLE | Multimètres : MATÉRIEL À CONFIRMER (alternative simulation prévue). Imprimante 3D confirmée le 02/09/2026 : FlashForge Adventurer 5M Pro, volume 220 × 220 × 220 mm. Évaluation sommative à l'enseignant. |
| 3e_C5.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C5.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C5.4 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C6.1 | COMPLET ET VALIDABLE | Aucune. Exécution Python réelle proposée en bonus uniquement. |
| 3e_C6.2 | COMPLET ET VALIDABLE | Aucune : les 7 règles mécanisables (n°23, 26, 29, 30, 31, 33, 34) sont au vert sur la séquence. Le dossier propose en outre un ENTRAÎNEMENT DNB réécrit au gabarit maison (30 exercices en 4 manches, 90 réfutations de distracteurs, 60 aides, sauvegarde locale, m |
| 3e_C6.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. |
| 3e_C7.1 | COMPLET ET VALIDABLE | La séquence étiquette son activité 2 « 3e_C8.1 » ; le geste qu'elle fait faire (prédire, observer, décider sur un protocole de quatre scénarios) est celui de 3e_C8.3. 3e_C8.1 (simulation de la tenue mécanique d'un matériau) est porté par son propre lot : la ma |
| 3e_C7.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Le dossier ne porte aucune ressource propre : c'est un renvoi, ce qui est normal pour un code mutualisé. |
| 3e_C7.3 | COMPLET ET VALIDABLE | Aucune eprouvette n'est cassee : la loi en racine carree est admise, pas mesuree — la version A imprime trois plaques a 1, 2 et 3 mm et les casse sur le banc de flexion de 3e_C8.2. Cette loi est une simplification : paroi plane, meme chargement, meme critere d |
| 3e_C7.4 | COMPLET ET VALIDABLE | Aucune mesure reelle. « Moins d'un dixieme » de recolte solaire sous cyclone est un ordre de grandeur, pas un releve, et la page ne le presente pas autrement. Le vieillissement des accus est traite en un seul chiffre (environ 20 % apres quelques centaines de c |
| 3e_C7.5 | COMPLET ET VALIDABLE | Aucune station reelle : l'etabli simule, la version A utilise le carton complet et la contrainte de courant s'y mesure au multimetre. L'autonomie n'est pas calculee ici — elle l'a ete en 3e_C7.4 ; ce lot montre seulement que le choix du bandeau la remet en cau |
| 3e_C7.6 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Reclassé par contrôle : le dossier ne porte pas séquence. Le geste est porté ailleurs (voir « atelier CAO — TP nº4 « Le boîtier étanche », mutualisé entre les trois niveaux »). Aucun parcours hors connexion pour le geste de modélisation (voir 5e_C7.6). Aucun e |
| 3e_C7.7 | COMPLET ET VALIDABLE | Aucune piece n'est imprimee dans la version B : la version A imprime une EPROUVETTE DE COIN — 15 mm de boitier, 8 min — ou les trois defauts se voient a l'oeil nu, et c'est elle qui fait foi. Aucune simulation n'est lancee : 3e_C8.1 est mobilise, pas reenseign |
| 3e_C7.8 | COMPLET ET VALIDABLE | Aucune liaison reelle : le banc simule. Le routage et l'adressage ne sont ni travailles ni evalues ici — ils le sont par 3e_C4.7 et 3e_C4.8, et le lot s'appuie dessus sans les refaire. La synchronisation des horloges est laissee en defi bonus : la regle de fra |
| 3e_C8.1 | COMPLET ET VALIDABLE | La vitesse du vent n'est pas réglable dans le simulateur : c'est délibéré, et c'est l'objet du réinvestissement (savoir ce qu'un outil ne permet pas). Encastrement supposé parfait ; fatigue hors modèle — l'angle mort est nommé dans la séquence, la synthèse et  |
| 3e_C8.2 | COMPLET ET VALIDABLE | Aucun essai physique : le banc est une simulation, calculee par profils_3e_C8.2.py avec les formules de la poutre encastree et les resistances deja utilisees par le banc de 5e — la page le dit a l'eleve a trois endroits, dont une question de QCM. Le modele a u |
| 3e_C9.1 | COMPLET ET VALIDABLE | Ancienne ressource archivée (règle n°12) avec stub de redirection sur l'URL historique ; qcm_python_variables.html, QCM complémentaire, réécrit au gabarit maison le 19/11/2026 (30 q, l'ancien de 24 archivé) ; l'iframe Vittascience exige une connexion (versions |
| 3e_C9.2 | COMPLET ET VALIDABLE | Planches ArduBlock = reconstitutions schématiques étiquetées (pas de captures : site DuinoEdu inaccessible le 19/08/2026, version 1.7 à revalider en début d'année) ; banc Docker non exécuté en session (réservé au poste enseignant). Aucun corrigé sommatif publi |

</details>

## Ce qui a tourné, ce qui n'a pas tourné (règle n°299)

**Exécuté** (sorties lues) : `rapport_audit.py --complet --generateurs` une fois, en entier (26 min, 17 h 36 → 18 h 02 Martinique : matrice, `verif_regles_audit.py`, les 42 contrôles de sa liste (41 `.py` et `controle_schemas.mjs`), `registre_regles.py`, ses 9 `.mjs` sous Chromium 158 dont `controle_axe.mjs` avec `axe-core` 4.10.2 installé dans le bac à sable, et les neuf générateurs relancés dans une copie hors git) ; la dérive rejouée une seconde fois à part dans une copie (`copytree` hors git, les neuf générateurs, `hors_ligne/poser.py --tout`, puis `voix_consignes/poser.py` et `_transfert/poser.py` du thème 1 pour lire ce qui reste : 35 → 7 fichiers) ; relancés à part pour le crible : `verif_regles_audit.py` (sur le site et sur 4e_C4.1), `bilan_revision.py`, `controle_tactile.py`, `controle_sauvegarde_locale.py`, `controle_impression.mjs`, `controle_axe.mjs`, `controle_lisibilite_dys.mjs` ; les mesures des règles en essai : `controle_reprise_espacee.py --muet`, `mesurer_entrelacement.py --muet`, `controle_zoom_espacement.mjs --muet` puis sans `--muet` (398 pages), `banc_densite_lecture.py` puis `audit_densite_lecture.py --muet` et sur 4e_C9.1, `controle_voix_consignes.py` ; `git log` sur chaque ✘ ; l'outil installé par la veille sur tout le dépôt (76 banques) et son banc (13 cas) ; `controle_propositions_jumelles.py` n'était pas encore dans la liste de `rapport_audit.py` au moment de la mesure (il y est depuis #1378).

**Non exécuté** : les bancs des lots (`banc_*.py`, `tests_*.py`) hors ceux des chantiers menés après ce rapport ; un navigateur réel avec un lecteur d'écran ; `controle_zoom_espacement.mjs --strict` ; aucun script des neuf dépôts de la veille ; aucune régénération dans le dépôt lui-même par ce rapport ; la mesure en classe des règles en essai ; `rapport_audit.py` sur `main` après #1377-#1378 (fusionnées pendant la mesure). Le rapport du 18/12 n'a pas été rejoué : ses chiffres sont repris de son texte.

## Veille du 2026-12-20 — skills et plugins (lecture seule ; une idée installée, réécrite de zéro)

*Méthode : sept requêtes WebSearch (ressources HTML accessibles et dyslexie ; enseignement explicite, différenciation, évaluation formative ; récupération espacée et exemples résolus ; Arduino, Vittascience, Packet Tracer, Filius, micro:bit ; FALC, langage clair, voix off et Piper ; schémas SVG et animations ; QCM, leurres et idées fausses ; impression, Python au collège, Onshape, FreeCAD). Neuf dépôts repérés hors de `SKILLS_AUDIT.md`, clonés en lecture seule (`git clone --depth 1`) dans le bac à sable, chacun épinglé sur son commit. Lus : la licence, la liste des fichiers, les crochets, les `.mcp.json`, les appels réseau, et les SKILL.md cités, en entier pour cinq d'entre eux. **Aucun script exécuté, rien installé tel quel.** Les verdicts sont au registre `SKILLS_AUDIT.md` (ligne « Veille du 20/12/2026 ») ; l'installation est dans la PR #1378, fusionnée (garde `perimetre` verte, banc vert, `main` fusionné).*

| Nom | Dépôt | Licence | Ce qu'il fait | Ce qui gêne | Verdict |
|---|---|---|---|---|---|
| **cognitively-diverse-multiple-choice-question** | `ndpvt-web/arxiv-claude-skills`, `2b072f8` | non déclarée pour les skills (651 skills engendrés par script à partir de résumés arXiv) | le cadre ReQUESTA : des QCM à trois niveaux de lecture, un évaluateur qui renvoie les items ratés au générateur | sans licence, sans script ; des agents en cascade | **Installé, réécrit de zéro (l'idée de l'article)** : `_outils/controle_propositions_jumelles.py` — J1 ✘ deux propositions d'une même question identiques une fois normalisées (les symboles d'un code comptent), J2 ⚠ à un mot près (sauf couple contraire ou valeur), J3 ⚠ deux questions au même énoncé ; 76 banques, 2 301 questions : **J1 0, J2 32, J3 0** ; banc 13 cas verts ; ses autres règles sont déjà `controle_longueurs.py`, `controle_indices_qcm.mjs`, `controle_cle_reponses.py`, `qcm-aides-et-pieges` |
| visual-explainer | `cat-tj/visual-explainer`, `c350e50` | MIT | pages HTML « explainer » pour développeurs (diff, plan, recap, slides) | Google Fonts (n°305), images par Gemini (`surf-cli`), publication Vercel | **Refusé**, hors sujet |
| html-skills (17 skills dont `html-svg-diagrams`) | `f-labs-io/agent-html-skills`, `a9ddeb2` | MIT | schémas SVG et pages HTML autonomes ; règle « un texte qui déborde de sa boîte » | chaque skill lance d'abord `html-skills-listen`, un serveur local de bouclage injecté dans la page | **Refusé** ; sa règle est déjà `controle_schemas.mjs` (débordements, contacts, trait sur texte) |
| math-teacher, kids-book-writer | `jamesrochabrun/skills`, `2482c17` | MIT | « playgrounds » de maths gamifiés (points, séries, classements), 37 scripts | la gamification n'est pas la forme du dépôt | **Refusé** |
| retention, landing-page, seo… | `whawkinsiv/claude-code-skills`, `01bd10f` | MIT | marketing | hors sujet | **Refusé** |
| quiz-generator | `vishalsachdev/claude-skills`, `eb0c641` | MIT | un port du `quiz-generator` de `dmccreary` (Bloom, leurres, équilibre des lettres) | déjà jugé (03/12) | **Refusé**, déjà couvert |
| piper | `SecKatie/kmtools`, `7e32bf1` | **aucune** | Piper en anglais, chemins du poste de son auteur, voix depuis Hugging Face | sans licence ; SIWIS est déjà la voix, vitesse et silences réglés dans `voix_consignes/generer.py` | **Refusé** |
| canvas-quiz | `dbosk/claude-skills`, `a259782` | **aucune** | QCM pour l'ENT Canvas | sans licence, hors ENT | **Refusé** |
| (copie des skills d'Anthropic) | `Human-Codex/skills`, `c74d647` | **aucune** (`THIRD_PARTY_NOTICES`) | — | une copie | **Refusé** |
| curriculum-review-accessibility, curriculum-package-pdf | `pauljbernard/content` | non dite | WCAG 2.1 + UDL sur un cours (fiche skills.sh) | **non clonable** (dépôt absent ou privé) | non jugé |

**Vus par leur description, non clonés, hors cible** : `flowful-ai/cad-skill`, `awesome-copilot/freecad-scripts` (la CAO comme code — l'élève modélise à la main dans Onshape), `baphomet480/claude-skills/print-css`, `baney75/print` (déjà jugé, ou `papier.css`), `onewave-ai`, `mohitagw15856`, `aiskillstore/assessment-builder`, `skillmedev/quiz-generator` (générateurs de quiz d'une page, sans règle mesurable nouvelle), `GarethManning` (`retrieval-practice-generator`, `hinge-question-designer`, déjà jugés). Rien de nouveau qui touche Filius, Packet Tracer, Vittascience, Arduino ou Python au collège ; rien sur X ou TikTok par la recherche web. **Reste** : `orphans`/`widows` à 3 dans `papier.css` (vague à part) ; les deux idées gardées sans outil du 18/12 (la couleur nommée seule dans une consigne ; une page « accessibilité » du site).

## 6. Décisions pour Pascal

*Les chantiers, dans l'ordre ; chacun est une PR courte. Rien n'a été corrigé par ce rapport ; la PR de veille (#1378) est fusionnée ; cette PR d'audit se fusionne elle-même quand la garde est verte (décision du 10/12), puis la session mène les chantiers sur la carte blanche (étape 4 bis, décision du 18/12) — le compte rendu dit ceux qui sont faits.*

- [ ] **Chantier 1 — thème 3, 3e_C9.2 : le générateur des quatre pages** — le titre est la ligne qui *commence* par `<h1>` (pas la première qui le contient) ; le générateur appelle le poseur des voix comme il appelle le mode mission ; les quatre pages régénérées (elles reçoivent les « Relis la phrase… » de #1325 et gardent leurs voix). Bancs du lot et `voix_consignes/poser.py --verifier`.
- [ ] **Chantier 2 — thème 3, les deux autres générateurs** (`build_tp.py`, `build_atelier.py`) appellent le poseur des voix ; les quatre TP et les trois ateliers régénérés (identiques, voix gardées). `build.py` du thème 1 : **en attente de la fin de Codex**.
- [ ] **Chantier 3 — outils (transversal)** : `controle_sauvegarde_locale.py` retire le bloc des voix avant la mesure (2 TP → 0) + banc ; `rapport_audit.py` repose dans sa copie, après les générateurs, les voix et les contre-épreuves du thème 1 (comme la n°384) ; la règle de fabrique « un bloc commun posé partout est inscrit le jour même dans les générateurs, les contrôles du `localStorage` et la dérive » dans `controle-qualite-lot`.
- [ ] **Chantier 4 — thème 2, 4e_C4.1** : les quatre corrections en liste (n°33) ; le `code` de la synthèse professeur sur le papier (`impression.mjs`).
- [ ] **Chantier 5 — la démo des étiquettes** (`_ressources-communes/etiquettes/demo-etiquettes.html`, `axe` 3 reculs, la même qu'au 18/12) : `main`, régions, contraste.
- [ ] **En attente de Codex (thème 1 réservé)** : le champ sans 16 px de `5e_C1.2/activite_crcn_donnees_freinage` (P1, #1376) ; les trois pages en retard d'un identifiant d'épingle (régénérer) ; `build.py` et le poseur des voix.
- [ ] **Les n°370** (5 textes coupés, tous `div.cac-dessin`) : une PR d'outil sur la chaîne à compléter — à part.
- [ ] **Règles en essai** : la voix est à 100 % des consignes — les prises de #1373 (426 voix) sont **validées par Pascal** (#1379, 18 h 13, fusionnée pendant la rédaction de ce rapport) ; restent les deux pages à synthèse seule. La densité stagne (médiane 950 ; les activités « adresse IP » ajoutent) : la vague n°378 reste à 4 séquences sur 60.
- [ ] **Veille du 20/12** (ci-dessus) : une idée installée et fusionnée (#1378) ; **rien de tiers n'attend un « oui »**.
- [ ] **Codes COUVERT non mesurables (8)** : chantier 6 du 03/12, toujours à décider.
