# Relevé des captures à prendre — TP 5e « Le dé » (Onshape)

Le texte du TP est écrit et les onze règles de guidage passent au vert. Il manque **les images**,
et elles ne peuvent pas être produites autrement qu'en déroulant le TP : ce sont des captures de
gestes dans la zone de dessin.

**Faire ce relevé, c'est aussi tester le TP.** Si à un moment tu ne sais pas quoi cliquer, note-le :
c'est là qu'un élève lèvera la main, et c'est le seul chiffre qui compte (voir la fin de
`verif_guidage.py`).

Toutes les images vont dans `Images/`, avec **exactement** le nom indiqué.

**04/12/2026** — l'élève nomme désormais son document `de-5e-` suivi de **ses initiales** (décision
de Pascal). Quarante-neuf vues affichent toujours `de-5e-PRENOM-NOM`, et `tp5e_12_export_stl.png`
le nom de fichier « Dé - GJEP » : le TP les annonce comme des noms d'exemple. **À reprendre** si
l'on veut des initiales à l'image. **05/12/2026** : les deux vues où l'élève tape un nom sont
reprises avec `de-5e-CD` (`tp5e_01c_nom_saisi.png`, `tp5e_12_export_stl.png`) ; restent, si l'on
veut aller plus loin, la page Documents de `tp5e_01_creer_document.png` et
`tp5e_13_retrouver.png` (la page Documents) ; les quarante-six autres ne montrent le nom que dans
la barre du haut. Liste et compte :
`SOURCES_MEDIAS.md`, section du 04/12/2026. Le même jour, `p4_04_cote_haut.png` a été recadrée
(bandeau du navigateur retiré).

**Refaites le 11 août 2026.** Le palier des congés adoucit désormais aussi
le **bord des vingt et un points** : les rendus `R6` et `R7` montrent l'ancien dé, aux points
percés à arêtes vives. Ils ont été **supprimés** plutôt que laissés en place — une image fausse
coûte plus cher qu'une image annoncée absente, parce qu'un élève la croit.

**État au 10 août 2026** — les six images de résultat `R2` à `R7` sont **faites**,
produites par l'API Onshape (rendus ombrés 1600×1200, fond blanc). Restent `R1` et les
neuf captures d'interface, qui ne s'obtiennent qu'en déroulant le TP sur un poste en français.

| Nom du fichier | Palier | Ce qu'il faut avoir à l'écran |
|---|---|---|
| `tp5e_01_creer_document.png` | 1 — Ranger avant de commencer | La fenêtre Nouveau document d'Onshape, avec le champ Nom du document, la zone Étiquettes et le choix de l'emplacement. |
| `tp5e_02_esquisse_plan.png` | 2 — Esquisser le carré | Le panneau Esquisse 1 ouvert, le champ Plan d'esquisse vide, et le message Sélectionnez un plan d'esquisse au centre de la zone graphique. |
| `tp5e_03_rectangle_centre.png` | 2 — Esquisser le carré | Le menu déroulant de l'outil rectangle ouvert, montrant Rectangle par sommet, Rectangle à partir du centre et Rectangle aligné. |
| `tp5e_04_cotation.png` | 2 — Esquisser le carré | La cote en cours de placement sur le côté supérieur du rectangle, avec la case de saisie ouverte affichant une valeur décimale. |
| `tp5e_05_carre_50.png` | 2 — Esquisser le carré | Le carré de 50 mm sur 50 mm, entièrement en noir, avec ses deux cotes affichées. |
| `tp5e_R1_carre.png` | 2 — Esquisser le carré | **Résultat du palier.** Vue en perspective : le carré de 50 mm posé sur le plan horizontal, esquisse validée, aucune matière encore créée. |
| `tp5e_06_extruder.png` | 3 — Donner du volume : l'extrusion | Le panneau Extruder ouvert, avec le champ Profondeur, et l'aperçu du volume qui sort du carré. |
| ✅ `tp5e_R2_cube.png` | 3 — Donner du volume : l'extrusion | **Résultat du palier.** Le cube de 50 mm de côté, en perspective, sur les trois plans de référence. |
| `tp5e_07_cercle_cote.png` | 4 — La face du 1 — un cercle et un creux | Le cercle centré sur la face supérieure du cube, avec ses deux cotes de 25 mm depuis les bords. |
| `tp5e_08_enlevement.png` | 4 — La face du 1 — un cercle et un creux | Le panneau Extruder réglé sur Enlever, profondeur 5 mm, avec l'aperçu du creux dans la face supérieure. |
| ✅ `tp5e_R3_face1.png` | 4 — La face du 1 — un cercle et un creux | **Résultat du palier.** Le cube avec un unique creux circulaire au centre de sa face supérieure. |
| ✅ `tp5e_R4_face6.png` | 5 — La face du 6 | **Résultat du palier.** La face à six creux, en deux colonnes de trois, régulièrement espacés. |
| ✅ `tp5e_R5_de_complet.png` | 6 — Les quatre faces qui restent | **Résultat du palier.** Le dé complet en perspective, ses six faces percées, faces opposées sommant à 7. |
| `tp5e_09_conge.png` | 7 — Adoucir : les congés | Le panneau Congé ouvert avec un rayon de 3 mm, plusieurs arêtes du cube sélectionnées et l'aperçu arrondi. |
| ✅ `tp5e_R6_conges.png` | 7 — Adoucir : les congés | **Résultat du palier.** Le dé aux douze arêtes arrondies, points bien visibles. |
| ✅ `tp5e_R7_de_colore.png` | 8 — 🎁 Ton dé, et pas celui du voisin | **Résultat du palier.** Le dé terminé, coloré, prêt à être exporté. |

## Comment cadrer

Cadre **serré sur ce qui compte** : le panneau et la zone concernée, pas tout l'écran. Une capture
pleine résolution d'un écran 4K rend le bouton illisible sur le vidéoprojecteur.

Pour les images de **résultat**, au contraire : vue d'ensemble en perspective, pièce entière,
fond neutre. L'élève doit pouvoir comparer d'un coup d'œil.

## Une fois les images en place

```bash
python3 _generation/build_tp.py scenarios/tp_5e_de_onshape.json
python3 verif_guidage.py tp_5e_de_onshape.html
```

Le TP se réassemble avec les images, et le vérificateur repasse les onze règles.

## Mise à jour du 12 août 2026 — trois rendus retirés

Le point du dé est passé de **5 mm** à **1,5 mm** de profondeur (voir le
journal, et les mesures des trois variantes fabriquées dans Onshape). Les
rendus faits avant ce changement montrent donc des creux **faux** :

| Fichier retiré | Ce qu'il montrait | Ce qu'il faut refaire |
|---|---|---|
| `tp5e_R5_de_complet.png` | le dé aux six faces, creux de 5 mm | mêmes vues, creux de 1,5 mm |
| `tp5e_R6_conges.png` | le dé aux congés, creux de 5 mm | idem, avec les congés 3 mm et 1 mm |
| `tp5e_R7_de_colore.png` | le dé coloré, creux de 5 mm | idem, bronze et or |

Ils ont été **supprimés plutôt que laissés en place** : une image fausse
coûte plus cher qu'une image annoncée absente. Le générateur signale les trois
manques à chaque construction, et la règle n°77 refuse de déclarer le TP
publiable tant qu'ils ne sont pas refaits.

Les résultats des paliers 4 et 5, eux, ne sont plus des rendus mais des
**captures d'écran** prises sur poste réel après le passage à 1,5 mm :
`p4_R_face1.png` et `p5_R_face6.png`.
