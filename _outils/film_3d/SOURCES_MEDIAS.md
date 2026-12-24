# Ce que les films réalistes empruntent (règle n°1)

Vérifié à la source le 23/12/2026. `actifs.py` va chercher ces éléments (empreinte vérifiée), et seule leur **image** paraît dans les films ; quatre sols sont
gardés dans `textures_cc0/` (voir plus bas). Chaque lot nomme les siens dans son `SOURCES_MEDIAS.md` (la ligne est écrite par `poser.py`).

## Lieux, sols, meubles (photographiés)

| Élément | Source | Auteur | Licence | Films |
|---|---|---|---|---|
| Lieu « Colorful Studio » | <https://polyhaven.com/a/colorful_studio> | Poly Haven | CC0 | robot, poussière par le rayonnement |
| Lieu « Large Corridor » | <https://polyhaven.com/a/large_corridor> | Poly Haven | CC0 | Pékin, composants |
| Ciel « The Sky Is On Fire » | <https://polyhaven.com/a/the_sky_is_on_fire> | Poly Haven | CC0 | Hangzhou, station, station entière, borne |
| Lieu « Abandoned Tank Farm 02 » | <https://polyhaven.com/a/abandoned_tank_farm_02> | Poly Haven | CC0 | jardin, jardin entier, vélo-cargo, lampadaire, trois freins, poussière par la lumière, poussière par la pesée |
| Nuit « Moonless Golf » | <https://polyhaven.com/a/moonless_golf> | Poly Haven | CC0 | lampadaire, poussière par la pesée |
| Lieu « Lebombo » (le fichier « apartment » de `@pmndrs/assets`, nommé ainsi par la documentation de drei) | <https://polyhaven.com/a/lebombo> | Poly Haven | CC0 | presse-papier |
| Parquet « Wood Floor 041 » | <https://ambientcg.com/view?id=WoodFloor041> | ambientCG | CC0 | robot |
| Bois « Wood 027 » | <https://ambientcg.com/view?id=Wood027> | ambientCG | CC0 | composants, presse-papier, jardin, jardin entier, poussière par la lumière, poussière par la pesée |
| Sol « Marble 012 » | <https://ambientcg.com/view?id=Marble012> | ambientCG | CC0 | Pékin, station entière |
| Pavés « Paving Stones 070 » | <https://ambientcg.com/view?id=PavingStones070> | ambientCG | CC0 | Hangzhou, station |
| Herbe « Grass 004 » | <https://ambientcg.com/view?id=Grass004> | ambientCG | CC0 | jardin, jardin entier, vélo-cargo, lampadaire, trois freins |
| Terre « Sandstone Cracks » | <https://polyhaven.com/a/sandstone_cracks> | Poly Haven | CC0 | jardin, jardin entier, station entière, poussière par la lumière, poussière par la pesée |
| Carton « Paper 001 » | <https://ambientcg.com/view?id=Paper001> | ambientCG | CC0 | robot |
| Chaise « School Chair 01 » | <https://polyhaven.com/a/SchoolChair_01> | Ethan Place | CC0 | robot, poussière par la lumière |
| Étagère « Steel Frame Shelves 02 » | <https://polyhaven.com/a/steel_frame_shelves_02> | James Ray Cock | CC0 | robot |
| Table « Industrial Coffee Table » | <https://polyhaven.com/a/industrial_coffee_table> | Ulan Cabanilla | CC0 | robot |
| Plantes « Potted Plant 01 » et « 02 » | <https://polyhaven.com/a/potted_plant_01>, <https://polyhaven.com/a/potted_plant_02> | Rico Cilliers | CC0 | station |

- **Poly Haven** : « Our assets are all licensed as CC0 » ; usage commercial permis, attribution non exigée (<https://polyhaven.com/license>).
- **ambientCG** : « All ambientCG assets are provided under the Creative Commons CC0 1.0 Universal License » (<https://docs.ambientcg.com/license/>).
- Ils arrivent par des paquets npm qui les redistribuent : `@pmndrs/assets` (CC0), `fitout-assets` (CC0), `aframe-enviropacks` (code MIT, images CC0).
- **Gardés au dépôt** : `textures_cc0/` (herbe, pavés, marbre, papier ; 512 × 512, couleur et relief), tirés d'ambientCG (CC0). Le paquet qui les redistribuait,
  `@jeffscottward/katamari-pack-realistic`, a été retiré de npm le 23/12/2026 pendant un calcul : 95 machines se sont arrêtées. Ce qui est petit et libre se garde ici.

## Personnes et gestes

| Élément | Source | Conditions |
|---|---|---|
| Corps, vêtements, cheveux | MakeHuman, rassemblés par `ara3d-data` | CC0 : « All core assets are shared under Creative Commons, CC0 », sans attribution exigée (<https://static.makehumancommunity.org/about/license.html>) |
| Marche, vélo, appui sur un bouton | CMU Graphics Lab Motion Capture Database, <http://mocap.cs.cmu.edu> | Usage libre, y compris dans un produit vendu ; interdit de revendre les données elles-mêmes. *The data used in this project was obtained from mocap.cs.cmu.edu.* |

Aucune de ces personnes n'existe : un visage fabriqué, jamais la photo de quelqu'un.

## Outils

three.js 0.180.0 (MIT), Blender Cycles par le paquet `bpy` 5.3 (GPL, l'outil ; les images produites appartiennent à qui les produit), `ara3d` (MIT), police Inter (OFL 1.1).

## La voix et les bruits

- **Voix** : « Nicolas » et « Victoria », voix de synthèse d'ElevenLabs, fabriquées avec le compte vidIQ de Pascal le 23/12/2026. Ses conditions permettent de
  publier ce qu'on y fabrique, y compris commercialement, sans crédit obligatoire ; dire que la voix est de synthèse est conseillé, et la page le dit. Sons reçus : `prises/`.
- **Écoute automatique** (pour placer chaque mot) : modèle NeMo « fast-conformer-ctc-en-de-es-fr », NVIDIA, CC BY 4.0 ; il n'est pas publié.
- **Bruits** : tous fabriqués par le calcul (`bruitage.py`) ; aucun son enregistré.
