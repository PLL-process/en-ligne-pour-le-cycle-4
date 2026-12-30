# Animation à corriger en priorité — freinage, 5e C1.2 (thème 1)

**Source** : main 541a379efa1bc816fc3b2f6927d5e8a29cd08fd1 ; blob d'origine confirmé par l'arbre Git : 900c66c74c9aecdd169753330d5c94efde774517.

[Fichier en ligne](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C1-decrire-les-liens-entre-usages-et-evolutions/5e/5e_C1.2/Images/freins_iso.html).

## Défaut observé et choix

Dans les trois loupes du freinage (patins, disque, tambour), le surlignage blanc des pistes et la mention « ça frotte » sont déclenchés par le bouton et non par le mouvement des pièces. À la première image après le clic, t=0 et contact(t)=0 : les pièces **ne sont pas encore au contact**, mais le texte et la piste disent le contraire. Le faux signal est reproduit par exécution du JS réellement embarqué (toutes les trois variantes). La cause n'est pas une qualité décorative insuffisante : elle brouille l'ordre causal *action du levier → transmission → rapprochement → contact*.

## Modernisation

- Surlignage de la piste uniquement au contact exact dans le modèle (`contact(t) === 1`), sans transition résiduelle au relâchement.
- Mise en évidence du câble/gaine liée à son mouvement représenté, non au bouton.
- Readout raccordé à l'état calculé (levier, rapprochement, contact, relâchement) et rendu seulement lorsqu'il change pour éviter les annonces répétées.
- En mode mouvements réduits, le geste va directement à l'état final et annule une frame en cours. Aucun auto-play ni boucle ajoutés ; action réversible avec le bouton, la scène et Échap.
- Conservation rigoureuse des formes SVG, projections, échelles et valeurs, rayon des pistes, jeu mécanique et courbe de déplacement. Pas de modification d'exercice, données, Scratch, son, voix ou film. Ce fichier est un modèle de contact, non un essai d'un système réel.

## Preuves

Les trois PNG sont des rendus de SVG d'origine avec les attributs de transformation et d'état effectivement calculés par le JS, comparés à t=0 et t=1, **pas** des captures Chrome. Leur source SVG est jointe. Tous les rendus ont été visualisés : pas de texte coupé, pas de chevauchement nouvellement introduit. Aucune géométrie du dessin d'origine n'a été modifiée.

## Tests

48 assertions Node sur le code effectivement extrait de la version source et de la version corrigée : trois freins, défaut avant, absence du défaut après, états intermédiaires, contact final, relâchement, retour à zéro, fin des frames, changement de mécanisme en cours de mouvement, Échap, reduced-motion et annulation de frame. Les CSS et DOM sont simulés par un harnais minimal ; contrôle Chrome réel à faire par l'intégrateur après fusion et, si possible, avant. Le binaire Chromium est absent dans le cloud (le lanceur n'a pas son exécutable). 

Aucune autre animation n'est retenue dans ce lot faute d'un défaut substantiel suffisamment prouvé ; les vues éclatées T2, laboratoires T3, films et animations déjà validés restent intacts. On ne remplace pas un support simplement pour remplir un quota.

Contrôle indépendant : 48 assertions relancées, 11 SVG identiques ; Chrome avant : piste partiellement visible et texte « ça frotte » pendant le déplacement des patins.
