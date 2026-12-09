# 12. Looks de genre — 27 techniques (`genre-looks`)

Fiche d'origine : `https://melies.co/cinematic-techniques/genre-looks/<slug>`. Même format que le fichier 1.

**Règle maîtresse** : un genre est un **ensemble cohérent** de choix (lumière, couleur, caméra, décor). Il sert un
récit (situation déclenchante, accroche), jamais l'explication elle-même. Les genres sombres ou inquiétants se
réservent à une intention dite ; pour un film d'explication, le genre par défaut est **documentaire** ou **animation**.

## Genres du cinéma

- **Film noir** (*Film Noir*, `film-noir`) — noir et blanc contrasté, ombres de stores, ville la nuit. **Effet :** enquête, fatalité. **Prompt :** `classic film noir, black and white, venetian blind shadows`. 🎓 Une « enquête » sur une panne (ton ludique).
- **Néo-noir** (*Neo-Noir*, `neo-noir`) — le noir en couleur : néons, pluie, nuit urbaine. **Effet :** modernité inquiète. **Prompt :** `neo-noir, neon-lit rainy night, saturated shadows`.
- **Expressionnisme allemand** (*German Expressionism*, `german-expressionism`) — décors tordus, ombres peintes, angles faux. **Effet :** cauchemar, folie. **Prompt :** `German expressionist set, distorted angles, painted shadows`.
- **Giallo** (*Giallo*, `giallo-look`) — couleurs primaires saturées, suspense stylisé italien. **Effet :** angoisse esthétique. **Prompt :** `giallo style, saturated reds and greens`. ⚠
- **Western spaghetti** (*Spaghetti Western*, `spaghetti-western`) — très gros plans des yeux, grands espaces, soleil dur. **Effet :** duel, attente. **Prompt :** `spaghetti western, extreme close-up of eyes, harsh sun`.
- **Images trouvées** (*Found Footage*, `found-footage-look`) — images d'amateur « retrouvées » : caméscope, horodatage. **Effet :** réalisme brut. **Prompt :** `found footage camcorder look with timestamp`. ⚠ Faux document : jamais présenté comme vrai.
- **Cinéma vérité** (*Cinéma Vérité*, `cinema-verite`) — caméra légère au milieu du réel, sans mise en scène. **Effet :** authenticité. **Prompt :** `cinéma vérité, handheld observational`.
- **Nouvelle Vague** (*French New Wave*, `french-new-wave`) — tournage en rue, faux raccords, liberté. **Effet :** spontanéité, jeunesse. **Prompt :** `French New Wave style, street shooting, jump cuts, black and white`.
- **Wuxia** (*Wuxia*, `wuxia-look`) — arts martiaux en apesanteur, bambous, soies. **Effet :** grâce, légende. **Prompt :** `wuxia, flying through bamboo forest, flowing silk`.
- **Tech noir** (*Tech Noir*, `tech-noir`) — noir et technologie : écrans, machines, menace numérique. **Effet :** inquiétude technologique. **Prompt :** `tech noir, cold screens and machines in darkness`. 🎓 Cybersécurité (thème 1), avec mesure.
- **Gothique sudiste** (*Southern Gothic*, `southern-gothic`) — chaleur moite, maisons délabrées, secrets. **Effet :** malaise lent. **Prompt :** `southern gothic, humid decay, sun-bleached porch`.
- **Horreur cosmique** (*Cosmic Horror*, `cosmic-horror-look`) — l'humain minuscule face à l'immense inconnu. **Effet :** vertige. **Prompt :** `cosmic horror scale, tiny figure before vast unknown`. ⚠
- **Vaporwave** (*Vaporwave*, `vaporwave-look`) — rose et cyan, grilles, statues, années 1980-90 numériques. **Effet :** nostalgie ironique. **Prompt :** `vaporwave aesthetic, pink and cyan grid`.
- **Documentaire** (*Documentary*, `documentary-look`) — images réelles, interviews, plans d'illustration, voix off. **Effet :** crédibilité. **Prompt :** `documentary style with interview and b-roll`. 🎓 **Le défaut** pour une situation déclenchante réelle.
- **Brillance blockbuster** (*Blockbuster Gloss*, `blockbuster-gloss`) — tout est poli, contrasté, héroïque. **Effet :** spectacle. **Prompt :** `blockbuster gloss, polished high-contrast hero shots`.
- **Cinéma d'auteur** (*Arthouse*, `arthouse`) — plans longs, cadres composés, silence. **Effet :** contemplation. **Prompt :** `arthouse film, long static composed shots`.
- **Animation** (*Animation*, `animation`) — dessin animé, 2D ou 3D. **Effet :** clarté, simplification, enfance. **Prompt :** `clean 2D animation style`. 🎓 **Le défaut pour une explication** (Pascal veut des « dessins animés » lisibles).
- **Coulisses** (*BTS*, `bts`) — on montre le tournage : projecteurs, drapeaux, équipe dans le cadre. **Effet :** transparence, fabrication. **Prompt :** `behind the scenes view, lights and crew visible`. 🎓 Montrer comment on a fabriqué une animation (EMI, éducation aux médias).
- **Dreamcore** (*Dreamcore*, `dreamcore`) — souvenirs flous, couleurs pastel, lieux familiers étranges. **Effet :** rêve inquiet. **Prompt :** `dreamcore pastel liminal space`.
- **Dystopie** (*Dystopian*, `dystopian`) — monde contrôlé, gris, surveillé. **Effet :** avertissement. **Prompt :** `dystopian city, grey surveillance state`. 🎓 Débat sur les usages du numérique, avec mesure.
- **Réalisme magique** (*Magical Realism*, `magical-realism`) — un détail merveilleux dans un monde normal, sans explication. **Effet :** poésie. **Prompt :** `magical realism, one impossible detail in an ordinary scene`.
- **Maximalisme** (*Maximalism*, `maximalism`) — tout est plein : couleurs, motifs, objets. **Effet :** exubérance. **Prompt :** `maximalist set, dense patterns and colors`. ⚠ Charge cognitive.
- **Photographie** (*Photography*, `photography`) — rendu photo d'art : instants arrêtés, cadrage photographique. **Effet :** élégance. **Prompt :** `fine art photography look`.
- **Pixel art** (*Pixel Art*, `pixel-art`) — gros pixels, palette réduite, jeu vidéo rétro. **Effet :** jeu, nostalgie. **Prompt :** `pixel art, limited palette, retro game`. 🎓 Lien codage, images numériques (pixels, définition).
- **Laideur assumée** (*Stylistic Suck*, `stylistic-suck`) — amateurisme voulu : zooms hésitants, mauvaise balance des blancs. **Effet :** humour, sincérité. **Prompt :** `deliberately amateur camcorder look`.
- **Jeu vidéo** (*Video Game*, `video-game`) — rendu de jeu : HUD, caméra à la troisième personne, textures temps réel. **Effet :** immersion ludique. **Prompt :** `third-person video game look with HUD`. 🎓 Mode mission : l'univers du jeu pour motiver.
- **Weirdcore** (*Weirdcore*, `weirdcore`) — lieux vides et bizarres, textes étranges, basse qualité voulue. **Effet :** malaise internet. **Prompt :** `weirdcore liminal space with odd text`. ⚠
