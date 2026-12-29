# 3e C8.2 — Valider le mât

Avant : L’essai statique ne prend pas en compte la fatigue. Le texte mentionne 467 N.

Après : Courbes schématiques 1/5/20 cycles à amplitude arbitraire identique ; temps non gradué, pas de calcul durée de vie ni rupture. 467 N n’est qu’une donnée du banc simulé, pas une preuve d’installation réelle. Aucun élève ne manipule de charge lourde ni ne monte sur un toit. Après correction.

Source / méthode : https://dl.asminternational.org/handbooks/edited-volume/139/chapter-abstract/2488016/Fatigue-Failures

- 20 assertions DOM (Linkedom/Node) : sélections, retour, état, texte, éléments graphiques et cartes.
- Test rouge ancien document absent, vert nouveau.
- 23 blocs scripts anciens strictement identiques.
- Input, textarea, select, images, audio, vidéo, object et iframe inchangés.
- SVG signal et cycles rendus localement en PNG par Inkscape après exécution du module et inspectés ; journal de réception vérifié par DOM. Pas de test navigateur ni de matériel réel.
- Le nouveau module ne participe ni au score ni au contrôle du TP. Aucun autre fichier de la séquence modifié.
