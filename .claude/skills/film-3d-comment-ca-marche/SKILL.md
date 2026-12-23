---
name: "film-3d-comment-ca-marche"
description: "Faire ou refaire un film court qui montre comment un objet technique fonctionne (3D rendue par le code, voix SIWIS réécoutée par une machine, bruits fabriqués, question au début, arrêt « Que va-t-il se passer ? », bande d'images à toucher). À utiliser pour tout film neuf sur un objet du site, quand une animation ne fait que nommer des pièces, ou quand Pascal demande de « montrer comment ça marche », façon documentaire scientifique."
---

# Un film qui montre comment ça marche (clé de voûte n°397)

Pascal, 23/12/2026 : « Il faudrait absolument montrer comment l'objet fonctionne » ; « ma référence sont les chaînes scientifiques américaines comme
Discovery » ; « faire une synthèse de l'existant qui nous concerne et innover afin de mieux faire ».

**La règle.** Un film sur un objet technique le montre **en train de fonctionner** : une cause, puis son effet. Une pièce n'est nommée qu'au moment où elle
agit. Un film qui entoure des pièces une à une sur une image fixe ne montre rien : c'est le travail de la légende.

Tout est dans `_outils/film_3d/README.md` (outils, commandes, les treize points d'un bon film) et `_ressources-communes/film3d/LISEZMOI.md` (le lecteur
de la page). Modèles à suivre : `_outils/film_3d/films/mbot/` et `films/jardin/`.

## L'ordre du travail

1. **Lire la page** : la légende (numéros et noms), les questions de l'activité (le film ne souffle pas leur réponse), le niveau.
2. **Écrire les phrases** dans `film.json` : une question d'abord, puis le trajet de la cause à l'effet. Mots justes ; la prononciation va dans `prononciation.json`.
3. **La voix** : `voix.py … --prises 6 --oreille …`. Une phrase mal entendue par la machine le sera par l'élève : la réécrire, pas la répéter.
4. **Modéliser et animer** (`film.js`) : planche, regarder, corriger, au moins quatre fois ; puis des images en taille réelle aux moments clés.
5. **Les bruits** (`sons` dans `film.js`) : un par geste, à l'instant du geste.
6. **Rendre** (10 à 25 min), poser (`poser.py`), reposer les repères (`film_reperes/poser.py`).
7. **Essayer dans la page** : une image de la bande, la question, « À toi de raconter », à 1366 et 390 px, en mode mission.
8. **Faire écouter à Pascal avant de publier** : une machine ne juge ni le ton ni le goût.

## Les erreurs déjà faites

- Écrire dans l'image une phrase différente de celle qu'on entend : l'élève lit l'une, entend l'autre.
- Afficher « d = 15 cm » et « 15 < 15 ? Oui » : tout ce qui s'affiche doit être vrai.
- Numéroter la bande d'images : ses numéros se confondent avec ceux des pièces.
- Un film plus haut que l'écran : on touche une image, et le film joue hors de vue.
