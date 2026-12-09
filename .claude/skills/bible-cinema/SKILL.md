---
name: bible-cinema
description: "Grammaire du cinéma (424 techniques : caméra, plans, angles, lumière, composition, optique, couleur, temps, effets, montage, atmosphère, genres, looks) pour diriger un film, une animation ou un prompt vidéo du dépôt."
---

# Bible cinéma : 424 techniques pour diriger un film pédagogique

Créé le 09/12/2026. Pascal, le 05/12/2026, en donnant la bible de Melies (`melies.co/cinematic-techniques`) :
« Il faudrait que tu aies toutes ces techniques et tout ce que ce site t'offre comme skill. Crée-les tous. »

**D'où vient le contenu.** L'inventaire (13 familles, 424 fiches) est celui de Melies, relevé le 05/12/2026. **Les
textes sont écrits pour le dépôt**, en français : aucune phrase de Melies n'est recopiée (le dépôt est sous
CC BY-NC-SA 4.0, n°321 ; leurs textes sont les leurs). Chaque fiche Melies garde ce qu'on n'a pas repris : un extrait
vidéo, des exemples de films, un prompt complet, les erreurs fréquentes. Pour la lire :
`https://melies.co/cinematic-techniques/<famille>/<slug>` (WebFetch, avec une question précise : la page est longue).

## Quand s'en servir

- **diriger un film** (skills `remotion-film-pedagogique`, `motion-canvas-film-pedagogique`,
  `blender-visualisation-pedagogique`) ou une animation du **lecteur pas à pas** : choisir le plan, le mouvement de
  caméra, la transition ;
- **écrire le prompt d'une vidéo générée** (vidIQ, Veo, Seedance, Canva) ou d'une image réaliste de situation
  déclenchante : nommer la technique exacte plutôt que « cinématique » ;
- **relire un film** : nommer ce qui ne va pas (« c'est un zoom, pas un travelling ; il manque le plan d'ensemble »).

Pas pour : un schéma fixe (`chaine-energie-fonctionnelle`), la mise en page d'une page élève (skills de design),
le choix de l'outil (tableau « Quel outil pour quoi » des skills frères).

## Les 13 familles

| Fichier | Famille | Nb | Ce qu'on y cherche |
|---|---|---|---|
| `references/01-mouvements-camera.md` | `camera-movement` | 86 | zoom ou travelling, orbite, grue, suivi, drone, traversée |
| `references/02-cadrage-valeurs-de-plan.md` | `framing` | 25 | du très gros plan au plan d'établissement ; insert, plan de coupe |
| `references/03-angles.md` | `camera-angles` | 19 | plongée, contre-plongée, vue de dessus, trois-quarts, point de vue d'objet |
| `references/04-lumiere.md` | `lighting` | 41 | trois points, haute tonalité, contre-jour, heures du jour |
| `references/05-composition.md` | `composition` | 32 | tiers, lignes directrices, espace négatif, figure et fond |
| `references/06-objectifs-optique.md` | `lenses` | 17 | focales, macro, fisheye, bascule-décentrement |
| `references/07-couleur-etalonnage.md` | `color` | 19 | étalonnages ; la couleur qui désigne (monochrome + une couleur) |
| `references/08-temps-mouvement.md` | `time-and-motion` | 21 | ralenti, arrêt sur image, time-lapse, image par image |
| `references/09-effets-optiques.md` | `effects` | 57 | bascule de point, rayons X, thermique, interface flottante, morphing |
| `references/10-montage-transitions.md` | `editing` | 23 | raccord graphique, coupe dans l'axe, fondu, écran partagé |
| `references/11-atmosphere-meteo.md` | `atmosphere` | 13 | pluie, brume de sable, fumée, océan, sous l'eau |
| `references/12-genres.md` | `genre-looks` | 27 | documentaire, animation, film noir, jeu vidéo |
| `references/13-looks-viraux.md` | `viral-looks` | 44 | préréglages des réseaux : papier, BD, marbre, multivers |

Chaque fiche : **nom français** (*nom anglais*, `slug`) — définition, **Effet**, **Prompt** (en anglais : les modèles
vidéo le suivent mieux), 🎓 usage repéré en technologie, ⚠ à éviter devant des élèves. Lire **seulement** le fichier
de la famille utile ; chercher une technique : `grep -i "<mot>" references/*.md`.

## La règle du dépôt : la technique sert la notion

1. **Une technique = une intention dite en une phrase** (« travelling avant pour isoler le capteur qu'on va
   nommer »). Si on peut l'enlever sans perdre de sens, on l'enlève.
2. **Un mouvement à la fois** ; la caméra **s'arrête** quand on nomme (pastille, voix).
3. Les règles d'or des films tiennent toujours : **n°175** (ni boucle ni départ seul), **n°176** (dernière image
   complète, tenue 1,5 s), **n°119 et n°178** (rien d'essentiel dans le mouvement seul, légende écrite dans la page),
   **n°120 et n°348** (mots et couleurs du schéma, tels quels), « moins de mouvement » respecté, schémas premium.
4. **Interdits devant des élèves** (⚠ dans les fiches) : plus de trois flashes par seconde (WCAG 2.3.1 : coupe éclair,
   datamosh, wigglegramme, kaléidoscope…) ; rotations de caméra qui donnent la nausée (rouleau, roulis, FPV, chute,
   frétillement) ; angle hollandais sur un objet à analyser ; looks d'horreur ou de violence ; une image générée
   présentée comme un document réel (`licences-medias-education`).
5. **Lisible d'abord** : par défaut, éclairage haute tonalité ou naturel, étalonnage naturel, grande profondeur de
   champ sur un système, fond propre. Le dramatique (basse tonalité, noir) se réserve à une accroche.

## La grammaire d'un film d'explication (cinq temps)

| Temps | Question de l'élève | Techniques |
|---|---|---|
| 1. Situer | Où sommes-nous ? quel objet ? | plan d'établissement, plan large, zoom de la Terre, recul aérien |
| 2. Approcher | Quelle partie regarde-t-on ? | travelling avant, zoom avant lent, bascule vers le bas, pied descendant |
| 3. Nommer | Comment s'appelle cette pièce ? | insert, gros plan, macro, arrêt sur image + pastille, iris |
| 4. Expliquer | Comment ça marche dedans ? | rayons X, coupe, vue éclatée (lévitation, marche arrière), interface flottante, raccord graphique vers le schéma, ralenti |
| 5. Conclure | Qu'est-ce que je retiens ? | travelling arrière jusqu'à l'image complète, tenue (n°176) |

## La palette pédagogique : ce qu'on veut montrer → la technique

| Montrer… | Techniques (fichier) |
|---|---|
| un objet en entier | plateau tournant, orbite 360°, trois-quarts (1, 3) |
| l'objet dans son lieu (Martinique) | plan d'établissement, plan aérien, heure dorée courte (2, 1, 4) |
| un composant | insert, macro, très gros plan, faible profondeur de champ (2, 6, 9) |
| l'intérieur | rayons X, le vide (fond neutre), lévitation des pièces (9, 5) |
| un flux (énergie, eau, données) | verrouillé sur l'objet, travelling latéral droit, cinémagraphe, particules sobres (1, 9) |
| une évolution dans le temps (C1) | raccord, fondu morphing, bascule de couleur, sépia puis naturel, écran partagé (10, 9, 7) |
| deux solutions à comparer | écran partagé, plan à deux, multivers (10, 2, 13) |
| un mécanisme trop rapide | ralenti, rampe de vitesse, zootrope, écho (8, 9) |
| un processus trop lent | time-lapse, montage-séquence, image par image (8, 10) |
| où regarder dans l'image | bascule de point, projecteur, vignettage, masquage, monochrome + une couleur (9, 4, 7) |
| ce que « voit » un capteur | point de vue d'objet, thermique, infrarouge, vision nocturne, au ras du sol (3, 9) |
| des mesures, des données | interface flottante (HUD), typographie cinétique, écran dans l'écran (9, 5) |
| un montage pas à pas | plongée verticale, plan fixe, raccord dans le mouvement, faux raccords (3, 1, 10) |
| un geste à refaire seul | geste, première personne, amorce d'épaule vers l'écran (2, 3) |
| une accroche (situation déclenchante) | caméra héros, contre-plongée, révélation lumineuse, documentaire (1, 3, 4, 12) |

## Écrire un prompt vidéo

Une phrase par élément, **un seul plan**, dans cet ordre :
`[durée, un plan continu] + [sujet précis, matières] + [technique de caméra nommée, sens, vitesse] + [focale] +
[lumière] + [couleur] + [atmosphère] + [image de fin] + [exclusions]`.

```text
One continuous 6-second shot. Slow dolly in toward a solar street lamp on the Fort-de-France seafront at golden
hour; 50mm lens, deep focus; the camera stops on the photovoltaic panel at the top. Soft warm light, natural grade,
light sea haze. Final frame: the panel centered and sharp. No cut, no text, no logo, no lens flare.
```

- **Nommer la technique** (`dolly in`, `rack focus`) : « cinematic » seul ne dit rien.
- **Dire l'image de fin** : le modèle sait alors où s'arrêter (c'est aussi l'affiche, n°176).
- **Exclure** ce que le modèle ajoute seul : textes, logos, visages en gros plan, reflets d'objectif.
- **Un objet réel exact** : donner sa photo comme image de départ (vidIQ : `startFrameUrl`) plutôt que le décrire.
- Le nom d'un look viral seul ne suffit pas : décrire sa cause (lumière, matière) comme dans la fiche.
- Melies vend aussi une ligne de commande (`npm i -g melies`, options `--movement`, `--lighting`, `--shot`…), payante
  au crédit : **non installée** ; les mêmes mots servent dans n'importe quel générateur.

## Traduire en code (nos outils)

| Technique | Lecteur pas à pas (SVG + GSAP) | Remotion | Blender | three.js |
|---|---|---|---|---|
| zoom | `scale` du groupe, `transformOrigin` sur la cible | `interpolate` sur `scale` | focale (`lens`) animée | `camera.fov` |
| travelling | calques à vitesses différentes (parallaxe) | idem, par calque | la caméra se déplace (`location`) | `camera.position` |
| orbite, plateau tournant | rotation du modèle (2,5D) | — | caméra parentée à un Empty qui tourne | rotation de l'objet ; jamais d'`autoRotate` sans bouton |
| bascule de point | `filter: blur()` sur les autres calques | idem | profondeur de champ, distance de mise au point animée | baisser l'opacité des autres pièces (plus léger qu'un flou) |
| iris, masquage | `clip-path: circle()` | idem | — | — |
| arrêt sur image + pastille | `timeline.pause()` puis les pastilles | `Sequence` tenue | images clés tenues | — |
| vue éclatée, lévitation | translations des pièces sur leurs axes | idem | idem (skill `anatomy-reveal`) | idem, avec la coupe de la vue commune |
| fondu, raccord graphique | opacité croisée, forme au même endroit | `interpolate` d'opacité | séquenceur vidéo | — |
| écran partagé | deux SVG côte à côte, une seule horloge | deux `AbsoluteFill` | deux rendus | — |

Courbes : skill `motion-design` (entrée en sortie douce, flux à vitesse **linéaire**, caméra en douce-douce). Un
travelling n'a pas d'élan : il démarre et s'arrête doucement.

## Outils voisins remis le 09/12/2026 (hors dépôt, compte et PC de Pascal)

Lus, épinglés sur un commit, adaptés, remis en paquets `.skill` (registre : `SKILLS_AUDIT.md`, « Skills externes ») :
`cinematic-film` (film narré « une caméra sur un seul monde », licence MIT), `hyperframes` et `hyperframes-cli` (une
page HTML rendue en MP4, Apache 2.0, télémétrie coupée), six skills Blender d'EL4CTEO (MIT : `blender-core`,
`blender-stylized-npr`, `blender-lighting-lookdev`, `blender-asset-qa`, `blender-export-pipelines`,
`blender-rendering`). Les skills Remotion officiels étaient déjà sur le PC de Pascal.

## Pièges

- **Zoom ≠ travelling** : en 2D, un seul `scale` est un zoom ; sans parallaxe, ne pas l'appeler travelling.
- **Trop de mouvements** : un plan, une intention. Un élève qui lit lentement a besoin de plans fixes.
- **Effets de pellicule sur un schéma** (grain, reflet, aberration) : jamais ; ils salissent un schéma premium.
- **Étalonnage qui change une couleur porteuse de sens** (énergie, information) : interdit (n°120, n°348).
- **Boucle qui part seule** : jamais (n°175) ; bouton d'arrêt pour toute boucle de plus de cinq secondes.
- **Recopier une fiche Melies dans le dépôt** : non ; on la cite par son lien.
