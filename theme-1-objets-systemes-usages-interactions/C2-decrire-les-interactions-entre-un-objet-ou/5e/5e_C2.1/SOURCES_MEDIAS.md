# Sources des médias — lot Shenzhen 5e_C2.1 · C2.2

**Règle d'or n°1** : chaque image est un document à lire, produite pour le dépôt, sous licence
libre, avec `<title>` et `<desc>` accessibles.

| Fichier | Nature | Auteur | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/interacteurs_de_la_station.svg` | SVG original, engendré par `_generation/carte_interacteurs.py` (on modifie le script, pas le SVG) | Fable, pour ce dépôt | CC0 1.0 | Les quatre familles d'interacteurs autour de la station, séparées, reliées à elle par des flèches à double sens ; une ligne « pas encore un diagramme pieuvre » ; sous le schéma, à part, deux repères : l'interacteur est extérieur, et une règle de la ville n'en est pas un (refaite le 28/10/2026) |
| `Images/lire_un_choix_de_conception.svg` | SVG original écrit à la main | Fable, pour ce dépôt | CC0 1.0 | Le passage « ce que j'observe → pourquoi pas autrement → l'interacteur → le domaine », sur quatre exemples de la station |

Les deux figures sont **lues**, pas regardées : la première sert de grille de relecture de la liste
de l'activité 1 ; la seconde donne la colonne qui fait tout le travail — l'alternative écartée.

Aucune photographie de station réelle : elle donnerait les réponses de l'activité 1 en montrant
directement ce qu'il faut trouver.

## Les quatre schémas de la vague 1 bis (13/09/2026)

| Fichier | Nature | Auteur | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/la_station_et_sa_limite.svg` | SVG original écrit à la main, station simulée | Claude (Opus 5), pour ce dépôt | CC0 1.0 | Activité 1, avant la figure des interacteurs : la station vue de côté — borne, écran-lecteur, boîtier, point d'ancrage, vélo accroché, trottoir, câble d'alimentation, sol — chaque élément nommé de la même façon ; consigne « Entoure uniquement ce qui appartient à la station. » Repris tel quel dans la carte de la synthèse élève, comme image de l'objet (n°316, 29/10/2026) : la séquence l'a déjà montré, il n'y donne aucune réponse de plus. |
| `Images/cinq_choix_sur_la_station.svg` | SVG original écrit à la main, station simulée | Claude (Opus 5), pour ce dépôt | CC0 1.0 | Activité 2, après le tableau `lire_un_choix_de_conception.svg` : la position des cinq détails sur l'objet, numérotés, avec la formulation exacte de la page ; ni interacteur ni domaine |
| `Images/station_A_station_B.svg` | SVG original écrit à la main, stations simulées | Claude (Opus 5), pour ce dépôt | CC0 1.0 | Activité 3, avant ses questions : les deux stations côte à côte avec les termes de la page, sans dire laquelle est la meilleure ni à quel interacteur chaque choix répond |
| `Images/station_A_station_B_portable.svg` | Dérivé de `Images/station_A_station_B.svg` (original SHA Git `6c791f5bdabfc2bd17a9f23cdd89867e55ad493c`) ; attribution originale inchangée, 23 attributs explicites de présentation | Claude (Opus 5), dessin original ; Sentinelle du Continuum, portabilité 29/12/2026 | CC0 1.0, même licence que le document source | Activité 5, quatre questions contextuelles (clé n°385) : le même schéma à même échelle, tous les textes/coordonnées inchangés, contrastes conservés en export Inkscape. Ancien SVG préservé et lié, QCM inchangés. |
| `Images/shenzhen_sainte_luce.svg` | SVG original écrit à la main | Claude (Opus 5), pour ce dépôt | CC0 1.0 | Correction complète de l'activité 5 : les trois interacteurs qui comptent davantage à Sainte-Luce, et le choix à revoir en face, dans les termes de la correction |

Même facture que les deux figures précédentes : `viewBox`, `role="img"` et `aria-labelledby`,
`<title>` et `<desc>` complets, `<style>` à sélecteurs simples (règle n°287), fond du dépôt, texte
de 13 à 18 unités, pile de polices système, aucune ressource distante (règle n°40). Aucune marque,
aucune station réelle.

**Le schéma 1 ne contredit pas la ligne ci-dessus** : une photographie montrerait la station dans
son décor, pluie, usagers et réseau compris, donc les réponses ; le schéma montre l'objet et sa
limite — ce qui est dessiné porte un nom, jamais le mot « interacteur », et il n'y a ni pluie ni
personne. **Le schéma 5 est rangé dans la correction** de l'activité 3, et non sous le transfert :
la question demande à l'élève de citer lui-même trois interacteurs qui changent, et le schéma les
donne. Pour la même raison, les schémas 3 et 4 ne portent aucune flèche vers un interacteur : ce
sont les questions des activités 2 a) et 3 qui les demandent.

## La séance 1 « Le besoin : la bête à cornes » et l'entourage à l'écran (04/11/2026)

| Média | Nature | Auteur | Licence | Rôle pédagogique |
|---|---|---|---|---|
| Les bêtes à cornes de l'activité 1 (a, c, d, et le cadre de la fiche imprimée) | Schémas originaux **SVG écrits dans la page** : le gabarit de la bête à cornes mesuré au pixel sur le modèle de Pascal (04/11/2026), cadre `50 150 960 570`, le même que `figures.bete_a_cornes` dans les ateliers — deux ellipses en haut sous leurs questions (« À qui le produit rend-il service ? », « Sur quoi agit-il ? »), l'ellipse « Nom du produit » plus bas, la corne bleue (#2e75b6) tracée après le produit et qui passe sur son haut, la flèche qui part de la corne en courbe et descend au rectangle « Dans quel but ? » ; fonds blancs, contours bleu foncé (#1f3864), questions en italique ; aucun fichier image | Claude (Opus 5.5), pour ce dépôt | CC0 1.0 | a) le gabarit sans ses questions : un menu posé à la place de chacune ; c) celui de la station : un menu posé dans chaque case ; d) celui de l'élève : un champ posé dans chaque case ; sur la fiche imprimée, le gabarit vide, en noir sur blanc, avec ses lignes pointillées. Les formes ne bougent jamais : un texte long rapetisse. Sous 800 px de dessin, les menus et les champs passent sous le dessin, et le choix s'écrit dans la forme. La corne croise le haut du produit, comme sur le modèle : l'exception voulue à la n°315 |
| La bête à cornes du vélo-cargo (b) | SVG original de l'atelier « Le besoin » (`figures.bete_a_cornes`, identifiant `bc-velo`), posé par `ateliers-representations/_generation/incrustations.py` | voir `ateliers-representations/besoin-bete-a-cornes/SOURCES_MEDIAS.md` | CC0 1.0 | L'exercice 1 de l'atelier, repris sans modification (le dessin n'est pas refait ici) |
| Les ellipses de l'entourage (activité 2) | SVG original écrit dans la page, posé sur `Images/la_station_et_sa_limite.svg` (huit ellipses, aucun texte), et boutons HTML posés à la place des noms de la figure | Claude (Opus 5.5), pour ce dépôt | CC0 1.0 | « Touche chaque élément qui appartient à la station pour l'entourer » : le trait d'ellipse se dessine autour du nom touché ; la figure elle-même n'est pas modifiée, et elle s'imprime sans marques avec la consigne « Entoure » |

## Les données

La station, ses cotes (ancrage à 90 cm, arêtes arrondies, boîtier à vis unique) et le relevé du
service technique sont **simulés**, construits pour l'exercice. Ils ne décrivent aucune station
réellement installée.

`solutions_station_shenzhen_simulees.csv` — **fichier hérité du plan initial du lot**, conservé tel
quel. Il compare quatre variantes de station sur six critères notés sur 5. Il n'est **pas utilisé
par la séquence**, et c'est un choix : évaluer des solutions selon des critères est un geste de la
compétence **C3**, couverte en 5e par le lot Shanghai — pas de C2. Il reste disponible comme
ressource facultative pour un prolongement, ou comme passerelle vers le lot C3 du même niveau.

## Polices

**Aucune police distante** (règle d'or n°40). Séquence, QCM et synthèses utilisent une pile système.
La page entière fonctionne sans connexion, et aucune donnée n'est envoyée.

## Image reprise d'un lot voisin pour la situation déclenchante (05/11/2026)

Copie, octet pour octet, de `theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.1/Images/synthese_borne_velos_hangzhou.png` (même provenance, mêmes droits) : elle montre le même objet, sans donner la réponse de la séquence. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_borne_velos_hangzhou.png` | Une borne de vélos en libre-service sur un trottoir après la pluie, une rangée de vélos accrochés à côté. PNG 1 536 × 1 024, 2.8 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a bike-sharing docking station on a wet city sidewalk after rain: a slim kiosk post with a small tilted screen and a card reader in the foreground, a row of identical shared bicycles locked into docks beside it, no people, no readable text, no logos, no brand colours » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Le QCM plus illustré, après l'audit « double regard » (17/11/2026)

| Fichier | Nature | Auteur | Licence | Rôle pédagogique |
|---|---|---|---|---|
| `Images/bete_a_cornes_de_la_station.svg` | SVG original, tiré du gabarit de la bête à cornes de la page (le modèle de Pascal, cadre `50 150 960 570`) : les trois questions au-dessus de cases vides, « La station de vélos » dans l'ellipse du centre | Claude (Opus 5.5), pour ce dépôt | CC0 1.0 | QCM, question 2 (« dans quelle case va le vélo ? ») : le schéma sous les yeux, muet sur la réponse (n°331). Les questions 24 et 29 reprennent `cinq_choix_sur_la_station.svg` et `station_A_station_B.svg`, déjà décrits plus haut : le QCM passe de 5 à 8 questions illustrées (7 depuis le 21/12/2026, voir la section suivante). |

## Documents du QCM (21/12/2026, règle d'or n°345)

La carte des interacteurs et le tableau « lire un choix » donnaient la réponse : ils sont retirés du QCM. Deux documents neutres
les remplacent (redessiner : `python3 _outils/document_qcm.py documents_qcm_5e_C2.1.json`).

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_emprunt_messages.svg` | Quatre fiches : deux essais pour emprunter le vélo n° 12. Essai 1. Le téléphone envoie l'identifiant de l'abonnement : 4F7-208. Le serveur de la ville répond : autorisé. La borne déverrouille le vélo. Essai 2, même téléphone, même vélo. Le téléphone envoie la demande sans identifiant. Le serveur de la ville répond : refusé. Le vélo reste verrouillé. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_5e_C2.1.json` — Claude (Opus 5.6), pour ce dépôt, 21/12/2026. Données simulées. | CC0 1.0 | QCM, question « La famille invisible » |
| `Images/doc_releve_devant_la_station.svg` | Quatre fiches, un relevé fait devant la station. L'agent de maintenance ouvre le boîtier et sort un vélo bloqué. La pluie mouille l'écran-lecteur de la borne. Le trottoir porte la station, qui y est vissée. Les vélos ont un cadre bleu ; la borne les verrouille et les libère. | SVG original, dessiné par `_outils/document_qcm.py` à partir de `documents_qcm_5e_C2.1.json` — Claude (Opus 5.6), pour ce dépôt, 21/12/2026. Données simulées. | CC0 1.0 | QCM, question « Ce qui n'en est pas un » |

## Essais prédits (05/12/2026)

Dessins originaux, écrits en code dans la page (aucun fichier image), par l'écosystème Pascal/Claude (Fable), sur l'audit ChatGPT du 04/12/2026 relu point par point. Licence du dépôt, **CC BY-NC-SA 4.0** (règle d'or n°321) ; moteur commun `_outils/essai_predit/`.

| Bloc | Ce que montre le dessin | Source |
|---|---|---|
| `#ep-shenzhen-identifiant` | le téléphone de Léa, le serveur de la ville, la borne et son cadenas, et les messages échangés | `_generation/essais_predits/ep-shenzhen-identifiant.ep` |

## Deux animations redessinées (23/12/2026)

| Dessin | Ce qu'il montre | Origine |
|---|---|---|
| « La pluie sur deux têtes de borne » (dans la page) | Deux têtes de borne sous une averse, le lecteur en coupe ; l'eau reste et entre, ou glisse et tombe. | SVG original, engendré par `_generation/anim_pluie/dessiner.py`. Aucun média extérieur. |
| « Angle vif ou angle arrondi ? » (dans la page) | La borne coupée et vue de dessus, un bras qui touche le coin ; la zone de contact est calculée par la géométrie (un sommet, ou l'arc commun aux deux cercles). | SVG original, engendré par `_generation/anim_angle/dessiner.py`. Aucun média extérieur. |

## Modernisation de la situation Shenzhen — 29 décembre 2026

- `Images/situation_shenzhen_velos_bd.webp` : illustration originale de style BD contemporaine réaliste, générée par IA pour le dépôt ; scène fictive, matériel conservé selon la version antérieure, référence documentaire au pavage et à la végétation de Shenzhen ; aucune donnée réelle de station déduite.
- Référence consultée et inspectée : [Shenzhen Public Bicycles near Xili Lake Station](https://commons.wikimedia.org/wiki/File:Shenzhen_Public_Bicycles_near_Xili_Lake_Station.jpg), そらみみ, 14 septembre 2017, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Illustration originale sous CC BY-SA 4.0 par précaution ; aucun logo ni photographie intégrée à l'identique.
- Ancien visuel `Images/synthese_borne_velos_hangzhou.png` conservé, accessible depuis l'accordéon de comparaison.


## Boucle 11 — lecture vectorielle et portabilité (29/12/2026)

Versions dérivées CC0 1.0, Sentinelle du Continuum ; auteurs et documents d’origine conservés ci-dessus. Aucun dessin documentaire ou résultat de mesure ajouté.

| Version | Original préservé | Gain et contrôle |
|---|---|---|
| `Images/cinq_choix_sur_la_station_b11.svg` | `Images/cinq_choix_sur_la_station.svg` | Texte et valeur de cote rendus explicitement, traits de repères et marqueurs indépendants de CSS. L’élève peut associer chaque numéro au détail réel, sans réponse sur le domaine. |
| `Images/la_station_et_sa_limite_b11.svg` | `Images/la_station_et_sa_limite.svg` | Restaurer uniformément les huit noms et leurs traits de repère sans distinguer intérieur et extérieur. Lire le matériel sans recevoir la réponse sur la frontière du système. |
| `Images/lire_un_choix_de_conception_b11.svg` | `Images/lire_un_choix_de_conception.svg` | Rendre les quatre colonnes et les rangées lisibles, avec la distinction visuelle d’origine matérialisée. Comparer forme, raison, interacteur et domaine sans perdre la relation dans la même ligne. |
| `Images/shenzhen_sainte_luce_b11.svg` | `Images/shenzhen_sainte_luce.svg` | Restaurer les intitulés, les trois lignes et les repères de transfert sans changer le scénario. L’adaptation à la pluie est maintenant une hypothèse à vérifier, pas une certitude. Relire la comparaison de la station simulée et du transfert martiniquais, dans la correction seule. |
| `Images/station_A_station_B_portable_b11.svg` | `Images/station_A_station_B_portable.svg` | Conserver la géométrie à la même échelle ; projection de la cote et repère du trottoir commun, légendes alignées. Comparer deux solutions à partir de la même référence de hauteur, sans classement. |


## Boucle 12 — versions lecture et impression (SVG)

Originals et attribution conservés ; versions dérivées des documents pédagogiques du dépôt, mêmes données, titres et descriptions.
- `doc_emprunt_messages.svg` → `doc_emprunt_messages_b12.svg` : Lire les messages successifs comme des écrans d'une même transaction. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.
- `doc_releve_devant_la_station.svg` → `doc_releve_devant_la_station_b12.svg` : Repérer les valeurs d'observation sans confondre colonne et unité. Édition claire imprimable, alignement par rangée, texte explicite et taille intrinsèque augmentée.


## Boucle 13 — documents pédagogiques vectoriels

Originaux inchangés, mêmes données et attributions. Les variantes de lecture sont intégrées à la ressource et la source d’origine demeure consultable.

- `bete_a_cornes_de_la_station.svg` → `bete_a_cornes_de_la_station_lecture_b13.svg` : Les trois questions sont pleinement lisibles sur 540 px ; deux ellipses et rectangle restent vides, la corne et la flèche sont conservées.
