# Sources des médias — 4e_C7.5

Chaque média du lot est décrit ici, avec sa provenance et ses droits (skill `licences-medias-education`).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_jardin_new_york_solaire.png` | Le jardin connecté dans la cour d'une école de Brooklyn : un bac en bois avec des plants de tomates, un petit panneau solaire sur un poteau, un boîtier gris de commande, une cuve d'eau avec sa pompe ; école en briques et tours au fond. PNG 1 536 × 1 024, 3.2 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 30/10/2026 (média Canva MAHZgAqoc24). Demande : « Realistic photo of a small connected school vegetable garden in a Brooklyn, New York school courtyard: a raised wooden planter box with young tomato plants, a soil moisture sensor probe pushed into the soil with a thin cable, a small water tank with a small pump and a drip irrigation hose, a small solar panel on a pole, a grey weatherproof control box on a post, red brick school building and city towers behind, daylight, no people, no text, no logos, the whole garden visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » |

*Le 30/10/2026, cette image remplace `synthese_jardin_connecte.png` (même demande, « in Martinique », avec des palmiers) : le jardin de 4e est à New York, et Pascal a demandé « tout à NY ». L'ancien fichier est retiré du lot.*

## Image générée par IA (Canva) pour la situation déclenchante (05/11/2026)

Elle montre le problème de la séquence, jamais sa solution. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_trois_kits.png` | Trois boîtes en carton ouvertes sur une table, chacune avec une carte, une sonde, une petite pompe et un tuyau. Devant, trois verres d'eau. PNG 1 536 × 1 024, 2.6 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic photo of three identical opened cardboard kits side by side on a school workshop table, each assembled with a small microcontroller board, a small water pump, plastic tubing and a soil moisture probe, the pumps dry and still, a glass of water nearby, no people, no readable text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Documents du QCM, dessinés pour le téléphone (27/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_cas_jardin.svg` | Les trois prototypes livrés : ce qu'on observe, et les constituants montés. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_4e_C7.5.json`, lui-même LU dans la séquence par `documents_qcm.py` (l'établi : `const CAS`, `const CONST`). | CC0, comme les images du dépôt | QCM, q6, q8, q10 |
| `Images/doc_courant_jardin.svg` | Le courant que demande chaque constituant, et ce que fournissent le câble USB et l'alimentation externe. | Même chaîne, lu dans l'établi (`const CONST`, `const BUDGET`). | CC0 | QCM, q7, q11 |
| `Images/doc_programme_jardin.svg` | Le programme téléversé dans la carte, ligne par ligne. | Même chaîne, lu dans le bloc « programme » de l'établi. | CC0 | QCM, q9, q12, q18 |


## Boucle 11 — version de lecture documentaire (29/12/2026)

| Fichier | Origine et transformation | Droits | Usage |
|---|---|---|---|
| Images/doc_cas_jardin_lecture_b11.svg | Fac-similé original produit par generer_fiches_lecture_b11.py à partir du JSON documents_qcm_4e_C7.5.json et contrôlé contre Images/doc_cas_jardin.svg (source CC0 ci-dessus). Mise en page lisible, données et description identiques, aucune illustration générée ni mesure nouvelle. | CC0 | Version lecture dans qcm_4e_C7.5_jardin-incomplet.html ; bouton pour revenir au document d’origine. |
