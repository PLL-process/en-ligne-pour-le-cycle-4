# Sources des médias — Lot 5e_C5.1 → C5.3 « Dépanner le lampadaire »

Tous les médias sont des **créations originales** pour le projet (règle images v2 :
chaque image est un document à LIRE — aucune image décorative). Aucune image de manuel,
de Google Images ou de site tiers ; aucun hotlinking.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/lampadaire_six_zones.svg` | SVG original (Fable) | image-objet : 6 zones à inspecter, anomalies à repérer (act. 1, QCM q1) | CC0 | ~6 Ko |
| `Images/protocole_six_etapes.svg` | SVG original (Fable) | image-objet : protocole ordonné à lire et appliquer (act. 2, QCM q11) | CC0 | ~6 Ko |
| `Images/atelier_procedes.svg` | SVG original (Fable) | image-objet : 4 postes/procédés à associer (act. 3, QCM q21) | CC0 | ~6 Ko |

Alt/desc intégrés à chaque SVG et aux balises d'appel ; lisibilité en niveaux de gris
vérifiée (étiquettes textuelles systématiques) ; valeurs électriques cohérentes
(12 V TBT — le secteur n'apparaît que comme interdit).

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_lampadaire_solaire.png` | Un lampadaire solaire de parking au crépuscule : panneau solaire en haut du mât, tête à LED allumée, boîtier gris. PNG 1 536 × 1 024, 2.3 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a solar-powered LED street lamp in a small school car park in Martinique at dusk, seen from a few meters away so the lamp head and its solar panel are large and clearly visible in the frame: a small solar panel mounted on top of the pole, an LED lamp head glowing softly, a small light sensor and a small motion detector on the lamp head, a grey technical box on the pole, tropical vegetation behind, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |


## Document du QCM, dessiné pour le téléphone (28/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_carnet_inspection.svg` | Ce que l'inspecteur a vu, zone par zone, sur le lampadaire n°3 — sans aucun classement. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_5e_C5.1.json`, lui-même LU dans la séquence (`const ZONES`, activité 1) par `documents_qcm.py`. | CC0, comme les images du dépôt | QCM, q3, q5, q6, q10 |

## Un lampadaire du parking quand tout marche, pris dans `5e_C4.1` (04/12/2026, Blender)

Décision de Pascal du 04/12/2026 (« 1 et 2 OUI » : le film du lampadaire dans les séquences de 5e qui en font leur
objet). Activité 1, avant le dessin des six zones : « Un lampadaire du parking quand tout marche », à comparer avec le lampadaire n°3 : le film de `5e_C4.1`, **sans copie** dans ce dossier, dans sa version **sans numéros** — l'inspection a ses six zones numérotées 1 à 6, et les treize numéros de la figure « pièce par pièce » y brouilleraient la lecture (n°348).

| Fichier | Ce qu'il montre | Provenance | Droits |
|---|---|---|---|
| `../../../C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/Films/lampadaire_sans_fonctionnement.webm` · `.mp4` · `.fr.vtt` | Le film réaliste « Comment ça marche ? » du lampadaire, avec la voix de Victoria : le soleil sur le panneau, l'énergie qui descend dans le mât jusqu'à la batterie, la nuit, puis un passant. Les noms des pièces à la fin, sans numéros. | Création originale de ce dépôt, `_outils/film_3d/films/lampadaire_sans/` ; la ligne complète (emprunts CC0, voix) est dans `5e_C4.1/SOURCES_MEDIAS.md` | Images et bruits : CC0 ; voix : fabriquée avec le compte vidIQ de Pascal |
| `../../../C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/Images/lampadaire_sans_fonctionnement.jpg` · `lampadaire_sans_fonctionnement_bande.jpg` | La dernière image du film (son affiche, et ce qui reste sous « mouvement réduit ») ; la bande de ses six moments. | Même film | CC0 |

À l'impression, le bloc est caché (la séquence garde ses 3 pages). Captures de comparaison de la PR, à 390 px :
`_generation/captures_film_lampadaire/avant-390.png` (l'activité telle que `main` l'affichait) et `apres-390.png` (la
même zone, avec le film). Captures du navigateur de ce lot (Chromium), 04/12/2026, 256 couleurs, CC0. Aucune page élève
ne les affiche.

## Essais prédits (05/12/2026)

Dessins originaux, écrits en code dans la page (SVG en ligne, aucun fichier image), par l'écosystème Pascal/Claude (Fable), sur l'audit ChatGPT du 04/12/2026 relu point par point. Licence du dépôt, **CC BY-NC-SA 4.0** (règle d'or n°321). Aucune image, aucun son, aucune bibliothèque venus d'ailleurs ; moteur commun `_outils/essai_predit/`.

| Bloc | Ce que montre le dessin | Source |
|---|---|---|
| `#ep-lampadaire-trou` | deux pièces percées vues en coupe (séance 3) : la perceuse à colonne et ses copeaux, l'imprimante 3D et ses couches | `_generation/essais_predits/ep-lampadaire-trou.ep` |

## Modernisation de la situation — 29 décembre 2026

- `Images/situation_depannage_lampadaire_bd.webp` : illustration originale de style BD contemporaine réaliste générée par IA pour le dépôt ; scène fictive explicitement indiquée, licence CC BY-SA 4.0.
- Collège de Sainte-Luce, page académique https://site.ac-martinique.fr/clg-sainteluce/?page_id=57 (photo du 2 juillet 2015 : https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), consultée comme référence d’architecture, pas de photographie intégrée. Continuité du matériel avec la représentation pédagogique 5e C4.1–C4.8.
- L’ancien visuel `Images/synthese_lampadaire_solaire.png` reste intact et accessible dans un accordéon de comparaison.


### Boucle 11 — Documents techniques en lecture étroite (29/12/2026)

Les versions `_lecture_b11.svg` sont des redessins vectoriels originaux CC0 par Sentinelle du Continuum à partir des documents CC0 du dépôt. Les descriptions accessibles, données et statuts « muet/corrigé » sont conservés ; l’illustration n’est pas une preuve expérimentale. La page conserve les mêmes questions et les anciens SVG restent disponibles.

| Original | Lecture modernisée | Raison |
|---|---|---|
| `atelier_procedes.svg` | `Images/atelier_procedes_lecture_b11.svg` | Identifier le procédé par l’action sur la matière, et non par le seul aspect de la pièce finie. |
| `protocole_six_etapes.svg` | `Images/protocole_six_etapes_lecture_b11.svg` | Suivre chaque étape du protocole en ordre, notamment la coupure avant toute intervention et le retest. |
