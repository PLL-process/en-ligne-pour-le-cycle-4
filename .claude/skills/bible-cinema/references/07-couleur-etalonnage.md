# 7. Couleur et rendu pellicule — 19 techniques (`color`)

Fiche d'origine : `https://melies.co/cinematic-techniques/color/<slug>`. Même format que le fichier 1.

**Règle maîtresse** : dans le dépôt, la couleur **porte du sens** (n°120, n°348 : les couleurs du schéma, telles
quelles ; n°119 : jamais la couleur seule). Un étalonnage « de cinéma » ne doit jamais changer la couleur d'un bloc,
d'une énergie ou d'une information. On étalonne le décor, pas le schéma.

- **Sarcelle et orange** (*Teal and Orange*, `teal-orange`) — ombres bleu-vert, peaux orangées. **Effet :** blockbuster. **Prompt :** `teal and orange color grade`. ⚠ Fausse les couleurs du schéma.
- **Sans blanchiment** (*Bleach Bypass*, `bleach-bypass`) — couleurs ternes, contraste dur, argent. **Effet :** guerre, rudesse. **Prompt :** `bleach bypass look, desaturated, high contrast`.
- **Monochrome** (*Monochrome*, `monochrome`) — une seule teinte ou noir et blanc. **Effet :** passé, épure ; une couleur isolée devient un signal. **Prompt :** `black and white, only [object] in color`. 🎓 Tout en gris sauf le composant étudié : la couleur désigne.
- **Sépia** (*Sepia*, `sepia`) — tons bruns de photo ancienne. **Effet :** archive, passé. **Prompt :** `sepia toned archival look`. 🎓 Objets d'autrefois (C1 : évolution des objets).
- **Désaturation** (*Desaturation*, `desaturation`) — couleurs affaiblies. **Effet :** gravité, froid, fatigue. **Prompt :** `muted desaturated palette`.
- **Sursaturation** (*Hyper-Saturation*, `hyper-saturation`) — couleurs poussées à l'extrême. **Effet :** pop, rêve, publicité. **Prompt :** `hyper-saturated vivid colors`.
- **Bleu froid** (*Cool Blue*, `cool-blue`) — dominante bleue. **Effet :** nuit, technologie, froid. **Prompt :** `cool blue color grade`. 🎓 Ambiance « numérique », salle serveur.
- **Ambre chaud** (*Warm Amber*, `warm-amber`) — dominante dorée. **Effet :** chaleur, souvenir. **Prompt :** `warm amber grade`.
- **Pellicule délavée** (*Filmic Faded*, `filmic-faded`) — noirs relevés, contraste doux. **Effet :** indépendant, nostalgique. **Prompt :** `faded film look, lifted blacks`.
- **Traitement croisé** (*Cross Process*, `cross-process`) — couleurs décalées comme une pellicule développée dans le mauvais bain. **Effet :** clip, années 1990. **Prompt :** `cross-processed film colors, shifted hues`.
- **Nuit américaine** (*Day for Night*, `day-for-night`) — tourner de jour et assombrir en bleu pour faire la nuit. **Effet :** nuit lisible. **Prompt :** `day for night, underexposed blue moonlit look`. 🎓 Montrer un lampadaire « la nuit » en gardant les détails.
- **Équilibre tungstène** (*Tungsten Balance*, `tungsten-balance`) — balance réglée pour ampoule : le jour devient bleu, la lampe neutre. **Effet :** contraste chaud/froid. **Prompt :** `tungsten white balance, blue daylight, neutral lamps`. 🎓 Température de couleur des lampes (DEL chaude ou froide).
- **Gélatine lune** (*Moonlight Gel*, `moonlight-gel`) — lumière bleutée qui imite la lune. **Effet :** nuit poétique. **Prompt :** `blue moonlight gel lighting`.
- **Virage partagé** (*Split Toning*, `split-tone`) — une teinte dans les ombres, une autre dans les hautes lumières. **Effet :** style cohérent. **Prompt :** `split toning, teal shadows, warm highlights`.
- **Étalonnage naturel** (*Natural Grade*, `natural-grade`) — couleurs fidèles, sans parti pris. **Effet :** vérité. **Prompt :** `natural color grade, true-to-life`. 🎓 **Le défaut** : l'objet a ses vraies couleurs.
- **Bascule de couleur** (*Color Shift*, `color-shift`) — la palette change pendant le film (du noir et blanc à la couleur, par exemple). **Effet :** révélation, passage de temps. **Prompt :** `image shifts from black and white to full color`. 🎓 Passage du passé au présent (C1), de « avant » à « après ».
- **Vintage** (*Vintage*, `vintage`) — rendu d'une époque précise : grain, teintes, format. **Effet :** reconstitution. **Prompt :** `1970s vintage film look`.
- **Palette** (*Palette*, `palette`) — un jeu restreint de couleurs imposé à tout (décor, costumes, lumière). **Effet :** cohérence forte. **Prompt :** `restricted palette of [colors] across the whole scene`. 🎓 Notre palette : `palette.json` (n°381).
- **Surexposé** (*Overexposed*, `overexposed`) — image trop claire, blancs brûlés. **Effet :** rêve, éblouissement, souvenir. **Prompt :** `overexposed, blown highlights, dreamy`. ⚠ Efface des détails.
