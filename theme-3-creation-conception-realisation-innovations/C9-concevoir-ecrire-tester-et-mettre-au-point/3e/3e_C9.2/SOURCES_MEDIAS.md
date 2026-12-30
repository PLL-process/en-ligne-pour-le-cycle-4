# Sources des médias — Lot 3e_C9.2 + 3e_C8.3 « La station d'alerte cyclonique se programme »

Tous les médias de ce lot sont des **créations originales** réalisées pour le projet
(SVG écrits à la main). Aucune image extraite d'un manuel, de Google Images ou d'un
site tiers. Aucun hotlinking. Les images des paliers 1 à 4 (séances 3 à 5) ont été des
**reconstitutions schématiques** jusqu'au 11/12/2026 ; ce sont depuis des **captures d'écran réelles**
de Vittascience (règle d'or n°308 : un bloc ne se dessine pas, il se capture) — voir la dernière section.

**Les exceptions assumées** sont **quinze captures d'écran réelles** (puis, le 03/10/2026, dix-neuf de plus : voir la dernière section), toutes produites
conformément à la **règle d'or n°94** — une capture d'écran vient du vrai logiciel
exécuté sur un poste, jamais d'une reconstitution présentée comme une capture, jamais
d'une image trouvée en ligne :

* **deux captures d'ArduBlock Éducation 1.7** (bonus facultatif de la séance 4), prises
  sur le poste du laboratoire de technologie le 20/08/2026 ;
* **treize captures de Vittascience** (`Images/vittascience/`), prises le 25/08/2026
  pendant la construction et l'exécution du programme de référence à quatre niveaux :
  sept captures de la **structure du programme** (démarrage, haut et bas de la boucle,
  quatre sous-programmes de mode) et six captures du **simulateur aux six valeurs
  frontières** (62, 63, 117, 118, 177, 178 km/h).

Aucune de ces images n'est retouchée. Elles ne montrent que l'interface du logiciel et
le programme construit pour ce lot ; aucune donnée personnelle, aucun identifiant,
aucun nom de compte n'y figure.

**Deux écarts sont signalés à l'élève dans la page plutôt que corrigés dans l'image**,
parce qu'une capture ne se retouche pas : le programme réel attend **300 ms** là où la
consigne du palier 1 dit 200 ms, et le simulateur de Vittascience **dessine tous les
voyants en vert** quelle que soit la couleur réelle de la DEL. Le second point est
même devenu un argument pédagogique : il justifie que le niveau soit **toujours écrit
en toutes lettres** sur l'écran (règle d'or n°119).

| Fichier | Type | Source / auteur | Licence | Rôle pédagogique (image à LIRE) | Poids |
|---|---|---|---|---|---|
| `Images/montage_station_grove.svg` | SVG original (redessiné le 25/10/2026, voir la note sous le tableau) | Création Fable pour ce projet | CC0 (domaine public) | Image-objet : câblage à lire — potentiomètre A1, bouton D2, écran LCD I2C, buzzer D5, voyants vert D6 · jaune D7 · orange D3 · rouge D4 —, utilisée en act. 3 (fiche 🅰) et au QCM (q. illustrée) | ~12 Ko |
| `Images/chaine_info_energie_station.svg` | SVG original | Création Fable pour ce projet | CC0 | Image-objet : les deux chaînes selon la règle n°6 (info en haut, énergie en bas, ordre qui descend), act. 1 | ~7 Ko |
| `Images/algorigramme_alerte.svg` | SVG original | Création Fable, révision Sentinelle du 21/12/2026 | CC0 | Image-objet : algorigramme (pont DNB) : acquisition distincte de la conversion, couloir de retour sans chevauchement à lire en act. 2 et au QCM (q. illustrée) | ~7 Ko |
| `Images/ihm_acquittement_chronogramme.svg` | SVG original | Création Fable pour ce projet | CC0 | Image-objet : chronogramme de l'acquittement à lire en act. 4 et au QCM (q. illustrée) ; retiré de la synthèse élève le 29/10/2026 (deux pages A4, n°316 : l'acquittement y est en cases) ; le 30/10/2026, la ligne « affichage » est haute dès le début — « VEILLE » et voyant vert fixe, puis le niveau —, comme dans le programme | ~7 Ko |
| `Images/protocole_recette_anatomie.svg` | SVG original | Création Fable pour ce projet | CC0 | Image-objet : anatomie du protocole (frontières, tableau, performance) en act. 6 et au QCM (q. illustrée) ; retiré de la synthèse élève le 29/10/2026 (deux pages A4, n°316 : le protocole y est en cases) | ~7 Ko |
| `Images/ordre_preactionneur_trois_cas.svg` | SVG original | Création Fable pour ce projet | CC0 | Image-objet : où arrive la flèche d'ORDRE — toujours sur DISTRIBUER — en trois cas comparés (voyant 5 V et buzzer Grove : sortie de la carte et transistor intégré · gyrophare 12 V : carte relais séparée · portail : pont en H séparé, moteur ET transmission) ; engendrée par `_outils/regenerer_chaines_energie.py`, avec sa source draw.io — act. 1 | ~25 Ko |
| `Images/vittascience/C_1_demarrage.png` | **Capture d'écran réelle** (règle n°94) | Écran de Vittascience (interface Arduino, mode BLOCS), 25/08/2026 — programme de référence construit pour ce lot | Capture d'interface à usage pédagogique ; le programme photographié est une création originale du lot (CC0) | Image à LIRE : les neuf affectations du bloc « au démarrage », dont l'initialisation de `niveauPrecedent` | ~61 Ko |
| `Images/vittascience/C_2_boucle_haut.png` | **Capture d'écran réelle** | idem | idem | Image à LIRE : lecture + conversion + compteur de pulsation + cascade de décision (seuil le plus haut d'abord) | ~129 Ko |
| `Images/vittascience/C_3_boucle_bas.png` | **Capture d'écran réelle** | idem | idem | Image à LIRE : la cascade d'aiguillage vers les quatre sous-programmes, la trace console, le `attendre 300 ms` | ~98 Ko |
| `Images/vittascience/C_4_mode_vert.png` | **Capture d'écran réelle** | idem | idem | Image à LIRE : un mode qui impose TOUTES les sorties — et un vert volontairement FIXE | ~82 Ko |
| `Images/vittascience/C_5_mode_jaune.png` | **Capture d'écran réelle** | idem | idem | Image à LIRE : le double signal — voyant D7 conditionné par `pulsation`, et écran qui bascule du jaune vif (255,255,0) au jaune sombre (90,90,0) | ~108 Ko |
| `Images/vittascience/C_6_mode_orange.png` | **Capture d'écran réelle** | idem | idem | Image à LIRE : même structure, autre broche, autre texte — le buzzer reste muet | ~108 Ko |
| `Images/vittascience/C_7_mode_rouge.png` | **Capture d'écran réelle** | idem | idem | Image à LIRE : le seul mode qui fait sonner le buzzer | ~107 Ko |
| `Images/vittascience/C_frontiere_062kmh_brut254.png` … `C_frontiere_178kmh_brut729.png` (6 fichiers) | **Captures d'écran réelles du simulateur** | idem, prises l'une après l'autre en déplaçant le potentiomètre | idem | Images à LIRE **par paires** : la preuve exécutée du « ≥ ». 62→veille / 63→tempête ; 117→tempête / 118→ouragan ; 177→ouragan / 178→ouragan majeur, valeur brute affichée à chaque fois. `C_frontiere_178kmh_brut729.png` est aussi l'image de l'objet dans la carte de la synthèse élève (29/10/2026) : la carte en montre le haut, la loupe l'image entière | ~34 à 38 Ko chacune |
| `Images/bonus_ardublock_palier1.png` | **Capture d'écran réelle** (règle d'or n°94) | Écran du logiciel ArduBlock Éducation 1.7 exécuté sur le poste du labo, 20/08/2026 — programme `3e-STATION-palier1.abp` construit pour ce lot | Capture d'interface à usage pédagogique ; le programme photographié est une création originale du lot (CC0) | Image à LIRE : retrouver, dans un AUTRE logiciel de blocs, la boucle, la lecture analogique et la conversion d'échelle — bonus facultatif de la séance 2 | ~222 Ko |
| `Images/bonus_ardublock_palier2.png` | **Capture d'écran réelle** (règle d'or n°94) | Écran du logiciel ArduBlock Éducation 1.7 exécuté sur le poste du labo, 20/08/2026 — programme `3e-STATION-palier2.abp` construit pour ce lot | Capture d'interface à usage pédagogique ; le programme photographié est une création originale du lot (CC0) | Image à LIRE : retrouver la cascade de tests et l'ordre « seuil le plus haut d'abord » sous un autre habillage, à une autre échelle (km/h) — bonus facultatif | ~327 Ko |

Autres fichiers non graphiques du lot :

| Fichier | Nature | Licence |
|---|---|---|
| `station_alerte_cyclonique/station_alerte_cyclonique.ino` | Programme C++ de référence, commenté ligne à ligne en français (création originale du lot) | CC0 |
| `banc-docker/` (Dockerfile, compose.yaml, README_BANC.md) | Banc de compilation enseignant (création originale ; télécharge à la construction arduino-cli, le noyau AVR et la bibliothèque Grove LCD depuis leurs dépôts officiels) | CC0 (les outils téléchargés gardent leurs licences respectives) |
| Traces d'exécution des activités 5 et 7 | **Données SIMULÉES** écrites pour l'exercice, signalées comme telles dans la page | CC0 |

Notes de conformité :
- chaque image est un document à lire (image-objet ou image-explication) — aucune
  image décorative ;
- lisibilité vérifiée en niveaux de gris : l'information ne repose jamais sur la
  seule couleur (étiquettes textuelles systématiques, y compris sur le chronogramme
  et les écrans LCD reconstitués) ;
- textes alternatifs : `alt` complets dans les pages + `<title>/<desc>` internes à
  chaque SVG (504 à 1 188 caractères) ; toutes les images s'agrandissent à la loupe
  (règle n°92) ;
- **faits historiques cités dans l'encadré « jumelage »** (ouragan de 1938 dit
  « Long Island Express », Irene 2011, Sandy 2012, Henri et Ida 2021) : aucun média
  n'est repris, seulement des faits publics, reformulés et vérifiés le 21/08/2026
  auprès de sources concordantes — notamment la fiche « Hurricane Sandy » du centre de
  données de Baruch College (CUNY) pour les chiffres new-yorkais de 2012 (onde de
  tempête à Battery Park, morts dans la ville, foyers privés d'électricité) et la
  notice de l'ouragan de 1938 pour la catégorie et la vitesse des vents au moment du
  passage sur Long Island. Les ordres de grandeur sont donnés comme tels (« environ
  4 mètres », « plus de quarante morts »), jamais avec une précision qu'ils n'ont pas ;
- aucune donnée Météo-France réelle : les seuils sont ceux du cahier des charges
  pédagogique de la mairie fictive, dit explicitement aux élèves. Les **cinq niveaux
  officiels** de la vigilance cyclonique aux Antilles (jaune → orange → rouge →
  violet → gris) sont en revanche cités correctement dans la situation déclenchante,
  et la page dit clairement que le prototype, lui, décide de **quatre états du vent**
  (veille, tempête tropicale, ouragan, ouragan majeur) qui ne sont **pas** les couleurs
  de la vigilance : un encadré sourcé distingue la **mesure** (la station), la
  **vigilance** (Météo-France) et l'**alerte** (le préfet) ;
- **la distinction capture / reconstitution est visible par l'élève** : les quinze
  captures réelles (ArduBlock et Vittascience) sont déclarées comme telles dans la
  page, dans leur légende et dans leur texte alternatif ; depuis le 11/12/2026 les paliers
  sont eux aussi montrés par des captures réelles (les planches `blocs_palier*` sont retirées) ;
- **valeur des broches de l'Arduino UNO** citée dans l'encadré « où atterrit la flèche
  d'ORDRE » (20 mA nominaux par broche, 40 mA à ne jamais dépasser) : reprise de la
  fiche technique officielle de la carte, <https://store.arduino.cc/products/arduino-uno-rev3>,
  consultée le 26/08/2026. Aucune image du site n'est reprise, seulement la valeur ;
- **seuils de vent** (63, 118, 178 km/h) : seuils de l'échelle de Saffir-Simpson —
  entrée en tempête tropicale, en ouragan de catégorie 1, en ouragan majeur de
  catégorie 3. La page dit explicitement que ces seuils décrivent l'**intensité du
  vent** et ne sont **pas** la règle de décision d'une vigilance Météo-France, qui
  croise plusieurs paramètres.

## Les dix-neuf captures de l'encart « Avant de commencer (échauffement) » (3 octobre 2026)

Une capture par geste et par étape, pour les deux pages qui portent l'encart
(`sequence_3e_C9.2-C8.3_station_2_programmer.html` et `…_station_alerte_cyclonique.html`).
Toutes sont des **captures d'écran réelles** (règle n°94), du vrai site et du vrai
Explorateur Windows, sans aucune retouche (n°127) :

* **les quatorze captures de Vittascience** montrent **la page seule**, rendue à
  1280 × 800 pixels CSS puis réduite à 1400 px de large : le cadre du navigateur
  n'y figure pas (il aurait montré l'adresse du compte et des onglets) ; le choix est un
  **cadrage**, pas une retouche. Le thème sombre est celui que le compte de la classe
  impose au site. Aucune ne montre le menu du compte (« Bonjour … ») ;
* **les cinq captures de l'Explorateur** montrent **la fenêtre entière**, thème sombre
  du poste, **rétrécie à une seule ligne de liste** et **volet de navigation masqué** : le
  fil d'Ariane se replie en « Documents › 3E1 » et ne nomme pas le compte, aucun autre
  dossier de `Documents` n'est visible (protocole `PROTOCOLE_CAPTURES_GESTES.md`) ;
* le programme des captures 4 et 4b est un **programme d'essai** (afficher « Bonjour »),
  pas la solution d'un palier ; la capture 4c montre un téléversement **sans carte** ;
* les noms `3e-STATION-palier1-DUPONT` et `3E1` sont des **exemples** (n°75), dits comme
  tels dans chaque légende.

| Fichier | Nature | Origine | Licence | Usage | Poids |
|---|---|---|---|---|---|
| `Images/geste_vitta_1_ouvrir_choix_carte.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 piloté par Playwright, données du site vidées, **sans compte**, thème sombre, échelle 1, poste de Pascal, 04/10/2026 — reprise : « Mode shield Grove » allumé | CC0 | Geste 1 — Ouvrir : la fenêtre « Choix de la carte », Arduino UNO et shield Grove | 63 Ko |
| `Images/geste_vitta_1b_ouvrir_interface.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 1 — l'interface arrivée, mode hybride | 83 Ko |
| `Images/geste_vitta_1c_ouvrir_bascule_blocs.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 1 — après le clic sur « Mode blocs » | 86 Ko |
| `Images/geste_vitta_1d_ouvrir_erreur_mode_code.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 1 — l'erreur typique : le mode code | 50 Ko |
| `Images/geste_vitta_2a_categorie_entrees_sorties.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 2 — catégorie Entrées/Sorties ouverte | 89 Ko |
| `Images/geste_vitta_2b_categorie_logique.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 2 — catégorie Logique ouverte | 91 Ko |
| `Images/geste_vitta_2c_categorie_boucles.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 2 — catégorie Boucles ouverte | 88 Ko |
| `Images/geste_vitta_2d_categorie_variables.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 2 — catégorie Variables ouverte | 80 Ko |
| `Images/geste_vitta_2e_categorie_fonctions.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 2 — catégorie Fonctions ouverte | 89 Ko |
| `Images/geste_vitta_3_nommer_fenetre.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 3 — la fenêtre « Modifier les informations du projet », nom saisi | 77 Ko |
| `Images/geste_vitta_3b_nommer_resultat.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 3 — le nom du projet en haut à gauche | 86 Ko |
| `Images/geste_vitta_4_simuler_programme.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 4 — un programme d'essai prêt à simuler | 92 Ko |
| `Images/geste_vitta_4b_simuler_en_marche.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 4 — le simulateur en marche et la console | 99 Ko |
| `Images/geste_vitta_4c_televerser_message.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 4 — Téléverser : la compilation puis le téléversement | 94 Ko |
| `Images/geste_vitta_5_sortir_telecharger.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 5 — la fenêtre « Sauvegarder le projet » et son bouton Télécharger | 82 Ko |
| `Images/geste_vitta_5b_sortir_telechargements.png` | **Capture d'écran réelle** (règle n°94) | Explorateur de fichiers Windows (fenêtre seule, rétrécie à une ligne), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 5 — le fichier .ino dans Téléchargements | 54 Ko |
| `Images/geste_vitta_5c_sortir_nouveau_dossier.png` | **Capture d'écran réelle** (règle n°94) | Explorateur de fichiers Windows (fenêtre seule, rétrécie à une ligne), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 5 — Documents : nouveau dossier à renommer | 50 Ko |
| `Images/geste_vitta_5d_sortir_nom_de_classe.png` | **Capture d'écran réelle** (règle n°94) | Explorateur de fichiers Windows (fenêtre seule, rétrécie à une ligne), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 5 — le nom 3E1 saisi | 48 Ko |
| `Images/geste_vitta_5e_sortir_resultat.png` | **Capture d'écran réelle** (règle n°94) | Explorateur de fichiers Windows (fenêtre seule, rétrécie à une ligne), Chrome 154 à profil vierge, poste de Pascal, 03/10/2026, compte de test de la classe | CC0 | Geste 5 — Documents › 3E1 contient le fichier | 57 Ko |

## Correction des chaînes — 21/10/2026

`Images/chaine_info_energie_station.svg` : schéma fonctionnel corrigé, production originale CC0. Fonctions dans les blocs, composants en dessous, formes d’énergie sur les flèches ; « Énergie chimique stockée » sous les batteries. Les descriptions accessibles suivent le dessin.

Génération déterministe : `python _outils/regenerer_chaines_energie.py` depuis la racine. Source draw.io modifiable dans `_generation/chaines_energie/` (Book Train : `fichiers_drawio/`). Le SVG contient aussi cette source et utilise des textes SVG natifs, sans ressource distante.

## Le pont en H — « pour aller plus loin » (hors programme de cycle 4)

Volet replié « Pour aller plus loin : le pont en H », juste après la planche des trois cas, dans la page tout-en-un et dans la page 1.

- **Simulateur** : un SVG écrit **à la main**, dans la page (aucune image, aucun fichier, aucune bibliothèque, aucune ressource distante). Original, CC0 comme le reste du lot.
  Sources de la page : `_generation/pont_en_h/` (`pont_en_h.fragment`, `.css`, `.js`) ; `inserer.py` les pose entre les marqueurs « pont_en_h » des deux pages.
- **Mini-quiz** : `miniquiz_pont_en_h.html` (3 questions, à part du QCM de la séquence, qui reste à 30), original, CC0.
- **Vocabulaire** : `vocabulaire_3e_C9.2.json` — pont en H, court-circuit, relais, préactionneur, transistor ; chaque définition porte sa source
  (Larousse en ligne, Wikipédia, Éduscol STI), lue avant d'être citée. Il alimente `lexique_3e_C9.2.html`.

## Le schéma de câblage redessiné — 25/10/2026

`Images/montage_station_grove.svg` décrivait encore le montage d'avant les quatre niveaux :
**une seule DEL, « rouge », sur D3**, « allumée dès la vigilance », et un buzzer qui
« sonne en alerte rouge ». Or l'élève câble d'après ce schéma, et le programme de référence
(`station_alerte_cyclonique/station_alerte_cyclonique.ino`), les captures Vittascience et les
tableaux de la séquence décrivent tous **un seul montage** : potentiomètre **A1**, bouton
**D2**, voyants vert **D6** · jaune **D7** · orange **D3** · rouge **D4**, buzzer **D5**,
écran LCD RGB sur **I2C**, shield Grove sur **5 V**. Le schéma est redessiné d'après ce
montage, toujours écrit à la main, original, **CC0** :

- format portrait (600 × 812) pour rester lisible sur un téléphone ; chaque broche dans
  une étiquette en gros caractères ; entrées en haut, carte au centre, sorties en bas ;
- les quatre voyants nommés par leur couleur ET par leur niveau, « fixe » ou « pulse »
  écrit en toutes lettres (règle d'or n°119 : jamais la couleur seule) ;
- `title` et `desc` complets, câbles de signal, I2C et USB distingués dans une légende,
  encadré très basse tension (5 V, jamais de secteur 230 V) ;
- textes alternatifs mis à jour dans la séquence (fiche 🅰 de l'activité 3, d'où la
  légende provisoire est retirée) et dans la question illustrée du QCM.

Même jour : la planche `Images/blocs_palier4_acquitter.svg` fait sonner le buzzer au
**niveau 3** (ouragan majeur) et non plus au niveau 2, comme le programme de référence.

## Image générée par IA (Canva) pour la situation déclenchante (05/11/2026)

Elle montre le problème de la séquence, jamais sa solution. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_courrier_mairie.png` | Une enveloppe posée sur le rebord d'une fenêtre. Dehors, la cour d'un collège aux bâtiments clairs, sous un ciel d'orage. PNG 1 536 × 1 024, 2.2 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic photo of a sealed official letter envelope on a technology classroom table, through the window behind it a Caribbean school courtyard with an empty concrete base, dark clouds gathering over the sea announcing the hurricane season, morning light, no people, no readable text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Documents du QCM (26/11/2026, règle d'or n°345)

Trois documents dessinés pour le téléphone par `_outils/document_qcm.py`, à partir de `documents_qcm_3e_C9.2.json`,
lui-même écrit par `documents_qcm.py` depuis le programme `station_alerte_cyclonique/station_alerte_cyclonique.ino`
(seuils, format de la trace, quatre niveaux) : aucun nombre n'est recopié à la main.

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_trace_moniteur.svg` | Trois lignes du moniteur série d'un programme où le test « ≥ 63 » manque, à côté des quatre niveaux du cahier des charges. | SVG original, engendré par script | CC0 | QCM, question 15 |
| `Images/doc_courrier_exigences.svg` | Les exigences du courrier de la mairie, en trois fiches : afficher le niveau, alerter, réagir. | SVG original, engendré par script | CC0 | QCM, questions 19 et 20 |
| `Images/doc_recette_groupe.svg` | La recette d'un groupe : treize essais, l'attendu écrit avant et l'observé pendant ; le programme essayé écrit « > 118 ». | SVG original, engendré par script | CC0 | QCM, question 26 |

## Les captures réelles des paliers 1 à 4 (11/12/2026) — règle d'or n°308

Les quatre planches dessinées `Images/blocs_palier1…4_*.svg` (reconstitutions schématiques) sont **retirées** et
remplacées par six captures, à la demande de Pascal (audit du thème 3, choix 5a).

**Comment elles ont été faites.** Sur le poste de Pascal (Windows, navigateur Chrome), page
`https://fr.vittascience.com/arduino/` — interface Arduino, carte **Arduino UNO**, **Mode shield Grove** allumé,
**mode blocs**, sans compte. Chaque programme de palier a été chargé dans l'espace de travail par la page elle-même
(fonctions Blockly de Vittascience) : les blocs sont ceux de sa boîte à outils, avec leurs libellés du jour.
La fenêtre a été capturée, puis **recadrée** sur les blocs, **réduite** à 1,5 pixel par pixel d'écran et enregistrée
en PNG 256 couleurs. Aucun pixel n'est redessiné ; aucun nom de compte, aucune donnée personnelle n'y figure.

**Ce qui a été vérifié, et ce qui ne l'a pas été.** Le code Arduino que Vittascience engendre pour chaque palier a été
lu (lecture de A1, cascade du seuil le plus haut au plus bas, sous-programmes de mode, acquittement). Les quatre
programmes n'ont **pas** été joués au simulateur de Vittascience ni téléversés sur une carte.

| Fichier | Type | Ce qu'il montre | Licence |
|---|---|---|---|
| `Images/vittascience/bloc_vitta_palier1_lire_le_vent.png` | **Capture d'écran réelle** (Vittascience, 11/12/2026) | Palier 1 : « Au démarrage » (quatre affectations) et « Répéter indéfiniment » (lire A1, convertir, écrire dans la console, attendre 200 ms) | Capture d'interface à usage pédagogique |
| `Images/vittascience/bloc_vitta_palier2_decider.png` | **Capture d'écran réelle** (idem) | Palier 2 : la cascade si / sinon si / sinon, seuil le plus haut d'abord, un message par branche | idem |
| `Images/vittascience/bloc_vitta_palier3_cascade_et_appels.png` | **Capture d'écran réelle** (idem) | Palier 3 : la même cascade, dont chaque branche appelle un sous-programme de mode | idem |
| `Images/vittascience/bloc_vitta_palier3_mode_vert.png` | **Capture d'écran réelle** (idem) | Palier 3 : `mode_vert`, qui impose les sept sorties et la couleur de l'écran | idem |
| `Images/vittascience/bloc_vitta_palier3_mode_rouge.png` | **Capture d'écran réelle** (idem) | Palier 3 : `mode_rouge`, le seul mode qui met le buzzer à l'état HAUT | idem |
| `Images/vittascience/bloc_vitta_palier4_acquitter.png` | **Capture d'écran réelle** (idem) | Palier 4 : le bouton D2, l'événement « le niveau vient de changer », la commande du buzzer, la mémoire du tour d'avant | idem |

**Écarts dits à l'élève dans la page, pas corrigés dans l'image.** Le palier 3 montre des voyants **fixes** : la
pulsation est celle du programme de référence (captures `C_5` à `C_7`). Au palier 4, le bloc du buzzer **sort des
quatre modes** : la légende le dit, les captures de `mode_vert` et `mode_rouge` sont celles du palier 3.

## 21/12/2026 — Mini-labo de lecture de l’algorigramme

L’algorigramme interactif (SVG incorporé) et l’écran de station sont des créations
originales du lot. Aucun fond, film ni son tiers n’est chargé par le mini-labo ;
l’état du buzzer est indiqué visuellement et en texte, sans diffusion sonore.

Consigne `voix/c1f136e78a2.ogg` et `.mp3` : synthèse Piper, voix
`fr_FR-siwis-medium` (corpus [SIWIS](https://datashare.ed.ac.uk/handle/10283/2353),
CC BY 4.0). La prise est produite, à écouter ; la lecture ne démarre que sur demande.


## 29/12/2026 — Modernisation BD ancrée à New York (Sentinelle du Continuum)

- `Images/situation_courrier_brooklyn_bd.jpg` : création IA originale (ChatGPT), JPEG 1536 × 1024, SHA256 `c82cc4cb9c716326a7dd4e8a8ebdd28cc7d062caceab1a8e4cfa41d88ea81a03`. Avant : une enveloppe isolée sur un rebord, décor martiniquais peu caractérisé, et une confusion textuelle entre une histoire fictive et un jumelage officiel non établi. Après : l’action principale se déroule dans un atelier fictif de Brooklyn, où les élèves reçoivent le courrier d’un échange fictif avec un collège martiniquais ; la station du partenaire en miniature narrative reste dans une seconde case. Les deux exemplaires demandés sont ceux du procès-verbal de recette ; aucun engagement officiel n’est affirmé. Sandy, le CDC fictif, les documents de vigilance et les références préfectorales sont distincts et conservés.
- [Jim.henderson, façade PS 196, East Williamsburg, Brooklyn, 28/10/2017](https://commons.wikimedia.org/wiki/File:Bushwick_Av_%26_Meserole_St_PS_196_jeh.jpg), CC BY-SA 4.0, original SHA1 `20f51ba189697715c39b42cb7d2e246a7aefc0e0`.
- [Académie de Martinique, Sainte-Luce, photo du 02/07/2015](https://site.ac-martinique.fr/clg-sainteluce/?page_id=57), [photo source](https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), SHA256 `117744d39ac6b043c0e3c39de395b69fd12d74fe020832d752705d682acef131`.
- Photos consultées et inspectées comme références architecturales, non reprises dans l’image comme documents réels. Continuité technique assurée d’après le visuel déjà documenté `situation_station_reseau_sainte_luce.png` (3e_C4.7) ; équipement et emplacement fictifs. L’illustration ne remplace ni schéma, ni protocole, ni photo de preuve.
- L’original est conservé et accessible dans un volet facultatif. Aucun changement de capture authentique, film, voix, QCM (hors éventuel titre), exercices, données ou scripts.


### 29 décembre 2026 — Documents de lecture modernisés, boucle 11

Les versions initiales sont conservées. Les variantes vectorielles de lecture sont originales (CC0), redessinées à partir des informations du schéma pédagogique du dépôt ; elles ne sont ni photographies ni preuves expérimentales. Les tracés et seuils sont des cas du modèle.

- `Images/algorigramme_alerte_lecture_b11.svg` : variante du document `algorigramme_alerte.svg` ; Algorigramme vectoriel redessiné sur fond clair ; couloir de retour unique séparé, questions et sorties alignées, flèches Oui/Non explicites. Légende et exemple hors-flux.
- `Images/algorigramme_alerte_lecture_lecture_b11.svg` : variante du document `algorigramme_alerte_lecture.svg` ; Algorigramme vectoriel redessiné sur fond clair ; couloir de retour unique séparé, questions et sorties alignées, flèches Oui/Non explicites. Lecture concentrée sans légende supplémentaire.
- `Images/ihm_acquittement_chronogramme_lecture_b11.svg` : variante du document `ihm_acquittement_chronogramme.svg` ; Chronogramme redessiné sur fond clair ; quatre pistes sur grille commune, appui impulsionnel et niveaux maintenus.
- `Images/montage_station_grove_lecture_b11.svg` : variante du document `montage_station_grove.svg` ; Carte et sorties redessinées sur fond clair ; ports clairement rattachés au composant, rail séparé vers les quatre voyants, sécurité visible.
- `Images/protocole_recette_anatomie_lecture_b11.svg` : variante du document `protocole_recette_anatomie.svg` ; Les six cas frontière, trois lignes de recette et exigence chronométrique dans trois blocs ; la 10e observation reste à relever.


## Boucle 14 — planches de lecture de captures existantes (30 décembre 2026)

Les fichiers ci-dessous **gardent leur chemin de consultation** afin que les pages engendrées et les TP ne divergent pas. Ils présentent maintenant la capture historique en contexte, accompagnée d’un détail agrandi du geste. Ce sont des planches documentaires, et non de nouvelles captures ni des interfaces regénérées. Les pixels de l’interface de départ ne sont pas retouchés ; seuls le cadrage, l’agrandissement et les repères extérieurs sont ajoutés. Les légendes et droits historiques ci-dessus restent applicables à la capture. Aucun résultat de test, cote, bloc ni donnée logicielle n’a été inventé.

Les originaux ci-dessous sont accessibles sans perte : chaque archive est **octet pour octet identique** au blob Git du fichier avant cette boucle. Les pages, alt, scénarios, générateurs, programmes, films et voix sont inchangés. Les captures ayant des zones ou zooms HTML positionnés ont été explicitement exclues.

| Planche en usage | Capture source exacte (archive) | Amélioration de lecture |
|---|---|---|
| [geste_vitta_1d_ouvrir_erreur_mode_code.png](Images/geste_vitta_1d_ouvrir_erreur_mode_code.png) | [geste_vitta_1d_ouvrir_erreur_mode_code_original_b14.png](Images/geste_vitta_1d_ouvrir_erreur_mode_code_original_b14.png) | Agrandissement du mode code déjà montré dans la capture, pour distinguer l'écran de l'interface blocs sans modifier le programme. Agrandissement mesuré : ×4.87 à largeur égale. |
| [geste_vitta_2b_categorie_logique.png](Images/geste_vitta_2b_categorie_logique.png) | [geste_vitta_2b_categorie_logique_original_b14.png](Images/geste_vitta_2b_categorie_logique_original_b14.png) | Le volet des blocs orange occupe une faible partie de l'interface ; zoom sur les formes de contrôle sans ajouter de bloc. Agrandissement mesuré : ×1.45 à largeur égale. |
| [geste_vitta_2c_categorie_boucles.png](Images/geste_vitta_2c_categorie_boucles.png) | [geste_vitta_2c_categorie_boucles_original_b14.png](Images/geste_vitta_2c_categorie_boucles_original_b14.png) | Le volet vert et son nom dans les catégories sont agrandis pour identifier le bloc réel et son emplacement. Agrandissement mesuré : ×1.44 à largeur égale. |
| [geste_vitta_2e_categorie_fonctions.png](Images/geste_vitta_2e_categorie_fonctions.png) | [geste_vitta_2e_categorie_fonctions_original_b14.png](Images/geste_vitta_2e_categorie_fonctions_original_b14.png) | Le volet des fonctions et ses blocs turquoise restent authentiques, avec le nom de la catégorie sur le bord gauche. Agrandissement mesuré : ×1.4 à largeur égale. |
| [geste_vitta_4c_televerser_message.png](Images/geste_vitta_4c_televerser_message.png) | [geste_vitta_4c_televerser_message_original_b14.png](Images/geste_vitta_4c_televerser_message_original_b14.png) | Le texte du moniteur série est minuscule au bas de l'écran ; agrandir les lignes existantes sans créer un faux résultat. Agrandissement mesuré : ×1.45 à largeur égale. |
| [geste_vitta_4_simuler_programme.png](Images/geste_vitta_4_simuler_programme.png) | [geste_vitta_4_simuler_programme_original_b14.png](Images/geste_vitta_4_simuler_programme_original_b14.png) | Le petit programme d’essai est perdu dans l’interface ; agrandissement du démarrage et de la boucle, sans ajouter de bloc. Agrandissement mesuré : ×1.62 à largeur égale. |
| [C_2_boucle_haut.png](Images/vittascience/C_2_boucle_haut.png) | [C_2_boucle_haut_original_b14.png](Images/vittascience/C_2_boucle_haut_original_b14.png) | La cascade du programme de référence est montrée avec les mêmes seuils et blocs, concentrée sur la colonne de décisions. Agrandissement mesuré : ×1.56 à largeur égale. |
| [C_3_boucle_bas.png](Images/vittascience/C_3_boucle_bas.png) | [C_3_boucle_bas_original_b14.png](Images/vittascience/C_3_boucle_bas_original_b14.png) | Le détail de la cascade d’appels agrandit les noms et conditions, sans modifier la trace ni les blocs. Agrandissement mesuré : ×1.38 à largeur égale. |
| [C_4_mode_vert.png](Images/vittascience/C_4_mode_vert.png) | [C_4_mode_vert_original_b14.png](Images/vittascience/C_4_mode_vert_original_b14.png) | Les broches et états déjà affichés sont regroupés dans un détail lisible ; aucune nouvelle commande n’est introduite. Agrandissement mesuré : ×1.36 à largeur égale. |
| [C_5_mode_jaune.png](Images/vittascience/C_5_mode_jaune.png) | [C_5_mode_jaune_original_b14.png](Images/vittascience/C_5_mode_jaune_original_b14.png) | Le bloc conditionnel du mode jaune est petit dans la capture large ; le détail conserve toutes les valeurs visibles sans les recalculer. Agrandissement mesuré : ×1.54 à largeur égale. |
