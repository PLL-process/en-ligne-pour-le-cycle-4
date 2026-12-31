---
name: mise-en-scene-bd-2d-3d
description: Transformer une BD réaliste ou un storyboard en animation narrative 2D/2,5D/3D lisible ; utiliser lorsqu’une scène bénéficie de profondeur, de mouvement de caméra, de pose, de parallaxe ou de raccords.
---

# Mise en scène hybride 2D–3D — C1

## Avant d'animer
Lire la question et choisir ce que le plan doit faire comprendre. Écrire un animatique de 3 à 8 s, plan A (contexte), plan B (geste ou détail), plan C (conséquence si utile), avec durée justifiée. Ne pas forcer de mouvement pour remplir un quota.

## Recette
- Séparer la BD en calques fond plan large / plan médian / personnage / premier plan / ombres ; enregistrer sources éditables et PNG transparents. Corriger les trous de fond et mains avant animation.
- Importer calques dans Blender, placer dans l'espace ou dessiner avec Grease Pencil ; configurer une caméra et la parallaxe sans déplacer artificiellement les ombres. Frame By Plane est une extension candidate, vérifier sa version et sa licence ; la construction manuelle suffit si indisponible. Hand Posing (extension publiée pour Blender 5.2+) n'est pas à installer sur 5.1 sans compatibilité vérifiée.
- Définir poses clés anticipation → action → stabilisation ; contrôler arcs, inertie, appuis au sol, timing, spacing et accélération/décélération dans Graph Editor. Ne pas interpoler une erreur de mécanisme.
- Raccord 180°, direction du regard, entrée/sortie, continuité de la main qui agit. Les coupes guident l'attention et pas seulement le rythme. Prévisualiser à 720p avant de produire un master 1080p si nécessaire.
- Dans une simulation technique, conserver logique pilotable et preuve, ne pas la remplacer par un clip. Si une animation explicative est une reconstitution, la signaler. Ne pas toucher aux films et voix préexistants.

## Porte
Une version sans musique ajoutée, un animatique annoté, trois photogrammes (initial, geste, conséquence), inspection temporelle et comparaison avant/après. Si pas de gain pédagogique, conserver la BD fixe.

## Références
- https://docs.blender.org/manual/en/5.1/grease_pencil/introduction.html
- https://studio.blender.org/blog/cat-purkour-combining-2d-animation-in-a-3d-environment/
- https://extensions.blender.org/add-ons/frame-by-plane/
- https://extensions.blender.org/add-ons/hand-posing/
- https://docs.krita.org/en/user_manual/animation.html

**Statut : proposition C1 à harmoniser avec Claude ; aucune activation ni installation automatique.**
