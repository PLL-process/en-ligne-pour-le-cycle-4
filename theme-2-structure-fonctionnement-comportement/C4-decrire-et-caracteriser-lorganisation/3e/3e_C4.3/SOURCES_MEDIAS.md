# Sources des médias — Lot 3e_C4.3 → C4.6 « Station d'alerte cyclonique »

Tous les médias de ce lot sont des **créations originales** réalisées pour le projet
(SVG dessinés à la main, données générées par script). Aucune image extraite d'un manuel,
de Google Images ou d'un site tiers. Aucun hotlinking.

| Fichier | Type | Source / auteur | Licence | Alt/legende | Poids |
|---|---|---|---|---|---|
| `Images/station_alerte_annotee.svg` | SVG original | Création Fable (agent Thème 2) pour ce projet | CC0 (domaine public) | Schéma annoté de la station : capteurs, boîtier, antenne, sirène | ~6 Ko |
| `Images/chaine_information_station.svg` | SVG original, redessiné | Création Fable, correction Sentinelle du Continuum et Pascal (30/12/2026) | CC0 | Liaisons orthogonales ; signal analogique en sortie capteurs ; CAN et données numériques dans Traiter ; message en sortie Communiquer | SVG |
| `Images/chaine_information_station_details_b13.svg` | SVG original, version verticale complète | Même contenu, redessiné pour lecture rapprochée | CC0 | Sans découpe ; lecture de haut en bas, mêmes données et fonctions | SVG |
| `Images/signal_analogique_vers_donnee.svg` | SVG original | Création Fable pour ce projet | CC0 | Conversion analogique→numérique (CAN 10 bits) avec formule | ~6 Ko |
| `Images/types_et_codage_donnees.svg` | SVG original | Création Fable pour ce projet | CC0 | Types de données de la station + codage binaire de la vigilance | ~7 Ko |
| `Images/types_et_codage_donnees_muet.svg` | SVG original | Création Fable pour ce projet | CC0 | Types de données de la station + codage binaire de la vigilance | version **muette** de `types_et_codage_donnees.svg` (types et descripteurs en « ? »), affichée avec les questions de l'activité 4 — règle d'or n°331, 15/11/2026 ; la version complète est dans la correction |
| `Images/transmission_stockage_fichiers.svg` | SVG original | Création Fable pour ce projet | CC0 | Parcours de la donnée : mise en forme, transmission, stockage, formats | ~7 Ko |
| `Images/transmission_stockage_fichiers_muet.svg` | SVG original | Création Fable pour ce projet | CC0 | Parcours de la donnée : mise en forme, transmission, stockage, formats | version **muette** de `transmission_stockage_fichiers.svg` (extensions en « ? »), affichée avec les questions de l'activité 5 — règle d'or n°331, 15/11/2026 ; la version complète est dans la correction |
| `donnees/mesures_station_48h_simulees.csv/.ods/.xlsx` | Jeu de données | **Données SIMULÉES** générées par script (graine fixe), ordres de grandeur réalistes d'un épisode cyclonique aux Antilles | CC0 | En-tête du fichier signale explicitement la simulation | 3-20 Ko |
| `donnees/mesures_station_48h_corrige.ods` | Classeur corrigé | Fabriqué par LibreOffice Calc piloté sans écran (`_generation/corrige_tableur.py`, outil `_outils/tableur_corrige.py`) à partir des mêmes données simulées | CC0 | Le fichier que l'élève aurait produit : 48 h colorées selon la vigilance, formules de l'enquête, feuille « Graphique » — règles d'or n°332 et n°336, 16/11/2026 | ~53 Ko |
| `Images/capture_corrige_enquete_donnees.png` | Capture d'écran | Export PDF de LibreOffice Calc (feuille « Corrigé »), rasterisé par `pdftoppm` et rogné — `_generation/corrige_tableur.py` | CC0 | Les réponses de l'enquête, leurs formules, et les lignes qui les portent ; affichée dans la correction de l'activité 6 | ~128 Ko |
| `Images/capture_corrige_graphique_vent_pression.png` | Capture d'écran | Graphique de LibreOffice Calc exporté en image par Calc lui-même (`GraphicExportFilter`) — `_generation/corrige_tableur.py` | CC0 | Vent (axe de gauche) et pression (axe secondaire) sur 48 h : la « pince » ; affichée dans le corrigé du Bonus | ~107 Ko |

Notes de conformité :
- lisibilité vérifiée en niveaux de gris (l'information ne repose jamais sur la seule couleur :
  étiquettes textuelles systématiques) ;
- textes alternatifs fournis dans les pages via `aria-label` + `<title>/<desc>` internes aux SVG ;
- aucune donnée Météo-France réelle n'est redistribuée (contrainte de licence) : les valeurs
  sont générées et signalées comme telles aux élèves dans la séquence et dans les fichiers.

Synthèse élève (29/10/2026, format deux pages A4) : `Images/station_alerte_annotee.svg` est repris tel quel dans la
carte « Ce que je dois retenir », comme image de l'objet ; la séquence l'a déjà montré à l'activité 1. La synthèse
élève de `3e_C4.1` (l'énergie de la même station) le montre aussi dans sa carte. `Images/chaine_information_station.svg`
n'est plus affiché par la synthèse élève : la chaîne d'information y est montrée en cases HTML.

## La station pièce par pièce (16/11/2026, skill anatomy)

Une figure à manipuler, posée dans l'activité 1 (séance 1) sous le schéma annoté, dans un dépliant fermé. Elle montre
chaque pièce à sa place sur la vraie station et ce que cache le coffret, qu'aucune autre image du site ne montre.
Elle dit où est chaque pièce, jamais à quoi elle sert dans la chaîne d'information (c'est l'activité), ni en quoi
elle est faite ni ses valeurs (`3e_C4.1` les fait choisir et calculer).

| Fichier | Ce qu'il montre | Provenance | Droits |
|---|---|---|---|
| `station_en_pieces.html` | La station d'alerte du collège en vue isométrique, 18 pièces numérotées et nommées ; un bouton ouvre le coffret (la porte s'écarte, ses 7 pièces sortent en colonne : module radio, baromètre, microcontrôleur, convertisseur 12 V → 5 V, fusible, régulateur de charge, batterie 12 V). | **Dessin original**, construit par programme (`_generation/station_en_pieces/build.mjs`), avec le kit Anatomy ; les pièces et leurs noms viennent des séquences de la station (`3e_C4.1`, `3e_C4.3`, `3e_C5.1`, `3e_C6.1`) | Dessin : CC BY-NC-SA 4.0, Pascal Gouacide. Le code du kit, inclus dans la page : **licence MIT, © 2026 Ryan** (texte de la licence en tête du script de la page) |
| `station_fiche_A4.pdf` | La même figure en dessin expliqué A4 : ouverte, fermée en médaillon, la liste des pièces, quatre caractéristiques, trois vues (tout en haut, sur le bras, dans le coffret). | Imprimée depuis la figure claire (`_generation/station_en_pieces/imprimer_fiche.mjs` : `scripts/print.mjs` du kit, mots passés en français, PDF par Chromium) | Comme la figure |

- **Kit** : github.com/wheresryan22/anatomy, **commit audité `1482e84`** (skill `anatomy` de Pascal, 16/11/2026). Il n'est pas
  versé dans le dépôt : la construction le lit dans `ANATOMY_DIR` (par défaut `~/.cache/anatomy-1482e84`). Aucune
  publication dans la galerie du kit.
- **Pas à l'échelle** : le coffret est un peu grossi pour qu'on voie dedans ; aucune cote n'est écrite.

## La station en 3D, quand le vent se lève (28/11/2026, Blender)

Demande de Pascal du 28/11/2026 (« Prochain objet en 3D ? Tu as carte blanche ») : la station d'alerte, l'objet-fil de la
3e (20 des 24 séquences de 3e en parlent). **Création originale**, engendrée par script : `_generation/film_station/generer.py` construit la
station de zéro dans **Blender 5.1.1** (moteur **Cycles**, sur la carte graphique du poste de Pascal, dans un Blender
lancé en arrière-plan), avec l'outillage commun `_ressources-communes/blender-atelier/` ; `habiller.py` pose la loupe et
les pastilles (`composer.py`, Pillow, ffmpeg) ; `assembler.sh` (ffmpeg) tire les fichiers légers. Aucun fichier `.blend`,
aucun modèle, aucune texture ni image venus d'ailleurs ; aucun son. Auteur : écosystème Pascal/Claude (Fable), licence du
dépôt **CC BY-NC-SA 4.0** (règle d'or n°321). Blender (GPL) n'est pas dans le dépôt : ses images ne portent pas sa licence.

La station suit la figure « pièce par pièce » (même place pour chaque pièce, mêmes numéros, mêmes mots, n°348) et les
couleurs du schéma annoté (n°120) : capteurs `#61dafb`, panneau `#ffb454`, antenne `#ffd66b`, sirène et gyrophare
`#ff7b88`, batterie `#81fba1`, cartes du microcontrôleur et du baromètre en violet. C'est un **modèle simplifié, pas une
photo** : le vent, la pluie, le son et les ondes radio sont dessinés, le temps est accéléré ; la page l'écrit.

| Fichier | Ce que c'est |
|---|---|
| `Films/station_alerte_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/station_alerte_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/station_alerte_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : sur le toit du collège, au crépuscule, le vent forcit et la pluie arrive : l'anémomètre accélère, la girouette pivote face au vent, l'auget du pluviomètre bascule, la pression baisse ; dans le coffret, une barre « vent » dépasse le trait du seuil d'alerte ; un contact ferme deux circuits : la sirène, tournée vers les maisons, hurle, et le gyrophare balaie le toit ; des ondes partent de l'antenne vers les maisons, puis toutes les fenêtres s'éteignent d'un coup ; la station continue sur sa batterie, et la petite LED verte de sa porte reste allumée. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/station_alerte/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : ciel « The Sky Is On Fire », sol « Marble 012 », béton « Sandstone Cracks » (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Nicolas » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |
| `Films/station-alerte_2d_narre.mp4` · `.webm` · `.fr.vtt` ; `Images/station-alerte_2d.jpg` (affiche = dernière image, n°176) | Le même film dessiné en 2D, 29 s, 960 × 676, 30 images/s, la même voix et les mêmes sous-titres ; numéros touchables (n°392) | Dessin original de ce dépôt avec Manim Community (licence MIT), script `_generation/film_station_2d/station_manim.py` ; voix : les prises ci-dessus | Image CC0 de ce dépôt ; voix CC BY 4.0 (SIWIS). Prises validées par Pascal le 20/12/2026. |

- **À l'écran** : activité 1, entre le schéma annoté et la figure à manipuler. L'élève lance le film ; il se joue une fois
  et s'arrête sur l'image complète (n°175, n°176). Rien n'est demandé avant « Lancer » (`preload="none"`).
- **À l'impression** : le bloc est caché ; le schéma annoté et la fiche A4 de la figure suffisent (la séquence garde ses
  cinq pages).
- **Aussi dans `3e_C5.1`** (« SOS station », activité 1, depuis le 03/12/2026) : le même film, sans copie, présenté comme
  la station avant le cyclone, quand tout marche.
- **Non vérifié** : la lecture du film sur les postes du collège, sous Safari et sur tablette (seul Chromium a tourné) ;
  sa clarté pour un élève.

**Les captures de comparaison** de la PR, dans `_generation/film_station/captures/` : `avant-390-activite1.png` (l'activité 1
telle que `main` l'affichait, du schéma annoté vers le bas) et `apres-390-activite1.png` (la même zone, avec le bloc du film),
à 390 px. Captures du navigateur de ce lot (Chromium), 03/12/2026, 256 couleurs, CC0. Aucune page élève ne les affiche.

## Image reprise d'un lot voisin pour la situation déclenchante (05/11/2026)

Copie, octet pour octet, de `theme-2-structure-fonctionnement-comportement/C5-identifier-un-dysfonctionnement-dun-objet/3e/3e_C5.1/Images/synthese_station_alerte.png` (même provenance, mêmes droits) : elle montre le même objet, sans donner la réponse de la séquence. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_station_alerte.png` | La station d'alerte cyclonique sur le toit d'un collège : mât, anémomètre, girouette, panneau solaire, sirène, gyrophare, boîtier ; la mer au loin. PNG 1 536 × 1 024, 2.0 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a small autonomous cyclone warning station on a galvanized steel mast on the flat roof of a school in Martinique: cup anemometer and wind vane at the top, a small solar panel on a side arm, a white weatherproof electronics box, a horn siren and a small orange beacon light mounted on the mast, a short radio antenna, the sea in the distance, cloudy sky, no people, no text, no logos, the whole mast visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Documents du QCM, dessinés pour le téléphone (28/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_extrait_mesures_station.svg` | Six lignes des mesures simulées de la station (heure, vent, pression, vigilance), une toutes les huit heures. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_3e_C4.3.json`, lui-même LU par `documents_qcm.py` dans `donnees/mesures_station_48h_simulees.csv` (données simulées, aucune mesure réelle). | CC0, comme les images du dépôt | QCM, q17, q20, q25 |
| `Images/doc_can_barometre.svg` | L'étendue du baromètre et le nombre de bits de son CAN — sans le plus grand N ni la valeur d'un palier. | Même chaîne, lu dans la consigne de l'activité 3 de la séquence. | CC0 | QCM, q11, q13, q14 |
| `Films/station_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/station_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/station_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : le vent fait tourner les coupelles de l'anémomètre, et un aimant passe devant un capteur à chaque tour ; la girouette fait face au vent ; le mât porte les capteurs en haut ; la pluie glisse sur le boîtier. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/station/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : ciel « The Sky Is On Fire », pavés « Paving Stones 070 », plante « Potted Plant 02 », plante « Potted Plant 01 » (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Victoria » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |

## Captures partagées (22/12/2026, règle n°394, tableur)

La méthode « Faire chercher la réponse par une formule » reprend, par lien, deux captures de LibreOffice Calc de 5e_C1.1 (saisie et résultat d'une formule). LibreOffice est un logiciel libre (MPL 2.0). La légende dit que le fichier montré est un autre. Le cadre jaune est posé par la page, pas dans le fichier.

## L'objet 3D à tourner, refait en rendu réaliste (24/12/2026)

Demande de Pascal du 24/12/2026 : « les modèles 3D devraient être réalistes et ultra premium […] c'est valable pour les autres animations en 3D ». Le modèle
Blender d'avant et ses deux images (`.png`) ont quitté le site ; ils restent dans l'historique git.

| Fichier | Ce que c'est | Provenance | Licence |
|---|---|---|---|
| `Images/station_3d_modele.js` (le modèle, 2,6 Mo, chargé au clic seulement) ; `Images/station_3d_affiche.webp` · `station_3d_affiche_etroite.webp` (l'image fixe, large et étroite) | Station d'alerte cyclonique : anémomètre, girouette, mât, boîtier ouvert où tout est branché (carte UNO, baromètre, batterie, fusible, convertisseur). Le mât est raccourci, la page le dit | Création originale de ce dépôt : pièces dessinées en code (`_outils/objet3d/objets/station/objet.js`), d'après le film `_outils/film_3d/films/station/` ; sans marque ni logo ; lumière calculée d'avance (`_outils/objet3d/realiste/`) ; vue three.js 0.187.0 (licence MIT, `_ressources-communes/objet3d/`) | CC0, comme les images du dépôt |

## Illustration de situation : station et capteurs (27 décembre 2026)

`Images/situation_station_capteurs_premium.png` (1536 × 1024) : illustration originale générée par IA pour cette séquence, mandat Pascal du 27/12 à 20 h 40. SHA256 `d2822070446f6e335c49addbecd29dd1451ea8b6995922ebcdd581b4123a0f87`. Continuité avec les scènes fictives 3e C4.1 et C6.1 ; un collecteur de pluie distinct est maintenant visible, le gyrophare apparaît mais reste inactif, les organes restent lisibles. Le baromètre n'est pas présenté en vue extérieure. Le décor s'inspire de la photographie [Sainte-Luce, Martinique](https://commons.wikimedia.org/wiki/File:Sainte-Luce,_Martinique.jpg), Christelle EL JAMALI (30 juin 2019, CC BY-SA 4.0), image de référence effectivement consultée, SHA256 `56948efe92023460e118338fab8f258159e035b54f7d7e8eeffe5846c874a76c`. Référence d'ambiance et relief uniquement, pas de photographie originale incorporée ni de personne reproduite ; rendu fictif, ni vue géographique certifiée, ni plan d'installation ou d'implantation métrologique. Ancienne image Canva `Images/synthese_station_alerte.png` conservée à l'octet (blob `91065992638cd8880a317033fb352a3162fbc344`). Pas de film, voix, modèle 3D, capture ou activité retouché.

### 29/12/2026 — Documents de lecture modernisés, boucle 11

Originaux conservés ; nouveaux SVG en dérivation indépendante, sans modifier le générateur. Auteur de la mise en page : Sentinelle du Continuum ; crédits et licences d’origine conservés.

| Nouveau SVG | Document original et source | Usage / changement | Licence |
|---|---|---|---|
| `Images/doc_can_barometre_lecture_b11.svg` | `Images/doc_can_barometre.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Bornes de pression et caractéristiques numériques réparties dans deux tables distinctes : unité attachée aux valeurs, pas de calcul. | CC0 |
| `Images/doc_extrait_mesures_station_lecture_b11.svg` | `Images/doc_extrait_mesures_station.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Vraies colonnes séparées, unités directement dans les titres, chiffres alignés et statut écrit ; pas de mise en couleur d’une ligne particulière. | CC0 |
