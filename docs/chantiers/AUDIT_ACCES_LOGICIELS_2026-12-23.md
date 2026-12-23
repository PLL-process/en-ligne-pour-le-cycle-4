# Audit — accès direct à l’outil et au fichier dès le premier geste

23/12/2026 • décision Pascal 7 h 22–23 • extension de la clé de voûte 15 (n°394).

## Périmètre et méthode

122 pages pédagogiques (préfixes sequence_, tp_, activite_, atelier_) des trois thèmes comparées octet pour octet aux blobs du main 5e5e452d ; 40 sources de méthodes lues, 22 méthodes identifiées. Détection initiale de 83 segments de texte contenant un outil et un verbe de lancement/ouverture, dont 51 sans lien inline. Ce nombre inclut rappels, exports, reprises d’un logiciel déjà ouvert et références à des fichiers déjà disponibles. Il ne représente **pas** 51 défauts. La revue a également vérifié les quatre premiers paliers CAO et les trois méthodes draw.io générées, que la recherche par mots ne comptait pas tous.

Règle pratique : en ligne, URL officielle directe (lien ouvrant un nouvel onglet et texte lisible) ; en local, nom exact du logiciel et fichier de départ si nécessaire, sans forcer une connexion ni révéler un corrigé. Les gestes de continuation n’ont pas besoin de répéter systématiquement l’ouverture. Aucun lien de compte/domaine d’établissement inventé.

## Corrections

| Famille | Pages | Amélioration | Preuve |
|---|---:|---|---|
| Station C9.2 page 3 | 1 | Arduino URL étape 1 | #1521 publié, clic navigateur ouvre nouvel onglet |
| Book Train | 1 | URL draw.io aux 3 méthodes et guide, ouverture web, extensions LibreOffice ; bouton fichier à compléter | Chrome lien/ téléchargement exact du .drawio embarqué (5324 o) |
| CAO Onshape | 4 | URL au premier geste avec précision compte institutionnel | Chrome 4/4 liens visibles ; rendu étape natif avant exact, sources alignées |
| Vittascience Python / Arduino | 7 | lien correct dans les gestes et reprises, modes code/mixte préservés | Chrome pilote Python et reprise Arduino, 7 hrefs statiques exacts |
| Tableurs | 2 | CSV freinage et ODS station au premier geste | Chrome téléchargement exact des deux fichiers (388 o / 20218 o) |

**15 pages ciblées (dont la station déjà déployée)**, aucune modification de questions, clés, barèmes, images ou scripts des 14 pages du lot suivant. Les quatre TP Onshape et les trois méthodes de Book Train sont synchronisés avec leurs sources ; aucune ressource d’évaluation n’est donnée en avance.

## Contrôle reproductible

Commande : python3 _outils/controle_acces_logiciels.py. Elle vérifie les URL directes des méthodes générées et des scénarios Onshape (Vittascience, draw.io, Onshape). Fixture avant : 8/8 manquants ; après : 0/8, 18 méthodes hors périmètre automatique (logiciels installés ou étapes de travail, à relire). python3 _outils/tests_controle_acces_logiciels.py teste hôtes trompeurs, accueil générique, URL nue, onglet manquant et protocole. Ce contrôle ne remplace ni la vérification humaine de la pertinence de l’URL, ni le test de la page ouverte, ni l’essai sur appareil.

Sources officielles : [Vittascience Arduino](https://fr.vittascience.com/learn/tutorial.php?id=1231), [draw.io](https://app.diagrams.net/), [Onshape compte et domaine](https://cad.onshape.com/help/Content/Plans/managing_your_onshape_account_and_subscription.htm), [LibreOffice extensions](https://extensions.libreoffice.org/).

## Lecture des 83 pistes

| # | Support | repère | Outil | Revue |
|---:|---|---|---|---|
| 1 | tp_4e_socle_assemblage.html | palier-1 | Onshape | Écart confirmé, correction dans le lot |
| 2 | tp_4e_socle_assemblage.html | palier-6 | Onshape | Lien présent dans le segment |
| 3 | tp_4e_socle_assemblage.html | palier-11 | Onshape | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 4 | tp_4e_socle_assemblage.html | palier-12 | Onshape | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 5 | tp_4e_socle_assemblage.html | bonus | Onshape | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 6 | tp_3e_boitier_etanche.html | palier-9 | Onshape | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 7 | tp_3e_boitier_etanche.html | palier-9 | Onshape | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 8 | tp_5e_de_calottes.html | palier-1 | Onshape | Écart confirmé, correction dans le lot |
| 9 | tp_5e_de_onshape.html | palier-8 | Onshape | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 10 | sequence_4e_C7_jardin-conception.html | s2 | Onshape | Lien présent dans le segment |
| 11 | sequence_5e_C7_mini-projet-objet.html | s2 | Vittascience | Écart confirmé, correction dans le lot |
| 12 | sequence_5e_C7_mini-projet-objet.html | vs1 | Vittascience | Lien présent dans le segment |
| 13 | sequence_5e_C7_mini-projet-objet.html | s3 | Onshape | Lien présent dans le segment |
| 14 | sequence_3e_C7_capteur-confort-ny.html | s2 | Vittascience | Écart confirmé, correction dans le lot |
| 15 | sequence_3e_C7_capteur-confort-ny.html | vs1 | Vittascience | Lien présent dans le segment |
| 16 | sequence_3e_C7_capteur-confort-ny.html | s4 | Onshape | Lien présent dans le segment |
| 17 | sequence_3e_C7_capteur-confort-ny.html | vs2 | Vittascience | Lien présent dans le segment |
| 18 | sequence_4e_C9_jardin-programme.html | s2 | Vittascience | Écart confirmé, correction dans le lot |
| 19 | sequence_4e_C9_jardin-programme.html | edpy-a3 | Vittascience | Lien présent dans le segment |
| 20 | sequence_5e_C9.1-C9.3_boite_etiquetee.html | s2 | Vittascience | Écart confirmé, correction dans le lot |
| 21 | sequence_5e_C9.1-C9.3_boite_etiquetee.html | vs1 | Vittascience | Lien présent dans le segment |
| 22 | sequence_5e_C9.1-C9.3_boite_etiquetee.html | vs2 | Vittascience | Lien présent dans le segment |
| 23 | sequence_5e_C9.1-C9.3_boite_etiquetee.html | vs3 | Vittascience | Lien présent dans le segment |
| 24 | sequence_3e_C9.2-C8.3_station_3_interaction.html | bancCard | Vittascience | Lien présent dans le segment |
| 25 | sequence_3e_C9.2-C8.3_station_3_interaction.html | gestes-palier4 | Vittascience | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 26 | sequence_3e_C9.2-C8.3_station_3_interaction.html | methode-vitta-palier4 | Vittascience | Écart confirmé, correction dans le lot |
| 27 | sequence_3e_C9.2-C8.3_station_4_recette.html | bancCard | Vittascience | Lien présent dans le segment |
| 28 | sequence_3e_C9.2-C8.3_station_2_programmer.html | bancCard | Vittascience | Lien présent dans le segment |
| 29 | sequence_3e_C9.2-C8.3_station_2_programmer.html | vitta-embed | Vittascience | Lien présent dans le segment |
| 30 | sequence_3e_C9.2-C8.3_station_2_programmer.html | vitta-embed | Vittascience | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 31 | sequence_3e_C9.2-C8.3_station_2_programmer.html | act3-suite | Vittascience | Écart confirmé, correction dans le lot |
| 32 | sequence_3e_C9.2-C8.3_station_2_programmer.html | act3-suite | Vittascience | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 33 | sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html | bancCard | Vittascience | Lien présent dans le segment |
| 34 | sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html | vitta-embed | Vittascience | Lien présent dans le segment |
| 35 | sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html | vitta-embed | Vittascience | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 36 | sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html | act3-suite | Vittascience | Écart confirmé, correction dans le lot |
| 37 | sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html | act3-suite | Vittascience | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 38 | sequence_3e_C9.1_variables_types_systemes.html | s2 | Vittascience | Écart confirmé, correction dans le lot |
| 39 | sequence_3e_C9.1_variables_types_systemes.html | vs1 | Vittascience | Lien présent dans le segment |
| 40 | sequence_3e_C9.1_variables_types_systemes.html | vs2 | Vittascience | Lien présent dans le segment |
| 41 | sequence_3e_C9.1_variables_types_systemes.html | vs3 | Vittascience | Lien présent dans le segment |
| 42 | sequence_3e_C9.1_variables_types_systemes.html | vs4 | Vittascience | Lien présent dans le segment |
| 43 | tp_mbot2_python.html | gestes | mBlock | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 44 | tp_mbot2_python.html | gestes | Vittascience | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 45 | tp_mbot2_python.html | gestes | Vittascience | Lien présent dans le segment |
| 46 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | s2 | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 47 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | s2 | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 48 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | modele-energie | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 49 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | gestes-drawio | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 50 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | s2 | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 51 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | guide-drawio | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 52 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | guide-drawio | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 53 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | guide-drawio | diagrams.net | Écart confirmé, correction dans le lot |
| 54 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | guide-drawio | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 55 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | guide-drawio | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 56 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | s3 | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 57 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | s4 | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 58 | sequence_4e_C4.1-C4.2-C4.4_book-train.html | methode-drawio-exporter | draw.io | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 59 | sequence_4e_C4.1-C4.9_jardin_connecte.html | act4 | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 60 | sequence_4e_C4.1-C4.9_jardin_connecte.html | methode-ipconfig-ping | Packet Tracer | Lien présent dans le segment |
| 61 | sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html | seance2 | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 62 | sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html | rp-act4 | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 63 | sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html | rp-act4 | Packet Tracer | Lien présent dans le segment |
| 64 | sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html | rp-act4 | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 65 | sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html | seance4 | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 66 | sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html | ouverture | Packet Tracer | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 67 | sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html | seance1 | Packet Tracer | Lien présent dans le segment |
| 68 | sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html | rp-act2 | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 69 | sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html | seance2 | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 70 | sequence_5e_C4.1-C4.8_lampadaire_intelligent.html | sc-telemetry | Pix | Étape suivante, mention, renvoi interne ou lien dans bloc voisin (pas une ouverture autonome) |
| 71 | sequence_5e_C4.1-C4.8_lampadaire_intelligent.html | act5 | Packet Tracer | Lien présent dans le segment |
| 72 | sequence_5e_C4.1-C4.8_lampadaire_intelligent.html | act5 | Packet Tracer | Lien présent dans le segment |
| 73 | sequence_5e_C4.1-C4.8_lampadaire_intelligent.html | act6b | Packet Tracer | Lien présent dans le segment |
| 74 | sequence_5e_C4.1-C4.8_lampadaire_intelligent.html | methode-ping-imprimante | Packet Tracer | Lien présent dans le segment |
| 75 | sequence_3e_C4.7-C4.8_internet_sainte_luce.html | ouverture | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 76 | sequence_3e_C4.7-C4.8_internet_sainte_luce.html | act1 | Packet Tracer | Lien présent dans le segment |
| 77 | sequence_3e_C4.7-C4.8_internet_sainte_luce.html | methode-ping-station | Packet Tracer | Lien présent dans le segment |
| 78 | sequence_3e_C4.7-C4.8_pont_numerique_packet_tracer.html | seance2 | Packet Tracer | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 79 | sequence_3e_C4.7-C4.8_pont_numerique_packet_tracer.html | seance3 | Packet Tracer | Lien présent dans le segment |
| 80 | sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html | methode-min-max | LibreOffice Calc | Écart confirmé, correction dans le lot |
| 81 | activite_crcn_donnees_freinage_5e_C1.2.html |  | LibreOffice Calc | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |
| 82 | activite_crcn_donnees_freinage_5e_C1.2.html | methode-ouvrir-csv | LibreOffice Calc | Écart confirmé, correction dans le lot |
| 83 | sequence_3e_C1.1-C1.4_tsinghua_feux.html | rp-act2 | LibreOffice Calc | Logiciel installé ou fichier voisin déjà fourni ; vérifier contexte d’ouverture, ne pas inventer d’URL |

Cas locaux : les méthodes Filius et Packet Tracer commencent par un geste dans le logiciel installé ou par le fichier .pkt déjà donné ; les montages terminés restent **après** la prédiction, pas au premier geste. Le TP mBot2 ouvre mBlock localement, et dispose déjà du lien CyberPi pour Vittascience. Les fichiers de données dans une fiche d’activité repliée sont une piste de contrôle de co-présence en Mission, distincte du lien de lancement du logiciel.
