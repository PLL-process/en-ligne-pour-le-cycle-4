# Sources des médias — Lot 3e_C4.7 → C4.8 « Internet jusqu'à Sainte-Luce »

Tous les médias sont des **créations originales** pour le projet. Aucune image de manuel,
de Google Images ou de site tiers ; aucun hotlinking ; aucune carte protégée reproduite
(la Martinique et l'Europe sont des formes stylisées dessinées à la main).

| Fichier | Type | Source / auteur | Licence | Alt/légende | Poids |
|---|---|---|---|---|---|
| `Images/reseau_college_internet_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2, poste de Pascal, 11/12/2026 (Claude, pilotage à distance) : le fichier `3e_internet_sainte_luce_TECHNO-C4.pkt` ouvert — PC-Techno, PC-CDI et Station-Alerte reliés à Switch-College, Switch-College à Routeur-College, Routeur-College à R1, R1-R2-R3 en triangle, R2 à la Mairie, R3 à la Maison ; interfaces des routeurs allumées (`no shutdown`), liaisons toutes vertes ; chaque appareil posé dans son lieu sur l'arrière-plan du plan des lieux (collège de Sainte-Luce ; Internet, un réseau de réseaux ; la mairie, une maison) ; capture de la fenêtre (PrintWindow), recadrée sur l'arrière-plan, réduite à 1 440 px, 192 couleurs, sans retouche | image-objet : le réseau local du collège et son chemin vers Internet (act. 1) ; remplace `reseau_college_vers_internet.svg` (archivé) | interface © Cisco Systems, Inc., reproduite telle quelle à des fins d'illustration pédagogique ; arrière-plan : illustration Canva (ligne ci-dessous) ; topologie : CC0 | ~280 Ko |
| `_generation/reseau_packet_tracer/fond_internet_sainte_luce_3e.jpg` | Illustration **générée avec Canva** (IA, 11/12/2026, Claude ; média Canva MAHdd3UZR7k ; invite en anglais, non conservée mot pour mot : une île en coupe isométrique, style vectoriel pastel premium — à gauche un collège martiniquais à toit de tuiles avec une salle de techno et un CDI ouverts, au centre des collines et des routes, à droite une mairie à colonnes et une maison créole au bord d'une plage ; sans personnage, sans texte, sans appareil), éclaircie et nommée zone par zone par `_outils/reseau_packet_tracer/fond.py`, 1 280 px | l'**arrière-plan** posé dans Packet Tracer (*Set Background Image*) : les lieux de la séance, où chaque appareil est glissé (clé de voûte n°389, point 7 — Pascal, 11/12/2026) ; embarquée dans le `.pkt`, visible sur la capture | contenu Canva (licence de contenu Canva), employé à des fins pédagogiques | ~120 Ko |
| `3e_internet_sainte_luce_TECHNO-C4.pkt` | Fichier Packet Tracer 8.2 (Claude, sur le poste de Pascal, 11/12/2026) | montage de l'activité 1 : 3 PC, 1 commutateur 2960, 4 routeurs 2911, 1 portable ; noms d'appareils en français ; arrière-plan embarqué — proposé dans la page, facultatif (le logiciel demande un compte) | CC0 (contenu du montage) ; arrière-plan : illustration Canva | ~230 Ko |
| `Images/trajet_message_martinique_monde.svg` | SVG original | Création Fable | CC0 | Trajet stylisé Sainte-Luce → Paris via câble sous-marin (correction de l'activité 2) | ~6 Ko |
| `Images/decoupage_en_paquets.svg` | SVG original | Création Fable | CC0 | Découpage en paquets numérotés et réassemblage (correction de l'activité 3) | ~7 Ko |
| `Images/table_routage_jeu.svg` | SVG original | Création Fable | CC0 | Table de routage de R2 et choix de la route (correction de l'activité 4) | ~6 Ko |
| Simulateur SVG intégré (activité 5) | SVG inline original | Création Fable | CC0 | Réseau de 5 routeurs aux liaisons cliquables | inline |
| `Images/trajet_alerte_schema_fleche_corrige.svg` | SVG | création originale (Fable) | CC0 | « Schéma fléché du trajet de l'alerte » — corrigé du « grand voyage » (règle d'or n°336, 16/11/2026) | ~5 Ko |

Notes : adresses IP des exemples prises dans les plages réservées à la documentation
(192.168.x.x, 198.51.100.x, 203.0.113.x, 172.16.x.x) ; l'affirmation « ~99 % du trafic
intercontinental par câbles sous-marins » est un ordre de grandeur public largement
documenté, énoncé comme tel sans reproduction de source protégée ; lisibilité vérifiée
en niveaux de gris (étiquettes textuelles systématiques) ; alt/desc dans chaque SVG.

Synthèse élève (29/10/2026, format deux pages A4) : `Images/trajet_message_martinique_monde.svg` est repris tel quel
dans la carte « Ce que je dois retenir », comme image du trajet étudié ; la séquence l'a déjà montré à l'activité 2.
`Images/reseau_college_vers_internet.svg` (archivé le 11/12/2026, remplacé dans la séquence par la capture Packet Tracer) n'était déjà plus affiché par la synthèse élève : le réseau du collège, les étapes
du trajet, les paquets et la table de routage y sont montrés en cases HTML.

## Image reprise d'un lot voisin pour la situation déclenchante (05/11/2026)

Copie, octet pour octet, de `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/Images/synthese_station_alerte.png` (même provenance, mêmes droits) : elle montre le même objet, sans donner la réponse de la séquence. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_station_alerte.png` | La station d'alerte cyclonique sur le toit d'un collège : mât, anémomètre, girouette, panneau solaire, sirène, gyrophare, boîtier ; la mer au loin. PNG 1 536 × 1 024, 2.0 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a small autonomous cyclone warning station on a galvanized steel mast on the flat roof of a school in Martinique: cup anemometer and wind vane at the top, a small solar panel on a side arm, a white weatherproof electronics box, a horn siren and a small orange beacon light mounted on the mast, a short radio antenna, the sea in the distance, cloudy sky, no people, no text, no logos, the whole mast visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Documents du QCM, dessinés pour le téléphone (28/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_table_routage_r2.svg` | Les trois règles de la table de routage de R2 — sans aucun paquet aiguillé. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_3e_C4.7.json`, lui-même LU dans la consigne de l'activité 4 par `documents_qcm.py`. | CC0, comme les images du dépôt | QCM, q16, q17, q18, q26 ; séquence, activité 4 (22/12/2026) |
| `Images/doc_paquets_arrivee.svg` | Trois paquets d'un message d'alerte, dans leur ordre d'arrivée — sans le message reconstitué. | Même chaîne, lu dans `Images/decoupage_en_paquets.svg`. | CC0 | QCM, q8, q10 ; séquence, activité 3 (22/12/2026) |

## Animation « Pourquoi ça lague ? L'aller-retour d'un message » (04/12/2026)

Dessin original du lot (Fable), **redessiné le 23/12/2026** par `_generation/aller_retour/dessiner.py` et posé dans la page par `_outils/animation_scenes/poser.py`. Aucune image, aucune police chargée. Licence du dépôt (CC BY-NC-SA 4.0), sauf les contours du globe :

| Donnée empruntée | Origine | Licence |
|---|---|---|
| Contours des terres du globe (`_generation/aller_retour/carte.json`, étapes 1 à 5) | **Natural Earth** 4.1.0 (`land-110m`, et les îles de `land-50m`), par le paquet npm `world-atlas` 2.0.2 ; simplifiés et projetés (globe vu de l'espace, d3-geo 3.1.1) par `carte.mjs` | données : domaine public (naturalearthdata.com, « Terms of use ») ; paquet : ISC |
| L'arc de Sainte-Luce à Paris | calculé sur la sphère (6 857 km) | — |
| Le trajet orange de l'étape 5 | **un trajet possible**, dessiné pour montrer le détour (par les îles Vierges, la Floride, New York et la pointe de l'Angleterre) ; ce n'est pas la carte d'un câble réel | — |

| Donnée | Valeur montrée | Source |
|---|---|---|
| Vitesse de la lumière dans une fibre de verre | 200 000 km par seconde | valeur arrondie : environ les deux tiers de la vitesse de la lumière dans le vide (299 792 km/s) |
| Aller-retour vers Paris, au minimum (ms) | Lyon 4 · Dakar 42 · Montréal 55 · Sainte-Luce 69 · Tokyo 97 · Sydney 170 | calcul : distance à vol d'oiseau × 2 ÷ 200 000 km/s (391, 4 205, 5 505, 6 857, 9 712 et 16 961 km) |
| Aller-retour depuis la Martinique, au minimum (ms) | Pointe-à-Pitre 2 · Miami 23 · New York 32 · Paris 69 · Tokyo 140 | même calcul (189, 2 345, 3 162, 6 856 et 14 014 km depuis Fort-de-France) |
| Repères « on ne sent rien / léger retard / en retard » | moins de 30 ms · de 30 à 150 ms · plus de 150 ms | ordres de grandeur d'usage courant, regroupés d'après les seuils de la page « Ping test » de whatismypublicip.com (lue le 03/12/2026) |

Ce sont des **minimums calculés**, pas des mesures : le câble ne suit pas la ligne droite et chaque routeur ajoute
un délai. L'animation le dit à l'étape 5, et l'activité « À toi de mesurer » fait la mesure réelle.

Points de cours relus sur whatismypublicip.com (pages « IP address checker » et « Ping test », lues le 03/12/2026), reformulés et vérifiés : rien n'en est copié ni traduit (site en « tous droits réservés »). L'article de son blog « IP addresses: what they are for » est écarté (erreurs sur l'annuaire des noms et sur l'adresse fixe).

## Voix de l'animation « Pourquoi ça lague ? L'aller-retour d'un message » (04/12/2026)

| Fichiers | Ce que c'est | Provenance | Droits | Où |
|---|---|---|---|---|
| `Audio/aller_retour_etape1` à `aller_retour_etape9` (`.ogg` et `.mp3`) | La voix off, une phrase par étape : la phrase affichée, mot pour mot. | **Voix de synthèse**, jamais une voix humaine enregistrée : Piper (piper-tts 1.8.0), modèle « fr_FR-siwis-medium », engendrée par `_outils/animation_scenes/voix.py` à partir de `_generation/aller_retour/voix.json`. Mêmes réglages et même chaîne audio que les deux chaînes du lampadaire (5e_C4.1). | Modèle entraîné sur la base SIWIS (Université d'Édimbourg), **CC BY 4.0** ; crédit affiché sous l'animation : « Voix de synthèse : SIWIS (CC BY 4.0) ». | l'animation, boutons « ▶ Regarder » et « 🔊 Écouter » |

Prises du 04/12/2026, **écoutées et validées par Pascal le 05/12/2026** (`voix.json`, « prises »). Avant la
prise, la prononciation de chaque étape a été relue en phonèmes (`voix.py --phonemes`) : les adresses, « millisecondes »
et les mots anglais sont écrits pour la voix comme ils se disent.

## Activité « À toi de mesurer » (05/12/2026)

| Donnée | Valeur montrée | Source |
|---|---|---|
| Mesures de référence (barres jaunes) | Virginie 107 · Montréal 105 · São Paulo 181 · Paris 151 · Tokyo 347 · Sydney 276 millisecondes | **mesurées** le 05/12/2026 à 16 h 02 depuis l'ordinateur de Pascal, à Fort-de-France (réseau Orange) : requête HTTPS vers le point d'entrée régional d'Amazon Web Services de chaque ville, connexion gardée ouverte, premier essai écarté, le plus petit de six ; essais bruts dans `_generation/mesure_latence/mesures_fort-de-france_2026-12-05.json` |
| Minimum calculé (barres grises) | 32 · 36 · 45 · 69 · 140 · 161 millisecondes | distance à vol d'oiseau depuis Fort-de-France × 2 ÷ 200 000 kilomètres par seconde |
| Lieu des serveurs | Virginie (us-east-1), Montréal (ca-central-1), São Paulo (sa-east-1), Paris (eu-west-3), Tokyo (ap-northeast-1), Sydney (ap-southeast-2) | régions publiées par Amazon Web Services |

Graphe : dessin original du lot, engendré par `_generation/mesure_latence/generer.py`. La mesure de l'élève part au
clic seulement (règle n°305) ; les serveurs contactés voient l'adresse publique de son réseau, et la page le dit.

## Captures partagées (22/12/2026, règle n°394)

La méthode Packet Tracer de la page reprend, par lien, des captures de 4e_C4.7 et 5e_C4.7 (dossiers `Images/` de ces séquences, © Cisco Systems, Inc.). La légende dit que les adresses sont celles d'un autre réseau. Le cadre jaune est posé par la page, pas dans le fichier.

| Fichier | Type | Usage | Licence |
|---|---|---|---|
| `../../5e/5e_C4.7/Images/pt_onglets_appareil_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2 : les onglets d'un appareil ; sans retouche ; sans arrière-plan : fenêtre de réglage du logiciel, pas le réseau dessiné (n°389, point 2) | méthode guidée de la page | interface © Cisco Systems, Inc. |
| `../../4e/4e_C4.7/Images/pt_ip_configuration_capteur_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2 : la fenêtre IP Configuration d'un capteur ; sans retouche ; sans arrière-plan : fenêtre de réglage du logiciel, pas le réseau dessiné (n°389, point 2) | méthode guidée de la page | interface © Cisco Systems, Inc. |
| `../../4e/4e_C4.7/Images/pt_ping_capteur_50_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2 : un ping réussi vers 192.168.20.50 ; sans retouche ; sans arrière-plan : fenêtre de réglage du logiciel, pas le réseau dessiné (n°389, point 2) | méthode guidée de la page | interface © Cisco Systems, Inc. |

## Captures de Filius (23/12/2026, règle n°394)

Prises dans la session Claude, sur le vrai logiciel : Filius 2.5.1, paquet Ubuntu, en français. Les deux montages ont été construits et essayés (ping : 4 réponses sur 4). Fichiers rendus aux élèves : `3e_ping_college_FILIUS.fls`, `3e_deux_reseaux_FILIUS.fls` (CC0). Le cadre jaune est posé par la page, pas dans le fichier.

| Fichier | Type | Usage | Licence |
|---|---|---|---|
| `Images/filius_adresse.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_cabler.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_deux_reseaux.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_installer.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_passerelle.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_ping.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_ping_deux_reseaux.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_ping_mairie.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_poser.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_route_r1.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_route_r2.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_routeur_cote_salle.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_routeur_interfaces.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |
| `Images/filius_simulation.png` | **Capture d'écran réelle** ; sans retouche, réduite à l'échelle | méthode guidée de la page | logiciel Filius, GPL (S. Freischlad, Université de Siegen) |

## 28/12/2026 — Situation de la station et du réseau (Sentinelle)

- `Images/situation_station_reseau_sainte_luce.png` : illustration originale IA, 1536 × 1024, SHA-256 `4e782ffcc9078eb1ee553de8e0d12455843073efb29358ea89822dc92ab6d08c`. Même station fictive que les séquences précédentes (anémomètre, girouette, sirène, gyrophare, panneau, boîtier, pluviomètre) ; câbles protégés et intégration visuelle plausible sur un toit de collège. Pas de chemin d'Internet, adresse, état de commande ou solution dévoilés. Illustration de contexte, non photographie réelle ni plan d'installation.
- Architecture documentée par [le site du collège de Sainte-Luce (Académie de Martinique)](https://site.ac-martinique.fr/clg-sainteluce/?page_id=57), [photographie 02/07/2015](https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), SHA-256 `117744d39ac6b043c0e3c39de395b69fd12d74fe020832d752705d682acef131`. Photo effectivement inspectée, utilisée seulement comme inspiration architecturale, non reproduite ; toit, position et raccordements fictifs.
- Original `Images/synthese_station_alerte.png` conservé, SHA-256 `fad44d080f7792304191b70965d436b0c14e27343ab6830654d76e6ca98bddf4`. Captures authentiques de Packet Tracer et de Filius inchangées.


## 29/12/2026 — Modernisation BD ancrée en Martinique (Sentinelle du Continuum)

- `Images/situation_station_reseau_sainte_luce_bd.jpg` : création IA originale (ChatGPT), JPEG 1536 × 1024, SHA256 `05ac370e6ca4cf4e34dba66a338783a1ee926301165bac414270b0f75f1067f9`. L’image relie la station à un besoin humain, sans montrer la solution réseau. La station, son emplacement et son raccordement restent fictifs ; cette image n’est pas un plan d’installation.
- [Académie de Martinique, site officiel Sainte-Luce](https://site.ac-martinique.fr/clg-sainteluce/?page_id=57), [photo du 02/07/2015](https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), SHA256 `117744d39ac6b043c0e3c39de395b69fd12d74fe020832d752705d682acef131` : référence inspectée à nouveau, volumes, persiennes et couleurs, aucun relevé d’intérieur ou de raccordement.
- Illustration précédente conservée et accessible dans un volet facultatif. Aucun changement de capture authentique, film, voix, QCM, exercices, données ou scripts.


## 29/12/2026 — Précision scientifique du document de lecture de la séquence

`Images/doc_paquets_arrivee_lecture.svg` (Séance 2, activité 3) : adaptation CC0 de `Images/doc_paquets_arrivee.svg`. Le tableau assimilait n°1/3, n°2/3 et n°3/3 à des champs de l'en-tête IP. Le protocole IPv4 comporte des adresses source/destination et des champs de fragmentation, mais pas un numéro de paquet sur le total de ce type ; TCP utilise des numéros de séquence d'octets. Les repères fictifs sont conservés à l'identique, la colonne s'appelle maintenant « Repère » et le document indique explicitement la convention du modèle. La note de l'activité qualifie aussi le simulateur sans en changer la logique. Aucun message reconstitué, aucune question ni correction nouvellement révélée.

Normes Internet [RFC 791, IPv4](https://www.rfc-editor.org/rfc/rfc791.html), format de l'en-tête et fragmentation ; [RFC 9293, TCP](https://www.rfc-editor.org/rfc/rfc9293.html), en-tête et numéros de séquence.

Le document original généré / partagé avec le QCM reste intact, à son URL historique. L'adaptation est destinée à la séquence ; le QCM sera traité séparément. Aucun générateur commun ni autre média modifié.

### 29/12/2026 — Documents de lecture modernisés, boucle 11

Originaux conservés ; nouveaux SVG en dérivation indépendante, sans modifier le générateur. Auteur de la mise en page : Sentinelle du Continuum ; crédits et licences d’origine conservés.

| Nouveau SVG | Document original et source | Usage / changement | Licence |
|---|---|---|---|
| `Images/doc_paquets_arrivee_lecture_b11.svg` | `Images/doc_paquets_arrivee.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Rang d’arrivée, numéro de l’en-tête et contenu en colonnes nettement séparées ; ordre reçu intact. | CC0 |
| `Images/doc_table_routage_r2_lecture_b11.svg` | `Images/doc_table_routage_r2.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Adresse de destination et prochain routeur en deux colonnes cohérentes, trois règles lisibles avec le même poids visuel. | CC0 |
