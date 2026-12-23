# Films 3D « comment ça marche » (`_outils/film_3d/`)

Pascal, 23/12/2026 : « Il faudrait absolument montrer comment l'objet fonctionne » (carte blanche sur la méthode). Ces films remplacent
les neuf « Les pièces, une à une », où un anneau se promenait sur une image fixe.

**La règle du film.** Une pièce n'est nommée qu'**au moment où elle agit**, dans l'ordre du fonctionnement. Le numéro et le nom sont ceux de la
légende de la page. L'élève voit la cause, puis l'effet.

| Fichier | Rôle |
|---|---|
| `kit.js` | l'atelier : matières, formes, flux, ondes, lueurs, caméra, étiquettes, bandeau (lire l'en-tête et les commentaires) |
| `films/<objet>/film.json` | les phrases : `dit` (pour la voix : sigles écrits comme ils se disent) et `ecrit` (le bandeau, 45 signes au plus) |
| `films/<objet>/film.js` | `construire(K)` : le modèle, puis `maj(t)` (le mouvement) et `dessus(t)` (étiquettes, valeurs) |
| `voix.py` | Piper SIWIS : `voix.wav`, `temps.json` (le film se cale sur la voix), `film.fr.vtt` |
| `rendre.mjs` | `--planche` (12 images, 10 s), `--image 3,12.5` (taille réelle), ou le film entier (mp4, webm, jpg) |

```bash
npm i three@0.180.0 dans un dossier à soi ; export THREE_DIR=<…>/node_modules/three
python3 voix.py films/mbot <fr_FR-siwis-medium.onnx> <sortie>/mbot
node rendre.mjs films/mbot <sortie>/mbot --planche      # regarder, corriger, recommencer
node rendre.mjs films/mbot <sortie>/mbot                # le film
```

**Le modèle à suivre** : `films/mbot/`. **Ce qui fait un bon film**
1. 28 à 40 s, 5 à 7 phrases, 12 mots au plus chacune, tutoiement, mots de collégien. Une idée par phrase.
2. L'objet **en marche** dès la première seconde. Jamais plus de 2 s sans mouvement, sauf la dernière image (immobile, toutes les étiquettes).
3. Un boîtier cache la pièce ? Il devient transparent (`voile`) quand elle agit. Une pièce qui agit brille un peu (`briller`).
4. Couleurs du site : **cyan** l'information et les ordres, **orange** l'énergie, **bleu** l'eau, **jaune** l'écho ou le retour. Jamais la couleur seule : l'étiquette dit.
5. Caméra : 4 à 6 vues, glissements de 1,5 à 2 s, l'objet entier dans le cadre au début et à la fin ; on s'approche de la pièce dont on parle.
6. Étiquettes : jamais l'une sur l'autre, jamais sur ce qu'il faut regarder, jamais dans le bandeau (les 100 px du bas). La dernière image les montre toutes.
7. Objets clairs et colorés sur le fond bleu ; détails vrais (vis, câbles, boutons, joints) ; rien ne flotte, rien ne s'interpénètre.
8. Juste : ce qui bouge bouge comme en vrai (sens, ordre, rythme). Un doute sur un fait : le dire plus simplement.
9. Ne pas donner la réponse d'une question posée dans la même activité de la page : la lire avant d'écrire les phrases.
