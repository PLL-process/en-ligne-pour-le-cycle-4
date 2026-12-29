# Sources des médias — 4e_C7.4

Chaque média du lot est décrit ici, avec sa provenance et ses droits (skill `licences-medias-education`).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_jardin_new_york_solaire.png` | Le jardin connecté dans la cour d'une école de Brooklyn : un bac en bois avec des plants de tomates, un petit panneau solaire sur un poteau, un boîtier gris de commande, une cuve d'eau avec sa pompe ; école en briques et tours au fond. PNG 1 536 × 1 024, 3.2 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 30/10/2026 (média Canva MAHZgAqoc24). Demande : « Realistic photo of a small connected school vegetable garden in a Brooklyn, New York school courtyard: a raised wooden planter box with young tomato plants, a soil moisture sensor probe pushed into the soil with a thin cable, a small water tank with a small pump and a drip irrigation hose, a small solar panel on a pole, a grey weatherproof control box on a post, red brick school building and city towers behind, daylight, no people, no text, no logos, the whole garden visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » |

*Le 30/10/2026, cette image remplace `synthese_jardin_connecte.png` (même demande, « in Martinique », avec des palmiers) : le jardin de 4e est à New York, et Pascal a demandé « tout à NY ». L'ancien fichier est retiré du lot.*

## La même image du jardin, sans panneau, pour la situation déclenchante (05/11/2026)

Copie, octet pour octet, de l'image de `4e_C9.1` (même provenance, mêmes droits). Pascal, le 05/11/2026 : « il manque aussi des images réalistes ». Elle montre le jardin au fond de la cour **sans source d'énergie visible** : l'image au panneau solaire ci-dessus donnerait la réponse de la séquence ; elle reste dans la synthèse.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_jardin_new_york.png` | Le jardin connecté d'une école de Brooklyn : un bac en bois avec des plants de tomates, la sonde d'humidité reliée à un boîtier gris sur un piquet, une petite cuve avec sa pompe et son goutte-à-goutte ; immeubles de briques et tours au fond. PNG 1 536 × 1 024, 2.8 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a small connected school vegetable garden in a Brooklyn, New York school courtyard: a raised wooden planter box with young tomato plants, a soil moisture sensor probe pushed into the soil with a thin cable running to a small grey weatherproof control box with one small LED on a short post, a small water tank with a small pump and a drip irrigation line, red brick school building and city towers behind, overcast daylight, no people, no text, no logos, the whole planter visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026 : le jardin et son boîtier gris, sans source d'énergie visible — c'est la question de la séquence) |



## Documents du QCM, dessinés pour le téléphone (27/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_conso_jardin.svg` | Les cinq composants du jardin connecté : courant, durée par jour, énergie ; le total de la journée. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_4e_C7.4.json`, lui-même calculé par `documents_qcm.py` depuis `energie.py` (aucun nombre recopié). | CC0, comme les images du dépôt | QCM, q3, q4, q5, q14 |
| `Images/doc_sources_jardin.svg` | Les sources du jardin : énergie stockée, rendement et énergie utile des piles et de l'accu ; le secteur ; la récolte du panneau à New York. | Même chaîne : `energie.py` → `documents_qcm.py` → `document_qcm.py`. | CC0 | QCM, q7, q9, q11 |

## Modernisation de la situation déclenchante — 29/12/2026

- `Images/situation_energie_jardin_brooklyn_bd.jpg` : illustration BD réaliste contemporaine générée par IA (ChatGPT), 1 536 × 1 024, nouvelle scène fictive. Ancienne image Canva sans acteurs ; la pompe était représentée à l'extérieur de la cuve alors que la fiche de la séquence indique une pompe immergée de 5 V. L'édition narrative reprend les acteurs et le jardin du projet précédemment validé. Elle ne montre aucune source d'énergie installée ni eau en circulation : le besoin reste entier et l'élève doit comparer les sources. La pompe est immergée, à l'intérieur de la cuve fermée (elle n'est donc pas visible).
- Jardin fictif de Brooklyn, continuité de la scène C7.1 validée le 27/12/2026. Références documentaires effectivement téléchargées, vérifiées et examinées, non republiées : [Sunshine Community Garden, Bushwick](https://commons.wikimedia.org/wiki/File:Sunshine_Community_Garden,_Bushwick,_Brooklyn,_June_2026.jpg), CastIronSeasoner, 28/06/2026 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), SHA256 `1348348d37f8f40c96717d4d31efe2366310738cefe03b414ef67925812a4140` ; [Adams Street Campus, Brooklyn](https://commons.wikimedia.org/wiki/File:NYC_Public_Schools_-_Adams_Street_Campus_(55268460558).jpg), Ajay Suresh, 23/04/2026 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), SHA256 `1a3d31a2c4a0e667a746148b803899fe6346409ab567de9447bf913882418b0a`. Empreintes identiques à celles du précédent lot C7.1. La nouvelle image est une création IA inspirée du décor déjà validé, pas une photographie ni une observation de ces sites réels.
- Adaptation/création : Sentinelle du Continuum pour Pascal, diffusée sous [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), crédit indiqué dans la légende. L'ancien PNG Canva reste intact et accessible dans le volet de comparaison historique.


## Boucle 11 — version de lecture documentaire (29/12/2026)

| Fichier | Origine et transformation | Droits | Usage |
|---|---|---|---|
| Images/doc_conso_jardin_lecture_b11.svg | Fac-similé original produit par generer_fiches_lecture_b11.py à partir du JSON documents_qcm_4e_C7.4.json et contrôlé contre Images/doc_conso_jardin.svg (source CC0 ci-dessus). Mise en page lisible, données et description identiques, aucune illustration générée ni mesure nouvelle. | CC0 | Version lecture dans qcm_4e_C7.4_energie-du-jardin.html ; bouton pour revenir au document d’origine. |
