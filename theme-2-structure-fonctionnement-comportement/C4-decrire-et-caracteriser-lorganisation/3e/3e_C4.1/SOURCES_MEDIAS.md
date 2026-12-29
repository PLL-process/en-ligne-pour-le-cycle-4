# Sources des médias — Lot 3e_C4.1 + C4.2 « L'énergie de la station »

Tous les médias sont des **créations originales** (règle images v2 : image-objet).
Aucune image de manuel, de Google Images ou de site tiers ; aucun hotlinking.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/chaine_energie_a_elaborer.svg` | SVG original (Fable) | image-objet : gabarit + palette, fonctions fournies (n'est plus affiché depuis le 22/12/2026 : le QCM montre le gabarit muet) | CC0 | ~6 Ko |
| `Images/chaine_energie_a_elaborer_muet.svg` | SVG original (écosystème Pascal/Claude, 18/11/2026) | image-objet : gabarit muet + palette, fonctions et composants à trouver (act. 1, à imprimer ; QCM) ; engendré par `_outils/regenerer_chaines_energie.py gabarit_muet` | CC0 | ~34 Ko |
| `Images/chaine_energie_a_elaborer_corrige.svg` | SVG original (écosystème Pascal/Claude, 18/11/2026) | image-explication : la chaîne complète — composants, fonctions et énergies — dans la correction de l'activité 1 ; engendré par `_outils/regenerer_chaines_energie.py gabarit_corrige` | CC0 | ~35 Ko |
| `Images/contraintes_site_cyclonique.svg` | SVG original (Fable) | image-explication : les 5 contraintes et ce qu'elles imposent (correction de l'act. 3, depuis le 22/12/2026) | CC0 | ~5 Ko |
| `Images/materiaux_procedes_abaque.svg` | SVG original (Fable) | image-explication : matériau, procédé et raisons de chaque pièce (correction de l'act. 4, depuis le 22/12/2026) | CC0 | ~6 Ko |
| `Images/doc_contraintes_site.svg`, `doc_pieces_station.svg`, `doc_materiaux_station.svg`, `doc_procedes_station.svg`, `doc_pieces_et_procedes.svg` | SVG originaux (écosystème Pascal/Claude, 22/12/2026) | documents à lire, qui donnent les données et jamais le choix (act. 3, act. 4, QCM) ; engendrés par `documents_qcm.py` puis `_outils/document_qcm.py` (n°345) | CC0 | ~4 Ko chacun |
| `Images/cinq_conversions.svg` | SVG original (Fable), dessiné par `_outils/cinq_conversions/generer.py --complet` | image-explication : les cinq conversions du programme, en rappel replié dans l'activité 1 (17/11/2026) ; le même dessin qu'en 5e et en 4e | CC0 | ~6 Ko |
| `Images/chaine_volet_anticyclone.svg` | SVG original (Fable), dessiné par `_outils/regenerer_chaines_energie.py volet` (source draw.io dans `_generation/chaines_energie/`) | image-explication : corrigé du défi « volet anti-cyclone » du Bonus — le vérin en situation (17/11/2026) | CC0 | ~12 Ko |

Les valeurs de dimensionnement (6 W, 72 h, 40 Ah) sont des données pédagogiques
réalistes créées pour le lot. Alt/desc complets (title + desc, role="img") dans
chaque SVG ; palette conforme à la charte commune du projet.

La synthèse élève n'affiche plus ces trois schémas depuis le 29/10/2026 (format deux pages A4) : elle montre la
chaîne d'énergie, les contraintes et les pièces en cases HTML. Sa carte « Ce que je dois retenir » montre l'objet
avec `../3e_C4.3/Images/station_alerte_annotee.svg`, le dessin de la même station, pris dans le lot voisin
(création originale CC0, sa provenance est écrite dans `3e_C4.3/SOURCES_MEDIAS.md`).

## Correction des chaînes — 21/10/2026

`Images/chaine_energie_a_elaborer.svg` : schéma fonctionnel corrigé, production originale CC0. Fonctions dans les blocs, composants en dessous, formes d’énergie sur les flèches ; « Énergie chimique stockée » sous les batteries. Les descriptions accessibles suivent le dessin.

Génération déterministe : `python _outils/regenerer_chaines_energie.py` depuis la racine. Source draw.io modifiable dans `_generation/chaines_energie/` (Book Train : `fichiers_drawio/`). Le SVG contient aussi cette source et utilise des textes SVG natifs, sans ressource distante.

## Image générée par IA (Canva) pour la situation déclenchante (05/11/2026)

Elle montre le problème de la séquence, jamais sa solution. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_station_reseau_coupe.png` | Sur un toit-terrasse, sous une pluie battante, un mât porte un boîtier gris et un capteur ; un câble descend vers le bâtiment. Autour, des palmiers pliés par le vent. PNG 1 536 × 1 024, 2.3 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic photo of a small grey weather alert station box on a metal mast on the flat roof of a Caribbean school during a tropical storm, heavy rain and bending palm trees, a fallen electric power line in the street below and dark unlit houses, the station fed only by a single grey cable coming from the building, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Document du QCM, dessiné pour le téléphone (28/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_dimensionner_batterie.svg` | Le besoin en énergie de la station (6 W, 72 h, 12 V), les deux relations et les batteries du catalogue — sans aucun résultat de calcul. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_3e_C4.1.json`, lui-même LU dans l'activité 2 de la séquence par `documents_qcm.py`. | CC0, comme les images du dépôt | QCM, q8 à q11 |

## Essais prédits (05/12/2026)

Dessins originaux, écrits en code dans la page (SVG en ligne, aucun fichier image), par l'écosystème Pascal/Claude (Fable), sur l'audit ChatGPT du 04/12/2026 relu point par point. Licence du dépôt, **CC BY-NC-SA 4.0** (règle d'or n°321). Aucune image, aucun son, aucune bibliothèque venus d'ailleurs ; moteur commun `_outils/essai_predit/`.

| Bloc | Ce que montre le dessin | Source |
|---|---|---|
| `#ep-station-nuit` | la chaîne d'énergie de la station en marche (séance 1) : panneau, régulateur, batterie, basculement, alimentation secteur, convertisseur, carte ; jour ou nuit, secteur disponible ou coupé | `_generation/essais_predits/ep-station-nuit.ep` |
| `#ep-station-batteries` | deux batteries et le graphique de l'énergie fournie (séance 2) : 6 W pendant 2 h contre 12 W pendant 1 h | `_generation/essais_predits/ep-station-batteries.ep` |


## 27/12/2026 — Station en panne, illustration de rentrée

Pascal a validé le comparatif à 20 h 28 (Martinique). `Images/situation_station_reseau_coupe_premium.png`, PNG 1536 × 1024, SHA256 53893755645ebabbd1bede5c0a0d8c7bd3255a16a8a87be2ac9c6b09c81b9a4c. Nouvelle scène générée par IA, fictive : station à l'arrêt sous la pluie, mêmes constituants visibles que la précédente illustration 3e C7.4 (#1832), voyant éteint, petit panneau déjà mentionné par le récit et alimentation raccordée en gaine. Aucun dispositif de dimensionnement ni correction ajoutés. L'ancien PNG (blob a598081d0e41064f9ccd437d21b136bdb0dc29f8) demeure intact.

Références réellement consultées, vues et utilisées pour l'ancrage territorial, non reproduites :
- Christelle EL JAMALI, [Sainte-Luce, Martinique](https://commons.wikimedia.org/wiki/File:Sainte-Luce,_Martinique.jpg), 30 juin 2019, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), SHA256 56948efe92023460e118338fab8f258159e035b54f7d7e8eeffe5846c874a76c, relief et maisons uniquement (aucune personne reproduite).
- IGN BD ORTHO® Pléiades 2025, secteur Sainte-Luce, [jeu de données](https://www.data.gouv.fr/datasets/bd-ortho-r), [cartes IGN](https://cartes.ign.fr/explorer-les-cartes/), licence Etalab 2.0 ; extrait consulté SHA256 0a3dd40660a296afdb8e201a97b0cb1fc52c28b2c202f8cf8e920e2f685b07f5. Décor inspiré, non localisation exacte ni photo d'une panne réelle.


## 29/12/2026 — Précision scientifique du document de lecture de la séquence

`Images/doc_materiaux_station_lecture.svg` (Activité 4, document matériaux) : adaptation CC0 de `Images/doc_materiaux_station.svg`. Le document de lecture assimilait absence de rouille de l'aluminium à absence de corrosion (risque en milieu salin) et déclarait que le PVC casse au soleil sans précision de formulation ou de protection. Les aciers bénéficient de la protection du zinc, sans immunité absolue. Nouvelle formulation : corrosion saline possible de l'aluminium, vieillissement UV possible du PVC non protégé, protection UV adaptée de l'ABS ; performances selon nuance et traitement. Les matériaux et leur rôle restent les mêmes, aucun choix n'est ajouté ni révélé. Les trois cartes révisées sont plus hautes pour conserver une taille de texte lisible sans réduction de police.

[Hydro, rapport technique Langenuen, §3.9 corrosion et entretien](https://www.hydro.com/contentassets/14e9b5069c2e471186197a3d5de01033/langenuen-suspension-bridge-aluminium-girder-alternative.pdf) : protection par oxyde et corrosion par piqûres en présence de sels ; [worldsteel, Steel Story](https://worldsteel.org/about-steel/steel-story/) : protection de l'acier par galvanisation ; [Vinyl Institute, production](https://www.vinylinfo.org/production/) : formulations et additifs dont modificateurs UV selon usage.

Le document original généré / partagé avec le QCM reste intact, à son URL historique. L'adaptation est destinée à la séquence ; le QCM sera traité séparément. Aucun générateur commun ni autre média modifié.

### 29/12/2026 — Documents de lecture modernisés, boucle 11

Originaux conservés ; nouveaux SVG en dérivation indépendante, sans modifier le générateur. Auteur de la mise en page : Sentinelle du Continuum ; crédits et licences d’origine conservés.

| Nouveau SVG | Document original et source | Usage / changement | Licence |
|---|---|---|---|
| `Images/doc_contraintes_site_lecture_b11.svg` | `Images/doc_contraintes_site.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Cinq contraintes séparées par une bordure verticale et corps renforcé ; aucun classement de matériaux. | CC0 |
| `Images/doc_dimensionner_batterie_lecture_b11.svg` | `Images/doc_dimensionner_batterie.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Données d’entrée alignées ; deux relations distinctes ; catalogue en trois cellules, aucun résultat. | CC0 |
| `Images/doc_pieces_station_lecture_b11.svg` | `Images/doc_pieces_station.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Chaque pièce isolée avec la quantité d’exemplaires annoncée avant les contraintes : comparaison série/unique rapide. | CC0 |
| `Images/doc_procedes_station_lecture_b11.svg` | `Images/doc_procedes_station.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Description découpée par procédé ; le coût et la durée sont séparés du mécanisme, sans associer les pièces. | CC0 |
