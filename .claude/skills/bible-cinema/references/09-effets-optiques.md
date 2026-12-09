# 9. Effets optiques et effets à la prise de vue — 57 techniques (`effects`)

Fiche d'origine : `https://melies.co/cinematic-techniques/effects/<slug>`. Même format que le fichier 1.

**Règle maîtresse** : un effet se justifie par **ce qu'il fait voir** (l'intérieur, la chaleur, l'invisible), jamais
par le style. Sur un schéma du site : aucun grain, aucun reflet, aucune aberration (schémas premium : propres).
Interdit devant des élèves : plus de trois flashes par seconde (WCAG 2.3.1).

## Mise au point et profondeur

- **Bascule de point** (*Rack Focus*, `rack-focus`) — la netteté passe d'un plan à un autre pendant le plan. **Effet :** déplacer l'attention sans couper. **Prompt :** `rack focus from [foreground A] to [background B]`. 🎓 **Guider l'œil** du capteur à l'actionneur.
- **Changement de netteté** (*Focus Change*, `focus-change`) — la netteté saute ou glisse vers un nouveau fait, franchement. **Effet :** « regarde ça ». **Prompt :** `focus snaps to [new detail]`.
- **Glissement du plan net** (*Focal Shift*, `focal-shift`) — le plan de netteté se déplace d'une distance à une autre, et le sens change avec lui. **Effet :** révélation progressive. **Prompt :** `slow focal shift revealing [subject] behind`.
- **Faible profondeur de champ** (*Shallow Focus*, `shallow-focus`) — seul le sujet est net, le reste fond dans le flou. **Effet :** isolement, intimité. **Prompt :** `shallow depth of field, only [subject] sharp`. 🎓 Isoler un composant sur une carte chargée.
- **Grande profondeur de champ** (*Deep Focus*, `deep-focus`) — tout est net du premier plan à l'horizon. **Effet :** tout est à lire, relations dans l'espace. **Prompt :** `deep focus, everything sharp from foreground to background`. 🎓 Montrer un système entier (toutes les pièces lisibles).
- **Bokeh** (*Bokeh*, `bokeh`) — qualité du flou : taches de lumière rondes ou ovales. **Effet :** douceur, féerie. **Prompt :** `creamy bokeh of city lights behind [subject]`.
- **Perspective forcée** (*Forced Perspective*, `forced-perspective`) — jouer sur la distance pour fausser les tailles. **Effet :** illusion d'échelle. **Prompt :** `forced perspective making [A] look giant next to [B]`. 🎓 Discuter la notion d'échelle et d'illusion.
- **Changement d'échelle** (*Scale Shift*, `scale-shift`) — un corps devient soudain géant ou minuscule dans la même pièce. **Effet :** merveilleux, comique. **Prompt :** `[subject] suddenly shrinks to tiny size in the same room`. 🎓 Rapetisser l'élève pour entrer dans un objet.

## Défauts optiques voulus

- **Reflet d'objectif** (*Lens Flare*, `lens-flare`) — une source forte crée des reflets dans l'optique. **Effet :** soleil, héroïsme, éblouissement. **Prompt :** `sun lens flare streaking across the frame`. ⚠ Jamais sur un schéma.
- **Reflet anamorphique** (*Anamorphic Flare*, `anamorphic-flare`) — longue ligne bleue horizontale. **Effet :** science-fiction, cinéma. **Prompt :** `horizontal blue anamorphic flare`.
- **Halo pellicule (halation)** (*Halation*, `halation`) — halo rougeâtre autour des hautes lumières. **Effet :** rendu argentique doux. **Prompt :** `soft red halation around highlights`.
- **Grain** (*Film Grain*, `film-grain`) — texture de pellicule ou d'archive abîmée. **Effet :** authenticité, ancien. **Prompt :** `visible 16mm film grain, archival texture`. 🎓 Images « d'époque » (C1) — pas sur l'image d'aujourd'hui.
- **Fuite de lumière** (*Light Leak*, `light-leak`) — voiles colorés comme une lumière entrée dans l'appareil. **Effet :** nostalgie, souvenir. **Prompt :** `warm light leaks bleeding in from the edge`.
- **Vignettage** (*Vignette*, `vignette`) — bords assombris. **Effet :** l'œil va au centre. **Prompt :** `subtle dark vignette around the edges`. 🎓 Discrètement, pour centrer l'attention.
- **Aberration chromatique** (*Chromatic Aberration*, `chromatic-aberration`) — franges colorées sur les contours. **Effet :** numérique, malaise, glitch. **Prompt :** `chromatic aberration fringes on edges`. ⚠
- **Distorsions** (*Distortions*, `distortions`) — l'optique courbe, étire ou fait fondre les lignes droites. **Effet :** monde instable. **Prompt :** `barrel distortion bending straight lines`. ⚠ Sur un objet à analyser.
- **Œil de cyclope** (*Cyclope*, `cyclope`) — un fisheye tout près comme un œil géant qui regarde. **Effet :** monstre, surveillance. **Prompt :** `extreme fisheye close to camera like a giant single eye`.

## Voir l'invisible (capteurs et coupes)

- **Infrarouge** (*Infrared*, `infrared`) — image en infrarouge : feuillages blancs, ciels sombres. **Effet :** étrange, scientifique. **Prompt :** `infrared photography look, white foliage, dark sky`. 🎓 Ce que « voit » un capteur infrarouge.
- **Vision nocturne** (*Night Vision*, `night-vision`) — image verte amplifiée, granuleuse. **Effet :** surveillance, nuit. **Prompt :** `green night vision camera view`. 🎓 Caméra de surveillance, détecteur de présence.
- **Thermique** (*Thermal*, `thermal`) — les températures en fausses couleurs. **Effet :** voir la chaleur. **Prompt :** `thermal camera view, false colors from blue cold to white hot`. 🎓 **Pertes de chaleur d'un bâtiment, moteur qui chauffe, énergie thermique** (chaînes d'énergie).
- **Rayons X** (*X-Ray*, `x-ray`) — on voit à travers l'enveloppe. **Effet :** révéler la structure cachée. **Prompt :** `x-ray view revealing the internal parts of [object]`. 🎓 **Voir dans le boîtier** : batterie dans le mât, carte dans le robot.
- **Photogrammétrie** (*Photogrammetry*, `photogrammetry`) — un objet reconstruit en 3D à partir de photos, souvent visible en nuage de points. **Effet :** numérique, jumeau numérique. **Prompt :** `photogrammetry scan reconstruction of [object], point cloud resolving`. 🎓 Jumeau numérique, scanner 3D.
- **Interface flottante (HUD)** (*Floating UI*, `floating-ui`) — étiquettes, données, cadres d'interface posés dans l'espace de la scène. **Effet :** technologie, lecture augmentée. **Prompt :** `floating holographic UI labels pointing at parts of [object]`. 🎓 **Afficher les mesures d'un capteur près de lui** ; les étiquettes = mots du schéma.
- **Typographie cinétique** (*Typography*, `typography`) — les mots deviennent des objets dans la scène. **Effet :** le texte joue. **Prompt :** `kinetic typography integrated in the scene`. 🎓 Le mot du lexique qui apparaît au bon moment (court, lisible).

## Transformations

- **Fondu morphing** (*Morph*, `match-morph`) — une forme devient une autre par transition morphing. **Effet :** continuité, filiation. **Prompt :** `morph transition from [A] into [B]`. 🎓 **Évolution d'un objet (C1)** : le téléphone fixe devient smartphone.
- **Morphing** (*Morphing*, `morphing`) — déformation continue d'un sujet en un autre. **Effet :** métamorphose. **Prompt :** `smooth morphing of [A] into [B]`.
- **Transformation** (*Transformation*, `transformation`) — une matière change d'état en continu (glace en eau, bois en métal). **Effet :** cycle, matière. **Prompt :** `continuous material transformation of [object] from [material A] to [material B]`. 🎓 Matériaux : changement d'état, recyclage.
- **Duplication** (*Duplication*, `duplication`) — le même sujet plusieurs fois dans le cadre, en corps solides. **Effet :** clones, choix multiples. **Prompt :** `the same person appears three times in the frame`.
- **Jumeau selfie** (*Selfie Twin*, `selfie-twin`) — deux fois le même visage dans un selfie à bout de bras. **Effet :** double, humour. **Prompt :** `selfie with two identical faces of the same person`.
- **Lévitation** (*Levitation*, `levitation`) — un corps ou un objet flotte. **Effet :** magie, apesanteur. **Prompt :** `[object] levitating above the table`. 🎓 Vue éclatée : les pièces qui flottent au-dessus de l'objet.
- **Chute flottante** (*Floating Fall*, `floating-fall`) — un corps qui tombe très lentement, cheveux et vêtements retardés. **Effet :** rêve, suspens. **Prompt :** `body falling in slow floating drop`.
- **Portail objet** (*Object Portal*, `object-portal`) — un objet (sac, écran, porte) mène à un autre monde. **Effet :** passage magique. **Prompt :** `reaching into [object] that opens onto [another world]`. 🎓 Entrer dans l'écran pour suivre une donnée.
- **Anthropomorphisme** (*Anthropo*, `anthropo`) — un objet ou un animal joue comme un acteur humain. **Effet :** humour, empathie. **Prompt :** `[object] behaving like a human character`. 🎓 Un robot ou un capteur personnage-guide (dessin animé).
- **Changement de format** (*Ratio Switch*, `ratio-switch`) — le format d'image change pendant le film (4:3 vers large). **Effet :** événement, passage d'époque. **Prompt :** `aspect ratio expands from 4:3 to widescreen at [moment]`.

## Collages, textures, composites

- **Double exposition** (*Double Exposure*, `double-exposure`) — deux images superposées en transparence. **Effet :** pensée, souvenir, lien. **Prompt :** `double exposure blending [A] and [B]`. 🎓 Superposer l'objet réel et son schéma.
- **Collage** (*Collage*, `collage`) — images découpées assemblées. **Effet :** fait main, explication graphique. **Prompt :** `animated paper collage of photos and shapes`.
- **Techniques mixtes** (*Mixed Media*, `mixed-media`) — prise de vue réelle, dessin, texte et archives sur un même plan. **Effet :** documentaire inventif. **Prompt :** `mixed media: live action with hand-drawn annotations`. 🎓 Photo réelle + flèches dessinées + mots du schéma.
- **Diorama** (*Diorama*, `diorama`) — scène miniature en volume, comme une maquette. **Effet :** jouet, vue d'ensemble. **Prompt :** `miniature diorama of [scene]`. 🎓 Maquette d'un quartier, d'une maison domotique.
- **Boîte à ombres** (*Shadow Box*, `shadow-box`) — récit en découpes superposées, la profondeur par plans de silhouettes. **Effet :** conte, théâtre d'ombres. **Prompt :** `layered paper cut-out shadow box scene`.
- **Masquage** (*Masking*, `masking`) — un cache (forme, viseur, fenêtre graphique) rend le regard visible. **Effet :** focalisation. **Prompt :** `circular mask revealing only [detail]`. 🎓 Iris sur la pièce dont on parle (en CSS : `clip-path`).
- **Autocollant décollé** (*Sticker Peel*, `sticker-peel`) — l'image se soulève comme un autocollant. **Effet :** transition ludique. **Prompt :** `image peels off like a sticker revealing the next scene`.
- **Projections** (*Projections*, `projection-mapping`) — images projetées sur un volume ou un visage. **Effet :** spectacle, habillage. **Prompt :** `projection mapping onto [building]`.
- **Kaléidoscope** (*Kaleidoscope*, `kaleidoscope`) — image répétée en symétries rotatives. **Effet :** psychédélique, ornement. **Prompt :** `kaleidoscopic mirrored pattern`. ⚠
- **Images génératives** (*Generative*, `generative`) — formes qui naissent d'une règle, de particules, d'itérations. **Effet :** le système fabrique l'image. **Prompt :** `generative patterns growing by rule`. 🎓 Un algorithme qui dessine (lien programmation).
- **Particules** (*Particles*, `particles`) — l'air se remplit de petits éléments comptables : poussière, étincelles, pollen. **Effet :** vie, magie, matière. **Prompt :** `drifting particles in the air`. 🎓 Rendre visible un flux (électrons, gouttes) — sobrement.
- **Bulles** (*Bubbles*, `bubbles`) — bulles de savon qui réfractent le sujet. **Effet :** légèreté, enfance. **Prompt :** `soap bubbles floating, rainbow refractions`.

## Effets de mouvement et de trace

- **Ralenti à fente (slit-scan)** (*Slit-Scan*, `slit-scan`) — l'image balayée tranche par tranche : tunnels de lumière, étirements. **Effet :** voyage dans le temps. **Prompt :** `slit-scan light tunnel`. ⚠
- **Écho** (*Echo Print*, `echo-print`) — traînée fantôme décalée dans le temps. **Effet :** mouvement décomposé. **Prompt :** `echo trail, ghosted afterimages of the motion`. 🎓 Décomposer la trajectoire d'un bras robot.
- **Zootrope** (*Zoetrope*, `zoetrope`) — une action en tranches stroboscopiques, comme les images d'un mouvement. **Effet :** voir les étapes. **Prompt :** `zoetrope stroboscopic slices of a spinning motion`. 🎓 **Décomposer un mouvement** (cycle d'un moteur, d'un engrenage) en étapes fixes.
- **Wigglegramme** (*Wigglegram*, `wigglegram`) — deux ou trois vues alternées très vite donnent un relief. **Effet :** 3D bricolée. **Prompt :** `wigglegram stereo alternating frames`. ⚠ Alternance rapide.
- **Rétroaction vidéo** (*Feedback*, `feedback`) — caméra filmant son propre écran : image en abîme. **Effet :** vertige, psychédélique. **Prompt :** `video feedback recursive tunnel`. ⚠
- **Datamosh** (*Datamosh*, `datamosh`) — compression vidéo cassée exprès : pixels qui coulent. **Effet :** glitch, rupture. **Prompt :** `datamosh glitch transition`. ⚠ Clignotements.
- **Flash lumineux** (*Light Flash*, `light-flash`) — éclair blanc en transition ou en accent. **Effet :** choc, souvenir. **Prompt :** `quick white light flash transition`. ⚠ Un seul, jamais en série.
- **État modifié** (*Altered State*, `altered-state`) — l'esprit devient le lieu : traînées, rémanences, couleurs fausses, temps instable. **Effet :** rêve, vertige. **Prompt :** `altered state visuals, smeared afterimages`. ⚠ Hors sujet en classe.
- **Argus (mille yeux)** (*Argus*, `argus`) — le cadre se remplit de regards : yeux multiples, nuée de points de vue. **Effet :** surveillance totale. **Prompt :** `frame filled with many watching eyes`. 🎓 Débat sur la surveillance (thème 1) — image forte, à doser.
- **Casse et vol** (*Smash and Grab*, `smash-and-grab`) — impact comme couverture : verre, saisie, caméra chaotique. **Effet :** violence soudaine. **Prompt :** `chaotic handheld smash and grab`. ⚠ Violence.
- **Cinémagraphe** (*Cinemagraph*, `cinemagraph`) — photo immobile où un seul détail bouge en boucle. **Effet :** fascination, attention sur ce qui bouge. **Prompt :** `cinemagraph, still photo with only [element] moving`. 🎓 **Tout est fixe sauf le flux étudié** (l'hélice, l'eau) — bouton d'arrêt (WCAG 2.2.2).
