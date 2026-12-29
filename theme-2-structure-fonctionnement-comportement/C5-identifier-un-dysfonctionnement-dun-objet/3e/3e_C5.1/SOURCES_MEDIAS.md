# Sources des médias — Lot 3e_C5.1 → C5.4 « SOS station : réparer plutôt que jeter »

Tous les médias sont des **créations originales** pour le projet (règle images v2 :
chaque image est un document à LIRE — aucune image décorative). Aucune image de manuel,
de Google Images ou de site tiers ; aucun hotlinking.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/station_en_panne_symptomes.svg` | SVG original (Fable) | image-objet : constats à lire (act. 1, QCM) | CC0 | ~5 Ko |
| `Images/arbre_diagnostic_sirene.svg` | SVG original (Fable) | image-objet : organigramme à parcourir, quatre questions dont le fusible (act. 2, QCM ; redessiné le 22/12/2026) | CC0 | ~6 Ko |
| `Images/chaine_sirene_points_test.svg` | SVG original (Fable) | image-objet : points de test à exploiter, microcontrôleur alimenté à part (act. 3-4, QCM ; redessiné le 22/12/2026) | CC0 | ~5 Ko |
| `Images/plan_cote_support_girouette.svg` | SVG original (Fable) | image-objet : cotes à relever (act. 5, QCM) | CC0 | ~5 Ko |
| `Images/procedes_fabrication_piece.svg` | SVG original (Fable) | image-objet : comparatif à lire (act. 5, QCM) | CC0 | ~6 Ko |
| `Images/capture_corrige_support_girouette_3d.png` | vue 3D calculée (16/11/2026) : le maillage du fichier `support_girouette_corrige.stl`, tracé par three.js dans Chromium — `_generation/corrige_support_girouette.py` (pièce construite par opérations booléennes, bibliothèque manifold3d, d'après les cotes du plan coté) | corrigé du défi FreeCAD du Bonus : le support terminé ; le STL est donné avec la correction (règles d'or n°332 et n°336). Ce n'est pas une capture de FreeCAD : c'est la vue du STL que FreeCAD exporterait pour cette pièce | CC0 | ~30 Ko |

Alt/desc intégrés à chaque SVG et aux balises d'appel ; lisibilité en niveaux de gris
vérifiée (étiquettes textuelles systématiques) ; valeurs électriques cohérentes (12 V TBT).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_station_alerte.png` | La station d'alerte cyclonique sur le toit d'un collège : mât, anémomètre, girouette, panneau solaire, sirène, gyrophare, boîtier ; la mer au loin. PNG 1 536 × 1 024, 2.0 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a small autonomous cyclone warning station on a galvanized steel mast on the flat roof of a school in Martinique: cup anemometer and wind vane at the top, a small solar panel on a side arm, a white weatherproof electronics box, a horn siren and a small orange beacon light mounted on the mast, a short radio antenna, the sea in the distance, cloudy sky, no people, no text, no logos, the whole mast visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |


## La station pièce par pièce, prise dans `3e_C4.3` (16/11/2026, skill anatomy)

Activité 1 (séance 1), sous le relevé des symptômes, dans un dépliant fermé : un cadre vers la figure de `3e_C4.3`,
**sans copie** dans ce dossier.

| Fichier | Ce qu'il montre | Provenance | Droits |
|---|---|---|---|
| `../../../C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/station_en_pieces.html` | La station d'alerte du collège, avant le cyclone, 18 pièces numérotées ; un bouton ouvre le coffret (ses 7 pièces sortent en colonne, dont le fusible). Elle ne dit pas quelle pièce est en panne. | Dessin original, voir `3e_C4.3/SOURCES_MEDIAS.md` (générateur, kit Anatomy, commit `1482e84`) | Dessin : CC BY-NC-SA 4.0. Code du kit dans la page : licence MIT, © 2026 Ryan |

## La station en 3D, quand tout marche, prise dans `3e_C4.3` (03/12/2026, Blender)

Décision de Pascal du 03/12/2026 (« 1 et 2 oui » : le même film, tel quel). Activité 1 (séance 1), entre le relevé des
symptômes et la figure : le film de `3e_C4.3`, **sans copie** dans ce dossier, comme la figure. Le texte du bloc dit
qu'il montre la station avant le cyclone, quand tout marche, et fait comparer avec le relevé ; il ne dit pas quelle
pièce est en panne.

| Fichier | Ce qu'il montre | Provenance | Droits |
|---|---|---|---|
| `../../../C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/Films/station_alerte_fonctionnement.webm` · `.mp4` · `.fr.vtt` | Le film réaliste « Comment ça marche ? » de la station entière, avec la voix de Nicolas : le vent, la pluie, la pression, le seuil, puis la sirène, le gyrophare et la radio ; dix-huit numéros, ceux de la figure « pièce par pièce ». | Création originale, voir `3e_C4.3/SOURCES_MEDIAS.md` (`_outils/film_3d/films/station_alerte/`) | CC BY-NC-SA 4.0 |
| `../../../C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/Images/station_alerte_fonctionnement.jpg` · `station_alerte_fonctionnement_bande.jpg` | La dernière image du film (son affiche, et ce qui reste sous « mouvement réduit ») ; la bande de ses six moments. | Même film | CC BY-NC-SA 4.0 |

À l'impression, le bloc est caché (la séquence garde ses 4 pages). Captures de comparaison de la PR, à 390 px :
`_generation/captures_film_station/avant-390-activite1.png` (l'activité 1 telle que `main` l'affichait, du relevé vers le
bas) et `apres-390-activite1.png` (la même zone, avec le film). Captures du navigateur de ce lot (Chromium), 03/12/2026,
256 couleurs, CC0. Aucune page élève ne les affiche.


## 28/12/2026 : station après le cyclone

- `Images/situation_station_apres_cyclone.png`, illustration originale IA, 1536 × 1024, SHA256 `d747830b7f4c995215cd9289a15c0b6625c9cff01c687f430ef4f9107ab9c37d`. Continuité avec la scène de réseau 3e C4.7 (#1856). Girouette suspendue à la fixation cassée, coffret fermé, voyant vert allumé, anémomètre et collecteur de pluie en place; sirène et gyrophare non actifs. La photographie ne prouve pas l'absence de son ni sa cause.
- Référence architecturale consultée : [collège Sainte-Luce, photo officielle 2015](https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), [site officiel](https://site.ac-martinique.fr/clg-sainteluce/?page_id=57). Photo non republiée ; décor et installation fictifs. L'image ne constitue ni une preuve de dégâts ni un plan technique. Illustration IA du dépôt, mêmes conditions de diffusion que les autres illustrations originales de la séquence.
- Ancien `Images/synthese_station_alerte.png` conservé à l'identique SHA256 `fad44d080f7792304191b70965d436b0c14e27343ab6830654d76e6ca98bddf4`. Films et captures existants conservés.


### Boucle 11 — Documents techniques en lecture étroite (29/12/2026)

Les versions `_lecture_b11.svg` sont des redessins vectoriels originaux CC0 par Sentinelle du Continuum à partir des documents CC0 du dépôt. Les descriptions accessibles, données et statuts « muet/corrigé » sont conservés ; l’illustration n’est pas une preuve expérimentale. La page conserve les mêmes questions et les anciens SVG restent disponibles.

| Original | Lecture modernisée | Raison |
|---|---|---|
| `arbre_diagnostic_sirene.svg` | `Images/arbre_diagnostic_sirene_lecture_b11.svg` | Lire chaque question et ses deux issues sans perdre le chemin ; mêmes quatre décisions et actions. |
| `chaine_sirene_points_test.svg` | `Images/chaine_sirene_points_test_lecture_b11.svg` | Repérer précisément où mesurer et éviter de comparer un signal de commande à une tension de 12 V. |
| `plan_cote_support_girouette.svg` | `Images/plan_cote_support_girouette_lecture_b11.svg` | Distinguer diamètre, épaisseur et entraxe sans modifier les dimensions du TP. |
| `procedes_fabrication_piece.svg` | `Images/procedes_fabrication_piece_lecture_b11.svg` | Comparer les mêmes critères même en lecture sur écran étroit, sans choisir à la place de l’élève. |
