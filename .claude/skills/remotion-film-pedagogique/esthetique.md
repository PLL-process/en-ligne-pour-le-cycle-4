# L'esthétique d'un film du dépôt : ce que nous reprenons de cinetic

Ajouté le 20/12/2026. Pascal, sur `github.com/Leonxlnx/cinetic` : « qu'en penses-tu ? Si c'est positif, installe-le »,
puis, après l'avis réservé de Claude (un outil de films publicitaires) : « Mais l'esthétique liée pourrait être
bénéfique ».

**Décision prise sur la carte blanche du 05/12/2026.** cinetic n'est pas installé tel quel. Il sert à réaliser des
films de lancement de produit : marque, logos de sociétés, musique de synthèse, publicité. Il pèse 372 fichiers et
demande Node 22, ffmpeg, Chromium et sept bibliothèques Python. Son exigence de goût, elle, sert un film d'élève. Ce
fichier la reprend **en nos mots**, filtrée par nos règles d'or. Source lue : `skills/cinetic/references/taste.md` et
`type.md` (commit `3f7836b`, 19/12/2026), licence MIT, © 2026 Leonxlnx. Rien n'en est recopié mot pour mot.

Nos règles d'or priment toujours : n°175 (ni boucle ni lecture seule), n°176 (dernière image = image complète, tenue
1,5 s), n°119 et n°178 (rien d'essentiel dans le seul mouvement, légende écrite dans la page), n°310 (chaîne
fonctionnelle), n°348 (les mots et les couleurs du site), n°378 (moins à lire), n°381 (une couleur dit la même chose
partout).

## Ce que nous reprenons

1. **Un seul sujet par image.** À chaque instant, l'œil sait où regarder : l'élément le plus contrasté est celui
   dont on parle, le reste l'accompagne. Ni trois choses qui se disputent l'image, ni un petit mot seul sur un fond
   vide.
2. **Une chose à lire à la fois.** Deux à six mots à l'écran en même temps (le plus souvent deux à quatre). Une phrase
   reste lisible le temps qu'il faut : **nombre de mots ÷ 3 + 0,5 s** au moins. Pour nos élèves, qui lisent lentement
   (n°378), on compte **le double**.
3. **Pas de texte en brouillard.** Aucun mot flou, fantôme ou minuscule derrière un autre ; aucun mur de lignes
   illisibles. Un texte qu'on ne peut pas lire ne se montre pas.
4. **Des recadrages propres.** Aucun mot coupé par le bord ; ce qui compte reste à 8 % au moins de chaque bord.
5. **Un fond net.** Une couleur unie et propre, une vraie image ou une scène dessinée. Pas de dégradé pâle, de halo,
   de grain ou de coins assombris.
6. **Une couleur d'accent, et seulement pour un sens.** Elle couvre un dixième de l'image au plus. Chez nous, ce sens
   est déjà fixé : les couleurs des énergies et de l'information du site (n°381, `_outils/jetons/palette.json`).
7. **Un mouvement doux, jamais à l'arrêt sec.** Une arrivée parcourt presque tout son trajet dans les premières images
   puis se pose longuement (courbe « exponentielle »). Rien ne démarre d'un coup, rien ne s'arrête net. Pas de rebond
   sur un nombre, une flèche ou une barre ; pas d'écran qui tremble, pas de flash.
8. **Des sorties franches.** Un texte ne s'efface pas en remontant : il est remplacé par ce qui arrive, une coupe
   nette ou un masque qui se referme.
9. **Les liaisons portent le sujet.** D'un plan au suivant, l'objet qu'on regardait continue (un bloc devient le
   suivant, une flèche mène au plan d'après), ou la coupe est franche. Presque jamais de fondu enchaîné.
10. **Une typographie décidée.** Une seule police sans empattement (la nôtre : `Inter, "Segoe UI", Arial`), graisse
    400 à 550. Majuscule seulement en début de phrase. Ni petites capitales, ni lettres espacées, ni lettres qui
    arrivent écartées puis se resserrent, ni sur-titre au-dessus du titre.
11. **Pas de point final animé ou coloré**, pas de point d'exclamation.
12. **Ni effet empilé ni décor de modèle.** Ni particules, ni reflets, ni « verre » partout, ni rangée de trois
    cartes identiques.

## Ce que nous adaptons

- **« Toujours en mouvement »** : chez cinetic, une image tenue doit continuer de bouger un peu. Chez nous, la
  dernière image se tient **immobile** 1,5 s (n°176), et une image qu'on lit peut rester calme : c'est l'élève qui
  lit, pas le film qui défile. Un léger mouvement lent est permis pendant une lecture ; il n'est jamais obligé.
- **Le rythme** : un plan publicitaire dure 1,4 à 2,2 s. Un plan d'explication dure ce que dure sa lecture (point 2),
  et la voix, quand il y en a une (n°387), fixe le tempo.
- **Le son** : pas de carillon, de clochette, de « whoosh » à chaque coupe, rien sur la fin. Nos films sont muets ou
  portent une voix Piper ; pas de musique de fond.

## Ce que nous écartons

- Les logos de sociétés, les marques, les « films de lancement », l'histoire d'un client et la chute sur un logo :
  hors sujet, et une marque déposée n'entre pas dans un film d'élève.
- La musique de synthèse et les effets sonores.
- Les règles de vitesse (un mouvement toutes les 3 à 4 s, un plan toutes les 2 s) : un élève de 5e doit suivre.

## La planche de contrôle, avant le rendu final

Avant de rendre la version finale, sortir une planche d'images (une par plan, à l'instant qui compte), et cocher.
Chaque point vaut 1 ; à 9 ou moins, on reprend avant de livrer.

1. Un seul sujet par image.
2. Deux à six mots à l'écran, lisibles le double de mots ÷ 3 + 0,5 s.
3. Aucun texte flou, fantôme ou coupé par le bord.
4. Fond uni ou image vraie, sans dégradé ni halo.
5. Couleurs du site, une seule d'accent, chacune pour son sens.
6. Aucune arrivée brusque, aucun arrêt sec, aucun rebond.
7. Les sorties sont des coupes ou des remplacements, jamais un fondu qui remonte.
8. Chaque liaison garde l'objet regardé, ou coupe net.
9. Une police, graisse moyenne, majuscule en début de phrase seulement.
10. La dernière image est l'image complète, immobile 1,5 s.
11. Rien d'essentiel dans le seul mouvement : la légende de la page dit tout.
12. Un élève peut dire, plan par plan, ce qui s'est passé.

Le point 12 ne se coche qu'en classe : il s'écrit « non vérifié » tant qu'un élève n'a pas vu le film.
