# Lampadaire 5e C4.1–C4.8 — modernisation de la ressource

Avant : Données SolarLab existantes : 24 W pleine puissance et 4 W veille. Exemple texte W × temps uniquement.

Après : Trois scénarios à comparer avant calcul ; barre Wh 0–24, résultat 4/4/24 Wh. Bien distinguer puissance et énergie, sans pertes supposées. Aucun effet sur SolarLab ni trace élève.

## Vérification de non-régression
- 38 blocs scripts anciens strictement identiques.
- Input, textarea, select, images, audio, vidéo, object et iframe inchangés.
- Un script isolé ajouté, 16 assertions DOM (Linkedom/Node) : 3 cas, retour au premier, texte, état sélectionné, barre et relecture.
- Test rouge sur ancien : document absent ; vert sur fichier local préparé.
- Aucun test navigateur/Packet Tracer/physique réel ; nouvelle expérience fictive hors score, aucune donnée ou mesure inventée comme réelle.
- Aucun autre fichier de la séquence modifié.
