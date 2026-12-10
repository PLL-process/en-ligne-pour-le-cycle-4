# 4. Lumière — 41 techniques (`lighting`)

Fiche d'origine : `https://melies.co/cinematic-techniques/lighting/<slug>`. Même format que le fichier 1.

**Règle maîtresse** : pour un élève qui lit mal, une image **claire et douce** se lit mieux qu'une image dramatique.
Défaut d'un film pédagogique : éclairage trois points doux ou lumière naturelle, fond clair. Le clair-obscur se réserve
à une intention (mystère d'une situation déclenchante), jamais à l'objet qu'on analyse.

## Le schéma d'éclairage de base

- **Éclairage trois points** (*Three-Point Lighting*, `three-point-lighting`) — lumière principale, débouchage, contre-jour. **Effet :** sujet net, détaché du fond. **Prompt :** `classic three-point lighting: key, fill and back light`. 🎓 Rendu Blender d'un objet : la base.
- **Lumière principale** (*Key Light*, `key-light`) — la source qui modèle le sujet. **Effet :** fixe le volume et l'humeur. **Prompt :** `soft key light from 45 degrees`.
- **Débouchage** (*Fill Light*, `fill-light`) — lumière douce qui adoucit les ombres de la principale. **Effet :** lisibilité, douceur. **Prompt :** `gentle fill light lifting the shadows`. 🎓 Ombres lisibles = détails lisibles.
- **Contre-jour** (*Backlight*, `backlight`) — lumière derrière le sujet. **Effet :** silhouette, halo, séparation du fond. **Prompt :** `strong backlight behind [subject], glowing edges`.
- **Liseré** (*Rim Light*, `rim-light`) — fine ligne lumineuse sur le contour. **Effet :** découpe premium. **Prompt :** `thin rim light outlining [subject]`. 🎓 Détacher un objet sombre d'un fond sombre.
- **Lumière rasante arrière (kicker)** (*Kicker*, `kicker`) — accent latéral arrière sur une joue ou une arête. **Effet :** relief, énergie. **Prompt :** `kicker light grazing the side of [subject]`.
- **Lumière de cheveux** (*Hair Light*, `hair-light`) — lumière d'en haut à l'arrière sur la chevelure. **Effet :** éclat, séparation. **Prompt :** `hair light from above and behind`.
- **Reflet dans l'œil** (*Eye Light*, `eye-light`) — petite source qui fait briller le regard. **Effet :** vie. **Prompt :** `catchlight in the eyes`.

## Ambiances et contrastes

- **Éclairage haute tonalité** (*High-Key Lighting*, `high-key`) — image claire, peu d'ombres. **Effet :** optimisme, clarté. **Prompt :** `high-key lighting, bright and even, minimal shadows`. 🎓 **Le défaut pour une explication.**
- **Éclairage basse tonalité** (*Low-Key Lighting*, `low-key`) — dominante sombre, quelques zones éclairées. **Effet :** mystère, tension. **Prompt :** `low-key lighting, deep shadows, single source`. ⚠ Masque les détails.
- **Clair-obscur** (*Chiaroscuro*, `chiaroscuro`) — contraste fort entre ombre et lumière. **Effet :** dramatique, pictural. **Prompt :** `chiaroscuro lighting, strong contrast between light and shadow`.
- **Éclairage Rembrandt** (*Rembrandt Lighting*, `rembrandt`) — triangle de lumière sur la joue côté ombre. **Effet :** portrait classique, sérieux. **Prompt :** `Rembrandt lighting, small triangle of light on the shadow cheek`.
- **Éclairage papillon** (*Butterfly Lighting*, `butterfly-lighting`) — source haute de face, ombre en papillon sous le nez. **Effet :** beauté, glamour. **Prompt :** `butterfly lighting from above the lens`.
- **Éclairage en boucle** (*Loop Lighting*, `loop-lighting`) — petite ombre du nez en boucle vers la joue. **Effet :** portrait flatteur et naturel. **Prompt :** `loop lighting, key slightly to the side and above`.
- **Éclairage partagé** (*Split Lighting*, `split-lighting`) — visage coupé en deux : moitié éclairée, moitié dans l'ombre. **Effet :** dualité. **Prompt :** `split lighting, half the face lit, half in shadow`.
- **Éclairage court** (*Short Lighting*, `short-lighting`) — on éclaire le côté du visage le plus loin de la caméra. **Effet :** visage affiné, sérieux. **Prompt :** `short lighting on the far side of the face`.
- **Éclairage large** (*Broad Lighting*, `broad-lighting`) — on éclaire le côté le plus proche de la caméra. **Effet :** ouverture, visage élargi. **Prompt :** `broad lighting on the side facing camera`.
- **Silhouette** (*Silhouette*, `silhouette`) — sujet noir sur fond clair. **Effet :** forme pure, anonymat. **Prompt :** `[subject] in full silhouette against a bright sky`. 🎓 Reconnaître un objet à sa forme (devinette d'ouverture).
- **Projecteur** (*Spotlight*, `spotlight`) — un cercle de lumière isole le sujet. **Effet :** focalisation, scène. **Prompt :** `single spotlight isolating [subject] in darkness`. 🎓 Isoler la pièce dont on parle (en 2D : assombrir le reste).
- **Lumière camée** (*Cameo Lighting*, `cameo-lighting`) — sujet éclairé, fond complètement noir. **Effet :** isolement, gravité. **Prompt :** `cameo lighting, subject lit, background pure black`.
- **Révélation lumineuse** (*Epiphany*, `epiphany`) — la lumière change au moment où le personnage comprend. **Effet :** prise de conscience rendue visible. **Prompt :** `light slowly brightens on [subject]'s face as they realize`. 🎓 Le « déclic » d'une situation-problème.
- **Lumière glamour** (*Glam*, `glam`) — beauté de magazine : sources larges, peau lisse, reflets. **Effet :** luxe. **Prompt :** `glamour beauty lighting, large soft sources, flawless`.

## Lumières motivées et naturelles

- **Lumière motivée** (*Motivated Lighting*, `motivated-lighting`) — chaque lumière semble venir d'une source du décor. **Effet :** réalisme. **Prompt :** `motivated lighting from the [lamp / window] in the scene`.
- **Sources dans le champ** (*Practical Lighting*, `practical-lighting`) — lampes, écrans, enseignes visibles qui éclairent vraiment. **Effet :** vie, ambiance. **Prompt :** `practical lights visible in frame illuminating the scene`. 🎓 L'écran d'un ordinateur qui éclaire le visage de l'élève.
- **Lumière disponible** (*Available Light*, `available-light`) — seulement la lumière déjà là. **Effet :** documentaire. **Prompt :** `available light only, natural documentary look`.
- **Ambiance naturelle** (*Naturalistic Ambient*, `naturalistic-ambient`) — lumière douce et crédible, sans effet. **Effet :** vérité, calme. **Prompt :** `naturalistic ambient light, soft and believable`. 🎓 Bon défaut pour une image réaliste de situation déclenchante.
- **Lumière réfléchie** (*Bounce Light*, `bounce-light`) — la source rebondit sur un mur ou un réflecteur. **Effet :** douceur enveloppante. **Prompt :** `soft bounce light from a white wall`.
- **Lumière dure** (*Hard Light*, `hard-light`) — petite source, ombres nettes. **Effet :** soleil, dureté, graphisme. **Prompt :** `hard light, crisp defined shadows`.
- **Lumière douce** (*Soft Light*, `soft-light`) — grande source diffuse, ombres floues. **Effet :** douceur, lisibilité. **Prompt :** `large soft diffused light, gentle shadows`. 🎓 Défaut d'un rendu d'objet.
- **Lumière latérale** (*Side Lighting*, `side-lighting`) — source de côté. **Effet :** texture, relief. **Prompt :** `side lighting revealing texture`. 🎓 Montrer un état de surface, un relief imprimé en 3D.
- **Lumière zénithale** (*Top Light*, `top-light`) — source au-dessus. **Effet :** orbites sombres, dureté ; ou interrogatoire. **Prompt :** `top light from directly above`.
- **Éclairage par en dessous** (*Underlighting*, `under-light`) — source sous le visage. **Effet :** inquiétant, fantastique. **Prompt :** `light from below the face`. ⚠ Effet « horreur ».
- **Éclairage croisé** (*Cross Lighting*, `cross-lighting`) — deux sources opposées sur les côtés. **Effet :** relief marqué. **Prompt :** `cross lighting from two opposite sides`.
- **Lumière de fenêtre** (*Window Light*, `window-light`) — lumière du jour à travers une fenêtre. **Effet :** intime, naturel. **Prompt :** `soft window light falling across [subject]`.
- **Lumière de bougie** (*Candlelight*, `candlelight`) — flamme comme seule source. **Effet :** chaleur, époque ancienne. **Prompt :** `lit only by candlelight, warm flicker`. 🎓 Évolution de l'éclairage (C1) : de la bougie à la DEL.
- **Néons dans le champ** (*Neon Practicals*, `neon-practical`) — enseignes au néon comme sources colorées. **Effet :** ville la nuit, modernité. **Prompt :** `neon signs casting colored light`.

## Heures et lumières du jour

- **Heure dorée** (*Golden Hour*, `golden-hour`) — juste après le lever ou avant le coucher du soleil. **Effet :** chaleur, beauté, nostalgie. **Prompt :** `golden hour, low warm sun, long shadows`. 🎓 Martinique : très courte (soleil tropical), à demander explicitement.
- **Heure bleue** (*Blue Hour*, `blue-hour`) — juste avant le lever ou après le coucher. **Effet :** calme, mélancolie, lumières de ville. **Prompt :** `blue hour, deep blue sky, city lights turning on`. 🎓 Le lampadaire qui s'allume (capteur de luminosité).
- **Lumière tamisée par les feuilles** (*Dappled Light*, `dappled-light`) — taches de soleil à travers le feuillage. **Effet :** nature, douceur. **Prompt :** `dappled sunlight through leaves`. 🎓 Jardin connecté, ombrage d'un panneau solaire.
- **Gobo** (*Gobo Lighting*, `gobo-lighting`) — ombre découpée projetée (stores, motif). **Effet :** décor suggéré, tension. **Prompt :** `gobo pattern of window blinds projected on the wall`.
- **Lumière volumétrique** (*Volumetric Light*, `volumetric-light`) — rayons visibles dans la brume ou la poussière. **Effet :** sacré, profondeur. **Prompt :** `volumetric light rays through haze`.
