# objet3d — un objet en 3D que l'élève fait tourner

Créé le 28/11/2026 (skill `threejs-objet-3d-pedagogique`). Premier usage : le vélo-cargo de 5e_C3.1
(`theme-1-…/5e/5e_C3.1/`, volet `#vc3dVolet`) ; le 05/12/2026, le presse-papier du TP 4e de l'atelier CAO, avec la
coupe. Une seule copie pour tout le site.

| Fichier | Rôle | Chargé |
|---|---|---|
| `objet3d-amorce.js` | 2 Ko : branche le bouton de chaque figure ; charge le reste au clic | avec la page (`defer`) |
| `objet3d.css` | la figure, l'affiche, les pastilles, le bouton, l'impression | avec la page |
| `objet3d.js` | three.js 0.187.0 + la vue (711 Ko, 184 Ko compressé), **un script classique** | au clic seulement |
| `source/` | `objet3d.src.js` (la vue), `realiste.src.js` (le rendu réaliste), `gestes.src.js` (ses trois gestes), `package.json`, `construire.sh` | jamais (sources) |

Ne pas modifier `objet3d.js` à la main : modifier `source/objet3d.src.js`, puis `sh source/construire.sh` (npm, esbuild).
`source/node_modules/` n'entre pas dans le dépôt (`.gitignore`). La licence MIT de three.js reste en fin de `objet3d.js`.

## Pourquoi un script classique

Pascal emporte le site sur une clé ou le réseau du collège : les pages s'ouvrent alors en `file://`, où le navigateur
refuse les modules ES (`<script type="module">` qui importe) et `fetch()`. D'où un seul script IIFE (esbuild), et le
modèle `.glb` fourni en base64 dans un script (`window.MODELE_X = "…"`), lu par `GLTFLoader.parse`.

## Dans une page

```html
<!-- dans <head> (chemins relatifs à la page) -->
<link rel="stylesheet" href="../../../../_ressources-communes/objet3d/objet3d.css">
<script src="../../../../_ressources-communes/objet3d/objet3d-amorce.js" defer></script>

<figure class="o3d" id="vc3d" data-o3d-moteur="../../../../_ressources-communes/objet3d/objet3d.js"
 data-o3d-modele="Images/velo_cargo_3d_modele.js" data-o3d-global="MODELE_VELO_CARGO" data-o3d-aide="vc3dAide"
 data-o3d-options='{"direction":[-0.7,0.5,-1.3],"etiquettes":[{"piece":"batterie","numero":1}]}'>
  <picture>
    <source media="(max-width: 600px)" srcset="Images/…_affiche_etroite.png">
    <img src="Images/…_affiche.png" width="800" height="600" loading="lazy" alt="…ce que montre l'image, pastilles comprises">
  </picture>
</figure>
<button type="button" class="o3d-btn" aria-controls="vc3d" hidden>🔄 Tourner … en 3D</button>
<p class="o3d-aide" id="vc3dAide">Fais glisser pour tourner ; molette ou deux doigts pour zoomer. Au clavier : flèches
pour tourner, + et − pour zoomer, 0 pour revenir au départ.</p>
<ol>…la légende des pastilles, avec les mots du schéma…</ol>
```

- **`direction`** : d'où l'on regarde au départ (axes du glTF : Y en haut ; Z = −Y de Blender). La distance se calcule :
  tous les points de l'objet tiennent dans l'image, avec 12 % de marge.
- **`etiquettes`** : une pastille par pièce (`piece` = nom de l'objet dans le modèle). Elle se pose sur l'objet vide
  `repere_<piece>` s'il existe (à placer dans Blender, sur une face que la vue de départ montre), sinon sur le point de
  la pièce le plus proche du centre de sa boîte. Une pastille dont la pièce est cachée par une autre s'estompe.
  **Les numéros se touchent** (clé de voûte n°392, 20/12/2026) : sur l'image fixe comme dans la vue, toucher une
  pastille affiche son nom, lu dans la légende qui suit la figure — bloc posé par `_outils/film_reperes/poser.py`,
  positions des deux affiches dans `_outils/film_reperes/reperes.json` (skill `film-reperes-touchables`).
- **Le bouton** est sous la figure (posé sur l'image, il en cachait le bas à 390 px). Il reste après l'ouverture et
  devient « ↺ Revenir à la vue de départ ». Le focus passe à la vue, qui se tourne aussi au clavier.
- **Sans WebGL** : pas de bouton, l'affiche reste, l'aide le dit. **À l'impression** : l'affiche.
- Rien ne tourne seul ; rendu à la demande ; sous « moins de mouvement », pas d'inertie ; pas de déplacement latéral.
- **Au téléphone** (600 px et moins), le volet `details.o3d-volet` prend toute la largeur de l'écran, quels que soient les cadres autour de lui
  (`margin-inline:calc(50% - 50vw + 10px)`) : il faut donc des cadres centrés, et aucun parent en `overflow:hidden`. Le volet d'un film fait de même.

## La coupe (05/12/2026 — presse-papier du TP 4e, atelier CAO)

Option `coupe` dans `data-o3d-options` : `{"normale": [x, y, z], "aide": "…", "libelle": "…", "fermer": "…",
"curseur": "…"}` (seule `normale` est utile : le reste a ses libellés par défaut). Une fois la vue ouverte — jamais
avant —, l'amorce pose sous le bouton de la 3D un bouton à bascule **✂️ Voir en coupe** (`aria-pressed`) et un curseur
**Déplacer la coupe** ; la phrase `aide` s'affiche pendant la coupe.

- **La moitié qui s'en va** est celle du côté de `normale` : la tourner vers la caméra de départ (`direction`).
- **La matière coupée est bouchée et hachurée** (technique du pochoir de three.js) : sans bouchon, un solide coupé se
  lit comme une coque vide. Chaque pièce (objet de premier niveau du modèle) doit être **fermée** ; ses maillages sont
  réunis pour le compte (le dé a deux maillages : le corps et le fond des points).
- **Deux pièces de couleurs différentes se hachurent dans deux sens**, comme sur un dessin technique ; les traits
  gardent le même écart **à l'écran** (12 px), quel que soit le zoom ou l'écran.
- Rien ne bouge seul (n°175) : le plan ne se déplace qu'au curseur. Une pastille dont le repère part avec la moitié
  retirée se cache. À l'impression : l'affiche, sans la coupe.
- Banc : `atelier-cao/tests_objet3d_presse_papier.py` (52 cas, dont les cotes du TP lues dans le maillage).

## Le rendu réaliste (24/12/2026)

Pascal : « les modèles 3D devraient être réalistes et ultra premium ». L'objet à tourner devient **celui du film** de la page, encore
plus vrai de près. Option `"rendu": "realiste"` dans `data-o3d-options`, et un modèle fabriqué par `_outils/objet3d/realiste/`.
**Sans l'option, rien ne change** : les objets d'avant se dessinent au point près comme avant.

### Poser un objet dont `objet.js` est prêt

La source d'un objet est `_outils/objet3d/objets/<nom>/objet.js` (les pièces, prises dans le film ou dessinées avec `kit.js` et
`pieces_vraies.js` ; où pointer chaque numéro ; la vue de départ). Une commande fait le reste, en quatre minutes environ :

```bash
python3 _outils/objet3d/realiste/poser_objet.py lampadaire        # pekin, hangzhou, velo_cargo, station, lampadaire, composants, presse_papier, mbot, jardin
python3 _outils/objet3d/realiste/poser_objet.py lampadaire --depuis page        # reprendre à une étape : exporter, cuire, emballer, page, affiches, numeros
```

| Étape | Outil | Ce qui sort |
|---|---|---|
| exporter | `exporter.mjs` | les triangles de l'objet (`--arbre` : retrouver un morceau de film) |
| cuire | `cuire.py` | la lumière indirecte, rangée dans les sommets ; l'ombre au sol ; d'où chaque numéro se voit |
| emballer | `emballer.mjs` | le modèle de la page (`Images/…_3d_modele.js`), 2,5 Mo au plus : il recommence plus léger s'il le faut |
| page | — | dans la figure : `"rendu": "realiste"`, la `direction` ; pièces, numéros et coupe gardés ; affiches en `.webp` |
| affiches | `affiches.py` | les deux images fixes, au meilleur rendu |
| numeros | `film_reperes/poser.py` | leur place dans `reperes.json`, et le bloc de la page |

Elle s'arrête si une pièce numérotée de la page manque à l'objet, ou si l'un a une coupe et pas l'autre. **Reste à la main** : le texte
alternatif et la phrase « Maquette… », le banc du lot (`b.modele(None, [...], page, "vue-…")` : il lit le modèle de la page, il n'y a plus de
.glb à garder), `SOURCES_MEDIAS.md`, l'ancien générateur `_generation/objet_3d_<nom>/` à retirer, puis l'index, l'audit et le hors-ligne.
L'en-tête de chaque outil dit le détail ; `python3 …/poser_objet.py <nom> --vite` donne un brouillon à regarder, pas à livrer.

### Les trois gestes (posés par la vue, une fois ouverte : la page n'a rien à écrire)

- **S'approcher** : toucher un numéro montre son nom (n°392) et la vue glisse vers sa pièce ; on tourne alors autour d'elle. Le toucher encore,
  « 0 » ou « ↺ » ramènent. Chaque ligne de la légende vaut son numéro (🔍, au doigt et au clavier). Un objet peut dire d'où regarder une
  pièce : `vues: { carte: [0.1, 0.1, 1], sonde: { de: [0.3, 0.5, 1], k: 0.8, vers: [x, y, z] } }` dans `objet.js` (`k` < 1 : de plus près).
- **🎯 Interroge-moi** : « Touche : la pompe ». L'élève touche le numéro ou la pièce elle-même. Les noms viennent de la légende (coupés à la
  première virgule, parenthèse, « : » ou « qui ») ; l'article vient d'une liste de mots, `GENRES` dans `gestes.src.js` — un mot absent s'en passe,
  on l'ajoute là. Pendant l'interrogation, la légende, les bulles et les étiquettes lues se taisent. Rien n'est noté ni enregistré.
- **Zoomer** vers ce qu'on montre : la molette, deux doigts ou « + » mènent tout près de la surface visée, jamais dedans.
- Sous « moins de mouvement », et sur un poste lent, la vue change d'un coup. Le bouton de l'interrogation n'apparaît que si la légende nomme
  au moins trois pièces. Pour un banc : `figure.objet3d` est la vue (`controles`, `gestes.toucher(n)`, `gestes.ici()`, `gestes.ouEst(n)`).

### Ce que fait la vue

- **La lumière** : un studio construit en code (panneaux doux, murs, sol) qui se reflète dans les matières ; une lumière principale et
  son ombre ; et la lumière indirecte calculée d'avance (`COLOR_0`), qui n'assombrit que les creux, jamais ce qui est au soleil.
- **Quand la main s'arrête**, seize images presque pareilles s'ajoutent, une par rafraîchissement de l'écran : bords nets,
  ombres douces ; puis plus rien ne se calcule (n°175).
- **Le fond** est dans `objet3d.css` : un studio clair ; canevas et affiches restent transparents, rien de sombre sur le papier.
- **Poste lent** : WebGL calculé par le processeur, ou première image trop longue → image moins fine pendant le geste, pleine dès qu'il
  s'arrête ; plus d'ombre calculée (celle des sommets la remplace) ni d'inertie. L'élève n'en sait rien.
- **La coupe** marche aussi : l'objet dit `coupe: [x, y, z]` à l'exporteur (la même normale que la figure) ; le modèle apporte alors ses
  morceaux fermés et une seconde lumière (`COLOR_1`), l'objet ouvert.
- **Pour un banc ou une image** : `"finesse": "haute"` ou `"basse"` force un mode, `"passes": 1` saute l'affinage. Jamais dans une page.
- Bornes tenues par le banc commun : 2,5 Mo, 130 000 triangles, 60 dessins par image ; un métal y est un vrai métal.

## Les pièges déjà rencontrés (28/11/2026)

- `display:block` l'emporte sur l'attribut `hidden` : `.o3d img[hidden]` et `.o3d-btn[hidden]` le remettent.
- Une matière glTF sans `metallicFactor` est **métallique** : noire sans carte d'environnement. Exporter Metallic = 0 ;
  la vue ramène à 0 ce qui aurait échappé (avec un avertissement en console).
- `reset()` d'OrbitControls juste après un glisser : l'inertie continuait de tourner. La vue coupe l'inertie le temps
  du retour.
- L'affiche doit être rendue à la taille où elle s'affiche, sinon les pastilles tombent à 8 px sur un téléphone : d'où
  deux affiches (800 × 600 et 360 × 270, rendues ×2).
- Un fichier écrit dans la session puis aussitôt envoyé sur le poste de Pascal peut partir dans son ancienne version :
  vérifier sur le poste (empreinte) avant de lancer Blender.

## Vérifier

Le banc du lot (`tests_objet3d_velo_cargo.py` pour le vélo-cargo) : `file://`, réseau coupé, rien avant le clic, clic,
glisser, flèches, « 0 », bouton de retour, impression, sans WebGL, 390 px. Non vérifié par un banc : la fluidité sur les
vieux postes du collège (se regarde en classe).
