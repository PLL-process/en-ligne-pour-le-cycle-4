# Boucle 10 — thème 3, 3e : preuves et diagnostics dans les séquences natives

Base 80ac0b99 ; dix supports distincts, dix innovations. 89 assertions GREEN, 10 défauts RED reproduits via scripts réels et DOM/état de test isolés (pas de mesure physique). 224 scripts antérieurs inchangés ; un script natif ciblé par support. Les films, voix, contrôles et champs historiques restent inchangés. Les anciens états de recette ne deviennent jamais des observations inventées.

## 1. [Thème 3 · New York — 3e · Atelier : Capteur de confort scolaire — concevoir et valider (3e_C7.1 · 3e_C7.2 · 3e_C8.1)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.1/sequence_3e_C7_capteur-confort-ny.html)
- Avant : Le simulateur thermique affichait uniquement l'état et la température courants ; après mouvement, la transition précédente n'était plus lisible.
- Après : Le vrai simulateur affiche maintenant la dernière transition réellement observée, avec températures et évolution du voyant ; aucun essai au chargement.
- Innovation : Comparer deux températures successives et distinguer un changement d'état d'une variation sans franchissement du seuil.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.1/sequence_3e_C7_capteur-confort-ny.html` ; SHA avant `4e13214c809b2e7bf3cc621b8b44178937825c1b`, après `7006a938dbb1fde672c03ca2b0af70dc9eaccea5`.

## 2. [Thème 3 · 3e — Le boîtier de la station (3e_C7.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.3/sequence_3e_C7.3_boitier-de-la-station.html)
- Avant : Le journal gardait les résultats du classement sans rappeler les exigences effectivement appliquées ni la durée.
- Après : Chaque évaluation du vrai banc enregistre les cinq seuils actifs ou non appliqués et la durée de comparaison avant le verdict du classement.
- Innovation : Appuyer une décision matériau sur les conditions de l'essai, distinguer seuil modifié et critère retiré, comparer seulement des coûts de même durée.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.3/sequence_3e_C7.3_boitier-de-la-station.html` ; SHA avant `8ec0fa1379064a270d7fbdf35f4a45c2e89adc51`, après `24c7b57c197c10422f1ba16be1ccf76a065db3c4`.

## 3. [Thème 3 · 3e — La station doit tenir 72 heures sans secteur (3e_C7.4)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.4/sequence_3e_C7.4_energie-de-la-station.html)
- Avant : Le banc colorait en vert une autonomie à partir de deux jours alors que l'objectif est de 72 h ; le bilan solaire journalier ne suffisait pas à établir l'autonomie.
- Après : Le vrai verdict calcule les Wh nécessaires sur trois jours et l'écart de stockage ; le vert requiert trois jours. Solaire et secteur affichent leur limite.
- Innovation : Justifier la décision avec la marge énergétique sur 72 h et distinguer énergie récoltée par jour, stock utile et autonomie réelle.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.4/sequence_3e_C7.4_energie-de-la-station.html` ; SHA avant `71d6baf57eddebb03026d3a5ec9708594320a7b8`, après `c1f0e63062f00cea52caaa9d9fb2fb94c665a20b`.

## 4. [Thème 3 · 3e — La station qu'il faut équiper (3e_C7.5)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.5/sequence_3e_C7.5_station-a-equiper.html)
- Avant : Le journal donnait le diagnostic obtenu sans afficher le montage testé ni les différences avec l'essai précédent.
- Après : Le véritable diagnostic imprime avec chaque test les constituants et ports réellement choisis et identifie une ou plusieurs modifications.
- Innovation : Tester une modification isolée, relier la panne au changement d'une seule variable ; ne pas conclure quand plusieurs composants ont changé.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.5/sequence_3e_C7.5_station-a-equiper.html` ; SHA avant `ecec60c86f9104b1495349c331a5fad4866702a0`, après `cf9e110be9dad8b6cdd293d2911151426ce33267`.

## 5. [Thème 3 · 3e — Produire le boîtier (3e_C7.7)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.7/sequence_3e_C7.7_produire-le-boitier.html)
- Avant : Une cote vide ou non numérique retombait silencieusement sur sa valeur initiale ; parseFloat pouvait ignorer des lettres et le verdict semblait valide.
- Après : Les cotes saisies sont validées intégralement ; le classement est masqué et l'essai bloqué tant qu'une cote est invalide. Les cotes réellement évaluées sont journalisées.
- Innovation : Contrôler la validité des données de CAO avant comparaison des moyens de fabrication ; attribuer le verdict aux cotes effectivement saisies.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.7/sequence_3e_C7.7_produire-le-boitier.html` ; SHA avant `9d200d4f0ff2405f92c5fd4b58b3655855d1f3e6`, après `89cd528dbd491c65f7d7b4712b90d47724c4f6e5`.

## 6. [Thème 3 · 3e — Deux stations qui se parlent (3e_C7.8)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.8/sequence_3e_C7.8_deux-stations.html)
- Avant : La trame affichait uniquement le nombre JS de caractères et affirmait sans mesure qu'un message plus court consommait moins.
- Après : Le véritable aperçu de trame fournit distinctement caractères Unicode et octets UTF-8 réellement encodés, sans prétendre mesurer l’énergie.
- Innovation : Comparer la taille effective de deux messages et expliquer que longueur de texte, données transférées et énergie ne sont pas synonymes.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.8/sequence_3e_C7.8_deux-stations.html` ; SHA avant `ad8d805a0631cae9d241de7b26cabbd922d93c32`, après `658e33a4ecabc494eae89c3d41687babc3b2b10b`.

## 7. [Thème 3 · 3e — Le mât de la station : la simulation avant le banc (3e_C8.1)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/3e/3e_C8.1/sequence_3e_C8.1_mat-de-la-station.html)
- Avant : Le journal proposait les huit résultats calculés sans comparer explicitement les deux derniers jeux de paramètres.
- Après : Le journal existant affiche les changements exacts et l'évolution de flèche, masse, coefficient des deux derniers cas calculés ; aucun résultat n'est inventé.
- Innovation : Isoler une variable dans la comparaison de simulations ; distinguer la répétition du modèle et une expérience non contrôlée à plusieurs variables.
- Fichier : `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/3e/3e_C8.1/sequence_3e_C8.1_mat-de-la-station.html` ; SHA avant `30ee9ecc80d6dc7ae7ed1c315c9ceda8a305fc46`, après `84eb2462c25c08731cc78ceaf7ef46ee255c1103`.

## 8. [Thème 3 · 3e — Le mât de la station : proposer un protocole (3e_C8.2)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/3e/3e_C8.2/sequence_3e_C8.2_mat-de-la-station.html)
- Avant : Le bouton notait uniquement le compteur de lecture à 100 N, sans rappeler la mesure associée ; l'état « il fatigue » confondait sollicitation monotone et fatigue.
- Après : La lecture issue du vrai banc affiche le profil, la charge de 100 N et le déplacement calculé ; l'état proche de la rupture est correctement nommé.
- Innovation : Comparer les flèches à charge identique pour la rigidité, puis traiter séparément la rupture ; ne pas assimiler fatigue cyclique et rupture monotone.
- Fichier : `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/3e/3e_C8.2/sequence_3e_C8.2_mat-de-la-station.html` ; SHA avant `8b5c9262301e334b5238e9d58b62335276ba09aa`, après `313d3ccddf102365940a20526926ed3be55637b8`.

## 9. [Thème 3 · New York — 3e · Atelier : Variables, types et systèmes (3e_C9.1)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.1/sequence_3e_C9.1_variables_types_systemes.html)
- Avant : La mémoire changeait de couleur et une explication décrivait la ligne ; aucun état avant/après des valeurs n'était présenté comme comparaison explicite.
- Après : La simulation native expose, à chaque étape exécutée seulement, les valeurs changées et conservées ainsi que la sortie éventuelle.
- Innovation : Distinguer affectation, lecture et affichage ; à la dernière instruction, constater qu'aucune donnée mémorisée ne change.
- Fichier : `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.1/sequence_3e_C9.1_variables_types_systemes.html` ; SHA avant `9c83fa606fd5b11417fc4b7b698efb2a323c1d7f`, après `3c55659611b2d97e5f5d4a9af4ac04505044e797`.

## 10. [Thème 3 · New York — 3e : La station d'alerte cyclonique se programme (3e_C9.2 + 3e_C8.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_4_recette.html)
- Avant : Le suivi de recette gardait les verdicts booléens par essai sans trace lisible de l'observation effectivement obtenue.
- Après : Le véritable banc enregistre et expose la valeur testée, niveau, buzzer ou chrono réellement observés et leur verdict. Les anciennes validations non détaillées restent signalées.
- Innovation : Construire un dossier de recette à partir de traces observées, distinguer résultat attendu, obtenu et preuve simulée, sans reconstruire des mesures anciennes.
- Fichier : `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_4_recette.html` ; SHA avant `e01b88774325f2c5cb1d57a2f061f285101824f2`, après `5b52e40d839080cd20606e3e71ca783ce8f62fc7`.
