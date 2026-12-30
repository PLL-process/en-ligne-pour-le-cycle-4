# Sources et licences des médias — lot 5e_C1.1 à C1.6 (Chengdu)

## Principe (règle d'or n°1)

Aucune image de ce lot ne vient d'une recherche d'images, d'un scan, ni d'un site tiers. **Les
quatre schémas sont des SVG originaux**, écrits à la main pour cette séquence, placés sous **CC0**
(domaine public), et portant chacun un `<title>` et un `<desc>` accessibles — un lecteur d'écran
restitue l'intégralité du document, pas une étiquette.

Chaque image est un **document à lire**, pas une décoration : si on la retire, une information
disparaît de la séquence.

## Les quatre schémas

| Fichier | Ce qu'il donne à lire | `desc` |
|---|---|---|
| `Images/trois_principes_de_mesure.svg` | Les trois principes de mesure des poussières, chacun avec un schéma en trois étapes, une comparaison familière (le rayon de soleil, le sac d'aspirateur, la lampe derrière un rideau), son délai, sa précision, son prix et ce qu'il exige. Redessiné le 09/09/2026 pour des élèves de 5e ; la séquence en porte la version détaillée (cartes, tableau des chiffres, lecture du µg/m³). Sans lui, le QCM n'a pas de document. La synthèse élève ne l'imprime plus depuis le 29/10/2026 (format deux pages A4) : elle compare les trois principes en trois cases. | 1 387 car. |
| `Images/corrige_arborescence.svg` | **Corrigé** (règle n°43) : les quatorze entrées mal nommées à gauche, l'arborescence rangée à droite, et les quatre règles de nommage. | 1 384 car. |
| `Images/corrige_systeme_information.svg` | **Corrigé** : les quatre étages du système d'information, et pour chacun qui a le droit d'y écrire. | 1 360 car. |
| `Images/la_donnee_qui_designe.svg` | Trois publications : nommer l'agent, rapporter l'observation, proposer de tester l'hypothèse. Les barres reproduisent les sept valeurs à 7 h du CSV simulé. C'est le document central de la séance 5. | 1 476 car. |
| `Images/doc_trois_appareils.svg` | Document de QCM, à lire pour répondre (neutre, sans le verdict) : Trois appareils au choix. Dessiné par `_outils/document_qcm.py`, source `documents_qcm_5e_C1.1.json` | 21/12/2026 |
| `Images/doc_chaine_du_capteur.svg` | Document de QCM, à lire pour répondre (neutre, sans le verdict) : Du capteur de la cour à l'ENT. Dessiné par `_outils/document_qcm.py`, source `documents_qcm_5e_C1.1.json` | 21/12/2026 |
| `Images/doc_dossier_du_professeur.svg` | Document de QCM, à lire pour répondre (neutre, sans le verdict) : Le dossier du professeur. Dessiné par `_outils/document_qcm.py`, source `documents_qcm_5e_C1.1.json` | 21/12/2026 |
| `Images/doc_trois_publications.svg` | Document de QCM, à lire pour répondre (neutre, sans le verdict) : Trois publications du même pic. Dessiné par `_outils/document_qcm.py`, source `documents_qcm_5e_C1.1.json` | 21/12/2026 |

Auteur : **Fable**, agent de production du dépôt, pour ce lot. Licence **CC0 1.0**.
Aucune police externe n'est appelée : les schémas utilisent la pile système
(`Segoe UI, system-ui, sans-serif`), et la page fonctionne **entièrement hors ligne** (règle n°40).

## Les jeux de données

Tous **simulés**, et la séquence le dit à l'élève en toutes lettres. Ils sont **déterministes**
(règle n°48) : les valeurs sur lesquelles s'appuie un corrigé sont fixées, pas tirées au sort — un
corrigé qui dépendrait d'un tirage serait faux à la régénération suivante.

| Fichier | Contenu | Ce qui y est planté |
|---|---|---|
| `releves_air_chengdu_simules.csv` | 90 relevés horaires — 7 jours × 13 h, moins une ligne ; séparateur `;`, **virgule décimale** depuis le 12/09/2026 | les quatre anomalies, et le pic du mardi et jeudi 7 h |
| `principes_mesure_poussieres_simules.csv` | Les trois principes et leurs cinq critères | rien — ce sont des ordres de grandeur réalistes |
| `arborescence_actuelle_simulee.csv` | 14 entrées mal nommées | les six défauts de nommage travaillés en séance 3 |

**Aucune donnée réelle, aucune personne réelle.** L'agent d'entretien de la séquence est une
construction ; la fiche pédagogique prévient qu'un élève pourra malgré tout nommer une personne de
son collège, et ce qu'il faut en faire.

Les ordres de grandeur des trois principes de mesure (temps de réponse, incertitude, prix,
consommation) sont **plausibles et arrondis**, à usage pédagogique : ils permettent de comparer, ils
ne valent pas fiche technique.

## Les quinze captures de gestes

Les **captures de gestes** sont des captures d'écran réelles, prises sur le poste en suivant
l'encart « Avant de commencer (échauffement) » geste par geste (règles d'or n°94, 70, 121, 127,
75). Sept montrent LibreOffice Calc, sept les **boîtes de dialogue de Windows** — celles que
LibreOffice utilise par défaut, donc celles que l'élève verra —, une l'Explorateur de fichiers.
Toutes sont en **mode sombre**, le thème du poste : l'élève voit une seule interface d'un bout
à l'autre de l'encart.

Elles montrent le fichier de **ce lot**, `releves_air_chengdu_simules.csv`, et son classeur
`5E-AIR-DUPONT.ods` : treize des quinze portent ce nom, ou celui de la classe. Elles ne sont
donc pas reprises du lot pilote `4e_C1.1` — un élève de 5e doit voir un fichier de 5e.

Aucune retouche : le geste est désigné dans la légende, pas sur l'image ; seuls le cadrage,
la réduction à 1400 px de large et la quantification à 256 couleurs ont été appliqués. Le
cadrage suit deux règles, tenues image par image avant intégration : **aucune capture ne
montre le nom du compte** — les fenêtres ont été rétrécies jusqu'à ce que le fil d'Ariane se
replie en « … › Documents › 5E1 » — et **aucune ne montre le contenu du dossier Documents**
du poste : les deux vues qui l'ouvrent sont recadrées au bandeau du haut, fil d'Ariane et
barre d'outils, et les deux qui suivent la création du dossier n'affichent que la ligne de
ce dossier. Le volet de navigation, qui listait des dossiers personnels, est masqué partout.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/geste_tableur_1_ouvrir_import_csv.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 11/09/2026 | geste 1 Ouvrir — la boîte « Import de texte » pour `releves_air_chengdu_simules.csv`, Point-virgule seul coché, aperçu en cinq colonnes où pm25_ug_m3 montre 24,3 à la virgule (encart d'échauffement de la séquence) | CC0 | 126 Ko |
| `Images/geste_tableur_1b_ouvrir_resultat.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 11/09/2026 | geste 1 Ouvrir — résultat attendu : cinq colonnes A à E, et les valeurs alignées à droite, donc reconnues comme des nombres (encart d'échauffement de la séquence) | CC0 | 126 Ko |
| `Images/geste_tableur_1c_ouvrir_erreur_separateur.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 11/09/2026 | geste 1 Ouvrir — contre-exemple : séparateur Virgule, la ligne de titres tassée dans la colonne A et chaque relevé coupé en quatre au milieu de ses nombres (encart d'échauffement de la séquence) | CC0 | 133 Ko |
| `Images/geste_tableur_2_nommer_documents.png` | capture d'écran réelle, boîte de dialogue Windows 11 (fr), mode sombre, recadrée au bandeau du haut, 11/09/2026 | geste 2 Nommer — « Enregistrer sous » ouverte sur Documents : fil d'Ariane et barre d'outils seuls, aucun dossier du poste visible (encart d'échauffement de la séquence) | CC0 | 13 Ko |
| `Images/geste_tableur_2b_nommer_bouton_nouveau_dossier.png` | capture d'écran réelle, boîte de dialogue Windows 11 (fr), mode sombre, recadrée au bandeau du haut, 11/09/2026 | geste 2 Nommer — le bouton « Nouveau dossier » de la boîte Windows, surligné au survol, dans le même bandeau (encart d'échauffement de la séquence) | CC0 | 13 Ko |
| `Images/geste_tableur_2c_nommer_nom_du_dossier.png` | capture d'écran réelle, boîte de dialogue Windows 11 (fr), mode sombre, recadrée au bandeau du haut, 11/09/2026 | geste 2 Nommer — la ligne de saisie du nouveau dossier, 5E1 en cours de frappe, seule ligne de la liste affichée (encart d'échauffement de la séquence) | CC0 | 23 Ko |
| `Images/geste_tableur_2d_nommer_dossier_cree.png` | capture d'écran réelle, boîte de dialogue Windows 11 (fr), mode sombre, recadrée au bandeau du haut, 11/09/2026 | geste 2 Nommer — la même ligne après validation : 5E1 créé, type Dossier (encart d'échauffement de la séquence) | CC0 | 23 Ko |
| `Images/geste_tableur_2e_nommer_enregistrer_sous.png` | capture d'écran réelle, boîte de dialogue Windows 11 (fr), mode sombre, 11/09/2026 | geste 2 Nommer — dans Documents › 5E1 : nom d'exemple 5E-AIR-DUPONT, type Classeur ODF (*.ods) ; le dossier de classe est vide (encart d'échauffement de la séquence) | CC0 | 61 Ko |
| `Images/geste_tableur_2f_nommer_resultat.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 11/09/2026 | geste 2 Nommer — résultat attendu : la barre de titre en .ods (encart d'échauffement de la séquence) | CC0 | 125 Ko |
| `Images/geste_tableur_2g_nommer_explorateur.png` | capture d'écran réelle, Explorateur de fichiers de Windows 11 (fr), mode sombre, 11/09/2026 | geste 2 Nommer — résultat sur le disque : le fil d'Ariane replié en … › Documents › 5E1, un seul fichier dans le dossier (encart d'échauffement de la séquence) | CC0 | 51 Ko |
| `Images/geste_tableur_3_retrouver_avant_ctrl_s.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 11/09/2026 | geste 3 Retrouver — avant Ctrl+S : « moyenne » tapé en A92, sous la dernière ligne de relevés, et l'icône rouge de la barre d'état (non enregistré) (encart d'échauffement de la séquence) | CC0 | 104 Ko |
| `Images/geste_tableur_3b_retrouver_apres_ctrl_s.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 11/09/2026 | geste 3 Retrouver — après Ctrl+S : la même icône redevenue grise (encart d'échauffement de la séquence) | CC0 | 104 Ko |
| `Images/geste_tableur_3c_retrouver_rouvrir.png` | capture d'écran réelle, boîte de dialogue Windows 11 (fr), mode sombre, 11/09/2026 | geste 3 Retrouver — « Ouvrir » dans Documents › 5E1, le .ods sélectionné et son nom complet dans le champ du bas (encart d'échauffement de la séquence) | CC0 | 52 Ko |
| `Images/geste_tableur_4_sortir_clic_droit_graphique.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 11/09/2026 | geste 4 Sortir — le graphique des douze relevés du lundi sélectionné, clic droit ouvert sur Copier et Exporter comme image (encart d'échauffement de la séquence) | CC0 | 144 Ko |
| `Images/geste_tableur_4b_sortir_enregistrer_image.png` | capture d'écran réelle, boîte de dialogue Windows 11 (fr), mode sombre, 11/09/2026 | geste 4 Sortir — « Enregistrer en tant qu'image » dans Documents › 5E1, type PNG (encart d'échauffement de la séquence) | CC0 | 59 Ko |
| `Images/geste_activite2_trier_1_menu.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 13/09/2026 | activité 2, geste Trier — A1:E91 sélectionné, menu Données déroulé, « Trier… » surligné (fenêtre entière) | CC0 | 173 Ko |
| `Images/geste_activite2_trier_1b_boite.png` | capture d'écran réelle, boîte de dialogue LibreOffice Calc 26.2.5.2 (fr), mode sombre, 13/09/2026 | activité 2, geste Trier — la boîte « Trier » réglée : pm25_ug_m3, Croissant, étiquettes de colonne cochées (boîte seule) | CC0 | 44 Ko |
| `Images/geste_activite2_trier_2_resultat.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 13/09/2026 | activité 2, geste Trier — résultat : −4,2 en ligne 2, chaque relevé déplacé entier (fenêtre entière) | CC0 | 126 Ko |
| `Images/geste_activite2_trier_3_erreur_etendre.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 13/09/2026 | activité 2, geste Trier — erreur typique : C1:C91 seule sélectionnée, boîte « Trier la plage » (Étendre la sélection / Sélection active / Annuler) (fenêtre entière) | CC0 | 183 Ko |
| `Images/geste_activite2_formule_1_saisie.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 13/09/2026 | activité 2, geste Moyenne — =MOYENNE(C2:C91) en cours de saisie en C92, pas encore validée (fenêtre entière) | CC0 | 107 Ko |
| `Images/geste_activite2_formule_2_resultat.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 13/09/2026 | activité 2, geste Moyenne — résultat 27,363333333 dans C92, la formule encore dans la barre (fenêtre entière) | CC0 | 108 Ko |
| `Images/geste_activite2_formule_3_erreur_sans_egal.png` | capture d'écran réelle, LibreOffice Calc 26.2.5.2 (fr), mode sombre, 13/09/2026 | activité 2, geste Moyenne — erreur typique : MOYENNE(C2:C91) sans le =, affiché comme du texte en C93 (fenêtre entière) | CC0 | 108 Ko |
| `Images/capture_corrige_anomalies_moyennes.png` | capture de LibreOffice Calc (export PDF de la feuille « Corrigé », rasterisé par `pdftoppm`, rogné), fabriquée par `_generation/corrige_tableur.py` le 16/11/2026 | corrigé de l'activité 2 : les quatre anomalies et ce qui ne va pas, puis chaque résultat et sa formule — règles d'or n°332 et n°336 ; le fichier qu'elle montre, `releves_air_chengdu_corrige.ods`, est donné avec la correction | CC0 | 114 Ko |

## L'animation des trois principes et sa voix (activité 1, ajoutée le 25/10/2026)

**L'animation** (bloc `#trois-principes-pas-a-pas` de la séquence) est une **création originale** : SVG et JavaScript écrits à la
main dans la page, sans bibliothèque, sans image externe, sans réseau. Auteur : écosystème Pascal/Claude (Fable), licence **CC0 1.0**,
comme les schémas du lot. À l'écran, elle remplace les trois schémas fixes de la planche ; ceux-ci restent dans la page et
**s'impriment** (rien ne change sur papier). Couleurs de la planche conservées : P1 bleu, P2 vert, P3 violet. Les nombres de
l'étape 7 (20 µg dans 2 m³, soit 10 µg/m³) sont ceux de l'encadré « D'abord, ce qu'on mesure », pour qu'il n'y ait qu'un exemple.

**La voix : synthèse neuronale, hors ligne. Aucune voix humaine enregistrée.** Les onze fichiers sont engendrés par
`_generation/voix_trois_principes/generer.py` à partir des onze phrases de l'animation, lues mot pour mot (le script refuse de
produire si une phrase de la page a changé). Les phrases des étapes ①②③ sont celles des cartes P1, P2, P3.

| Fichier | Nature |
|---|---|
| `Audio/trois-principes_scene1.ogg` · `.mp3` | Étape 1 : voix de synthèse, Opus mono 32 kb/s (36.2 Ko) et MP3 mono 48 kb/s de secours (52.7 Ko) |
| `Audio/trois-principes_scene2.ogg` · `.mp3` | Étape 2 : voix de synthèse, Opus mono 32 kb/s (18.7 Ko) et MP3 mono 48 kb/s de secours (27.1 Ko) |
| `Audio/trois-principes_scene3.ogg` · `.mp3` | Étape 3 : voix de synthèse, Opus mono 32 kb/s (12.2 Ko) et MP3 mono 48 kb/s de secours (17.1 Ko) |
| `Audio/trois-principes_scene4.ogg` · `.mp3` | Étape 4 : voix de synthèse, Opus mono 32 kb/s (37.9 Ko) et MP3 mono 48 kb/s de secours (55.6 Ko) |
| `Audio/trois-principes_scene5.ogg` · `.mp3` | Étape 5 : voix de synthèse, Opus mono 32 kb/s (14.2 Ko) et MP3 mono 48 kb/s de secours (19.9 Ko) |
| `Audio/trois-principes_scene6.ogg` · `.mp3` | Étape 6 : voix de synthèse, Opus mono 32 kb/s (8.8 Ko) et MP3 mono 48 kb/s de secours (12.7 Ko) |
| `Audio/trois-principes_scene7.ogg` · `.mp3` | Étape 7 : voix de synthèse, Opus mono 32 kb/s (18.3 Ko) et MP3 mono 48 kb/s de secours (26.2 Ko) |
| `Audio/trois-principes_scene8.ogg` · `.mp3` | Étape 8 : voix de synthèse, Opus mono 32 kb/s (22.3 Ko) et MP3 mono 48 kb/s de secours (31.7 Ko) |
| `Audio/trois-principes_scene9.ogg` · `.mp3` | Étape 9 : voix de synthèse, Opus mono 32 kb/s (8.8 Ko) et MP3 mono 48 kb/s de secours (12.1 Ko) |
| `Audio/trois-principes_scene10.ogg` · `.mp3` | Étape 10 : voix de synthèse, Opus mono 32 kb/s (36.3 Ko) et MP3 mono 48 kb/s de secours (52.3 Ko) |
| `Audio/trois-principes_scene11.ogg` · `.mp3` | Étape 11 : voix de synthèse, Opus mono 32 kb/s (41.5 Ko) et MP3 mono 48 kb/s de secours (59.7 Ko) |

- **Moteur** : Piper (`piper-tts` 1.8.0), sous GPL-3. Il n'est pas dans le dépôt, et un fichier audio qu'il produit n'est pas une œuvre dérivée du moteur.
- **Modèle** : `fr_FR-siwis-medium`, la voix choisie par Pascal le 21/10/2026 pour le vélo-cargo (5e_C3.1), entraînée sur la base **SIWIS**
  de l'Université d'Édimbourg (datashare.is.ed.ac.uk/handle/10283/2353). Le fichier du modèle a été pris le 25/10/2026 dans la redistribution
  GitHub de `k2-fsa/sherpa-onnx` (version `tts-models`, archive `vits-piper-fr_FR-siwis-medium.tar.bz2`), le dépôt d'origine
  (`rhasspy/piper-voices`, Hugging Face) n'étant pas joignable ; empreintes et mesures de comparaison avec les prises du vélo-cargo dans
  `_generation/voix_trois_principes/voix.json`.
- **Licence** : **CC BY 4.0** (fiche `MODEL_CARD` livrée avec le modèle). La licence de la base d'entraînement est celle que la fiche
  déclare ; l'origine des enregistrements n'a pas été vérifiée plus loin.
- **Attribution exigée** : « Voix de synthèse Piper « fr_FR-siwis-medium », entraînée sur la base SIWIS (Université d'Édimbourg), CC BY 4.0. »
  Elle figure ici, dans `voix.json` et, en version courte (« Voix de synthèse : SIWIS (CC BY 4.0) »), sous l'animation.
- **Chaîne audio** : celle du vélo-cargo — silences du début et de la fin coupés (−45 dB), volume normalisé à −16 LUFS (mesuré : −16,9 à −15,6
  sur quatre fichiers), crête −1,5 dB, mono.
- **Texte envoyé à la voix** : celui de la page, sauf aux étapes 2 (parenthèses dites entre virgules), 5 (« 24 h » dit « vingt-quatre heures »)
  et 11 (« µg/m³ » dit « microgrammes par mètre cube ») ; phonèmes corrigés aux étapes 4, 5, 6 et 8 (liaisons fausses d'espeak-ng).
  Détail dans `phrases.json`.
- **Prises validées à l'oreille** par Pascal le 25/10/2026, les onze, à la première écoute ; trace dans `voix.json` (clé `prises`).
  **Toute régénération exige une nouvelle écoute.** Reproductibilité à l'octet : non (Piper tire du bruit à chaque prise).
- **Dans la page** : rien n'est chargé depuis le réseau ; les fichiers ne se lisent qu'après un geste de l'élève (« Écouter » ou
  « Regarder ») ; si un fichier ne se lit pas, la voix française locale du navigateur prend le relais, sinon l'élève lit la phrase.

**Les captures de comparaison** de la PR, dans `_generation/animation_trois_principes/captures/` : `avant-390-planche.png`
(la planche telle que `main` l'affichait, schémas fixes) et `apres-390-planche.png` (la même position, avec l'animation),
à 390 px ; `apres-1280-onze-etapes.png` (les onze étapes, à 1280 px, réduites). Captures du navigateur de ce lot (Chromium),
25/10/2026, quantifiées à 256 couleurs, CC0. Elles ne sont affichées par aucune page élève.

## Les trois appareils en 3D (activité 1 ; refaits le 24/12/2026)

Demande de Pascal du 26/11/2026 (l'appareil en 3D à la place du dessin), puis du 23/12/2026 (« prendre aussi ce qu'il y a de meilleur pour nos vidéos présentes dans les
séquences et modifions-les pour un excellent résultat »). Trois films réalistes « Comment ça marche ? » remplacent les trois films Blender du 28/11/2026 : on y voit la
poussière dans un rayon de soleil, puis un grain qui renvoie un éclat au capteur ; un filtre pesé, chargé pendant vingt-quatre heures, repesé ; une tache qui s'épaissit sur
une bande de papier et arrête une partie du rayonnement. Ce sont des **modèles simplifiés, pas des photos** : grains grossis, rayonnement dessiné en points, temps accéléré ;
la page l'écrit sous chaque film. Ce qui établit chaque affirmation, et ce qui est simplifié : `_outils/film_3d/films/poussiere_*/preuves.md`.

| Fichier | Ce que c'est | Provenance | Droits |
|---|---|---|---|
| `Films/poussiere_lumiere_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/poussiere_lumiere_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/poussiere_lumiere_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : dans une salle de classe sombre, la poussière ne brille que dans un rayon de soleil ; dans la cour, un ventilateur aspire l'air dans un petit boîtier blanc ; dedans, une lampe envoie un fin faisceau, et chaque grain qui le traverse renvoie un éclat vers un capteur de lumière placé sur le côté ; plus l'air est chargé de poussière, plus les éclats se suivent. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/poussiere_lumiere/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : lieu « Abandoned Tank Farm 02 », bois « Wood 027 », béton « Sandstone Cracks », chaise « School Chair 01 » (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Nicolas » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |
| `Films/poussiere_pesee_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/poussiere_pesee_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/poussiere_pesee_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : par la fenêtre ouverte, la cour du collège paraît vide, mais une loupe y montre des grains de poussière ; une pince pose un filtre blanc tout neuf sur une balance de précision, la cage de verre se referme, l'écran affiche 100 000 µg ; le filtre est serré entre deux bagues, en travers d'un tuyau transparent ; l'hélice de la pompe démarre, puis l'air de la cour entre sous un petit chapeau, dehors, et file dans le tuyau ; très grossi, le filtre est un fouillis de fibres blanches : l'air passe, les grains restent accrochés ; le jour, la nuit et le matin défilent à la fenêtre pendant que la petite aiguille de la pendule fait deux tours ; le filtre, à peine plus gris qu'un filtre neuf, revient sur la balance ; à la fin, un filtre neuf a pris sa place et l'air passe de nouveau. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/poussiere_pesee/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : lieu « Abandoned Tank Farm 02 », nuit « Moonless Golf », bois « Wood 027 », béton « Sandstone Cracks » ; personne MakeHuman (CC0), gestes captés par l'université Carnegie-Mellon (CMU) (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Victoria » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |
| `Films/poussiere_rayonnement_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/poussiere_rayonnement_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/poussiere_rayonnement_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : dans une cabine de mesure, une bande de papier blanc passe d'une bobine à l'autre à travers une petite tête transparente ; au-dessus, une source fermée dans sa capsule de métal envoie sans arrêt des points violets vers le bas ; six sur dix environ traversent le papier et arrivent au compteur, placé dessous ; une pompe tire l'air à travers la bande, et ses grains s'y posent : une tache grise s'épaissit ; il n'arrive plus que trois points sur dix, puis moins encore, et la barre « rayonnement reçu » descend sous le trait « papier propre » ; sur un petit écran, la barre « poussière déposée » monte ; enfin la bande avance d'un cran : du papier blanc arrive sous la source, et la barre « rayonnement reçu » remonte au trait. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/poussiere_rayonnement/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : lieu « Colorful Studio » (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Nicolas » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |
| `Images/trois-principes_p1_lumiere_3d_impression.jpg` | L'appareil sur fond clair, 960 × 676, JPEG, 54,9 Ko : la bande imprimée sous la planche (n°102) | **Création originale**, `_generation/films_trois_appareils/generer.py` (Blender 5.1.1, Cycles, 28/11/2026, sur le poste de Pascal ; aucun modèle ni texture d'ailleurs) | CC0 1.0 |
| `Images/trois-principes_p2_pesee_3d_impression.jpg` | L'appareil sur fond clair, 960 × 676, JPEG, 60,6 Ko : la bande imprimée sous la planche (n°102) | **Création originale**, `_generation/films_trois_appareils/generer.py` (Blender 5.1.1, Cycles, 28/11/2026, sur le poste de Pascal ; aucun modèle ni texture d'ailleurs) | CC0 1.0 |
| `Images/trois-principes_p3_rayonnement_3d_impression.jpg` | L'appareil sur fond clair, 960 × 676, JPEG, 54,8 Ko : la bande imprimée sous la planche (n°102) | **Création originale**, `_generation/films_trois_appareils/generer.py` (Blender 5.1.1, Cycles, 28/11/2026, sur le poste de Pascal ; aucun modèle ni texture d'ailleurs) | CC0 1.0 |

- **À l'écran** : avant l'animation en schéma, trois volets, un seul ouvert à la fois ; rien n'est demandé avant le premier geste (`preload="none"`).
  Aux étapes 2, 5 et 8 de l'animation, un extrait muet du **même fichier** (aucune copie) prend la place du dessin, puis rend l'image complète, avec ses numéros
  (n°175, n°176, n°392) ; « ✏️ Voir le schéma » rend le dessin, « 🎬 Voir le film entier, avec la voix » mène au volet.
- **À l'impression** (décision de Pascal du 26/11/2026) : sous la planche des trois schémas, une bande montre les trois appareils sur fond clair, avec leur légende.
- **Non vérifié** : la lecture des films sur les postes du collège, sous Safari et sur tablette (seul Chromium a tourné).

**Les captures de comparaison** de la PR, dans `_generation/films_trois_appareils/captures/` : `avant-390-etape2.png` (l'étape 2
telle que `main` l'affichait) et `apres-390-etape2.png` (la même, avec le film), à 390 px ; `apres-1280-trois-etapes.png` (les
étapes 2, 5 et 8 à 1 280 px, réduites). Captures du navigateur de ce lot (Chromium), 26/11/2026, 256 couleurs, CC0. Aucune page
élève ne les affiche.
S'y ajoute `impression-bande-des-trois-appareils.png` : la bande telle qu'elle s'imprime (même jour, même navigateur).
Depuis la refonte du 28/11/2026, `refonte-cycles-avant-apres.png` montre, pour chaque appareil, l'affiche EEVEE du 26/11 (à
gauche) et l'affiche Cycles (à droite), à la même taille : les deux images sont celles du dépôt, avant et après. CC0, aucune
page élève ne l'affiche.

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_capteur_cour.png` | Le capteur de particules fines de la cour, un boîtier blanc sur un poteau, devant le collège, dans l'air brumeux du matin. PNG 1 536 × 1 024, 1,9 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photograph of a small white weatherproof outdoor air-quality sensor box (fine particle PM2.5 monitor) with ventilation slots and a short antenna, mounted on a metal pole in an empty concrete school courtyard in Chengdu, China, early morning soft light, slight haze in the air, school building with windows in the background slightly blurred, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

## Ce que le lot ne contient pas

- aucune photographie (l'image du capteur est générée par IA, ci-dessus) ;
- aucune photographie ni modèle 3D venu d'ailleurs (les trois films sont construits par script, ci-dessus) ;
- aucun appel réseau, aucune police distante, aucun script tiers ;
- aucune voix humaine enregistrée (la voix de l'animation est une synthèse, ci-dessus).

## Quatre SVG présents mais employés par aucune page (relevé du 31/08/2026)

Ces quatre fichiers sont, comme les autres, des **créations originales (Fable, CC0)**, du SVG
écrit à la main, sans raster embarqué ni référence distante. Ils sont documentés ici pour que
leur licence ne dépende de personne. Mais **aucune page du lot ne les affiche** :

| Fichier | Titre porté par le SVG | Poids |
|---|---|---|
| `Images/collecte_temperature_salles.svg` | Collecte de températures dans quatre salles | ~2 Ko |
| `Images/donnee_information_tableur.svg` | De la donnée à l'information | ~1 Ko |
| `Images/tri_filtre_moyenne.svg` | Trier, filtrer et calculer dans un tableur | ~2 Ko |
| `Images/choisir_graphique.svg` | Choisir un graphique adapté | ~2 Ko |

Deux lectures possibles, et c'est à trancher, pas à deviner : ou bien ces schémas ont été
dessinés pour des activités qui ont changé de forme et n'ont plus de place — alors ils sont à
retirer ; ou bien ils devaient illustrer la séquence et le câblage a été oublié — alors ce sont
quatre images-objets qui manquent à l'élève. `_outils/controle_medias.py` les compte et les
nomme sans les refuser : un fichier inemployé est une dette, pas un mensonge.

## « Et en Martinique ? » : Madininair (03/12/2026)

Demande de Pascal du 03/12/2026 (« 1 2 3 oui pour tout » ; « mieux vaut pour tout garder Madininair »). À la fin de
l'activité 1, un encadré dit, en texte seulement, que Madininair mesure les PM10 et PM2.5 par la lumière (un
spectromètre optique, le FIDAS) et par la masse (une microbalance à élément oscillant, le TEOM). **Source** : la page
« Particules en suspension » de Madininair (https://www.madininair.fr/Particules-en-suspension), lue le 03/12/2026 ; la
page ne parle pas du troisième principe (le rayonnement) : l'encadré ne l'attribue pas à Madininair. Aucun média neuf.
L'encadré est caché à l'impression (la séance 1 garde ses 4 pages) ; la synthèse élève le dit en une ligne (2 pages).
Le corrigé du Bonus nomme désormais seulement Madininair (il écrivait « Gwad'Air / Madininair selon les territoires » à
propos de la Martinique ; Gwad'Air surveille la Guadeloupe).

**Les captures de comparaison** de la PR, dans `_generation/captures_madininair/` : `avant-390-fin-activite1.png` et
`apres-390-fin-activite1.png` (la fin de l'activité 1, à 390 px, sur `main` puis avec l'encadré). Captures du navigateur
de ce lot (Chromium), 03/12/2026, 256 couleurs, CC0. Aucune page élève ne les affiche.

## Essais prédits (05/12/2026)

Dessins originaux, écrits en code dans la page (aucun fichier image), par l'écosystème Pascal/Claude (Fable), sur l'audit ChatGPT du 04/12/2026 relu point par point. Licence du dépôt, **CC BY-NC-SA 4.0** (règle d'or n°321) ; moteur commun `_outils/essai_predit/`.

| Bloc | Ce que montre le dessin | Source |
|---|---|---|
| `#ep-chengdu-tri` | trois relevés de poussières imaginés pour l'essai, dans un petit tableau dont les cellules se déplacent au tri | `_generation/essais_predits/ep-chengdu-tri.ep` |


## 29/12/2026 — P2, planche de pesée pour impression (Sentinelle du Continuum)

- `Images/trois-principes_p2_pesee_3d_impression_complete.jpg` : JPEG 1440 × 1014, SHA256 `e85e2abd2f3120270ab32e80ca70383650a815e7430df09b943d0a3fedc4856f`. Montage du rendu Blender original `trois-principes_p2_pesee_3d_impression.jpg` (28/11/2026, CC0) recadré et de deux photogrammes exacts du film original `Films/poussiere_pesee_fonctionnement.mp4`, 8,30 s (100 000 µg), 34,00 s (100 020 µg). Crop commun (38, 294, 951, 844) en pixels 1200×844, uniquement redimensionné, pas de retouche des valeurs ni de génération d'image. Les légendes « avant », « après 24 h » et le numéro 4 identifient la balance. Ces valeurs sont illustratives, pas un relevé réel.
- Film, sous-titres, voix, fichier générateur Blender `generer.py` et image de la planche précédente conservés octet pour octet ; aucun nouveau contenu filmé ni changement aux questions.


## Boucle 13 — documents pédagogiques vectoriels

Originaux inchangés, mêmes données et attributions. Les variantes de lecture sont intégrées à la ressource et la source d’origine demeure consultable.

- `doc_dossier_du_professeur.svg` → `doc_dossier_du_professeur_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
- `doc_trois_appareils.svg` → `doc_trois_appareils_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
- `doc_trois_publications.svg` → `doc_trois_publications_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
- `corrige_arborescence.svg` → `corrige_arborescence_lecture_b13.svg` : Édition de lecture claire et imprimable avec textes, traits et symboles explicites hors CSS embarqué. Les positions, données, relations et encodages sémantiques d’origine restent intacts.
- `corrige_systeme_information.svg` → `corrige_systeme_information_lecture_b13.svg` : Édition de lecture claire et imprimable avec textes, traits et symboles explicites hors CSS embarqué. Les positions, données, relations et encodages sémantiques d’origine restent intacts.


## Boucle 14 — captures originales, détails agrandis

Ces documents vectoriels sont des compositions de lecture des captures historiques (Windows/LibreOffice Calc, prises et décrites dans le journal ; règle n°127). Les PNG sources sont conservés sans aucune retouche et incorporés byte pour byte ; les zones agrandies sont des recadrages géométriques visibles, le document comporte aussi la capture d’origine complète. Aucun faux écran, aucun nouveau résultat de mesure, aucun changement de consigne.

- `geste_tableur_1_ouvrir_import_csv.png` (source, SHA Git `23eb39c41bf8051be561d29eaae286f8f4d4cc98`) → `geste_tableur_1_ouvrir_import_csv_lecture_b14.svg` (document vectoriel de lecture) : Séparer options de séparateur, aperçu des cinq colonnes de la vue complète ; sur une même largeur d’image, détail(s) ×1,89, ×1,56 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_1b_ouvrir_resultat.png` (source, SHA Git `51d6a1af89b0a15531c2953a5a491aad237821cb`) → `geste_tableur_1b_ouvrir_resultat_lecture_b14.svg` (document vectoriel de lecture) : Séparer colonnes a à e et premières lignes de la vue complète ; sur une même largeur d’image, détail(s) ×2,8 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_1c_ouvrir_erreur_separateur.png` (source, SHA Git `184147f5bef33dab0e0ce38756291840d96771f8`) → `geste_tableur_1c_ouvrir_erreur_separateur_lecture_b14.svg` (document vectoriel de lecture) : Séparer la ligne de titres et les premières données de la vue complète ; sur une même largeur d’image, détail(s) ×2,33 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_2_nommer_documents.png` (source, SHA Git `e92dfc86f91af3eacf40ef2ea8daf8ba7d39c212`) → `geste_tableur_2_nommer_documents_lecture_b14.svg` (document vectoriel de lecture) : Séparer le chemin affiché de la vue complète ; sur une même largeur d’image, détail(s) ×3,41 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_2b_nommer_bouton_nouveau_dossier.png` (source, SHA Git `9d89a40b4bf84eab3bfcd61bc7f7067e712afe18`) → `geste_tableur_2b_nommer_bouton_nouveau_dossier_lecture_b14.svg` (document vectoriel de lecture) : Séparer le bouton de la barre d’outils de la vue complète ; sur une même largeur d’image, détail(s) ×3,41 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_2c_nommer_nom_du_dossier.png` (source, SHA Git `1e75cc0ed2fc04f34819420d482a49dad91b2892`) → `geste_tableur_2c_nommer_nom_du_dossier_lecture_b14.svg` (document vectoriel de lecture) : Séparer la zone de saisie du nom de la vue complète ; sur une même largeur d’image, détail(s) ×2,98 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_2d_nommer_dossier_cree.png` (source, SHA Git `0c12491e1b858355b56100031737dc31c09725f8`) → `geste_tableur_2d_nommer_dossier_cree_lecture_b14.svg` (document vectoriel de lecture) : Séparer la ligne portant le nom de la vue complète ; sur une même largeur d’image, détail(s) ×2,98 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_2e_nommer_enregistrer_sous.png` (source, SHA Git `7ba134eeae12193f83f646f72b5d73143d6aa8d3`) → `geste_tableur_2e_nommer_enregistrer_sous_lecture_b14.svg` (document vectoriel de lecture) : Séparer nom du fichier et format odf, boutons de validation de la vue complète ; sur une même largeur d’image, détail(s) ×1,4, ×3,26 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_2f_nommer_resultat.png` (source, SHA Git `14f2756d1a157a47a49dac9f187658c5cf834de6`) → `geste_tableur_2f_nommer_resultat_lecture_b14.svg` (document vectoriel de lecture) : Séparer la barre de titre de calc de la vue complète ; sur une même largeur d’image, détail(s) ×2,15 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_2g_nommer_explorateur.png` (source, SHA Git `3c3db221d68e98f7390c51d66b6a5ccae6e59c57`) → `geste_tableur_2g_nommer_explorateur_lecture_b14.svg` (document vectoriel de lecture) : Séparer le chemin de la classe, le fichier enregistré de la vue complète ; sur une même largeur d’image, détail(s) ×1,84, ×2,0 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_3_retrouver_avant_ctrl_s.png` (source, SHA Git `fd384aba0676826bc6497db366c9f0eec6b8c033`) → `geste_tableur_3_retrouver_avant_ctrl_s_lecture_b14.svg` (document vectoriel de lecture) : Séparer la disquette de la barre d’état de la vue complète ; sur une même largeur d’image, détail(s) ×6,09 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_3b_retrouver_apres_ctrl_s.png` (source, SHA Git `69a5aed6a9b049f724f9daac645dae61ddc4eac1`) → `geste_tableur_3b_retrouver_apres_ctrl_s_lecture_b14.svg` (document vectoriel de lecture) : Séparer la même disquette dans la barre d’état de la vue complète ; sur une même largeur d’image, détail(s) ×6,09 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_3c_retrouver_rouvrir.png` (source, SHA Git `5a369de34a77ac0842cad03d01531e4b9040a861`) → `geste_tableur_3c_retrouver_rouvrir_lecture_b14.svg` (document vectoriel de lecture) : Séparer la ligne du fichier sélectionné, le bouton ouvrir de la vue complète ; sur une même largeur d’image, détail(s) ×1,71, ×3,5 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_4_sortir_clic_droit_graphique.png` (source, SHA Git `352aaf53630d0924341d38ead5fbc7a7556658ed`) → `geste_tableur_4_sortir_clic_droit_graphique_lecture_b14.svg` (document vectoriel de lecture) : Séparer le menu contextuel du graphique de la vue complète ; sur une même largeur d’image, détail(s) ×3,59 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_tableur_4b_sortir_enregistrer_image.png` (source, SHA Git `f930f916b7d58a1177a9f166134fec25dccc2256`) → `geste_tableur_4b_sortir_enregistrer_image_lecture_b14.svg` (document vectoriel de lecture) : Séparer nom du fichier et type png, valider l’enregistrement de la vue complète ; sur une même largeur d’image, détail(s) ×1,35, ×3,18 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_activite2_trier_1_menu.png` (source, SHA Git `72b3757f7ee9112bd0eb6f9c4fb5cf0f1e71022c`) → `geste_activite2_trier_1_menu_lecture_b14.svg` (document vectoriel de lecture) : Séparer la plage a1:e91 et les en-têtes, menu données : trier… de la vue complète ; sur une même largeur d’image, détail(s) ×2,64, ×2,55 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_activite2_trier_1b_boite.png` (source, SHA Git `7d4ec049d642ab0b2decf6e2b2b51eab45595ee5`) → `geste_activite2_trier_1b_boite_lecture_b14.svg` (document vectoriel de lecture) : Séparer la clé de tri, l’ordre, le réglage des en-têtes de la vue complète ; sur une même largeur d’image, détail(s) ×1,54, ×4,96, ×1,3 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_activite2_trier_2_resultat.png` (source, SHA Git `36086c40cf04d8a719fc2ff51a772f0c44be44a3`) → `geste_activite2_trier_2_resultat_lecture_b14.svg` (document vectoriel de lecture) : Séparer titres et premières lignes de la vue complète ; sur une même largeur d’image, détail(s) ×2,77 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_activite2_trier_3_erreur_etendre.png` (source, SHA Git `63ff20dc56006d05d47dc4eaa891fd03e033626b`) → `geste_activite2_trier_3_erreur_etendre_lecture_b14.svg` (document vectoriel de lecture) : Séparer la boîte « trier la plage » de la vue complète ; sur une même largeur d’image, détail(s) ×1,68 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_activite2_formule_1_saisie.png` (source, SHA Git `5a0894a43b1cf8af670b6613352bb77bd4c7a325`) → `geste_activite2_formule_1_saisie_lecture_b14.svg` (document vectoriel de lecture) : Séparer la barre de formule, la cellule c92 de la vue complète ; sur une même largeur d’image, détail(s) ×1,92, ×3,15 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_activite2_formule_2_resultat.png` (source, SHA Git `cd350753f0ec69eee83fa29af1cea70d5b1564ab`) → `geste_activite2_formule_2_resultat_lecture_b14.svg` (document vectoriel de lecture) : Séparer la barre de formule et la zone de nom, la cellule c92 de la vue complète ; sur une même largeur d’image, détail(s) ×1,89, ×3,15 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
- `geste_activite2_formule_3_erreur_sans_egal.png` (source, SHA Git `c3df93ec6930081e1f6ad6011602b8e007b64bb3`) → `geste_activite2_formule_3_erreur_sans_egal_lecture_b14.svg` (document vectoriel de lecture) : Séparer la barre de formule et la zone de nom, les cellules c92 et c93 de la vue complète ; sur une même largeur d’image, détail(s) ×1,89, ×3,15 par rapport à la vue intégrale. Chaque pixel vient du PNG original.
