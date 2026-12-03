# L'atelier Blender : l'outillage commun des films en 3D

`atelier.py` ne dessine aucun objet. Il fournit ce que le script `generer.py` d'un lot emploie pour construire ses scènes de
zéro dans Blender (5.0 ou plus, moteur EEVEE), selon le skill du dépôt `blender-visualisation-pedagogique` :

- couleurs du schéma (`hexa`), formes simples (`m_boite`, `m_cyl`, `m_sphere`, `m_disque`, `m_tore`, `m_anneau`, `m_arc`),
  tiges et tubes (`tige`, `tuyau`), fil tendu qui suit une pièce (`fil`) ;
- matières (`matiere`, et `aplat` pour une couleur exacte, sans ombre ni reflet), clés d'animation (`cle`, `interpoler`) ;
- `Atelier` : une scène à soi, son fond (sombre pour l'écran, clair pour l'impression), ses caméras, ses lumières, ses pastilles ;
- `couper` : une vue en coupe sans rien découper (le plan avant de la caméra passe par un point) ;
- `projeter` : où un point de la scène tombe dans l'image rendue (pour poser une pastille ensuite) ;
- `activer`, `rendre_image`, `rendre_film` : la dernière image et le film maître ;
- `menage` : retire ce que le script a créé, et rien d'autre (tout porte le préfixe `PRE`).

Le **rendu soigné** (28/11/2026, demande de Pascal : « plus réaliste et esthétiquement premium ») :

- `soigner(at, echantillons)` : la scène passe en **Cycles**, sur la carte graphique (`carte_graphique()`, OptiX
  d'abord), débruitée, le même bruit d'une image à l'autre (pas de scintillement) ; le film est rendu transparent puis
  posé par le compositeur sur la couleur exacte du fond (`fond_compose`) ;
- `sol(at, z)` : un sol invisible qui ne garde que les ombres : l'objet se pose, le fond reste uni ;
- `affiner(mat, arrondi, grain)` : arêtes arrondies à la lumière, rugosité qui varie un peu, comme une vraie surface ;
- `verre(nom)` : un vrai verre, qui réfracte (donner une épaisseur à la pièce : `m_anneau` pour un tube) ;
- `travelling(cam, cible, part)` : la caméra avance doucement, sans tourner ; elle s'arrête sur l'image complète.

`composer.py` (sans Blender : Pillow et ffmpeg) assemble la vue large, la loupe dans un rond et les pastilles
numérotées en 2D ; le `habiller.py` d'un lot n'écrit que son plan (quelles pastilles, où).

```python
import atelier as A
A.PRE = "fr_"                       # le préfixe du lot : rien d'autre n'est touché dans le Blender de Pascal
at = A.Atelier("patins", "sombre")
...
A.rendre_image(at.sc, "rendus/patins_large_sombre.png")
A.menage()
```

## Qui s'en sert

| Lot | Script | Depuis |
|---|---|---|
| 5e_C1.2, Sainte-Luce : les trois freins (EEVEE) | `theme-1-…/5e/5e_C1.2/_generation/films_trois_freins/generer.py` | 28/11/2026 |
| 5e_C1.1, Chengdu : les trois appareils, refaits en Cycles | `theme-1-…/5e/5e_C1.1/_generation/films_trois_appareils/generer.py` | 28/11/2026 |
| 3e_C4.3, la station d'alerte du collège (Cycles, `composer.py`) | `theme-2-…/3e/3e_C4.3/_generation/film_station/generer.py` | 28/11/2026 |

## Ce qu'il faut savoir

- Rien ne se rend dans l'espace de travail du cloud : il n'a pas de carte graphique. Le rendu se fait sur le poste de
  Pascal : depuis son Blender (connecteur), on **lance un second Blender en arrière-plan**
  (`blender -b --factory-startup -P generer.py -- …`), qui ne touche ni sa scène ni ses préférences et ne dépend pas
  du délai du connecteur ; on suit son journal. Le skill dit comment.
- Cycles avec OptiX **compile ses noyaux la première fois** : environ 3 min, puis encore une fois pour le flou de
  mouvement ; ensuite, 3 à 6 s par image (960 × 676, 128 échantillons, RTX 3070 portable).
- `couper()` lit la pose de la caméra (`location`, `rotation_euler`), pas `matrix_world` : juste après sa création,
  Blender n'a pas encore calculé `matrix_world`, et la coupe tombait à 1 mm de l'objectif (mesuré le 27/11/2026).
- Vérifié avec Blender 5.1.1 (RTX 3070) les 26 et 27/11/2026.

Licence : celle du dépôt, CC BY-NC-SA 4.0 (règle d'or n°321). Blender (GPL) n'est pas dans le dépôt.
