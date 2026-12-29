# Sources des médias — Lot 4e_C4.1 → C4.9 « Le jardin connecté »

Tous les médias sont des **créations originales** pour le projet (règle images v2 :
chaque image est un document à LIRE — aucune image décorative). Aucune image de manuel,
de Google Images ou de site tiers ; aucun hotlinking.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/chaines_jardin_connecte.svg` | SVG original (Fable) | image-objet : deux chaînes et trois flux à lire (act. 1-2, QCM q1) | CC0 | ~7 Ko |
| `Images/table_donnees_jardin.svg` | SVG original (Fable) | image-objet : trajet de la donnée + table à analyser (act. 3, QCM) | CC0 | ~6 Ko |
| `Images/reseau_jardin_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2, vue logique, poste de Pascal, 11/12/2026 : le fichier `4e_jardin_TECHNO-C4.pkt` ouvert, une note par adresse ajoutée (la box au-dessus de son icône, les autres sous leur nom), étiquettes en 18 pt, chaque appareil posé dans son lieu sur l'arrière-plan du plan du collège (administration, local serveur, cour, jardin, salle de classe) ; capture de la fenêtre (PrintWindow), recadrée sur l'arrière-plan (1 082 × 1 077 px), sans retouche | image-objet : plan du réseau et adresses à exploiter (act. 4, QCM) ; remplace `reseau_jardin_ip.svg` (archivé, clé de voûte n°389) ; ses deux encadrés et la plage DHCP se lisent à côté, dans la page (`.plan-reperes`) | interface © Cisco Systems, Inc., reproduite telle quelle à des fins d'illustration pédagogique ; arrière-plan : illustration Canva (ligne ci-dessous) ; topologie : CC0 | ~280 Ko |
| `_generation/reseau_packet_tracer/fond_reseau_jardin_4e.jpg` | Illustration **générée avec Canva** (IA, 11/12/2026, Claude ; invite : « premium isometric cutaway illustration of a Caribbean middle school in Martinique with its school garden … administration building, courtyard, vegetable garden with raised planters, classroom … no people, no text, no devices »), éclaircie et nommée lieu par lieu par `_outils/reseau_packet_tracer/fond.py`, 720 px | l'**arrière-plan** posé dans Packet Tracer (*Set Background Image*) : les lieux de la séance, où chaque appareil est glissé (clé de voûte n°389, point 7 — Pascal, 11/12/2026) ; embarquée dans le `.pkt`, visible sur les captures | contenu Canva (licence de contenu Canva), employé à des fins pédagogiques | ~110 Ko |
| `Images/capture_corrige_atelier_pix_tri.png` | capture de LibreOffice Calc (export PDF de la feuille, rasterisé par `pdftoppm`, rogné), fabriquée par `_generation/corrige_tableur_atelier_pix.py` le 16/11/2026 à partir des relevés de la page | corrigé de l'atelier Pix 1 « Le tableau qui dit la vérité » : les huit relevés triés par humidité croissante et la moyenne par =MOYENNE(B2:B9) — règles d'or n°332 et n°336 ; le fichier, `atelier_pix_releves_corrige.ods`, est donné avec la correction | CC0 | 29 Ko |

La synthèse élève, réécrite en deux pages le 29/10/2026, n'affiche plus ces trois schémas : elle montre les
chaînes en cases (fonction et composant dans la case, forme d'énergie sur la flèche), la donnée en quatre étapes et
le réseau en trois cases. Les schémas restent dans la séquence et le QCM.

Alt/desc intégrés à chaque SVG et aux balises d'appel ; lisibilité en niveaux de gris
vérifiée (étiquettes textuelles systématiques) ; adresses IP en plage locale 192.168.x.x ;
valeurs électriques cohérentes (12 V TBT).
- `Images/energie_stockage_transformation.svg` — schéma original (LOT 12) : stockage (batterie) vs transformation (pompe). Auteur : Claude/Fable. Licence : CC0. 25/07/2026.

## Le QCM « Automatiser le jardin » (réécrit le 19/11/2026)

`qcm_automatisation_premium.html` est réécrit au gabarit commun (30 questions). Ses deux figures sont neuves,
écrites par `_generation/figures_qcm_automatisation.py` ; l'élève les **lit** pour répondre (n°331).

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/chronogramme_eclairage_jardin.svg` | SVG original (Fable), généré | image-objet : de 16 h à 22 h, la luminosité et son seuil « nuit » de 50 lux, la présence et la LED de l'allée ; la LED s'allume aussi en plein jour, le défaut que l'élève trouve (questions 9 à 13) | CC0 | ~8 Ko |
| `Images/algorigramme_eclairage_corrige.svg` | SVG original (Fable), généré | image-objet : le programme corrigé, test « nuit ET passage », boucle (questions 21 et 22) | CC0 | ~4 Ko |

Les six pictogrammes de l'ancienne banque (`capteur_temperature`, `capteur_mouvement`, `carte_programmable`,
`moteur_cc`, `diode_led`, `signal_carre`, documentés le 31/08/2026) écrivaient la réponse dans l'image (« il
transforme l'électricité en mouvement »). Plus aucune page ne les affiche : ils sont archivés avec l'ancien QCM, dans
`_archive-anciennes-versions/C4-decrire-et-caracteriser-lorganisation/4e_C4.1/Images/`.

## Correction des chaînes — 21/10/2026

`Images/chaines_jardin_connecte.svg` : schéma fonctionnel corrigé, production originale CC0. Fonctions dans les blocs, composants en dessous, formes d’énergie sur les flèches ; « Énergie chimique stockée » sous les batteries. Les descriptions accessibles suivent le dessin.

Génération déterministe : `python _outils/regenerer_chaines_energie.py` depuis la racine. Source draw.io modifiable dans `_generation/chaines_energie/` (Book Train : `fichiers_drawio/`). Le SVG contient aussi cette source et utilise des textes SVG natifs, sans ressource distante.

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_jardin_new_york_solaire.png` | Le jardin connecté dans la cour d'une école de Brooklyn : un bac en bois avec des plants de tomates, un petit panneau solaire sur un poteau, un boîtier gris de commande, une cuve d'eau avec sa pompe ; école en briques et tours au fond. PNG 1 536 × 1 024, 3.2 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 30/10/2026 (média Canva MAHZgAqoc24). Demande : « Realistic photo of a small connected school vegetable garden in a Brooklyn, New York school courtyard: a raised wooden planter box with young tomato plants, a soil moisture sensor probe pushed into the soil with a thin cable, a small water tank with a small pump and a drip irrigation hose, a small solar panel on a pole, a grey weatherproof control box on a post, red brick school building and city towers behind, daylight, no people, no text, no logos, the whole garden visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

*Le 30/10/2026, cette image remplace `synthese_jardin_connecte.png` (même demande, « in Martinique », avec des palmiers) : le jardin de 4e est à New York, et Pascal a demandé de « le passer à New York ». L'ancien fichier est retiré du lot.*

## Le réseau du jardin dans Packet Tracer (04/11/2026)

| Fichier | Type | Usage pédagogique | Licence | Poids |
|---|---|---|---|---|
| `4e_jardin_TECHNO-C4.pkt` | Fichier Packet Tracer 8.2.0 (Fable, sur le poste de Pascal ; quatre notes d'adresses et l'arrière-plan du plan du collège ajoutés le 11/12/2026 par Claude, pour la capture ; ~200 Ko, arrière-plan embarqué) | le réseau du plan `Images/reseau_jardin_packet_tracer.png`, construit dans le simulateur : Home Router « Box-Collège » 192.168.1.1 (DHCP de .23 à .72, son Wi-Fi coupé), Server-PT « Serveur-Collège » 192.168.1.10 sur GigabitEthernet 1, AccessPoint-PT « Borne-Cour » sur GigabitEthernet 2 (SSID « Default »), SBC-PT « Carte-Jardin » 192.168.1.50 fixe en Wi-Fi, Tablet PC-PT « Tablette-Classe » en DHCP (192.168.1.23). Pings vérifiés depuis la tablette : vers la carte et vers le serveur, 4 / 4. Activité 4, séance 3. | CC0 (montage original) ; Packet Tracer est un logiciel et une marque de Cisco | ~60 Ko |

## Document du QCM, dessiné pour le téléphone (28/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_table_mesures_jardin.svg` | Six lignes de la table « mesures_jardin » (id, heure, capteur, humidité, arrosage) et la règle du seuil de 40 % — sans la raison écrite à côté de chaque arrosage. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_4e_C4.1.json`, lui-même LU par `documents_qcm.py` dans `Images/table_donnees_jardin.svg` et dans la séquence. | CC0, comme les images du dépôt | QCM, q9, q11, q12, q13 |
| `Images/doc_pieces_energie_jardin.svg` | Ce qu'on observe sur le panneau (18 V au soleil, 0 V dans le noir), la batterie et la pompe (12 V) — sans leur fonction. Valeurs ordinaires d'un petit système solaire en 12 V, données simulées. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_4e_C4.1.json` (22/12/2026). | CC0, comme les images du dépôt | QCM, q1, q5 |

## Le jardin en 3D, quand la terre sèche (04/12/2026, Blender)

Décision de Pascal du 04/12/2026 (« 1 et 2 OUI » : le jardin connecté, prochain objet en 3D, après la station de 3e et
le lampadaire de 5e). **Création originale**, engendrée par script : `_generation/film_jardin/generer.py` construit le
jardin de zéro dans **Blender 5.1.1** (moteur **Cycles**, sur la carte graphique du poste de Pascal, dans un Blender
lancé en arrière-plan), avec l'outillage commun `_ressources-communes/blender-atelier/` ; `habiller.py` pose la loupe et
les pastilles (`composer.py`, Pillow, ffmpeg) ; `assembler.sh` (ffmpeg) tire les fichiers légers. Aucun fichier
`.blend`, aucun modèle, aucune texture ni image venus d'ailleurs ; aucun son. Auteur : écosystème Pascal/Claude (Fable),
licence du dépôt **CC BY-NC-SA 4.0** (règle d'or n°321). Blender (GPL) n'est pas dans le dépôt.

Les mots de la légende sont ceux du schéma des deux chaînes (`Images/chaines_jardin_connecte.svg`, n°348), sauf le
boîtier, absent du schéma, qui garde le nom que lui donne la séquence (« le boîtier de la carte ») ; la séquence n'a pas
de figure « pièce par pièce » : les numéros naissent avec le film, et la légende sous le film les donne. Les
couleurs qui portent un sens sont celles du schéma (n°120) : la tête des capteurs `#61dafb` (acquérir), les ondes et le
voyant du module Wi-Fi `#81fba1` (communiquer), l'étiquette de la batterie `#ffd66b` (stocker) ; le cadre du panneau
est orange `#ffb454`, la couleur de la chaîne d'énergie ; les autres couleurs (le soleil, l'eau, les voyants) sont
celles des objets, sans code. Le film suit la
situation de la séquence : trois bacs, un capteur par bac, une pompe alimentée par un panneau solaire, une électrovanne,
une carte reliée au Wi-Fi. C'est un **modèle simplifié, pas une photo** : le soleil, ses rayons, les ondes du Wi-Fi et
l'eau dans les tuyaux sont dessinés ; quelques minutes d'arrosage passent en quelques secondes ; une seule électrovanne
pour les trois bacs (la « vanne commune » du schéma) ; la page l'écrit.

| Fichier | Ce que c'est |
|---|---|
| `Films/jardin_entier_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/jardin_entier_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/jardin_entier_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : dans trois bacs, un capteur mesure l'humidité de la terre ; seul le bac C est sous le seuil ; un relais claque et l'électrovanne de C s'ouvre, un autre relais lance la pompe ; l'eau bute devant A et devant B, elle passe vers C, et les plants se redressent ; puis la pompe s'arrête et l'électrovanne se referme ; au-dessus, le panneau solaire charge la batterie. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/jardin_entier/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : lieu « Abandoned Tank Farm 02 », bois « Wood 027 », herbe « Grass 004 », terre « Sandstone Cracks » (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Victoria » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |
| `Films/jardin_2d_narre.mp4` · `.webm` · `.fr.vtt` ; `Images/jardin_2d.jpg` (affiche = dernière image, n°176) | Le même film dessiné en 2D, 28,7 s, 960 × 676, 30 images/s, la même voix et les mêmes sous-titres ; numéros touchables (n°392) | Dessin original de ce dépôt avec Manim Community (licence MIT), script `_generation/film_jardin_2d/jardin_manim.py` ; voix : les prises ci-dessus | Image CC0 de ce dépôt ; voix CC BY 4.0 (SIWIS). Prises validées par Pascal le 20/12/2026. |
| `Images/jardin_3d.jpg` | l'ancienne affiche (Blender 5.1.1, 04/12/2026), JPEG, 78,7 Ko : 4e_C6.1 la montre encore, à côté de son algorigramme. Le film dont elle vient a quitté le site le 24/12/2026, remplacé par le film réaliste ci-dessus ; ses scripts restent (`_generation/film_jardin/`) | Création originale de ce dépôt | CC0 |

- **À l'écran** : activité 1, après la fiche de l'activité et avant sa consigne. L'élève lance le film ; il se joue une
  fois et s'arrête sur l'image complète (n°175, n°176). Rien n'est demandé avant « Lancer » (`preload="none"`). Sa
  description ne nomme aucune fonction ni aucune forme d'énergie : c'est l'activité.
- **À l'impression** : le bloc est caché ; le schéma des deux chaînes suffit (la séquence garde ses trois pages).
- **Non vérifié** : la lecture du film sur les postes du collège, sous Safari et sur tablette (seul Chromium a tourné) ;
  sa clarté pour un élève.

**Les captures de comparaison** de la PR, dans `_generation/film_jardin/captures/` : `avant-390-activite1.png`
(l'activité 1 telle que `main` l'affichait) et `apres-390-activite1.png` (la même zone, avec le bloc du film), à 390 px.
Captures du navigateur de ce lot (Chromium), 04/12/2026, 256 couleurs, CC0. Aucune page élève ne les affiche.

## Abaque des procédés (20/12/2026)

| Fichier | Ce qu'il montre | Origine | Licence | Où |
|---|---|---|---|---|
| `Images/abaque_procedes_jardin.svg` | L'abaque forme × nombre de pièces → découpe laser, impression 3D, injection ; puis les quatre indices dessinés (couches, ligne de joint et nervures, bords brunis, trou net). | Dessin original, SVG écrit à la main, palette du site. Suite de l'audit externe du Thème 2. | CC0 | Activité 5, aide de niveau 1 |

## Captures partagées (22/12/2026, règle n°394)

La méthode Packet Tracer de la page reprend, par lien, des captures de 4e_C4.7 et 5e_C4.7 (dossiers `Images/` de ces séquences, © Cisco Systems, Inc.). La légende dit que les adresses sont celles d'un autre réseau. Le cadre jaune est posé par la page, pas dans le fichier.

| Fichier | Type | Usage | Licence |
|---|---|---|---|
| `../../5e/5e_C4.7/Images/pt_onglets_appareil_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2 : les onglets d'un appareil ; sans retouche ; sans arrière-plan : fenêtre de réglage du logiciel, pas le réseau dessiné (n°389, point 2) | méthode guidée de la page | interface © Cisco Systems, Inc. |
| `../../4e/4e_C4.7/Images/pt_ping_capteur_50_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2 : un ping réussi vers 192.168.20.50 ; sans retouche ; sans arrière-plan : fenêtre de réglage du logiciel, pas le réseau dessiné (n°389, point 2) | méthode guidée de la page | interface © Cisco Systems, Inc. |
| `../../4e/4e_C4.7/Images/pt_panne_mauvaise_rue_packet_tracer.png` | **Capture d'écran réelle**, Cisco Packet Tracer 8.2 : un ping sans réponse ; sans retouche ; sans arrière-plan : fenêtre de réglage du logiciel, pas le réseau dessiné (n°389, point 2) | méthode guidée de la page | interface © Cisco Systems, Inc. |

## 28/12/2026 : Illustration narrative du jardin connecté (Sentinelle)

- `Images/situation_jardin_connecte_brooklyn.png` : illustration originale IA, 1536 × 1024, SHA256 `ab5f695ee8a85845cbb7e46d8a4a2cf807f77f325cd71a5c9a8bffe66acc2d1b`. Trois bacs au lieu d'un seul cadrage dominant, trois sondes et trois électrovannes visibles, cuve, pompe, panneau photovoltaïque et coffret ; personnages fictifs et matériel de classe. Câbles séparés des tuyaux; collecteur sous couvercle, connexions internes volontairement non représentées. Ce n'est ni une observation réelle ni un plan de montage. Aucun seuil, état de commande ou résultat fourni. L'original Canva reste dans le dépôt intact.
- Référence de décor : [Sunshine Community Garden, Bushwick, Brooklyn, CastIronSeasoner, 28 juin 2026](https://commons.wikimedia.org/wiki/File:Sunshine_Community_Garden,_Bushwick,_Brooklyn,_June_2026.jpg), CC BY 4.0, fichier photographique consulté SHA256 `1348348d37f8f40c96717d4d31efe2366310738cefe03b414ef67925812a4140`. Aucun fichier photo republié ; composition fictive. Continuité du jardin de la séquence 4e C7.1-C7.3 (#1846), mais le récit actuel stipule trois bacs connectés.
- Mandat de Pascal du 27/12 à 20 h 40 : validation des prochaines images, sans modification des voix, films, autres ressources ou exercices. Publication de l'illustration seule. Les droits de la référence ne sont pas assimilés à ceux du nouveau fichier.


## 29/12/2026 — Ancrage du jardin connecté (thème 2 : Martinique)

- Illustration originale IA (ChatGPT), fichier `Images/situation_jardin_connecte_martinique.jpg`, JPEG 1536 × 1024, SHA256 `e06b997b23fb5f6256b67bdd7c1f2cc7f7bf6c0507d131c92701e5427b9745b6`. Trois bacs, trois sondes et trois électrovannes, cuve fermée, une pompe et son tuyau, panneau photovoltaïque, coffret de commande fermé, collecteur sous couvercle ; pas de câblage certifié ni mesure révélée. Deux élèves et leur enseignante fictifs, aucun appareil personnel. Décor inspiré de la [photographie officielle extérieure du collège de Sainte-Luce, 2015](https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), consultée ; aucun jardin réel revendiqué, photographie non republiée. L'original de Brooklyn reste inchangé dans le volet de comparaison facultatif et la référence CC BY 4.0 de CastIronSeasoner est maintenue.
- Règle de Pascal du 29/12 : action T1 Chine, T2 Martinique, T3 New York. Le titre et la situation déclenchante du T2 sont corrigés ; aucun modèle, mesure, programme, exercice, QCM, synthèse, film, voix ou autre séquence modifié.


## 29/12/2026 — Précision scientifique du document de lecture

`Images/abaque_procedes_jardin.svg` (Activité 5, aide de niveau 1) : L'abaque de l'aide 1 affirmait qu'une plaque plate se découpe au laser quelle que soit la quantité et présentait ses zones comme des choix déterministes. Or le procédé dépend aussi de la matière, de l'épaisseur, des capacités machine, de la géométrie exacte et des coûts ; un bord brun n'est qu'un indice possible et non un signe universel. Le dessin conserve ses zones et exemples de quantités, ajoute leurs limites, remplace les formulations absolues par des repères indicatifs. Le matériau et l'épaisseur compatibles sont requis, les coûts comptent et les indices sont à confronter à la pièce. Les deux aides existantes et l'alt sont harmonisés ; les formulations des questions, barèmes, réponses attendues et corrections restent inchangés.

[Trotec, documentation officielle de découpe des métaux](https://www.troteclaser.com/en/resources/faqs/laser-processing-metal) : compatibilité liée notamment au matériau, à l'épaisseur et à la qualité de coupe. [Protolabs, comparaison des coûts injection / impression 3D](https://www.protolabs.com/en-gb/resources/design-tips/comparing-cost-between-injection-moulding-and-3d-printing/) : coûts dépendant notamment de la quantité, du matériau et de la géométrie. Ces sources de fabricants documentent les limites du modèle sans transformer les zones pédagogiques en seuils industriels.

Même fichier SVG original, dessin dérivé du dépôt, licence CC0 conservée ; URL inchangée. Aucun autre média modifié.

Version de lecture abaque_procedes_jardin_lecture_premium.svg : correction ciblée détaillée dans le rapport du 29 décembre ; original abaque_procedes_jardin.svg intact, mêmes droits.

### 29/12/2026 — Documents de lecture modernisés, boucle 11

Originaux conservés ; nouveaux SVG en dérivation indépendante, sans modifier le générateur. Auteur de la mise en page : Sentinelle du Continuum ; crédits et licences d’origine conservés.

| Nouveau SVG | Document original et source | Usage / changement | Licence |
|---|---|---|---|
| `Images/doc_pieces_energie_jardin_lecture_b11.svg` | `Images/doc_pieces_energie_jardin.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | Observations jour/nuit et entrée/sortie isolées dans trois fiches, sans attribuer une fonction énergie. | CC0 |
| `Images/doc_table_mesures_jardin_lecture_b11.svg` | `Images/doc_table_mesures_jardin.svg` (dépôt Pascal, documents_qcm.py + _outils/document_qcm.py) | L’heure et le capteur occupent enfin deux cases distinctes ; humidité et action gardent une colonne propre. | CC0 |
