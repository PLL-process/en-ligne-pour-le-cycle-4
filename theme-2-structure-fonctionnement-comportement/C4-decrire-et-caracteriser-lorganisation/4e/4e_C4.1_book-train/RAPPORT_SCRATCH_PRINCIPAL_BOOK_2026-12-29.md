# 4e C4.1 · Book Train — vrais blocs dans le parcours principal

## Avant / après
Avant : projet Scratch exécutable déjà publié mais enfoui dans un volet « atelier complémentaire ». Après : carte de programmation visible dans le parcours logique, lien vers le vrai fichier élève, éditeur Scratch 3 et consigne d'exécution. L'algorigramme reste la représentation à lire/construire. Activité 3.2 après le dessin draw.io obligatoire : script Espace du Wagonnet, garde Étape=Prêt et affectation Recherche déjà présentes, deux tests manquants préservés. Le trajet complet et le retour à vide restent en draw.io, pas de fausse commande du système réel.

## Fidélité des blocs
Le ZIP .sb3 élève n’est pas modifié ; CRC vérifié, project.json lu et graphe du script pertinent contrôlé (opcode, champs, liens next et entrées). Le rendu Scratchblocks en français, contrasté, exporté par Inkscape à 700 px, a été inspecté. Il montre exclusivement les blocs de départ, pas une capture de l’interface, pas la solution. Rendu intégré en PNG pour limiter les dépendances hors connexion. Aucun lien vers le corrigé dans la page élève.

## Tests
- Test initial échoue : absence d’un atelier principal identifié.
- Après : structure DOM, présence visible hors détails, lien .sb3 unique, lien éditeur, PNG décodé, intitulé, texte « rendu », absence de lien corrigé ; anciens scripts et contrôles (input, textarea, select, audio, vidéo, iframe, object) strictement identiques, pas de nouvel identifiant dupliqué.
- Aucun test de GUI native ou navigateur réel dans ce lot ; ni essai matériel ni exécution Scratch supplémentaire. Les projets exacts, précédemment validés sur Scratch VM lors de #1892, demeurent les mêmes. Contrôle Pages à faire après garde.
- Aucune modification du QCM, synthèse, TP, voix, film, barème ou projet .sb3.
