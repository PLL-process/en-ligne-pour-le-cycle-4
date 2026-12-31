---
name: controle-temporel-export-pedagogique
description: Auditer un clip, une animation, une BD séquentielle ou un export vidéo avant publication ; utiliser lorsqu’il faut vérifier la continuité temporelle, les photogrammes, les droits, la lisibilité et la compatibilité hors ligne.
---

# Contrôle temporel et export pédagogique — C1

## Avant publication
Vérifier la question, la source et le résultat attendu ; science/technique avant spectacle. Ne pas retoucher les voix ou films validés. La présence d'un plan animé ne prouve pas une manipulation réelle.

## Tests réels
- Générer une planche-contact à cadence fixe et aux instants d'état critiques ; contrôler chaque raccord et l'image avant/après le contact, changement de regard ou déplacement. Examiner le clip intégral à vitesse réelle et ralenti. Tester le scintillement, dérive d'identité, apparition/disparition des mains/pieds/objets, glissement au sol, incohérences d'éclairage et géométrie.
- Vérification média avec ffprobe : durée, format, dimensions, cadence, flux audio, présence des sous-titres attendus. Décoder réellement avec FFmpeg et contrôler les extraits. Aucun score sans données. Si clip silencieux, vérifier l'absence de flux audio non demandé. Ne jamais intégrer de musique protégée/non autorisée.
- Accessibilité : niveau de texte lisible à 360px et projeté, zones sûres, alt et transcription/sous-titres si nécessaires, palette non exclusivement colorée, réduction des mouvements/ralenti, commandes pause/reprise et accès à l'activité associée.
- Livraison hors réseau : master et export, manifeste des ressources et licences, fichier natif séparé si nécessaire ; vérification dans profile navigateur isolé et preuve des fichiers effectivement téléchargés. Limites (logiciel installé / Android / salle) signalées.
- Audit indépendant : zéro défaut scientifique majeur, aucune image/fausse capture trompeuse ; appliquer le seuil du studio visuel validé (95/100 proposé, sans score fictif). Toute absence de test réelle est une réserve.

## Porte
Carnet avant/après avec contrôle 100 %, preuves, noms, ressources, coût et temps, décision de conserver/remplacer ; lecture Pascal avant fusion. Les défauts critiques bloquent. Conserver original.

## Références
- https://ffmpeg.org/ffprobe.html
- https://shotcut.org/features/
- https://kdenlive.org/en/
- https://www.blender.org/about/

**Statut : proposition C1 à harmoniser avec Claude ; aucune activation ni installation automatique.**
