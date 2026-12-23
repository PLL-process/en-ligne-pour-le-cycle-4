# film3d — le lecteur des films « Comment ça marche ? »

Deux fichiers, sans dépendance, qui marchent hors ligne (ouverts depuis un dossier) : `film3d.js` et `film3d.css`. Le bloc de la page est écrit
par `_outils/film_3d/poser.py` ; ne pas le modifier à la main.

**Ce que voit l'élève**
1. **Le film**, avec ses commandes habituelles (lecture, vitesse, plein écran).
2. **Les mots de la voix, sous le film** : celui qu'on entend s'éclaire. Un élève qui lit mal suit du regard ; rien n'est gravé dans l'image.
   En plein écran, les sous-titres habituels reviennent.
3. **La bande d'images** : toucher une image rejoue ce moment, puis le film s'arrête.
4. **« Que va-t-il se passer ? »** : au premier passage, le film s'arrête juste avant l'instant important. Trois réponses, ou « Voir la suite ».
   C'est une prévision : ni note, ni points. Le film montre la réponse, une ligne la dit.
5. **« 🎤 À toi de raconter »** : le film repart sans la voix, l'élève raconte ; puis il réécoute et compare. Rien n'est enregistré.

**D'où viennent ces choix** (sources lues, citées au journal du 23/12/2026)
- *S'arrêter et prévoir ; revoir par images* : sur un dessin fixe, prévoir le mouvement aide à comprendre une machine, et trois images en
  apprenaient autant que l'animation entière (Hegarty et ses collègues, 2003 ; des étudiants, pas des collégiens).
- *Toucher, prévoir, raconter* : dans plus de 200 entretiens, les élèves apprennent peu en regardant une animation, davantage en agissant (PhET, 2008).
- *Les mots sous le film* : les sous-titres aident à comprendre et à retenir une vidéo, et à apprendre à lire (Gernsbacher, 2015).
- *Vérifié chez nous* : le fonctionnement (navigateur). **Pas vérifié** : l'effet sur de vrais élèves.

**Le bloc de la page** : `<details class="o3d-film f3d-volet">` › `.f3d` › `.f3d-grille` › la vidéo (`figure.f3d-ecran`), `.f3d-sous` (mots, question, bande),
`script.f3d-donnees` (JSON : phrases et mots avec leur instant, la question). La mise en page suit la place : bande à droite du film sur un ordinateur, dessous sur un téléphone.
Sans JavaScript, il reste la vidéo, ses commandes et ses sous-titres. À l'impression, il reste la bande d'images.
