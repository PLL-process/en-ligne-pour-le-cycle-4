# Films réalistes « Comment ça marche ? » (`_outils/film_3d/`)

Pascal, 23/12/2026 : « Il faudrait absolument montrer comment l'objet fonctionne », « ma référence sont les chaînes scientifiques
américaines comme Discovery », puis « je m'attendais à un film réaliste » (carte blanche sur la méthode, clé de voûte n°397).

**La règle du film.** Une pièce n'est nommée qu'**au moment où elle agit**, dans l'ordre du fonctionnement : l'élève voit la cause, puis
l'effet. Le numéro et le nom sont ceux de la légende de la page.

## La chaîne, d'un texte à un film

| Étape | Fichier | Rôle |
|---|---|---|
| 1 | `films/<objet>/film.json` | où va le film (`page`, `id`), les phrases, l'accroche, le décor photographié, les moments de la bande d'images, la question |
| 2 | `films/<objet>/film.js` | `construire(K)` : le modèle, le mouvement `maj(t)`, les étiquettes `dessus(t)`, les bruits `sons` (`freins.js` : les trois freins d'un coup) |
| | `kit.js` | l'atelier : matières, formes, câbles, flux, mains qui serrent, personnes, caméra, loupe, étiquettes |
| | `films/<objet>/preuves.md` | le registre : ce que le film affirme, ce qui le prouve, ce qu'il simplifie, ce qui doit rester vrai dans chaque plan, la relecture indépendante |
| 3 | `rendre.mjs --planche`, `--image` | l'aperçu rapide (three.js) : regarder, corriger, recommencer |
| | `controle_etiquettes.mjs` | aucune étiquette n'en recouvre une autre ni ne sort de l'image ; les numéros de la dernière image |
| 4 | `actifs.py`, `personnes.mjs`, `textures_maison.py` | rassemblent les lieux, matières et personnes photographiés, tous CC0 (`SOURCES_MEDIAS.md`) ; rien n'est copié au dépôt |
| 5 | `pont.mjs` (`pont.js`) | écrit le film « en nombres » (formes, matières, place de chaque pièce, image par image) et le calque des étiquettes |
| 6 | `realiste.py` | Cycles, le moteur de Blender, suit chaque rayon de lumière : ombres, reflets, verre, peau. 1 à 4 min par image |
| 7 | `melange.py`, `assembler.py` | pellicule, halo, grain, calque ; puis `film.mp4`, `film.webm`, la dernière image, une planche de contrôle |
| 8 | `voix_dialogue.py` | la voix (Nicolas ou Victoria), phrase par phrase, dans les créneaux du film ; une seconde après chaque point ; `prises/` : les sons reçus |
| 9 | `bruitage.py` | les bruits de l'objet, **tous fabriqués par le calcul**, bas, encore plus bas quand la voix parle |
| 10 | `poser.py` | allège le film pour le site (un tiers de moins, à l'œil le même), pose l'affiche, la bande d'images et les repères (n°392), écrit le bloc de la page ; `--bloc`, `--verifier` |
| 11 | `banc_films.mjs`, `banc_page.py` | le premier joue le film dans sa page, à 1 366 et 390 px (question, bande, mots, schéma) ; le second, appelé par le banc d'une séquence, dit ce que la page lui doit : sa place, le silence à l'ouverture, l'impression, le mode mission |

`voix.py` (Piper SIWIS) sert encore à **écrire les créneaux** d'un film neuf, avant d'avoir la voix définitive : `temps.json` dit quand
chaque phrase commence et finit.

```bash
export THREE_DIR=<…>/node_modules/three ACTIFS=<dossier>            # npm i three@0.180.0 ; pip install bpy numpy opencv-python-headless
python3 actifs.py "$ACTIFS" --personnes && node personnes.mjs "$ACTIFS"
python3 voix.py films/pekin <fr_FR-siwis-medium.onnx> <rendus>/pekin                # les créneaux
node rendre.mjs films/pekin <rendus>/pekin --planche --n 24                         # regarder, corriger
node pont.mjs films/pekin <rendus>/pekin --instants 9,21,32 --w 720 --h 507         # trois images réalistes, pour juger la lumière
python3 realiste.py <rendus>/pekin/pont <rendus>/pekin/hdr --ech 16 && python3 melange.py <rendus>/pekin/hdr <rendus>/pekin/pont/calque <rendus>/pekin/vues
python3 voix_dialogue.py decouper prises/lot2.mp3 prises/lot2.json <prises>          # CTC=<modèle d'écoute>, voir l'en-tête
python3 voix_dialogue.py doubler films/pekin <prises> <film calculé> <prêts>/pekin
python3 poser.py <prêts> pekin && python3 ../film_reperes/poser.py
```

## Le calcul des images : sur GitHub

Un film compte environ 1 200 images : des jours sur une petite machine. Pascal a autorisé (« Oui », 23/12/2026) **un seul fichier** de
calcul automatique, `.github/workflows/films-realistes.yml`, **sur la branche `fable/rendu-films`**, qui ne se fusionne jamais.

1. Sur cette branche : `git checkout <branche du film> -- _outils/film_3d`, puis poser `rendu/<film>/temps.json` et `voix.flac`.
2. Écrire les films dans `_outils/film_3d/rendu/commande.json`, pousser : les images se partagent entre seize machines (soixante images chacune).
3. Le film revient dans `rendu/<film>/` (`film.mp4`, `film.webm`, `film.jpg`, `sons.json`, `pastilles.json`, `planche.jpg`).

Un seul calcul attend à la fois : une nouvelle poussée remplace celui qui attendait. Changer la voix ne demande **aucun** nouveau calcul (`doubler`).

**Corriger une étiquette, une coupe, un mot du calque** ne recalcule pas les images : `"reprise": {"<film>": {"run": <numéro>, "faits": "tous"}}` dans
`commande.json`, et `[assembler]` dans le message du commit (ce travail-là ne passe pas dans la file). `"faits": [0, 60]` reprend ces lots et calcule les autres.

**Trois garde-fous**, nés de films ratés : le calque est redessiné et comparé (`pont.mjs`), une pièce répétée sans ses positions est refusée
(`realiste.py`), et le flou de bougé ne traverse plus une coupe (`pont.js` ; `assembler.py` répare un film déjà calculé).

## Un schéma qui se construit avec le film

`film.json` › `chaine` : le SVG (`_outils/regenerer_chaines_energie.py`), son nom, sa légende, et les `scenes` `[phrase, secondes après son début, [blocs]]`.
Modèle : `films/borne_velo/`. Le lecteur de la page fait le reste (`_ressources-communes/film3d/LISEZMOI.md`).

## Ce qui fait un bon film

1. 38 à 50 s, 6 à 8 phrases, 14 mots au plus chacune, tutoiement, mots de collégien. Une idée par phrase, une seconde après chaque point.
2. **La première phrase est une question** que l'image rend intrigante. Rien à montrer tout de suite ? `accroche` : un extrait du film, au ralenti et en
   très gros plan, puis on coupe et l'histoire commence.
3. L'objet **en marche** dès la première seconde. Jamais plus de 2 s sans mouvement, sauf la dernière image (immobile, toutes les étiquettes).
4. Un boîtier cache la pièce ? Il devient transparent (`voile`) quand elle agit. Une pièce qui agit brille un peu (`briller`).
5. Couleurs du site : **cyan** l'information et les ordres, **orange** l'énergie, **bleu** l'eau, **jaune** l'écho. Jamais la couleur seule : l'étiquette dit.
6. Caméra : 4 à 7 vues. On s'approche **très près** de la pièce dont on parle ; on coupe net pour changer de monde, on glisse pour montrer un trajet.
7. **Un bruit par geste**, au moment exact du geste, bas : la voix passe avant tout.
8. **Aucun mot de la voix n'est gravé dans l'image** : la page les écrit sous le film, et celui qu'on entend s'éclaire. L'image ne porte que les noms des pièces.
9. Étiquettes : jamais l'une sur l'autre, jamais sur ce qu'il faut regarder. La dernière image les montre toutes, numérotées (n°176, n°392).
10. Des matières vraies (usure, vis, câbles, joints), un lieu vrai, une main qui serre vraiment ; rien ne flotte, rien ne s'interpénètre.
11. Juste : ce qui bouge bouge comme en vrai (sens, ordre, rythme), et ce qui s'affiche est vrai (« 15 < 15 » est faux : le robot s'arrête à 14 cm).
12. Ne pas donner la réponse d'une question posée dans la même activité de la page : la lire avant d'écrire les phrases.
13. **Une** question d'arrêt (« Que va-t-il se passer ? »), sur la cause, juste avant l'instant important ; l'image arrêtée montre ce que dit la question.
14. Réaliste ne veut pas dire filmé : la page écrit sous chaque film « images calculées par un ordinateur, pas un vrai tournage ».
    Un objet du commerce s'évoque, il ne se copie pas (la carrosserie du robot est dessinée pour le site).

## La voix

Nicolas et Victoria, voix françaises d'ElevenLabs prises par vidIQ, **choisies par Pascal le 23/12/2026** ; une voix par film, un homme puis une femme.
Une voix neuve se fait toujours **écouter à Pascal avant de publier** ; ce qu'elle coûte (un crédit pour cent caractères) se demande avant.
Jamais la voix de Pascal. En secours gratuit : `voix_kyutai.py`, sur la branche de calcul.
