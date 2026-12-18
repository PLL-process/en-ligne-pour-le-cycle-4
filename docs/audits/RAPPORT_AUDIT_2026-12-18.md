# Rapport d'audit des trois thèmes — 2026-12-18

*Écrit par `_outils/rapport_audit.py` (complet). Il mesure et classe ; il ne corrige rien. Les décisions sont à la fin.*

## Résumé

| | Compte | Priorité |
|---|---|---|
| Contrôles bloquants rouges | 2 (controle_regles_visibles.py, controle_tactile.py) | P1 |
| Codes À VÉRIFIER / ABSENT | 0 | P1 |
| Codes COUVERT sans preuve au QCM (0 question marquée, QCM marqué par code) | 0 sur 59 | P1 |
| Codes COUVERT dont la preuve n'est pas mesurable (QCM non marqué par code, ou absent de la racine) | 8 sur 59 | décision |
| ✘ de règles d'or (à cribler) | 4 sur 4 pages | P2 |
| Codes EXISTANT À AMÉLIORER | 0 | P2 |
| Fichiers qu'une régénération changerait | 0 | P2 |
| Anomalies notées dans la matrice | 110 codes | P3 |

## Depuis la semaine dernière

*Rapport précédent : `RAPPORT_AUDIT_2026-12-10.md` (main à #1190, mesuré le jeudi 10/12 à 2 h 20). Celui-ci : **la tâche du dimanche 13/12 (17 h 35, Martinique) n'a pas tourné** — aucun rapport, aucune branche, aucune entrée au journal ce jour-là (quatrième dimanche de suite : 29/11, 06/12 en « limite d'usage atteinte », 13/12 sans trace) ; elle est partie le **vendredi 18/12/2026 à 7 h 17** (Martinique, 11 h 17 UTC), `--complet --generateurs` sur `main` à #1275 (`7755487c1`, 11/12 à 21 h 02 Martinique). **Pendant la mesure** (7 h 20 → 7 h 44), une autre session a fusionné #1276 à #1279 (11 h 22 → 11 h 32 UTC : les muets voulus des films, la station en cinq temps, la voix « trois adresses », la couverture T3) et ouvert #1280 (Shenzhen, rappel de la bête à cornes) : toutes les lignes du résumé valent pour `main` à #1275. Chromium 158 ; `axe-core` 4.10.2 dans le bac à sable (outil de contrôle, non versionné) : `controle_axe.mjs` a tourné. Durée : 24 minutes. La dérive des générateurs a été rejouée une seconde fois à part (`derive_generateurs()`, 7 h 50) : même résultat, neuf générateurs à 0, zéro fichier changé. Un rapport porte la date de sa mesure (décision du 03/12).*

| Ligne du résumé | 10/12 | 18/12 | Lecture |
|---|---|---|---|
| Contrôles bloquants rouges | 1 (`controle_tactile.py`) | **2** (`controle_regles_visibles.py`, `controle_tactile.py`) | **`regles_visibles`** : `tableau-de-bord-qualite.html` (EPIC-03 de l'audit Copilot, #1265 du 11/12) nomme quatre règles d'or et `_outils/` — une page de fabrique lue comme une page élève (voir le crible). **`tactile` 1 → 6** : l'atelier de Toulouse est réparé (#1230 ✔) ; six neufs — **`index.html` et `parcours-revision.html`** (le champ de recherche de l'EPIC-01, #1263, et le parcours de révision, #1268 : un champ sans la règle des 16 px, iOS zoome sur la page d'accueil) et les **quatre maquettes** `docs/maquettes/animations-reseau/` (#1270, « déposées comme maquettes, pas câblées ») |
| Codes À VÉRIFIER / ABSENT | 0 | **0** | — |
| Codes COUVERT sans preuve au QCM | 0 sur 59 | **0 sur 59** | — |
| Codes COUVERT dont la preuve n'est pas mesurable | 8 sur 59 | **8 sur 59** | les mêmes huit ; chantier non fait |
| ✘ de règles d'or | 7 sur 7 pages (n°54 : 5, n°300 : 2) | **4 sur 4 pages** (n°300 : 3, n°54 : 1) | **quatre n°54 réglés** (Pékin #1213, Book Train #1230, 3e_C9.1 et 5e_C9.1 par le Correcteur T3, #1202 et #1208) ; **reste 3e_C6.2** (3 annoncées, 6 au QCM). **n°300 : + 5e_C2.1** (deux menus `cmp-s1`/`cmp-s2` posés le 10/12 par la session Shenzhen, #1224) ; 3e_C7.1 et 5e_C7.1 toujours là (décision du 10/12 : boutons radio, « à faire par les sessions FAST et Correcteur » — non fait) |
| Séquences propres sur 56 (`bilan_revision.py`) | 49 | **50** | les quatre pages ci-dessus (0 écart d'aération partout) |
| Codes EXISTANT À AMÉLIORER | 0 | **0** | — |
| Fichiers qu'une régénération changerait | 119 (116 contrôle en retard, 3 dérive) | **0** | **chantier 2 du 10/12 fait** (#1211 : `poser.py --tout` dans la copie) **et les dix vraies dérives du 10/12 résorbées** : les sources et les pages se sont rejointes (générateur du thème 1 relancé par la n°386 vague 1 #1215 et la n°390 #1273, lexiques et station de 3e_C9.2 régénérés par le Correcteur T3 #1233-#1234) ; neuf générateurs rejoués dans une copie, zéro fichier changé |
| Contrôles rouges non bloquants | 9 | **18** | **réglés** : `unites` (3 → 2, autres pages), `code_colore` ✔ (#1230), `impression_papier` ✔ (#1213), `jetons_couleurs` ✔ (#1214) ; **toujours là** : `hierarchie` (5 → 8), `contraste_liens` (3 → 4 liens, 2 pages), `schemas` (3 → 4 schémas), `sauvegarde_locale` (3 → 3, pas les mêmes), `verrous` (121 → **120, un autre témoin** : `__infobulleComp`, n°388), `mode_mission` (M1 2 → **M3 4**) ; **neufs** : `regle4`, `sigles`, `fichiers_telechargeables`, `atteignabilite`, `licence`, `flux_animes`, `schema_sous_les_yeux`, `impression.mjs`, `axe` (7 reculs) — voir le crible : **onze des dix-huit viennent de quatre familles** (les quatre maquettes réseau, les trois pages de l'audit Copilot, le témoin de la n°388, les synthèses des lots réseaux en retard sur la source) |
| `controle_axe.mjs` | vert, 0 nœud connu | **✘ 7 reculs** (425 pages) | les quatre maquettes sans `lang` ; `_ressources-communes/etiquettes/demo-etiquettes.html` (#1242, la page de démonstration des étiquettes de la n°388 : contraste, `main`, `region`) |
| Anomalies notées dans la matrice | 110 codes | **110** | — |
| Registre | 373 numéros, prochain n°386 | **378 numéros, prochain n°391** | **n°386 dixième clé de voûte** (le schéma est la question, le jumeau la met à l'essai), **n°387** (une animation parle, en essai), **n°388** (l'étiquette de compétence se lit en toutes lettres), **n°389 clé de voûte** (un réseau se montre tel que Packet Tracer le dessine), **n°390** (la ligne des compétences au premier écran) |

**Règles en essai, mesurées aujourd'hui** (elles ne refusent rien) :

| Règle | 10/12 | 18/12 | Lecture |
|---|---|---|---|
| n°369 · n°372 — « Ce qui compte revient » (`controle_reprise_espacee.py`) | 0 sur 136 séances ; 0 bilan | **0 sur 138 séances ; 0 bilan** — ✅ | tenu sur les deux séances neuves (Shenzhen en six séances) ; la mesure en classe reste à faire |
| n°371 — le QCM entrelace (`mesurer_entrelacement.py`) | 70 sur 70 ; 69 par blocs | **70 sur 70 ; 69 par blocs** (médiane 2) | inchangé, par décision |
| n°370 — lisible à 200 % et lettres espacées (`controle_zoom_espacement.mjs`) | 0 défilent ; 17 coupent ; 293 cibles < 24 px | **0 ; 18 ; 293** (398 pages) | les mêmes composants communs (`div.cel` 9, `div.cac-defile` 7, `cac-dessin` 5, le `thead` et le `label.sr-seul` du TP mBot2, un `span`) **+ `figure.jumeau-jardin`** (le jumeau 3D de l'algorigramme du jardin, n°386 vague 2, #1217). Toujours une PR d'outils et de composants |
| n°377 · n°378 — densité de lecture (`audit_densite_lecture.py`) | médiane 914 mots (7,2 min) ; 58 séances sur 198 > 1 200 ; 45 % | **médiane 948 (7,4 min) ; 62 sur 200 > 1 200 ; 45 %** | **la médiane monte** (+34) : les corrections de l'audit du thème 3 (activités ajoutées là où le verbe du repère n'était pas tenu, #1216, #1221, #1225, #1227) et les vagues n°389 ont ajouté du texte ; les cinq plus lourdes : 3e_C7.1 séance 4 (2 252), 3e_C8.1 séance 3 (2 058), 5e_C1.2 séance 4 (1 910), 3e_C4.7 séance 3 (1 850), 5e_C4.1 séance 6 (1 840). Banc : 10 cas verts |
| n°380 — l'écran montre ce dont il parle | 81 % (877 sur 1 080) | **81 % (883 sur 1 087)** | même lecture |
| n°379 — une consigne s'écoute (`controle_voix_consignes.py`) | 17 sur 564 (3,0 %) ; 10 pages à voix naturelle | **67 sur 572 (11,7 %)** ; 13 pages à voix naturelle ; 0 à la synthèse seule | **Shenzhen (18 consignes, #1239, validées #1241), le lampadaire 5e_C4.1 et 5e_C5.1 (#1222), Herschel 3e_C1.1 (#1270)** : la voix produite en session cloud depuis le 10/12 |
| n°381 — une couleur dit la même chose partout (`controle_jetons_couleurs.py`) | J1 : 4 dans 1 page | **J1 : 0** | la planche des coupes est la variante claire (#1214) |
| **lisibilité dys** (`controle_lisibilite_dys.mjs`, neuf, veille du jour) | — | **I1 397 phrases en italique dans 57 pages (188 dans les quatre TP CAO), M1 44, J1 0, L1 1, S1 1 ; interligne médian 1,55** | première mesure (336 pages) : le chantier qu'elle désigne est la convention « ce que tu dois voir » en italique coloré du gabarit `build_tp.py` |

**Suivi des chantiers de l'audit premium du 05/12** : consignes à voix Piper — **5 séquences sur 60** citent un fichier `.ogg` (3e_C1.1, 4e_C9.1, 5e_C2.1, 5e_C4.1, 5e_C5.1 ; 1 sur 60 au 10/12) ; séance pilote 4e_C9.1 séance 2 — **1 774 mots visibles**, inchangé depuis le 10/12 (2 696 au départ, −34 %), les quatre séances toujours au-dessus des 1 200 (1 432 / 1 774 / 1 661 / 1 393).

**PR fusionnées dans l'intervalle** (#1191 → #1275, **83 PR** les 10 et 11/12 ; puis #1276 à #1279 le 18/12 pendant la mesure, et #1281, la veille de ce rapport). Les grandes lignes : le **10/12** — les suites de l'audit du 10/12 sur la carte blanche (chantiers 1, 2, 4, 5, 6 : #1211, #1213, #1214, #1230), **la clé de voûte n°386** (le schéma est la question : FAST à compléter dans le schéma, algorigramme du jardin sans fenêtre modale : #1210, #1215, #1217, #1226, #1228), les essais prédits qui disent pourquoi (#1223), la voix du lampadaire (#1222), Shenzhen en six séances avec ses animations (#1224, #1245), **la n°387** (une animation parle) ; le **11/12** — **l'audit du thème 3 en trois vagues** (2 P0, 60 P1, 57 P2 : #1199 à #1249, la chaîne d'information « acquérir / traiter / communiquer » remplace la décision du 15/11), **la n°388 et la n°390** (l'étiquette de compétence en toutes lettres, la ligne des compétences au premier écran : #1242, #1246, #1250, #1260, #1267 à #1274), **la clé de voûte n°389** (le réseau tel que Packet Tracer le dessine : pilote 5e_C4.1 puis cinq vagues, #1252 à #1275), la revue des neuf lots réseaux (#1240, #1243), **l'audit Copilot « backlog technique »** (recherche et catalogue #1263, carte des compétences et tableau de bord #1265, parcours de révision #1268), les films en cinq temps (#1266), les animations muettes qui parlent (#1270).

**Ce que ça veut dire.** La semaine est plus courte (deux jours de fabrique, 83 PR) et le dessin change : **les chantiers de l'audit du 10/12 ont été faits** — la dérive des générateurs est à zéro pour la première fois depuis le 05/12, quatre n°54 sur cinq, la planche des coupes, le listing gris, les fiches papier, les volts, les verrous de la n°384. Ce qui remonte aujourd'hui vient **de cinq règles neuves en deux jours** (n°386 à n°390) et de **trois pages de fabrique livrées comme des pages élève** : les quatre maquettes réseau de `docs/maquettes/` (tactile, licence, atteignabilité, `lang` : quatre contrôles pour quatre fichiers qui ne sont pas des pages du site), les trois pages de l'audit Copilot (`index.html` et `parcours-revision.html` zooment sur iPhone, `competences.html` garde sans effacer et s'imprime noir sur noir, `tableau-de-bord-qualite.html` nomme les règles), le témoin `__infobulleComp` de la n°388 que `controle_verrous.mjs` lit comme un verrou (120 pages, la même histoire que `__horsLigne384` la semaine dernière). Côté élève : rien ne bloque une séquence ; un champ qui zoome sur la page d'accueil, trois menus déroulants, trois liens pâles, une flèche d'animation figée. **La n°379 décolle** (3 % → 11,7 % des consignes ont une voix) et la densité remonte (médiane 914 → 948 : les corrections du thème 3 ajoutent du texte là où elles ajoutent des activités — le chantier n°378 reste à 4 séquences sur 60).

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
| n°300 | 3 | 3 | T1:1 T3:2 | question dans le flux 2 question(s) posée(s) par une liste déroulante (cmp-s1, cmp-s2) — le menu natif se dessine par-de | à lire page par page |
| n°54 | 1 | 1 | T2:1 | nombre annoncé ailleurs 3 illustrées annoncées, 6 dans le QCM | à lire page par page |

### Par page

| Page | Thème | Règles en ✘ |
|---|---|---|
| 5e_C2.1/sequence_5e_C2_shenzhen_station_velos.html | 1 | n°300 |
| 3e_C6.2/sequence_3e_C6.2_auto_test_station.html | 2 | n°54 |
| 3e_C7.1/sequence_3e_C7_capteur-confort-ny.html | 3 | n°300 |
| 5e_C7.1/sequence_5e_C7_mini-projet-objet.html | 3 | n°300 |

### Crible du 18/12/2026 (vrai défaut / contrôle périmé) (Fable, après la sortie complète de `verif_regles_audit.py`, `bilan_revision.py`, et chaque contrôle rouge relancé à part ; chaque ✘ lu sur sa page et dans son historique `git log` ; la dérive rejouée à part dans une copie)

*Ce qui tenait au 10/12 : quatre lignes réglées, barrées avec leur PR ; deux tiennent toujours et ne sont pas rejugées. Les ✘ neufs sont datés des 10 et 11/12 — les cinq règles neuves (n°386 à n°390) et l'audit Copilot.*

| Règle | Verdict | Ce qu'il faut faire | Taille |
|---|---|---|---|
| **n°300** (3 pages : 3e_C7.1 et 5e_C7.1 comme au 10/12 ; **+ 5e_C2.1**, deux menus `cmp-s1`/`cmp-s2` posés le 10/12, #1224) | **Vrai défaut, la décision du 10/12 n'est pas appliquée.** Le 10/12 (carte blanche) : « la n°300 tient, pas d'exemption » — les menus deviennent des groupes de boutons radio dans le flux, « à faire par les sessions FAST et Correcteur du thème 3 ». Le Correcteur a fini (11/12) en les laissant à la session FAST ; la session FAST n'y est pas revenue. Shenzhen en a ajouté deux le même jour. | Trois pages, un même geste (gabarit du pilote 3e_C1.1) : une PR par thème — ou, si les menus posés dans une case de schéma sont voulus par la n°386, le dire et amender la n°300. | 3 pages |
| **n°54** (3e_C6.2 : 3 illustrées annoncées, 6 au QCM) | **Vrai défaut, le dernier des cinq du 10/12** (Pékin #1213, Book Train #1230, 3e_C9.1 et 5e_C9.1 #1202/#1208 sont réglés). | Un nombre sur la carte « Prêt·e à t'entraîner » ; une PR thème 2. | 1 page |
| ~~**n°54** (Book Train, Pékin, 3e_C9.1, 5e_C9.1)~~ | **Réglé** : #1213, #1230, #1202, #1208. | — | 0 |
| ~~**n°23** (4e_C9.1)~~ | Réglé au 10/12 (#1122). | — | 0 |

**Hors règles d'or, criblé aussi.** Dix-huit contrôles non bloquants et deux bloquants ; **onze des vingt rouges tiennent dans quatre familles**, listées d'abord.

- **Famille 1 — les quatre maquettes `docs/maquettes/animations-reseau/` (dhcp, dns_en_detail, ping, trajet_d_une_page_web ; #1270 du 11/12, « déposées comme maquettes, pas câblées »)** : `controle_tactile.py` (P1, un champ sans les 16 px), `controle_licence.py` (sans mention), `controle_atteignabilite.py` (hors de l'index), `controle_axe.mjs` (sans `lang`) — **quatre rouges pour quatre fichiers qui ne sont pas des pages du site**. Les contrôles lisent tout `.html` du dépôt hors archive ; `docs/maquettes/` n'est exclu nulle part. Verdict : **ni les pages ni les contrôles — un dossier à déclarer** : soit les maquettes reçoivent `lang`, la licence et la règle des 16 px (trois lignes chacune, elles finiront câblées dans les séquences réseaux), soit `docs/maquettes/` entre dans les exclusions communes (`controle_atteignabilite.py` a déjà ses « tolérées déclarées »). | Une PR d'outils ou une PR de maquettes.
- **Famille 2 — les trois pages de l'audit Copilot (11/12 : EPIC-01 #1263, EPIC-02/03 #1265, EPIC-04 #1268)** : `index.html` et `parcours-revision.html` **sans la règle des 16 px sur leur champ** (`controle_tactile.py`, **P1 : iOS zoome sur la page d'accueil** depuis que la recherche y est) ; `index.html` écrit `?type=qcm` dans une URL (`controle_sigles.py` : un paramètre de requête n'est pas de la prose — **contrôle à affiner**, une ligne, ou écrire `type=QCM`) ; `competences.html` **garde dans `localStorage` sans « Effacer » ni note « poste partagé »** (`controle_sauvegarde_locale.py`) et **s'imprime noir sur noir, 76 textes** (`controle_impression.mjs` : une page neuve sans la palette papier) ; `tableau-de-bord-qualite.html` **nomme quatre règles d'or et `_outils/`** (`controle_regles_visibles.py`, P1) — c'est une page de fabrique pour Pascal, pas une page élève : l'exempter comme `tp_modele_demonstration.html`, ou retirer les numéros. Verdict : **vrais défauts de pages neuves livrées hors des gabarits communs** (le même constat que le 10/12 pour Toulouse et la planche des coupes) — sauf le sigle, contrôle à affiner. | Une PR transversale (quatre pages, cinq retouches).
- **Famille 3 — `controle_verrous.mjs` ⛔ 120 pages : `__infobulleComp = true`** (n°388, #1246/#1250/#1260 : le témoin « une seule pose » du bloc des infobulles, `_outils/infobulle_competences/infobulle.js` ligne 7). **Contrôle périmé, exactement comme `__horsLigne384` la semaine dernière** (réglé #1211) : un témoin de bloc commun, pas une trace d'élève. | Une ligne dans `PAS_DES_OBSERVATIONS` + banc ; **et une règle de fabrique** : un bloc commun qui pose un témoin `window.__…` l'inscrit dans `PAS_DES_OBSERVATIONS` le jour même (à écrire dans `controle-qualite-lot`, chantier 1 du 10/12 à compléter).
- **Famille 4 — `controle_mode_mission.py` M3, 4 synthèses élève des lots réseaux** (3e_C4.7-C4.8, 3e_C4.8 atelier, 4e_C4.7-C4.9, 5e_C4.7-C4.8) : « bloc différent de la source ». Les quatre synthèses ont été réécrites le 11/12 (revue des neuf lots réseaux, #1240/#1243, puis la ligne des compétences #1271) sans relancer `mode_mission/poser.py`. **Pages en retard sur la source** : reposer. | `python3 _outils/mode_mission/poser.py` sur quatre pages ; une PR thème 2.
- **`controle_regle4.py` ✘ — `5e_C4.1/atelier_coupes_composants.html`** : depuis qu'elle porte le mode mission (#1214), la planche des coupes est jugée comme une page élève close et n'a ni « Prêt·e à t'entraîner » ni « Bonus ». C'est une planche d'observation, pas une séquence : **contrôle** — l'écarter avec sa raison écrite, comme les 38 autres pages écartées. | Une ligne.
- **`controle_hierarchie.py` ✘ 8 (3 H1, 5 H2) — 5 → 8.** Les trois du 10/12 tiennent (noscript de 3e_C4.1 #1095 ; consigne ①②③ du DNB 3e_C6.2 ; corrections en bloc de 4e_C6.2 et du TP mBot2 — chantier 6 du 10/12 non fait pour ces lignes) ; **trois neufs** : 5e_C4.7 « Le geste en quatre temps : ① le câble droit → ② … » (n°389 vague 2, #1259 : une consigne à quatre temps sur une ligne — liste), 3e_C7.1 deux murs de 133 et 125 mots (la correction du planning et « Avant de fabriquer » : textes du 08/12, n°385, grossis par l'audit T3 #1221) et 5e_C7.4 (111 mots sous « Situation déclenchante », les fils rouges #1229). **Vrais défauts de forme, petits**, posés par les vagues sans relire `texte-clair-et-aere` règle 6. | Huit retouches d'une ligne, trois PR de thème.
- **`controle_unites.py` ✘ 2** : 3e_C7.1 « Rafales de 250 m/s » — un leurre du menu du cahier des charges (l'élève choisit entre « 250 », « 250 km/h », « 250 m/s ») : la n°312 veut l'unité nommée même dans un leurre (« 250 m/s (mètres par seconde) ») ; 3e_C8.1 « 331 N·m » (#1227, audit T3). **Vrais défauts, petits.** | Deux lignes, deux PR thème 3.
- **`controle_fichiers_telechargeables.py` ✘** : 5e_C2.1 nomme `solutions_station_shenzhen_simulees.csv` sans lien (Shenzhen, 10-11/12). **Vrai défaut, une ligne.** | Thème 1.
- **`controle_schemas.mjs` ✘ 4 schémas** : Book Train svg n°15 (« Choisir » / « Charger le livre » en contact, **le même qu'au 10/12**, chantier 6 non fait) ; atelier de Toulouse (contact + trait sur texte, **le même** ; svg n°3 aujourd'hui, n°2 au 10/12 : un svg de plus en tête de page) ; **deux neufs du Correcteur T3** : `5e_C7.1/Images/doc_planning_equipe.svg` (#1221 — 3 débordements, 5 textes superposés : un document de QCM dessiné trop serré) et `atelier-cao/Images/tp3e_casquette_coupe.svg` (#1225 — un débordement). **Vrais défauts de dessin.** Les deux ⚠ neufs de la veille (presque égaux : 55 schémas ; flèche courte : 9) sont des mesures, hors sortie. | Quatre retouches de SVG, deux PR (thème 2, thème 3).
- **`controle_sauvegarde_locale.py` ✘ 3** : `competences.html` (famille 2) ; **l'atelier de Toulouse toujours sans note « poste partagé »** (#1230 a posé les 16 px, pas la note) ; les deux TP CAO du 10/12 sont réglés (#1225). | Une ligne `data-note="poste-partage"` ; thème 2.
- **`controle_contraste_liens.mjs` ✘ 4 liens / 2 pages** : 5e_C7.1 (trois liens « 2 · Tester le voyant », « 3a », « 3b », #1163) et 4e_C8.1 — **les mêmes qu'au 10/12**, « en attente après la fin du Correcteur » (10/12 suite 6) ; le Correcteur a fini sans les prendre. 4e_C6.2 est réglé (#1230). **La règle `a{color}` sur fond sombre dans les gabarits communs** reste posée depuis le 03/12. | Deux pages, thème 3.
- **`controle_impression.mjs` ✘ 2** : `competences.html` (famille 2) ; **4e_C6.1, un texte** : le listing du billet de sortie mis en couleurs le 10/12 (#1230, n°13) porte une couleur sous 4,5 : 1 sur le papier d'une page à fiche papier. **Vrai défaut, un jeton.** | Une ligne, thème 2.
- **`controle_flux_animes.py` ✘** : `5e_C7.1/Images/chaine_indicateur_hall.svg` aux flux fixes — la chaîne d'information redessinée le 11/12 (#1212, « acquérir / traiter / communiquer ») sans relancer `animer_flux.py --ecrire`. **Page en retard sur l'outil** : la commande est dans la sortie. | Une commande, thème 3.
- **`controle_schema_sous_les_yeux.py` ✘ S1** : 4e_C7.5 activité 1 « ci-dessous » vers un schéma hors du bloc — le renvoi existait (08/12), c'est le bloc qui a bougé le 11/12 (n°388, n°390 : #1250, #1273). **Vrai défaut d'une ligne.** | Thème 3.
- **`controle_axe.mjs` ✘ 7 reculs** : les quatre maquettes (famille 1) ; `_ressources-communes/etiquettes/demo-etiquettes.html` (#1242, la page de démonstration des étiquettes n°388 : contraste 2 nœuds, pas de `main`, 20 régions) — une page de démonstration, pas une page élève : la mettre à la référence ou la corriger (elle sert de modèle : autant qu'elle soit propre). | Une page.
- **Règles en essai (n°370), 18 textes coupés** : les mêmes composants communs + `figure.jumeau-jardin` (#1217). Toujours une PR d'outils et de composants (`synthese-vulgarisee` : `div.cel` ; `cac-defile` ; `.sr-seul` ; le volet du jumeau). | 1 PR d'outils.
- **Dérive des générateurs : 0** — chantier 2 du 10/12 fait (#1211), les dix dérives résorbées ; rejouée deux fois (le rapport, puis `derive_generateurs()` à part) : neuf générateurs à 0, zéro fichier changé.
- **Codes COUVERT non mesurables (8)** : inchangés ; chantier 6 du 03/12 non fait.
- **Registre** : `registre_regles.py` ✅ — 378 numéros, aucun en double, prochain n°391. Cinq règles en deux jours : n°386 (clé de voûte, schéma à compléter), n°387 (en essai, animation qui parle), n°388, n°389 (clé de voûte, Packet Tracer), n°390. Treize règles en essai.

**Lecture d'ensemble.** Deux semaines de suite, la moitié des rouges sont **des contrôles qui ne connaissent pas une règle neuve ou une page neuve** (le témoin `__infobulleComp`, la planche jugée comme une séquence, le paramètre `?type=qcm`, quatre maquettes lues comme des pages) ; l'autre moitié, **des pages neuves livrées hors des gabarits communs** (les trois pages de l'audit Copilot, comme Toulouse et les coupes le 10/12) et des **pages en retard sur leur source** (quatre synthèses réseaux, une chaîne d'information). **Les chantiers du 10/12 ont été faits, sauf trois lignes restées « à la session FAST »** (n°300, les liens pâles de 5e_C7.1 et 4e_C8.1, Book Train svg n°15) — une session qui s'est close sans les reprendre : la ligne « en attente, après la fin de… » du relais (n°383) doit être relue par la session suivante, ce que le skill `session-autonome` § 4 dit déjà. Le chantier qui vaut le plus cette semaine : **que toute page neuve hors d'une séquence (maquette, tableau de bord, démo) passe par les mêmes gabarits ou soit déclarée hors site** — et que le chantier 1 du 10/12 (la liste des contrôles rejoués par toute vague) soit complété d'une ligne : « un bloc commun qui pose un témoin `window.__…` l'inscrit dans `PAS_DES_OBSERVATIONS` ».

## 3. Contrôles du site (technique)

| Contrôle | Sortie | Dernière ligne | Priorité si rouge |
|---|---|---|---|
| `controle_liens.py` | ✅ 0 | ✅ aucun lien mort, aucune ancre introuvable dans le périmètre regardé | P1 |
| `controle_regles_visibles.py` | ✘ 1 |      Dis-le en mots d'élève, sans renvoi — ou retire la phrase. Le numéro de règle va au journal. | P1 |
| `controle_tactile.py` | ✘ 1 | ✘ 6 écart(s) : 184 pages à champs, 24 pages à lien d'évitement, 5 gabarits | P1 |
| `controle_hierarchie.py` | ✘ 1 | 199 page(s) lues · H1 énumération en ligne : 3 · H2 mur sans repère : 5 · H3 paragraphe tout en gras : 0 · H4 cellule-pavé : 0 · H5 item-pavé : 0 · H6 pavé hors séquence : 0 | P2 |
| `controle_mode_essentiel.py` | ✅ 0 | ✅ en mode essentiel, aucune carte ne se réduit à son titre | P2 |
| `controle_debordement.py` | ✅ 0 | 199 page(s) lues · ✅ aucun tableau de 3 colonnes ou plus sans filet mobile | P2 |
| `controle_competences.py` | ✅ 0 | ✅ chaque compétence du CRCN se lit en toutes lettres, et chaque étiquette la détaille au survol — intitulé, cadre, « Ici : » (règle d'or n°314) | P2 |
| `controle_formulations.py` | ✅ 0 | Toute autre façon d'écrire une formulation échappe à ce contrôle. | P2 |
| `controle_impression_papier.py` | ✅ 0 | ✅ chaque séquence s'imprime en fiche papier, à jour | P2 |
| `controle_boutons_vivants.py` | ✅ 0 | ✅ chaque bouton appelle une fonction qui existe dans sa page | P2 |
| `controle_longueurs.py` | ✅ 0 | Aucune banque signalée. | P2 |
| `controle_regle4.py` | ✘ 1 |      pas de bloc « Prêt·e à t'entraîner » · pas de bloc « Bonus » pour l'élève · aucun bouton QCM hors de la barre de navigation | P2 |
| `controle_medias.py` | ✅ 0 | ✅ chaque image du dépôt a une provenance écrite, et aucune n'est promise en vain | P1 |
| `controle_sigles.py` | ✘ 1 | ✘ 1 sigle(s) mal écrit(s), dans 1 page(s) (règle d'or n°313) | P2 |
| `controle_unites.py` | ✘ 1 | ✘ 2 écart(s) — unité sans son nom, ou option seule à le porter — dans 2 page(s) (règle d'or n°312) | P2 |
| `controle_fichiers_telechargeables.py` | ✘ 1 |      · « solutions_station_shenzhen_simulees.csv » existe (solutions_station_shenzhen_simulees.csv) et une mention au moins n'a pas de lien | P2 |
| `controle_atteignabilite.py` | ✘ 1 |      faire, c'est exister sans que personne puisse l'ouvrir (règle n°272). | P2 |
| `controle_rapports_tests.py` | ✅ 0 | ✅ aucun rapport n'attribue ses résultats à un script absent | P2 |
| `controle_blocs_dessines.py` | ✅ 0 | 509 page(s) lues · 2 dessin(s) en attente · ✅ aucun dessin de blocs hors registre | P2 |
| `controle_schemas.mjs` | ✘ 1 | charge (mesure, hors score) : 122 schéma(s) sur 717 au-dessus du repère (9 entités ou 12 flèches) · médiane 4 entité(s), 38 mot(s) | P2 |
| `controle_sauvegarde_locale.py` | ✘ 1 | ✘ une page qui garde les réponses de l'élève doit savoir les effacer et prévenir du poste partagé | P2 |
| `controle_gestes_outil.py` | ✅ 0 | ✅ chaque encart « les N gestes » nomme l'outil de sa page et se tient à sa porte | P2 |
| `controle_licence.py` | ✘ 1 |   - docs/maquettes/animations-reseau/trajet_d_une_page_web.html — page sans mention de licence | P2 |
| `controle_ordre_propositions.py` | ✅ 0 | ✅ nulle part la bonne réponse ne se devine à sa place | P2 |
| `controle_mode_mission.py` | ✘ 1 | 264 page(s) élève lue(s) · 264 portent le mode mission (2 activite, 51 atelier, 4 autre, 3 cahier, 2 entrainement, 60 lexique, 60 sequence, 69 synthese_eleve, 13 tp) · hors mission : 71 document pour l'enseignant, 79 QCM | P2 |
| `controle_schema_sous_les_yeux.py` | ✘ 1 | 1 ✘ (renvoi explicite vers un schéma qui n'est pas dans le bloc) · 23 ⚠ (schéma nommé sans figure : à juger) · 0 ⚠ S3 (schéma replié) · 16 page(s) concernées · 19 bloc(s) jugés justes (--juges pour les lire) | P2 |
| `controle_flux_animes.py` | ✘ 1 | 751 fichier(s) lus, 68 portent un nom de fonction · ✘ 1 fichier(s) aux flux fixes | P2 |
| `controle_correction_complete.py` | ✅ 0 | 4 K1 (aucune correction) · 2 K2 (correction sans la production) · 5 K3 (fichier non donné) · 5 page(s) | P2 |
| `controle_correction_illustree.py` | ✅ 0 | 0 D1 (schéma muet sans le complet) · 0 D2 (dessin attendu non montré) · 5 D3 (sans correction) · 5 page(s) · 11 bloc(s) jugés justes | P2 |
| `controle_chaine_a_completer.py` | ✅ 0 | ✅ chaque chaîne à compléter utilise l'outil commun, à jour, et ses étapes sont complètes | P2 |
| `registre_regles.py` | ✅ 0 | ✅ aucun numéro de règle d'or n'est défini deux fois (378 numéros lus, prochain n°391) | P2 |
| `controle_consigne_question.py` | ✅ 0 | 14 C1 (énoncé sans consigne) · 0 C2 (tableau ou grille sans consigne) · 10 page(s) | P2 |
| `controle_mouvement.py` | ✅ 0 | 360 page(s) animée(s), 1107 animation(s) · ⚠ M1 0 sans repli « moins de mouvement » · ⚠ M2 0 page(s) dont une boucle sans fin ne s'arrête pas · 21 image(s) SVG en boucle | P2 |
| `controle_consignes_a_la_ligne.py` | ✅ 0 | 280 page(s) lues · 575 consigne(s) · N1 étapes numérotées sur une ligne : 0 · N2 actions enchaînées : 2 · N3 actions jointes par « et » (à juger) : 28 · 1 page(s) à reprendre | P2 |
| `audit_densite_lecture.py` | ✅ 0 | Bilan n°378 (en essai) : séances > 1200 mots 62/200 · blocs > 150 mots 45 % · blocs ≥ 60 mots sans visuel 81 % | P2 |
| `controle_voix_consignes.py` | ✅ 0 | Bilan n°379 (en essai) : consignes avec 🔊 67/572 (11.7 %) · voix du navigateur seule 0 · V 0 · A 0 | P2 |
| `controle_jetons_couleurs.py` | ✅ 0 | Bilan n°381 (en essai) : J1 0 dans 0 pages · sans palette 77 · couleurs distinctes 668 · isolées 452 | P2 |
| `controle_site_garde.py` | ✅ 0 | hors-ligne (n°384) : 427 page(s) lue(s) · 427 à jour · 0 posée(s) ou mise(s) à jour · 0 en attente (autres sessions) · 0 refus | P2 |
| `controle_cle_reponses.py` | ✅ 0 | 📏 mesure (en essai) : aucune clé n'est refusée ; un ⚠ désigne une habitude d'écriture à relire, pas un hasard | P2 |
| `controle_definition_circulaire.py` | ✅ 0 | 📏 mesure (en essai) : rien n'est refusé sans --strict | P2 |
| `controle_focus_visible.py` | ✅ 0 | 📏 mesure (en essai) : rien n'est refusé sans --strict | P2 |
| `controle_squelette.mjs` | ✅ 0 | ✅ chaque séquence montre son ouverture au premier écran et sa clôture à la dernière séance, dans l'ordre | P1 |
| `controle_hors_ligne.mjs` | ✅ 0 | ✅ aucune page ne dépend du réseau pour s'afficher, et chaque activité en ligne le dit | P1 |
| `controle_impression.mjs` | ✘ 1 |      s'imprime pas : il disparaît, et la laser dépense sa cartouche à le cacher. | P2 |
| `controle_verrous.mjs` | ✘ 1 |      à l'initialisation ne doit pas enregistrer ce qu'elle affiche. | P2 |
| `controle_contraste_liens.mjs` | ✘ 1 | ⛔ Un lien qu'on ne peut pas lire n'est pas un lien. Règle d'or n°303. | P2 |
| `controle_code_colore.mjs` | ✅ 0 | ✅ chaque listing de code est en couleurs, comme dans un IDE (194 listing(s), 18 page(s) ; règle d'or n°13) | P2 |
| `controle_indices_qcm.mjs` | ✅ 0 | ✅ aucune banque ne livre sa bonne réponse par un mot absolu ou par l'écho de l'énoncé (76 banque(s), 2301 questions). | P2 |
| `controle_axe.mjs` | ✘ 1 | ✘ 7 recul(s) sur 425 page(s). Le détail des nœuds : --json <fichier>. | P2 |

## 4. Dérive des générateurs

| Générateur | Sortie | Dernière ligne |
|---|---|---|
| `build.py` | ✅ 0 | cahiers : 3 page(s) |
| `build_atelier.py` | ✅ 0 | écrit : atelier_3e_C7.1_planification_taches.html (255651 o) |
| `build_tp.py tp_5e_de_onshape.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_5e_de_onshape.html |
| `build_tp.py tp_5e_de_calottes.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_5e_de_calottes.html |
| `build_tp.py tp_4e_socle_assemblage.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_4e_socle_assemblage.html |
| `build_tp.py tp_3e_boitier_etanche.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_3e_boitier_etanche.html |
| `generer_les_quatre_pages.py` | ✅ 0 | écrit : sequence_3e_C9.2-C8.3_station_4_recette.html 393 Ko |
| `_outils/generer_lexique.py --tous theme-1-objets-systemes-usages-interactions theme-2-structure-fonctionnement-comportement theme-3-creation-conception-realisation-innovations` | ✅ 0 | 5e_C9.1                                                     30 notions → lexique_5e_C9.1.html |
| `poser.py --tout (le bloc n°384 reposé après les générateurs)` | ✅ 0 | hors-ligne (n°384) : 427 page(s) lue(s) · 427 à jour · 0 posée(s) ou mise(s) à jour · 0 en attente (autres sessions) · 0 refus |

Fichiers qu'une régénération changerait (0) — une retouche faite à la main sur ces pages sera écrasée :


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
| 5e_C8.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. Dossier squelette, README pointeur à écrire. |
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
| 4e_C8.3 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Aucune. Dossier squelette, README pointeur à écrire. |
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

**Exécuté** (sorties lues) : `rapport_audit.py --complet --generateurs` une fois, en entier (24 min, 7 h 20 → 7 h 44 : matrice, `verif_regles_audit.py`, les 41 contrôles de sa liste (40 `.py` et `controle_schemas.mjs`), `registre_regles.py`, ses 8 `.mjs` sous Chromium 158 dont `controle_axe.mjs` avec `axe-core` 4.10.2 installé dans le bac à sable, et les neuf générateurs relancés dans une copie hors git ; la dérive rejouée une seconde fois à part par `derive_generateurs()` : neuf à 0, zéro fichier) ; relancés à part pour le crible : `verif_regles_audit.py`, `bilan_revision.py`, `controle_regles_visibles.py`, `controle_tactile.py`, `controle_regle4.py`, `controle_sigles.py`, `controle_unites.py`, `controle_fichiers_telechargeables.py`, `controle_atteignabilite.py`, `controle_hierarchie.py`, `controle_sauvegarde_locale.py`, `controle_licence.py`, `controle_flux_animes.py`, `controle_schema_sous_les_yeux.py`, `controle_mode_mission.py`, `controle_verrous.mjs`, `controle_contraste_liens.mjs`, `controle_impression.mjs`, `controle_axe.mjs --json`, `controle_schemas.mjs --json` (717 schémas, deux fois : avant et après les deux ⚠ neufs) ; les mesures des règles en essai : `controle_reprise_espacee.py --muet`, `mesurer_entrelacement.py --muet`, `controle_zoom_espacement.mjs --muet` puis sans `--muet` (398 pages), `banc_densite_lecture.py` puis `audit_densite_lecture.py --muet` et sur 4e_C9.1, `controle_voix_consignes.py` ; `git log` sur chaque ✘ ; les deux outils installés par la veille sur tout le dépôt (336 pages, 717 schémas) et leurs bancs (10 et 31 cas).

**Non exécuté** : les bancs des lots (`banc_*.py`, `tests_*.py`) ; un navigateur réel avec un lecteur d'écran ; `controle_zoom_espacement.mjs --strict` ; aucun script des quatorze dépôts de la veille ; aucune régénération dans le dépôt lui-même ; la mesure en classe des règles en essai ; `rapport_audit.py` sur `main` après #1276-#1279 (fusionnées pendant la mesure). Le rapport du 10/12 n'a pas été rejoué : ses chiffres sont repris de son texte.

## Veille du 2026-12-18 — skills et plugins (lecture seule ; deux idées installées, réécrites de zéro)

*Méthode : onze requêtes WebSearch (ressources HTML accessibles et élèves dyslexiques ; enseignement, récupération, évaluation formative, exemples résolus ; schémas SVG, animations, explainers ; Arduino, Vittascience, Packet Tracer, Filius ; QCM et leurres ; FALC, voix off ; impression et fiches ; CAO, impression 3D, Python au collège ; X ; vocabulaire, métacognition, charge cognitive ; lecteur d'écran et WCAG). Quatorze dépôts repérés hors de `SKILLS_AUDIT.md`, tous clonés en lecture seule (`git clone --depth 1`) dans le bac à sable, chacun épinglé sur son commit. Lus : la licence, la liste des fichiers, les crochets, les `.mcp.json`, les appels réseau, et les SKILL.md cités, en entier pour douze d'entre eux. **Aucun script exécuté, rien installé tel quel.** Les verdicts sont au registre `SKILLS_AUDIT.md` (ligne « Veille du 18/12/2026 ») ; les installations sont dans la PR #1281, fusionnée (garde `perimetre` verte, bancs verts, `main` fusionné).*

| Nom | Dépôt | Licence | Ce qu'il fait | Ce qui gêne | Verdict |
|---|---|---|---|---|---|
| **worksheet-md** | `isatimur/worksheet-md`, `61f8e92` | MIT | moteur Node de fiches d'exercices du primaire (calcul, mots mêlés, horloges) et leur corrigé, en une page HTML ; mode `--dyslexia` : Lexend, lettres espacées, pas d'italique, papier crème | Google Fonts (n°305), primaire, 40 scripts | **Installé, réécrit de zéro (l'idée du mode dys)** : `_outils/controle_lisibilite_dys.mjs` — I1 phrase en italique, M1 phrase en capitales, J1 justifié, L1 interligne sous 1,3 (médiane donnée), S1 souligné hors lien, d'après le BDA Style Guide ; 336 pages : **I1 397 dans 57 pages, dont 188 dans les quatre TP CAO** ; banc 10 cas verts |
| **explainer-scenes** | `gregodouglas/explainer-scenes-skill`, `6827ffa` | MIT | kit de schémas d'architecture animés (GIF, MP4) pour lettres d'information, avec un `check` de mise en page (chevauchements, flèches derrière les boîtes, boîtes presque égales, flèches trop courtes, vide) | 23 scripts, Chrome + ffmpeg, style « ByteByteGo » ; nos schémas sont dessinés (n°310) | **Installé, réécrit de zéro (deux idées du `check`)** : ⚠ presque égaux et ⚠ flèche courte dans `controle_schemas.mjs` ; 717 schémas : **55 et 9** ; banc 31 cas verts |
| A4print | `stass-1/A4print`, `6ef059c` | MIT | une feuille conçue en `cqw`, identique à l'écran et au papier ; `fit-check.sh` : pages, remplissage, titre orphelin, `ladder`, `hole` | une maquette par feuille ; export par Chrome headless | **Refusé** : `mesurer_impression.py` et `banc_papier.py` mesurent déjà pages, blanc et titre seul ; `ladder` et `hole` sont des jugements de maquette |
| lesson-assessment-designer | `chuonglife/lesson-assessment-designer-skill`, `2558c80` | MIT | tableau de spécification de Bloom, items de cinq types, deux formes mélangées, corrigé qui explique chaque option, GIFT/CSV/Udemy ; `build_assessment.py` refuse une clé double, un fourre-tout, un mot absolu, une lettre à plus de 40 % | `python-docx`, cadre de formation adulte, libellés en anglais imposés | **Refusé** : ses règles d'items sont déjà `controle_indices_qcm.mjs`, `controle_cle_reponses.py`, `controle_longueurs.py`, `controle_question_seule.py` ; le tableau sujet × niveau demanderait d'étiqueter 2 301 questions — idée notée |
| animdiagram | `praveenvijayan/animdiagram`, `a8edca7` | MIT | SVG animés par `@keyframes` seulement (lisibles dans `<img>`), budgets 9 nœuds / 12 flèches / 8 événements, « le cadre fixe est le schéma » | style SpacetimeDB sombre, monospace | **Refusé** : la règle du cadre fixe est `controle_mouvement.py` M1 ; les flux animés existent (`animer_flux.py`) ; budgets déjà dans `controle_schemas.mjs --charge` |
| Explainer | `Angelopvtac/explainer-pack`, `09fd3f1` | MIT | explainers HTML denses, SVG en ligne, hors ligne, « la prose n'est que légende » ; `verify.ts` (viewBox, ids, prose) | esthétique sombre figée, cinq thèmes, « refuser une version claire » | **Refusé** : « peu de prose, un visuel par section » est la n°377/n°380 ; gabarit étranger |
| flow-diagram, animated-sketch-diagram | `yokingma/flow-diagram-skill` `55e44fd` ; `OLDyade/animated-sketch-diagram` `cfc0061` | MIT | schémas de flux éditables (238 fichiers, 107 scripts) ; schémas « encre sur papier beige » en GIF | des kits de dessin | **Refusés** : les schémas du dépôt sont dessinés (n°310, n°376) |
| accesslint | `AccessLint/skills`, `10157b0` | non relevée | audit WCAG 2.2 selon WCAG-EM, scan, inspection, correction, diff | `.mcp.json` : `npx -y @accesslint/mcp@latest` — du code téléchargé à chaque session | **Refusé** : `axe-core` tient déjà la mesure ; rien ne se télécharge au lancement (n°305) |
| simple-language | `sailorstale/simple-language`, `0286c42` | MIT | dix règles de langage clair EN/RU ; deux crochets `UserPromptSubmit` et `PostToolUse` | crochets ; anglais/russe | **Refusé** : `texte-clair-et-aere` |
| Worksheet-Skill | `HansTydecks/Worksheet-Skill`, `626a1b6` | **aucune** | fiches de travail en allemand, AFB I-III, deux PDF (fiche et corrigé) ; liste de contrôle « tout se lit en noir et blanc, la couleur n'est jamais seule porteuse » | sans licence ; allemand | **Refusé** ; **idée gardée** : la n°119 dit « jamais la couleur seule », rien ne la mesure — 94 pages élève nomment une couleur dans une consigne (« la flèche rouge », « en vert ») ; à décider (le fil « vert » d'un montage est une vraie couleur) |
| lxd-claude-skills | `FaintKom/lxd-claude-skills`, `bad99d8` | **aucune** | 128 skills de « learning experience design » (`cognitive-load-analyser`, Rive, Canvas…) | un port de `GarethManning` (mêmes `skill_id`), sans licence | **Déjà jugé** (famille GarethManning, 11/11) |
| 3DPrinting | `chriscantey/skill-3d-printing`, `c359a0f` | **aucune** | gabarit OpenSCAD à remplir (imprimante, buse) | sans licence | **Refusé** |
| rgaa-declaration-accessibilite | `Institut-du-Numerique-Responsable/claude_skill_accessibilite`, `dac3253` | MIT | **en français** : la déclaration d'accessibilité RGAA 4.1.2 d'un site public, au modèle officiel | hors sujet (obligation légale d'un site public) | **Refusé, hors sujet** ; une page « accessibilité » du site, qui dirait ce qu'il fait pour l'élève qui lit mal, reste une idée pour Pascal |

**Vus par leur description, non clonés, hors cible** : `mikekamminga/code-cad-skill`, `lia-arch/las-freecad-skill`, `Ericonaldo/Claude-CAD-skill`, `zhuyansen/awesome-3d-skills` (la CAO comme code — l'élève modélise à la main dans Onshape), `giltal/claude-skills` (ESP32), `chr1stophe` (gist `/learn`), `siavashdelkhosh81/learning-skills`, `claude-code-best` (`teach-me`), `ARA-Labs/plain-language-skill`, `Mikefluff/skills` (apprenant adulte ou langage clair : n°369, `texte-clair-et-aere`), `OneWave-AI` et `mohitagw15856` (`quiz-maker`, vus le 15/11). **Déjà jugés, non rejugés** : `nembal/dyslexia-skill`, `brissonjo-sudo`, `numerique-gouv/dsfr-skill`, `dmccreary`, `kal-eficia`, `DrCatHicks`, `lyndonkl`, `Walid5w`, `alexknowshtml`, `HeiGeAi`, `kallitaxi`, `auxesis`, `rt3norio`, `ghulqdev/packet-tracer-skill`, `luuspoo-create`, `michaelseth` et `JoyTim-777` (forks de GarethManning), `Jellypod-Inc`, `danielcregg/moodle-mcq`, `Aryanutkarsh/SeeCode`. Rien de nouveau qui touche Filius, Packet Tracer, Vittascience ou Python au collège. Reste : `orphans`/`widows` à 3 dans `papier.css` (vague à part).

## 6. Décisions pour Pascal

*Les chantiers, dans l'ordre proposé ; chacun est une PR courte. Rien n'a été corrigé par ce rapport ; la PR de veille (#1281) est fusionnée ; cette PR d'audit se fusionne elle-même quand la garde est verte (décision du 10/12).*

- [ ] **Chantier 1 — trois pages neuves hors des gabarits (P1 sur la page d'accueil)** : `index.html` et `parcours-revision.html` reçoivent la règle des 16 px sur leur champ (iOS zoome) ; `competences.html` reçoit « Effacer », la note « poste partagé » et la palette papier ; `tableau-de-bord-qualite.html` est exempté de `controle_regles_visibles.py` (page de fabrique) ou perd ses numéros — une PR transversale ?
- [ ] **Chantier 2 — les quatre maquettes réseau de `docs/maquettes/`** : `lang`, licence et 16 px (elles finiront câblées), ou le dossier déclaré hors site dans les quatre contrôles — lequel ?
- [ ] **Chantier 3 — trois lignes d'outil** : `__infobulleComp` dans `PAS_DES_OBSERVATIONS` de `controle_verrous.mjs` (120 → 0) ; la planche des coupes écartée de `controle_regle4.py` avec sa raison ; `controle_sigles.py` ignore un paramètre d'URL (`?type=qcm`) — **et la règle de fabrique** « un bloc commun qui pose un témoin `window.__…` l'inscrit dans `PAS_DES_OBSERVATIONS` le jour même » dans `controle-qualite-lot` ?
- [ ] **Chantier 4 — les pages en retard sur leur source** : `mode_mission/poser.py` sur les quatre synthèses réseaux ; `animer_flux.py --ecrire` sur la chaîne de 5e_C7.1 — deux commandes, deux PR de thème ?
- [ ] **Chantier 5 — ce que le 10/12 avait laissé « à la session FAST »** et que personne n'a repris : la n°300 (trois pages → boutons radio, décision du 10/12 ; ou amender la n°300 si les menus dans une case de schéma sont voulus par la n°386), les liens pâles de 5e_C7.1 et 4e_C8.1 (et la règle `a{color}` sur fond sombre dans les gabarits, posée depuis le 03/12), Book Train svg n°15, la note « poste partagé » de Toulouse, le n°54 de 3e_C6.2 ?
- [ ] **Chantier 6 — les petits neufs** : huit lignes de hiérarchie (trois H1 en liste, cinq murs à repères) ; deux unités nommées ; un lien vers le CSV de Shenzhen ; deux SVG du Correcteur T3 (planning d'équipe, coupe de la casquette) ; le renvoi « ci-dessous » de 4e_C7.5 ; le jeton du listing de 4e_C6.1 sur papier ; la démo des étiquettes à la référence d'`axe` — six PR de thème courtes ?
- [ ] **Les TP CAO en italique** (première mesure dys : 188 phrases « ce que tu dois voir » en italique coloré) : un repère 👁 et le romain dans le gabarit de `build_tp.py`, puis régénérer les quatre TP ? Et `div.cel`, `cac-defile`, le jumeau du jardin (n°370, 18 textes coupés) : la PR d'outils et de composants ?
- [ ] **Règles en essai** : la densité remonte (médiane 948, 62 séances au-dessus de 1 200 ; les corrections du thème 3 ajoutent du texte quand elles ajoutent des activités) — la vague n°378 reste à 4 séquences sur 60 : qui la reprend, et dans quel ordre (les cinq plus lourdes sont nommées) ? La voix décolle (11,7 %) : les prises de Shenzhen et de Herschel sont-elles validées ?
- [ ] **Veille du 18/12** (ci-dessus) : deux idées installées et fusionnées (#1281) ; **rien de tiers n'attend un « oui »** ; deux idées gardées sans outil : la couleur nommée seule dans une consigne (94 pages), une page « accessibilité » du site.
- [ ] **La tâche du dimanche** : quatrième dimanche sans rapport (29/11, 06/12, 13/12) ; celui-ci a été fait le vendredi 18/12 à 7 h 17 (Martinique). Déplacer l'heure ou le jour de la tâche ?
