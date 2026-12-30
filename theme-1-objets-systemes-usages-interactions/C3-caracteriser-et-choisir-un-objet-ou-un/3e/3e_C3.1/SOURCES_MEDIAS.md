# Sources des médias — lot Shenzhen 3e_C3.1 à C3.4

**Règle d'or n°1** : chaque image est un document à lire, produite pour le dépôt, sous licence
libre, avec `<title>` et `<desc>` accessibles.

| Fichier | Nature | Auteur | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/familles_de_solutions.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | Les trois familles — passives, actives, organisationnelles — présentées comme également légitimes, avec la règle de la liste |

Une seule figure, et c'est volontaire : cette séquence demande aux élèves de **produire** la liste,
pas de la lire. Une planche de solutions illustrées aurait donné les réponses de l'activité 1 :
celle-ci n'apparaît que dans la correction, depuis le 21/12/2026.

## Les données

`donnees_local_technique_shenzhen_simulees.csv` — **entièrement simulées**, produites pour ce lot :
six solutions, quinze colonnes. Réalistes et cohérentes, elles ne décrivent aucun matériel
commercialisé.

Deux particularités assumées du tableau, toutes deux pédagogiques :

- **S6 porte des valeurs négatives** (coût annuel −450 €, consommation −900 kWh). Ce n'est pas une
  erreur : réduire le nombre de machines fait baisser la facture et la chaleur produite. C'est la
  seule ligne qui agit sur la cause, et le tableau doit le montrer plutôt que le dire.
- **S5 et S6 n'ont ni durée de vie ni indice de réparabilité.** Ces cases portent « non applicable »
  parce que la question n'a pas d'objet — elles n'installent aucun matériel. Savoir distinguer une case sans
  objet d'une donnée manquante fait partie de ce que la séance 2 travaille.

Le tableau **n'est pas distribué en séance 1** : il arriverait avant que les élèves aient établi
leur propre liste, et viderait la compétence 3e_C3.1 de son sens.

## Polices

**Aucune police distante** (règle d'or n°40). Séquence, QCM et synthèses utilisent une pile système.

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_local_serveurs.png` | Un petit local sans fenêtre : deux armoires de serveurs, des câbles, un thermomètre et une bouche d'aération au mur. PNG 1 536 × 1 024, 2.2 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a small windowless server room in a school: two black server racks with small status lights and tidy cables, a wall thermometer, a small wall air vent, warm light, eye-level view, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

## Documents du QCM (21/11/2026, règle d'or n°345)

Des documents à lire pour répondre, dessinés pour le téléphone (350 unités de large, texte de 15 px et plus).
Pour les redessiner : `python3 _outils/document_qcm.py documents_qcm_3e_C3.1.json`.

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_deux_listes.svg` | Deux listes pour refroidir le même local. Équipe A, quatre idées : un climatiseur de marque Alizé, un climatiseur de marque Banquise, un climatiseur de marque Congère, un climatiseur de marque Drava. Équipe B, trois idées : un extracteur d'air, un volet sur le mur ouest, moins de machines dans le local. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C3.1.json` — Claude, pour ce dépôt, 21/12/2026. Il remplace la planche des trois familles, qui soufflait la réponse. Marques inventées. | CC0 1.0 | QCM, question 2 |
| `Images/doc_cout_deux_solutions.svg` | Deux fiches. Climatiseur : installation 2 400 euros, fonctionnement 340 euros par an, durée de vie 10 ans. Refroidissement par eau : installation 3 100 euros, fonctionnement 210 euros par an, durée de vie 15 ans. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 11 |
| `Images/doc_cases_vides.svg` | Deux fiches. Climatiseur : installation 2 400 euros, baisse de température 9 degrés, durée de vie 10 ans, réparabilité 5 sur 10. Réduire le nombre de machines : installation 0 euro, baisse de température 5 degrés, durée de vie : case vide, réparabilité : case vide. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 12 |
| `Images/doc_trois_solutions_actives.svg` | Trois fiches. Extracteur d'air : baisse de température 4 degrés, consommation 310 kilowattheures par an, durée de vie 12 ans, réparabilité 8 sur 10. Climatiseur : baisse 9 degrés, consommation 1 850 kilowattheures par an, durée de vie 10 ans, réparabilité 5 sur 10. Refroidissement par eau : baisse 7 degrés, consommation 540 kilowattheures par an, durée de vie 15 ans, réparabilité 6 sur 10. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 15 |
| `Images/doc_releves_journee_juin.svg` | Cinq barres, une par relevé. À 8 heures : 29 degrés. À 11 heures : 33 degrés. À 14 heures : 38 degrés. À 17 heures : 41 degrés. À 20 heures : 35 degrés. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 20 |
| `Images/doc_trois_baisses.svg` | Quatre fiches. À combler : il faut gagner 9 degrés au moment le plus chaud. Ventilation naturelle, seule : baisse de 2,5 degrés. Extracteur d'air, seul : baisse de 4 degrés. Réduire le nombre de machines, seule : baisse de 5 degrés. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C3.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 27 |


## 29/12/2026 — Modernisation documentaire, thème 1 : Shenzhen (Chine)

- `Images/situation_local_serveurs_shenzhen_bd.jpg` (1536 × 1024, JPEG, 490,659 octets ; SHA256 `99b764a02c961de966e114a1aa8e305d0693bcf668f75db727e4353424646db7`) : illustration originale de type BD réaliste (OpenAI), collège et salle technique fictifs à Shenzhen. Observation depuis le couloir, deux armoires de serveurs fermées, thermomètre 41 °C : valeur de la situation simulée fournie, présentée en gros plan. Aucun remède, aucune intervention électrique, aucun accès des élèves aux équipements sensibles.
- Référence architecturale de contexte extérieur (illustration fictive, pas un relevé de l'établissement) : **Ayasenene**, [LongchengHighSchoolCampus.jpg](https://commons.wikimedia.org/wiki/File:LongchengHighSchoolCampus.jpg), 08/07/2021, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Photographie originale téléchargée et inspectée (5456 × 3632). Seules les caractéristiques régionales sont évoquées ; l'établissement réel n'est pas associé à une panne.
- Référence technique indépendante, non localisée à Shenzhen : **Jemimus**, [HP server racks behind glass – IMG 3670.jpg](https://commons.wikimedia.org/wiki/File:HP_server_racks_behind_glass_-_IMG_3670.jpg), 05/07/2008, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). Photographie originale (3072 × 2304) téléchargée et inspectée ; elle documente le type de protection des armoires, pas les installations du collège chinois.
- Ancienne illustration Canva conservée sans modification et accessible via le volet « Comparer avec l’ancienne illustration (facultatif) ». La synthèse reprend désormais la BD de la séquence. Aucun exercice, corrigé, réponse, barème, données, QCM, voix, animation ni film modifié.


## Boucle 11 — lecture vectorielle et portabilité (29/12/2026)

Versions dérivées CC0 1.0, Sentinelle du Continuum ; auteurs et documents d’origine conservés ci-dessus. Aucun dessin documentaire ou résultat de mesure ajouté.

| Version | Original préservé | Gain et contrôle |
|---|---|---|
| `Images/familles_de_solutions_b11.svg` | `Images/familles_de_solutions.svg` | Restaurer les trois ensembles et leur égalité de présentation, y compris les exemples. La formulation sur les solutions passives distingue l’énergie dédiée à l’usage (pas un bilan de fabrication nul). Explorer trois familles sans sélectionner une solution à la place de l’élève. |


## Boucle 12 — versions lecture et impression (SVG)

Originals et attribution conservés ; versions dérivées des documents pédagogiques du dépôt, mêmes données, titres et descriptions.
- `doc_cases_vides.svg` → `doc_cases_vides_b12.svg` : Garder les cases manquantes distinctes des zéros ; toutes les valeurs originales sont conservées. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.
- `doc_releves_journee_juin.svg` → `doc_releves_journee_juin_b12.svg` : Lire le relevé par ligne et comparer les mêmes points et heures. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.
- `doc_cout_deux_solutions.svg` → `doc_cout_deux_solutions_b12.svg` : Comparer les deux coûts dans la même unité sans sélectionner la solution. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.


## Boucle 13 — documents pédagogiques vectoriels

Originaux inchangés, mêmes données et attributions. Les variantes de lecture sont intégrées à la ressource et la source d’origine demeure consultable.

- `doc_deux_listes.svg` → `doc_deux_listes_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
- `doc_trois_baisses.svg` → `doc_trois_baisses_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
- `doc_trois_solutions_actives.svg` → `doc_trois_solutions_actives_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
