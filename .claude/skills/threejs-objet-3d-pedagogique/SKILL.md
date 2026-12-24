---
name: "threejs-objet-3d-pedagogique"
description: "Objet technique en 3D que l'élève fait tourner dans une page du dépôt (three.js) — rendu réaliste (vraies matières, arêtes adoucies, lumière calculée), coupe, « Interroge-moi », limite de poids pour les ordinateurs du collège, cotes exactes ; marche hors ligne et en file://. Pas pour un film (Blender), ni un schéma de blocs."
---

# three.js : l'objet en 3D, que l'élève fait tourner

Créé le 28/11/2026 (Pascal : « il faudrait un skill pour chaque application »), avec une page d'essai : un lampadaire
solaire simplifié, pièces aux couleurs de la chaîne d'énergie, ouvert **depuis un fichier local, réseau coupé**.
Premier usage réel le même jour : le **vélo-cargo de 5e_C3.1** (volet `#vc3dVolet`, après le dessin animé).

**La vue existe déjà, ne pas la refaire** : `_ressources-communes/objet3d/` (amorce, CSS, `objet3d.js`, sources ;
mode d'emploi dans son `LISEZMOI.md`). Un nouvel objet = un modèle, deux affiches, une figure dans la page, un banc.
Modèle à suivre depuis le 24/12/2026 : `_outils/objet3d/objets/jardin/objet.js` et `4e_C9.1/tests_objet3d_jardin.py`.

## Le rendu réaliste : la norme depuis le 24/12/2026

Pascal : « les modèles 3D devraient être réalistes et ultra premium (carte Arduino, sonde réaliste, etc.), c'est valable pour les autres
animations en 3D ». Les neuf objets du site ont été refaits ainsi. Un objet neuf passe par là, jamais par des boîtes de couleur.

**Le chemin** : écrire `_outils/objet3d/objets/<nom>/objet.js`, puis `python3 _outils/objet3d/realiste/poser_objet.py <nom>` (quatre minutes ;
`--vite` pour regarder). Le détail des étapes et des options : `_ressources-communes/objet3d/LISEZMOI.md`, « Le rendu réaliste ».

**Ce qui rend un objet vrai** (dans l'ordre de ce que l'œil remarque) :
1. **La vraie pièce, à ses vraies cotes, en millimètres** : une carte UNO de 68,6 mm avec ses barrettes, son port USB, son quartz ; une sonde et ses
   deux pistes ; un relais et son bornier. Les pièces déjà dessinées se prennent dans `_outils/film_3d/pieces_vraies.js` (carte, carte d'extension,
   sonde d'humidité, relais, pompe, batterie, câbles). Agrandir l'électronique dans un grand objet est permis, **et la page le dit**.
2. **Chaque fil arrive quelque part** : d'une borne à une borne, avec son retour. L'élève doit pouvoir le suivre au doigt ; l'en-tête de `objet.js`
   écrit ce circuit. Un tuyau, une courroie, une nappe de même.
3. **Des arêtes adoucies** : rien n'a d'angle vif dans la réalité ; un congé de 0,3 à 2 mm prend la lumière.
4. **De vraies matières** : un métal est un métal (la vue apporte de quoi se refléter), un plastique est mat, le bois et la terre ont un grain.
5. **La lumière dans les creux**, calculée d'avance (`cuire.py`) : c'est elle qui pose l'objet au sol et creuse l'intérieur d'un coffret.
Ni marque, ni logo, ni copie d'un produit du commerce : c'est notre dessin (n°1). Ce qui n'est pas vérifié ne s'écrit pas sur l'objet : une plaque dit une valeur
sûre, ou rien.

**La limite de poids** (les ordinateurs du collège) : 2,5 Mo par modèle (3,3 Mo une fois écrit en base64 dans son script, chargé au clic), 130 000 triangles, 60 dessins par image ; `emballer.mjs` recommence plus
léger tant qu'il dépasse, et le banc commun refuse au-delà. Sur un poste lent, la vue baisse seule sa finesse pendant le geste. Rien ne vient d'Internet.

**« 🎯 Interroge-moi »** : posé par la vue dès que la légende nomme trois pièces ; l'élève touche la pièce demandée. Rien n'est noté. Donc une légende
qui **commence** par le nom de la pièce (« Pompe dans le réservoir »), pas par une phrase.

**Voir dedans** : la coupe d'abord (`coupe` dans `objet.js` et dans la figure) — elle garde chaque pièce à sa place. Une vue éclatée seulement si l'ordre de
montage est ce qu'on apprend : la figure « pièce par pièce » (skill `anatomy`) la fait déjà, avec sa liste ; ne pas faire les deux dans la même page. Une porte ouverte ou un
flanc transparent suffisent souvent (station, borne de Pékin).

**Une pièce aux cotes exactes** (TP de CAO) : une constante par cote, les noms et les formules du Variable Studio de l'élève, et le banc relit les cotes
dans le maillage (`tests_objet3d_presse_papier.py`). S'il faut aussi un fichier à ouvrir dans Onshape ou à imprimer : CadQuery (`pip install cadquery`,
1,7 Go, à retirer après) écrit STEP et STL. Essayé le 24/12/2026 sur la plinthe du presse-papier : 89,000 × 89,000 × 12,985 mm, relus dans le STEP.

**Ce qu'on n'a pas pris** (suite de skills proposée à Pascal le 24/12/2026, enrichie ici plutôt qu'ajoutée) : charger three.js ou un modèle depuis Internet (le
site marche en `file://`) ; WebGPU (absent de bien des postes) ; une rotation automatique (n°175).

**Regarder avant de livrer** : la vue de départ, chaque numéro de près, la coupe à trois places du curseur, 390 px. Défauts vus pendant la vague : une plaque noire à la place d'une
pièce coupée (solide ouvert), des hachures arrêtées en carré, l'ombre au sol restée sous la moitié retirée, des points semés là où une pièce venait de partir, un mot anglais
traduit de travers sur une carte (« blindage » pour une carte d'extension), la batterie d'un autre robot (1 800 mAh au lieu de 2 500), et un objet de 194 px au téléphone, serré dans quatre cadres.

## Quel outil pour quoi (skills frères)

| Besoin | Outil |
|---|---|
| l'élève doit **voir l'objet sous tous les angles**, ou repérer une pièce cachée | **ce skill** |
| montrer un mécanisme **qui bouge** (frein, pompe) | un film : `blender-visualisation-pedagogique` |
| un schéma de blocs (chaîne, algorigramme) | le lecteur pas à pas du site |

La 3D s'**ajoute** au schéma, elle ne le remplace pas (n°182) : seulement sur les pages où tourner l'objet apprend
quelque chose, parce que le moteur pèse 711 Ko (184 Ko compressé).

## Ce que la vue doit tenir

- **Rien ne se charge à l'ouverture** : la page montre une **image fixe** de l'objet (l'affiche) et, **sous** la
  figure, un bouton « 🔄 Tourner l'objet en 3D » (44 px de haut au moins ; posé sur l'image, il en cachait le bas à
  390 px). La 3D s'ouvre au clic, **par-dessus l'image** (canevas en `position:absolute; inset:0`). Le bouton reste et
  devient « ↺ Revenir à la vue de départ » : rien ne bouge dans la page, et le doigt a son retour.
- **Au clavier** : la vue reçoit le focus à l'ouverture ; flèches pour tourner, + et − pour zoomer, 0 pour revenir.
  L'aide, sous la figure, dit les gestes et les touches.
- **Rien ne tourne seul** (n°175) : pas de rotation automatique ; rendu **à la demande** (seulement quand l'élève
  bouge l'objet) ; sous « moins de mouvement », pas d'inertie (`enableDamping = false`).
- **Les pastilles numérotées** sont du HTML posé sur les pièces (`CSS2DRenderer`, `aria-hidden`) ; **la légende est
  écrite dans la page**, en liste numérotée, avec les mots du schéma (n°119, n°120). Chaque pastille se pose sur un
  **objet vide `repere_<pièce>`** placé dans Blender sur une face que la vue de départ montre (sans lui, la pastille
  du cadre du vélo-cargo tombait sur le bac) ; une pastille dont la pièce est cachée s'estompe.
- **Le cadrage se calcule** : tous les points de l'objet tiennent dans l'image vue depuis `direction`, 12 % de marge
  (la sphère englobante laissait un objet long au milieu d'un grand vide). Choisir `direction` pour que les pièces de
  la légende soient **devant** (vélo-cargo : trois quarts arrière, côté du contrôleur et des câbles).
- **Impression** : l'image fixe, jamais le canevas. **Sans WebGL** : l'image reste, et une phrase le dit.
- **L'affiche** est la vue de départ elle-même, pastilles comprises (la légende s'y rapporte encore sans 3D), rendue
  par `objet3d.js` dans Chromium, fond transparent (rien de sombre sur papier). **Deux tailles**, rendues à la taille
  où elles s'affichent, ×2 (800 × 600 et 360 × 270 pour 600 px et moins) : une seule affiche réduite au téléphone
  ramenait les pastilles à 8 px. `<picture>` + `<source media="(max-width: 600px)">`.
- Écrire que c'est **un modèle simplifié**, pas une photo.

## Hors ligne ET en file:// (le piège qui casse tout)

Pascal emporte le site sur une clé ou le réseau du collège (`controle_hors_ligne.mjs`) : les pages s'ouvrent alors en
`file://`, où le navigateur **refuse les modules ES** (`<script type="module">` qui importe un fichier) **et `fetch()`**.
Donc :
- three.js et le code de la vue sont **un seul script classique**, construit par esbuild (format IIFE) :
  `npx esbuild src/objet3d.js --bundle --minify --format=iife --legal-comments=eof --outfile=objet3d.js`
  (three 0.187.0 et la vue : 711 Ko, 184 Ko compressé). Une seule copie pour tout le site, dans `_ressources-communes/`, avec
  sa source et sa commande de construction ; la licence MIT de three.js reste en fin de fichier.
- Le modèle `.glb` est fourni **en base64 dans un script** (`window.MODELE_X = "…"`, +33 %) et lu par
  `new GLTFLoader().parse(octets, '', ok, ko)`.
- **Mesuré** : page ouverte en `file://`, tout le réseau coupé : aucune requête, 3D ouverte en 0,4 à 0,6 s (rendu
  logiciel, sans carte graphique), 5 pastilles, la vue tourne au glisser, à 1 280 et à 390 px, sans défilement de côté.
  Vélo-cargo (5e_C3.1) : 35 tests sur 35 (`tests_objet3d_velo_cargo.py`), modèle 203 Ko, affiches 39 et 18 Ko.

## Le modèle, depuis Blender (la voie d'avant, pour un objet simple)

Export **glTF binaire (.glb)**, Y en haut, modificateurs appliqués, **une pièce = un objet nommé** (la page y accroche
ses pastilles par `getObjectByName`). Couleurs : celles du schéma (n°120), en matière **non métallique** (Metallic = 0).
Viser moins de 300 Ko ; pas de texture si une couleur suffit. Le script `generer.py` du film Blender peut écrire le
`.glb` du même objet : une seule source pour le film et la 3D.

## Pièges mesurés le 28/11/2026

- **Pièces noires** : le glTF suppose `metallicFactor = 1` quand rien n'est dit ; un métal sans carte d'environnement
  sort noir. Exporter non métallique, et la vue ramène à 0 ce qui aurait échappé (avec un avertissement en console).
- **L'image restait derrière la 3D** : `.o3d > img {display:block}` l'emporte sur l'attribut `hidden` ; ajouter
  `.o3d > img[hidden] {display:none}`.
- **Le canevas sous l'image** : posé dans le flux, il descendait sous l'image tant qu'elle n'était pas cachée ; le
  glisser tombait à côté. Canevas en `position:absolute`.
- **Débordement à 390 px** : `<figure>` a des marges de 40 px par défaut ; `margin: 0 0 12px`.
- Au doigt : `touch-action:none` **sur le canevas seulement** (la page défile encore autour) ; déplacement latéral
  coupé (`enablePan = false`) et distance bornée : l'élève ne perd pas l'objet. `setPixelRatio(min(dpr, 2))`.
- **`reset()` juste après un glisser** : l'inertie (`enableDamping`) continuait de tourner. Couper l'inertie, un
  `update()`, `reset()`, puis la remettre (fait dans la vue commune).
- **Le bouton visible sans WebGL** : `.o3d-btn {display:block}` l'emporte sur `hidden`, comme l'image.
- **Fichier envoyé sur le poste de Pascal dans son ancienne version** : un fichier écrit dans la session puis aussitôt
  déposé par le pont peut partir avant d'être à jour. Vérifier sur le poste (une ligne, ou l'empreinte) avant de lancer
  Blender ; vérifier le `.glb` ramené (position d'un repère) avant d'assembler.

## La coupe, et Blender sans le PC de Pascal (05/12/2026)

Le presse-papier du TP 4e (atelier CAO) est le modèle à suivre pour un objet **qu'on coupe** (`_outils/objet3d/objets/presse_papier/objet.js`) : option `coupe` de la vue
commune (LISEZMOI § « La coupe »), pièces fermées, hachures dans deux sens. Ses cotes sont **celles du Variable Studio
de l'élève** (M = 89 mm, φ) et le banc les relit dans le maillage (`tests_objet3d_presse_papier.py`) : un objet 3D d'un
TP de CAO dit les mêmes nombres que le TP (n°338).

Blender tourne aussi **dans une session cloud** : `pip install bpy` (module Python de Blender 5.x), puis
`python3 generer.py`. `import bpy` d'abord (il rend `bmesh` et `mathutils` importables) ; sans fenêtre, le script
travaille dans la scène du module. Piège mesuré : la matrice d'un objet vide placé par `location` n'est calculée qu'après
`bpy.context.view_layer.update()` — sans elle, les trois repères tombaient au même point.

## Les outils communs (05/12/2026)

`_outils/objet3d/` (LISEZMOI) donne aussi l'**établi Blender** (`atelier_blender.py` : matières non
métalliques, boîte, cylindre, sphère, tube, repères, export), l'**assembleur** (`assembler.py --page --figure --glb` :
tout est lu dans la figure de la page), la voie d'avant, et le **banc commun** (`banc_vue.py` : modèle, copies, vue en `file://`, coupe,
sans WebGL, rendu réaliste). Le banc du lot n'ajoute que ce qui est propre à l'objet (mots du schéma, place du volet).

## Avant de livrer

Banc du lot : la page s'ouvre en `file://` réseau coupé sans requête ; rien de chargé avant le clic ; le clic ouvre
la vue et cache l'image ; un glisser change la vue ; pastilles présentes ; impression = image ; sans WebGL = image et
phrase ; pas de défilement de côté à 390 px. Revue d'écran en trois tours. Contrôles : hors ligne, liens, médias,
mouvement. **Non vérifié par un banc** : la fluidité sur les vieux postes du collège ; se regarde en classe.

## Lu, rien recopié

`cloudai-x/threejs-skills` (MIT, treize skills de référence sur three.js) et `emalorenzo/three-agent-skills`
(`three-best-practices`, MIT) : références générales de l'API, à lire au besoin ; rien n'en est recopié ici.

**Avant la PR** (audit du 10/12/2026) : les contrôles du site que toute vague rejoue — tableau « Les contrôles du site qu'une vague ou une page neuve rejoue » du skill `controle-qualite-lot` (`verif_regles_audit.py` pour les n°23 et n°54, `controle_mode_mission.py`, `hors_ligne/poser.py --verifier --tout`, `controle_contraste_liens.mjs`, `controle_code_colore.mjs`, `controle_hierarchie.py`…) ; « règles d'or : vertes » ne s'écrit au journal qu'après `verif_regles_audit.py` (n°299).
