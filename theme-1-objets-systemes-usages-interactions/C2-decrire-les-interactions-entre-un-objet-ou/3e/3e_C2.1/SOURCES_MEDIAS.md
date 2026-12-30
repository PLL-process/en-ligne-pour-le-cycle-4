# Sources des médias — lot Pékin 3e_C2.1

**Règle d'or n°1** : chaque image est un document à lire, produite pour le dépôt, sous licence
libre, avec `<title>` et `<desc>` accessibles.

| Fichier | Nature | Auteur | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/six_modes_de_representation.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | Les six modes, chacun avec **ce qu'il montre ET son angle mort** — c'est ce couple qui fonde la justification |
| `Images/trois_destinataires.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | Ce que chaque destinataire peut faire, le temps dont il dispose, et **ce qu'il ne supporte pas** |
| `Images/corrige_trois_representations.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | **Corrigé** — le même constat en algorigramme, graphique et storyboard |
| `Images/corrige_trois_autres_modes.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | **Corrigé** — le même constat en parcours utilisateur, carte d'empathie et tableau comparatif |

## Pourquoi quatre figures, et pourquoi deux corrigés

Les deux premières sont des **documents à lire**, dans le fil de la page. Les deux dernières sont
des **corrigés** : elles n'apparaissent que dans les corrections repliées (règle n°43).

**Il en fallait deux, et c'est le point important.** La séquence propose **six** modes à l'élève. Un
corrigé qui n'en aurait traité que trois — les trois « bons » appariements — aurait pénalisé celui
qui prend une porte que la séquence a elle-même ouverte.

> **Règle n°43, précision du 08/08/2026** : quand une consigne offre un choix, le corrigé couvre
> **toutes les options offertes**. Sinon « choisis » est un mensonge. Et si corriger toutes les
> options coûte trop cher, il faut réduire le nombre d'options — pas le corrigé.

Effet secondaire heureux : les six fiches mises côte à côte démontrent la thèse de la séquence mieux
qu'aucune phrase. Chacune porte son **angle mort**, et l'on voit d'un coup que **les six disent la
vérité, qu'aucun ne la dit tout entière**.

Aucune photographie de borne réelle : elle donnerait à voir une solution existante là où l'élève
doit d'abord observer des usages. La synthèse élève, lue après les activités, montre une borne générée par IA
(section « Image générée par IA (Canva) », ci-dessous) : à ce moment-là, elle aide à se souvenir de l'objet, elle ne
donne plus de solution à recopier.

## Les données

Toutes **simulées**, construites pour l'exercice. Elles ne décrivent aucun réseau réellement
exploité.

`observations_borne_pekin_simulees.csv` — 40 usagers : profil, durée totale, abandon, étape
d'abandon.

**Les effectifs d'abandon sont fixés, non tirés au hasard.** Un premier tirage aléatoire avait donné
**zéro abandon chez les touristes** — alors que tout le lot repose sur eux. Les corrigés auraient
alors décrit une réalité que le fichier ne contenait pas. Seules les **durées** gardent une part
d'aléa, avec une graine.

> Une donnée simulée n'a pas à être imprévisible : elle a à être **vraie par rapport à ce qu'on en
> dit**.

L'intention est dans les chiffres : 8 abandons sur 40 — « un sur cinq », exact — mais **0 % chez les
habitués**, 43 % chez les touristes, 50 % chez les personnes âgées. Et 77 s de durée moyenne, quand
les habitués mettent 41 s en moyenne et les personnes âgées 123 s.

`verbatims_usagers_pekin_simules.csv` — 8 verbatims, dont un en **anglais approximatif** (le
touriste). Le langage naturel de la 4e revient, mais il n'est plus le point de départ : il est une
source parmi d'autres.

`incidents_maintenance_pekin_simules.csv` — 3 incidents, dont celui qui porte l'activité 3 : la
borne **encaisse puis échoue à imprimer**. Ce n'est pas l'organe qui est fautif, c'est **l'ordre des
opérations** — et cela, c'est un algorigramme qui le montre, avec ses tests.

## Polices

**Aucune police distante** (règle d'or n°40). Séquence, QCM et synthèses utilisent une pile système.
La page entière fonctionne sans connexion, et aucune donnée n'est envoyée.

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_borne_tickets_pekin.png` | Une borne de vente de tickets dans une station de métro : écran tactile, fentes, bac de sortie. PNG 1 536 × 1 024, 2.1 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a self-service metro ticket vending machine in a modern subway station: large touchscreen, coin and banknote slots, ticket tray, clean tiled wall, soft station lighting, no people, no readable text on the screen, no logos, the machine seen from a slight angle and filling the centre of the frame » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

## Documents du QCM (21/11/2026, règle d'or n°345)

Des documents à lire pour répondre, dessinés pour le téléphone (350 unités de large, texte de 15 px et plus).
Pour les redessiner : `python3 _outils/document_qcm.py documents_qcm_3e_C2.1.json`.

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_abandons_par_profil.svg` | Tableau de cinq profils d'usagers, avec le nombre d'usagers observés et le nombre d'abandons. Habitués : 14 usagers, 0 abandon. Occasionnels : 9 usagers, 1 abandon. Avec poussette : 4 usagers, 1 abandon. Touristes : 7 usagers, 3 abandons. Personnes âgées : 6 usagers, 3 abandons. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C2.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 2 |
| `Images/doc_abandons_par_etape.svg` | Cinq barres, une par étape de l'achat, avec le nombre d'abandons. Approcher la borne : 0. Choisir la langue : 1. Choisir le titre : 4. Payer : 2. Récupérer le titre : 1. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C2.1.json` — Claude (Fable 5.2), pour ce dépôt, 21/11/2026. Les nombres sont ceux du fichier de données simulées du lot. | CC0 1.0 | QCM, question 5 |
| `Images/doc_quatre_idees.svg` | Un tableau : quatre idées pour la borne, en lignes ; le coût, l'effet et le délai, en colonnes. Boutons fixes : coût faible, effet fort, délai court. Plan en images : coût moyen, effet fort, délai moyen. Test du papier : coût faible, effet nul, délai court. Bornes neuves : coût élevé, effet inconnu, délai long. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C2.1.json` — Claude (Opus 5.6), pour ce dépôt, 21/12/2026. Données simulées, reprises du corrigé des trois autres modes. | CC0 1.0 | QCM, question 12 |
| `Images/doc_trois_personnes.svg` | Trois fiches. Le technicien de maintenance peut réparer et régler la borne ; il a du temps, à l'atelier. L'élue qui vote le budget peut financer ou refuser ; elle a quelques minutes. L'usager debout dans la station peut changer sa façon de faire ; il a trois secondes. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_3e_C2.1.json` — Claude (Opus 5.6), pour ce dépôt, 21/12/2026. Informations reprises de `Images/trois_destinataires.svg`. | CC0 1.0 | QCM, question 19 |
| `Films/pekin_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/pekin_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/pekin_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : une main touche l'écran d'une borne de tickets, puis paie ; la porte devient transparente : la carte interne commande l'imprimante, le ticket s'imprime, une lame le coupe, il tombe dans le bac. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/pekin/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : lieu « Large Corridor », sol « Marble 012 » (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Nicolas » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |

## L'objet 3D à tourner, refait en rendu réaliste (24/12/2026)

Demande de Pascal du 24/12/2026 : « les modèles 3D devraient être réalistes et ultra premium […] c'est valable pour les autres animations en 3D ». Le modèle
Blender d'avant et ses deux images (`.png`) ont quitté le site ; ils restent dans l'historique git.

| Fichier | Ce que c'est | Provenance | Licence |
|---|---|---|---|
| `Images/pekin_3d_modele.js` (le modèle, 2,4 Mo, chargé au clic seulement) ; `Images/pekin_3d_affiche.webp` · `pekin_3d_affiche_etroite.webp` (l'image fixe, large et étroite) | Borne de tickets rouge et blanche : écran, fente de paiement, bac de sortie ; par le flanc vitré et par la coupe, l'imprimante et son rouleau, la lame, la carte, l'alimentation, tous branchés | Création originale de ce dépôt : pièces dessinées en code (`_outils/objet3d/objets/pekin/objet.js`), d'après le film `_outils/film_3d/films/pekin/` ; sans marque ni logo ; lumière calculée d'avance (`_outils/objet3d/realiste/`) ; vue three.js 0.187.0 (licence MIT, `_ressources-communes/objet3d/`) | CC0, comme les images du dépôt |


## 29/12/2026 — Modernisation documentaire Pékin (Sentinelle du Continuum)

- `Images/situation_borne_pekin_documentee.jpg` — illustration originale ChatGPT IA, 1536 × 1024, SHA256 `b944b85b0f62c32338784c92360b49d827ca9fe487921147bce643b25995fb68`. Scène fictive, personnages anonymes, composition inspirée d’une vraie borne du métro de Pékin ; l’image ne constitue pas un relevé des événements. Éclairage artificiel cohérent, écran et fentes lisibles, aucune cause d’abandon révélée.
- `Images/reference_borne_dongdan_pekin_2018.jpg` — photographie réelle intégrale, [FLASHPACKER TRAVELGUIDE, 29/07/2018, Dongdan](https://commons.wikimedia.org/wiki/File:China_Peking_Ticketautomat_Metro_(44042314760).jpg), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/), 4032 × 3024, SHA1 `1340f892fc71ce169c68fee5634de4eea2cc853d`, identique à la source Commons. Attribution visible dans la page.
- Visuel Canva initial conservé. Introduction, données simulées, films, voix, modèle 3D, exercices et scripts inchangés.

## Compatibilité des documents SVG — 29 décembre 2026

- Images/six_modes_de_representation_portable.svg : copie de compatibilité inter-moteurs de Images/six_modes_de_representation.svg. Attributs explicites de couleur et taille des textes et, le cas échéant, rayon SVG2 ; intitulés, valeurs, coordonnées et ordre des objets inchangés. Ancien SVG conservé, licence et crédits originaux inchangés. Exports Inkscape vérifiés avant/après.


## Boucle 11 — lecture vectorielle et portabilité (29/12/2026)

Versions dérivées CC0 1.0, Sentinelle du Continuum ; auteurs et documents d’origine conservés ci-dessus. Aucun dessin documentaire ou résultat de mesure ajouté.

| Version | Original préservé | Gain et contrôle |
|---|---|---|
| `Images/trois_destinataires_b11.svg` | `Images/trois_destinataires.svg` | Restaurer les textes clairs et les tailles exactes dans chaque carte ; export indépendant du moteur. Les trois destinataires restent comparables sans perdre les contraintes de temps ni de vocabulaire. |
| `Images/algorigramme_borne_avant_b11.svg` | `Images/algorigramme_borne_avant.svg` | Redessin avec losange plus large, repères Oui/Non isolés et branches orthogonales. Lire le parcours fautif sans confondre les issues ; ordre historique conservé. |
| `Images/six_modes_de_representation_portable_b11.svg` | `Images/six_modes_de_representation_portable.svg` | Six fiches successives : mode, apport et angle mort, avec mots clés alignés. Comparaison par lecture verticale, sans choisir pour l’élève. |


## Boucle 12 — versions lecture et impression (SVG)

Originals et attribution conservés ; versions dérivées des documents pédagogiques du dépôt, mêmes données, titres et descriptions.
- `doc_abandons_par_profil.svg` → `doc_abandons_par_profil_b12.svg` : Aligner profils, effectifs et abandons sur lignes alternées sans calculer les taux. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.
- `doc_abandons_par_etape.svg` → `doc_abandons_par_etape_b12.svg` : Faire partir les barres de la même origine ; zéro n'a plus de longueur fictive. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.
- `doc_quatre_idees.svg` → `doc_quatre_idees_b12.svg` : Comparer coût/effet/délai sans couleur signalant un gagnant. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.


## Boucle 13 — documents pédagogiques vectoriels

Originaux inchangés, mêmes données et attributions. Les variantes de lecture sont intégrées à la ressource et la source d’origine demeure consultable.

- `doc_trois_personnes.svg` → `doc_trois_personnes_lecture_b13.svg` : Fiches agrandies, texte 23 % plus grand et espacement vertical 26 % plus ample ; séparateurs neutres, contrastes et impression sans suggérer de réponse.
- `corrige_trois_autres_modes.svg` → `corrige_trois_autres_modes_lecture_b13.svg` : Édition de lecture claire et imprimable avec textes, traits et symboles explicites hors CSS embarqué. Les positions, données, relations et encodages sémantiques d’origine restent intacts.
- `corrige_trois_representations.svg` → `corrige_trois_representations_lecture_b13.svg` : Édition de lecture claire et imprimable avec textes, traits et symboles explicites hors CSS embarqué. Les positions, données, relations et encodages sémantiques d’origine restent intacts.
