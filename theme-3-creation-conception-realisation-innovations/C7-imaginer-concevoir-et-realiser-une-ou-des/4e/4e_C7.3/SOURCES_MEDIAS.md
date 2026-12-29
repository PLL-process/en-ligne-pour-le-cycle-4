# Sources des médias — 4e_C7.3

Chaque média du lot est décrit ici, avec sa provenance et ses droits (skill `licences-medias-education`).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_bac_jardin.png` | Trois bacs de culture de même taille, côte à côte sur l'herbe : en plastique recyclé gris, en PVC blanc et en teck, chacun planté de jeunes tomates. PNG 1 536 × 1 024, 3.3 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Photorealistic photo of three identical rectangular raised garden planter boxes side by side on grass in a school garden: one made of grey recycled polypropylene plastic, one of smooth white rigid PVC, one of teak wood; each filled with dark soil and young tomato plants; a green fence and trees in the background, natural daylight, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » |

## Image générée par IA (Canva) pour la situation déclenchante (05/11/2026)

Elle montre le problème de la séquence, jamais sa solution. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_emplacement_bacs.png` | Un terrain de terre noire et humide, partagé en carrés par des ficelles tendues, un tas de terre dans chacun. Un tuyau d'arrosage enroulé, un mur de briques. PNG 1 536 × 1 024, 3.8 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic photo of an empty corner of a school garden prepared for eight planter boxes: rectangles marked on the ground with string and wooden pegs, heaps of dark moist soil, a coiled watering pipe, no planter boxes yet, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Documents du QCM, dessinés pour le téléphone (27/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_criteres_bac.svg` | Les six exigences du bac, puis, pour les six matériaux, la résistance, la tenue au soleil, au sel et à l'eau, la recyclabilité et la masse. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_4e_C7.3.json`, lui-même calculé par `documents_qcm.py` depuis `materiaux.py` (aucun nombre recopié). | CC0, comme les images du dépôt | QCM, q10, q12, q13 |
| `Images/doc_cout_bac.svg` | Les trois matériaux retenus : durée de vie, prix d'un bac, coût sur quinze ans. | Même chaîne : `materiaux.py` → `documents_qcm.py` → `document_qcm.py`. | CC0 | QCM, q5, q6, q14, q18 |

## Illustration documentée, 28/12/2026
- Nouvelle création IA : `Images/situation_huit_emplacements_documentee.png`, 1536 × 1024, SHA256 `1093ce7ab2e856bdb26575858e566c6f8b667567979efcc73c34ecf840d36670`. Huit emplacements entiers (2 × 4), pas de bacs construits ni de matériau proposé ; personnages fictifs et terre humide, sans état mesuré.
- Référence photographique effectivement consultée de nouveau : [CastIronSeasoner, Sunshine Community Garden, Bushwick, juin 2026](https://commons.wikimedia.org/wiki/File:Sunshine_Community_Garden,_Bushwick,_Brooklyn,_June_2026.jpg), CC BY 4.0, utilisée comme inspiration, non republiée ; école et aménagement fictifs. 
- PNG Canva original conservé à l’octet, SHA256 `9b25fbd8e8996227c61cf3e7421ad582397bbc00d97050c70384d2b82b882b89`. Mandat Pascal : carte blanche images du 27/12 à 20h40.


## Boucle 11 — version de lecture documentaire (29/12/2026)

| Fichier | Origine et transformation | Droits | Usage |
|---|---|---|---|
| Images/doc_criteres_bac_lecture_b11.svg | Fac-similé original produit par generer_fiches_lecture_b11.py à partir du JSON documents_qcm_4e_C7.3.json et contrôlé contre Images/doc_criteres_bac.svg (source CC0 ci-dessus). Mise en page lisible, données et description identiques, aucune illustration générée ni mesure nouvelle. | CC0 | Version lecture dans qcm_4e_C7.3_bac-du-jardin.html ; bouton pour revenir au document d’origine. |
