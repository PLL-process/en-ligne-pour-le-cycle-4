# Sources des médias — 3e_C7.3

Chaque média du lot est décrit ici, avec sa provenance et ses droits (skill `licences-medias-education`).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_boitier_station.png` | Gros plan : un boîtier électronique gris clair, son couvercle débordant contre la pluie, fixé à un mât sur le toit d'un collège ; la mer et les nuages au fond. PNG 1 536 × 1 024, 2.3 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo, close-up of a light grey 3D-printed plastic electronics enclosure, about 20 cm wide, with fine horizontal print layer lines visible, a sloped rain hood above its lid, clamped near the top of a galvanized steel mast on the flat roof of a school in Martinique, the sea and a cloudy sky in the background, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » |

## Image générée par IA (Canva) pour la situation déclenchante (05/11/2026)

Elle montre le problème de la séquence, jamais sa solution. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_carte_sans_abri.png` | Une carte électronique nue, fixée avec du ruban adhésif en haut d'un tube métallique, sur un toit-terrasse face à la mer et aux palmiers. PNG 1 536 × 1 024, 2.0 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic photo of a small bare electronic circuit board with a few wires, temporarily taped to the top of a two-metre aluminium tube on a flat school roof by the Caribbean sea, harsh tropical sun, sea spray blowing in the wind, the board fully exposed with nothing around it, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Document du QCM, dessiné pour le téléphone (27/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_criteres_boitier.svg` | Les cinq exigences du boîtier, puis, pour les six matériaux, la résistance, la tenue au soleil et au sel, l'épaisseur de paroi calculée, la température au soleil et la masse du boîtier. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_3e_C7.3.json`, lui-même calculé par `documents_qcm.py` depuis `materiaux.py` (aucun nombre recopié). | CC0, comme les images du dépôt | QCM, q5, q6, q8, q11, q12, q13, q15 |

## Illustration documentée, 28/12/2026
- Nouvelle création IA : `Images/situation_carte_exposee_documentee.png`, 1536 × 1024, SHA256 `8ff731a8e101ce5e5a33cc2aced006b512531d9260218fb968960f4e9fc0d252`. La carte reste sans boîtier ; montage provisoire fictif, non alimenté dans le visuel, non reproductible comme installation. Aucune réponse au choix de matière.
- Référence architecturale effectivement consultée : [collège de Sainte-Luce, photo officielle 2015](https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), [site établissement](https://site.ac-martinique.fr/clg-sainteluce/?page_id=57). Palette bleue/crème, persiennes. Photo utilisée seulement comme inspiration, non republiée ; le toit et l'équipement sont fictifs, état actuel non attesté. Pas de vue inventée sur la côte ou le bourg.
- Ancien PNG Canva intégralement conservé (SHA256 `c6330d1672c1eddf8ec7df4bc266a7fadce008370a2dd9e706196ee6221694dc`), métadonnées non modifiées. Mandat Pascal : carte blanche images du 27/12 à 20h40.

## Modernisation de la situation — 29 décembre 2026

- `Images/situation_boitier_etudes_brooklyn.webp` : illustration originale de style BD contemporaine réaliste générée par IA pour le dépôt ; scène fictive explicitement indiquée, licence CC BY-SA 4.0.
- Photographie de contexte consultée, téléchargée et examinée : ajay_suresh, « NYC Public Schools - Adams Street Campus », 23 avril 2026, https://commons.wikimedia.org/wiki/File:NYC_Public_Schools_-_Adams_Street_Campus_(55268460558).jpg, https://creativecommons.org/licenses/by/4.0/ (6646 × 4431, originale ; utilisée uniquement comme inspiration). Pas de photographie source republiée, ni de personnes réelles identifiables, ni de bâtiment réel présenté comme site effectif. Continuité du tube aluminium Ø50 × 3, 2 m (dimensions de la séquence), et de l’électronique nue. La situation narrative n’est ni une mesure à l’échelle ni un plan CAO ni un protocole de montage ; les modèles et les documents techniques du cours restent inchangés.
- L’ancien visuel `Images/situation_carte_exposee_documentee.png` reste intact et accessible dans un accordéon de comparaison.


## Boucle 11 — version de lecture documentaire (29/12/2026)

| Fichier | Origine et transformation | Droits | Usage |
|---|---|---|---|
| Images/doc_criteres_boitier_lecture_b11.svg | Fac-similé original produit par generer_fiches_lecture_b11.py à partir du JSON documents_qcm_3e_C7.3.json et contrôlé contre Images/doc_criteres_boitier.svg (source CC0 ci-dessus). Mise en page lisible, données et description identiques, aucune illustration générée ni mesure nouvelle. | CC0 | Version lecture dans qcm_3e_C7.3_boitier-de-la-station.html ; bouton pour revenir au document d’origine. |
