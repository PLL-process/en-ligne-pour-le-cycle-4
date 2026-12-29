# Sources des médias — 5e_C7.4

Chaque média du lot est décrit ici, avec sa provenance et ses droits (skill `licences-medias-education`).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_indicateur_hall.png` | Le hall d'un collège : une rangée de cases ouvertes en bois ; au-dessus, un petit boîtier blanc relié par un câble USB à un adaptateur branché sur une prise. PNG 1 536 × 1 024, 2.3 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a school entrance hall with a row of open square wooden cubbies for bags along the wall; above one cubby, a small white plastic box with a single round green LED light; a thin white USB cable runs down the wall to a sealed white USB power adapter plugged into a wall socket; tiled floor, soft indoor light, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » |

## Image générée par IA (Canva) pour la situation déclenchante (05/11/2026)

Elle montre le problème de la séquence, jamais sa solution. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_indicateur_usb.png` | Un boîtier métallique aux voyants de couleur allumés, relié par un câble à un ordinateur portable, sur une table de la salle de technologie. PNG 1 536 × 1 024, 2.4 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic photo of a small handmade electronic box with a few coloured LEDs on a school workshop table, connected by a single USB cable to a laptop, a classroom in the background, no people, no readable text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Documents du QCM, dessinés pour le téléphone (27/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_conso_hall.svg` | Les trois composants de l'indicateur du hall : courant, durée par jour, énergie ; le total de la journée. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_5e_C7.4.json`, lui-même calculé par `documents_qcm.py` depuis `energie.py` (aucun nombre recopié). | CC0, comme les images du dépôt | QCM, q4, q8 |
| `Images/doc_sources_hall.svg` | Les sources de l'indicateur : énergie stockée, rendement et énergie utile des piles et de l'accu ; le secteur ; la récolte du panneau en Martinique. | Même chaîne : `energie.py` → `documents_qcm.py` → `document_qcm.py`. | CC0 | QCM, q5, q7, q9, q11, q12 |


## 29/12/2026 — Modernisation documentaire, thème 3 : Brooklyn (New York)

- `Images/situation_indicateur_usb_brooklyn_bd.jpg` (1536 × 1024, JPEG, 479622 octets ; SHA256 `3ac2f9fc481efb1155af6d371202bbcdc3dd86e0d924321fbfc6f7a18f9a4dba`) : illustration originale de type BD réaliste (OpenAI). Dans collège fictif de Brooklyn, deux élèves et le même boîtier à un seul voyant ; atelier (USB continu vers ordinateur allumé, voyant vert) puis hall sans ordinateur (voyant éteint). Aucune alternative énergétique révélée ni schéma de câblage, le capteur interne n’est pas montré, tension du scénario inchangée.
- Référence architecturale de contexte : **Yitz711**, [Seth Low I.S. 96.jpg](https://commons.wikimedia.org/wiki/File:Seth_Low_I.S._96.jpg), 30/07/2025, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), photographie 3072 × 4096 téléchargée et inspectée. Inspiration du contexte scolaire régional seulement, aucun relevé d’intérieur. Hall et protagonistes fictifs repris du visuel approuvé `5e_C7.1/Images/situation_casiers_hall_premium.png`, matériel inspiré de la version USB validée du 28/12/2026.
- Ancien visuel martiniquais validé conservé intact dans un volet facultatif. Ancien Canva de synthèse également préservé sous son chemin original. Synthèse harmonisée. Hypothèses énergétiques historiques de Martinique (5,3 h équivalent plein soleil, 30 % pertes) conservées sans les attribuer à Brooklyn ; billet de sortie présenté en transfert martiniquais. Les questions, réponses, barèmes, QCM, chiffres, scripts, voix, films et ressources techniques n’ont pas changé.


## Boucle 11 — version de lecture documentaire (29/12/2026)

| Fichier | Origine et transformation | Droits | Usage |
|---|---|---|---|
| Images/doc_conso_hall_lecture_b11.svg | Fac-similé original produit par generer_fiches_lecture_b11.py à partir du JSON documents_qcm_5e_C7.4.json et contrôlé contre Images/doc_conso_hall.svg (source CC0 ci-dessus). Mise en page lisible, données et description identiques, aucune illustration générée ni mesure nouvelle. | CC0 | Version lecture dans qcm_5e_C7.4_indicateur-du-hall.html ; bouton pour revenir au document d’origine. |
