# Rapport d'audit des trois thèmes — 2026-12-10

*Écrit par `_outils/rapport_audit.py` (complet). Il mesure et classe ; il ne corrige rien. Les décisions sont à la fin.*

## Résumé

| | Compte | Priorité |
|---|---|---|
| Contrôles bloquants rouges | 1 (controle_tactile.py) | P1 |
| Codes À VÉRIFIER / ABSENT | 0 | P1 |
| Codes COUVERT sans preuve au QCM (0 question marquée, QCM marqué par code) | 0 sur 59 | P1 |
| Codes COUVERT dont la preuve n'est pas mesurable (QCM non marqué par code, ou absent de la racine) | 8 sur 59 | décision |
| ✘ de règles d'or (à cribler) | 7 sur 7 pages | P2 |
| Codes EXISTANT À AMÉLIORER | 0 | P2 |
| Fichiers qu'une régénération changerait | 119 | P2 |
| Anomalies notées dans la matrice | 110 codes | P3 |

## Depuis la semaine dernière

*Rapport précédent : `RAPPORT_AUDIT_2026-12-03.md` (main à #1015, mesuré le jeudi 03/12 ; sa n°369 rejouée après #1036). Celui-ci : la tâche du dimanche 06/12 (17 h 35, Martinique) a été rejouée le mercredi 09/12 à 14 h 05 — cette session a livré et fusionné sa veille (#1189) mais s'est close avant de pousser son rapport (le fichier `RAPPORT_AUDIT_2026-12-09.md` est resté dans son bac à sable, jamais commité) — puis **le jeudi 10/12/2026 à 2 h 20** (Martinique), `--complet --generateurs` sur `main` après #1190 (`4fb07a41`, 09/12 à 18 h 34 UTC). **Pendant la mesure et le crible** (2 h 27 → 3 h 30), #1193 (le pas à pas de l'éditeur Python, 2 h 33) et #1194 (la veille de ce rapport, 2 h 49) ont été fusionnées : toutes les lignes du résumé valent pour `main` à #1190. Chromium 158 ; `axe-core` 4.10.2 dans le bac à sable (outil de contrôle, non versionné) : `controle_axe.mjs` a tourné. Durée : 20 minutes (2 h 27 → 2 h 47). Un rapport porte la date de sa mesure (décision du 03/12).*

| Ligne du résumé | 03/12 | 10/12 | Lecture |
|---|---|---|---|
| Contrôles bloquants rouges | 0 | **1** (`controle_tactile.py`) | `3e_C6.2/atelier_toulouse_algorigrammes.html`, page neuve du 08/12 (#1160, atelier DNB de Toulouse) : un champ sans la règle des 16 px au toucher — la page a aussi ni mode mission, ni note « poste partagé » (voir le crible) |
| Codes À VÉRIFIER / ABSENT | 0 | **0** | — |
| Codes COUVERT sans preuve au QCM | 0 sur 59 | **0 sur 59** | — |
| Codes COUVERT dont la preuve n'est pas mesurable | 8 sur 59 | **8 sur 59** | les mêmes huit (quatre codes CAO prouvés par leur TP, 4e_C8.2-C8.3, 5e_C9.2-C9.3) ; chantier 6 du 03/12 non fait |
| ✘ de règles d'or | 5 sur 5 pages (n°54 : 4, n°23 : 1) | **7 sur 7 pages** (n°54 : 5, n°300 : 2) | **la n°23 de 4e_C9.1 est réglée** (#1122, la séquence en quatre séances) ; **les quatre n°54 du 03/12 sont toujours là** (chantier 2 non fait) **+ 3e_C2.1** (7 annoncées, 8 au QCM) ; **n°300 neuve, 2 pages** : des `<select>` posés dans les algorigrammes à compléter par la vague n°385 du 08/12 (#1156, #1163) — voir le crible : la n°300 et la n°385 se contredisent |
| Séquences propres sur 56 (`bilan_revision.py`) | 51 | **49** | les sept pages ci-dessus (0 écart d'aération partout) |
| Codes EXISTANT À AMÉLIORER | 0 | **0** | — |
| Fichiers qu'une régénération changerait | 0 | **119** | **116 ne sont pas une dérive des pages : c'est le bloc « réseau » de la n°384** (05/12, #1142) que les générateurs ne posent pas (`generer_lexique.py` 46 lexiques, `build.py` 40 ateliers + 14 synthèses + 3 cahiers, `build_atelier.py` 3) — `poser.py --tout` le repose après toute régénération (skill `site-hors-ligne`), mais `derive_generateurs()` de `rapport_audit.py` ne le sait pas : **le contrôle est en retard sur la règle**. Les **3 autres** sont une vraie dérive : les pages 2, 3 et 4 de la station de 3e_C9.2 sont **en retard sur leur source** (le script n°385 posé le 08/12 dans la page tout-en-un et la page 1, #1171, sans relancer `generer_les_quatre_pages.py`) : régénérer |
| Contrôles rouges non bloquants | 3 (`hierarchie`, `contraste_liens`, `code_colore`) | **9** | `hierarchie` 1 → 5, `contraste_liens` 2 → 3 liens, `code_colore` 1 (le même, chantier 4 non fait) ; **six neufs** : `verrous` (121 pages : `window.__horsLigne384 = true` posé par le bloc n°384 — **contrôle périmé**, une ligne), `impression_papier` (3 pages en retard sur la source du 05/12), `unites` (3 pages : « 12 V » sans « volts » dans les volets 3D du 03-04/12), `schemas` (3 schémas, 5 ✘), `sauvegarde_locale` (3 pages), `mode_mission` (2 pages neuves du 08/12) — voir le crible |
| `controle_axe.mjs` | vert, 0 nœud connu | **vert, 0** | 417 pages |
| Anomalies notées dans la matrice | 110 codes | **110** | — |
| Registre | 363 numéros, prochain n°376 | **373 numéros, prochain n°386** | n°376 (la chaîne se lit de gauche à droite), **n°377-381 sous la clé de voûte n°378** « Moins à lire, plus à voir et à entendre » (en essai), n°382 (Windows), **n°383 clé de voûte de la fabrique** (qui touche quoi), **n°384** (le site se garde hors ligne), **n°385 neuvième clé de voûte** (l'algorigramme se travaille là où la consigne se lit, 08/12, décision de Pascal) |

**Règles en essai, mesurées aujourd'hui** (elles ne refusent rien) :

| Règle | 03/12 (ou départ) | 10/12 | Lecture |
|---|---|---|---|
| n°369 · n°372 — « Ce qui compte revient » (`controle_reprise_espacee.py`) | 81 séances sur 124 sans reprise, 41 bilans sans « flou » (après #1036) | **0 sur 136 séances ; 0 bilan** — ✅ | la vague « Fais-le dès maintenant » du 03/12 est **finie sur les 60 séquences** (136 séances n°2 et suivantes). Reste ce que le contrôle ne voit pas : que la reprise porte sur un acquis 🔑 d'une séance précédente — et **la mesure en classe**, toujours à faire |
| n°371 — le QCM entrelace (`mesurer_entrelacement.py`) | 70 banques sur 70 avec le mode mélangé ; 69 par blocs | **70 sur 70 ; 69 par blocs** (médiane 2) | inchangé, par décision (le parcours complet garde ses blocs) |
| n°370 — lisible à 200 % et lettres espacées (`controle_zoom_espacement.mjs`) | 0 défilent de côté ; 4 coupent du texte ; 290 cibles < 24 px | **0 ; 17 coupent ; 293** (398 pages) | **13 de plus, deux composants communs neufs** : `div.cel` (les petites cases des synthèses réécrites au modèle « deux pages » des 05 et 09/12 — 10 synthèses) et `div.cac-defile` (la chaîne qui se lit de gauche à droite, n°376 du 03/12 — 7 séquences) ; les quatre du 03/12 restent (`cac-dessin`, le `thead` et les `label.sr-seul` du TP mBot2, un `span` de `tp_5e_de_onshape`). Toujours **une PR d'outils et de composants, pas 17 PR de pages** |
| n°377 · n°378 — densité de lecture (`audit_densite_lecture.py`) | départ 05/12 : médiane 904 mots par séance (7,1 min) ; 58 séances sur 195 > 1 200 ; 45 % des blocs > 150 | **médiane 914 (7,2 min) ; 58 sur 198 > 1 200 ; 45 %** | la vague n°378 (4 séquences faites sur 60) n'a pas encore déplacé la médiane ; les trois séances de plus sont celles de 4e_C9.1 découpé en quatre. Banc `banc_densite_lecture.py` : 10 cas verts |
| n°380 — l'écran montre ce dont il parle | départ 05/12 : 82 % des blocs ≥ 60 mots sans visuel (881 sur 1 068) | **81 % (877 sur 1 080)** | même lecture : la vague commence |
| n°379 — une consigne s'écoute (`controle_voix_consignes.py`) | départ 05/12 : 0 consigne sur 564 | **17 sur 564 (3,0 %)** ; 10 pages à voix naturelle (9 animations), 1 page à la synthèse du navigateur seule (3e_C1.1) | une seule séquence a ses consignes en Piper : **4e_C9.1** (15 prises validées le 05/12). La voix se produit sur le PC de Pascal : la vague attend ses prises |
| n°381 — une couleur dit la même chose partout (`controle_jetons_couleurs.py`) | 107 écarts → 0 (05/12) | **J1 : 4 dans 1 page** | `5e_C4.1/atelier_coupes_composants.html` (page neuve du 08/12, #1178) : quatre jetons à une autre valeur que la palette (`--border`, `--panel`, `--sub`…) — la même page est aussi sans mode mission |

**Suivi des chantiers de l'audit premium du 05/12** : consignes à voix Piper — **1 séquence sur 60** (4e_C9.1, 17 consignes 🔊 ; aucune nouvelle prise depuis le 05/12, les quatre séquences « faites » de la n°378 attendent leurs prises sur le PC de Pascal) ; séance pilote 4e_C9.1 séance 2 — **2 696 → 1 774 mots visibles** (−34 %, `audit_densite_lecture.py`), encore au-dessus des 1 200 ; la séquence compte maintenant quatre séances (1 413 / 1 774 / 1 661 / 1 393), toutes au-dessus du repère : la suite est dans le suivi `docs/chantiers/SUIVI_CLE_378.md` (4 faites, 56 à faire).

**PR fusionnées dans l'intervalle** (#1039 → #1190 à la mesure, **111 PR** en sept jours ; puis #1193 et #1194 ; règles d'or **n°376 → n°385**). Les grandes lignes : le **05/12** (54 PR) — l'audit ChatGPT des animations et les **essais prédits** (moteur commun `_outils/essai_predit/`, trois thèmes), **SimuLab** (le sonar du mBot2, la casquette, la pince), la **clé de voûte n°378** et ses trois skills, la vague n°381 (107 écarts → 0), le pilote 4e_C9.1 puis le lampadaire de 5e (quatre séquences allégées, voix câblée), les synthèses sur deux pages (26 synthèses, trois thèmes), la **n°383** (qui touche quoi, automatique à l'ouverture), le skill `session-autonome`, la **n°384** (le site hors ligne, 369 pages, `sw.js`), l'audit « Ultra-premium total » relu, GSAP en copie locale, l'établi 3D commun ; le **08/12** (36 PR) — la **n°385** et l'algorigramme au pied de la consigne (trois thèmes, #1169-#1171), l'atelier DNB de Toulouse (#1160), les objets 3D n°2 à 7 par « Sentinelle » (#1172-#1185 : jardin, mBot2, lampadaire, station, Hangzhou, Pékin, coupes de composants) ; le **09/12** (5) — deux synthèses de 5e au modèle, la n°384 rattrapée, le skill `bible-cinema`, la veille du 09/12 (voix relue, clé des réponses, question au positif), la licence sur deux pages ; le **10/12** (3) — le pas à pas de l'éditeur Python, « toute PR prête se fusionne », Shenzhen corrigée.

**Ce que ça veut dire.** Même dessin que les deux semaines précédentes, en plus net : **tout ce qui remonte vient des vagues du 05/12 et du 08/12, livrées lot par lot avec leurs bancs verts mais sans rejouer les contrôles transversaux** — et cette fois deux des rouges ne sont pas des pages mais **des contrôles en retard sur deux règles neuves** (la n°384 : 116 « dérives » et 121 « verrous » qui n'existent pas ; la n°385 : des `<select>` dans un schéma que la n°300 refuse). Le chantier 1 du 03/12 (la liste des contrôles rejoués par les PR « lot par lot ») n'a pas été fait, et les chantiers 2 à 5 non plus : **quatre des cinq n°54, le lien de 4e_C6.2 et de 4e_C8.1, le listing gris de 4e_C6.1, la légende de 5e_C1.1 sont les mêmes qu'il y a une semaine.** Côté élève, rien n'empêche de travailler : un nombre faux sur une carte, un lien pâle, un champ qui zoome sur iPhone dans un atelier neuf, un « 12 V » sans son nom. Côté fabrique, la semaine a été énorme (111 PR, neuf règles, deux clés de voûte) et **la reprise espacée (n°369, en vigueur depuis le 03/12) est posée partout** — 136 séances sur 136, zéro manque sur tout le site.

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
| n°54 | 5 | 5 | T1:1 T2:2 T3:2 | nombre annoncé ailleurs 7 illustrées annoncées, 8 dans le QCM | à lire page par page |
| n°300 | 2 | 2 | T3:2 | question dans le flux 3 question(s) posée(s) par une liste déroulante — le menu natif se dessine par-dessus l'énoncé ; à | à lire page par page |

### Par page

| Page | Thème | Règles en ✘ |
|---|---|---|
| 3e_C2.1/sequence_3e_C2_pekin_borne.html | 1 | n°54 |
| 4e_C4.1_book-train/sequence_4e_C4.1-C4.2-C4.4_book-train.html | 2 | n°54 |
| 3e_C6.2/sequence_3e_C6.2_auto_test_station.html | 2 | n°54 |
| 3e_C7.1/sequence_3e_C7_capteur-confort-ny.html | 3 | n°300 |
| 5e_C7.1/sequence_5e_C7_mini-projet-objet.html | 3 | n°300 |
| 3e_C9.1/sequence_3e_C9.1_variables_types_systemes.html | 3 | n°54 |
| 5e_C9.1/sequence_5e_C9.1-C9.3_boite_etiquetee.html | 3 | n°54 |

### Crible du 10/12/2026 (vrai défaut / contrôle périmé) (Fable, après la sortie complète de `verif_regles_audit.py`, `bilan_revision.py`, et chaque contrôle rouge relancé à part ; chaque ✘ lu sur sa page et dans son historique `git log -S` ; la dérive rejouée dans une copie, générateur par générateur, puis `hors_ligne/poser.py` dessus)

*Ce qui tenait au 03/12 : une ligne réglée (la n°23), barrée avec sa PR ; le reste tient toujours et n'est pas rejugé. Les ✘ neufs sont tous datés des 03, 05 et 08/12.*

| Règle | Verdict | Ce qu'il faut faire | Taille |
|---|---|---|---|
| **n°54** (5 pages : Book Train 4/7, 3e_C6.2 3/6, 3e_C9.1 3/6, 5e_C9.1 3/8, **3e_C2.1 7/8**) | **Vrai défaut, la même famille qu'au 03/12, plus une.** Les quatre du 03/12 n'ont pas été corrigées (chantier 2 non fait) ; 3e_C2.1 (Pékin) a reçu une huitième image au QCM sans retoucher sa carte « Prêt·e à t'entraîner ». Le contrôle est juste. | Cinq nombres à corriger (trois PR de thème), **ou retirer le nombre d'illustrées de la carte partout** (le QCM le dit lui-même) — la question posée le 03/12 reste à trancher. | 5 pages, ou 1 vague |
| **n°300** (3e_C7.1 : 3 `<select>` `data-cf-python` ; 5e_C7.1 : 6 `<select>` `rgtCommandeOui/Non`, miroirs) | **Deux règles qui se contredisent — à trancher, pas à corriger.** La vague n°385 du 08/12 (#1156 « compléter l'algorigramme et tester le voyant », #1163) a posé, **dans les cases du schéma à compléter**, un menu déroulant par case (la commande Python de chaque branche). La n°300 refuse tout `<select>` qui pose une question (le menu natif se dessine par-dessus l'énoncé, pilote 3e_C1.1) ; la n°385 veut que la zone de réponse soit **dans** la case du schéma, où un groupe de boutons radio ne tient pas. Même nœud que le 07/11 (n°300 contre n°317). | Décision de Pascal : (a) convertir en boutons radio **sous** le schéma, avec l'étiquette de la case (gabarit du pilote) ; ou (b) exempter dans `verif_regles_audit.py` un `<select>` posé dans une figure d'algorigramme à compléter (`data-cf-python`, `data-rgt-select`), ≤ 6 choix — une ligne de contrôle, et la n°300 s'écrit « hors schéma à compléter ». | 2 pages, ou 1 ligne de contrôle |
| ~~**n°23** (4e_C9.1, +5 min au 03/12)~~ | **Réglé** : #1122 (le jardin programmé en quatre séances, 05/12). | — | 0 |

**Hors règles d'or, criblé aussi.**

- **Dérive des générateurs, 119 fichiers — 116 sont un contrôle en retard, 3 une vraie dérive.** Rejoué dans une copie : `generer_lexique.py` (46 lexiques), `build.py` des ateliers de représentation (40 ateliers, 14 synthèses, 3 cahiers), `build_atelier.py` (3 planifications) réécrivent la page **sans le bloc « réseau » de la n°384** (#1142, 05/12) ; `_outils/hors_ligne/poser.py` le repose et **le fichier redevient identique octet pour octet** (vérifié sur `atelier_4e_fast.html`, `cahier_4e_representations.html`, `lexique_5e_C9.1.html`). Le skill `site-hors-ligne` le dit (« après une régénération : `poser.py --tout` » ; `make_index.py` et `build_tp.py` le reposent d'eux-mêmes — les TP ne dérivent pas) ; `derive_generateurs()` de `rapport_audit.py` ne le fait pas. Sens : **ni la page ni la source, c'est le contrôle** — `derive_generateurs()` relance `hors_ligne/poser.py --tout` dans la copie après les générateurs (une PR d'outil), ou les trois générateurs posent le bloc comme `build_tp.py`. Les **3 pages de la station** (`station_2`, `_3`, `_4` de 3e_C9.2) sont, elles, **en retard sur leur source** : le script n°385 (« les liens directs vers les schémas sont relus une fois l'onglet restauré ») a été posé le 08/12 (#1171) dans la page tout-en-un et dans la page 1, à la main, sans relancer `generer_les_quatre_pages.py`. Sens : **régénérer** (puis `poser.py`), une PR thème 3 ; le script vise `#act2`, il est inerte sur les pages 2 à 4.
- **`controle_verrous.mjs` ⛔ 121 pages — contrôle périmé.** Chaque page qui porte le bloc n°384 se donne `window.__horsLigne384 = true` au chargement ; le contrôle lit toute valeur vraie de `window.__…` comme un verrou expérientiel ouvert sans geste. Ce n'est pas une trace d'élève, c'est le témoin du bloc. | Une ligne dans `PAS_DES_OBSERVATIONS` (comme `__clFs`, `__bonnesSimu` le 25/11) ; une PR d'outil. Depuis le 05/12, ce contrôle sort à 1 sur `main` sans que personne le dise (n°299).
- **`controle_tactile.py` ✘ — P1, 1 page neuve.** `3e_C6.2/atelier_toulouse_algorigrammes.html` (#1160, 08/12, « neuf cas logiques avec jumeaux numériques ») a un champ sans la règle des 16 px au toucher (iOS zoome) ; la même page est **sans mode mission** (`controle_mode_mission.py` M1) et **sans note « poste partagé »** (`controle_sauvegarde_locale.py`), et son svg n°2 a deux cadres « RADAR » qui se chevauchent sous un trait (`controle_schemas.mjs`, 3 ✘). **Vrai défaut, une page livrée sans les contrôles du site** — quatre rouges pour une page. | `mode_mission/poser.py`, le gabarit des champs, la note, le schéma : une PR thème 2.
- **`controle_mode_mission.py` ✘ (2 pages)** : la page ci-dessus et `5e_C4.1/atelier_coupes_composants.html` (#1178, 08/12, « Sentinelle ») — qui porte aussi les **4 écarts de palette** de la n°381 (J1). Deux pages neuves du 08/12 livrées hors des gabarits communs. | `poser.py` + les jetons de `_outils/jetons/palette.json` : une PR thème 2.
- **`controle_sauvegarde_locale.py` ✘ (3 pages) — deux familles.** L'atelier de Toulouse (vrai défaut, ci-dessus) ; et les TP `tp_4e_socle_assemblage` et `tp_5e_de_calottes` qui « stockent sans moyen d'effacer » : la clé est `anim-figee`, le réglage « moins de mouvement » du volet 3D (03/12, #1082), **une préférence d'affichage, pas une réponse d'élève** — comme `__clFs` pour les verrous. | Le contrôle apprend les clés de préférence (`anim-figee`), une ligne ; ou le volet 3D commun range son réglage sous une clé que le contrôle connaît déjà.
- **`controle_unites.py` ✘ (3 pages)** : « le convertisseur 12 V → 5 V », « la batterie 12 V » dans l'activité 1 de 3e_C4.3, 3e_C5.1 et 4e_C4.1 — les légendes des **volets 3D** du 03-04/12 (station, SOS station, jardin), sans « volts » en toutes lettres (n°312). **Vrai défaut, petit, une famille.** | « 12 volts (12 V) » à la première occurrence du volet, trois PR de thème 2 — ou une ligne dans `_outils/objet3d/` si les légendes viennent du générateur commun.
- **`controle_hierarchie.py` ✘ (5)** : H1 5e_C1.1 (la légende ①②③④ sur une ligne, **la même qu'au 03/12**, chantier 4 non fait) ; H1 3e_C4.1 (« Sans le script… 1) 2) 3) » : le texte de repli `<noscript>` des essais prédits, #1095 du 05/12 — à mettre en liste) ; H1 3e_C6.2 DNB (« Choisis un emplacement ①, ② ou ③ » sous « Complète l'algorigramme », #1154 du 08/12 — une consigne à trois choix sur une ligne : liste) ; H2 4e_C6.2 TP domotique (124 mots) et 3e_C9.1 TP mBot2 (155 mots) : deux **corrections complètes** d'un essai prédit (#1095, #1098 du 05/12) écrites d'un bloc, sans repère en tête de ligne (`texte-clair-et-aere`, règle 6). **Vrais défauts de forme, petits** : les trois neufs viennent de la vague « essais prédits » et de la n°385. | Cinq retouches d'une ligne, trois PR de thème.
- **`controle_contraste_liens.mjs` ✘ (3 pages)** : 4e_C6.2 et 4e_C8.1 **les mêmes qu'au 03/12** (chantier 4 non fait) ; **5e_C7.1 neuf** (#1163, 08/12, n°385). Même famille : le lien nu dans une carte sombre. | La règle `a{color}` sur fond sombre **dans les gabarits communs**, posée le 03/12 en question, devient urgente : trois pages en deux semaines.
- **`controle_code_colore.mjs` ✘ (4e_C6.1, 1 listing)** : **le même qu'au 03/12** (chantier 4 non fait). | Colorer le `pre.code` du billet de sortie ; une PR thème 2.
- **`controle_schemas.mjs` ✘ (3 schémas, 5 ✘)** : Book Train svg n°15 (« Choisir » / « Charger le livre » en contact, #1158 du 08/12, « tester les branches avant de créer dans draw.io ») ; l'atelier de Toulouse (ci-dessus) ; `5e_C4.1/Images/sonnette_du_portail.svg` (un trait pointillé passe sur « Wi-Fi », #1130 du 05/12, la sonnette dessinée pour la n°380). **Vrais défauts de dessin, petits.** Le contrôle n'est plus intermittent (deux sorties identiques). | Trois retouches de SVG, deux PR de thème 2.
- **`controle_impression_papier.py` ✘ (3 pages)** : 3e_C1.5, 4e_C1.4, 5e_C1.3 portent un bloc « fiche papier » différent de sa source `_outils/impression_papier/` (changée le 05/12 dans #1142) — les trois pages étaient **tenues par une autre session** ce jour-là (`en_attente.txt`) et n'ont reçu que le bloc n°384 après coup (5ecd9333), pas la fiche papier à jour. **Pages en retard sur la source** : `impression_papier/poser.py` sur les trois ; une PR thème 1.
- **Règles en essai (n°370), 17 textes coupés** : deux composants communs neufs (`div.cel` des synthèses « deux pages », `div.cac-defile` de la n°376) et les quatre anciens. | Une PR d'outils (`synthese-vulgarisee` : les cases `cel` en `min-width:0; overflow-wrap`, la chaîne défilante avec de la marge, exempter `.sr-seul`), pas 17 PR de pages.
- **Codes COUVERT non mesurables (8)** : inchangés ; chantier 6 du 03/12 non fait.
- **Registre** : `registre_regles.py` ✅ — 373 numéros, aucun en double, prochain n°386. Dix règles en essai (n°370, 371, 373, 374, 375, 377 à 381) ; n°369 et n°372 en vigueur depuis le 03/12, n°376, 382 à 385 en vigueur. **La n°369 est la première règle née d'une veille à atteindre zéro sur tout le site** ; la mesure en classe (reprise espacée, Luciole) reste à faire. Petit écart : **la n°384 manque au tableau du registre en tête du journal** (la règle est définie dans son entrée du 05/12 et `registre_regles.py` la lit ; une ligne à ajouter au tableau, avec son état « en vigueur »).

**Lecture d'ensemble.** Trois semaines de suite, le même dessin : **les ✘ du jour sont les ajouts des vagues**, et la liste des contrôles rejoués par les PR « lot par lot » (chantier 1 du 03/12) n'a toujours pas été écrite. Mais cette semaine, **la moitié des rouges sont des contrôles en retard sur deux règles neuves** (n°384 : la dérive et les verrous ; n°385 : la n°300), et ils se règlent en trois lignes d'outil ; l'autre moitié tient dans deux pages neuves du 08/12 livrées hors des gabarits (Toulouse, coupes de composants) et dans ce que le 03/12 avait déjà listé. **Le chantier qui vaut le plus reste le même : nommer, dans `controle-qualite-lot` et dans le skill qui pose une vague, les contrôles transversaux à rejouer** — et cette fois y ajouter `poser.py --verifier` (n°384) et `controle_mode_mission.py` pour toute page neuve.

## 3. Contrôles du site (technique)

| Contrôle | Sortie | Dernière ligne | Priorité si rouge |
|---|---|---|---|
| `controle_liens.py` | ✅ 0 | ✅ aucun lien mort, aucune ancre introuvable dans le périmètre regardé | P1 |
| `controle_regles_visibles.py` | ✅ 0 | ✅ aucune page lue par un élève ne laisse voir la fabrique (règle d'or n°309) | P1 |
| `controle_tactile.py` | ✘ 1 | ✘ 1 écart(s) : 177 pages à champs, 24 pages à lien d'évitement, 5 gabarits | P1 |
| `controle_hierarchie.py` | ✘ 1 | 199 page(s) lues · H1 énumération en ligne : 3 · H2 mur sans repère : 2 · H3 paragraphe tout en gras : 0 · H4 cellule-pavé : 0 · H5 item-pavé : 0 · H6 pavé hors séquence : 0 | P2 |
| `controle_mode_essentiel.py` | ✅ 0 | ✅ en mode essentiel, aucune carte ne se réduit à son titre | P2 |
| `controle_debordement.py` | ✅ 0 | 199 page(s) lues · ✅ aucun tableau de 3 colonnes ou plus sans filet mobile | P2 |
| `controle_competences.py` | ✅ 0 | ✅ chaque compétence du CRCN se lit en toutes lettres, et chaque étiquette la détaille au survol — intitulé, cadre, « Ici : » (règle d'or n°314) | P2 |
| `controle_formulations.py` | ✅ 0 | Toute autre façon d'écrire une formulation échappe à ce contrôle. | P2 |
| `controle_impression_papier.py` | ✘ 1 | (`controle_impression.mjs`, `_outils/impression_papier/banc_papier.py`). | P2 |
| `controle_boutons_vivants.py` | ✅ 0 | ✅ chaque bouton appelle une fonction qui existe dans sa page | P2 |
| `controle_longueurs.py` | ✅ 0 | Aucune banque signalée. | P2 |
| `controle_regle4.py` | ✅ 0 | ✅ toute séquence close par « Prêt·e à t'entraîner » puis « Bonus », un seul bouton QCM | P2 |
| `controle_medias.py` | ✅ 0 | ✅ chaque image du dépôt a une provenance écrite, et aucune n'est promise en vain | P1 |
| `controle_sigles.py` | ✅ 0 | ✅ chaque sigle garde ses capitales (règle d'or n°313) | P2 |
| `controle_unites.py` | ✘ 1 | ✘ 3 écart(s) — unité sans son nom, ou option seule à le porter — dans 3 page(s) (règle d'or n°312) | P2 |
| `controle_fichiers_telechargeables.py` | ✅ 0 | ✅ chaque fichier nommé dans une séquence se prend d'un clic | P2 |
| `controle_atteignabilite.py` | ✅ 0 | ✅ toute page du dépôt est atteignable depuis l'index, hors tolérées déclarées | P2 |
| `controle_rapports_tests.py` | ✅ 0 | ✅ aucun rapport n'attribue ses résultats à un script absent | P2 |
| `controle_blocs_dessines.py` | ✅ 0 | 500 page(s) lues · 10 dessin(s) en attente · ✅ aucun dessin de blocs hors registre | P2 |
| `controle_schemas.mjs` | ✘ 1 | charge (mesure, hors score) : 132 schéma(s) sur 723 au-dessus du repère (9 entités ou 12 flèches) · médiane 4 entité(s), 43 mot(s) | P2 |
| `controle_sauvegarde_locale.py` | ✘ 1 | ✘ une page qui garde les réponses de l'élève doit savoir les effacer et prévenir du poste partagé | P2 |
| `controle_gestes_outil.py` | ✅ 0 | ✅ chaque encart « les N gestes » nomme l'outil de sa page et se tient à sa porte | P2 |
| `controle_licence.py` | ✅ 0 | ✓ licence : 423 pages portent la mention, LICENSE.md présent | P2 |
| `controle_ordre_propositions.py` | ✅ 0 | ✅ nulle part la bonne réponse ne se devine à sa place | P2 |
| `controle_mode_mission.py` | ✘ 1 | 264 page(s) élève lue(s) · 262 portent le mode mission (2 activite, 49 atelier, 4 autre, 3 cahier, 2 entrainement, 60 lexique, 60 sequence, 69 synthese_eleve, 13 tp) · hors mission : 71 document pour l'enseignant, 79 QCM | P2 |
| `controle_schema_sous_les_yeux.py` | ✅ 0 | 0 ✘ (renvoi explicite vers un schéma qui n'est pas dans le bloc) · 20 ⚠ (schéma nommé sans figure : à juger) · 0 ⚠ S3 (schéma replié) · 12 page(s) concernées · 22 bloc(s) jugés justes (--juges pour les lire) | P2 |
| `controle_flux_animes.py` | ✅ 0 | 770 fichier(s) lus, 66 portent un nom de fonction · ✅ chaque chaîne a ses flux animés | P2 |
| `controle_correction_complete.py` | ✅ 0 | 4 K1 (aucune correction) · 2 K2 (correction sans la production) · 5 K3 (fichier non donné) · 5 page(s) | P2 |
| `controle_correction_illustree.py` | ✅ 0 | 0 D1 (schéma muet sans le complet) · 0 D2 (dessin attendu non montré) · 5 D3 (sans correction) · 5 page(s) · 11 bloc(s) jugés justes | P2 |
| `controle_chaine_a_completer.py` | ✅ 0 | ✅ chaque chaîne à compléter utilise l'outil commun, à jour, et ses étapes sont complètes | P2 |
| `registre_regles.py` | ✅ 0 | ✅ aucun numéro de règle d'or n'est défini deux fois (373 numéros lus, prochain n°386) | P2 |
| `controle_consigne_question.py` | ✅ 0 | 13 C1 (énoncé sans consigne) · 0 C2 (tableau ou grille sans consigne) · 10 page(s) | P2 |
| `controle_mouvement.py` | ✅ 0 | 359 page(s) animée(s), 1088 animation(s) · ⚠ M1 0 sans repli « moins de mouvement » · ⚠ M2 1 page(s) dont une boucle sans fin ne s'arrête pas · 21 image(s) SVG en boucle | P2 |
| `controle_consignes_a_la_ligne.py` | ✅ 0 | 280 page(s) lues · 569 consigne(s) · N1 étapes numérotées sur une ligne : 0 · N2 actions enchaînées : 0 · N3 actions jointes par « et » (à juger) : 27 · 0 page(s) à reprendre | P2 |
| `audit_densite_lecture.py` | ✅ 0 | Bilan n°378 (en essai) : séances > 1200 mots 58/198 · blocs > 150 mots 45 % · blocs ≥ 60 mots sans visuel 81 % | P2 |
| `controle_voix_consignes.py` | ✅ 0 | Bilan n°379 (en essai) : consignes avec 🔊 17/564 (3.0 %) · voix du navigateur seule 1 · V 0 · A 0 | P2 |
| `controle_jetons_couleurs.py` | ✅ 0 | Bilan n°381 (en essai) : J1 4 dans 1 pages · sans palette 78 · couleurs distinctes 678 · isolées 463 | P2 |
| `controle_site_garde.py` | ✅ 0 | hors-ligne (n°384) : 419 page(s) lue(s) · 419 à jour · 0 posée(s) ou mise(s) à jour · 0 en attente (autres sessions) · 0 refus | P2 |
| `controle_cle_reponses.py` | ✅ 0 | 📏 mesure (en essai) : aucune clé n'est refusée ; un ⚠ désigne une habitude d'écriture à relire, pas un hasard | P2 |
| `controle_squelette.mjs` | ✅ 0 | ✅ chaque séquence montre son ouverture au premier écran et sa clôture à la dernière séance, dans l'ordre | P1 |
| `controle_hors_ligne.mjs` | ✅ 0 | ✅ aucune page ne dépend du réseau pour s'afficher, et chaque activité en ligne le dit | P1 |
| `controle_impression.mjs` | ✅ 0 | ✅ aucune page n'imprime un texte que le papier ne rendra pas | P2 |
| `controle_verrous.mjs` | ✘ 1 |      à l'initialisation ne doit pas enregistrer ce qu'elle affiche. | P2 |
| `controle_contraste_liens.mjs` | ✘ 1 | ⛔ Un lien qu'on ne peut pas lire n'est pas un lien. Règle d'or n°303. | P2 |
| `controle_code_colore.mjs` | ✘ 1 | ✘ 1 listing(s) en une seule couleur, sur 194 dans 18 page(s) (règle d'or n°13) | P2 |
| `controle_indices_qcm.mjs` | ✅ 0 | ✅ aucune banque ne livre sa bonne réponse par un mot absolu ou par l'écho de l'énoncé (76 banque(s), 2301 questions). | P2 |
| `controle_axe.mjs` | ✅ 0 | ✅ aucune page ne porte plus de défauts graves que la référence (417 page(s) ; 0 nœud(s) connus restent à corriger). | P2 |

## 4. Dérive des générateurs

| Générateur | Sortie | Dernière ligne |
|---|---|---|
| `build.py` | ✅ 0 | cahiers : 3 page(s) |
| `build_atelier.py` | ✅ 0 | écrit : atelier_3e_C7.1_planification_taches.html (229260 o) |
| `build_tp.py tp_5e_de_onshape.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_5e_de_onshape.html |
| `build_tp.py tp_5e_de_calottes.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_5e_de_calottes.html |
| `build_tp.py tp_4e_socle_assemblage.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_4e_socle_assemblage.html |
| `build_tp.py tp_3e_boitier_etanche.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_3e_boitier_etanche.html |
| `generer_les_quatre_pages.py` | ✅ 0 | écrit : sequence_3e_C9.2-C8.3_station_4_recette.html 381 Ko |
| `_outils/generer_lexique.py --tous theme-1-objets-systemes-usages-interactions theme-2-structure-fonctionnement-comportement theme-3-creation-conception-realisation-innovations` | ✅ 0 | 5e_C9.1                                                     30 notions → lexique_5e_C9.1.html |

Fichiers qu'une régénération changerait (119) — une retouche faite à la main sur ces pages sera écrasée :

- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/3e/3e_C1.1/lexique_3e_C1.1.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/3e/3e_C1.3/atelier_carte_mentale.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/3e/3e_C1.5/lexique_3e_C1.5.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/4e/4e_C1.1/lexique_4e_C1.1.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/4e/4e_C1.2/atelier_carte_mentale.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/4e/4e_C1.3/atelier_bete_a_cornes.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/4e/4e_C1.4/lexique_4e_C1.4.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.1/lexique_5e_C1.1.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.2/atelier_diagramme_fast.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.2/lexique_5e_C1.2.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.3/lexique_5e_C1.3.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.4/atelier_carte_mentale.html`
- `theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.5/lexique_5e_C1.5.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/3e/3e_C2.1/atelier_diagramme_cas_utilisation.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/3e/3e_C2.1/lexique_3e_C2.1.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.1/atelier_croquis.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.1/atelier_diagramme_cas_utilisation.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.1/lexique_4e_C2.1.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.2/atelier_diagramme_des_exigences.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.2/atelier_diagramme_pieuvre.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/5e/5e_C2.1/atelier_diagramme_cas_utilisation.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/5e/5e_C2.1/atelier_diagramme_pieuvre.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/5e/5e_C2.1/lexique_5e_C2.1.html`
- `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/5e/5e_C2.2/atelier_diagramme_pieuvre.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/3e/3e_C3.1/atelier_bete_a_cornes.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/3e/3e_C3.1/lexique_3e_C3.1.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/3e/3e_C3.3/atelier_diagramme_des_exigences.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/4e/4e_C3.1/atelier_bete_a_cornes.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/4e/4e_C3.1/lexique_4e_C3.1.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/5e/5e_C3.1/lexique_5e_C3.1.html`
- `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/5e/5e_C3.3/atelier_bete_a_cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/besoin-bete-a-cornes/Synthèses/synthese_eleve_besoin-bete-a-cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/besoin-bete-a-cornes/Synthèses/synthese_professeur_besoin-bete-a-cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/besoin-bete-a-cornes/atelier_3e_besoin-bete-a-cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/besoin-bete-a-cornes/atelier_4e_besoin-bete-a-cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/besoin-bete-a-cornes/atelier_5e_besoin-bete-a-cornes.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_3e_representations.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_4e_representations.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cahiers/cahier_5e_representations.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/carte-mentale/Synthèses/synthese_eleve_carte-mentale.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/carte-mentale/Synthèses/synthese_professeur_carte-mentale.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/carte-mentale/atelier_3e_carte-mentale.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/carte-mentale/atelier_4e_carte-mentale.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/carte-mentale/atelier_5e_carte-mentale.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cas-utilisation-sysml/Synthèses/synthese_eleve_cas-utilisation-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cas-utilisation-sysml/Synthèses/synthese_professeur_cas-utilisation-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cas-utilisation-sysml/atelier_3e_cas-utilisation-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cas-utilisation-sysml/atelier_4e_cas-utilisation-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/cas-utilisation-sysml/atelier_5e_cas-utilisation-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/croquis/Synthèses/synthese_eleve_croquis.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/croquis/Synthèses/synthese_professeur_croquis.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/croquis/atelier_3e_croquis.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/croquis/atelier_4e_croquis.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/Synthèses/synthese_eleve_exigences-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/Synthèses/synthese_professeur_exigences-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_3e_exigences-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/exigences-sysml/atelier_4e_exigences-sysml.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/Synthèses/synthese_eleve_fast.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/Synthèses/synthese_professeur_fast.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/atelier_3e_fast.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/atelier_4e_fast.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/fast/atelier_5e_fast.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/interacteurs-pieuvre/Synthèses/synthese_eleve_interacteurs-pieuvre.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/interacteurs-pieuvre/Synthèses/synthese_professeur_interacteurs-pieuvre.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/interacteurs-pieuvre/atelier_4e_interacteurs-pieuvre.html`
- `theme-1-objets-systemes-usages-interactions/ateliers-representations/interacteurs-pieuvre/atelier_5e_interacteurs-pieuvre.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.1/lexique_3e_C4.1.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/lexique_3e_C4.3.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.7/lexique_3e_C4.7.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.8/lexique_3e_C4.8.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1/lexique_4e_C4.1.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1_book-train/lexique_4e_C4.1_book-train.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.4/atelier_diagramme_fast.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.7/lexique_4e_C4.7.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/atelier_diagramme_fast.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/lexique_5e_C4.1.html`
- `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.7/lexique_5e_C4.7.html`
- `theme-2-structure-fonctionnement-comportement/C5-identifier-un-dysfonctionnement-dun-objet/3e/3e_C5.1/lexique_3e_C5.1.html`
- `theme-2-structure-fonctionnement-comportement/C5-identifier-un-dysfonctionnement-dun-objet/4e/4e_C5.1/lexique_4e_C5.1.html`
- `theme-2-structure-fonctionnement-comportement/C5-identifier-un-dysfonctionnement-dun-objet/5e/5e_C5.1/lexique_5e_C5.1.html`
- `theme-2-structure-fonctionnement-comportement/C6-comprendre-et-modifier-un-programme-associe/3e/3e_C6.1/lexique_3e_C6.1.html`
- `theme-2-structure-fonctionnement-comportement/C6-comprendre-et-modifier-un-programme-associe/3e/3e_C6.2/lexique_3e_C6.2.html`
- `theme-2-structure-fonctionnement-comportement/C6-comprendre-et-modifier-un-programme-associe/4e/4e_C6.1/lexique_4e_C6.1.html`
- `theme-2-structure-fonctionnement-comportement/C6-comprendre-et-modifier-un-programme-associe/4e/4e_C6.2/lexique_4e_C6.2.html`
- `theme-2-structure-fonctionnement-comportement/C6-comprendre-et-modifier-un-programme-associe/5e/5e_C6.1/lexique_5e_C6.1.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.1/lexique_3e_C7.1.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.2/atelier_croquis.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.2/atelier_diagramme_fast.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.3/lexique_3e_C7.3.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.4/lexique_3e_C7.4.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.5/lexique_3e_C7.5.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.7/lexique_3e_C7.7.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.8/lexique_3e_C7.8.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.1/lexique_4e_C7.1.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.2/atelier_croquis.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.2/atelier_diagramme_fast.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.3/lexique_4e_C7.3.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.4/lexique_4e_C7.4.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.5/lexique_4e_C7.5.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.7/lexique_4e_C7.7.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.8/lexique_4e_C7.8.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.1/lexique_5e_C7.1.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.3/lexique_5e_C7.3.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.4/lexique_5e_C7.4.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.5/lexique_5e_C7.5.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-planification/atelier_3e_C7.1_planification_taches.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-planification/atelier_4e_C7.1_planification_taches.html`
- `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-planification/atelier_5e_C7.1_planification_taches.html`
- `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/3e/3e_C8.2/lexique_3e_C8.2.html`
- `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/4e/4e_C8.1/lexique_4e_C8.1.html`
- `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/4e/4e_C8.3/atelier_diagramme_des_exigences.html`
- `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/5e/5e_C8.2/lexique_5e_C8.2.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.1/lexique_3e_C9.1.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/lexique_3e_C9.2.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_2_programmer.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_3_interaction.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_4_recette.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1/lexique_4e_C9.1.html`
- `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/5e/5e_C9.1/lexique_5e_C9.1.html`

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

**Exécuté** (sorties lues) : `rapport_audit.py --complet --generateurs` une fois, en entier (20 min : matrice, `verif_regles_audit.py`, les 38 contrôles de sa liste (37 `.py` et `controle_schemas.mjs`), `registre_regles.py`, ses 10 `.mjs` sous Chromium 158 dont `controle_axe.mjs` avec `axe-core` 4.10.2 installé dans le bac à sable, et les huit générateurs relancés dans une copie hors git) ; relancés à part pour le crible : `verif_regles_audit.py`, `bilan_revision.py`, `controle_tactile.py`, `controle_hierarchie.py`, `controle_impression_papier.py`, `controle_unites.py`, `controle_sauvegarde_locale.py`, `controle_mode_mission.py`, `controle_jetons_couleurs.py`, `controle_contraste_liens.mjs`, `controle_code_colore.mjs`, `controle_verrous.mjs` (sur une page, puis sa sortie complète), `controle_schemas.mjs` (deux fois, sortie identique) ; la dérive rejouée dans une copie (`generer_lexique.py`, `build.py`, `generer_les_quatre_pages.py`), puis `hors_ligne/poser.py` sur les pages régénérées ; les mesures des règles en essai : `controle_reprise_espacee.py --muet`, `mesurer_entrelacement.py --muet`, `controle_zoom_espacement.mjs --muet` puis sans `--muet` (398 pages), `banc_densite_lecture.py` puis `audit_densite_lecture.py --muet` et `--json` sur 4e_C9.1, `controle_voix_consignes.py` et `--detail` ; `git log -S` sur chaque ✘ ; les deux mesures installées par la veille sur tout le dépôt.

**Non exécuté** : les bancs des lots (`banc_*.py`, `tests_*.py`) ; un navigateur réel avec un lecteur d'écran ; `controle_zoom_espacement.mjs --strict` ; aucun script des seize dépôts de la veille ; aucune régénération dans le dépôt lui-même ; la mesure en classe des règles en essai. Le rapport du 03/12 n'a pas été rejoué : ses chiffres sont repris de son texte ; celui du 09/12 (jamais livré) n'est pas repris.

## Veille du 2026-12-10 — skills et plugins (lecture seule ; trois idées installées, réécrites de zéro)

*Méthode : sept requêtes WebSearch (ressources HTML accessibles et élèves dyslexiques ; enseignement explicite, évaluation formative, différenciation ; schémas SVG, animations, QCM ; Arduino, Vittascience, Filius, Packet Tracer, Onshape ; langage clair, FALC, lecture facile ; métacognition, récupération espacée, exemples résolus, vocabulaire ; impression et fiches papier). Seize dépôts repérés hors de `SKILLS_AUDIT.md`, tous clonés en lecture seule (`git clone --depth 1`) dans le bac à sable de la session, chacun épinglé sur son commit. Lus : la licence, la liste des fichiers, les crochets, les `.mcp.json`, les appels réseau, et les SKILL.md cités — en entier pour `learn`, `simplify`, `plain-language` (et ses `rules.json` et `hooks.json`), `accessible-semantic-html`, `dyslexia`, `claude-onshape-skill`, deux skills de `claude-bildungs-skills` ; par leurs titres pour les autres. **Aucun script exécuté, rien installé tel quel.** Les verdicts sont au registre `SKILLS_AUDIT.md` (ligne « Veille du 10/12/2026 ») ; les installations sont dans la PR #1194, fusionnée (garde `perimetre` verte, bancs verts, `main` fusionné, règle du 10/12 « toute PR prête se fusionne »).*

| Nom | Dépôt | Licence | Ce qu'il fait | Ce qui gêne | Verdict |
|---|---|---|---|---|---|
| **définition non circulaire** (reste du 03/12) | idée d'ISO/IEC 11179-4 vue chez `dmccreary/claude-skills` (`glossary-generator`) | CC BY-NC-SA (idée seulement) | une définition précise, concise, **non circulaire** | — | **Installé, réécrit de zéro** : `_outils/controle_definition_circulaire.py` lit la première phrase de chaque définition des `vocabulaire_<lot>.json` (D1 le mot dans sa définition, D2 ⚠ même racine, D3 ⚠ renvoi mutuel, D4 ⚠ par la négative) ; 16 vocabulaires, 415 définitions, **15 D1** ; banc 15 cas verts |
| **accessible-semantic-html** | `MotassemJa/accessible-semantic-html`, `f40c350` | **aucune** | HTML sémantique d'abord, ARIA en dernier, **focus visible jamais supprimé sans remplaçant**, `prefers-reduced-motion`, `:user-invalid` | sans licence : rien ne se reprend tel quel ; pour le développeur | **Installé, réécrit de zéro (l'idée du focus)** : `_outils/controle_focus_visible.py` — un `outline:none` sans `box-shadow`/`border`/… ni `:focus-visible` du même sélecteur (F1), en ligne (F2), `onfocus=blur()` (F3) ; 420 pages, **0** ; banc 18 cas verts. `:user-invalid` sans objet (0 `:invalid` sur le site) |
| **messages d'erreur de l'IDE** (reste du 03/12) | `wedsamuel1230/arduino-skills` (`error-message-explainer`) | MIT | explique les messages de compilation les plus fréquents, pour l'ingénieur | — | **Installé, réécrit de zéro** : section « Dépannage » du skill `arduino-grove-college`, dix lignes « texte exact → ce que ça veut dire → le geste » (IDE Arduino 2, `avrdude`, Vittascience), à poser dans les aides repliées (n°339) de l'activité qui téléverse |
| **claude-onshape-skill** | `Sergej-Popov/claude-onshape-skill`, `13dd1e3` | MIT | notes pour piloter Onshape avec Claude in Chrome : raccourcis, recettes de clics (esquisse, cote, congé), dialogues de fonctions, assemblages, **API REST en lecture depuis la page** (`fetch('/api/v6/…')` avec la session) | un **script injecté** qui force `document.hidden = false` et `hasFocus() = true` dans la session Onshape de Pascal ; dépend de Claude in Chrome | **À proposer à Pascal** : utile pour les captures de l'atelier CAO prises sur poste (03-04/12 : deux gestes n'existaient pas), mais rien ne tourne sans lui, dans son navigateur |
| **plain-language-skill** | `auxesis/plain-language-skill`, `b001fa6` | Apache 2.0 | ISO 24495-1/-3 et GOV.UK ; `check.py` (972 lignes) et `rules.json` : phrases creuses, verbe nominalisé, acteur caché, 25 mots par phrase, 5 phrases par paragraphe, titre ≤ 10 mots, **texte de lien qui dit où il mène** | **sept crochets** (`SessionStart`, `SubagentStart`, `UserPromptSubmit`, `Stop`, `MessageDisplay`, `PreToolUse Read`, `PostToolUse Write`) qui tournent à chaque geste ; règles en anglais | **Refusé comme plugin.** Ses règles sont `texte-clair-et-aere` et `audit_aeration.py --phrases` ; « le lien dit où il mène » mesuré une fois sur 420 pages : **0 lien nu** (« ici », URL seule, flèche seule) — pas d'outil à faire |
| **simplify** | `kallitaxi/simplify-skill`, `8bec74d` | MIT | pas-à-pas pour non-programmeur : étapes numérotées **dans un tableau avec une colonne « Où »** (quelle fenêtre, quel dossier), jamais de commande dans une cellule, glossaire en ligne | pour l'adulte en terminal ; `INSTALL.md` copie dans `~/.claude/` | **Refusé.** L'idée « où » est déjà la pratique des TP Onshape et de 4e_C9.1 (« dans la fenêtre « Ouvrir » de Windows… ») : rien à mesurer |
| **learn** | `zaki2993/claude-learn-skill`, `5fc4611` | MIT | bibliothèque HTML personnelle pour un apprenant TDAH : leçons visuelles, exercices auto-corrigés, pages « comeback » (« revenir doit ressembler à dépoussiérer, pas à recommencer »), KaTeX embarqué, migrations de gabarit | pour l'adulte seul, en anglais ; le skill met à jour les fichiers partagés de la bibliothèque | **Refusé.** Son « comeback » est la reprise espacée (n°369) |
| **onshape-skill** | `rt3norio/onshape-skill`, `6de29ac` | MIT | helpers JS injectés (`__om`, `__oa`) qui **écrivent** des esquisses, extrusions, assemblages par l'API ; FeatureScript ; STL → 3MF | écrit dans les documents Onshape par script | **Refusé** : l'élève modélise à la main, c'est le but du TP |
| **SeeCode** | `Aryanutkarsh/SeeCode`, `99252b4` | MIT | 45 types de diagrammes animés et explorables depuis un JSON, HTML autonome | 497 fichiers, 106 scripts, npm ; une bibliothèque à embarquer | **Refusé** : les schémas du dépôt sont dessinés (n°310, n°376) et les animations par scènes existent |
| **diagrammer** | `Anish-Reddy-K/diagrammer`, `4e6cd30` | MIT | SVG « blueprint » depuis un JSON, CLI Python et serveur MCP | serveur MCP ; style d'architecture logicielle | **Refusé** |
| **web-animation-skills** | `iart-ai/web-animation-skills`, `4aeef54` | MIT | 9 skills : GSAP, SVG, Lottie, 60 fps, **reduced-motion par paliers** | GSAP, Lenis, Framer Motion par npm | **Refusé** : GSAP est déjà en copie locale ; « réduire par paliers » est `controle_mouvement.py` M1 |
| **digital-accessibility-skill** | `Gabriel-Dalton/digital-accessibility-skill`, `8e40300` | MIT | audit WCAG 2.2 et lois (ADA, EAA, EN 301 549), VPAT | conformité légale d'un produit | **Refusé** : hors sujet (le dépôt a `axe`, la n°370, les contrastes) |
| **dyslexia** | `nembal/dyslexia-skill`, `2f7e792` | MIT | simule l'écriture dyslexique (sévérité 1-10) pour l'empathie, ou la corrige | outil d'empathie pour l'adulte | **Refusé** : rien pour la page élève |
| **easy-read** | `HeiGeAi/easy-read`, `4bba374` | MIT | vulgarise un article (chinois/anglais), glossaire HTML | lecteur adulte d'articles | **Refusé** : le glossaire est `generer_lexique.py` |
| **claude-bildungs-skills** | `luuspoo-create/claude-bildungs-skills`, `ae38fac` | CC BY-SA 4.0 | 87 skills en allemand (Lehrplan 21) : enseignement direct, questionnement, sciences de l'apprentissage, **amorces de phrase graduées** (`fachsprache-satzrahmen`) | un **port de `GarethManning/education-agent-skills`** (même structure, mêmes sources) | **Déjà jugé** (11/11, 22/11) ; les amorces graduées sont déjà la version étayée de `tache-finale-redigee` (n°31) |
| `baphomet480/claude-skills` (`print-css`), `Walid5w/learning-how-to-learn-for-AI`, `alexknowshtml/claude-skills` (`teach`) | — | **aucune** | print CSS, apprendre à apprendre, boucle socratique | sans licence ; `baphomet480` : 29 skills, deux crochets, un `.mcp.json` | **Refusés** ; `papier.css` a déjà `@page`, `break-after`, `break-inside` — reste `orphans`/`widows` (vague à part) |

**Déjà jugés, pas rejugés** (vus dans les résultats) : `JoyTim-777/claude-education-skills` (fork de GarethManning), `kal-eficia/ai-teaching-skills` (09/12), `dmccreary/ibook-skills` (03/12), `DrCatHicks/learning-opportunities` et `lyndonkl/claude` (22/11), `omkamal/animated-diagrams-skill` (09/12). Rien de nouveau qui touche Filius, Packet Tracer ou Python au collège.

## 6. Décisions pour Pascal

*Les chantiers, dans l'ordre proposé ; chacun est une PR courte. Rien n'a été corrigé par ce rapport ; la PR de veille (#1194) est fusionnée selon la règle du 10/12 (« toute PR prête se fusionne ») ; cette PR d'audit (#1195) est laissée à Pascal, comme le prompt de la tâche le demande.*

- [ ] **Chantier 1 — la liste des contrôles rejoués par toute vague et toute page neuve** (reporté du 03/12, et la cause de 9 rouges sur 11) : dans `controle-qualite-lot` et dans les skills qui posent une vague (`question-qui-se-lit-seule`, `moins-lire-voir-entendre`, `cadrage-cles-de-voute`), nommer `verif_regles_audit.py`, `controle_mode_mission.py`, `hors_ligne/poser.py --verifier`, `controle_tactile.py`, `controle_contraste_liens.mjs`, `controle_code_colore.mjs`, `controle_hierarchie.py`, `controle_unites.py` — une PR transversale ?
- [ ] **Chantier 2 — trois lignes d'outil pour deux règles neuves** : `derive_generateurs()` repose le bloc n°384 après les générateurs (116 « dérives » tombent) ; `__horsLigne384` dans `PAS_DES_OBSERVATIONS` de `controle_verrous.mjs` (121 « verrous » tombent) ; `anim-figee` connue de `controle_sauvegarde_locale.py` (2 TP) — une PR d'outils ?
- [ ] **Chantier 3 — n°300 contre n°385** : les `<select>` dans les cases des algorigrammes à compléter (3e_C7.1, 5e_C7.1) — convertir en boutons radio sous le schéma, ou exempter le `<select>` d'une figure à compléter dans `verif_regles_audit.py` et amender la n°300 ? **Décision de Pascal.**
- [ ] **Chantier 4 — les deux pages neuves du 08/12 livrées hors des gabarits** : `3e_C6.2/atelier_toulouse_algorigrammes.html` (tactile P1, mode mission, note « poste partagé », svg n°2) et `5e_C4.1/atelier_coupes_composants.html` (mode mission, 4 jetons hors palette) — deux PR thème 2 ?
- [ ] **Chantier 5 — ce que le 03/12 avait déjà listé et qui attend** : n°54 (cinq cartes, ou plus de nombre d'illustrées) ; les trois rouges d'une ligne (légende 3D de 5e_C1.1, liens de 4e_C6.2 et 4e_C8.1 — et maintenant 5e_C7.1, listing de 4e_C6.1) et **la règle `a{color}` sur fond sombre dans les gabarits communs** ; n°370 (deux composants communs neufs : `div.cel`, `div.cac-defile`) ; les matrices de 4e_C8.1 et 5e_C9.1 ?
- [ ] **Chantier 6 — les petits neufs** : les pages 2 à 4 de la station de 3e_C9.2 à régénérer ; « 12 volts » dans trois volets 3D ; trois blocs « fiche papier » à reposer (3e_C1.5, 4e_C1.4, 5e_C1.3) ; trois SVG à desserrer (Book Train, sonnette, Toulouse) ; trois H1 et deux H2 (noscript des essais prédits, consigne ①②③ du DNB, deux corrections en bloc) — six PR de thème courtes ?
- [ ] **Règles en essai** : la reprise espacée est **posée sur les 136 séances** — la mesure en classe (combien retrouvent sans relire ; le champ « flou » rempli) décide maintenant de l'entrée au registre (n°147) ; la n°378 avance (4 séquences sur 60) sans encore déplacer la médiane (914 mots) ; la voix des consignes attend les prises sur le PC (1 séquence sur 60). Quand ?
- [ ] **Veille du 10/12** (ci-dessus) : trois idées installées et fusionnées (#1194) ; **un « oui » attendu** pour `Sergej-Popov/claude-onshape-skill` (MIT, code tiers dans le navigateur, pour les captures Onshape) ; `orphans`/`widows` dans `papier.css` reste une vague à part. Et les 15 D1 de la définition circulaire : relire les lexiques de 3e_C1.1, 4e_C1.1, 3e_C9.1, 5e_C9.1 ?
- [ ] **La tâche du dimanche** : trois dimanches de suite (29/11, 06/12), elle n'a pas abouti le dimanche — rejouée le jeudi 03/12, le mercredi 09/12 (sans rapport), le jeudi 10/12. Le rapport du 09/12 n'a jamais été poussé : la session s'est close entre la fusion de sa veille et la PR d'audit. Vérifier le déclenchement du 13/12, et garder la règle « un rapport porte la date de sa mesure » ?
