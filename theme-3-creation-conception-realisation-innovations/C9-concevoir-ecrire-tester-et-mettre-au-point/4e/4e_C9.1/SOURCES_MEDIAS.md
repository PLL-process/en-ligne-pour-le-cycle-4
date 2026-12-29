# Sources des médias — Lot 4e_C9 « Le jardin connecté se programme »

Tous les médias de ce lot sont des **créations originales** réalisées pour le projet
(SVG écrits à la main). Aucune image extraite d'un manuel, de Google Images ou d'un
site tiers. Aucun hotlinking. **Les planches sont des schémas**, et elles ne se présentent jamais
comme des captures (règle d'or n°94 — on ne fait pas passer une reconstitution pour une capture) ;
**les douze captures d'écran de l'encart des gestes** sont décrites à la fin de ce fichier.

| Fichier | Type | Source / auteur | Licence | Rôle pédagogique (image à LIRE) | Poids |
|---|---|---|---|---|---|
| `Images/chaines_jardin_programme.svg` | SVG original, produit par `_outils/regenerer_chaines_energie.py` (figure `jardin_programme`, source draw.io dans `_generation/chaines_energie/`) | Création Fable pour ce projet | CC0 (domaine public) | Image-objet : les deux chaînes selon la convention du dépôt (info en haut, énergie en bas, ordre qui descend) et la règle n°310 — fonctions dans les blocs, composants dessous, énergies sur les flèches ; la flèche d'ORDRE arrive sur DISTRIBUER (le **relais**) ; TRANSMETTRE absent, en pointillés ; circuit d'eau à part. Act. 1 et QCM (q. illustrée). Remplace `chaines_jardin_connecte.svg`, dessiné à la main (29/10/2026) | ~36 Ko |
| `Images/algorigramme_arrosage.svg` | SVG original | Création Fable pour ce projet | CC0 | Image-objet : algorigramme normalisé à cinq blocs numérotés, avec la bulle de commentaire sur le ET et la boucle sans bloc FIN — act. 2 et QCM (q. illustrée) | ~7 Ko |
| `Images/jeu_de_tests_anatomie.svg` | SVG original | Création Fable pour ce projet | CC0 | Image-objet : les quatre familles d'essais placées sur la droite de l'humidité, le tableau attendu/observé, et l'avertissement sur le cas absurde — act. 4 et QCM (q. illustrée) | ~8 Ko |
| `Images/hysteresis_chronogramme.svg` | SVG original | Création Fable pour ce projet | CC0 | Image-objet : **la figure centrale du lot** — la même mesure d'humidité traitée à un seuil (six basculements pendant le tremblement, puis celui du sol sec) puis à deux seuils (un seul, sous 35), avec la bande morte tramée — act. 5 et QCM (q. illustrée) | ~8 Ko |

Autres fichiers non graphiques du lot :

| Fichier | Nature | Licence |
|---|---|---|
| `tests_4e_C9.mjs` | Suite de tests Playwright du lot (création originale) | CC0 |
| Trace d'exécution de l'activité 5 | **Données SIMULÉES**, écrites pour l'exercice et signalées comme telles dans la page (« trace enregistrée ») | CC0 |
| Banc d'essai du jardin (JavaScript intégré à la séquence) | Création originale ; le « tremblement » est une suite de valeurs **figée dans le code**, non un tirage aléatoire, pour que la comparaison entre les deux règles soit reproductible | CC0 |

## Notes de conformité

- chaque image est un **document à lire** — aucune image décorative ;
- **lisibilité en niveaux de gris** : l'information ne repose jamais sur la seule
  couleur. Sur le chronogramme, la bande morte est **tramée** en plus d'être
  colorée, les deux états de la pompe sont **écrits** (ON / OFF), et les six
  basculements sont **comptés en toutes lettres** dans la légende (règle n°119) ;
- **textes alternatifs** : `alt` long dans la page (plus de 120 caractères chacun,
  vérifié par la suite de tests) + `<title>` et `<desc>` internes à chaque SVG, et
  une **description dépliable** sous chaque figure (règle n°117). Toutes les images
  s'agrandissent à la loupe (règle n°92) ;
- **aucune donnée personnelle**, aucun identifiant, aucun nom de compte ;
- **l'éditeur Vittascience** s'ouvre par un lien, dans un nouvel onglet, sur `fr.vittascience.com` (le site refuse d'être encadré) :
  c'est le seul élément du lot qui demande une connexion, et un repli hors-ligne
  complet est prévu (le banc d'essai fonctionne sans réseau) ;
- **valeurs pédagogiques** : le seuil de 40 % d'humidité, la plage 6 h - 10 h et les
  seuils 35/45 sont des **valeurs de départ proposées par le professeur**, dites
  comme telles dans la situation déclenchante. Ce ne sont pas des données
  agronomiques : la séquence le précise, et l'activité 6 demande justement de
  justifier un choix de seuils plutôt que de le recopier (règle n°111).

## L'animation « la pompe qui s'affole » et sa voix — 30/10/2026

L'animation de l'activité 5 b) (bloc `#pompe-pas-a-pas`) n'est pas une image : son algorigramme et son chronogramme sont
**dessinés dans la page** par le moteur du lot (`_generation/moteur_algorigramme/`, création originale, CC0) d'après les
déclarations de la séquence. Ses valeurs : la trace de l'activité 5 (données simulées, voir plus haut), puis trois mesures
**ajoutées pour l'animation** (38, 36, 34 %, de 10:32:22 à 10:32:42), simulées de la même façon, qui montrent le sol qui sèche
vraiment. `Images/hysteresis_chronogramme.svg` reste en place : dans un volet sous l'animation (c'est lui qui s'imprime) et au QCM.

| Fichier | Ce que c'est |
|---|---|
| `Audio/pompe_etape1.ogg` · `.mp3` | Étape 1 : voix de synthèse, Opus mono 32 kb/s (39.4 Ko) et MP3 mono 48 kb/s de secours (57.6 Ko) |
| `Audio/pompe_etape2.ogg` · `.mp3` | Étape 2 : voix de synthèse, Opus mono 32 kb/s (44.8 Ko) et MP3 mono 48 kb/s de secours (66.7 Ko) |
| `Audio/pompe_etape3.ogg` · `.mp3` | Étape 3 : voix de synthèse, Opus mono 32 kb/s (40.6 Ko) et MP3 mono 48 kb/s de secours (59.4 Ko) |
| `Audio/pompe_etape4.ogg` · `.mp3` | Étape 4 : voix de synthèse, Opus mono 32 kb/s (48.5 Ko) et MP3 mono 48 kb/s de secours (71.0 Ko) |
| `Audio/pompe_etape5.ogg` · `.mp3` | Étape 5 : voix de synthèse, Opus mono 32 kb/s (46.3 Ko) et MP3 mono 48 kb/s de secours (68.3 Ko) |
| `Audio/pompe_etape6.ogg` · `.mp3` | Étape 6 : voix de synthèse, Opus mono 32 kb/s (30.5 Ko) et MP3 mono 48 kb/s de secours (44.2 Ko) |
| `Audio/pompe_etape7.ogg` · `.mp3` | Étape 7 : voix de synthèse, Opus mono 32 kb/s (34.7 Ko) et MP3 mono 48 kb/s de secours (50.7 Ko) |
| `Audio/pompe_etape8.ogg` · `.mp3` | Étape 8 : voix de synthèse, Opus mono 32 kb/s (25.3 Ko) et MP3 mono 48 kb/s de secours (36.6 Ko) |
| `Audio/pompe_etape9.ogg` · `.mp3` | Étape 9 : voix de synthèse, Opus mono 32 kb/s (34.4 Ko) et MP3 mono 48 kb/s de secours (49.9 Ko) — nouvelle prise du 31/10/2026 : la phrase renvoie à l'atelier du programme |

- **Moteur** : Piper (`piper-tts` 1.8.0), sous GPL-3. Il n'est pas dans le dépôt, et un fichier audio qu'il produit n'est pas une œuvre dérivée du moteur.
- **Modèle** : `fr_FR-siwis-medium`, la voix des quatre autres animations (vélo-cargo, trois principes, jardin de 4e_C8.1), entraînée sur la
  base **SIWIS** de l'Université d'Édimbourg (datashare.is.ed.ac.uk/handle/10283/2353) ; même fichier de modèle, empreinte vérifiée par
  le générateur (`_generation/voix_pompe/voix.json`).
- **Licence** : **CC BY 4.0**. **Attribution exigée** : « Voix de synthèse Piper « fr_FR-siwis-medium », entraînée sur la base SIWIS
  (Université d'Édimbourg), CC BY 4.0. » Elle figure ici, dans `voix.json` et, en version courte (« Voix de synthèse : SIWIS (CC BY 4.0) »),
  sous l'animation.
- **Chaîne audio** : celle des autres animations (silences coupés à −45 dB, −16 LUFS, crête −1,5 dB, mono), plus, depuis le 08/11/2026,
  une marge de silence remise après la coupe (200 ms devant, 300 ms derrière). **Vitesse 1.15** depuis le 08/11/2026 (décision de Pascal).
- **Texte envoyé à la voix** : celui de la page, sauf les signes =, < et >, que la phonétisation automatique saute : ils sont dits
  « égale », « inférieur à », « supérieur à » (étapes 2, 4 et 5). Détail dans `_generation/voix_pompe/phrases.json`.
- **Les neuf prises ont été refaites le 08/11/2026 (vitesse 1.15, marges) : NON ÉCOUTÉES**, à faire écouter à Pascal (`voix.json`, clé
  `prises`). Les prises de 1.0 des étapes 1 à 8 avaient été validées par Pascal le 31/10/2026 (« la bande sonore est bonne ») ; l'étape 9
  du 31/10/2026 ne l'avait pas été.

## L'atelier du programme (activité 5 c et d) — 31/10/2026

Ni image ni son : les blocs, le Python, la console et le chronogramme de l'atelier sont **écrits et dessinés dans la page**
par son script (création originale, CC0), d'après le programme que l'élève construit. Les blocs reprennent les **couleurs des
catégories** de l'éditeur Vittascience (Variables, Logique, et le jaune des blocs « afficher » pour les actions) : une couleur
n'est pas une œuvre, et aucune capture ni aucun élément graphique de Vittascience n'est recopié. Ses deux essais :
**le tremblement**, la suite figée du banc d'essai (une seule source dans le code), et **une vraie matinée**, simulée et figée
(sol de départ 44 %, −1 point par mesure, +2 quand la pompe arrose, 60 % au plus, tremblement figé de −2 à +2 points) :
des données **simulées**, comme la trace de l'activité 5, dites telles dans le code.
  Reproductibilité à l'octet : non (Piper tire du bruit à chaque prise).

## Captures d'écran des gestes de Vittascience (05/10/2026)

L'encart « Avant de commencer (échauffement) » porte douze captures. **Il se fait sans compte, et l'éditeur reste en mode mixte** : la
séance 2 va des blocs au Python, et le programme de l'activité 3 revient en blocs à la réouverture (mesuré le 05/10/2026). Aucune capture
ne montre une session connectée. Les captures de Vittascience ont été prises dans un **profil de navigateur temporaire, neuf et jamais
connecté** : aucun identifiant, aucun mot de passe enregistré, aucune extension. Les captures de l'Explorateur sont des **fenêtres seules**,
sans nom de compte Windows, sans autre fichier (`PROTOCOLE_CAPTURES_GESTES.md`). Les noms `4e-JARDIN-DUPONT` et `4E3` sont des **exemples**,
dits comme tels dans les légendes. Il n'y a pas de capture du menu « Ouvrir avec » ni du Bloc-notes : ce lot ne les utilise pas.

| Fichier | Nature | Origine | Licence | Usage | Poids |
|---|---|---|---|---|---|
| `Images/geste_vitta_1_ouvrir_bouton.png` | **Capture d'écran réelle** (règle n°94) | La séquence 4e_C9.1 elle-même (servie en local), Chrome 154 piloté par Playwright, profil temporaire neuf, échelle 1, 05/10/2026 — fenêtre de 1400 × 875, non recadrée | CC0 | Geste 1 — Ouvrir : le bouton de l'activité 3, avec la consigne « Nomme ton projet… » | 40 Ko |
| `Images/geste_vitta_1c_ouvrir_editeur.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 piloté par Playwright, **profil temporaire neuf**, **sans compte**, mode mixte, thème sombre, échelle 1, poste de Pascal, 05/10/2026 | CC0 | Geste 1 — Ouvrir : l'éditeur en mode mixte, avec le bloc « afficher Bonjour » | 29 Ko |
| `Images/geste_vitta_2_nommer_fenetre.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 piloté par Playwright, **profil temporaire neuf**, **sans compte**, mode mixte, thème sombre, échelle 1, poste de Pascal, 05/10/2026 | CC0 | Geste 2 — Nommer : la fenêtre « Modifier les informations du projet » | 34 Ko |
| `Images/geste_vitta_2b_nommer_resultat.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 piloté par Playwright, **profil temporaire neuf**, **sans compte**, mode mixte, thème sombre, échelle 1, poste de Pascal, 05/10/2026 | CC0 | Geste 2 — Nommer : le nom du projet en haut à gauche | 29 Ko |
| `Images/geste_vitta_3_retrouver_ouvrir.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 piloté par Playwright, **profil temporaire neuf**, **sans compte**, mode mixte, thème sombre, échelle 1, poste de Pascal, 05/10/2026 | CC0 | Geste 3 — Retrouver : « Ouvrir un projet », onglet « Depuis votre appareil » | 33 Ko |
| `Images/geste_vitta_3b_retrouver_confirmer.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 piloté par Playwright, **profil temporaire neuf**, **sans compte**, mode mixte, thème sombre, échelle 1, poste de Pascal, 05/10/2026 — l'avertissement « Est-ce que vous êtes sûr de vouloir importer ce fichier… ? » vu après le choix du fichier | CC0 | Geste 3 — Retrouver : la confirmation, boutons Oui et Non | 33 Ko |
| `Images/geste_vitta_3c_retrouver_resultat.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 piloté par Playwright, **profil temporaire neuf**, **sans compte**, mode mixte, thème sombre, échelle 1, poste de Pascal, 05/10/2026 — le fichier est celui téléchargé au geste 4 (4e-JARDIN-DUPONT_202695_3431.py), choisi par le pilote de test ; programme de l'activité 3, exécuté, console POMPE ON | CC0 | Geste 3 — Retrouver : le programme revenu en blocs et en Python, avec son nom | 44 Ko |
| `Images/geste_vitta_4_sortir_telecharger.png` | **Capture d'écran réelle** (règle n°94) | Vittascience (page seule), Chrome 154 piloté par Playwright, **profil temporaire neuf**, **sans compte**, mode mixte, thème sombre, échelle 1, poste de Pascal, 05/10/2026 — fenêtre « Sauvegarder le projet » **sans compte** : « Je me connecte », « Je m'inscris ! », puis « Télécharger » | CC0 | Geste 4 — Sortir : la disquette, puis le bouton Télécharger | 32 Ko |
| `Images/geste_vitta_4b_sortir_telechargements.png` | **Capture d'écran réelle** (règle n°94) | Explorateur de fichiers Windows (fenêtre seule, rétrécie à une ligne), poste de Pascal, 05/10/2026 — recadrée de 8 px sur chaque bord (bord transparent de la fenêtre) ; la fenêtre est rétrécie pour que le fil d'Ariane se replie et qu'aucun autre élément ne soit montré | CC0 | Geste 4 — Sortir : le fichier .py dans Téléchargements | 51 Ko |
| `Images/geste_vitta_4c_sortir_nouveau_dossier.png` | **Capture d'écran réelle** (règle n°94) | **Reprise octet pour octet** de `4e_C6.2/Images/geste_vitta_4c_sortir_nouveau_dossier.png` (Explorateur de fichiers, fenêtre seule, rétrécie à une ligne, poste de Pascal, 04/10/2026) : aucun nom de fichier ni de classe visible | CC0 | Geste 4 — Sortir : Documents, nouveau dossier à renommer | 48 Ko |
| `Images/geste_vitta_4d_sortir_nom_de_classe.png` | **Capture d'écran réelle** (règle n°94) | **Reprise octet pour octet** de `4e_C6.2/Images/geste_vitta_4d_sortir_nom_de_classe.png` (même fenêtre, 04/10/2026) : le nom de classe 4E3 saisi | CC0 | Geste 4 — Sortir : le nom 4E3 saisi | 46 Ko |
| `Images/geste_vitta_4e_sortir_resultat.png` | **Capture d'écran réelle** (règle n°94) | Explorateur de fichiers Windows (fenêtre seule, rétrécie à une ligne), poste de Pascal, 05/10/2026 — recadrée de 8 px sur chaque bord (bord transparent de la fenêtre) ; le fil d'Ariane se replie en « Documents › 4E3 » | CC0 | Geste 4 — Sortir : Documents › 4E3 contient le fichier | 51 Ko |

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_jardin_new_york.png` | Le jardin connecté d'une école de Brooklyn : un bac en bois avec des plants de tomates, la sonde d'humidité reliée à un boîtier gris sur un piquet, une petite cuve avec sa pompe et son goutte-à-goutte ; immeubles de briques et tours au fond. PNG 1 536 × 1 024, 2.8 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a small connected school vegetable garden in a Brooklyn, New York school courtyard: a raised wooden planter box with young tomato plants, a soil moisture sensor probe pushed into the soil with a thin cable running to a small grey weatherproof control box with one small LED on a short post, a small water tank with a small pump and a drip irrigation line, red brick school building and city towers behind, overcast daylight, no people, no text, no logos, the whole planter visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

## Captures d'écran de l'éditeur Python intégré (05/11/2026)

L'encart « les quatre gestes de l'éditeur Python » remplace celui de Vittascience (demande de Pascal du 04/11/2026). Ses cinq captures de l'éditeur sont refaites par `_ressources-communes/editeur-python/captures_gestes.mjs` (`node _ressources-communes/editeur-python/captures_gestes.mjs 4e_C9.1`) : aucune session, aucun compte, aucune donnée d'élève. Le code de départ de l'exercice étant la réponse à écrire, la capture montre un petit programme d'essai, dit comme tel dans la légende : l'échauffement ne donne pas la solution. Sur ce poste, la police n'a pas le pictogramme ⏹ : le bouton s'affiche « ■ Arrêter ».

Les captures de l'Explorateur de fichiers (`geste_vitta_4b`, `4c`, `4d`, `4e`) sont **reprises telles quelles** au geste 3 (Sortir), avec une légende qui dit que leur nom de fichier, aux chiffres ajoutés, vient de Vittascience. La fenêtre « Ouvrir » de Windows du geste 4 n'a pas de capture : le geste est décrit en mots. Les captures de Vittascience ne sont plus affichées par la page : gardées sur le disque, à trancher (`controle_medias.py` les compte parmi les images qu'aucune page n'affiche).

| Fichier | Nature | Origine | Licence | Usage | Poids |
|---|---|---|---|---|---|
| `Images/geste_editeur_1_ecrire.png` | **Capture d'écran réelle** (règle n°94) | La séquence 4e_C9.1 elle-même (servie en `file://`), l'activité 3, avec un programme d'essai de trois lignes (le code de départ est la décision à écrire) ; Chromium sans écran piloté par Playwright 1.63, thème sombre de la page, 1280 px de large, échelle 1, sauvegarde locale vidée, réseau coupé, 05/11/2026 — capture du seul bloc de l'éditeur (844 × 606) | CC0 | Geste 1 — Écrire et exécuter : l'éditeur avant ▶ | 104 Ko |
| `Images/geste_editeur_1b_executer.png` | **Capture d'écran réelle** (règle n°94) | La séquence 4e_C9.1 elle-même (servie en `file://`), l'activité 3, avec un programme d'essai de trois lignes (le code de départ est la décision à écrire) ; Chromium sans écran piloté par Playwright 1.63, thème sombre de la page, 1280 px de large, échelle 1, sauvegarde locale vidée, réseau coupé, 05/11/2026 — capture du seul bloc de l'éditeur (844 × 610) | CC0 | Geste 1 — après ▶ Exécuter : la console et « ✔ Terminé » | 109 Ko |
| `Images/geste_editeur_2_nommer.png` | **Capture d'écran réelle** (règle n°94) | La séquence 4e_C9.1 elle-même (servie en `file://`), l'activité 3, avec un programme d'essai de trois lignes (le code de départ est la décision à écrire) ; Chromium sans écran piloté par Playwright 1.63, thème sombre de la page, 1280 px de large, échelle 1, sauvegarde locale vidée, réseau coupé, 05/11/2026 — capture du seul bloc de l'éditeur (811 × 45) | CC0 | Geste 2 — Nommer : le champ « Nom du fichier » (DUPONT est un exemple) | 12 Ko |
| `Images/geste_editeur_3_telecharger.png` | **Capture d'écran réelle** (règle n°94) | La séquence 4e_C9.1 elle-même (servie en `file://`), l'activité 3, avec un programme d'essai de trois lignes (le code de départ est la décision à écrire) ; Chromium sans écran piloté par Playwright 1.63, thème sombre de la page, 1280 px de large, échelle 1, sauvegarde locale vidée, réseau coupé, 05/11/2026 — capture du seul bloc de l'éditeur (844 × 632) | CC0 | Geste 3 — Sortir : le message après ⬇ Télécharger mon .py | 115 Ko |
| `Images/geste_editeur_4_retrouver.png` | **Capture d'écran réelle** (règle n°94) | La séquence 4e_C9.1 elle-même (servie en `file://`), l'activité 3, avec un programme d'essai de trois lignes (le code de départ est la décision à écrire) ; Chromium sans écran piloté par Playwright 1.63, thème sombre de la page, 1280 px de large, échelle 1, sauvegarde locale vidée, réseau coupé, 05/11/2026 — capture du seul bloc de l'éditeur (844 × 608) | CC0 | Geste 4 — Retrouver : le programme revenu après 📂 Ouvrir mon .py, sur une page sans sauvegarde | 112 Ko |

## Corrections montrées par l'outil lui-même (règle d'or n°332, 15/11/2026)

| Fichier | Nature | Provenance | Licence | Usage |
|---|---|---|---|---|
| `Images/correction_editeur_act3.png` | **Capture d'écran réelle** (règle n°94) | La page elle-même, son éditeur Python après ▶ Exécuter, Chromium piloté par Playwright, 1 280 px, échelle 1 — `_ressources-communes/editeur-python/captures_corrections.mjs`, 15/11/2026 | CC BY-NC-SA 4.0, comme la page | correction : le programme du jardin complet, la décision écrite, exécuté (activité 3) (~140 Ko) |
| `corriges_py/4e-JARDIN-correction.py` | Programme Python corrigé, écrit pour le lot | Création pour ce projet | CC BY-NC-SA 4.0 | téléchargé depuis la correction, ouvert dans l'éditeur avec 📂 (~1 Ko) |
| `Images/correction_editeur_act6.png` | **Capture d'écran réelle** (règle n°94) | La page elle-même, son éditeur Python après ▶ Exécuter, Chromium piloté par Playwright, 1 280 px, échelle 1 — `_ressources-communes/editeur-python/captures_corrections.mjs`, 15/11/2026 | CC BY-NC-SA 4.0, comme la page | correction : le programme du lampadaire exécuté sur la nuit simulée (activité 6) (~133 Ko) |
| `corriges_py/4e-LAMPADAIRE-correction.py` | Programme Python corrigé, écrit pour le lot | Création pour ce projet | CC BY-NC-SA 4.0 | téléchargé depuis la correction, ouvert dans l'éditeur avec 📂 (~1 Ko) |
| `corriges_py/4e-POMPE-correction.py` | Programme Python corrigé, écrit pour le lot | Création pour ce projet | CC BY-NC-SA 4.0 | le programme à deux seuils de l'activité 5, téléchargé depuis la correction (~1 Ko) |

## Document du QCM, dessiné pour le téléphone (27/11/2026, règle d'or n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_regle_essais_arrosage.svg` | La règle d'arrosage avec sa plage horaire, et le tableau des six essais (H, heure, ce que vise chacun) — sans ce que fait la pompe. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_4e_C9.1.json`, lui-même LU dans la séquence (pseudo-code de la correction de l'activité 2, tableau d'essais de l'activité 4) par `documents_qcm.py`. | CC0, comme les images du dépôt | QCM, q9, q21 |

## Essais prédits (05/12/2026)

Dessins originaux, écrits en code dans la page (aucun fichier image), par l'écosystème Pascal/Claude (Fable), sur l'audit ChatGPT du 04/12/2026 relu point par point. Licence du dépôt, **CC BY-NC-SA 4.0** (règle d'or n°321) ; moteur commun `_outils/essai_predit/`.

| Bloc | Ce que montre le dessin | Source |
|---|---|---|
| `#ep-jardin-memoire` | le chronogramme de deux journées imaginées pour l'essai (30 → 40 % et 50 → 40 %), les seuils 35 et 45 %, la bande « on ne change rien » et l'état de la pompe à chaque mesure | `_generation/essais_predits/ep-jardin-memoire.ep` |

## Essai prédit et labo SimuLab « La pince qui écrase » (Bonus, défi 4 — 05/12/2026)

Dessin isométrique écrit en code par l'écosystème Pascal/Claude (Fable), avec le moteur **SimuLab** (licence MIT,
© 2026 ecapri-dev, @0xKapri), versé dans `_outils/simulab/`. Une pince de principe (servomoteur, deux doigts à mousse,
un capteur de force sur un doigt), un œuf, et deux jauges : la force réelle et la force lue par le capteur. Ce n'est pas
une pince du commerce ; aucun modèle 3D, aucune image téléchargée, rien de repris de robotips.app. Polices JetBrains
Mono, Silkscreen, Caveat (SIL Open Font License). Licence du dépôt pour le dessin et le texte : **CC BY-NC-SA 4.0**
(règle d'or n°321) ; moteur commun des essais : `_outils/essai_predit/`.

| Fichier | Nature | Provenance | Licence | Usage |
|---|---|---|---|---|
| `#ep-pince` (Bonus, défi 4) | Essai prédit, trois essais : sans test, SEUIL = 5, SEUIL = 25 ; question écrite sur la garde | `_generation/essais_predits/ep-pince.ep` | CC BY-NC-SA 4.0 | la page |
| `Images/labo_pince_oeuf.html` | Page autonome engendrée (le dessin, piloté par l'essai) | `_outils/simulab/tools/build.mjs` depuis `_generation/simulab/pince/` (`model.js`, `demo.js`, `demo.json`) | CC BY-NC-SA 4.0 ; moteur MIT | cadre de l'essai (~421 Ko) |
| `Images/labo_pince_oeuf_complet.jpg` | Image fixe : la pince serre à 28 N, le capteur lit 20 N (le haut de sa plage), l'œuf est entier | `_outils/simulab/tools/image_fixe.mjs`, Chromium piloté par Playwright, 1 128 × 546 px, 05/12/2026 | CC BY-NC-SA 4.0 | le papier, et la page sans script (~98 Ko) |
| `Films/jardin_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/jardin_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/jardin_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : la terre du bac sèche ; la sonde renseigne la carte, qui commande un relais ; la lame du relais se ferme, la pompe pousse l'eau jusqu'au bac, puis la lame se relève et l'eau s'arrête. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/jardin/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : lieu « Abandoned Tank Farm 02 », bois « Wood 027 », herbe « Grass 004 », terre « Sandstone Cracks » (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Nicolas » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |
| `Images/jardin_3d_modele.js` (le modèle) ; `Images/jardin_3d_affiche.webp` · `jardin_3d_affiche_etroite.webp` (l'image fixe, large et étroite) | L'objet qu'on fait tourner, « 🔍 Explorer en 3D » : bac et plants, sonde plantée, carte et sa carte d'extension, relais et alimentation 12 V dans le coffret, pompe dans le réservoir, tuyau ; branchements vrais, à suivre au doigt | Création originale de ce dépôt : pièces dessinées en code (`_outils/objet3d/objets/jardin/objet.js`, `_outils/film_3d/pieces_vraies.js`, `_outils/film_3d/films/jardin/`), sans marque ni logo ; lumière calculée d'avance (`_outils/objet3d/realiste/`) ; vue three.js 0.187.0 (licence MIT, `_ressources-communes/objet3d/`) ; photographiés, CC0 : bois « Wood 027 » (ambientCG), terre « Sandstone Cracks » (Poly Haven) (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) | CC0, comme les images du dépôt |

Nombres du modèle (`_generation/simulab/pince/model.js`) :
- le capteur de force lit de 0,2 à 20 N : plage de mesure de la fiche du capteur FSR 402 (Interlink Electronics,
  fiche technique du FSR 400 Series, consultée le 05/12/2026) ; au-delà, le modèle répond 20 N (supposé : la lecture
  plafonne, elle ne redescend pas) ;
- un œuf de poule casse à 37,4 N en moyenne, de 22,6 à 51,8 N selon l'œuf (120 œufs mesurés : « Prediction of Eggshell
  Ultrastructure via Some Non-destructive and Destructive Measurements in Fayoumi Breed », *Asian-Australasian Journal
  of Animal Sciences*, 2015, 28(7), p. 993-998, en accès libre sur PubMed Central, PMC4478509, consulté le 05/12/2026) ;
  la page arrondit à 37 N, et à 23 et 52 N ;
- supposé, et dit dans la note du labo : à 5 N, la mousse tient l'œuf sans qu'il glisse ; l'œuf de l'essai est un œuf
  moyen, qui casse à 37 N ;
- repère de la page : tenir un paquet de 1 kg demande environ 10 N (1 kg × 9,8 N/kg).

## La voix des consignes (règle d'or n°379) — 05/12/2026

Les 17 boutons « 🔊 Écouter » de la séquence lisent 15 fichiers (les trois reprises partagent la même consigne) :
`voix/<id>.ogg` (Opus mono 32 kb/s) et `voix/<id>.mp3` (MP3 mono 48 kb/s, secours), 3,1 Mo en tout. L'identifiant est
l'empreinte du texte affiché : une consigne réécrite ne rejoue jamais une voix ancienne. Liste, texte affiché, texte dit
et état de chaque prise : `voix/consignes.json`.

- **Voix de synthèse Piper « fr_FR-siwis-medium », entraînée sur la base SIWIS (Université d'Édimbourg), CC BY 4.0.**
  Modèle original de rhasspy/piper-voices (md5 20e876e8…), celui que Pascal a choisi à l'oreille le 21/10/2026.
- Produite sur le poste de Pascal le 05/12/2026 par `_outils/voix_consignes/generer.py` (piper-tts 1.8.0, mêmes
  réglages et même chaîne audio que les animations : vitesse 1,15, silences coupés, -16 LUFS). Piper (GPL-3) et le
  modèle ne sont pas dans le dépôt.
- Le « dit » corrige la prononciation sans toucher au texte affiché (« petit a », « inférieur à », « pompe onne »,
  « newtons », les nombres en lettres).
- **État : validée à l'oreille** (les 15 prises, écoutées par Pascal le 05/12/2026 à 18 h 24 : « Enregistrements validés »).

## 28/12/2026 — Illustration de situation : jardin programmable (Sentinelle)

- `Images/situation_jardin_programmable_brooklyn.png` (1536 × 1024, SHA-256 `e456a21cf5641aeb51855cbc5cc914c590b018aac540b9129ebcfa16c99a0ef7`) : illustration originale générée par IA, scène fictive. Continuité du jardin connecté 4e C4.1-C4.9 ; gros plan pédagogique sur le bac, le capteur, le boîtier et la pompe. Pas de valeur de seuil, d'état de commande ou de solution révélés. Le trajet des fils de signal est distingué des conduites d'eau. Ce n'est pas un plan d'installation.
- Référence documentaire inspectée : [Sunshine Community Garden, Bushwick, Brooklyn, juin 2026](https://commons.wikimedia.org/wiki/File:Sunshine_Community_Garden,_Bushwick,_Brooklyn,_June_2026.jpg), CastIronSeasoner, CC BY 4.0 ; fichier de référence SHA-256 `1348348d37f8f40c96717d4d31efe2366310738cefe03b414ef67925812a4140`. Utilisée comme référence de décor, pas reproduite. La scène et l'établissement ne sont pas documentaires.
- `Images/synthese_jardin_new_york.png` reste intacte (SHA-256 `f15300dff96c1e60fc80eab33dd91b7c79bc2ee23cea8ec679cdf8f848eade4e`).


### 29 décembre 2026 — Documents de lecture modernisés, boucle 11

Les versions initiales sont conservées. Les variantes vectorielles de lecture sont originales (CC0), redessinées à partir des informations du schéma pédagogique du dépôt ; elles ne sont ni photographies ni preuves expérimentales. Les tracés et seuils sont des cas du modèle.

- `Images/jeu_de_tests_anatomie_lecture_b11.svg` : variante du document `jeu_de_tests_anatomie.svg` ; Échelle de 0 à 100 %, deux points frontière explicités et tableau à quatre colonnes avec un résultat à relever.
- `Images/algorigramme_arrosage_lecture_b11.svg` : variante du document `algorigramme_arrosage.svg` ; Algorigramme redessiné sur fond clair, décision ET unique, deux sorties distinctes et retour extérieur explicite.
- `Images/hysteresis_chronogramme_lecture_b11.svg` : variante du document `hysteresis_chronogramme.svg` ; Deux chronogrammes redessinés sur une seule série (les 17 points de la première courbe source), mêmes axes et transitions calculées.
