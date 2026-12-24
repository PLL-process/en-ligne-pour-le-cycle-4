# 5e_C1.1 à C1.6 — « Chengdu : le collège qui mesure son air »

**Lot complet** — séquence + QCM 30 questions + 2 synthèses + fiche + matrice + données simulées +
4 schémas CC0 + suite de 43 tests. Auteur : **Fable**, 8 août 2026.

➡️ **[Ouvrir la séquence](sequence_5e_C1.1-C1.6_chengdu_air.html)** ·
[Le QCM](qcm_5e_C1.1-C1.6_chengdu.html) ·
[Synthèse élève](Synthèses/synthese_eleve_5e_C1.1-C1.6.html) ·
[Synthèse professeur](Synthèses/synthese_professeur_5e_C1.1-C1.6.html) ·
[Fiche pédagogique](fiche_pedagogique_5e_C1.1-C1.6.md)

🎬 **Depuis le 25/10/2026**, l'activité 1 montre les trois principes en **animation pas à pas** (11 étapes, voix de
synthèse SIWIS, finale avec curseur de poussière et horloge accélérée) :
[lien direct pour le cahier de textes](sequence_5e_C1.1-C1.6_chengdu_air.html#trois-principes-pas-a-pas).
À l'écran elle remplace les trois schémas fixes, qui s'impriment toujours. Banc : `tests_animation_trois_principes.py` ;
voix : `_generation/voix_trois_principes/` et `SOURCES_MEDIAS.md`.

🎥 **Depuis le 24/12/2026**, trois **films réalistes** montrent les trois appareils en marche, avec la voix :
[lien direct](sequence_5e_C1.1-C1.6_chengdu_air.html#appareils-3d). Aux étapes 2, 5 et 8 de l'animation, un extrait prend la place du dessin ;
un bouton rend le schéma. Modèles simplifiés, faits en code : `_outils/film_3d/films/poussiere_*/` et `SOURCES_MEDIAS.md`. Banc : `tests_trois_appareils_3d.py`.
À l'impression, une bande montre les trois appareils sur fond clair, sous la planche des schémas.

## Un seul objet pour six codes

Le relevé du capteur de la cour est **mesuré** (C1.2), **collecté et trié** (C1.1), **rangé** (C1.4),
son chemin est **décrit** (C1.3), il est **protégé** (C1.5), et il finit par **désigner quelqu'un**
(C1.6). Découpés, ces six codes donnent six leçons sans rapport. Tenus par un seul objet, ils disent
qu'entre le capteur et la décision **il n'y a que des choix humains** — et que chacun peut se
tromper.

| Séance | Titre | Codes | Durée |
|---|---|---|---|
| 1 | Une fonction, trois principes | C1.2 | 40 min |
| 2 | Collecter, trier, analyser | C1.1 | 40 min + 10 min d’échauffement |
| 3 | Ranger, et retrouver | C1.4 | 35 min |
| 4 | Le chemin de la donnée | C1.3 | 35 min |
| 5 | Protéger, puis répondre | C1.5 · C1.6 | 45 min |

215 min annoncés pour 275 disponibles, billet d'entrée et bilan compris.

## Ce lot **ne remplace pas** les ressources voisines

Les cinq autres codes du C1 en 5e disposent **déjà** de ressources, écrites par un autre auteur.
Elles restent en place, elles ne sont pas touchées, et elles ne sont pas moins bonnes : elles font
autre chose. Voici comment les deux parcours se distinguent, pour que vous choisissiez en
connaissance de cause.

| Code | Ressource existante | Ce que Chengdu apporte en plus |
|---|---|---|
| **C1.2** | [`5e_C1.2/`](../5e_C1.2/) — séquence « principes techniques » + QCM 24 q + données de freinage simulées | Trois principes pour **une seule** fonction, comparés sur cinq critères, avec un critère qui **élimine** au lieu de peser, et l'obligation de nommer **ce qu'on perd** en choisissant. |
| **C1.3** | [`5e_C1.3/`](../5e_C1.3/) — séquence « SI / gestion de données » mutualisée avec C1.4 + 2 QCM | Le système d'information vu comme **quatre étages avec des droits** : à chacun, qui a le droit d'écrire — et pourquoi une erreur à la source remonte tout. |
| **C1.4** | couvert par `5e_C1.3` (voir son README) | Le **renommage** plutôt que le rangement : quatorze entrées mal nommées, et quatre règles de nommage qui survivent au passage d'un ordinateur à un autre. |
| **C1.5** | [`5e_C1.5/`](../5e_C1.5/) — séquence mutualisée avec la 4e_C1.4 (cybersécurité) | Une entrée par **incident** : une valeur a changé, qui avait le droit d'écrire ? Trois mesures, et pour chacune **ce qu'elle empêche exactement**. |
| **C1.6** | [`5e_C1.6/`](../5e_C1.6/) — même séquence mutualisée | Un cas où **tout est vrai** : le même fait publié de trois façons, dont une exacte et inacceptable. On n'y arbitre pas entre le vrai et le faux. |

**En clair** : si vous avez le temps d'une seule séquence, prenez celle qui correspond à votre
progression. Si vous voulez que les six codes se répondent, prenez Chengdu. Les deux peuvent aussi
se suivre — Chengdu ne suppose aucun prérequis venu des autres.

## Ce que ce lot ne fait pas (règle n°47)

- **Aucune manipulation d'un objet réel.** Le programme la recommande, la règle n°58 l'exige
  désormais. Le geste manquant est identifié : relever une semaine avec un capteur du collège, ou à
  défaut un thermomètre, et confronter le relevé réel au fichier simulé.
- **La donnée est traitée, jamais produite** : l'élève nettoie un fichier rempli par quelqu'un
  d'autre.

## Données

Toutes **simulées**, **déterministes** (règle n°48), et la séquence le dit à l'élève.
Voir [`SOURCES_MEDIAS.md`](SOURCES_MEDIAS.md).

## L'état antérieur

Sept fichiers occupaient ce dossier avant ce lot. Ils sont archivés — **pas supprimés** — dans
[`_archive-anciennes-versions/C1_C3_Les-objets-et-les-systèmes-techniques/5e_C1.1_avant-Chengdu-2026-08/`](../../../../_archive-anciennes-versions/C1_C3_Les-objets-et-les-systèmes-techniques/5e_C1.1_avant-Chengdu-2026-08/),
avec un README qui dit **ce qui en a été repris** (le triptyque collecter/trier/analyser, les modes
opératoires tableur, les questions métacognitives) et **ce qui ne pouvait pas l'être** (trois images
cassées par des variables de gabarit jamais remplacées, un appel à Google Fonts, un en-tête annonçant
« classe de 4e » sur un fichier de 5e, douze images base64 de provenance inconnue).
