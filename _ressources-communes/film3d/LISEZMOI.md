# film3d — le lecteur des films « Comment ça marche ? »

Deux fichiers, sans dépendance, qui marchent hors ligne (ouverts depuis un dossier) : `film3d.js` et `film3d.css`. Le bloc de la page est écrit
par `_outils/film_3d/poser.py` ; ne pas le modifier à la main.

**Ce que voit l'élève**
1. **Le film**, avec ses commandes habituelles (lecture, vitesse, plein écran).
2. **Les mots de la voix, sous le film** : celui qu'on entend s'éclaire. Un élève qui lit mal suit du regard ; rien n'est gravé dans l'image.
   En plein écran, les sous-titres habituels reviennent. « 💬 Cacher les mots » les retire à qui préfère ne regarder que l'image.
3. **La bande d'images** : toucher une image rejoue ce moment, puis le film s'arrête.
4. **« Que va-t-il se passer ? »** : au premier passage, le film s'arrête juste avant l'instant important. Trois réponses, ou « Voir la suite ».
   C'est une prévision : ni note, ni points. Le film montre la réponse, une ligne la dit. La bande d'images se cache le temps de répondre :
   ses titres souffleraient la réponse.
5. **« 🎤 À toi de raconter »** : le film repart sans la voix, l'élève raconte ; puis il réécoute et compare. Rien n'est enregistré.

**D'où viennent ces choix** (sources lues le 23/12/2026)
- *S'arrêter et prévoir ; revoir par images* : demander de prévoir le mouvement d'une machine à partir de dessins fixes améliore la compréhension, et trois
  images des étapes valaient l'animation (Mary Hegarty, rapport de 2003, <https://apps.dtic.mil/sti/pdfs/ADA426950.pdf> ; des étudiants, pas des collégiens).
- *Toucher, prévoir, raconter* : après plus de 200 entretiens avec 89 étudiants, « la valeur éducative des animations sans interactivité est assez limitée »
  (projet PhET, Adams et ses collègues, 2008, <https://phet.colorado.edu/publications/PhET%20Interview%20Paper%20Final.pdf>).
- *Une seconde après chaque point* : repère fixé par Pascal à l'écoute (23/12/2026) ; l'élève a le temps de regarder ce que la phrase vient de dire.
- *Les mots sous le film* : une synthèse annonce que les sous-titres aident à comprendre et à retenir (Gernsbacher, 2015). Un lecteur critique y trouve peu de
  preuves pour des collégiens qui lisent bien, et rappelle que lire, écouter et regarder en même temps peut les gêner
  (<https://www.learningandthebrain.com/blog/video-captions-benefit-everyone-an-investigation/>). D'où notre choix : les mots sont là pour qui lit mal, et ils se cachent.
- *Vérifié chez nous* : le fonctionnement (navigateur). **Pas vérifié** : l'effet sur de vrais élèves.

**Le bloc de la page** : `<details class="o3d-film f3d-volet">` › `.f3d` › `.f3d-grille` › la vidéo (`figure.f3d-ecran`), `.f3d-sous` (mots, question, bande),
`script.f3d-donnees` (JSON : phrases et mots avec leur instant, la question). La mise en page suit la place : bande à droite du film sur un ordinateur, dessous sur un téléphone.
Sans JavaScript, il reste la vidéo, ses commandes et ses sous-titres. À l'impression, il reste la bande d'images.
