# Sources des médias — 5e_C8.1

Chaque média du lot est décrit ici, avec sa provenance et ses droits (skill `licences-medias-education`).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_patere_hall.png` | Une rangée de patères en métal vissées au mur d'un hall couvert ; un sac à dos mouillé pend à l'une d'elles, quelques gouttes sur le carrelage. PNG 1 536 × 1 024, 2.3 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a row of single metal coat hooks screwed to the painted wall of a covered school entrance hall in the Caribbean; a wet school backpack hangs from one hook, another hook is visibly bent downward, a few rain drops on the tiled floor, soft daylight, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

## Documents du QCM (25/11/2026, n°345)

Création originale Fable, CC0. Dessinés par `_outils/document_qcm.py` depuis `documents_qcm_5e_C8.1.json`, lui-même
écrit par `documents_qcm.py` avec le modèle `patere.py` (n°233).

| Fichier | Ce qu'il donne à lire | Questions |
|---|---|---|
| `Images/doc_deux_coefficients.svg` | le coefficient de sécurité de chaque matériau, sur la rupture et sur la limite élastique | 8, 9 |
| `Images/doc_plie_casse.svg` | la charge où chaque crochet plie pour toujours (simulation) et celle où il casse (banc) | 10, 11, 12 |
| `Images/doc_cout_delai.svg` | pour les quatre matériaux qui tiennent : coefficient, coût des 40 patères, heures d'atelier | 25, 30 |


## Référence géométrique 3D du simulateur (29/12/2026)

- `Images/patere_reference_geometrie.jpg` : rendu Blender 4.3.2 original Sentinelle du Continuum et Pascal, CC0. Bras rectangulaire 60 × 25 × 12 mm, d'après les constantes de `patere.py`, cohérentes avec la description du schéma interactif. Couleur de repérage sans choix de matériau. Le mur est symbolique, non coté ; aucun dispositif réel de fixation ni fabrication certifiée. Aucune charge ni déformation calculée.
- Sources reproductibles : `modeles_3d/patere_reference_geometrie.blend`, `modeles_3d/patere_reference_geometrie.py` et `modeles_3d/patere_reference_geometrie.json`, originales CC0. Géométrie vérifiée en mètres à 1e-6 m, connexion des faces à x=0, unités millimètres dans Blender.
- Le visuel Canva de la situation (crochets recourbés) reste inchangé et identifié comme illustration IA, distincte du modèle idéalisé. La figure du simulateur reste animée et ne change pas.

## 29/12/2026 — Patères à Brooklyn : ancrage et situation d’interclasse

- Nouvelle illustration originale IA (ChatGPT), scène fictive dans un hall scolaire de Brooklyn, New York, à l’interclasse ; adultes et élèves fictifs, aucun établissement réel identifiable. Référence architecturale extérieure et de quartier consultée : [Adams Street Campus, Brooklyn — Ajay Suresh, 23 avril 2026](https://commons.wikimedia.org/wiki/File:NYC_Public_Schools_-_Adams_Street_Campus_(55268460558).jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), photographie non reproduite et aucun intérieur authentique revendiqué. JPEG 1536 × 1024 SHA256 `b1e9544ac29f4189d8a41f0bfebf6ca8a1b0c721686412f4339c8cbe982ec4a7`. L'ancienne image Canva caribéenne est préservée intacte (volet de comparaison facultatif et synthèse existante). Le visuel n’est ni une mesure ni une preuve de tenue mécanique.
- Mandat de Pascal du 29/12/2026 : thème 3 à New York, lieu de l’action explicite. L’étude de transfert en Martinique est séparée ; les données et le modèle pédagogique sont inchangés.
