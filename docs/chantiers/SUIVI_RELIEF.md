# Suivi des mots en relief — règle d'or n°398 (en essai)

Skill `mots-en-relief`, validé par Pascal le 24/12/2026 : peu de mots, quatre fonctions, une forme par fonction
(n notion · l lien logique · v vigilance · c consigne). Une séquence par PR ; la séquence garde son texte, mot pour mot.
Fichier engendré par `python3 _outils/relief/proposer_relief.py audit <les trois thèmes> --suivi docs/chantiers/SUIVI_RELIEF.md` :
ne pas corriger les chiffres à la main ; seule la colonne « État » se garde d'une génération à l'autre.

Lire une ligne : « à trier » = les gras du fil du texte qu'on peut reprendre à la main ; « à juger » = ceux pour qui
l'outil n'a pas de proposition (insistance, phrase entière) ; « reliefs » = ce qui est codé aujourd'hui dans la page.
Une séquence sans vocabulaire (`vocabulaire_<lot>.json`) attend le skill `lexique-sequence` : une notion ne s'ouvre
que sur une définition du lot.

**60 séquences — 60 avec un relief codé, 0 sans.**

| Thème | Séquence | À trier | dont à juger | Verbes de consigne | Vocabulaire (mots) | Reliefs codés | Écarts | État |
|---|---|---:|---:|---:|---:|---|---:|---|
| 1 | `sequence_3e_C1.1-C1.4_tsinghua_feux.html` | 109 | 37 | 0 | 110 | n 11 · l 1 · v 7 · c 8 | 0 | fait le 24/12 (#1576) — pilote du thème 1 ; consignes d'activité à coder à la main |
| 1 | `sequence-numerique-societe-economie-environnement-sante.html` | 144 | 68 | 0 | 16 | n 1 · l 0 · v 4 · c 22 | 0 | fait le 24/12 (#1603) — vague ; 75 gras à juger à la main |
| 1 | `sequence_4e_C1.1-C1.3_tsinghua_feux.html` | 217 | 68 | 0 | 95 | n 16 · l 1 · v 3 · c 11 | 0 | fait le 24/12 (#1586) — vague ; 74 gras à juger à la main |
| 1 | `sequence-cybersecurite-protection-donnees.html` | 55 | 17 | 0 | 12 | n 0 · l 0 · v 4 · c 6 | 0 | fait le 24/12 (#1587) — vague ; 21 gras à juger à la main |
| 1 | `sequence_5e_C2_shenzhen_station_velos.html` | 215 | 84 | 3 | 31 | n 22 · l 0 · v 4 · c 19 | 0 | fait le 24/12 (#1604) — vague ; 86 gras à juger à la main |
| 1 | `sequence_5e_C3.1-C3.4_shanghai.html` | 91 | 33 | 3 | 27 | n 20 · l 7 · v 10 · c 22 | 0 | fait le 24/12 par la session « animations » (#1580), trié à la main |
| 1 | `sequence_3e_C2_pekin_borne.html` | 132 | 54 | 0 | — | n 0 · l 2 · v 2 · c 4 | 0 | fait le 24/12 (#1594) — vague ; 56 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_3e_C3.1-C3.4_shenzhen.html` | 194 | 67 | 1 | — | n 1 · l 0 · v 6 · c 7 | 0 | fait le 24/12 (#1605) — vague ; 71 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_4e_C2_hangzhou_borne.html` | 225 | 96 | 2 | — | n 0 · l 1 · v 4 · c 8 | 0 | fait le 24/12 (#1595) — vague ; 105 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_4e_C3.1-C3.3_hangzhou.html` | 117 | 43 | 1 | — | n 0 · l 1 · v 5 · c 6 | 0 | fait le 24/12 (#1608) — vague ; 47 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_5e_C1.1-C1.6_chengdu_air.html` | 166 | 60 | 0 | — | n 0 · l 0 · v 2 · c 8 | 0 | fait le 24/12 (#1588) — vague ; 64 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_5e_C1.2_sainte_luce_freinage.html` | 183 | 80 | 0 | — | n 0 · l 0 · v 6 · c 8 | 0 | fait le 24/12 (#1591) — vague ; 99 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_C1.3-C1.4_SI_gestion_donnees.html` | 59 | 20 | 0 | — | n 0 · l 0 · v 2 · c 6 | 0 | fait le 24/12 (#1592) — vague ; 21 gras à juger à la main ; notions après `lexique-sequence` |
| 1 | `sequence_5e_C1.5-C1.6_le-compte-du-club.html` | 48 | 11 | 0 | — | n 0 · l 0 · v 2 · c 4 | 0 | fait le 24/12 (#1593) — vague ; 21 gras à juger à la main ; notions après `lexique-sequence` |
| 2 | `sequence_3e_C4.1-C4.2_energie_station.html` | 30 | 1 | 0 | 35 | n 15 · l 0 · v 1 · c 5 | 0 | fait le 24/12 (#1606) — vague ; 8 gras à juger à la main ; vocabulaire et notions le 24/12 (#1656) |
| 2 | `sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html` | 91 | 18 | 0 | 44 | n 14 · l 0 · v 1 · c 13 | 0 | fait le 24/12 (#1637) — vague, après la session des films ; 44 gras à juger à la main ; vocabulaire et notions le 24/12 (#1657) |
| 2 | `sequence_3e_C4.7-C4.8_internet_sainte_luce.html` | 53 | 22 | 0 | 12 | n 0 · l 0 · v 3 · c 11 | 0 | fait le 24/12 (#1589) — vague ; 29 gras à juger à la main |
| 2 | `sequence_3e_C4.7-C4.8_pont_numerique_packet_tracer.html` | 65 | 14 | 0 | 28 | n 12 · l 0 · v 3 · c 4 | 0 | fait le 24/12 (#1607) — vague ; 31 gras à juger à la main ; vocabulaire et notions le 24/12 (#1660) |
| 2 | `sequence_3e_C5.1-C5.4_sos_station_reparer.html` | 40 | 3 | 0 | 35 | n 13 · l 0 · v 4 · c 6 | 0 | fait le 24/12 (#1639) — vague, après la session des films ; 27 gras à juger à la main ; vocabulaire et notions le 24/12 (#1655) |
| 2 | `sequence_3e_C6.1-C6.3_programmer_alerte.html` | 52 | 13 | 0 | 22 | n 18 · l 0 · v 6 · c 17 | 0 | fait le 24/12 (#1574) — pilote du thème 2 ; 8 notions restent en gras faute de définition (rapport du lot) |
| 2 | `sequence_3e_C6.2_auto_test_station.html` | 36 | 17 | 0 | 21 | n 11 · l 0 · v 6 · c 10 | 0 | fait le 24/12 (#1609) — vague ; 35 gras à juger à la main ; vocabulaire et notions le 24/12 (#1658) |
| 2 | `sequence_4e_C4.1-C4.9_jardin_connecte.html` | 103 | 22 | 0 | 73 | n 20 · l 0 · v 4 · c 9 | 0 | fait le 24/12 (#1638) — vague, après la session des films ; 54 gras à juger à la main ; vocabulaire et notions le 24/12 (#1651) |
| 2 | `sequence_4e_C4.1-C4.2-C4.4_book-train.html` | 119 | 27 | 0 | 24 | n 8 · l 0 · v 2 · c 21 | 0 | fait le 24/12 (#1634) — vague ; 45 gras à juger à la main ; vocabulaire et notions le 24/12 (#1659) |
| 2 | `sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html` | 90 | 29 | 0 | 24 | n 8 · l 0 · v 3 · c 8 | 0 | fait le 24/12 (#1590) — vague ; 48 gras à juger à la main ; vocabulaire et notions le 24/12 (#1661) |
| 2 | `sequence_4e_C5.1-C5.3_depanner_jardin.html` | 17 | 3 | 0 | 29 | n 7 · l 0 · v 2 · c 4 | 0 | fait le 24/12 (#1598) — vague ; 6 gras à juger à la main ; vocabulaire et notions le 24/12 (#1648) |
| 2 | `sequence_4e_C6.1-C6.3_ajuster_programme_jardin.html` | 39 | 10 | 0 | 35 | n 11 · l 0 · v 1 · c 5 | 0 | fait le 24/12 (#1600) — vague ; 20 gras à juger à la main ; vocabulaire et notions le 24/12 (#1649) |
| 2 | `sequence-jardin-connecte-arrosage-automatique.html` | 92 | 9 | 0 | 49 | n 8 · l 0 · v 2 · c 18 | 0 | fait le 24/12 (#1601) — vague ; 25 gras à juger à la main ; vocabulaire et notions le 24/12 (#1650) |
| 2 | `sequence_5e_C4.1-C4.8_lampadaire_intelligent.html` | 150 | 20 | 0 | 60 | n 23 · l 0 · v 4 · c 18 | 0 | fait le 24/12 (#1596) — vague ; vocabulaire et notions le 24/12 (#1647) ; gras triés à la main le 24/12 (#1666) |
| 2 | `sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html` | 124 | 64 | 0 | 12 | n 0 · l 0 · v 2 · c 13 | 0 | fait le 24/12 (#1597) — vague ; 67 gras à juger à la main |
| 2 | `sequence_5e_C5.1-C5.3_depanner_lampadaire.html` | 30 | 2 | 0 | 30 | n 6 · l 0 · v 4 · c 13 | 0 | fait le 24/12 (#1599) — vague ; vocabulaire et notions le 24/12 (#1645) ; gras triés à la main le 24/12 (#1664) |
| 2 | `sequence_5e_C6.1-C6.3_programmer_lampadaire.html` | 24 | 4 | 0 | 36 | n 11 · l 0 · v 0 · c 6 | 0 | fait le 24/12 (#1602) — vague ; vocabulaire et notions le 24/12 (#1646) ; gras triés à la main le 24/12 (#1665) |
| 3 | `sequence_3e_C7_capteur-confort-ny.html` | 205 | 75 | 0 | 35 | n 23 · l 0 · v 4 · c 10 | 0 | fait le 24/12 (#1622) — vague ; 90 gras à juger à la main |
| 3 | `sequence_3e_C7.3_boitier-de-la-station.html` | 78 | 8 | 0 | 26 | n 3 · l 0 · v 4 · c 7 | 0 | fait le 24/12 (#1610) — vague ; 29 gras à juger à la main |
| 3 | `sequence_3e_C7.4_energie-de-la-station.html` | 32 | 2 | 0 | 26 | n 4 · l 1 · v 2 · c 6 | 0 | fait le 24/12 (#1611) — vague ; 17 gras à juger à la main |
| 3 | `sequence_3e_C7.5_station-a-equiper.html` | 49 | 9 | 0 | 31 | n 3 · l 0 · v 2 · c 7 | 0 | fait le 24/12 (#1612) — vague ; 25 gras à juger à la main |
| 3 | `sequence_3e_C7.7_produire-le-boitier.html` | 58 | 16 | 0 | 30 | n 3 · l 0 · v 5 · c 8 | 0 | fait le 24/12 (#1631) — vague ; 40 gras à juger à la main |
| 3 | `sequence_3e_C7.8_deux-stations.html` | 25 | 6 | 0 | 27 | n 4 · l 0 · v 3 · c 6 | 0 | fait le 24/12 (#1623) — vague ; 18 gras à juger à la main |
| 3 | `sequence_3e_C8.2_mat-de-la-station.html` | 58 | 7 | 0 | 23 | n 9 · l 1 · v 4 · c 8 | 0 | fait le 24/12 (#1628) — vague ; 21 gras à juger à la main |
| 3 | `sequence_3e_C9.1_variables_types_systemes.html` | 57 | 0 | 0 | 63 | n 18 · l 0 · v 6 · c 19 | 0 | fait le 24/12 (#1572) — pilote du thème 3 ; à voir en classe |
| 3 | `sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html` | 175 | 41 | 0 | 39 | n 9 · l 1 · v 4 · c 3 | 0 | fait le 24/12 : engendrée avec les reliefs de la page entière |
| 3 | `sequence_3e_C9.2-C8.3_station_2_programmer.html` | 137 | 38 | 0 | 39 | n 5 · l 1 · v 4 · c 7 | 0 | fait le 24/12 : engendrée avec les reliefs de la page entière |
| 3 | `sequence_3e_C9.2-C8.3_station_3_interaction.html` | 14 | 6 | 0 | 39 | n 3 · l 0 · v 0 · c 6 | 0 | fait le 24/12 : engendrée avec les reliefs de la page entière |
| 3 | `sequence_3e_C9.2-C8.3_station_4_recette.html` | 42 | 16 | 0 | 39 | n 6 · l 0 · v 1 · c 8 | 0 | fait le 24/12 : engendrée avec les reliefs de la page entière |
| 3 | `sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html` | 362 | 100 | 0 | 39 | n 23 · l 2 · v 9 · c 24 | 0 | fait le 24/12 (#1620) — vague ; 139 gras à juger à la main |
| 3 | `sequence_4e_C7_jardin-conception.html` | 72 | 24 | 0 | 37 | n 18 · l 0 · v 2 · c 4 | 0 | fait le 24/12 (#1624) — vague ; 39 gras à juger à la main |
| 3 | `sequence_4e_C7.3_bac-du-jardin.html` | 56 | 9 | 0 | 24 | n 4 · l 0 · v 1 · c 3 | 0 | fait le 24/12 (#1613) — vague ; 28 gras à juger à la main |
| 3 | `sequence_4e_C7.4_energie-du-jardin.html` | 56 | 10 | 0 | 28 | n 7 · l 1 · v 6 · c 3 | 0 | fait le 24/12 (#1614) — vague ; 29 gras à juger à la main |
| 3 | `sequence_4e_C7.5_jardin-incomplet.html` | 61 | 13 | 0 | 32 | n 3 · l 0 · v 2 · c 3 | 0 | fait le 24/12 (#1615) — vague ; 25 gras à juger à la main |
| 3 | `sequence_4e_C7.7_support-du-capteur.html` | 28 | 5 | 0 | 26 | n 3 · l 0 · v 4 · c 2 | 0 | fait le 24/12 (#1632) — vague ; 19 gras à juger à la main |
| 3 | `sequence_4e_C7.8_le-jardin-publie.html` | 22 | 5 | 0 | 25 | n 6 · l 0 · v 2 · c 4 | 0 | fait le 24/12 (#1616) — vague ; 15 gras à juger à la main |
| 3 | `sequence_4e_C8_jardin-validation.html` | 160 | 41 | 0 | 35 | n 15 · l 0 · v 3 · c 8 | 0 | fait le 24/12 (#1629) — vague ; 48 gras à juger à la main |
| 3 | `sequence_4e_C9_jardin-programme.html` | 291 | 72 | 0 | 58 | n 18 · l 0 · v 6 · c 17 | 0 | fait le 24/12 (#1630) — vague ; 95 gras à juger à la main |
| 3 | `sequence_5e_C7_mini-projet-objet.html` | 71 | 12 | 0 | 28 | n 8 · l 0 · v 1 · c 4 | 0 | fait le 24/12 (#1625) — vague ; 18 gras à juger à la main |
| 3 | `sequence_5e_C7.3_banc-de-la-cour.html` | 33 | 8 | 0 | 22 | n 2 · l 0 · v 1 · c 2 | 0 | fait le 24/12 (#1633) — vague ; 17 gras à juger à la main |
| 3 | `sequence_5e_C7.4_indicateur-du-hall.html` | 36 | 3 | 0 | 27 | n 3 · l 0 · v 6 · c 4 | 0 | fait le 24/12 (#1617) — vague ; 13 gras à juger à la main |
| 3 | `sequence_5e_C7.5_eclairage-du-preau.html` | 25 | 4 | 0 | 23 | n 2 · l 0 · v 3 · c 2 | 0 | fait le 24/12 (#1626) — vague ; 14 gras à juger à la main |
| 3 | `sequence_5e_C8.2_patere-du-hall.html` | 17 | 2 | 0 | 20 | n 4 · l 0 · v 3 · c 5 | 0 | fait le 24/12 (#1619) — vague ; 14 gras à juger à la main |
| 3 | `sequence_5e_C9.1-C9.3_boite_etiquetee.html` | 54 | 3 | 0 | 42 | n 11 · l 0 · v 1 · c 11 | 0 | fait le 24/12 (#1621) — vague ; 5 gras à juger à la main |
| 3 | `sequence_3e_C8.1_mat-de-la-station.html` | 88 | 16 | 0 | — | n 0 · l 0 · v 5 · c 7 | 0 | fait le 24/12 (#1627) — vague ; 24 gras à juger à la main ; notions après `lexique-sequence` |
| 3 | `sequence_5e_C8.1_patere-du-hall.html` | 31 | 11 | 0 | — | n 0 · l 0 · v 3 · c 2 | 0 | fait le 24/12 (#1618) — vague ; 20 gras à juger à la main ; notions après `lexique-sequence` |
