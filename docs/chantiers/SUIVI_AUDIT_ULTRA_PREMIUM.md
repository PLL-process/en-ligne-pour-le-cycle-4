# Suivi — ce qui reste de l'audit « Ultra-premium total » (05/12/2026)

Relecture complète : `docs/audits/AUDIT_ULTRA_PREMIUM_TOTAL_2026-12-05.md`. Ce suivi ne garde que les remarques
**retenues et pas encore faites**. Une ligne = une PR (une séquence ou un objet), prise après lecture de
`CHANTIERS_EN_COURS.md` (n°383) et réservée ; la ligne passe à « fait <date> (#PR) ».

Pour un objet 3D : skill `threejs-objet-3d-pedagogique` (vue commune `_ressources-communes/objet3d/`, modèle glTF
fabriqué par script dans Blender — `pip install bpy` suffit dans une session cloud), modèle **simplifié aux couleurs
du schéma**, jamais photoréaliste ; la 3D s'ajoute au schéma, elle ne le remplace pas ; pastilles = mots du schéma.
Modèle à suivre : le presse-papier de l'atelier CAO (`atelier-cao/_generation/objet_3d_presse_papier/`).

| # | Quoi | Où | Pourquoi tourner l'objet apprend quelque chose | État |
|---|---|---|---|---|
| 1 | Presse-papier « dé sur socle », avec la coupe | atelier CAO, quatre TP | voir le dé enfoncé dans le socle, les points creusés, le profil du socle : ce que « Voir en coupe » montre dans Onshape | fait 05/12/2026 (#1143) |
| 2 | Jardin connecté : bac, sonde, pompe, relais, carte, réservoir | 4e_C9.1 (puis 4e_C4.1, 4e_C5.1 par lien) | où est la sonde dans la terre, où passe l'eau, ce que le relais commande | fait 08/12 (#1176 ; liens #1180) |
| 3 | Lampadaire solaire | 5e_C4.1, 5e_C5.1, 5e_C6.1 | la batterie dans le coffret fixé au mât, le capteur sous la tête | fait 08/12 (#1177 ; liens #1179) |
| 4 | mBot2 : capteur ultrason, cartes, moteurs | 3e_C9.1 (TP mBot2 Python) | situer le capteur et ses deux « yeux » (émetteur, récepteur) | fait 08/12 (#1175) |
| 5 | Station d'alerte cyclonique | 3e_C4.3 (avec `station_en_pieces`) | le mât, l'anémomètre, la girouette, le boîtier | fait 08/12 (#1174) |
| 6 | Bornes de Hangzhou et de Pékin | 4e et 3e, thème 1 | ce que l'usager voit et ce que la borne cache | fait 08/12 (#1172 Pékin, #1173 Hangzhou) |
| 7 | Coupes de composants : DEL, résistance, capteur, carte | thème 2, C4 | l'intérieur d'un composant ne se voit qu'en coupe | fait 08/12 (#1178 ; accès #1181) |
| 8 | Exécution pas à pas dans l'éditeur Python commun : la ligne en cours, la valeur des variables | `_ressources-communes/editeur-python/` (transversal), puis 3e_C9.1 et 4e_C9.1 | voir la variable changer à chaque ligne (la « boîte » de 5e_C9.1) | fait 10/12 (`fable/editeur-python-pas-a-pas`) — 👣 dans tous les éditeurs ; appels en 3e_C9.1 (activité 4) et 4e_C9.1 (activité 3) |
| 9 | Règle n°384 : poser le bloc dans les pages tenues par d'autres sessions le 05/12/2026 | `_outils/hors_ligne/en_attente.txt` (48 pages) | — | fait 05/12/2026 (25 avec #1142, 23 avec la PR `fable/hors-ligne-complement`) |

## Relais du 8 décembre — modélisations 3D

**Point de reprise.** La vue commune, le presse-papier CAO et l'établi de fabrication existaient déjà (PR #1143 et #1148).
Le film du lampadaire ne se confond pas avec une vue manipulable ; la figure « station en pièces » ne se confond pas
avec une rotation libre. Ces supports ont été conservés. Le suivi publié et les branches GitHub ne montraient pas
les vues n°2 à 7 terminées ; les fichiers privés d'une session Claude ne sont pas un état publié.

| Maquette | Ce que l'élève peut examiner | Banc 3D |
|---|---|---:|
| Jardin 4e | Sonde plantée dans la terre, eau du réservoir au bac, relais distinct de la carte. | 35/35 |
| Lampadaire 5e | Détecteur sous la tête ; batterie cachée dans le coffret fixé au mât, accessible par une coupe. | 45/45 |
| mBot2 3e | Face avant et deux ouvertures du capteur, carte, CyberPi et moteurs ; avant l'essai sur l'écho. | 35/35 |
| Station 3e | Anémomètre pour la vitesse du vent, girouette pour la direction, mât et boîtier. | 35/35 |
| Hangzhou 4e | Du côté usager au verrou et à la carte interne ; coupe de principe, non contractuelle. | 45/45 |
| Pékin 3e | Du bac de sortie à l'imprimante et au rouleau, sans modifier l'activité sur l'ordre des actions. | 45/45 |
| Composants 5e | DEL, résistance à couche, photorésistance, carte : de l'enveloppe aux parties internes. Croquis de vérification. | 47/47 |

**Contrôles effectués.** 287 contrôles dédiés : vrais fichiers dans Chromium à 390 et 1 280 px, réseau coupé,
glisser, flèches, retour, coupe et déplacement du plan lorsque prévus, affiche sur papier et sans WebGL.
Les six volets intégrés ont aussi été atteints par leur lien direct en mode Mission. Les maquettes sont simplifiées
et sans échelle ; les bornes représentent un agencement possible. Ce ne sont ni des plans de montage ni des simulations
du programme. La fluidité sur les ordinateurs du collège reste à essayer en classe.

**Passation.** Chaque PR indique le fichier de séquence, la figure, les affiches et le générateur Blender du lot.
Même lecteur que Claude, sans changement transversal ; aucune modification des questions, barèmes,
algorigrammes, films ou simulations. L'éditeur Python pas à pas (n°8) est un chantier distinct ; il n'a pas été modifié.
Le fil X de synthèse n'a pas pu être consulté directement ; le parti pris reste une question d'observation par geste
et le repérage au même endroit que la vue.

**Non-régression mBot2** : 104/104 contrôles sur le TP Python existant, en plus du contrôle 3D.
