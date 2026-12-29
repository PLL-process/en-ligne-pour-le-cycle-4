# 5e C6.1 à C6.3 — Atelier Scratch 3 : vérification réelle

## Avant → Après

Le bonus Scratch proposait un programme à reconstruire sans support, avec un bloc attendre bloquant et un détecteur maintenu à 1 qui pouvait relancer en boucle la pleine puissance. Les deux projets Scratch 3 sont désormais directement importables : le départ contient les curseurs, les costumes, le détecteur de front et le chronomètre ; seules deux affectations de la puissance nocturne sont laissées à compléter. Le corrigé est fourni séparément, dans un volet ouvert après essai. Les 3 autres états et la priorité du jour sont observables à l'écran.

La temporisation est non bloquante, calculée comme fin = chronomètre + durée lue au passage. La durée changée en cours de délai ne modifie pas le délai en cours ; un nouveau front 0→1 pendant la nuit peut relancer ce délai. Le jour annule le délai. Le projet est un modèle, pas un programme pilotant un vrai Arduino.

## Vérifications réellement effectuées

- Scratch VM officielle npm version 4.7.0, exécution locale headless des deux archives (pas une réinterprétation du code dans un autre langage). Les 20 assertions PASS ont vérifié le projet départ et le corrigé, ainsi que l'indice de costume à chaque état, le seuil strict 29/30/31 lux, le fonctionnement à 45 lux avec seuil 30 ou 46, le front montant, l'impulsion de 5 secondes mesurée avant/après, le maintien du capteur sans relance, 10 secondes mesurées avant/après, la durée mémorisée, le jour prioritaire, le retour de nuit sans nouveau front. Tolérance de rafraîchissement : test à 4,8 s et 5,3 s ; à 9,8 s et 10,3 s.
- Archives ZIP valides ; JSON lisible ; relations parent/next/entrées des blocs vérifiées ; quatre SVG valides + identifiants MD5 vérifiés dans chaque archive. Les costumes sont vectoriels, originaux, sans dépendance distante. Le visuel de scène a été rendu avec Inkscape et inspecté.
- VM headless sans moteur graphique : l'indice de costume a effectivement changé, pas l'affichage du moteur Scratch Render. Tentative distincte d'ouvrir Chromium pour Scratch Render : échec du lancement du binaire Chromium manquant. Aucun prétendu test graphique de l'éditeur ni test de Scratch Desktop.
- 24 éléments script HTML strictement inchangés, tous fieldsets, textareas, media et boutons voix identiques. Les projets sont ajoutés sans retirer Vittascience/mBlock, les exercices, les films ni la maquette. L'ancien défi Scratch seul est remplacé par un lien interne vers le véritable atelier ; les deux autres défis restent intacts.
- Les deux sb3 s'utilisent hors connexion avec Scratch Desktop s'il est déjà installé : les fichiers n'utilisent ni extension ni service distant. Pas de test physique du réseau coupé, ni de PC du collège actuellement disponible.

## Étapes restant à vérifier après intégration

URL Pages et téléchargement des deux projets ; ouverture dans Scratch 3 en interface graphique avec les moniteurs curseurs ; sauvegarde élève et test réellement mené sur le PC du collège.
