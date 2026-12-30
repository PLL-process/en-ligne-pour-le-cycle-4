# Sources et médias — 5e_C1.3–C1.4

## Médias originaux

| Fichier | Usage | Statut | Poids indicatif |
|---|---|---|---|
| `Images/schema_systeme_information_velos.svg` | Comprendre le rôle des acteurs, données, traitements, réseau et stockage | SVG original créé pour le lot ; aucun média externe | < 3 Ko |
| `Images/arborescence_donnees_velos.svg` | Visualiser l’organisation des dossiers (dossiers dessinés, redessiné le 29/10/2026, règle d’or n°315) | SVG original créé pour le lot ; aucun média externe | < 3 Ko |
| `Images/extrait_donnees_velos.svg` | Réserve : n'est plus affiché depuis le 21/12/2026 (il montrait la réponse de la question) | SVG original créé pour le lot ; aucun média externe | < 4 Ko |
| `Images/capture_corrige_velos_tries.png` | Corrigé de l'activité 3 : le tableur transformé (statut saisi, tri par incidents décroissants), tel que LibreOffice Calc l'imprime — règles d'or n°332 et n°336, 16/11/2026 | capture de Calc fabriquée par `_generation/corrige_tableur.py` (export PDF de la plage, rasterisé par `pdftoppm`, rogné) ; CC0 | 67 Ko |
| `Images/capture_corrige_velos_pdf_filtre.png` | Corrigé de l'activité 3 : la page du PDF filtré (les quatre vélos prioritaires) ; le PDF lui-même, `velos_prioritaires_corrige.pdf`, et le tableur, `donnees_velos_hangzhou_corrige.ods`, sont donnés avec la correction | page du PDF exporté par Calc (même générateur), rasterisée ; CC0 | 41 Ko |
| `Images/doc_tri_incidents_velos.svg` | Document de QCM, à lire pour répondre : Tableau de cinq vélos, données simulées. V-101 : 0 incident, autonomie 82 %. V-112 : 2 incidents, 28 %. V-108 : 3 incidents, 52 %. V-104 : 4 incidents, 47 %. V-106 : 2 incidents, 63 %. | SVG original dessiné par `_outils/document_qcm.py` (`documents_qcm_5e_C1.3.json`), 21/11/2026 ; Données simulées, dites sur le document. | ~3 Ko |
| `Images/doc_trois_fichiers_velos.svg` | Document de QCM, à lire pour répondre : Trois fichiers du projet vélos, données simulées. releves_velos.csv : reçu du service, jamais modifié. moyennes_velos.ods : un calcul du groupe. synthese_velos.pdf : le document à rendre. | SVG original dessiné par `_outils/document_qcm.py` (`documents_qcm_5e_C1.3.json`), 21/12/2026 ; Données simulées, dites sur le document. | ~3 Ko |
| `Images/doc_regle_priorite_v112.svg` | Document de QCM, à lire pour répondre : Deux fiches, données simulées. La règle du service : un vélo est prioritaire si ses incidents valent 3 ou plus, OU si son autonomie est inférieure à 35 %. Vélo V-112 : incidents 2, autonomie 28 %. | SVG original dessiné par `_outils/document_qcm.py` (`documents_qcm_5e_C1.3.json`), 21/12/2026 ; Données simulées, dites sur le document. | ~3 Ko |
| `Images/doc_dossier_projet_velos.svg` | Document de QCM, à lire pour répondre : Le dossier du projet, Hangzhou_velos_groupe3, et ses quatre dossiers. 01_donnees_brutes contient donnees_velos_hangzhou_simulees.csv. 02_analyses contient 2026-07-18_analyse_velos_v02.ods et 2026-07-25_analyse_velos_v03.ods. 03_exports contient velos_prioritaires.pdf. 99_archive est vide. | SVG original dessiné par `_outils/document_qcm.py` (`documents_qcm_5e_C1.3.json`), 21/11/2026 ; Données simulées, dites sur le document. | ~3 Ko |
| `Images/doc_capture_cellule_a1_import.png` | Document de QCM (question 19) : la case A1 et sa barre de formule, qui contient « categorie;date;territoire;indicateur;valeur;unite;na » | **Capture réelle recadrée**, en deux extraits superposés, sans retouche d'aucun pixel, de `3e/3e_C1.1/Images/geste_tableur_1c_ouvrir_erreur_separateur.png` (LibreOffice Calc 26.2.5.2, poste de Pascal, 12/09/2026, CC0) ; 21/11/2026 | 6 Ko |

Les SVG sont locaux, légers, imprimables en niveaux de gris et possèdent un titre, une description ou un texte alternatif dans les pages HTML.

## Données

`donnees_velos_hangzhou_simulees.csv` est un jeu entièrement inventé pour l’apprentissage. Les stations, identifiants et valeurs ne décrivent aucun service réel. Le fichier ne contient aucune donnée personnelle.

Le corrigé de l'activité 3 en dérive (16/11/2026) : `donnees_velos_hangzhou_corrige.ods` (statut saisi, trié, filtré) et `velos_prioritaires_corrige.pdf`, fabriqués par LibreOffice Calc via `_generation/corrige_tableur.py` ; mêmes données inventées, CC0.

## Inspiration CRCN / PIX

Le *Cahier PIX 2026* a été consulté uniquement pour la progressivité des niveaux et les repères associés aux compétences CRCN 1.2 et 1.3. Aucun exercice, tableau, illustration ou correction éditoriale n’est reproduit. Les scénarios, données, consignes, corrections et médias du lot sont originaux.

## Retrait des anciens médias

Les sept fichiers `image_extraite_01.png` à `image_extraite_07.png`, lourds et sans documentation de licence suffisante, sont retirés du lot. Ils sont remplacés par les trois SVG originaux ci-dessus.

## Le huitième PNG, resté derrière (31/08/2026)

La section ci-dessus annonce le retrait des fichiers `image_extraite_01.png` à
`image_extraite_07.png`, « lourds et sans documentation de licence suffisante ». Sept commits
les ont retirés un par un. **`image_extraite_08.png` est resté** — 151 Ko, 662 × 259 px,
affiché par aucune page du lot.

Ouvert et regardé : c'est un **extrait de manuel scolaire** — une capture annotée d'un
gestionnaire de fichiers Windows, avec la légende « DOC. Visualisation d'un dossier dans un
gestionnaire de fichiers » dans la mise en page d'un éditeur. C'est exactement ce que la règle
images v2 interdit, et exactement le motif du retrait des sept autres.

Il est retiré à son tour. Le fichier reste dans l'historique git si la décision doit être
revue : `git show <commit-parent>:.../Images/image_extraite_08.png`.

## Six SVG présents mais employés par aucune page (relevé du 31/08/2026)

Ces six fichiers sont des **créations originales (Fable, CC0)**, du SVG écrit à la main, sans
raster embarqué ni référence distante. Ils sont documentés ici pour que leur licence ne dépende
de personne. Mais **aucune page du lot ne les affiche** — le lot n'emploie que les trois SVG du
tableau initial :

| Fichier | Titre porté par le SVG | Poids |
|---|---|---|
| `Images/systeme_information_cdi.svg` | Système d'information du CDI | ~2 Ko |
| `Images/arborescence_fichiers.svg` | Arborescence de fichiers | ~3 Ko |
| `Images/local_serveur_distant.svg` | Stockage local et serveur distant | ~2 Ko |
| `Images/capacites_stockage.svg` | Comparaison de capacités de stockage | ~2 Ko |
| `Images/strategie_sauvegarde.svg` | Stratégie de sauvegarde (copier / restaurer, redessiné le 29/10/2026, règle d’or n°315) | ~3 Ko |
| `Images/programme_python_annote.svg` | Programme Python annoté | ~2 Ko |

Deux d'entre eux — `arborescence_fichiers.svg` et `local_serveur_distant.svg` — traitent
précisément le sujet de l'extrait de manuel retiré ci-dessus. Ils sont peut-être les
remplaçants annoncés, dessinés puis jamais câblés dans la séquence. À trancher, pas à deviner.
`_outils/controle_medias.py` les compte et les nomme sans les refuser.

## Image générée par IA (Canva) pour la situation déclenchante (05/11/2026)

Elle montre le problème de la séquence, jamais sa solution. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/situation_fichiers_melanges.png` | Un bureau en désordre : un ordinateur portable dont l'écran est couvert de fichiers, des feuilles de tableaux éparpillées, des notes adhésives, une clé USB. PNG 1 536 × 1 024, 2.1 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 05/11/2026. Demande : « Realistic photo, top-down view of a cluttered school desk: a laptop showing a messy folder full of file icons with unreadable names, scattered printed spreadsheets, sticky notes, a USB stick and a bicycle key, everything mixed up, no people, no readable text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) ; carte de la synthèse élève (09/12/2026) |


## 27/12/2026 — Situation déclenchante Hangzhou, illustration documentée

Pascal a validé le comparatif avant/après à 20 h 21 (Martinique). L'ancienne image `Images/situation_fichiers_melanges.png` (blob b15c00d3e2c9fc1796266e0b16114c4b18d31dfc) est conservée à l'identique, notamment pour les éventuels usages dans la synthèse. Nouvelle illustration IA originale, **scène et écran fictifs**, `Images/situation_fichiers_hangzhou_premium.png`, PNG 1536 × 1024, SHA256 a35007ac0dc2ec32529f20f1d59ec077301b506e51134ce490e94a7ed78436d8. Elle montre l'équipe qui compare des fichiers et des tableaux, avec des vélos en arrière-plan, sans révéler le classement attendu.

Références documentaires effectivement consultées et examinées, non reproduites :
- Payton Chung, 21 janvier 2011, [station de vélos partagés près du lac de l'Ouest](https://commons.wikimedia.org/wiki/File:Hangzhou_bike_sharing_station.jpg), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), SHA256 bb2ad82124069a0f701d5d2cc0136cc6fe9cef3e22c36d6c735e916e45d0f867 (référence historique des vélos rouges à panier).
- Benteds, juin 2026, [abords de la station Wujiang Road](https://commons.wikimedia.org/wiki/File:Elevator_exit_of_Wujiang_Road_Station_and_a_Hangzhou_Public_Bicycle_rental_under_maintenance,_202606.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), SHA256 66aaf2d0513e10cff844e198bd2eb9ec7b140dced668c9029067fdbb6e35ee60 (végétation et architecture environnante uniquement, pas copie de l'image ni de son cadrage). Aucun lieu scolaire réel ni élève identifiable représenté.


## Boucle 11 — documents à lire, versions accessibles

Les versions ci-dessous sont des adaptations vectorielles originales CC0 des documents déjà référencés, créées par la Sentinelle du Continuum le 29/12/2026. Aucune photographie ni capture réelle : contenus et sources des documents originaux conservés. Le générateur `_outils/document_qcm.py` continue de produire les SVG d’origine ; seules les références de lecture utilisent les variantes.

| Variante | Original conservé | Amélioration |
|---|---|---|
| `Images/doc_dossier_projet_velos_premium_b11.svg` | `Images/doc_dossier_projet_velos.svg` | Arborescence à retrait constant et liens graphiques parent/enfant ; fichiers et dates conservés sans couper un nom. |
| `Images/doc_regle_priorite_v112_premium_b11.svg` | `Images/doc_regle_priorite_v112.svg` | Règle séparée graphiquement des observations ; OU reste typographiquement lisible, aucun critère n’est mis en vert. |
| `Images/doc_tri_incidents_velos_premium_b11.svg` | `Images/doc_tri_incidents_velos.svg` | Tableau aligné, rangées alternées et colonnes distinctes ; ordre de départ volontairement inchangé pour laisser faire le tri. |
| `Images/doc_trois_fichiers_velos_premium_b11.svg` | `Images/doc_trois_fichiers_velos.svg` | Nom complet en première ligne et description d’usage en deuxième avec séparation stable, sans imposer de dossier. |


## Boucle 13 — documents pédagogiques vectoriels

Originaux inchangés, mêmes données et attributions. Les variantes de lecture sont intégrées à la ressource et la source d’origine demeure consultable.

- `arborescence_donnees_velos.svg` → `arborescence_donnees_velos_lecture_b13.svg` : Arbre vertical avec ligne de branche commune et niveaux alignés : les quatre dossiers et leurs rôles deviennent lisibles sur un écran étroit.
- `schema_systeme_information_velos.svg` → `schema_systeme_information_velos_lecture_b13.svg` : Deux parcours et six blocs sur 540 px au lieu de 960 : les six relations fléchées restent identiques, la lecture est verticale.
