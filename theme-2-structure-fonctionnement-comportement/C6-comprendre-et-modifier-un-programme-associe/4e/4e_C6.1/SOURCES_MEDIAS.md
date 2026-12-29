# Sources des médias — Lot 4e_C6.1 · C6.3 « Ajuster le programme du jardin »

Tous les médias sont des **créations originales** pour le projet (règle images v2 :
chaque image est un document à LIRE — aucune image décorative). Aucune image de manuel,
de Google Images ou de site tiers ; aucun hotlinking.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/releves_jardin.svg` | SVG original (Fable) | image-objet : trois extraits de relevés simulés (mardi, mercredi, jeudi), courbe et état de la pompe, sans verdict (act. 1, QCM q1) ; redessiné le 22/12/2026 | CC0 | ~9 Ko |
| `Images/doc_deux_seuils_jardin.svg` | SVG original (Fable) | document neutre : les deux seuils 35 et 45 %, l'humidité à 40 % (QCM q5), 22/12/2026 | CC0 | ~3 Ko |
| `Images/hysteresis_deux_seuils.svg` | SVG original (Fable) | image-explication : seuil unique vs deux seuils, la règle de l'écart (act. 2 ; la synthèse élève dit la même chose en cases, sans le schéma) | CC0 | ~5 Ko |
| `Images/banc_test_scenarios.svg` | SVG original (Fable) | image-objet : la méthode en 5 étapes et le tableau des 4 scénarios, verdicts à prévoir (act. 3) | CC0 | ~6 Ko |

Alt/desc intégrés à chaque SVG et aux balises d'appel ; lisibilité en niveaux de gris
vérifiée (étiquettes textuelles systématiques, verdicts en toutes lettres — jamais la
couleur seule) ; valeurs électriques cohérentes (maquette de classe en TBT, 5 V au plus — le secteur 230 V n'apparaît
que comme interdit).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_jardin_new_york_solaire.png` | Le jardin connecté dans la cour d'une école de Brooklyn : un bac en bois avec des plants de tomates, un petit panneau solaire sur un poteau, un boîtier gris de commande, une cuve d'eau avec sa pompe ; école en briques et tours au fond. PNG 1 536 × 1 024, 3.2 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 30/10/2026 (média Canva MAHZgAqoc24). Demande : « Realistic photo of a small connected school vegetable garden in a Brooklyn, New York school courtyard: a raised wooden planter box with young tomato plants, a soil moisture sensor probe pushed into the soil with a thin cable, a small water tank with a small pump and a drip irrigation hose, a small solar panel on a pole, a grey weatherproof control box on a post, red brick school building and city towers behind, daylight, no people, no text, no logos, the whole garden visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

*Le 30/10/2026, cette image remplace `synthese_jardin_connecte.png` (même demande, « in Martinique », avec des palmiers) : le jardin de 4e est à New York, et Pascal a demandé de « le passer à New York ». L'ancien fichier est retiré du lot.*

## Document du QCM (28/11/2026, n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_programme_corrige_jardin.svg` | Les deux lignes du programme corrigé du jardin et le cas « sinon », sans verdict de scénario. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_4e_C6.1.json`, lui-même LU dans la séquence (correction de l'activité 2, « LIGNE 1 », « LIGNE 2 ») par `documents_qcm.py`. | CC0, comme les images du dépôt | QCM, q9, q19, q20, q22 |


## 29/12/2026 — Lecture chronogramme de l'hystérésis

`Images/hysteresis_deux_seuils_lecture.svg` : adaptation CC0 de `Images/hysteresis_deux_seuils.svg`, activité 2. Avant : les deux courbes différaient ; la pompe était dessinée éteinte quand la mesure initiale était sous le seuil et l'état final du panneau droit contredisait le redémarrage sous 35 %. Les barres n'étaient pas déduites des mesures. Après : une même série de 19 mesures illustratives, points visibles et barres calculées à chaque mesure, pendant une plage horaire autorisée. Le seuil unique (<40 %) démarre cinq fois, le programme à hystérésis (<35 %, arrêt >45 %) une fois puis s'arrête une fois. Le texte indique l'étendue totale des variations, 2–4 points, et non leur seule amplitude ; l'affirmation excessive selon laquelle tous les systèmes utilisent l'hystérésis disparaît. Il ne s'agit pas de relevés expérimentaux. La règle est celle du programme de l'activité elle-même et correspond à l'aide 2. L'ancien SVG est conservé à son URL.


### Boucle 11 — Documents techniques en lecture étroite (29/12/2026)

Les versions `_lecture_b11.svg` sont des redessins vectoriels originaux CC0 par Sentinelle du Continuum à partir des documents CC0 du dépôt. Les descriptions accessibles, données et statuts « muet/corrigé » sont conservés ; l’illustration n’est pas une preuve expérimentale. La page conserve les mêmes questions et les anciens SVG restent disponibles.

| Original | Lecture modernisée | Raison |
|---|---|---|
| `banc_test_scenarios.svg` | `Images/banc_test_scenarios_lecture_b11.svg` | Séparer la préparation du test et la prévision, sans découvrir les résultats avant la manipulation. |
| `releves_jardin.svg` | `Images/releves_jardin_lecture_b11.svg` | Lire les mêmes courbes et instants (géométrie de données exacte) sans classer les trois scénarios à l’avance. |
