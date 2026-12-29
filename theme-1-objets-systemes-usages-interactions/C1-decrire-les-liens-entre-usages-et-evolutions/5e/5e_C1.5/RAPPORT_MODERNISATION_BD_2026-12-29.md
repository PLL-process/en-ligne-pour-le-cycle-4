# Modernisation 5e C1.5-C1.6 — Xiamen

Avant : illustration martiniquaise, conservée. Après : BD contemporaine, décor documenté, fiction explicite, contexte chinois et transfer sur collège français. Les réponses et le jeu de données initial ne sont pas altérés. Cadre juridique français/UE clairement distinct du contexte chinois.

- sequence_5e_C1.5-C1.6_le-compte-du-club.html : 20 scripts identiques, attributs id/name/value/data-check/data-voix identiques
- qcm_5e_C1.5-C1.6_le-compte-du-club.html : 7 scripts identiques, attributs id/name/value/data-check/data-voix identiques
- synthese_eleve_5e_C1.5-C1.6.html : 5 scripts identiques, attributs id/name/value/data-check/data-voix identiques
- synthese_professeur_5e_C1.5-C1.6.html : 1 scripts identiques, attributs id/name/value/data-check/data-voix identiques

Source photo : Han Zheng, 27 janvier 2023, CC BY-SA 2.0, https://commons.wikimedia.org/wiki/File:Xiamen_Jimei_Middle_School_(53048320438).jpg.

Limites : contrôle statique, aucune revendication de test réel du collège de Xiamen ni de vérification du droit chinois.

Contrôle visuel : deux plans cohérents (atelier et gros plan de la tablette), profondeur naturelle, ombres de soleil latéral et exposition de la tablette équilibrées, perspectives cohérentes. Le bouton « Publier » est lisible ; l’illustration ne contient pas de mot de passe, d’identité ou de résultat. L’image n’est qu’une amorce et non le document d’analyse du banc (les indices sont fournis par ce dernier). Aucun téléphone personnel. 29 blocs JS non vides et exécutables vérifiés via `node --check` ; tous les scripts (20 séquence, 7 QCM, 5 synthèse élève, 1 synthèse professeur) sont strictement identiques.

Tentative de contrôle DOM sous Chromium/Playwright en 1280 et 412 px : échec avant lancement (binaire /usr/lib/chromium/chromium absent). Aucun test navigateur n’est revendiqué ; à effectuer sur GitHub Pages par le parent après publication.
