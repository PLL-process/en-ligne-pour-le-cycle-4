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
| `Films/pekin_pieces.mp4` · `.webm` · `.fr.vtt` ; `Images/pekin_pieces.jpg` (affiche = dernière image, n°176) | Le film « pièce par pièce » de l'objet 3D : l'image fixe de la vue 3D (`Images/pekin_3d_affiche.png`), recadrée ; un anneau entoure chaque pièce à son tour, le bandeau et la voix disent son numéro et son nom ; numéros touchables (n°392) | Montage original de ce dépôt avec Manim Community (licence MIT), `_outils/film_2d/piece_par_piece.py` et `objets.py` ; voix Piper « fr_FR-siwis-medium », `_generation/voix_objet3d_pekin/` | Image CC0 de ce dépôt ; voix entraînée sur la base SIWIS (Université d'Édimbourg), CC BY 4.0 ; prises du 20/12/2026, validées par Pascal (consigne du 20/12/2026, 10 h 16). |
