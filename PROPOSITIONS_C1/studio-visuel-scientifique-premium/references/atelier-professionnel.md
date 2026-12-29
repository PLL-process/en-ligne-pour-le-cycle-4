# Outils et gestes de studio — choisir selon le besoin

Les outils ci-dessous sont une palette de techniques, pas une liste d'installations obligatoires. Vérifier les versions et fonctions disponibles sur le poste, la licence des extensions et formats, ainsi que l'usage hors ligne si requis. Conserver un master modifiable et des versions numérotées. Préférer les générateurs d'image pour les retouches génératives ; ne pas modifier la preuve documentaire originale.

| Domaine | Gestes professionnels à appliquer | Outils déjà établis / voies à examiner |
|---|---|---|
| Photographie | Mesure exposition, balance des blancs, histo, dynamique, perspective, focales adaptées, lumière principale/remplissage/contrejour motivées, lumière diffuse et ombres de contact | éditeur photo local ; PhotoCraft en pilote, Adobe si disponible ; aucun plugin supposé installé |
| Retouche / BD | Calques et masques non destructifs, pinceaux (brushes) de pression/texture/encrage, microdétails, contours lisibles, retouche locale des défauts, texture réelle, grain fin cohérent, LUT créatives à faible intensité | PhotoCraft ou éditeur effectivement testé, Inkscape pour schémas vectoriels, ImageGen pour génération et correction IA. Plugins/brush packs autorisés seulement après contrôle de provenance/licence, pas de pack viral non vérifié |
| 3D | Géométrie CAO mesurée (unités, pivots, contraintes, collisions), PBR, roughness, HDRI documentée/licenciée ou lumières physiques, caméra focale réaliste, AO, ombres, denoise modéré, passes d'objets/profondeur, compositing | Blender (référence déjà utilisée), FreeCAD pour géométrie ; Inkscape/SVG pour plans techniques |
| Animation | Storyboard, poses clés, timing/spacing, anticipation, arc, courbes, parentage, contraintes, rig, physique, mouvement motivé, sections manipulables, vitesse réelle/accélérée explicitée | Blender, GSAP/Three.js/Manim si disponibles et adaptés ; EffectCraft pilote, jamais supposer prêt |
| Vidéo | Découpage, raccords, axe 180°, profondeur et mouvement justifiés, échelle de plans, stabilisation seulement si nécessaire, masquage/tracking, compositing, étalonnage avec scopes (waveform/vectorscope), gestion de la couleur du début à la fin, sous-titres lisibles | Shotcut, FFmpeg, Blender ; FilmCraft en pilote. Utiliser outils testés, ne pas réencoder sans gain ; exposition cohérente entre plans |
| Finition audio | niveau voix et intelligibilité, silence 1 s après point pour voix autorisées, sous-titres/transcription, vérifier mixage casque/enceintes, ne jamais masquer un signal didactique | Audacity, FFmpeg, voix validées ; aucune modification des voix prises en charge par Claude |

## Recettes de décision

- Éclairage trop clair sous un kiosque : vérifier heure, direct/indirect, ciel, lumière ambiante, ombre de toit et exposition ; corriger scène plutôt que tout noircir. Le visage et indice doivent rester lisibles.
- Eau : séparer conduit hydraulique et câble de signal. Pour un circuit d'irrigation simple, suivre réservoir -> aspiration -> pompe -> refoulement -> goutte-à-goutte ; s'il y a retour, le montrer uniquement s'il correspond réellement au prototype.
- Illustration de nuit : ciel adapté à heure et latitude, sources motivées, lumières éteintes sans halos, reflets cohérents, aucune fausse obstruction. Un contraste agréable ne suffit pas.
- Vidéo scientifique : si une flèche change de direction ou un composant change de forme entre deux plans, bloquer jusqu'à correction. Pas de changement de vitesse trompeur, de courbe sans unités ou de graphique décoratif.
- Photo/capture réelle : recadrage ou ajustement global documenté acceptable lorsqu'il ne modifie pas une information ; ne jamais ajouter un élément ou remplacer une valeur et présenter l'image comme photo/capture d'origine. Si reconstruction, écrire « illustration » ou « reconstitution ».

## Contrôle technique

- Comparer à la source en mosaïque avant/après, zoomer 100 % sur détails fonctionnels, utiliser une miniature de contrôle pour la lecture. Échantillonner exposition/ombres/hautes lumières plutôt que prescrire une valeur arbitraire. Évaluer les couleurs avec simulations de contraste si utile. Histogramme = aide, pas certificat.
- Vidéo : dimensions, durée, codec, cadence, audio, décodage avec FFmpeg/ffprobe si disponibles ; inspecter frames début/fin, changements d'état et raccords, puis lecture réelle. Mesurer des durées critiques par chronométrage ou timecode. Sous-titres synchronisés et relus.
- Hors ligne : vérifier toutes dépendances ; emballer les actifs locaux nécessaires et les licences. Vérifier réseau désactivé si possible. Pas de mention Windows/Android/test physique à défaut d'un essai réel.
