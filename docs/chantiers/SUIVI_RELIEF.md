# Suivi des mots en relief — règle d'or n°398 (en essai)

Skill `mots-en-relief`, validé par Pascal le 24/12/2026 : peu de mots, quatre fonctions, une forme par fonction
(n notion · l lien logique · v vigilance · c consigne). Une séquence par PR ; la séquence garde son texte, mot pour mot.
Fichier engendré par `python3 _outils/relief/proposer_relief.py audit <les trois thèmes> --suivi docs/chantiers/SUIVI_RELIEF.md` :
ne pas corriger les chiffres à la main ; seule la colonne « État » se garde d'une génération à l'autre.

Lire une ligne : « à trier » = les gras du fil du texte qu'on peut reprendre à la main ; « à juger » = ceux pour qui
l'outil n'a pas de proposition (insistance, phrase entière) ; « reliefs » = ce qui est codé aujourd'hui dans la page.
Une séquence sans vocabulaire (`vocabulaire_<lot>.json`) attend le skill `lexique-sequence` : une notion ne s'ouvre
que sur une définition du lot.

**60 séquences — 56 avec un relief codé, 4 sans.**

| Thème | Séquence | À trier | dont à juger | Verbes de consigne | Vocabulaire (mots) | Reliefs codés | Écarts | État |
|---|---|---:|---:|---:|---:|---|---:|---|
| 1 | `sequence_3e_C1.1-C1.4_tsinghua_feux.html` | 110 | 38 | 0 | 106 | n 11 · l 1 · v 7 · c 8 | 0 | fait le 24/12 (#1576) — pilote du thème 1 ; consignes d'activité à coder à la main |
| 1 | `sequence-numerique-societe-economie-environnement-sante.html` | 151 | 75 | 0 | 12 | n 1 · l 0 · v 2 · c 21 | 0 | fait le 24/12 (#1603) — vague ; 75 gras à juger à la main |
| 1 | `sequence_4e_C1.1-C1.3_tsinghua_feux.html` | 227 | 74 | 0 | 93 | n 15 · l 1 · v 2 · c 10 | 0 | fait le 24/12 (#1586) — vague ; 74 gras à juger à la main |
| 1 | `sequence-cybersecurite-protection-donnees.html` | 59 | 21 | 0 | 8 | n 0 · l 0 · v 3 · c 6 | 0 | fait le 24/12 (#1587) — vague ; 21 gras à juger à la main |
| 1 | `sequence_5e_C2_shenzhen_station_velos.html` | 225 | 86 | 0 | 27 | n 20 · l 0 · v 4 · c 14 | 0 | fait le 24/12 (#1604) — vague ; 86 gras à juger à la main |
| 1 | `sequence_5e_C3.1-C3.4_shanghai.html` | 91 | 33 | 3 | 23 | n 20 · l 7 · v 10 · c 22 | 0 | fait le 24/12 par la session « animations » (#1580), trié à la main |
| 1 | `sequence_3e_C2_pekin_borne.html` | 137 | 56 | 0 | — | n 0 · l 2 · v 0 · c 4 | 0 | fait le 24/12 (#1594) — vague ; 56 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_3e_C3.1-C3.4_shenzhen.html` | 202 | 71 | 0 | — | n 1 · l 0 · v 3 · c 6 | 0 | fait le 24/12 (#1605) — vague ; 71 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_4e_C2_hangzhou_borne.html` | 240 | 105 | 0 | — | n 0 · l 1 · v 2 · c 7 | 0 | fait le 24/12 (#1595) — vague ; 105 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_4e_C3.1-C3.3_hangzhou.html` | 122 | 47 | 0 | — | n 0 · l 1 · v 5 · c 6 | 0 | fait le 24/12 (#1608) — vague ; 47 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_5e_C1.1-C1.6_chengdu_air.html` | 171 | 64 | 0 | — | n 0 · l 0 · v 2 · c 8 | 0 | fait le 24/12 (#1588) — vague ; 64 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_5e_C1.2_sainte_luce_freinage.html` | 202 | 99 | 0 | — | n 0 · l 0 · v 2 · c 6 | 0 | fait le 24/12 (#1591) — vague ; 99 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_C1.3-C1.4_SI_gestion_donnees.html` | 60 | 21 | 0 | — | n 0 · l 0 · v 2 · c 6 | 0 | fait le 24/12 (#1592) — vague ; 21 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_5e_C1.5-C1.6_le-compte-du-club.html` | 58 | 21 | 0 | — | n 0 · l 0 · v 0 · c 4 | 0 | fait le 24/12 (#1593) — vague ; 21 gras à juger à la main ; notions après `lexique-sequence` |
| 2 | `sequence_3e_C4.1-C4.2_energie_station.html` | 37 | 7 | 0 | 31 | n 15 · l 0 · v 0 · c 4 | 0 | fait le 24/12 (#1606) — vague ; 8 gras à juger à la main ; vocabulaire et notions le 24/12 (#1656) |
| 2 | `sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html` | 106 | 29 | 0 | 40 | n 14 · l 0 · v 0 · c 13 | 0 | fait le 24/12 (#1637) — vague, après la session des films ; 44 gras à juger à la main ; vocabulaire et notions le 24/12 (#1657) |
| 2 | `sequence_3e_C4.7-C4.8_internet_sainte_luce.html` | 60 | 29 | 0 | 8 | n 0 · l 0 · v 2 · c 11 | 0 | fait le 24/12 (#1589) — vague ; 29 gras à juger à la main |
| 2 | `sequence_3e_C4.7-C4.8_pont_numerique_packet_tracer.html` | 74 | 21 | 0 | 24 | n 11 · l 0 · v 2 · c 4 | 0 | fait le 24/12 (#1607) — vague ; 31 gras à juger à la main ; vocabulaire et notions le 24/12 (#1660) |
| 2 | `sequence_3e_C5.1-C5.4_sos_station_reparer.html` | 60 | 17 | 0 | 31 | n 11 · l 0 · v 0 · c 6 | 0 | fait le 24/12 (#1639) — vague, après la session des films ; 27 gras à juger à la main ; vocabulaire et notions le 24/12 (#1655) |
| 2 | `sequence_3e_C6.1-C6.3_programmer_alerte.html` | 61 | 20 | 0 | 18 | n 15 · l 0 · v 6 · c 17 | 0 | fait le 24/12 (#1574) — pilote du thème 2 ; 8 notions restent en gras faute de définition (rapport du lot) |
| 2 | `sequence_3e_C6.2_auto_test_station.html` | 49 | 29 | 0 | 17 | n 11 · l 0 · v 3 · c 10 | 0 | fait le 24/12 (#1609) — vague ; 35 gras à juger à la main ; vocabulaire et notions le 24/12 (#1658) |
| 2 | `sequence_4e_C4.1-C4.9_jardin_connecte.html` | 122 | 37 | 0 | 69 | n 19 · l 0 · v 0 · c 8 | 0 | fait le 24/12 (#1638) — vague, après la session des films ; 54 gras à juger à la main ; vocabulaire et notions le 24/12 (#1651) |
| 2 | `sequence_4e_C4.1-C4.2-C4.4_book-train.html` | 135 | 42 | 0 | 20 | n 8 · l 0 · v 1 · c 20 | 0 | fait le 24/12 (#1634) — vague ; 45 gras à juger à la main ; vocabulaire et notions le 24/12 (#1659) |
| 2 | `sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html` | 108 | 45 | 0 | 20 | n 8 · l 0 · v 1 · c 6 | 0 | fait le 24/12 (#1590) — vague ; 48 gras à juger à la main ; vocabulaire et notions le 24/12 (#1661) |
| 2 | `sequence_4e_C5.1-C5.3_depanner_jardin.html` | 20 | 6 | 0 | 25 | n 7 · l 0 · v 1 · c 4 | 0 | fait le 24/12 (#1598) — vague ; 6 gras à juger à la main ; vocabulaire et notions le 24/12 (#1648) |
| 2 | `sequence_4e_C6.1-C6.3_ajuster_programme_jardin.html` | 49 | 20 | 0 | 30 | n 9 · l 0 · v 0 · c 4 | 0 | fait le 24/12 (#1600) — vague ; 20 gras à juger à la main ; vocabulaire et notions le 24/12 (#1649) |
| 2 | `sequence-jardin-connecte-arrosage-automatique.html` | 102 | 20 | 0 | 44 | n 7 · l 0 · v 0 · c 14 | 0 | fait le 24/12 (#1601) — vague ; 25 gras à juger à la main ; vocabulaire et notions le 24/12 (#1650) |
| 2 | `sequence_5e_C4.1-C4.8_lampadaire_intelligent.html` | 150 | 20 | 0 | 56 | n 23 · l 0 · v 4 · c 18 | 0 | fait le 24/12 (#1596) — vague ; vocabulaire et notions le 24/12 (#1647) ; gras triés à la main le 24/12 (#1666) |
| 2 | `sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html` | 127 | 67 | 0 | 8 | n 0 · l 0 · v 1 · c 12 | 0 | fait le 24/12 (#1597) — vague ; 67 gras à juger à la main |
| 2 | `sequence_5e_C5.1-C5.3_depanner_lampadaire.html` | 30 | 2 | 0 | 26 | n 6 · l 0 · v 4 · c 13 | 0 | fait le 24/12 (#1599) — vague ; vocabulaire et notions le 24/12 (#1645) ; gras triés à la main le 24/12 (#1664) |
| 2 | `sequence_5e_C6.1-C6.3_programmer_lampadaire.html` | 24 | 4 | 0 | 32 | n 11 · l 0 · v 0 · c 6 | 0 | fait le 24/12 (#1602) — vague ; vocabulaire et notions le 24/12 (#1646) ; gras triés à la main le 24/12 (#1665) |
| 3 | `sequence_3e_C7_capteur-confort-ny.html` | 217 | 90 | 0 | 30 | n 21 · l 0 · v 2 · c 6 | 0 | fait le 24/12 (#1622) — vague ; 90 gras à juger à la main |
| 3 | `sequence_3e_C7.3_boitier-de-la-station.html` | 100 | 29 | 0 | 21 | n 2 · l 0 · v 0 · c 6 | 0 | fait le 24/12 (#1610) — vague ; 29 gras à juger à la main |
| 3 | `sequence_3e_C7.4_energie-de-la-station.html` | 47 | 17 | 0 | 22 | n 4 · l 1 · v 1 · c 5 | 0 | fait le 24/12 (#1611) — vague ; 17 gras à juger à la main |
| 3 | `sequence_3e_C7.5_station-a-equiper.html` | 64 | 25 | 0 | 26 | n 2 · l 0 · v 0 · c 6 | 0 | fait le 24/12 (#1612) — vague ; 25 gras à juger à la main |
| 3 | `sequence_3e_C7.7_produire-le-boitier.html` | 83 | 40 | 0 | 25 | n 2 · l 0 · v 0 · c 7 | 0 | fait le 24/12 (#1631) — vague ; 40 gras à juger à la main |
| 3 | `sequence_3e_C7.8_deux-stations.html` | 38 | 18 | 0 | 23 | n 4 · l 0 · v 2 · c 5 | 0 | fait le 24/12 (#1623) — vague ; 18 gras à juger à la main |
| 3 | `sequence_3e_C8.2_mat-de-la-station.html` | 71 | 21 | 0 | 18 | n 8 · l 1 · v 3 · c 7 | 0 | fait le 24/12 (#1628) — vague ; 21 gras à juger à la main |
| 3 | `sequence_3e_C9.1_variables_types_systemes.html` | 58 | 0 | 0 | 59 | n 18 · l 0 · v 6 · c 19 | 0 | fait le 24/12 (#1572) — pilote du thème 3 ; à voir en classe |
| 3 | `sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html` | 0 | 0 | 0 | 34 | — | 0 | page engendrée : se reprend à la source |
| 3 | `sequence_3e_C9.2-C8.3_station_2_programmer.html` | 0 | 0 | 0 | 34 | — | 0 | page engendrée : se reprend à la source |
| 3 | `sequence_3e_C9.2-C8.3_station_3_interaction.html` | 0 | 0 | 0 | 34 | — | 0 | page engendrée : se reprend à la source |
| 3 | `sequence_3e_C9.2-C8.3_station_4_recette.html` | 0 | 0 | 0 | 34 | — | 0 | page engendrée : se reprend à la source |
| 3 | `sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html` | 403 | 139 | 0 | 34 | n 20 · l 2 · v 6 · c 23 | 0 | fait le 24/12 (#1620) — vague ; 139 gras à juger à la main |
| 3 | `sequence_4e_C7_jardin-conception.html` | 86 | 39 | 0 | 32 | n 17 · l 0 · v 1 · c 2 | 0 | fait le 24/12 (#1624) — vague ; 39 gras à juger à la main |
| 3 | `sequence_4e_C7.3_bac-du-jardin.html` | 74 | 28 | 0 | 19 | n 3 · l 0 · v 0 · c 2 | 0 | fait le 24/12 (#1613) — vague ; 28 gras à juger à la main |
| 3 | `sequence_4e_C7.4_energie-du-jardin.html` | 74 | 29 | 0 | 24 | n 7 · l 1 · v 4 · c 2 | 0 | fait le 24/12 (#1614) — vague ; 29 gras à juger à la main |
| 3 | `sequence_4e_C7.5_jardin-incomplet.html` | 72 | 25 | 0 | 27 | n 2 · l 0 · v 0 · c 2 | 0 | fait le 24/12 (#1615) — vague ; 25 gras à juger à la main |
| 3 | `sequence_4e_C7.7_support-du-capteur.html` | 43 | 19 | 0 | 22 | n 3 · l 0 · v 0 · c 2 | 0 | fait le 24/12 (#1632) — vague ; 19 gras à juger à la main |
| 3 | `sequence_4e_C7.8_le-jardin-publie.html` | 32 | 15 | 0 | 21 | n 6 · l 0 · v 1 · c 3 | 0 | fait le 24/12 (#1616) — vague ; 15 gras à juger à la main |
| 3 | `sequence_4e_C8_jardin-validation.html` | 169 | 48 | 0 | 30 | n 11 · l 0 · v 2 · c 6 | 0 | fait le 24/12 (#1629) — vague ; 48 gras à juger à la main |
| 3 | `sequence_4e_C9_jardin-programme.html` | 315 | 95 | 0 | 54 | n 18 · l 0 · v 4 · c 17 | 0 | fait le 24/12 (#1630) — vague ; 95 gras à juger à la main |
| 3 | `sequence_5e_C7_mini-projet-objet.html` | 78 | 18 | 0 | 24 | n 7 · l 0 · v 0 · c 4 | 0 | fait le 24/12 (#1625) — vague ; 18 gras à juger à la main |
| 3 | `sequence_5e_C7.3_banc-de-la-cour.html` | 43 | 17 | 0 | 18 | n 2 · l 0 · v 0 · c 2 | 0 | fait le 24/12 (#1633) — vague ; 17 gras à juger à la main |
| 3 | `sequence_5e_C7.4_indicateur-du-hall.html` | 46 | 13 | 0 | 23 | n 3 · l 0 · v 2 · c 3 | 0 | fait le 24/12 (#1617) — vague ; 13 gras à juger à la main |
| 3 | `sequence_5e_C7.5_eclairage-du-preau.html` | 35 | 14 | 0 | 19 | n 2 · l 0 · v 0 · c 2 | 0 | fait le 24/12 (#1626) — vague ; 14 gras à juger à la main |
| 3 | `sequence_5e_C8.2_patere-du-hall.html` | 29 | 14 | 0 | 16 | n 4 · l 0 · v 1 · c 3 | 0 | fait le 24/12 (#1619) — vague ; 14 gras à juger à la main |
| 3 | `sequence_5e_C9.1-C9.3_boite_etiquetee.html` | 57 | 5 | 0 | 38 | n 11 · l 0 · v 1 · c 11 | 0 | fait le 24/12 (#1621) — vague ; 5 gras à juger à la main |
| 3 | `sequence_3e_C8.1_mat-de-la-station.html` | 96 | 24 | 0 | — | n 0 · l 0 · v 3 · c 6 | 0 | fait le 24/12 (#1627) — vague ; 24 gras à juger à la main ; notions après `lexique-sequence` |
| 3 | `sequence_5e_C8.1_patere-du-hall.html` | 40 | 20 | 0 | — | n 0 · l 0 · v 2 · c 2 | 0 | fait le 24/12 (#1618) — vague ; 20 gras à juger à la main ; notions après `lexique-sequence` |
