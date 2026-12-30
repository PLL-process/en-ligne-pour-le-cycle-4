# Sources des médias — lot Hangzhou 4e_C2.1 · C2.2

**Règle d'or n°1** : chaque image est un document à lire, produite pour le dépôt, sous licence
libre, avec `<title>` et `<desc>` accessibles.

| Fichier | Nature | Auteur | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/du_verbatim_a_l_algorigramme.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | Le trajet imposé par le référentiel — langage naturel, schéma, graphique, algorithme — chacun avec ce qu'il apporte **et ce qu'il ne sait pas dire** |
| `Images/six_familles_d_exigences.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | Les six familles d'exigences **dans les mots du programme**, la question que chacune pose, et ce qu'elle donne sur la borne |
| `Images/notice_climatiseur_extrait.svg` | SVG original, écrit par `_generation/figures_qcm_fonctionnement_objet.py` (18/11/2026) | Fable, pour ce dépôt | CC0 1.0 | Image-objet du QCM complémentaire : un extrait de notice inventé (touches et pictogrammes, procédure en trois étapes, deux avertissements) que l'élève **lit** pour répondre (questions 3, 4, 5 et 27). Aucune marque, aucun modèle réel. |
| `Images/algorigramme_minuterie_climatiseur.svg` | SVG original, écrit par `_generation/figures_qcm_fonctionnement_objet.py` (18/11/2026) | Fable, pour ce dépôt | CC0 1.0 | Image-objet du QCM complémentaire : la minuterie du climatiseur en algorigramme (test, boucle, sortie OUI), lue aux questions 13 et 14. |
| `Images/corrige_temps_par_etape.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | **Corrigé** du graphique de l'activité 2 : moyenne et pire cas par étape, les 9 reprises sur 30 rendues visibles, et les deux lectures nommées |
| `Images/corrige_algorigramme_deverrouiller.svg` | SVG original, écrit par `_generation/corrige_algorigramme_deverrouiller.py` (24/12/2026) | Claude, pour ce dépôt | CC0 1.0 | **Corrigé** dessiné de l'activité 3 : la reprise et la sortie d'échec se voient ; l'élève compare ses formes et ses flèches |
| `../../../../_ressources-communes/Images/Ressources transversales/quatre-formes-algorigramme.svg` | SVG original écrit à la main (24/12/2026) | Claude, pour ce dépôt | CC0 1.0 | Les quatre formes d'un algorigramme, avec des exemples pris ailleurs que dans la séquence : elles rappellent la norme sans donner la réponse |

## Pourquoi trois figures, et pas deux

Les deux premières sont des **documents à lire**, placés dans le fil de la page. La troisième est un
**corrigé** : elle n'apparaît que dans la correction repliée de l'activité 2, jamais avant.

C'est l'application de la **règle d'or n°43** : toute production demandée a son corrigé, et ce
corrigé arrive **après**. Le graphique est ce que l'élève doit produire — le montrer d'abord
donnerait la réponse ; ne jamais le montrer laisserait sans recours l'élève qui travaille seul. Le
repli du `<details>` est ce qui rend les deux exigences compatibles.

Un graphique se corrige par un **graphique**, pas par une phrase qui le décrit : un élève ne peut
pas comparer son tracé à un paragraphe. Le nom du fichier porte le mot `corrige` pour qu'on ne
puisse pas le glisser par erreur dans le fil de la page.

## Les données

Toutes **simulées**, construites pour l'exercice. Elles ne décrivent aucun service réellement
exploité.

`verbatims_usagers_hangzhou_simules.csv` — 12 usagers, en langage naturel, avec profil, étape
concernée et ressenti dominant. Deux particularités assumées, toutes deux pédagogiques :

- **V03 et V09 se contredisent** sur la liste des vélos : Wang la trouve décourageante, Ma la trouve
  pratique. Ce n'est pas une incohérence à corriger, c'est le résultat que l'activité 1 doit faire
  écrire — un même objet ne produit pas la même expérience selon qui l'utilise.
- **Les douze profils sont variés à dessein** : habitué, première fois, personne âgée, parent avec
  enfant, livreur, touriste. Une enquête qui n'interroge que des habitués ne trouve jamais de
  problème.

`donnees_parcours_borne_hangzhou_simulees.csv` — 30 retraits × 5 étapes, durées en secondes, plus
une colonne `reprise_necessaire`. Les valeurs sont construites pour qu'un **résultat
contre-intuitif** apparaisse tout seul :

- l'étape la plus longue en **moyenne** est « choisir » (40 s), et **les avis y sont partagés** ;
- l'étape dont parlent **trois verbatims sur douze** est « déverrouiller » (29 s de moyenne
  seulement), mais elle monte à **83 s** pour les **9 retraits sur 30** qui ont demandé une reprise.

Un élève qui n'aurait que le chronomètre corrigerait la mauvaise étape ; un élève qui n'aurait que
les témoignages ignorerait 40 secondes. C'est le croisement qui décide.

## Le QCM complémentaire

`qcm_fonctionnement_objet.html` a été réécrit le 18/11/2026 au gabarit commun (30 questions, C2.1
et C2.2 seulement). Ses deux figures sont dans le tableau ci-dessus. L'ancienne version (25
questions, sans image, qui débordait sur les codes C9 de l'ancien programme) est archivée dans
`_archive-anciennes-versions/C2-decrire-les-interactions-entre-un-objet-ou/4e_C2.1/`.

## Polices

**Aucune police distante** (règle d'or n°40). Séquence, QCM et synthèses utilisent une pile système.
La page entière fonctionne sans connexion, et aucune donnée n'est envoyée.

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_borne_velos_hangzhou.png` | Une borne de vélos en libre-service sur un trottoir après la pluie, une rangée de vélos accrochés à côté. PNG 1 536 × 1 024, 2.8 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a bike-sharing docking station on a wet city sidewalk after rain: a slim kiosk post with a small tilted screen and a card reader in the foreground, a row of identical shared bicycles locked into docks beside it, no people, no readable text, no logos, no brand colours » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

## Documents du QCM (21/11/2026, règle d'or n°345)

Des documents à lire pour répondre, dessinés pour le téléphone (350 unités de large, texte de 15 px et plus).
Pour les redessiner : `python3 _outils/document_qcm.py documents_qcm_4e_C2.1.json`.

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_six_familles_questions.svg` | Six fiches, une par famille d'exigences, avec la question que chacune pose. Sécurité : quelqu'un peut-il se blesser ou être mis en danger ? Incidences environnementales : que coûte l'objet en matière et en énergie, sur sa durée de vie ? Formes et fonctions : la forme sert-elle ce que l'objet doit faire ? Ergonomie : le corps et les gestes sont-ils respectés ? Qualité : l'objet fait-il toujours ce qu'il annonce ? Fiabilité : combien de fois sur cent l'objet échoue-t-il ? | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_4e_C2.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, questions 19, 20, 22 et 23 ; séquence, activité 4 |
| `Images/doc_parcours_cinq_etapes.svg` | Cinq fiches, dans l'ordre du parcours. 1. Arriver : s'approcher de la borne et lire l'écran. 2. Identifier : présenter sa carte ou son téléphone. 3. Choisir : parcourir la liste des vélos disponibles. 4. Déverrouiller : attendre le déverrouillage du point d'ancrage. 5. Partir : sortir le vélo de son ancrage. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_4e_C2.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les libellés des étapes sont ceux de `donnees_parcours_borne_hangzhou_simulees.csv`. | CC0 1.0 | QCM, questions 1 et 7 |
| `Images/doc_durees_par_etape.svg` | Les durées des cinq étapes du retrait, sur 30 retraits simulés. Durée moyenne : arriver 8 s, identifier 14 s, choisir 40 s, déverrouiller 29 s, partir 13 s. Durée la plus longue : arriver 14 s, identifier 27 s, choisir 62 s, déverrouiller 83 s, partir 23 s. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_4e_C2.1.json` — Claude (Opus 5.6), pour ce dépôt, 21/12/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question « Lire le graphique » |

## Essais prédits (05/12/2026)

Dessins originaux, écrits en code dans la page (aucun fichier image), par l'écosystème Pascal/Claude (Fable), sur l'audit ChatGPT du 04/12/2026 relu point par point. Licence du dépôt, **CC BY-NC-SA 4.0** (règle d'or n°321) ; moteur commun `_outils/essai_predit/`.

| Bloc | Ce que montre le dessin | Source |
|---|---|---|
| `#ep-hangzhou-bornes` | deux bornes imaginées pour l'essai (écrans en HTML), l'une muette, l'autre qui parle | `_generation/essais_predits/ep-hangzhou-bornes.ep` |
| `Films/hangzhou_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/hangzhou_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/hangzhou_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : une carte s'approche du lecteur d'une borne de vélos ; la carte interne vérifie le numéro et commande le verrou ; un moteur fait remonter le pêne, l'écran l'affiche, et le vélo sort. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/hangzhou/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : ciel « The Sky Is On Fire », pavés « Paving Stones 070 » ; personne MakeHuman (CC0), gestes captés par l'université Carnegie-Mellon (CMU) (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Victoria » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |

## L'objet 3D à tourner, refait en rendu réaliste (24/12/2026)

Demande de Pascal du 24/12/2026 : « les modèles 3D devraient être réalistes et ultra premium […] c'est valable pour les autres animations en 3D ». Le modèle
Blender d'avant et ses deux images (`.png`) ont quitté le site ; ils restent dans l'historique git.

| Fichier | Ce que c'est | Provenance | Licence |
|---|---|---|---|
| `Images/hangzhou_3d_modele.js` (le modèle, 3,4 Mo, chargé au clic seulement) ; `Images/hangzhou_3d_affiche.webp` · `hangzhou_3d_affiche_etroite.webp` (l'image fixe, large et étroite) | Borne de vélos en libre-service, point d'attache et vélo : écran, lecteur de carte ; dedans, la carte, l'alimentation, le relais, et le verrou (moteur, crémaillère, pêne, ressort). L'électronique est agrandie 1,7 fois, la page le dit | Création originale de ce dépôt : pièces dessinées en code (`_outils/objet3d/objets/hangzhou/objet.js`), d'après le film `_outils/film_3d/films/hangzhou/` ; sans marque ni logo ; lumière calculée d'avance (`_outils/objet3d/realiste/`) ; vue three.js 0.187.0 (licence MIT, `_ressources-communes/objet3d/`) ; photographié, CC0 : terre « Sandstone Cracks » (Poly Haven), pour les joints du sol (lien et auteur : `_outils/film_3d/SOURCES_MEDIAS.md`) | CC0, comme les images du dépôt |

## Modernisation de la situation déclenchante — Hangzhou (29/12/2026)

| Fichier | Nature | Auteur et provenance | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/situation_borne_hangzhou_bd.jpg` | Illustration originale de style BD réaliste contemporaine, 1 536 × 1 024, générée par IA (ChatGPT) ; adaptation visuelle d'une référence photographique de Hangzhou, personnages et borne ajoutés, décor recomposé | MNXANL, *201812 Hangzhou Public Bicycle Rack Station near Zhalongkou Station.jpg*, 21/12/2018, 30.287978° N, 120.186692° E ([source](https://commons.wikimedia.org/wiki/File:201812_Hangzhou_Public_Bicycle_Rack_Station_near_Zhalongkou_Station.jpg)) ; adaptation par Sentinelle du Continuum pour Pascal, 29/12/2026 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) pour cette adaptation ; attribution à la référence photographique figurant sous l'image | Déclencher l'enquête sur le délai de location sans montrer quelle étape ralentit le parcours. La scène est fictive, les délais de la séquence sont simulés ; ce visuel ne constitue pas un relevé de l'équipement réel. |

Ancienne illustration Canva conservée, non modifiée, toujours accessible dans le volet comparatif et dans les synthèses. Aucune donnée, capture, question, correction, voix, film, prototype, ressource ou autre exercice n'a été changé.


## Boucle 11 — lecture vectorielle et portabilité (29/12/2026)

Versions dérivées CC0 1.0, Sentinelle du Continuum ; auteurs et documents d’origine conservés ci-dessus. Aucun dessin documentaire ou résultat de mesure ajouté.

| Version | Original préservé | Gain et contrôle |
|---|---|---|
| `Images/du_verbatim_a_l_algorigramme_b11.svg` | `Images/du_verbatim_a_l_algorigramme.svg` | Styles des textes, flèches et couleurs incorporés en attributs explicites. Distinguer ce que montre chaque représentation et ce qu'elle ne dit pas, même hors navigateur. |
| `Images/six_familles_d_exigences_b11.svg` | `Images/six_familles_d_exigences.svg` | En-têtes, familles, corps et traits des lignes inscrits directement dans les objets. Lire la famille, sa question et le cas de Hangzhou sans se tromper de ligne. |


## Boucle 12 — versions lecture et impression (SVG)

Originals et attribution conservés ; versions dérivées des documents pédagogiques du dépôt, mêmes données, titres et descriptions.
- `doc_parcours_cinq_etapes.svg` → `doc_parcours_cinq_etapes_b12.svg` : Distinguer le numéro de l'étape et les mots de l'action sans changer leur ordre. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.
- `doc_durees_par_etape.svg` → `doc_durees_par_etape_b12.svg` : Reconnaître les deux séries de durées avec légende et marqueurs originaux. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.
- `doc_six_familles_questions.svg` → `doc_six_familles_questions_b12.svg` : Séparer les six familles et leurs caractéristiques sans fournir de classement. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.


## Boucle 13 — documents pédagogiques vectoriels

Originaux inchangés, mêmes données et attributions. Les variantes de lecture sont intégrées à la ressource et la source d’origine demeure consultable.

- `corrige_algorigramme_deverrouiller.svg` → `corrige_algorigramme_deverrouiller_lecture_b13.svg` : Édition de lecture claire et imprimable avec textes, traits et symboles explicites hors CSS embarqué. Les positions, données, relations et encodages sémantiques d’origine restent intacts. Le mot « reprise » est remis à l’horizontale, à gauche du trajet de retour.
- `corrige_temps_par_etape.svg` → `corrige_temps_par_etape_lecture_b13.svg` : Édition de lecture claire et imprimable avec textes, traits et symboles explicites hors CSS embarqué. Les positions, données, relations et encodages sémantiques d’origine restent intacts.
