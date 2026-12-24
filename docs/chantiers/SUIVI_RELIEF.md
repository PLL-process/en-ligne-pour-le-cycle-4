# Suivi des mots en relief — règle d'or n°398 (en essai)

Skill `mots-en-relief`, validé par Pascal le 24/12/2026 : peu de mots, quatre fonctions, une forme par fonction
(n notion · l lien logique · v vigilance · c consigne). Une séquence par PR ; la séquence garde son texte, mot pour mot.
Fichier engendré par `python3 _outils/relief/proposer_relief.py audit <les trois thèmes> --suivi docs/chantiers/SUIVI_RELIEF.md` :
ne pas corriger les chiffres à la main ; seule la colonne « État » se garde d'une génération à l'autre.

Lire une ligne : « à trier » = les gras du fil du texte qu'on peut reprendre à la main ; « à juger » = ceux pour qui
l'outil n'a pas de proposition (insistance, phrase entière) ; « reliefs » = ce qui est codé aujourd'hui dans la page.
Une séquence sans vocabulaire (`vocabulaire_<lot>.json`) attend le skill `lexique-sequence` : une notion ne s'ouvre
que sur une définition du lot.

**60 séquences — 0 avec un relief codé, 60 sans.**

| Thème | Séquence | À trier | dont à juger | Verbes de consigne | Vocabulaire (mots) | Reliefs codés | Écarts | État |
|---|---|---:|---:|---:|---:|---|---:|---|
| 1 | `sequence_3e_C1.1-C1.4_tsinghua_feux.html` | 121 | 46 | 8 | 106 | — | 0 | à faire |
| 1 | `sequence-numerique-societe-economie-environnement-sante.html` | 152 | 75 | 21 | 12 | — | 0 | à faire |
| 1 | `sequence_4e_C1.1-C1.3_tsinghua_feux.html` | 233 | 80 | 10 | 93 | — | 0 | à faire |
| 1 | `sequence-cybersecurite-protection-donnees.html` | 63 | 25 | 6 | 8 | — | 0 | à faire |
| 1 | `sequence_5e_C2_shenzhen_station_velos.html` | 235 | 88 | 14 | 27 | — | 0 | à faire |
| 1 | `sequence_3e_C2_pekin_borne.html` | 138 | 59 | 4 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 1 | `sequence_3e_C3.1-C3.4_shenzhen.html` | 203 | 73 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 1 | `sequence_4e_C2_hangzhou_borne.html` | 242 | 111 | 7 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) ; tenue le 24/12 par la session « animations » (#1564) |
| 1 | `sequence_4e_C3.1-C3.3_hangzhou.html` | 123 | 49 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 1 | `sequence_5e_C1.1-C1.6_chengdu_air.html` | 172 | 70 | 8 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 1 | `sequence_5e_C1.2_sainte_luce_freinage.html` | 202 | 99 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 1 | `sequence_C1.3-C1.4_SI_gestion_donnees.html` | 61 | 24 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 1 | `sequence_5e_C1.5-C1.6_le-compte-du-club.html` | 59 | 23 | 4 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 1 | `sequence_5e_C3.1-C3.4_shanghai.html` | 141 | 56 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) ; tenue le 24/12 par la session « animations » (bloc du film) |
| 2 | `sequence_3e_C4.7-C4.8_internet_sainte_luce.html` | 61 | 31 | 11 | 8 | — | 0 | à faire |
| 2 | `sequence_3e_C6.1-C6.3_programmer_alerte.html` | 73 | 31 | 15 | 15 | — | 0 | à faire |
| 2 | `sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html` | 128 | 69 | 12 | 8 | — | 0 | à faire |
| 2 | `sequence_3e_C4.1-C4.2_energie_station.html` | 38 | 8 | 4 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html` | 110 | 44 | 13 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_3e_C4.7-C4.8_pont_numerique_packet_tracer.html` | 82 | 34 | 4 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_3e_C5.1-C5.4_sos_station_reparer.html` | 63 | 27 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_3e_C6.2_auto_test_station.html` | 53 | 36 | 10 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_4e_C4.1-C4.9_jardin_connecte.html` | 127 | 56 | 8 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_4e_C4.1-C4.2-C4.4_book-train.html` | 138 | 48 | 20 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) ; tenue le 24/12 par la session « animations » (#1564) |
| 2 | `sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html` | 112 | 49 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_4e_C5.1-C5.3_depanner_jardin.html` | 20 | 6 | 4 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_4e_C6.1-C6.3_ajuster_programme_jardin.html` | 49 | 21 | 4 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence-jardin-connecte-arrosage-automatique.html` | 104 | 26 | 14 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_5e_C4.1-C4.8_lampadaire_intelligent.html` | 194 | 81 | 16 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_5e_C5.1-C5.3_depanner_lampadaire.html` | 38 | 12 | 12 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 2 | `sequence_5e_C6.1-C6.3_programmer_lampadaire.html` | 34 | 13 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 3 | `sequence_3e_C7_capteur-confort-ny.html` | 227 | 90 | 6 | 30 | — | 0 | à faire |
| 3 | `sequence_3e_C7.3_boitier-de-la-station.html` | 102 | 29 | 6 | 21 | — | 0 | à faire |
| 3 | `sequence_3e_C7.4_energie-de-la-station.html` | 47 | 17 | 5 | 22 | — | 0 | à faire |
| 3 | `sequence_3e_C7.5_station-a-equiper.html` | 66 | 25 | 6 | 26 | — | 0 | à faire |
| 3 | `sequence_3e_C7.7_produire-le-boitier.html` | 85 | 40 | 7 | 25 | — | 0 | à faire |
| 3 | `sequence_3e_C7.8_deux-stations.html` | 38 | 20 | 5 | 23 | — | 0 | à faire |
| 3 | `sequence_3e_C8.2_mat-de-la-station.html` | 72 | 21 | 7 | 18 | — | 0 | à faire |
| 3 | `sequence_3e_C9.1_variables_types_systemes.html` | 65 | 3 | 17 | 59 | — | 0 | pilote du thème 3 : PR ouverte le 24/12 |
| 3 | `sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html` | 0 | 0 | 0 | 34 | — | 0 | page engendrée : se reprend à la source |
| 3 | `sequence_3e_C9.2-C8.3_station_2_programmer.html` | 0 | 0 | 0 | 34 | — | 0 | page engendrée : se reprend à la source |
| 3 | `sequence_3e_C9.2-C8.3_station_3_interaction.html` | 0 | 0 | 0 | 34 | — | 0 | page engendrée : se reprend à la source |
| 3 | `sequence_3e_C9.2-C8.3_station_4_recette.html` | 0 | 0 | 0 | 34 | — | 0 | page engendrée : se reprend à la source |
| 3 | `sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html` | 411 | 143 | 23 | 34 | — | 0 | à faire |
| 3 | `sequence_4e_C7_jardin-conception.html` | 96 | 39 | 2 | 32 | — | 0 | à faire |
| 3 | `sequence_4e_C7.3_bac-du-jardin.html` | 76 | 30 | 2 | 19 | — | 0 | à faire |
| 3 | `sequence_4e_C7.4_energie-du-jardin.html` | 76 | 30 | 2 | 24 | — | 0 | à faire |
| 3 | `sequence_4e_C7.5_jardin-incomplet.html` | 73 | 25 | 2 | 27 | — | 0 | à faire |
| 3 | `sequence_4e_C7.7_support-du-capteur.html` | 46 | 19 | 2 | 22 | — | 0 | à faire |
| 3 | `sequence_4e_C7.8_le-jardin-publie.html` | 33 | 17 | 3 | 21 | — | 0 | à faire |
| 3 | `sequence_4e_C8_jardin-validation.html` | 172 | 48 | 6 | 30 | — | 0 | à faire |
| 3 | `sequence_4e_C9_jardin-programme.html` | 322 | 98 | 17 | 54 | — | 1 | à faire |
| 3 | `sequence_5e_C7_mini-projet-objet.html` | 82 | 18 | 4 | 24 | — | 0 | à faire |
| 3 | `sequence_5e_C7.3_banc-de-la-cour.html` | 46 | 18 | 2 | 18 | — | 0 | à faire |
| 3 | `sequence_5e_C7.4_indicateur-du-hall.html` | 47 | 13 | 3 | 23 | — | 0 | à faire |
| 3 | `sequence_5e_C7.5_eclairage-du-preau.html` | 37 | 14 | 2 | 19 | — | 0 | à faire |
| 3 | `sequence_5e_C8.2_patere-du-hall.html` | 30 | 14 | 3 | 16 | — | 0 | à faire |
| 3 | `sequence_5e_C9.1-C9.3_boite_etiquetee.html` | 58 | 6 | 11 | 38 | — | 0 | à faire |
| 3 | `sequence_3e_C8.1_mat-de-la-station.html` | 96 | 25 | 6 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
| 3 | `sequence_5e_C8.1_patere-du-hall.html` | 40 | 20 | 2 | — | — | 0 | attend son vocabulaire (`lexique-sequence`) |
