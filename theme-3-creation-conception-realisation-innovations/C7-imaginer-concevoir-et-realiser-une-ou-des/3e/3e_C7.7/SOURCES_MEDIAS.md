# Sources des médias — 3e_C7.7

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
| `Images/situation_impression_ratee.png` | Un boîtier gris imprimé en 3D, encore sous la buse de l'imprimante : le dessus est gondolé, les flancs couverts de fils de plastique, comme une toile d'araignée. PNG 1 536 × 1 024, 2.4 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic close-up photo of a failed 3D-printed grey plastic box just removed from a 3D printer bed: stringy hairy surfaces where support material was torn off, a lid fused to the base, a wavy rim, the printer nozzle visible in the blurred background, no people, no readable text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Document du QCM, dessiné pour le téléphone (27/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_dessin_boitier.svg` | Cinq cotes du dessin du boîtier (paroi, casquette, rainure, jeu du couvercle, angles internes), et ce que tient l'imprimante 3D pour chacune. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_3e_C7.7.json`, lui-même calculé par `documents_qcm.py` depuis `moyens.py` (aucun nombre recopié). | CC0, comme les images du dépôt | QCM, q3, q5, q6, q7, q8, q10, q12 |

## Essai prédit et labo SimuLab « La casquette tiendra-t-elle ? » (05/12/2026)

Dessin isométrique écrit en code par l'écosystème Pascal/Claude (Fable), avec le moteur **SimuLab** (licence MIT,
© 2026 ecapri-dev, @0xKapri), versé dans `_outils/simulab/`. Vue à la loupe du bord du boîtier (1 unité du dessin =
0,1 mm). Aucun modèle 3D, aucune image téléchargée ; polices JetBrains Mono, Silkscreen, Caveat (SIL Open Font License).
Licence du dépôt pour le dessin et le texte : **CC BY-NC-SA 4.0** (règle d'or n°321) ; moteur commun des essais :
`_outils/essai_predit/`.

| Fichier | Nature | Provenance | Licence | Usage |
|---|---|---|---|---|
| `#ep-casquette` (séance 3, avant l'activité 3) | Essai prédit, trois essais : 45° sans support, 70° sans support, 70° avec supports puis arrachés | `_generation/essais_predits/ep-casquette.ep` | CC BY-NC-SA 4.0 | la page |
| `Images/labo_casquette_impression.html` | Page autonome engendrée (le dessin, piloté par l'essai) | `_outils/simulab/tools/build.mjs` depuis `_generation/simulab/casquette/` (`model.js`, `demo.js`, `demo.json`) | CC BY-NC-SA 4.0 ; moteur MIT | cadre de l'essai (~421 Ko) |
| `Images/labo_casquette_impression_complet.jpg` | Image fixe : la casquette à 45° finie, sans support | `_outils/simulab/tools/image_fixe.mjs`, Chromium piloté par Playwright, 1 128 × 546 px, 05/12/2026 | CC BY-NC-SA 4.0 | le papier, et la page sans script (~85 Ko) |

Nombres du modèle (`_generation/simulab/casquette/model.js`) : couche de 0,2 mm et surplomb de 45° tirés de
`moyens.py` du lot ; cordon de 0,45 mm de large pour une buse de 0,4 mm (Prusa Research, « Modeling with 3D printing in
mind », help.prusa3d.com, consulté le 05/12/2026 — même page : une imprimante tient proprement un surplomb de 45 à
60° selon la buse et les réglages, et chaque couche doit être posée sur une autre). Décalage d'une couche :
0,2 mm × tan(angle) — 0,20 mm à 45°, 0,55 mm à 70°. Supposé, et dit dans la note du labo : un cordon tient s'il repose
au moins à moitié sur la couche du dessous (56 % à 45°, 0 % à 70°).

## Continuité de fabrication — atelier de Brooklyn, 29 décembre 2026

- `Images/situation_produire_boitier_brooklyn.webp` : illustration narrative originale générée par IA (BD contemporaine réaliste), atelier scolaire fictif du thème 3 / New York, projet de station cyclonique destinée à la Martinique. La pièce n'est pas montrée dans la nouvelle image de contexte : aucun défaut ni résultat n'est réinventé.
- Source géographique : ajay_suresh, [NYC Public Schools - Adams Street Campus](https://commons.wikimedia.org/wiki/File:NYC_Public_Schools_-_Adams_Street_Campus_(55268460558).jpg), 23 avril 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Photographie originale de 6 646 × 4 431 téléchargée et examinée, inspiration architecturale seulement ; aucune photo source republiée, ni partenariat réel prétendu. SHA256 1a3d31a2c4a0e667a746148b803899fe6346409ab567de9447bf913882418b0a.
- L'illustration nouvelle est une scène originale de contexte sous CC BY-SA 4.0, les ressources historiques du dépôt restent sous leur licence d'origine. Les personnages fictifs et l'atelier assurent la continuité avec C7.3/C7.5.
- `Images/situation_impression_ratee_prototype_tp.png`, PNG SHA256 1b3fef0177a01cfc98511d9573751d7ea653dbb5b1f528d17fdba9ffb5251b81, demeure affiché à l'identique (document d'observation), sans retouche, ni recadrage, ni occultation, et sous sa légende d'origine. Même géométrie de TP et mêmes défauts, aucune addition d'indice. Voir RAPPORT_CONTINUITE_PROTOTYPE_2026-12-28.md.


## Boucle 11 — version de lecture documentaire (29/12/2026)

| Fichier | Origine et transformation | Droits | Usage |
|---|---|---|---|
| Images/doc_dessin_boitier_lecture_b11.svg | Fac-similé original produit par generer_fiches_lecture_b11.py à partir du JSON documents_qcm_3e_C7.7.json et contrôlé contre Images/doc_dessin_boitier.svg (source CC0 ci-dessus). Mise en page lisible, données et description identiques, aucune illustration générée ni mesure nouvelle. | CC0 | Version lecture dans qcm_3e_C7.7_produire-le-boitier.html ; bouton pour revenir au document d’origine. |
