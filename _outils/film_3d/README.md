# Films 3D « Comment ça marche ? » (`_outils/film_3d/`)

Pascal, 23/12/2026 : « Il faudrait absolument montrer comment l'objet fonctionne », puis « ma référence sont les chaînes scientifiques
américaines comme Discovery » (carte blanche sur la méthode). Ces films remplacent les neuf « Les pièces, une à une », où un anneau se
promenait sur une image fixe.

**La règle du film.** Une pièce n'est nommée qu'**au moment où elle agit**, dans l'ordre du fonctionnement : l'élève voit la cause, puis l'effet.
Le numéro et le nom sont ceux de la légende de la page.

| Fichier | Rôle |
|---|---|
| `kit.js` | l'atelier : matières, formes, flux, ondes, lueurs, caméra, étiquettes ; le rendu (ombres douces, flou de mouvement, arrière-plan flou) |
| `films/<objet>/film.json` | où va le film (`page`, `id`), les phrases, l'accroche, les moments de la bande d'images, la question |
| `films/<objet>/film.js` | `construire(K)` : le modèle, puis `maj(t)` (le mouvement), `dessus(t)` (étiquettes) et `sons` (les bruits, calés sur les gestes) |
| `films/<objet>/temps.json` | quand chaque phrase et chaque mot sont dits (copié à la pose : la page en dépend) |
| `prononciation.json` | les phonèmes des mots que la voix lit mal (LED, CyberPi, mBot2) : dans `film.json`, on écrit le mot juste |
| `voix.py` | Piper SIWIS : `voix.wav`, `temps.json`, sous-titres ; avec `--oreille`, une machine réécoute chaque prise et garde la mieux comprise |
| `bruitage.py` | les bruits de l'objet (clac, eau, moteur, vent…), **tous fabriqués par le calcul** : aucun son emprunté |
| `rendre.mjs` | `--planche` (vite), `--image 3,12.5` (taille réelle), ou le film entier (interrompu ? il reprend) ; `--mixer` refait seulement le son |
| `poser.py` | copie le film, l'affiche, la bande d'images et les repères (n°392), écrit le bloc de la page ; `--bloc`, `--verifier` |

```bash
npm i three@0.180.0 dans un dossier à soi ; export THREE_DIR=<…>/node_modules/three
pip install piper-tts onnx sherpa-onnx scipy      # et le modèle « sherpa-onnx-whisper-small » (GitHub, k2-fsa) pour l'oreille
python3 voix.py films/mbot <fr_FR-siwis-medium.onnx> <rendus>/mbot --prises 6 --oreille <…/sherpa-onnx-whisper-small>
node rendre.mjs films/mbot <rendus>/mbot --planche --n 24     # regarder, corriger, recommencer
node rendre.mjs films/mbot <rendus>/mbot                      # le film entier : 10 à 25 min
python3 poser.py <rendus> mbot && python3 ../film_reperes/poser.py
```

**Le modèle à suivre** : `films/mbot/` (court) ; `films/jardin/` (complet : coupe, loupe, jauge).

**Ce qui fait un bon film**
1. 35 à 44 s, 6 à 8 phrases, 14 mots au plus chacune, tutoiement, mots de collégien. Une idée par phrase.
2. **La première phrase est une question** que l'image rend intrigante (« Un carton, droit devant. Comment le robot va-t-il l'éviter ? »).
   Rien à montrer tout de suite ? `accroche` : un extrait du film, au ralenti et en très gros plan, puis on coupe et l'histoire commence.
3. L'objet **en marche** dès la première seconde. Jamais plus de 2 s sans mouvement, sauf la dernière image (immobile, toutes les étiquettes).
4. Un boîtier cache la pièce ? Il devient transparent (`voile`) quand elle agit. Une pièce qui agit brille un peu (`briller`).
5. Couleurs du site : **cyan** l'information et les ordres, **orange** l'énergie, **bleu** l'eau, **jaune** l'écho. Jamais la couleur seule : l'étiquette dit.
6. Caméra : 4 à 7 vues. On s'approche **très près** de la pièce dont on parle ; on coupe net pour changer de monde, on glisse pour montrer un trajet.
7. **Un bruit par geste**, au moment exact du geste, bas : la voix passe avant tout.
8. **Aucun mot de la voix n'est gravé dans l'image** : la page les écrit sous le film, et celui qu'on entend s'éclaire. L'image ne porte que les noms des pièces.
9. Étiquettes : jamais l'une sur l'autre, jamais sur ce qu'il faut regarder. La dernière image les montre toutes, numérotées (n°176, n°392).
10. Objets clairs et colorés sur le fond bleu ; détails vrais (vis, câbles, joints) ; rien ne flotte, rien ne s'interpénètre.
11. Juste : ce qui bouge bouge comme en vrai (sens, ordre, rythme), et ce qui s'affiche est vrai (« 15 < 15 » est faux : le robot s'arrête à 14 cm).
12. Ne pas donner la réponse d'une question posée dans la même activité de la page : la lire avant d'écrire les phrases.
13. **Une** question d'arrêt (« Que va-t-il se passer ? »), sur la cause, juste avant l'instant important, entre deux phrases ; la bonne réponse n'est pas toujours à la même place.
