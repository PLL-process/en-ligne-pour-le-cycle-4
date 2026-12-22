# Sources des médias — Lot 5e_C4.1 → C4.8 « Le lampadaire intelligent »

Tous les médias sont des **créations originales** (règle images v2 : image-objet), sauf les trois captures de
Packet Tracer (clé de voûte n°389, 11/12/2026), dont l'interface appartient à Cisco.
Aucune image de manuel, de Google Images ou de site tiers ; aucun hotlinking.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/lampadaire_fonctions_solutions.svg` | SVG original (Fable) | image-objet : fonctions ↔ solutions ↔ matériaux à associer (act. 1, QCM) ; repris tel quel dans la carte « Ce que je dois retenir » de la synthèse élève, comme image de l'objet (29/10/2026) | CC0 | ~5 Ko |
| `Images/chaines_energie_information_lampadaire.svg` | SVG original (Fable) | image-objet : les deux chaînes à compléter et relier (act. 2-3, QCM) | CC0 | ~5 Ko |
| `Images/doc_elements_lampadaire.svg` | SVG original, écrit par `_outils/document_qcm.py` depuis `documents_qcm_5e_C4.1.json` | document neutre du QCM (n°345) : ce que chaque élément reçoit et donne | CC BY-NC-SA 4.0 | ~4 Ko |
| `Images/chaines_lampadaire_fleche_verte.svg` | SVG original (22/12/2026) | document neutre du QCM (n°345) : les deux chaînes, la flèche à identifier | CC BY-NC-SA 4.0 | ~4 Ko |
| `Images/reseau_local_college_5e_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2, vue logique, poste de Pascal, 11/12/2026 ; réseau construit par Claude (2960 nommé COMMUTATEUR, AP-PT nommée BORNE-WIFI, adresses 192.168.1.x fixes), étiquettes en 17 pt pour le téléphone, chaque appareil posé dans son lieu sur l'arrière-plan du plan du collège (salle de techno, CDI, local serveur, cour) ; recadrée sur l'arrière-plan (1 082 × 1 077 px), sans retouche | image-objet : composants du réseau à identifier (act. 5, QCM) ; remplace le SVG `reseau_local_college_5e.svg` (archivé, clé de voûte n°389) | interface et icônes © Cisco Systems, Inc., reproduites telles quelles à des fins d'illustration pédagogique ; arrière-plan : illustration Canva (ligne ci-dessous) ; topologie : CC0 | ~250 Ko |
| `Images/reseau_5e_simulation_1_commutateur.png` | **Capture d'écran réelle**, Packet Tracer 8.2, mode Simulation (filtre ICMP), même réseau sur le même arrière-plan, 11/12/2026 ; même cadrage | le message de PC-TECHNO-01 pour IMPRIMANTE-CDI posé sur le commutateur (correction de l'act. 6) | interface © Cisco Systems, Inc., reproduite telle quelle à des fins d'illustration pédagogique ; arrière-plan : illustration Canva | ~250 Ko |
| `Images/reseau_5e_simulation_2_imprimante.png` | **Capture d'écran réelle**, Packet Tracer 8.2, mode Simulation, pas suivant | le même message livré à IMPRIMANTE-CDI seule (correction de l'act. 6) | interface © Cisco Systems, Inc., reproduite telle quelle à des fins d'illustration pédagogique ; arrière-plan : illustration Canva | ~250 Ko |
| `5e_reseau_local_college_lampadaire.pkt` | Fichier Packet Tracer 8.2 (Claude, poste de Pascal, 11/12/2026) | le réseau des captures, à ouvrir et faire circuler en mode Simulation (version 🅰/🅱 de l'act. 5) | CC0 (le fichier ; le logiciel reste celui de Cisco ; l'arrière-plan Canva qu'il embarque garde sa licence) | ~320 Ko |
| `_generation/reseau_packet_tracer/fond_reseau_college_5e.jpg` | Illustration **générée avec Canva** (IA, 11/12/2026, Claude ; invite : « premium isometric cutaway illustration of a small Caribbean middle school in Martinique … technology classroom, school library, technical room, sunny courtyard … no people, no text, no devices »), éclaircie et nommée lieu par lieu par `_outils/reseau_packet_tracer/fond.py`, 720 px | l'**arrière-plan** posé dans Packet Tracer (*Set Background Image*) : les lieux de la séance, où chaque appareil est glissé (clé de voûte n°389, point 7 — Pascal, 11/12/2026) ; embarquée dans le `.pkt`, visible sur les captures | contenu Canva (licence de contenu Canva), employé à des fins pédagogiques | ~80 Ko |

Depuis le 29/10/2026 (format deux pages A4), la synthèse élève n'affiche plus les deux chaînes ni le réseau en
schémas : elle les montre en cases HTML, avec les fonctions et les formes d'énergie du schéma (l'interrupteur y garde
le nom que lui donne la séquence, « interrupteur commandé »).

La table des 6 lampadaires (act. 4) et les données du simulateur sont des données
fictives créées pour le lot. Alt/desc présents dans chaque SVG (title + desc,
role="img"). Palette conforme à la charte commune du projet.

## Correction des chaînes — 21/10/2026

`Images/chaines_energie_information_lampadaire.svg` : schéma fonctionnel corrigé, production originale CC0. Fonctions dans les blocs, composants en dessous, formes d’énergie sur les flèches ; « Énergie chimique stockée » sous les batteries. Les descriptions accessibles suivent le dessin.

Génération déterministe : `python _outils/regenerer_chaines_energie.py` depuis la racine. Source draw.io modifiable dans `_generation/chaines_energie/` (Book Train : `fichiers_drawio/`). Le SVG contient aussi cette source et utilise des textes SVG natifs, sans ressource distante.

## Les deux chaînes animées, et leur voix — 30/10/2026

L'animation pas à pas de la séance 2 (bloc `#chaines-lampadaire-pas-a-pas`) est **dessinée par le navigateur** à partir
d'une déclaration écrite dans la page (blocs, flèches, étapes) : aucune image nouvelle. Le moteur est une production
originale (`_generation/chaine_pas_a_pas/`, CC0, comme les schémas du lot) ; le parking, le ciel, le lampadaire et le
passant sont de simples formes tracées par le script de la page. Le schéma fixe ci-dessus reste celui du QCM, de la
synthèse et de l'impression.

| Fichier | Ce que c'est |
|---|---|
| `Audio/chaines_lampadaire_etape1.ogg` · `.mp3` | Étape 1 : voix de synthèse, 11.4 s, Opus mono 32 kb/s (44.4 Ko) et MP3 mono 48 kb/s de secours (66.7 Ko) — nouvelle prise du 11/11/2026 : le [z] de « lumineuse » s'entend |
| `Audio/chaines_lampadaire_etape2.ogg` · `.mp3` | Étape 2 : voix de synthèse, 9.1 s, Opus mono 32 kb/s (36.5 Ko) et MP3 mono 48 kb/s de secours (53.1 Ko) |
| `Audio/chaines_lampadaire_etape3.ogg` · `.mp3` | Étape 3 : voix de synthèse, 6.3 s, Opus mono 32 kb/s (25.4 Ko) et MP3 mono 48 kb/s de secours (36.9 Ko) |
| `Audio/chaines_lampadaire_etape4.ogg` · `.mp3` | Étape 4 : voix de synthèse, 5.0 s, Opus mono 32 kb/s (20.1 Ko) et MP3 mono 48 kb/s de secours (29.4 Ko) |
| `Audio/chaines_lampadaire_etape5.ogg` · `.mp3` | Étape 5 : voix de synthèse, 10.9 s, Opus mono 32 kb/s (43.6 Ko) et MP3 mono 48 kb/s de secours (63.7 Ko) |
| `Audio/chaines_lampadaire_etape6.ogg` · `.mp3` | Étape 6 : voix de synthèse, 6.6 s, Opus mono 32 kb/s (27.0 Ko) et MP3 mono 48 kb/s de secours (38.6 Ko) |
| `Audio/chaines_lampadaire_etape7.ogg` · `.mp3` | Étape 7 : voix de synthèse, 5.5 s, Opus mono 32 kb/s (22.8 Ko) et MP3 mono 48 kb/s de secours (32.3 Ko) |
| `Audio/chaines_lampadaire_etape8.ogg` · `.mp3` | Étape 8 : voix de synthèse, 10.4 s, Opus mono 32 kb/s (41.4 Ko) et MP3 mono 48 kb/s de secours (60.8 Ko) |
| `Audio/chaines_lampadaire_etape9.ogg` · `.mp3` | Étape 9 : voix de synthèse, 12.6 s, Opus mono 32 kb/s (50.1 Ko) et MP3 mono 48 kb/s de secours (73.8 Ko) |

- **Moteur** : Piper (`piper-tts` 1.8.0), sous GPL-3. Il n'est pas dans le dépôt, et un fichier audio qu'il produit n'est pas une œuvre dérivée du moteur.
- **Modèle** : `fr_FR-siwis-medium`, la voix du vélo-cargo (5e_C3.1), des trois principes (5e_C1.1) et du jardin (4e_C8.1), entraînée sur la
  base **SIWIS** de l'Université d'Édimbourg (datashare.is.ed.ac.uk/handle/10283/2353) ; même fichier de modèle que le jardin (empreinte
  `b015076c…` vérifiée le 30/10/2026, dans `_generation/voix_chaines/voix.json`).
- **Licence** : **CC BY 4.0** (fiche `MODEL_CARD` livrée avec le modèle).
- **Attribution exigée** : « Voix de synthèse Piper « fr_FR-siwis-medium », entraînée sur la base SIWIS (Université d'Édimbourg), CC BY 4.0. »
  Elle figure ici, dans `voix.json` et, en version courte (« Voix de synthèse : SIWIS (CC BY 4.0) »), sous l'animation.
- **Chaîne audio** : celle des autres animations (silences coupés à −45 dB, −16 LUFS, crête −1,5 dB, mono), plus, depuis le 08/11/2026,
  une marge de silence remise après la coupe (200 ms devant, 300 ms derrière : la voix commençait à 0 ms et le lecteur mangeait
  l'attaque). **Vitesse 1.15** depuis le 08/11/2026 (décision de Pascal : 150 à 210 mots/min à 1.0, trop rapide ; 130 à 190 à 1.15).
- **Texte envoyé à la voix** : celui de la page, sauf « LED » dit « lède » (étapes 7 et 8), les nombres et « activité 2 » en toutes lettres
  (étapes 2, 5 et 9), « parking » écrit « parkinng » (étape 3 : l'automatique le disait à l'anglaise), et la règle de l'étape 5 dite « si nuit
  et passage, allumer ». Détail dans `_generation/voix_chaines/phrases.json` ; `generer.py --verifier` compare les phrases à la page.
- **Prises produites le 08/11/2026 (vitesse 1.15), NON ÉCOUTÉES** : à faire écouter à Pascal (`voix.json`, clé `prises`). Celles du
  30/10/2026 (vitesse 1.0) n'avaient pas été écoutées ; leur transcription automatique était conforme mot pour mot. Reproductibilité
  à l'octet : non (Piper tire du bruit à chaque prise).

## Image reprise d'un lot voisin pour la situation déclenchante (05/11/2026)

Copie, octet pour octet, de `theme-2-structure-fonctionnement-comportement/C5-identifier-un-dysfonctionnement-dun-objet/5e/5e_C5.1/Images/synthese_lampadaire_solaire.png` (même provenance, mêmes droits) : elle montre le même objet, sans donner la réponse de la séquence. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_lampadaire_solaire.png` | Un lampadaire solaire de parking au crépuscule : panneau solaire en haut du mât, tête à LED allumée, boîtier gris. PNG 1 536 × 1 024, 2.3 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a solar-powered LED street lamp in a small school car park in Martinique at dusk, seen from a few meters away so the lamp head and its solar panel are large and clearly visible in the frame: a small solar panel mounted on top of the pole, an LED lamp head glowing softly, a small light sensor and a small motion detector on the lamp head, a grey technical box on the pole, tropical vegetation behind, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |
| `Images/chaine_ventilateur_corrige.svg` | La chaîne d'énergie du ventilateur, dessinée EN LIGNE (de gauche à droite, n°376, 03/12/2026) : l'exemple 1 du corrigé du défi maison | Création originale (Fable), SVG ; **engendré** par `_outils/regenerer_chaines_energie.py ventilateur` depuis le 03/12/2026 (source draw.io : `_generation/chaines_energie/chaine_ventilateur_corrige.drawio`) | CC0 | corrigé du défi maison, séance du Bonus (règle d'or n°336, 16/11/2026) |
| `Images/cinq_constituants_muet.svg` | Les cinq constituants du programme (moteur électrique, lampe, radiateur, génératrice, vérin), l'énergie qui entre et celle qui sort en « ? » | Création originale (Fable), SVG, dessiné par `_outils/cinq_conversions/generer.py` | CC0 | image-objet de l'activité 2, partie d) « Les cinq conversions à connaître », et de la question « La génératrice » du QCM (17/11/2026) |
| `Images/cinq_conversions.svg` | Le même dessin, complet : les cinq conversions et la chaleur perdue | Création originale (Fable), SVG, même générateur | CC0 | image-explication : correction de l'activité 2, partie d) (règle d'or n°336) |

## Le lampadaire pièce par pièce : figure isométrique et fiche A4 (16/11/2026)

| Fichier | Ce qu'il montre | Provenance | Droits |
|---|---|---|---|
| `lampadaire_en_pieces.html` | Le lampadaire du parking en vue isométrique, 13 pièces numérotées et nommées ; un bouton l'ouvre (le coffret montre la batterie, le régulateur, la carte et l'interrupteur ; les pièces du haut s'écartent). Posée aussi dans la séquence (activité 1, sous le schéma annoté), dans un cadre replié. | **Dessin original**, construit par programme (`_generation/lampadaire_en_pieces/build.mjs`), avec le kit Anatomy | Dessin : CC BY-NC-SA 4.0, Pascal Gouacide. Le code du kit, inclus dans la page : **licence MIT, © 2026 Ryan** (texte de la licence en tête du script de la page) |
| `lampadaire_fiche_A4.pdf` | La même figure en dessin expliqué A4 : ouverte, fermée en médaillon, la liste des pièces, les caractéristiques, trois étapes (le jour, la nuit, un passage). | Imprimée depuis la figure claire (`imprimer_fiche.mjs` : `scripts/print.mjs` du kit, mots passés en français, PDF par Chromium) | Comme la figure |

- **Kit** : github.com/wheresryan22/anatomy, **commit audité `1482e84`** (skill `anatomy` de Pascal, 16/11/2026). Il n'est pas versé dans
  le dépôt : la construction le lit dans `ANATOMY_DIR` (par défaut `~/.cache/anatomy-1482e84`). Aucune publication dans la galerie du kit.
- **Rien n'est chargé depuis Internet** : la page porte son script et ses styles.
- **Les mots** viennent de la séquence (son FAST, ses chaînes, son simulateur : 80 lux, 10 lux, environ 5 s) ; aucune dimension n'est donnée
  (« pas à l'échelle » sur la fiche).

## Le lampadaire en 3D, du jour à la nuit (03/12/2026, Blender)

Décision de Pascal du 03/12/2026 (« 1 et 2 oui » : le lampadaire intelligent, prochain objet en 3D). **Création
originale**, engendrée par script : `_generation/film_lampadaire/generer.py` construit le lampadaire de zéro dans
**Blender 5.1.1** (moteur **Cycles**, sur la carte graphique du poste de Pascal, dans un Blender lancé en
arrière-plan), avec l'outillage commun `_ressources-communes/blender-atelier/` ; `habiller.py` pose la loupe et les
pastilles (`composer.py`, Pillow, ffmpeg) ; `assembler.sh` (ffmpeg) tire les fichiers légers. Aucun fichier `.blend`,
aucun modèle, aucune texture ni image venus d'ailleurs ; aucun son. Auteur : écosystème Pascal/Claude (Fable), licence du
dépôt **CC BY-NC-SA 4.0** (règle d'or n°321). Blender (GPL) n'est pas dans le dépôt : ses images ne portent pas sa licence.

Le lampadaire suit la figure « pièce par pièce » (même place pour chaque pièce, mêmes numéros, mêmes mots, n°348) et
les couleurs du schéma annoté (n°120) : panneau `#ffb454`, LED `#ffd66b`, capteur de luminosité `#61dafb`, détecteur
`#c68ef2`, batterie `#ff7b88`, carte en vert. Le film raconte ce que dit la situation de la séquence : le jour, le
soleil sur le panneau ; la nuit, la LED en veille ; quelqu'un passe, pleine puissance. C'est un **modèle simplifié, pas
une photo** : le soleil et ses rayons sont dessinés, le passant est une silhouette, une journée passe en quelques
secondes ; la page l'écrit.

| Fichier | Ce que c'est |
|---|---|
| `Films/lampadaire_3d.mp4` · `.webm` | film muet de 10,3 s (ralenti ×1,3 le 20/12/2026), 960 × 676, 24 images/s : le lampadaire entier, du jour à la nuit, puis, dans un rond, le coffret ouvert ; H.264 (386,8 Ko) et VP9 de secours (331,1 Ko) |
| `Images/lampadaire_3d.jpg` | la dernière image du film (l'image complète, n°176), JPEG, 76,5 Ko : son affiche, et ce qui reste sous « mouvement réduit » |

- **À l'écran** : activité 1, entre le schéma annoté et la figure à manipuler. L'élève lance le film ; il se joue une fois
  et s'arrête sur l'image complète (n°175, n°176). Rien n'est demandé avant « Lancer » (`preload="none"`).
- **À l'impression** : le bloc est caché ; le schéma annoté et la fiche A4 de la figure suffisent (la séquence garde ses
  six pages).
- **Non vérifié** : la lecture du film sur les postes du collège, sous Safari et sur tablette (seul Chromium a tourné) ;
  sa clarté pour un élève.

**La version sans numéros** (04/12/2026) : `Films/lampadaire_3d_sans_numeros.mp4` · `.webm` (H.264 340,1 Ko, VP9
296,1 Ko) et `Images/lampadaire_3d_sans_numeros.jpg` (54,3 Ko) — les mêmes rendus, la même loupe, aucune pastille
(`bash assembler.sh RENDUS TRAVAIL --sans-numeros`). Elle est posée, sans copie, dans `5e_C5.1` (activité 1 : un
lampadaire qui marche, à comparer avec le lampadaire n°3) et `5e_C6.1` (activité 3 : le lampadaire que commande le
programme), où les numéros de la figure n'ont pas cours. Aucune page de ce lot ne l'affiche.

**Les captures de comparaison** de la PR, dans `_generation/film_lampadaire/captures/` : `avant-390-activite1.png`
(l'activité 1 telle que `main` l'affichait, du schéma annoté vers le bas) et `apres-390-activite1.png` (la même zone,
avec le bloc du film), à 390 px. Captures du navigateur de ce lot (Chromium), 03/12/2026, 256 couleurs, CC0. Aucune
page élève ne les affiche.

## Deux dessins pour le billet de sortie et la sonnette (05/12/2026, passe n°378)

Passe « Moins à lire, plus à voir et à entendre » (clé de voûte n°378, règle n°380 en essai) : deux écrans décrivaient
un objet en une phrase-liste ; ils le montrent maintenant, les mots posés sur le dessin, au bout d'un trait.

| Fichier | Ce que c'est |
|---|---|
| `Images/fontaine_de_la_cour.svg` | la fontaine à eau du billet de sortie, ouverte sur son intérieur : détecteur de présence, voyant vert, carte programmée, relais, pompe, tuyau, bloc d'alimentation, prise ; 4,9 Ko |
| `Images/sonnette_du_portail.svg` | la sonnette connectée de l'activité de réinvestissement : caméra, pile, bouton, Wi-Fi, et à la vie scolaire la sonnerie et l'écran ; 3,8 Ko |

**SVG originaux**, écrits à la main pour ce lot (Fable, 05/12/2026), **CC0** ; `title` et `desc`, et une description
longue dans l'`alt` de la page. Les noms sont ceux de l'énoncé qu'ils remplacent, mot pour mot (n°348) ; aucun ne dit
une fonction ni une forme d'énergie, que les questions demandent. Couleurs d'objet neutres, pas celles des fonctions
des chaînes (n°381) : seul le voyant est vert, comme l'énoncé le dit. Texte d'au moins 13 px à 390 px.

## Le réseau local devient une capture de Packet Tracer — 11/12/2026

Pascal, le 10/12 : les schémas de réseau « devraient être réalisés avec Packet Tracer » ; le 11/12 : « fais la capture
Packet Tracer toi-même sur mon PC ». Le réseau a été construit dans Cisco Packet Tracer 8.2 sur le poste de Pascal, avec
les noms et les équipements du SVG (deux PC, l'imprimante du CDI, le serveur, la borne Wi-Fi, deux tablettes), plus une
adresse par appareil. Les captures sont prises par la fenêtre elle-même (PrintWindow), sans les autres fenêtres de
l'écran ; seuls le recadrage et la réduction les modifient. Chaque emploi porte le crédit « interface © Cisco Systems,
Inc. ». Le SVG d'avant est archivé dans `_archive-anciennes-versions/C4-decrire-et-caracteriser-lorganisation/5e_C4.1/`.

## Le film du lampadaire, version avec la voix (11/12/2026, pilote de la n°387)

| Fichier | Ce qu'il montre | Provenance | Droits |
|---|---|---|---|
| `Films/lampadaire_3d_narre.mp4` · `.webm` · `.fr.vtt` | Le film « du jour à la nuit » (le rendu Blender de `lampadaire_3d`, de 8 s, ralenti ×2 par ffmpeg avec interpolation de mouvement, dernière image tenue), 21,5 s, puis ralenti encore ×1,3 le 20/12/2026 (27,9 s), avec la voix des quatre temps et ses sous-titres | Image : modèle et rendu Blender originaux de ce dépôt (`_generation/film_lampadaire/`). Voix : Piper « fr_FR-siwis-medium », générateur `_generation/voix_film_lampadaire/`, phrases posées sur le film par ffmpeg | Image CC0 de ce dépôt ; voix entraînée sur la base SIWIS (Université d'Édimbourg), CC BY 4.0. Prises du 11/12/2026 (étape 2 reprise le 20/12), validées à l'oreille par Pascal le 20/12/2026.  Phrase 3 refaite le 22/12/2026 (la carte décide, pas le détecteur) : à écouter. |
| `Films/lampadaire_2d_narre.mp4` · `.webm` · `.fr.vtt` ; `Images/lampadaire_2d.jpg` (affiche = dernière image, n°176) | Le même film « du jour à la nuit » dessiné en 2D, 33,6 s, 960 × 676, 30 images/s, avec la voix des quatre temps et ses sous-titres (H.264 + AAC ; VP9 + Opus de secours) ; numéros touchables (n°392) | Image : dessin original de ce dépôt avec Manim Community (licence MIT), script `_generation/film_lampadaire_2d/lampadaire_manim.py`. Voix : les mêmes prises Piper « fr_FR-siwis-medium » que le film en 3D (`Audio/film_lampadaire_phrase1..4`), posées par ffmpeg | Image CC0 de ce dépôt ; voix entraînée sur la base SIWIS (Université d'Édimbourg), CC BY 4.0. Prises validées à l'oreille par Pascal le 20/12/2026.  Phrase 3 refaite le 22/12/2026 (la carte décide, pas le détecteur) : à écouter. |
| `Films/lampadaire_3d_sans_numeros_narre.mp4` · `.webm` · `.fr.vtt` | Le film « du jour à la nuit » sans pastilles (montré par 5e_C5.1 et 5e_C6.1), qui parle : le rendu Blender d'origine ralenti ×2,6 avec interpolation, dernière image d'origine tenue 7 s ; 27,6 s ; les quatre phrases du film narré, aux mêmes instants | Image : rendu Blender original de ce dépôt. Voix : `Audio/film_lampadaire_phrase1..4`, posée par `_outils/film_narre/narrer.py` | Image CC0 de ce dépôt ; voix CC BY 4.0 (SIWIS) ; prises validées par Pascal le 20/12/2026.  Phrase 3 refaite le 22/12/2026 (la carte décide, pas le détecteur) : à écouter. |
| `Audio/film_lampadaire_phrase1…4` | Les quatre phrases du film, une par temps (secours et réécoute) | Idem | Idem |
| `Films/composants_pieces.mp4` · `.webm` · `.fr.vtt` ; `Images/composants_pieces.jpg` (affiche = dernière image, n°176) | Le film « pièce par pièce » de l'objet 3D : l'image fixe de la vue 3D (`Images/composants_3d_affiche.png`), recadrée ; un anneau entoure chaque pièce à son tour, le bandeau et la voix disent son numéro et son nom ; numéros touchables (n°392) | Montage original de ce dépôt avec Manim Community (licence MIT), `_outils/film_2d/piece_par_piece.py` et `objets.py` ; voix Piper « fr_FR-siwis-medium », `_generation/voix_objet3d_composants/` | Image CC0 de ce dépôt ; voix entraînée sur la base SIWIS (Université d'Édimbourg), CC BY 4.0 ; prises du 20/12/2026, validées par Pascal (consigne du 20/12/2026, 10 h 16). |
| `Films/lampadaire_pieces.mp4` · `.webm` · `.fr.vtt` ; `Images/lampadaire_pieces.jpg` (affiche = dernière image, n°176) | Le film « pièce par pièce » de l'objet 3D : l'image fixe de la vue 3D (`Images/lampadaire_3d_affiche.png`), recadrée ; un anneau entoure chaque pièce à son tour, le bandeau et la voix disent son numéro et son nom ; numéros touchables (n°392) | Montage original de ce dépôt avec Manim Community (licence MIT), `_outils/film_2d/piece_par_piece.py` et `objets.py` ; voix Piper « fr_FR-siwis-medium », `_generation/voix_objet3d_lampadaire/` | Image CC0 de ce dépôt ; voix entraînée sur la base SIWIS (Université d'Édimbourg), CC BY 4.0 ; prises du 20/12/2026, validées par Pascal (consigne du 20/12/2026, 10 h 16). |

## Captures partagées (22/12/2026, règle n°394)

La méthode Packet Tracer de la page reprend, par lien, des captures de 5e_C4.7 (dossiers `Images/` de ces séquences, © Cisco Systems, Inc.). La légende dit que les adresses sont celles d'un autre réseau. Le cadre jaune est posé par la page, pas dans le fichier.

| Fichier | Type | Usage | Licence |
|---|---|---|---|
| `../../5e/5e_C4.7/Images/pt_onglets_appareil_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2 : les onglets d'un appareil ; sans retouche ; sans arrière-plan : fenêtre de réglage du logiciel, pas le réseau dessiné (n°389, point 2) | méthode guidée de la page | interface © Cisco Systems, Inc. |
| `../../5e/5e_C4.7/Images/pt_ping_pc1_cable_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2 : un ping réussi depuis PC0 ; sans retouche ; sans arrière-plan : fenêtre de réglage du logiciel, pas le réseau dessiné (n°389, point 2) | méthode guidée de la page | interface © Cisco Systems, Inc. |
