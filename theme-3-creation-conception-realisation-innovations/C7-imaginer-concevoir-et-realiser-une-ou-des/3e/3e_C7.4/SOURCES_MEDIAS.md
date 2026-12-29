# Sources des médias — 3e_C7.4

Chaque média du lot est décrit ici, avec sa provenance et ses droits (skill `licences-medias-education`).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_station_alerte.png` | La station d'alerte cyclonique sur le toit d'un collège : mât, anémomètre, girouette, panneau solaire, sirène, gyrophare, boîtier ; la mer au loin. PNG 1 536 × 1 024, 2.0 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a small autonomous cyclone warning station on a galvanized steel mast on the flat roof of a school in Martinique: cup anemometer and wind vane at the top, a small solar panel on a side arm, a white weatherproof electronics box, a horn siren and a small orange beacon light mounted on the mast, a short radio antenna, the sea in the distance, cloudy sky, no people, no text, no logos, the whole mast visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » |

## Image générée par IA (Canva) pour la situation déclenchante (05/11/2026)

Elle montre le problème de la séquence, jamais sa solution. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_cyclone_nuit.png` | La nuit, sous une pluie battante, une petite station météo sur un toit, un voyant rouge allumé. Autour, le quartier est presque entièrement dans le noir. PNG 1 536 × 1 024, 2.2 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic photo at night during a hurricane: a small weather station on a mast on the roof of a school annex, lashed by horizontal rain and wind, the whole neighbourhood plunged into darkness after a power cut, only one tiny red light glowing on the station, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Ancienne situation déclenchante (05/11/2026), conservée comme référence avant la refonte du 27/12/2026 |

## Illustration de la situation déclenchante validée le 27/12/2026

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_cyclone_nuit_premium.png` | La station fictive sous la pluie : anémomètre, girouette, sirène, gyrophare rouge et coffret fermé, sur un toit devant un quartier martiniquais imaginé. Aucun dispositif de secours révélé. PNG 1 536 × 1 024, 2 613 135 octets. | Illustration originale produite avec ChatGPT (génération d'image) le 27/12/2026 ; références visuelles : l'ancienne situation, `3e_C4.3/Images/station_3d_affiche.webp` et le film de fonctionnement de la station. Validée par Pascal après comparaison avant/après. SHA256 `91b4efe9c62108ac3056f3ed08bf2baaf847d75757ef7342ea9f92304ce24892`. | Rendu généré par IA signalé dans la légende ; aucun personnage ou lieu réel identifiable ; fichier source intact, utilisation pédagogique sur le dépôt public autorisée par Pascal. Ne pas le présenter comme une photographie ou une preuve de fonctionnement réel. | Séquence, situation déclenchante |

Le fichier Canva historique reste présent, inchangé. Le nouveau cadrage montre l'instant de l'alerte et ne prétend pas démontrer une autonomie après la coupure.

## Documents du QCM, dessinés pour le téléphone (27/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_conso_station.svg` | Les cinq composants de la station un jour d'alerte : courant, durée, énergie ; le total de la journée. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_3e_C7.4.json`, lui-même calculé par `documents_qcm.py` depuis `energie.py` (aucun nombre recopié). | CC0, comme les images du dépôt | QCM, q2, q3, q18 |
| `Images/doc_sources_station.svg` | Les sources : énergie stockée, rendement et énergie utile d'une pile 9 V, de 4 piles AA et d'un accu 18650 ; la récolte moyenne du panneau en Martinique. | Même chaîne : `energie.py` → `documents_qcm.py` → `document_qcm.py`. | CC0 | QCM, q4, q5, q8, q26 |


## Boucle 11 — version de lecture documentaire (29/12/2026)

| Fichier | Origine et transformation | Droits | Usage |
|---|---|---|---|
| Images/doc_conso_station_lecture_b11.svg | Fac-similé original produit par generer_fiches_lecture_b11.py à partir du JSON documents_qcm_3e_C7.4.json et contrôlé contre Images/doc_conso_station.svg (source CC0 ci-dessus). Mise en page lisible, données et description identiques, aucune illustration générée ni mesure nouvelle. | CC0 | Version lecture dans qcm_3e_C7.4_energie-de-la-station.html ; bouton pour revenir au document d’origine. |
