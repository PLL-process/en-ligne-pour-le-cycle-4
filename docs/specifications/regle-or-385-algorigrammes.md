# Règle d’or n°385 · L’élève complète le schéma et exécute ses choix

Décision de Pascal du 7 décembre 2026 à partir du TP de domotique de 4e. Cette règle précise les clés n°343, 347 et 348 et les règles n°331, 333, 351, 368 et 374.

**Quand la consigne demande de construire un algorigramme, l’élève place les étiquettes dans les symboles reliés, prévoit un résultat, puis suit l’exécution de sa propre construction.** Une séquence sans alternative peut rester verticale. Dès qu’un test intervient, ses chemins deviennent visibles et portent chacun leur réponse. Une boucle possède une flèche de retour vers l’instruction à répéter.

- Dessiner le terminal, les traitements, les décisions et, lorsque le cours les distingue, les entrées et sorties. Écrire la condition dans le losange et Oui et Non sur ses sorties. Placer les actions concurrentes sur leurs branches respectives. Relier les chemins qui se rejoignent.
- Laisser un cadre utile au niveau visé. En découverte, conserver quelques libellés, les liaisons et le cahier des charges. Proposer le choix au toucher, à la souris et au clavier, avec retour du focus sur la forme. Autoriser la révision.
- Faire saisir la prévision avant l’essai. Montrer la condition évaluée, le chemin parcouru et l’effet de la commande réellement posée. Une erreur doit pouvoir faire fonctionner le système autrement. Un test numérique prévoit un essai sous le seuil, au seuil et au-dessus, avec l’unité.
- Distinguer une prévision, un essai réussi et la validation de la construction. Tester les branches et les retours. Admettre les constructions de comportement équivalent pour le problème posé. Conserver les acquis antérieurs et le bilan de la séance.
- Mettre en fin d’apprentissage un cas de transfert où l’élève explique un trajet ou complète une fiche vierge. Le passage sur papier est facultatif. Garder les documents de lecture, les corrigés, les QCM et les exercices d’écriture de programme dans leur fonction propre.
- Contrôler une exécution correcte et un contre-exemple dans la page ouverte, la sauvegarde, le clavier, un écran étroit, le mode mission, le fonctionnement hors ligne et l’impression. Interroger le schéma avec les outils de la séquence après toute régénération.

**Exemple en 4e.** À 49 lux, les tests « inférieur à 50 » et « inférieur ou égal à 50 » allument la lampe si la branche Oui allume. À 50 lux, le premier l’éteint et le second l’allume. L’élève doit pouvoir désigner sur le dessin la flèche qui explique la différence.

Références : [conventions des organigrammes, ISO 5807](https://www.iso.org/fr/standard/11955.html) et [DNB de sciences, série générale, Polynésie 2021, technologie, question 6](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/concours-examens/13781/13781-dnb-gen-2021-tec-polynesie.pdf).

## Adapter une autre séance

1. Partir d’un besoin observable et de la valeur qui départage deux réponses possibles. Pour le hall, c’est « allumer sous 50 lux » et l’essai décisif est 50 lux. Écrire les sorties attendues de chaque essai avant de dessiner.
2. Dans `_outils/atelier_algorigramme/catalogue.py`, reprendre la situation dont la structure convient (choix simple, décisions imbriquées, reprise ou compteur). Donner à la nouvelle situation un identifiant unique. Définir les formes, leurs successeurs et quelques étiquettes plausibles. Pour une surveillance, préciser à quelle lecture revient la boucle.
3. À la place de l’ancienne question de construction, insérer `<!-- atelier-algorigramme : identifiant --><!-- /atelier-algorigramme -->`. Formuler la mission de l’élève avec ses capteurs, ses unités et ses actionneurs. Si la page est engendrée, inscrire le même point de pose dans son gabarit ou son outil de construction.
4. Si l’activité est évaluée, relier son bilan à `verifierConstruction()`. La valeur `null` signifie que l’élève doit encore compléter le dessin ou jouer un trajet. Conserver les questions qui évaluent une autre compétence, par exemple justifier une priorité ou écrire le programme. Associer l’effacement volontaire de la séance à `agEffacer()`.
5. Lancer `python3 _outils/atelier_algorigramme/poser.py chemin/de/la/page.html` avec Graphviz installé, puis la même commande avec `--verifier`. Ouvrir la page sans réseau. Poser volontairement une mauvaise étiquette, essayer le cas qui la révèle, corriger, recharger et imprimer une fiche vierge. Pour la recette de l’ensemble des pages, lancer `node _outils/atelier_algorigramme/tests_ateliers.mjs` avec Playwright et Chromium installés.

Pour reprendre ce parcours en classe, faire expliquer d’abord une flèche précise à un camarade. Dans le hall, demander « À 50 lux, par quelle sortie passes-tu ? » puis « Quel unique changement ferait prendre l’autre sortie ? ». La fiche vierge permet ensuite de refaire le raisonnement sur papier.
