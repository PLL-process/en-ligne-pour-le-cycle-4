# Priorités visuelles — images fixes exclusivement

Base : main `541a379efa1bc816fc3b2f6927d5e8a29cd08fd1`. Lot préparé, non publié.

## Deux défauts observés et corrigés

- **Thème 2, 4e C4.1–C4.9 : jardin connecté / synthèse élève.** L'ancienne image principale de la synthèse montrait Brooklyn, et son texte alternatif le disait expressément, tandis que le cours place la mission à Sainte-Luce. Remplacement de la référence et de la légende par l'illustration déjà présente au début de la séquence, cohérente avec l'architecture documentée de Sainte-Luce. L'original de Brooklyn reste disponible dans le dépôt et les comparateurs du cours sont inchangés.
- **Thème 2, 4e C6.1–C6.3 : ajuster le programme du jardin / synthèse élève.** Même décalage. Réutilisation de la BD déjà publiée dans cette séquence, à Sainte-Luce, avec le jardin et les élèves consultant les relevés. Les deux illustrations réutilisées gardent leur provenance : image générée, fictive et non destinée au câblage, référence officielle de la façade du collège de 2015. Pas de nouvelle image générée, pas de fausse photographie documentaire.

## Vérifications et abstentions délibérées

- 596 SVG fixes à texte disponibles dans les copies de travail, octets vérifiés contre les SHA Git de main (253 thème 1, 180 thème 2, 163 thème 3). Premier passage mécanique : 489 GREEN, 37 REVIEW, 70 RED (notamment dimensions du viewport). Deuxième passage sur copies temporaires avec dimensions normalisées : 547 GREEN, 37 REVIEW, 12 RED. Il s'agit d'un examen de ce corpus disponible, non d'une certification de tous les médias du dépôt.
- Les 9 bêtes à cornes restant hors convention du vérificateur ont été examinées sur rendus ; les formes courbes propres à cette représentation ne sont pas des flèches d'algorigramme. Origine du viewBox non nulle, aucun texte coupé dans les rendus.
- Les 3 SVG B13 du thème 3 signalés mécaniquement sont des documents associant vue complète et fenêtres de détail. Les répétitions mesurées résultent des copies recadrées. Inspection des preuves existantes ; aucune réécriture automatique.
- Examen de cercles numérotés et rapprochements texte/badge dans SVG simples (hors clones/masques) : aucune collision candidate. Examen mécanique des line/polyline portant marker-end dans les schémas référencés de chaîne/algorigramme/signal/réseau/FAST : aucun segment oblique détecté (les path complexes et pictogrammes ne sont pas certifiés par ce test).
- 413 HTML exacts, 558 chemins de raster référencés recensés, échantillon de 12 images anciennes vues réellement sur la planche. Photos et illustrations utiles conservées ; les anciens décors des comparateurs facultatifs restent volontairement disponibles. Seules les deux synthèses précédentes justifient un remplacement immédiat parmi cet échantillon. 
- Les deux références de remplacement existent dans leurs répertoires Images respectifs au SHA courant. Aucun nouveau fichier image, aucune modification du crédit de source hors les deux légendes, aucune modification du contenu pédagogique, des questions, du fonctionnement, des films, des voix ou des ressources PRONOTE. Le diff inverse rétablit chaque document original à l'octet.

## Preuves

`preuves/4e_C4.1_avant_apres.jpg` et `preuves/4e_C6.1_avant_apres.jpg` : montages côte à côte des vrais actifs actuels, sans retouche des photographies (redimensionnement de preuve uniquement). Inspection visuelle réalisée. `images.json` : métadonnées et SHA. `manifest.json` : 2 fichiers HTML avec hash Git avant/après, chemins et taille. Le rapport d'audit complet, les preuves des bêtes à cornes et la planche de rasters sont conservés à titre de traçabilité.

Contrôle indépendant : SHA sources, références images destination et 13 scripts des deux synthèses exacts.
