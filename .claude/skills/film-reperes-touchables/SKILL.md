---
name: "film-reperes-touchables"
description: "Clé de voûte n°392 : dans un film ou un objet 3D du dépôt qui montre des pastilles numérotées, l'élève touche un numéro et lit le nom de la pièce. À utiliser pour tout film ou objet 3D neuf ou refait qui numérote des pièces (Blender, Manim, Remotion, three.js), à chaque audit d'une page à film ou à objet 3D, et quand une affiche change."
---

# Les numéros d'un film se touchent (clé de voûte n°392)

Pascal, 20/12/2026 : « Est-ce possible : toucher les numéros du film et on a sa désignation ? », puis « on devrait créer
ce skill et une clef de voûte. On devrait aussi rendre cela possible dans les anciennes vidéos ».

**La règle.** Un film qui numérote des pièces (pastilles 1, 2, 3…) laisse l'élève **toucher** chaque numéro quand le
film est arrêté sur une image qui les montre — l'affiche, avant de lancer, et la dernière image (n°176). Le nom s'affiche
dans une bulle, dans l'image ; il est lu dans la **légende numérotée de la page** (n°119, n°178 : la légende écrite
reste la référence, la bulle ne fait que l'amener sous le doigt). Pendant la lecture, rien ne recouvre le film.

**Les objets 3D aussi** (Pascal, 20/12/2026 : « Les numéros des objets en 3D aussi doivent être pareillement
nomenclaturés », « Partout »). Chaque `<figure class="o3d">` (vue commune `_ressources-communes/objet3d/`) :
- **l'image fixe** (ses deux affiches, `…_affiche.png` et `…_affiche_etroite.png`) porte des boutons comme un film
  arrêté ; dans `reperes.json`, l'entrée donne sa `taille` [largeur, hauteur] et ses `estompes` (pastilles estompées,
  pièce cachée, que le détecteur ne voit pas) ; la couche suit la partie de la figure où l'image est dessinée ;
- **la vue qu'on fait tourner** : un toucher sans glisser sur une pastille du moteur (`.o3d-pastille`) affiche son nom ;
  un glisser qui part d'un numéro tourne toujours l'objet ; au clavier, les pastilles prennent le focus (Entrée).
- Le nom vient de la légende `<ol>` qui suit la figure : le texte en **gras** de chaque ligne, sinon la ligne entière.
- **Relever les positions d'un objet neuf** : ouvrir la vue dans Chromium et lire la place de chaque `.o3d-pastille`
  (même direction que l'affiche), puis la recaler sur les disques que trouve `detecter.pastilles_o3d()` ; reporter
  les deux affiches. `controle_film_reperes.py` refuse une affiche d'objet 3D à pastilles absente de `reperes.json`.
- Une page **engendrée** reçoit le bloc par son générateur : `build_tp.py` (atelier CAO) appelle
  `poser.poser_texte(page)` en dernier.

## Comment c'est fait (source unique : `_outils/film_reperes/`)

| Fichier | Rôle |
|---|---|
| `reperes.json` | par affiche (nom du fichier) : `[numéro, x, y]` de chaque pastille, en pixels d'une image 960 × 676 |
| `detecter.py` | trouve les disques blancs de l'affiche ; `--planche` sort une planche à lire à l'œil (les numéros ne sont pas lus par la machine) |
| `reperes.js`, `reperes.css` | le moteur : un bouton transparent sur chaque pastille, une bulle, la légende lue dans `ol.s3d-liste`, `ol.f3d-liste` ou `ol.tpa-3d-liste` (attribut `value`, sinon le rang) ; un film dont l'affiche change (trois freins, trois appareils) suit son affiche |
| `poser.py` | pose le bloc avant `</body>` dans toute page qui nomme une affiche de `reperes.json` ; `--verifier` |
| `_outils/controle_film_reperes.py` | R1 affiche à pastilles absente de `reperes.json` · R2 bloc absent ou pas à jour · R3 repère hors de toute pastille (affiche refaite) |

## Ajouter un film

1. Le film finit sur son **image complète, pastilles comprises** (n°176) ; l'affiche est cette image.
2. `python3 _outils/film_reperes/detecter.py Images/<affiche>.jpg --planche /tmp/planche.png`, regarder la planche,
   écrire `[numéro, x, y]` dans `reperes.json` (une fausse pastille — un socle clair — ne s'écrit pas).
3. La page porte une légende numérotée (`ol.s3d-liste` et `<li value="n">` quand des numéros manquent).
4. `python3 _outils/film_reperes/poser.py` puis `python3 _outils/controle_film_reperes.py`.
5. Vérifier au navigateur : avant de lancer, toucher un numéro donne « n — son nom » ; pendant la lecture, rien.

Mieux : un générateur qui connaît la place de ses pastilles (Manim, Remotion, `habiller.py` de Blender) écrit lui-même
ses repères ; `detecter.py` reste pour les films déjà faits.

## Les films équipés (20/12/2026)

Lampadaire (5e_C4.1, 13 repères), jardin (4e_C4.1, 12), station d'alerte (3e_C4.3 et 3e_C5.1, 16 : les numéros 8 et
10 ne sont pas dans l'image), trois freins (5e_C1.2, 3 × 5), trois appareils (5e_C1.1, 4 + 3 + 4). Les films « sans
numéros » (5e_C5.1, 5e_C6.1) n'ont rien à toucher.

**Non vérifié** : un vrai téléphone ; un élève.
