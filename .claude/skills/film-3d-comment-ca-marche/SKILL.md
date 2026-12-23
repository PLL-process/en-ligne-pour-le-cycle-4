---
name: "film-3d-comment-ca-marche"
description: "Faire ou refaire un film réaliste qui montre comment un objet technique fonctionne (images calculées par Blender Cycles sur GitHub, voix Nicolas ou Victoria, une seconde de silence après chaque point, bruits fabriqués, question au début, arrêt « Que va-t-il se passer ? », bande d'images à toucher). À utiliser pour tout film neuf sur un objet du site, quand une animation ne fait que nommer des pièces, ou quand Pascal demande de « montrer comment ça marche », façon documentaire scientifique."
---

# Un film qui montre comment ça marche (clé de voûte n°397)

Pascal, 23/12/2026 : « Il faudrait absolument montrer comment l'objet fonctionne » ; « ma référence sont les chaînes scientifiques américaines comme
Discovery » ; « faire une synthèse de l'existant qui nous concerne et innover afin de mieux faire » ; « je m'attendais à un film réaliste ».

**La règle.** Un film sur un objet technique le montre **en train de fonctionner** : une cause, puis son effet. Une pièce n'est nommée qu'au moment où elle
agit. Un film qui entoure des pièces une à une sur une image fixe ne montre rien : c'est le travail de la légende.

Tout est dans `_outils/film_3d/README.md` (la chaîne, les commandes, les quatorze points d'un bon film), `_outils/film_3d/SOURCES_MEDIAS.md` (ce qui est
emprunté) et `_ressources-communes/film3d/LISEZMOI.md` (le lecteur de la page). Modèles à suivre : `films/pekin/` (accroche, coupe, flux) et `films/mbot/`.

## L'ordre du travail

1. **Lire la page** : la légende (numéros et noms), les questions de l'activité (le film ne souffle pas leur réponse), le niveau.
2. **Écrire les phrases** dans `film.json` : une question d'abord, puis le trajet de la cause à l'effet. Mots justes.
3. **Les créneaux** : `voix.py` (SIWIS) les pose ; ils ne bougent plus, la vraie voix s'y glisse ensuite.
4. **Modéliser et animer** (`film.js`) : planche three.js, regarder, corriger, au moins quatre fois.
5. **Juger la lumière** : trois ou quatre images réalistes (`pont.mjs --instants`, `realiste.py`), aux moments de contact et sur la dernière image.
6. **Calculer** sur GitHub (branche `fable/rendu-films`, jamais fusionnée) ; regarder la planche et chaque coupe (`planche.jpg`).
7. **La voix** : Nicolas ou Victoria, en alternance ; écouter à la machine, puis **faire écouter à Pascal avant de publier**. Demander avant de dépenser des crédits.
8. **Les bruits** (`sons` dans `film.js`) : un par geste, à l'instant du geste.
9. **Poser** (`poser.py`), reposer les repères (`film_reperes/poser.py`), écrire la ligne des médias (elle est engendrée : la relire).
10. **Essayer dans la page** : une image de la bande, la question, « À toi de raconter », à 1366 et 390 px, en mode mission.

## Les erreurs déjà faites

- Écrire dans l'image une phrase différente de celle qu'on entend : l'élève lit l'une, entend l'autre.
- Afficher « d = 15 cm » et « 15 < 15 ? Oui » : tout ce qui s'affiche doit être vrai.
- Arrêter le film sur « 16 cm » quand la question dit « la boîte est à 14 cm » : l'arrêt se cale sur l'image, pas sur la fin de la voix.
- Laisser la bande d'images visible pendant la question : ses titres donnaient la réponse.
- Oublier `data-loupe="non"` : toucher une image ouvrait la loupe de la page au lieu du film.
- Numéroter la bande d'images : ses numéros se confondent avec ceux des pièces.
- Un film plus haut que l'écran : on touche une image, et le film joue hors de vue.
- Une main posée à plat sur un levier : les doigts se ferment phalange par phalange (`tendre(…, { rayon })`), sinon le geste sonne faux.
- Copier la carrosserie d'un produit du commerce : on dessine la nôtre, avec les mêmes fonctions.
- Presser la voix pour tenir dans l'image : on ralentit le film (`tempo`), jamais la phrase dite trop vite.
