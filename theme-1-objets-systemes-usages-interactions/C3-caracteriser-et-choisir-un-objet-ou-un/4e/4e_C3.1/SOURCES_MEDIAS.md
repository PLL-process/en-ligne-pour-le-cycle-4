# Sources des médias — lot Hangzhou 4e_C3.1 à C3.3

**Règle d'or n°1** : chaque image est un document à lire, produite pour le dépôt, sous licence
libre, avec `<title>` et `<desc>` accessibles.

| Fichier | Nature | Auteur | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/du_besoin_aux_caracteristiques.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | Les trois colonnes : les mots du commanditaire, la caractéristique technique, puis la grandeur, l'unité et le seuil |
| `Images/appareils_de_mesure.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | Le tableau grandeur / unité / appareil / précision, avec les deux règles qui ne se négocient pas |

SVG écrit directement, sans police embarquée ni appel réseau. Chaque figure porte un `<title>`
court et un `<desc>` long qui décrit **le contenu, pas l'apparence** : un élève qui n'accède qu'au
texte alternatif doit pouvoir répondre.

## Les données

`donnees_flottes_velos_hangzhou_simulees.csv` — **entièrement simulées**, produites pour ce lot :
quatre flottes, dix-sept colonnes. Réalistes et cohérentes entre elles, elles ne décrivent **aucun
produit commercialisé**, et la séquence le dit à l'élève dès la situation déclenchante (règle n°27).

**À ne pas confondre** avec `donnees_velos_hangzhou_simulees.csv`, qui existe déjà dans le dépôt
sous `5e_C1.3` : ce fichier-là avait été produit pour un autre usage, et ses colonnes ne conviennent
pas à ce lot — il ne porte ni durée de vie, ni taux de matière recyclée, ni bilan carbone. Deux
fichiers voisins par le nom, deux usages distincts : mieux vaut l'écrire que laisser croire à un
doublon.

## Polices

**Aucune police distante** (règle d'or n°40). Séquence, QCM et synthèses utilisent une pile
système. Le lot fonctionne à l'identique derrière un filtrage de collège.

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_velo_libre_service.png` | Un vélo en libre-service, cadre robuste, panier à l'avant, garé à sa borne au bord d'un lac. PNG 1 536 × 1 024, 2.5 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a sturdy steel bike-share bicycle with a front basket and a heavy frame lock, parked at its docking station on a lakeside promenade, soft daylight, no people, no text, no logos, no brand markings, the whole bicycle visible in profile » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

## Documents du QCM (21/11/2026, règle d'or n°345)

Des documents à lire pour répondre, dessinés pour le téléphone (350 unités de large, texte de 15 px et plus).
Pour les redessiner : `python3 _outils/document_qcm.py documents_qcm_4e_C3.1.json`.

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_fiche_flotte_aluminium.svg` | Une fiche : vélo en aluminium léger. Masse 13,1 kg. Durée de vie estimée 8 ans. Prix d'achat 520 euros. Confort 5 sur 5. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_4e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 2 |
| `Images/doc_co2_flotte_acier_recycle.svg` | Une fiche : vélo en acier recyclé. CO₂ à la fabrication : 58 kg. CO₂ d'entretien : 6 kg par an. Durée de vie estimée : 10 ans. Distance parcourue : 2 100 km par an. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_4e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 13 |
| `Images/doc_co2_fabrication_et_par_km.svg` | Deux séries de barres pour quatre flottes. CO₂ à la fabrication, par vélo : acier recyclé 58 kg, acier robuste 96 kg, aluminium léger 134 kg, composite 210 kg. CO₂ par kilomètre parcouru, sur toute la vie : acier recyclé 5,6 g, acier robuste 6,3 g, aluminium léger 8,3 g, composite 13,1 g. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_4e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 14 |
| `Images/doc_fiche_flotte_composite.svg` | Une fiche : vélo en composite carbone. Masse 9,8 kg. Confort 5 sur 5. Pannes par mois : 21 pour 100 vélos. Après un choc : non réparable. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_4e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 16 |
| `Images/doc_phrases_du_maire.svg` | Le maire dit ce qu'il veut pour les vélos, en quatre phrases : « Qu'ils durent. » « Qu'ils ne coûtent pas un bras. » « Qu'on puisse les réparer. » « Qu'on ne les retrouve pas au fond du canal. » | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_4e_C3.1.json` — Claude (Opus 5.6), pour ce dépôt, 21/12/2026. Les phrases sont celles de la situation de départ. | CC0 1.0 | QCM, question 1 |

## Modernisation de la situation déclenchante — Hangzhou, 29/12/2026

| Fichier | Nature | Auteur et provenance | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/situation_flotte_hangzhou_bd.jpg` | Illustration BD réaliste contemporaine générée par IA (ChatGPT), 1 536 × 1 024, adaptation/composition fictive d'après deux références visuelles historiques | Payton Chung, 21/01/2011 : [station de vélos au lac de l'Ouest](https://commons.wikimedia.org/wiki/File:Hangzhou_bike_sharing_station.jpg) ; Hermann Luyken, 21/11/2014 : [promenade du lac de l'Ouest, Sangongyuan](https://commons.wikimedia.org/wiki/File:2014.11.21.083914_Kiosk_Sangongyuan_Park_Xihu_Hangzhou.jpg) ; adaptation par Sentinelle du Continuum pour Pascal, 29/12/2026 | Références [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) et [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), attribution sous l'image ; adaptation diffusée en CC BY 2.0 | Mise en situation humaine de la démarche de choix de flotte, sans montrer les quatre propositions ni donner des critères/résultats. Les agents, la scène et l'objet sont illustratifs, non documentaires. Les données simulées ne décrivent pas la flotte réelle. |

L'ancienne illustration Canva reste intacte, accessible par le volet comparatif et dans les synthèses. Aucune modification du scénario, des données, des exercices, des scripts ni des médias protégés.


## Boucle 11 — lecture vectorielle et portabilité (29/12/2026)

Versions dérivées CC0 1.0, Sentinelle du Continuum ; auteurs et documents d’origine conservés ci-dessus. Aucun dessin documentaire ou résultat de mesure ajouté.

| Version | Original préservé | Gain et contrôle |
|---|---|---|
| `Images/appareils_de_mesure_b11.svg` | `Images/appareils_de_mesure.svg` | Attributs explicites pour les valeurs et règles, conservant chaque association d’origine. Choisir un appareil d’après la grandeur et lire l’unité sans confusion de ligne. |
| `Images/du_besoin_aux_caracteristiques_b11.svg` | `Images/du_besoin_aux_caracteristiques.svg` | Trois colonnes et flèches avec texte explicite et contraste vérifié, sans chiffres ajoutés. Suivre le chemin parole → grandeur / unité / seuil à renseigner, sans seuil fourni. |


## Boucle 12 — versions lecture et impression (SVG)

Originals et attribution conservés ; versions dérivées des documents pédagogiques du dépôt, mêmes données, titres et descriptions.
- `doc_co2_fabrication_et_par_km.svg` → `doc_co2_fabrication_et_par_km_b12.svg` : Distinguer les deux unités de CO₂ sans mélanger fabrication et usage. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.
- `doc_phrases_du_maire.svg` → `doc_phrases_du_maire_b12.svg` : Identifier les verbatims du maire comme données à traduire, pas comme seuils déjà fixés. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.


## Boucle 13 — documents pédagogiques vectoriels

Originaux inchangés, mêmes données et attributions. Les variantes de lecture sont intégrées à la ressource et la source d’origine demeure consultable.

- `doc_co2_flotte_acier_recycle.svg` → `doc_co2_flotte_acier_recycle_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
- `doc_fiche_flotte_aluminium.svg` → `doc_fiche_flotte_aluminium_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
- `doc_fiche_flotte_composite.svg` → `doc_fiche_flotte_composite_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
