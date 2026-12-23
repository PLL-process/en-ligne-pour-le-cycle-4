# Campagne qualité des trois thèmes — point de clôture des lots indépendants
**23 décembre 2026, 01 h 55 (Martinique)** · Technologie, cycle 4 · Pascal Gouacide-Jean-Ernest

**Périmètre.** Mission du 22/12 : fiabilité, contrôle des trois thèmes, puis innovations pédagogiques. Bilan des lots vérifiés ; il ne constitue pas un certificat d'absence de toute anomalie. Le journal de main et les PR font foi, ce bilan permet la reprise par Claude et Pascal.

## 1. Fiabilité des activités

| Avant | Après, preuve | Publication |
|---|---|---|
| Pékin : banc ne vérifiant pas le scénario prévu | 5 scénarios exécutés sur handlers réels en VM ; banc ajusté sans changer l'activité | [#1489](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1489) |
| Jardin 4e : 22 cases CdC non imprimées comme prévu | 22/22 dans le rendu PDF hors ligne WeasyPrint ; HTML exact sur Pages | [#1490](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1490), [séquence](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1/sequence_4e_C4.1-C4.9_jardin_connecte.html) |
| Book Train : repli hors ligne et ancre masquée | 6 scénarios VM, position de gare −171 px → +64 px constatée dans Chrome | [#1491](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1491), [séquence](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1_book-train/sequence_4e_C4.1-C4.2-C4.4_book-train.html#s3) |
| Bancs génériques et corrections | Claude rapporte 177 suites vertes et 11 défauts réels traités ; six pages contrôlées exactement en production par Sentinelle | [#1492](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1492), [#1493](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1493), [#1494](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1494) |
| FAST : aide facultative exigée pour considérer la réponse faite | Champ facultatif exclu du calcul d'achèvement ; essai navigateur en Mission avec jumeaux vides | [#1504](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1504) |

Les tests de fonctions JavaScript isolées (VM) et le rendu PDF WeasyPrint ne sont pas assimilés à du matériel réel ou à un banc Playwright complet.

## 2. Pédagogie et ergonomie

- **Chengdu** : 90 rétroactions individualisées sur 30 questions. Exemple : un zéro mesuré n'est pas une donnée manquante ; le retour explique pourquoi l'utiliser à tort fausse la moyenne. [#1498](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1498), [#1499](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1499), [séquence](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.1/sequence_5e_C1.1-C1.6_chengdu_air.html).
- **Compte du club** : banc et tableau accessibles ensemble dans la question, sans dupliquer l'état de la simulation. Valeurs 7 → 6 → 0, trois observations vérifiées, photo conservée. 82 rétroactions sur 24 groupes ; exemple 3 bonnes étiquettes conservées, 2 erreurs expliquées séparément, puis réussite 5/5. [#1500](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1500), [#1501](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1501), [séquence](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.5/sequence_5e_C1.5-C1.6_le-compte-du-club.html#act1).
- **Propositions à la demande** : au lieu de propositions visibles en permanence ou d'un ordre de sélection imposé, clic dans la case puis apparition en fondu, texte intégré et repli. Geste inverse, clavier, effacement ou remplacement et correction préservés. Les 30 CdC contextualisés déjà validés et le rappel libre de la station sont préservés, pas de transformation aveugle.

| Geste premium | Exercices | Placements testés | HTML vérifiés exactement sur Pages à la livraison |
|---|---:|---:|---:|
| Appariements Mission [#1504](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1504) | 36 | 162 | 264 |
| Chaînes [#1505](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1505) | 19 | 99 | 8 |
| Schémas à compléter [#1506](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1506) | 27 | 89 | 20 |
| Bêtes à cornes [#1508](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1508) | 15 | 58 | 32 |
| **Total exercices/placements** | **97** | **408** | Les pages se recouvrent, ne pas additionner. |

Recette : navigateur Chrome réel sur pilotes, JSDOM sur tous les exercices listés, vérification des SHA déployés et contrôle des générateurs. À 390 px en iframe de recette, aucun débordement constaté sur les pilotes vérifiés ; ceci n'est pas un test sur Galaxy Tab physique. Le déplacement réel par glisser sur toutes les pages n'a pas été effectué.

## 3. Méthodes au point d'usage

16 ancres corrigées et contrôlées : 13 méthodes réseau sur six séquences, puis trois méthodes tableur. 47 instances d'images chargées dans les recettes correspondantes (41 réseau + 6 tableur). 112 cas isolés VM (91 + 21). Les HTML des lots ne diffèrent que par la correction d'ancrage et/ou un petit script.

| Cas | Avant (dessus du titre) | Après (dessus du titre / bas du bandeau) |
|---|---:|---:|
| Adresse IP salle techno | 64,2 px, sous bandeau 136,6 | 147,2 / 136,6 px |
| CSV ouvrir | 64,4 px | 111,4 / 100,6 px |
| CSV trier/filtrer | 64,0 px | 111,0 / 100,6 px |
| MIN/MAX station | 63,7 px | 150,0 / 144,6 px |

[Adresse IP salle](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.7/sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html#methode-adresse-ip) · [ouvrir CSV](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.2/activite_crcn_donnees_freinage_5e_C1.2.html#methode-ouvrir-csv) · [trier/filtrer](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.2/activite_crcn_donnees_freinage_5e_C1.2.html#methode-trier-filtrer) · [MIN/MAX station](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html#methode-min-max). PR [#1511](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1511), [#1512](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1512), [#1513](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1513), [#1514](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1514).

## 4. Rigueur scientifique et numérique — trois lots publiés

| Lot | Avant → après | Statut |
|---|---|---|
| Boîtier C7.7/C8.1 | Rupture systématiquement inter-couche et confusion homogène/isotrope → sens des couches et de l'effort, limites du modèle, validation physique distincte | [#1510](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1510), garde verte, 8 questions, 11 fichiers hors journal. Fusion manuelle effectuée par Pascal ; Pages vérifiées |
| Chengdu + Club | « inutilité » d'une publication partielle, secret partagé ne protège plus rien, attribution impossible → distinction utilité/insuffisance, risque de divulgation et limites des seules traces du compte partagé | [#1515](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1515), garde verte, 6 questions, 19 fichiers et 4 ressources au point d'usage. Fusion manuelle effectuée par Pascal ; Pages vérifiées |
| Boîtier C7.3 | Q23 et lexique affirmaient une rupture systématique entre couches → résistance potentiellement directionnelle et rupture non systématique | [Passation](PASSATION_C73_2026-12-23.md) : candidat testé, 30/30 clés/codes, 90 distracteurs, lexique natif, Chrome erreur→indice→réussite, un seul bloc export changé. Après fusion #1510, [PR #1516](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1516), 9 fichiers exacts, garde verte finale 51323864523, fusion manuelle Pascal b14033895 ; Pages vérifiées, 6/6 ressources et Q23 testée en direct |

Références : [Bandinelli et al., §4.3](https://doi.org/10.3390/polym15010234) ; [NIST, formation de la liaison inter-couches](https://www.nist.gov/publications/weld-formation-during-material-extrusion-additive-manufacturing) ; [CNIL authentification](https://www.cnil.fr/fr/securite-authentifier-les-utilisateurs), [traces](https://www.cnil.fr/fr/securite-tracer-les-operations).

## 5. Reste à faire

1. #1510 et #1515 fusionnées à 01 h 51/52, Pages 51260163820 succès, 29/29 blobs exacts sur main et 16/16 HTML + banques sur Pages. Chrome réel : Q26 isotrope correct, Chengdu document visible, Club clic case puis pose et repli. C7.3 #1516 : fusion et vérification effectuées à 07 h 55 le 23/12, 8/8 fichiers exacts main et 6/6 web ; Chrome live Q23 faux → indice → juste.
2. Jardin connecté : ouvrir le .pkt dans le vrai Cisco Packet Tracer, régler DHCP .20–.49 = 30 baux, réserver .50, vérifier renouvellements, connectivité et absence de conflit dans le scénario. Ne pas modifier le binaire avec une méthode opaque.
3. En classe : recette physique PC Windows 10/11 et tablette Android, navigateur(s), réseau coupé, impression, clavier/tactile. Éléa : importer le XML dans un espace de test connecté de Pascal, vérifier nombre de questions et scores/rétroactions. Les captures logicielles natives manquantes ne doivent pas être inventées.
4. Retour d'expérience classe : chronométrer une activité et vérifier si un élève peut expliquer, après retrait des aides, pourquoi il a choisi sa réponse. Ce n'est pas une preuve d'efficacité d'apprentissage avant une vraie séance.

**Dernière version main contrôlée** : [465af0e4](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/commit/465af0e4f94e16e320ec3ea02953cb0e785cbb40). Voir [journal](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/blob/main/JOURNAL_DES_DECISIONS.md) et [relais](CHANTIERS_EN_COURS.md).


## Complément 23/12, 06 h 35 : six accès aux gestes logiciels

Contrôle indépendant #1517 Claude : 44/44 fichiers présents (7 HTML, 2 montages Filius, images et nouveaux sons) exacts sur Pages ; deux anciens sons retirés et non référencés dans ces pages. Six nouveaux titres masqués constatés en Chrome. Corrections #1518 et #1519 fusionnées, Pages 51310588723 succès, 3/3 HTML exacts. Vrai Chrome live : titre/rail Filius 139/99,6, draw.io 205/158, Vittascience 154,7/99,6 ; 22/22 captures chargées sur ces trois pilotes. Recette avant publication : 7 ancres (6 nouvelles + ancienne Packet Tracer), 44 images, 49 scénarios VM, égalité hors liste et scripts locaux. Profil QA étroit 390 : titres visibles ; station largeur 375/375, Book Train largeur 392/375 avant comme après, débordement à étudier, pas créé par le patch. Pas de test réel du matériel. [#1518](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1518) · [#1519](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1519).


## Complément 23/12, 07 h 55 : accès URL et fichier au premier geste

Audit de 122 HTML, 40 sources de méthodes et 22 méthodes, 83 mentions candidates triées. 15 supports corrigés et publiés (#1521–#1524), 14/14 HTML du dernier lot exacts sur Pages ; Chrome a téléchargé les trois fichiers d'origine exacts (.drawio, .csv, .ods). URL web directe, nouvel onglet et fichier nécessaire au premier geste. [PR transversale #1525](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1525) fusionnée manuellement par Pascal ; [rapport d'audit officiel](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/blob/main/docs/chantiers/AUDIT_ACCES_LOGICIELS_2026-12-23.md). Contrôle post-fusion depuis l'arbre Git complet : 46 fichiers exacts (44 sources, 2 scripts), 8/8 conformes, 0 manque ; 18 méthodes hors périmètre automatique, deux tests unitaires verts. Pages 51325433301 succès. Aucun essai logiciel natif ni matériel revendiqué.


## Complément 23/12, 08 h 39 — accès aux fichiers locaux

Contrôle Chrome Mission : Tsinghua 3e #rp-act2 fichier caché dans fiche repliée, Chengdu 5e écran 10/12, Hangzhou 4e écrans 2/7 sur 15 et SOS serre 4e écran 6/15 avaient déjà leur fichier visible au geste. Tsinghua seul corrigé : reprise du classeur ODS et lien CSV direct à l’écran, pas de réinitialisation d’un travail existant. [#1526](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1526) garde verte 51333492463, fusion f8e58d0, Pages 51333700258 succès, HTML et CSV exacts (1724 octets). Chrome live lien visible. Clic téléchargement preview expiré, accès HTTP public vérifié octet à octet ; aucun essai Calc.

Book Train : débordement reproduit 392/375 sur profil iframe 390, liste de méthode largeur 255 mais première ligne 330 (nom de fichier 325). Correctif local sur ce seul nom : 375/375, méthode 279/279 ; profil 1280 : 1265/1265. Poseur natif avant/après 1 démo, 3 méthodes ; pas de CSS partagé ni moteur Mission changé. [#1527](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1527) garde 51334158501 verte, fusion b64065d6, 3/3 blocs exacts sur main et HTML exact sur Pages 51334425754 (succès). Lot fini.


## Complément 23/12, 09 h 57 — contrôle indépendant après n°331 (#1528)

Claude a terminé #1528, main 1438e1dc98cf3e7d7c993a8f51343d6a7518ea46, Pages 51337056295 succès. Six HTML pilotes exacts, quatre accès précédemment corrigés constatés visibles en vraie Mission (Tsinghua CSV, Book Train draw.io, station MIN/MAX ODS, station interaction Vittascience). Chengdu : huit écrans 8–15 montrent chacun la planche désignée, même après navigation. Sur Jardin 4e C6.1–C6.3, toutefois, les cinq questions 12–16 montraient seulement le graphique d'hystérésis, pas le dessin déjà rempli, incomplet notamment sur la plage horaire. Le nouveau contrôle de présence seul ne permet pas de détecter ceci. [#1529](https://github.com/PLL-process/en-ligne-pour-le-cycle-4/pull/1529) : usage du mécanisme natif data-schema-pour, figure existante sans second exercice ; style local de largeur uniquement en relecture. Le choix volontairement faux H ≤ 35 % reste effectivement sur les cinq questions et est de nouveau modifiable au retour écran 11. Profil bureau doc 1348/1348, dessin 420/398 ; profil iframe 390, doc 375/375 en 12/15/16. Aucun moteur ni réponse changé. Garde 51349646395 verte ; fusion 465af0e4f94e16e320ec3ea02953cb0e785cbb40, 2/2 fichiers exacts ; Pages 51349809124 succès, HTML exact 33654c02. Chrome live après fusion : cinq reprises du choix faux à l'identique, dessin largeur 420/398, retour interactif. Fini. Les contrôles terrain (DHCP natif, Éléa, tablette physique) demeurent distincts. Pas d'audit exhaustif de pertinence des 2 686 questions revendiqué.
