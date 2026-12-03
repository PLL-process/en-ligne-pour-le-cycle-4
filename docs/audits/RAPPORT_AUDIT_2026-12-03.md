# Rapport d'audit des trois thèmes — 2026-12-03

*Écrit par `_outils/rapport_audit.py` (complet). Il mesure et classe ; il ne corrige rien. Les décisions sont à la fin.*

## Résumé

| | Compte | Priorité |
|---|---|---|
| Contrôles bloquants rouges | 0 (aucun) | P1 |
| Codes À VÉRIFIER / ABSENT | 0 | P1 |
| Codes COUVERT sans preuve au QCM (0 question marquée, QCM marqué par code) | 0 sur 59 | P1 |
| Codes COUVERT dont la preuve n'est pas mesurable (QCM non marqué par code, ou absent de la racine) | 8 sur 59 | décision |
| ✘ de règles d'or (à cribler) | 5 sur 5 pages | P2 |
| Codes EXISTANT À AMÉLIORER | 0 | P2 |
| Fichiers qu'une régénération changerait | 0 | P2 |
| Anomalies notées dans la matrice | 110 codes | P3 |

## Depuis la semaine dernière

*Rapport précédent : `RAPPORT_AUDIT_2026-11-22.md` (main du 22/11 à 4 h 53 UTC, après #860). Celui-ci : la tâche du dimanche 29/11 (17 h 35, Martinique) n'a pas abouti — la session s'est ouverte, a cloné, et s'est arrêtée sans rien mesurer ; reprise le **jeudi 03/12/2026** à 11 h 48 (Martinique), `--complet --generateurs` sur `main` après #1015 (`945b473`, 28/11 à 22 h 03 UTC). Rien n'avait été fusionné sur `main` entre le 29/11 et le 03/12 à 11 h 48 : ce rapport mesure donc l'état que le dimanche aurait mesuré. **Pendant la mesure** (de 11 h 59 à 12 h 44, Martinique), 17 PR ont été fusionnées (#1019 → #1036, dont **12 « Reprise espacée » sur des séquences de 3e** : Pascal a dit le matin « Fais-le dès maintenant », la généralisation du pilote de Pékin est en cours par vagues ; deux PR restent ouvertes, #1037-#1038) : toutes les lignes du résumé valent pour `main` à #1015 ; seule la mesure de la n°369, rejouée après la fusion de `main` dans cette branche, est donnée aux deux dates. Chromium 158 ; `axe-core` 4.10.2 installé dans le bac à sable de la session (outil de contrôle, non versionné) : `controle_axe.mjs` a tourné. Durée : 53 minutes.*

| Ligne du résumé | 22/11 | 03/12 | Lecture |
|---|---|---|---|
| Contrôles bloquants rouges | 1 (`controle_medias.py`) | **0** | le manifeste de 3e_C6.2 réglé (#872) |
| Codes À VÉRIFIER / ABSENT | 4 | **0** | chantier 6 du 22/11 (#882, #887) : 5e_C7.1 et 3e_C7.1 complets (matrice écrite), 3e_C7.2 couvert, 4e_C8.1 d'abord « à améliorer » puis complet (#896 : l'élève paramètre une simulation de tenue mécanique) |
| Codes COUVERT sans preuve au QCM | 6 sur 58 | **0 sur 59** | artefact de `preuves_couverts()` levé (#872) ; 59 codes couverts, 3e_C7.2 compté désormais |
| Codes COUVERT dont la preuve n'est pas mesurable | 12 sur 58 | **8 sur 59** | la preuve se lit aussi dans la matrice du lot (#882) ; restent 4 codes de l'atelier CAO (pas de QCM à la racine : c'est un TP), 4e_C8.2-C8.3 et 5e_C9.2-C9.3 (QCM marqués par famille, pas par code — décision du 22/11 : pas de réétiquetage) |
| ✘ de règles d'or | 3 sur 3 pages (n°23) | **5 sur 5 pages** (n°54 : 4, n°23 : 1) | les trois n°23 du 22/11 réglées (#874-876) ; **cinq ✘ neufs, tous datés des 27 et 28/11**, deux familles : la carte « Prêt·e à t'entraîner » annonce un nombre d'illustrées que la vague des « questions sur document » a dépassé (4 pages) ; un billet de sortie de 5 min posé sans recompter la séance (4e_C9.1, +5) — voir le crible |
| Séquences propres sur 56 (`bilan_revision.py`) | 52 | **51** | les cinq pages ci-dessus (0 écart d'aération partout) |
| Codes EXISTANT À AMÉLIORER | 3 | **0** | 5e_C1.3 relu complet ; 4e_C1.4 et 3e_C1.5 ont reçu leur fiche et leur matrice |
| Fichiers qu'une régénération changerait | 36 | **0** | chantier 4 du 22/11 (#877) : les retouches reportées dans leurs sources, régénération jusqu'à zéro — les huit générateurs relancés dans une copie, **aucun fichier ne diffère** |
| Contrôles rouges non bloquants | 4 (`competences`, `regle4`, `flux_animes`, `schemas` intermittent) | **3** (`hierarchie`, `contraste_liens`, `code_colore`) | les quatre du 22/11 verts (`schemas` compris : 682 schémas lus, deux fois vert) ; les trois d'aujourd'hui sont **neufs et datés du 26 au 28/11** : une légende ①②③④ sur une ligne (5e_C1.1), deux liens nus en bleu navigateur sur fond sombre (4e_C6.2, 4e_C8.1), un pseudo-code sans couleurs dans un billet de sortie (4e_C6.1) — voir le crible |
| `controle_axe.mjs` | vert, 109 nœuds connus restant | **vert, 0 nœud connu restant** | 410 pages ; la dette d'axe du 11/11 est à zéro (vagues « structure des pages » et « texte hors repère » des 25-26/11) |
| Anomalies notées dans la matrice | 107 codes | 110 codes | les trois codes sortis de « à vérifier » portent maintenant une note (5e_C7.1, 3e_C7.1, 4e_C8.1) ; famille QCM 15 → 22 |
| Registre | 356 numéros, prochain n°369 | **363 numéros, prochain n°376** | n°369-372 (veille du 22/11, en essai), n°373-374 (banc-essai-programme, en essai), n°375 (une question se lit avec son contexte, dans la même fenêtre) |

**Règles en essai, mesurées aujourd'hui** (elles ne refusent rien ; départ = mesure du 22/11 au soir de leur installation, sauf mention) :

| Règle | Départ (22/11) | 28/11 (journal) | 03/12 | Lecture |
|---|---|---|---|---|
| n°369 · n°372 — « Ce qui compte revient » (`controle_reprise_espacee.py`) | 0 séance conforme sur 113 ; 57 bilans sur 60 sans « ce qui reste flou » | 119 séances sur 124 sans reprise ; 55 bilans | **117 sur 124 sans reprise conforme ; 54 bilans sans « flou »** à #1015 ; **81 sur 124 et 41 bilans** après #1036 (rejoué sur `main` fusionné, 12 h 50) | à #1015, un seul pilote (3e_C2.1, Pékin, #1013) ; le matin du 03/12, Pascal : « Fais-le dès maintenant » — douze séquences de 3e reçoivent leur reprise dans la journée (#1019-#1034), 36 séances passent conformes en une heure ; la mesure du dimanche 06/12 dira où en est la vague |
| n°371 — le QCM entrelace (`mesurer_entrelacement.py`) | 69 banques sur 70 par blocs ; 0 mode mélangé | — | **70 banques sur 70 avec un « 🔀 Entraînement mélangé »** ; 69 sur 70 toujours par blocs (médiane 2 changements) | le mode mélangé est posé partout (#904, 22/11) ; le parcours complet garde ses blocs **par décision** : la mesure « par blocs » ne bougera plus, elle dit seulement que le choix tient |
| n°370 — lisible à 200 % et lettres espacées (`controle_zoom_espacement.mjs`) | 9 pages défilent de côté ; 4 coupent du texte ; 289 cibles < 24 px | — | **0 défilent de côté** (396 pages) ; **4 coupent du texte** (pas les mêmes : 3e_C6.1 réglé, `tp_5e_de_onshape.html` nouveau — un `span` ; restent le dessin de la chaîne à compléter de 4e_C4.1 et 4e_C7.5, et le TP mBot2 : un `thead` et cinq `label.sr-seul`) ; 290 pages avec une cible < 24 px | le défilement de côté est tombé avec la vague « lisibilité au téléphone » du 28/11 (412 pages) ; les quatre textes coupés sont trois composants communs (`cac-dessin`, le tableau du TP, un libellé caché aux voyants qui ne devrait pas compter) — **une PR d'outil et de composant, pas quatre PR de page** |

**PR fusionnées dans l'intervalle** (#861 → #1015, **155 PR** en six jours ; règles d'or **n°369 → n°375**). Les grandes lignes : les six chantiers de l'audit du 22/11 (#872-#889) et la veille du 22/11 installée en essai (n°369-372, #868) ; la n°333 mesurée et le banc-eleve (25/11, n°373-374 en essai) ; les vagues transversales de la « vérification totale » (25-26/11 : chaque question comprise, chaque activité corrigée, le mode mission sur tous les documents puis sur toutes les pages, une action par ligne, structure des pages — `<main>`, titres sans saut, texte hors repère à zéro et **refusé** désormais) ; sigles expliqués jusqu'à la barre de navigation ; la n°304 sur toute la page (34 pages) ; Blender dans le dépôt (skill, trois appareils de Chengdu, trois freins de Sainte-Luce) puis Remotion, Motion Canvas et three.js (28/11) ; **dix skills externes de design** remis à Pascal pour son compte (26/11) et joués sur les 413 pages ; les chantiers D1 et P1 des trois thèmes lot par lot (25-28/11 : **47 PR « questions sur document » ou « billet de sortie »**, un lot par PR) ; le TP mBot2 refondu en trois séances ; la lisibilité au téléphone et au clavier (412 pages, 28/11, `3dab9eb`) ; la n°375 et l'épinglé du contexte dans 44 séquences (28/11) ; le pilote de la reprise espacée (3e_C2.1).

**Ce que ça veut dire.** La semaine a **fermé tout ce que le 22/11 avait ouvert** : plus un rouge bloquant, plus un code à vérifier ni à améliorer, dérive à zéro, dette d'axe à zéro — six lignes du résumé passent à 0. Ce qui remonte (5 ✘, trois rouges, 51 propres au lieu de 52) vient **en entier des 27 et 28/11**, et d'une seule cause : les vagues « lot par lot » (questions sur document, billets de sortie) et les ajouts à la main (une légende 3D, un lien vers un autre QCM, un pseudo-code) ont été livrés avec leurs bancs verts, mais **sans rejouer les contrôles transversaux** que la même semaine avait rendus exigeants — et deux entrées du journal (27/11 4e_C9.1, 28/11 4e_C6.1) écrivent « règles d'or vertes » là où `verif_regles_audit.py` et `controle_code_colore.mjs` disent ✘ aujourd'hui (n°299). La règle de méthode du 22/11 (« tout bloc ajouté dit ce qu'il coûte ») a été suivie partout sauf une fois : 4e_C9.1 compte sa séance 3 à 55 minutes d'activités et oublie les 10 de service que la n°23 ajoute. Rien n'empêche un élève de travailler : un nombre faux sur une carte, un lien pâle, un listing gris.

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
| n°54 | 4 | 4 | T2:2 T3:2 | nombre annoncé ailleurs 4 illustrées annoncées, 7 dans le QCM | à lire page par page |
| n°23 | 1 | 1 | T3:1 | 160 min annoncés (+10 de service) pour 165 disponibles — dépassement de 5 min | à lire page par page |

### Par page

| Page | Thème | Règles en ✘ |
|---|---|---|
| 4e_C4.1_book-train/sequence_4e_C4.1-C4.2-C4.4_book-train.html | 2 | n°54 |
| 3e_C6.2/sequence_3e_C6.2_auto_test_station.html | 2 | n°54 |
| 3e_C9.1/sequence_3e_C9.1_variables_types_systemes.html | 3 | n°54 |
| 4e_C9.1/sequence_4e_C9_jardin-programme.html | 3 | n°23 |
| 5e_C9.1/sequence_5e_C9.1-C9.3_boite_etiquetee.html | 3 | n°54 |

### Crible du 03/12/2026 (vrai défaut / contrôle périmé) (Fable, après la sortie complète de `verif_regles_audit.py`, `bilan_revision.py`, et les trois contrôles rouges relancés à part ; chaque ✘ lu sur sa page et dans son historique `git log -S`)

*Ce qui tenait au 22/11 est tout réglé ; barré, avec sa PR. Les ✘ d'aujourd'hui sont tous neufs.*

| Règle | Verdict | Ce qu'il faut faire | Taille |
|---|---|---|---|
| **n°54** (4 pages : 4e_C4.1 Book Train, 3e_C6.2, 3e_C9.1, 5e_C9.1) | **Vrai défaut, une seule famille, une seule cause.** La carte « 🧠 Prêt·e à t'entraîner ? » de la séquence annonce « 30 questions dont **N illustrées** » ; la vague « questions sur document » des 27-28/11 (#985-#986 Book Train 4 → 7 ; #1001 3e_C6.2 3 → 7 ; #978 3e_C9.1 3 → 6 ; #979 5e_C9.1 3 → 8) a ajouté des images au QCM (`img:{`) sans retoucher la carte. Le contrôle est juste ; les quatre entrées du journal correspondantes déclarent « règles d'or : vertes » — elles ne l'étaient plus à la fusion (n°299). **Pourquoi seulement quatre** : les autres lots de la vague n'annoncent pas de nombre d'illustrées sur leur carte (« aucun nombre annoncé » = sans objet). | Quatre nombres à corriger, une PR par thème (thème 2 : 2 pages ; thème 3 : 2 pages). Et **la cause** : `document_qcm.py` (skill `question-qui-se-lit-seule`), qui ajoute les documents au QCM, doit **recompter la carte de la séquence** ou, plus simple, la carte ne porte plus de nombre d'illustrées (le QCM le dit lui-même) — à Pascal. | 4 pages + 1 ligne d'outil ou de skill |
| **n°23** (4e_C9.1, +5 min) | **Vrai défaut, nouveau, même cause que le 22/11.** Le billet de sortie posé le 27/11 (#980, 5 min, séance 3) : l'entrée du journal écrit « la séance 3 passe de 50 à 55 minutes d'activités » et « règles d'or : vertes » ; la n°23 ajoute 10 minutes de service — 160 + 10 pour 165. La page avait déjà reçu +17 le 22/11 (#875, ramenée à 155) : c'est la deuxième fois en une semaine sur la même séquence. | Reprendre 5 min dans la séance 3 de 4e_C9.1 (une activité de 25 → 20, comme #875 l'a fait pour l'activité 6), fiche et synthèse professeur alignées. Et une ligne dans le skill `question-qui-se-lit-seule` (qui pose les billets) : **« le billet coûte 5 min ; la séance se recompte avec ses 10 min de service, `verif_regles_audit.py` rejoué avant la PR »**. | 1 page + 1 ligne de skill |
| ~~**n°23** (3e_C1.1, 3e_C2.1, 4e_C9.1 au 22/11)~~ | **Réglé** : #874, #875, #876 (un double comptage de `verif_regles_audit` corrigé au passage). | — | 0 |

**Hors règles d'or, criblé aussi.**

- **`controle_hierarchie.py` ✘ (H1, 5e_C1.1).** La bande « Les trois appareils, en 3D » (26/11, lot Blender de Chengdu, posée à la main : seuls ses tests la citent) porte sous chaque image une légende « ① … ② … ③ … ④ … » ; celle de P3 met deux pièces par ligne, donc deux repères en milieu de ligne — c'est exactement ce que H1 refuse (≥ 3 entrées, ≥ 2 en milieu de ligne). P1 et P2 passent de justesse (une seule pièce en milieu de ligne). **Vrai défaut de forme, petit** : `texte-clair-et-aere` demande les légendes **une ligne par pièce** (`aerer_legendes.py`). La bande des trois freins de 5e_C1.2 (28/11, même skill) n'a pas le défaut. | Un `<br>` après chaque pièce dans les trois légendes de 5e_C1.1 ; une ligne dans `blender-visualisation-pedagogique` (« la légende des pastilles : une pièce par ligne »). Une PR thème 1.
- **`controle_contraste_liens.mjs` ✘ (2 liens, 2 pages) — une famille : le lien nu dans une carte sombre.** 4e_C6.2 : « le QCM de l'éclairage automatique », `<a>` sans classe ajouté le 28/11 (#1002, « le QCM de l'éclairage relié à la séquence de l'arrosage ») dans la carte « Prêt·e » ; 4e_C8.1 : « 📖 Les mots de cette séance » de la **séance 3**, ajoutée le 22/11 (#896) dans une carte `seance-tete` dont le fond est sombre (`rgb(13, 35, 71)`), là où les deux autres séances ont la même ligne sur fond clair. Dans les deux cas : bleu par défaut du navigateur, 1,66 : 1. **Vrai défaut** (n°303), invisible au banc du lot, visible au contrôle du site. | Une couleur de lien sur fond sombre dans la feuille de chaque page (`.card a`, `.seance-tete a`) — deux PR d'une ligne (thèmes 2 et 3). Et la question : les gabarits communs (`_outils/epingle_contexte/`, le kit) ne devraient-ils pas poser une règle `a{color}` par défaut sur fond sombre, pour que le prochain lien nu soit lisible d'office ?
- **`controle_code_colore.mjs` ✘ (4e_C6.1, 1 listing sur 194).** Le billet de sortie posé le 28/11 (#998) montre le programme du brasseur d'air dans un `pre.code` **sans un seul `span` de couleur** ; l'entrée du journal dit « contrôles … des règles d'or … verts », pas `code_colore`. Les 193 autres listings du site sont colorés (n°13). **Vrai défaut, un bloc.** | Colorer les quatre lignes (mots-clés `SI`, `ALORS`, `SINON`, nombre, unité) comme les `pre.code` voisins de la même page ; une PR thème 2 — et `controle_code_colore.mjs` dans la liste des contrôles que le skill `question-qui-se-lit-seule` rejoue quand un billet porte un listing.
- **Règles en essai (n°370).** Les quatre textes coupés à l'espacement 1.4.12 sont trois **composants communs** : `div.cac-dessin` (la chaîne à compléter, 4e_C4.1 et 4e_C7.5 — outil `_outils/chaine_a_completer/`), le `thead` du tableau du TP mBot2 et cinq `label.sr-seul` (des libellés **cachés aux voyants** : les compter est une erreur du contrôle, à exempter), un `span` de `tp_5e_de_onshape.html` (page engendrée par `build_tp.py` : à corriger dans le générateur). | Une PR d'outils : exempter `.sr-seul` et les équivalents (`.visually-hidden`), donner de la marge au dessin de la chaîne, régénérer le TP. Puis la mesure retombe à 1 ou 0.
- **Codes COUVERT non mesurables (8).** Quatre codes de l'atelier CAO (5e_C7.2, 5e_C7.6, 4e_C7.6, 3e_C7.6 : des TP, pas de QCM à la racine, et c'est normal) ; 4e_C8.2-C8.3 et 5e_C9.2-C9.3 (QCM marqués par famille). Depuis le 22/11, la preuve se lit aussi dans la **matrice** du lot : si ces quatre codes-là n'y sont pas, c'est la matrice de 4e_C8.1 et 5e_C9.1 qui est à compléter, pas le QCM. | Deux matrices à relire (thème 3). Les quatre codes CAO : déclarer dans `rapport_audit.py` qu'un lot « atelier » prouve par son TP (ligne « TP, sans QCM : prouvé par la grille du TP »), pour que la ligne « non mesurable » ne les compte plus.
- **Registre** : `registre_regles.py` ✅ — 363 numéros, aucun en double, prochain n°376. Sept règles en essai (n°369 à n°375, toutes 🧪) : **aucune n'a encore de retour de classe** ; le skill `reprise-espacee` et la n°147 attendent la mesure de Pascal sur 3e_C2.1 avant toute généralisation.
- **Matrice et couverture** : **0 code à vérifier, 0 à améliorer, 0 sans preuve** — pour la première fois depuis le premier rapport (07/11). Les trois notes P3 de plus (110) sont celles des codes qui viennent d'être relus (5e_C7.1, 3e_C7.1, 4e_C8.1).

**Lecture d'ensemble.** Deux semaines de suite, le même dessin : **les ✘ du dimanche sont les ajouts du week-end**. La semaine a été énorme (155 PR, 47 lots touchés un par un, quatre vagues transversales) et a fermé tout l'arriéré ; ce qu'elle laisse, c'est cinq nombres ou couleurs posés à la main et **des entrées de journal qui disent « vert » sur des contrôles qui ne l'étaient pas** — moins un défaut de pages qu'un défaut de **liste de contrôles rejoués** dans les PR « lot par lot » : `verif_regles_audit.py` (n°54 compte les images du QCM), `controle_code_colore.mjs` et `controle_contraste_liens.mjs` n'étaient pas dans la liste que ces PR rejouent. Le chantier qui vaut le plus n'est donc pas une page : c'est **une ligne dans le skill `question-qui-se-lit-seule`** (et `controle-qualite-lot`) qui nomme les quatre contrôles à rejouer quand un lot reçoit un document, un billet ou un listing.

## 3. Contrôles du site (technique)

| Contrôle | Sortie | Dernière ligne | Priorité si rouge |
|---|---|---|---|
| `controle_liens.py` | ✅ 0 | ✅ aucun lien mort, aucune ancre introuvable dans le périmètre regardé | P1 |
| `controle_regles_visibles.py` | ✅ 0 | ✅ aucune page lue par un élève ne laisse voir la fabrique (règle d'or n°309) | P1 |
| `controle_tactile.py` | ✅ 0 | ✅ chaque champ passe à 16 px au toucher (170 pages, 5 gabarits) ; « Aller au contenu » est le premier lien (23 pages) | P1 |
| `controle_hierarchie.py` | ✘ 1 | 196 page(s) lues · H1 énumération en ligne : 1 · H2 mur sans repère : 0 · H3 paragraphe tout en gras : 0 · H4 cellule-pavé : 0 · H5 item-pavé : 0 · H6 pavé hors séquence : 0 | P2 |
| `controle_mode_essentiel.py` | ✅ 0 | ✅ en mode essentiel, aucune carte ne se réduit à son titre | P2 |
| `controle_debordement.py` | ✅ 0 | 196 page(s) lues · ✅ aucun tableau de 3 colonnes ou plus sans filet mobile | P2 |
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
| `controle_blocs_dessines.py` | ✅ 0 | 492 page(s) lues · 10 dessin(s) en attente · ✅ aucun dessin de blocs hors registre | P2 |
| `controle_schemas.mjs` | ✅ 0 | charge (mesure, hors score) : 130 schéma(s) sur 682 au-dessus du repère (9 entités ou 12 flèches) · médiane 4 entité(s), 46 mot(s) | P2 |
| `controle_sauvegarde_locale.py` | ✅ 0 | ✅ chaque page qui garde les réponses (séquence, atelier, QCM) sait les effacer et prévient du poste partagé | P2 |
| `controle_gestes_outil.py` | ✅ 0 | ✅ chaque encart « les N gestes » nomme l'outil de sa page et se tient à sa porte | P2 |
| `controle_licence.py` | ✅ 0 | ✓ licence : 415 pages portent la mention, LICENSE.md présent | P2 |
| `controle_ordre_propositions.py` | ✅ 0 | ✅ nulle part la bonne réponse ne se devine à sa place | P2 |
| `controle_mode_mission.py` | ✅ 0 | ✅ chaque page élève porte le mode mission, celui de la source, une fois | P2 |
| `controle_schema_sous_les_yeux.py` | ✅ 0 | 0 ✘ (renvoi explicite vers un schéma qui n'est pas dans le bloc) · 3 ⚠ (schéma nommé sans figure : à juger) · 0 ⚠ S3 (schéma replié) · 1 page(s) concernées · 25 bloc(s) jugés justes (--juges pour les lire) | P2 |
| `controle_flux_animes.py` | ✅ 0 | 756 fichier(s) lus, 66 portent un nom de fonction · ✅ chaque chaîne a ses flux animés | P2 |
| `controle_correction_complete.py` | ✅ 0 | 0 K1 (aucune correction) · 2 K2 (correction sans la production) · 5 K3 (fichier non donné) · 1 page(s) | P2 |
| `controle_correction_illustree.py` | ✅ 0 | ✅ chaque correction d'un dessin attendu montre le dessin | P2 |
| `controle_chaine_a_completer.py` | ✅ 0 | ✅ chaque chaîne à compléter utilise l'outil commun, à jour, et ses étapes sont complètes | P2 |
| `registre_regles.py` | ✅ 0 | ✅ aucun numéro de règle d'or n'est défini deux fois (363 numéros lus, prochain n°376) | P2 |
| `controle_consigne_question.py` | ✅ 0 | ✅ chaque question porte sa consigne | P2 |
| `controle_mouvement.py` | ✅ 0 | 357 page(s) animée(s), 1075 animation(s) · ⚠ M1 0 sans repli « moins de mouvement » · ⚠ M2 0 page(s) dont une boucle sans fin ne s'arrête pas · 21 image(s) SVG en boucle | P2 |
| `controle_consignes_a_la_ligne.py` | ✅ 0 | 274 page(s) lues · 409 consigne(s) · N1 étapes numérotées sur une ligne : 0 · N2 actions enchaînées : 0 · N3 actions jointes par « et » (à juger) : 27 · 0 page(s) à reprendre | P2 |
| `controle_squelette.mjs` | ✅ 0 | ✅ chaque séquence montre son ouverture au premier écran et sa clôture à la dernière séance, dans l'ordre | P1 |
| `controle_hors_ligne.mjs` | ✅ 0 | ✅ aucune page ne dépend du réseau pour s'afficher, et chaque activité en ligne le dit | P1 |
| `controle_impression.mjs` | ✅ 0 | ✅ aucune page n'imprime un texte que le papier ne rendra pas | P2 |
| `controle_verrous.mjs` | ✅ 0 | ✅ aucun verrou expérientiel ouvert au chargement | P2 |
| `controle_contraste_liens.mjs` | ✘ 1 | ⛔ Un lien qu'on ne peut pas lire n'est pas un lien. Règle d'or n°303. | P2 |
| `controle_code_colore.mjs` | ✘ 1 | ✘ 1 listing(s) en une seule couleur, sur 194 dans 18 page(s) (règle d'or n°13) | P2 |
| `controle_indices_qcm.mjs` | ✅ 0 | ✅ aucune banque ne livre sa bonne réponse par un mot absolu ou par l'écho de l'énoncé (76 banque(s), 2301 questions). | P2 |
| `controle_axe.mjs` | ✅ 0 | ✅ aucune page ne porte plus de défauts graves que la référence (410 page(s) ; 0 nœud(s) connus restent à corriger). | P2 |

## 4. Dérive des générateurs

| Générateur | Sortie | Dernière ligne |
|---|---|---|
| `build.py` | ✅ 0 | cahiers : 3 page(s) |
| `build_atelier.py` | ✅ 0 | écrit : atelier_3e_C7.1_planification_taches.html (227323 o) |
| `build_tp.py tp_5e_de_onshape.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_5e_de_onshape.html |
| `build_tp.py tp_5e_de_calottes.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_5e_de_calottes.html |
| `build_tp.py tp_4e_socle_assemblage.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_4e_socle_assemblage.html |
| `build_tp.py tp_3e_boitier_etanche.json` | ✅ 0 | Étape suivante : python3 verif_guidage.py tp_3e_boitier_etanche.html |
| `generer_les_quatre_pages.py` | ✅ 0 | écrit : sequence_3e_C9.2-C8.3_station_4_recette.html 356 Ko |
| `_outils/generer_lexique.py --tous theme-1-objets-systemes-usages-interactions theme-2-structure-fonctionnement-comportement theme-3-creation-conception-realisation-innovations` | ✅ 0 | 5e_C9.1                                                     30 notions → lexique_5e_C9.1.html |

Fichiers qu'une régénération changerait (0) — une retouche faite à la main sur ces pages sera écrasée :


## 5. Anomalies notées dans la matrice (pratique de classe, médias, différenciation) — P3

| Famille | Codes concernés |
|---|---|
| QCM | 22 |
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
| 5e_C7.2 | COUVERT PAR UNE SÉQUENCE MUTUALISÉE | Reclassé par contrôle : le dossier ne porte pas séquence. Le geste est porté ailleurs (voir « atelier CAO — TP nº1 bis « Le dé, en mieux » »). Les gestes Onshape (plan décalé, primitive Sphère en mode Retirer) sont décrits d'après la documentation et NON const |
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

**Exécuté** (sorties lues) : `rapport_audit.py --complet --generateurs` une fois, en entier (53 min : matrice, `verif_regles_audit.py`, les 32 `controle_*.py` de sa liste (sur 55 dans `_outils/`), `registre_regles.py`, ses 10 `.mjs` sous Chromium 158 dont `controle_axe.mjs` avec `axe-core` 4.10.2 installé dans le bac à sable, et les huit générateurs relancés dans une copie hors git) ; relancés à part pour le crible : `verif_regles_audit.py`, `bilan_revision.py`, `controle_hierarchie.py`, `controle_contraste_liens.mjs` (deux fois), `controle_code_colore.mjs` (deux fois) ; les mesures des règles en essai : `controle_reprise_espacee.py --muet` puis sans `--muet`, `mesurer_entrelacement.py --muet`, `controle_zoom_espacement.mjs --muet` puis sans `--muet` (396 pages) ; `derive_generateurs()` rejouée seule pour confirmer le zéro ; `git log -S` sur chaque ✘ ; `registre_regles.py`.

**Non exécuté** : les bancs des lots (`banc_*.py`, `tests_*.py`) ; un navigateur réel avec un lecteur d'écran ; `controle_zoom_espacement.mjs --strict` ; aucun script des huit dépôts de la veille ; aucune régénération dans le dépôt lui-même. Le rapport du 22/11 n'a pas été rejoué : ses chiffres sont repris de son texte.

## Veille du 2026-12-03 — skills et plugins (lecture seule, aucune installation)

*Méthode : six requêtes WebSearch (ressources HTML accessibles pour l'enseignement ; enseignement explicite, évaluation formative et différenciation ; récupération espacée et exemples résolus ; Arduino, Vittascience, Packet Tracer, Filius, FreeCAD et schémas SVG ; langage clair, FALC et dyslexie ; places de marché de plugins pour l'enseignement et générateurs de QCM). Dix dépôts repérés hors de `SKILLS_AUDIT.md` ; huit clonés en lecture seule (`git clone --depth 1`) dans le bac à sable de la session, chacun épinglé sur son commit ; deux introuvables (`pauljbernard/content`, `mustafakemal0146/concept-diagrams` : dépôts privés ou renommés). Lus : la licence, la liste des fichiers, les crochets (`hooks.json`), les manifestes, et les SKILL.md cités — en entier pour `plain-language`, `print`, `readable-content`, `memory-load-reduction`, `quiz-generator` (isterin), `wiring-safety-check` ; par leurs titres pour les autres. **Aucun script exécuté, rien installé, aucun paquet téléchargé.** Les verdicts sont des propositions : ils n'entrent dans `SKILLS_AUDIT.md` que quand Pascal l'a dit.*

| Nom | Dépôt | Licence | Ce qu'il fait | Ce qui gêne | Verdict proposé |
|---|---|---|---|---|---|
| **accessibility-skills** (33 skills : `plain-language`, `print`, `svg`, `charts-graphs`, `touch-pointer`, `tables`, `tooltips`, `keyboard`, `color-contrast`, `opquast-digital-quality`…) | `mgifford/accessibility-skills` — Mike Gifford (CivicActions, W3C), commit `3f7adea` du 12/11/2026 | **AGPL-3.0** | Une fiche par sujet, dérivée de son `ACCESSIBILITY.md` : échelle de gravité (critique → mineur), contexte des aides techniques, liste de vérification, « définition de fini », critères WCAG. `plain-language` : une idée par paragraphe, 15-20 mots par phrase, 3-5 phrases par paragraphe, voix active, sigles expliqués, **listes dès trois éléments parallèles**, étapes numérotées, **l'action avant le contexte**. `print` : imprimer est une fonction d'accessibilité ; `orphans`/`widows` à 3, `break-after: avoid` sur les titres, URL des liens révélées, rien qui ne tienne que par la couleur. `touch-pointer` : 24 × 24 px (2.5.8), 44 × 44 recommandé. | Licence **AGPL** : aucun texte ne peut entrer dans le dépôt (CC BY-SA), idées seulement. `cli-audit` lance `npx --yes --package=github:mgifford/accessibility-skills` (paquet téléchargé et exécuté) ; `scripts/sync.mjs` tient le dépôt synchronisé avec sa source (mise à jour par script, sans réseau : lu dans le code). Anglais ; pour le produit numérique, pas pour la classe. | **Refusé comme plugin ; deux idées à reprendre, réécrites de zéro.** (1) Dans `_outils/impression_papier/papier.css` : `orphans: 3; widows: 3` sur les paragraphes et les items de liste (les titres ont déjà `break-after: avoid`) — une ligne, mesurable par `banc_papier.py`. (2) La règle « liste dès trois éléments parallèles dans une phrase » est déjà tenue par `controle_hierarchie.py` (H1 « énumération en ligne ») et par la n°342 (une action par ligne) : rien à ajouter. **Divergence à noter, pas à suivre** : il met l'action avant le contexte, le dépôt met la condition avant l'action (ASD-STE100, `texte-clair-et-aere`) — pour une consigne de sécurité TBT, le choix du dépôt tient. |
| **inclusive-design-skills** (40 skills, 6 plugins : `readable-content`, `plain-language-design`, `memory-load-reduction`, `flexible-typography`, `touch-target-design`, `motion-sensitivity`…) | `owl-listener/inclusive-design-skills` — commit `6e0740f` du 09/06/2026 (suite « Designer Skills ») | MIT | Accessibilité **avant le code**, côté conception : pyramide inversée, 3-4 phrases par paragraphe, 15-20 mots, **pas de double négation**, définir au premier emploi ; « si le système peut s'en souvenir, l'élève n'a pas à le faire » (contexte persistant, rien à recopier d'un écran à l'autre) ; typographie en unités relatives, hauteur de ligne 1,5. Texte seul : aucun script, aucun crochet. | Vocabulaire du produit (panier, tunnel d'achat, persona) ; anglais ; catalogue de 40 fiches dont six plugins pour une place de marché. | **Refusé comme plugin, rien à installer** : ses idées sont déjà des règles du dépôt — la mémoire de travail est la n°331 et la n°375 (le schéma et le contexte sous les yeux, l'épinglé), les phrases courtes sont `audit_aeration.py --phrases`, les 24 px la n°370 (en essai). **Une seule idée petite** : la **double négation** dans une question (« lequel ne … pas », « sauf ») n'est pas une des sept lectures de `question-qui-se-lit-seule` ; une ligne dans ce skill et un compteur dans `controle_question_seule.py` (mesure, pas refus). À Pascal : utile, ou déjà tenu par la relecture humaine ? |
| **quiz-generator** (et `curriculum-builder`, `study-plan-generator`) | `isterin/teacher-skills` — commit `0384843` du 08/06/2026, 9 fichiers | **non déclarée** | Un QCM à partir d'un objectif : un concept par question, intrus tirés des **erreurs fréquentes**, options de même longueur et de même grammaire, pas de « toutes les réponses », **négation en gras si elle est inévitable**, corrigé avec une raison d'une ligne, grille pour les réponses rédigées. | Pas de licence (rien ne se reprend) ; cadre américain (Bloom, « grade level ») ; 10 questions par défaut contre les 30 fixes du dépôt (décision du 23/10). | **Refusé** (sans licence). Ses règles d'écriture sont celles de la n°341 et de `propositions-sans-indice` ; rien de neuf sauf la négation, déjà notée ci-dessus. |
| **claude-edu-plugins** (`moodle-skill`, `kahoot-skill`) | `rudini/claude-edu-plugins` — Roger Rudin, commit `18c33fa` du 16/06/2026 | MIT | Pilote un cours Moodle depuis la ligne de commande (sections, activités, **import GIFT**, notation d'essais par l'IA) en rejouant la session du navigateur ; Kahoot de même. | **Crochet `SessionStart`** qui lance `npm install` à chaque session ; se connecte à Moodle avec un **cookie de session** mis dans un `.env` ; Playwright installé au premier `login` ; écriture directe dans le cours. | **Refusé** (crochet à chaque session, identifiants dans un fichier, écriture à distance). Le dépôt exporte déjà ses QCM pour Moodle (`_exports/moodle`, régénérés le 27/11) et Pascal les importe lui-même : rien à changer. |
| **claude-skills / ibook-skills** (36 skills : `microsim-generator`, `quiz-generator`, `glossary-generator`, `learning-graph-generator`, `faq-generator`…) | `dmccreary/claude-skills` — Dan McCreary, commit `f209378` du 01/12/2026, 1 448 fichiers | **CC BY-NC-SA 4.0** (le `quiz-generator` : CC BY-NC 4.0) | Chaîne complète du « manuel intelligent » : graphe des notions, chapitres, **micro-simulations** p5.js/Chart.js/Mermaid dans des `iframe`, QCM par chapitre répartis sur les niveaux de Bloom, glossaire **ISO 11179** (définitions précises, concises, **non circulaires**, sans règle de gestion), FAQ. Le `microsim-generator` impose un **point d'arrêt de conception** avant d'écrire du code (objectif → niveau de Bloom → type d'interaction) et une revue visuelle sur capture, obligatoire. | **NC** : incompatible avec la licence du dépôt, idées seulement ; 236 scripts, trois crochets (MkDocs, et un crochet qui **bloque** les worktrees et le cloud dans `~/.claude/settings.json`) ; un `.mcp.json` ; tout en anglais, pour MkDocs/Zensical ; hauteurs d'`iframe` à synchroniser (la forme que le dépôt n'a pas retenue : une page = un fichier). | **Refusé comme plugin ; une idée à reprendre, réécrite de zéro, petite** : le point d'arrêt « objectif → geste de l'élève → type d'interaction » avant d'écrire une activité interactive est déjà l'esprit du cadrage de `cadrage-cles-de-voute` (les sept clés posées avant d'écrire) ; le glossaire **non circulaire** est déjà dans `lexique-sequence` (« jamais de définition circulaire ») — **mais rien ne le mesure** : un contrôle de `generer_lexique.py` (une définition qui emploie le mot qu'elle définit, ou un mot défini plus bas qui renvoie au premier) serait une mesure de 30 lignes. À Pascal. |
| **arduino-skills** (46 skills : `wiring-safety-check`, `error-message-explainer`, `arduino-code-generator`, `code-review-facilitator`, `pin-assignment`, `power-budget-calculator`…) | `wedsamuel1230/arduino-skills` — commit `869710e` du 15/10/2026 | MIT | Pour l'ingénieur embarqué : contrat électrique avant le code (rails, niveaux 5 V / 3,3 V, pull-ups, courant de crête, **« une alimentation 5 V ne prouve pas qu'une entrée accepte 5 V »**), tableau anti-raccourcis (« la masse commune règle tout » → non), explication des **messages d'erreur de compilation** les plus fréquents (`not declared in this scope`, `expected ';'`…), FreeRTOS, STM32, Zephyr. | Pour l'adulte et l'ESP32, pas pour le collège ; cinq manifestes de places de marché (Claude, Codex, Cursor) ; 42 scripts ; aucun crochet. | **Refusé comme plugin ; une idée à reprendre pour `arduino-grove-college`** : une **fiche des cinq messages d'erreur** que l'élève voit dans l'IDE Arduino ou Vittascience (texte exact → ce que ça veut dire → le geste), à poser dans les aides (n°339) des TP Arduino ; le skill du dépôt ne parle pas des messages d'erreur. Le « contrat électrique » est déjà la TBT et les versions 🅰/🅱/🅲. |
| **plain-writing** | `shreyashankar/plain-writing-skill` — commit `f0d3630` du 15/08/2026 | MIT | Écrire « plat et ennuyeux » : mots simples, pas de jargon, pas d'emphase vide, pas de tirets, **pas d'analogies**, guillemets droits ; un banc d'évaluation (`evals/`) sur des corpus publics. | Pour l'adulte et l'anglais ; **« pas d'analogie »** et « guillemets droits » contredisent la pédagogie du dépôt (la métaphore guidée, la typographie française) ; les scripts d'évaluation téléchargent des jeux de données. | **Sans objet.** |
| **claude-skills** (233 skills dont `quiz-maker`, `accessibility-auditor`) | `OneWave-AI/claude-skills` — commit `b2267d9` du 19/10/2026 | MIT | Catalogue généraliste (finance, sport, agents) ; `quiz-maker` : QCM, vrai/faux, textes à trous, appariements, « intrus plausibles », correction immédiate. | Catalogue de 233 fiches présenté au modèle ; `quiz-maker` tient en une page, sans règle d'écriture mesurable. | **Refusé** (catalogue général, rien de propre au besoin). |

**Déjà jugés, pas rejugés** (vus dans les résultats) : `GarethManning/education-agent-skills` (CC BY-SA, 11/11 et 22/11 : idées seulement), `anthropics/k12-teacher-skills` (15/11, réécrit dans `k12-lesson-*`), `DrCatHicks/learning-opportunities` (22/11), `lyndonkl/claude` (22/11, sans licence), `Jellypod-Inc/school-skills` (08/11, écarté), `danielcregg/moodle-mcq` (15/11), `jgsystemsconsulting/plain-language` (15/11, repris dans `audit_aeration.py --phrases`), `luffy666code/diagram-design-skill` (15/11). Rien de nouveau qui touche Vittascience, Filius, Packet Tracer, FreeCAD ou Python au collège : les résultats restent des skills d'ingénierie (ESP32, STM32, FreeRTOS) ou des générateurs de schémas de circuit pour l'adulte.

**Ce que la veille améliorerait, en une phrase par skill du dépôt** : `question-qui-se-lit-seule` — une huitième lecture, la double négation (« lequel ne … pas », « sauf »), comptée par `controle_question_seule.py` ; `lexique-sequence` — la définition non circulaire **mesurée** par `generer_lexique.py` ; `arduino-grove-college` — la fiche des cinq messages d'erreur de l'IDE, dans les aides des TP ; `controle-qualite-lot` / `impression_papier/papier.css` — `orphans` et `widows` à 3 sur le papier. Aucune de ces quatre idées ne demande une règle d'or nouvelle ; chacune tient dans une PR courte, si Pascal la demande.

## 6. Décisions pour Pascal

*Les chantiers, dans l'ordre proposé ; chacun est une PR courte. Rien n'a été corrigé ni fusionné par ce rapport.*

- [ ] **Chantier 1 — la liste des contrôles rejoués par les PR « lot par lot »** : une ligne dans `question-qui-se-lit-seule` et `controle-qualite-lot` qui nomme `verif_regles_audit.py` (n°23, n°54), `controle_code_colore.mjs` et `controle_contraste_liens.mjs` à rejouer dès qu'un lot reçoit un document, un billet ou un listing — c'est la cause des cinq ✘ et des trois rouges ; une PR transversale ?
- [ ] **Chantier 2 — n°54, quatre cartes « Prêt·e à t'entraîner »** (Book Train, 3e_C6.2, 3e_C9.1, 5e_C9.1) : corriger les quatre nombres (deux PR de thème), ou **retirer le nombre d'illustrées de la carte** partout (le QCM le dit lui-même, et la règle n°54 n'aura plus rien à comparer) ?
- [ ] **Chantier 3 — n°23, 4e_C9.1 (+5)** : reprendre 5 min dans la séance 3 (activité de 25 → 20), fiche et synthèse alignées ; et la ligne « le billet coûte 5 min, la séance se recompte avec ses 10 de service » dans le skill qui pose les billets ?
- [ ] **Chantier 4 — les trois rouges d'une ligne** : la légende 3D de 5e_C1.1 une pièce par ligne (+ une ligne dans `blender-visualisation-pedagogique`) ; une couleur de lien sur fond sombre dans 4e_C6.2 et 4e_C8.1 ; le pseudo-code du billet de 4e_C6.1 coloré — trois PR de thème ? Et la question de fond : **une règle `a{color}` sur fond sombre dans les gabarits communs**, pour que le prochain lien nu soit lisible d'office ?
- [ ] **Chantier 5 — n°370, les quatre textes coupés** : une PR d'outils (exempter `.sr-seul` dans `controle_zoom_espacement.mjs`, de la marge au dessin de `chaine_a_completer`, régénérer `tp_5e_de_onshape.html`) ?
- [ ] **Chantier 6 — couverture** : relire les matrices de 4e_C8.1 (C8.2, C8.3) et 5e_C9.1 (C9.2, C9.3) pour que la preuve s'y lise ; et apprendre à `rapport_audit.py` qu'un lot « atelier CAO » prouve par la grille de son TP, pour sortir les quatre codes CAO de « non mesurable » ?
- [ ] **Règles en essai (n°369-375)** : la reprise espacée se généralise depuis ce matin (« Fais-le dès maintenant », 12 séquences de 3e fusionnées pendant l'audit, 81 séances sur 124 encore sans reprise après #1036) ; la mesure en classe que le skill demandait (combien retrouvent sans relire ; le champ « flou » rempli) reste à faire **sur les pages livrées**, pour décider de l'entrée au registre (n°147). Chaque reprise coûte 3 min : `verif_regles_audit.py` (n°23) à rejouer sur chaque vague — c'est le chantier 1. Le mode « Entraînement mélangé » est posé dans les 70 banques : la mesure « 69 par blocs » peut-elle sortir du rapport, puisque le parcours complet garde ses blocs par décision ?
- [ ] **Veille du 03/12** (ci-dessous) : aucun plugin à installer ; quatre petites idées, chacune une PR courte si Pascal la demande — la double négation comptée dans `controle_question_seule.py` ; la définition non circulaire **mesurée** par `generer_lexique.py` ; la fiche des cinq messages d'erreur de l'IDE Arduino dans `arduino-grove-college` ; `orphans`/`widows` à 3 dans `papier.css`. Lesquelles ?
- [ ] **La tâche du dimanche** : la session du 29/11 s'est ouverte et arrêtée sans mesurer (aucune trace au-delà du clone) ; ce rapport est daté du jour où il a réellement tourné (03/12), pas du dimanche. Garder cette règle (un rapport porte la date de sa mesure), et vérifier que la tâche du 06/12 part bien ?
