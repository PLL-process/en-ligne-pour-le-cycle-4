# Fiche pédagogique — Entraînement DNB « lire et interpréter un algorigramme »

**Niveau** 3e · **Thème 2** · **Nature** ressource d'entraînement — ce n'est **pas** une séquence
**Format** page autonome (un seul fichier, hors ligne, sans compte, sans envoi de données)
**Contenu** 30 exercices en 4 manches, puis une épreuve écrite de 4 questions rédigées
**Révision** 21/11/2026, après un audit pédagogique et fonctionnel (journal du jour)

## Ce que cette page est, et ce qu'elle n'est pas

Elle **entraîne** à lire, dérouler et modifier un algorigramme — ce que demande l'épreuve du brevet. Elle ne
revendique aucun code du référentiel : pas de situation déclenchante, pas de mission. Le code 3e_C6.2 (« programmer
un algorithme lié à une nouvelle fonctionnalité ») se travaille dans l'atelier **L'auto-test de la station** : la
manche 3 y mène directement (banc d'essai de l'activité 4).

Pour l'inspection : les boutons radio sont des **indicateurs de compréhension**. La compétence en action s'observe
dans l'atelier (un programme écrit, une prédiction, un essai au banc) et, ici, dans l'**épreuve écrite** (une
condition modifiée et deux essais qui la vérifient).

## Les cinq pages

| Onglet | Ce que l'élève fait | Exercices | Seuil |
|---|---|---|---|
| Manche 1 · Symboles | reconnaître une forme, suivre un losange avec une valeur, lire une flèche qui remonte | 8 (dont 4 🔑 indispensables : 2, 4, 5, 8) | 6 / 8 |
| Manche 2 · Déroulement | **prédire** avant de voir les propositions, dérouler, réparer une boucle | 8 | 6 / 8 |
| Manche 3 · Auto-test | placer la mise à zéro sur un schéma, compléter une trace, dater l'envoi, puis le banc d'essai | 6 | 4 / 6 |
| Manche 4 · Transfert | parcourir quatre algorigrammes inédits (serre, lampadaire, tri, porte), choisir une justification | 8 | 6 / 8 |
| Épreuve écrite | l'abri à vélos : trajet, cas limite, modification, essais — en phrases | 4 rédigées | aucun : relu par l'enseignant |

Les seuils sont écrits à côté de chaque bouton « Vérifier », et le code les applique tels quels (n°340, n°338). Un
seuil est atteint même si des exercices restent vides : le bandeau sépare alors « Répondre aux 8 exercices (6 / 8) »,
non cochée, et « Vérifier : au moins 6 justes sur 8 », cochée.

## Ce que l'audit a fait changer, et pourquoi

1. **On ne trouve plus la bonne réponse sans lire.** Les quatre propositions d'un exercice ont la même forme et des
   longueurs voisines ; la justification n'est plus dans la bonne réponse. Mesuré : choisir toujours la plus longue,
   ou toujours la même place, ne valide aucune manche.
2. **Le score devient lisible.** Après « Vérifier », chaque exercice dit ✔ juste, ✘ à revoir ou ○ à faire ; le
   message donne les numéros à reprendre, sans la solution. « 🔎 Revoir mon erreur » dit ce qui cloche dans le choix
   de l'élève, puis ouvre l'aide 1 : l'indice ciblé vient avant le corrigé.
3. **Les schémas suivent le cours.** Parallélogramme pour lire, envoyer, afficher, commander ; une étiquette contre
   le segment qu'elle nomme ; un document à interpréter ne porte plus d'annotation qui donne la réponse (le schéma
   annoté de l'auto-test est passé dans la correction, comme exemple guidé).
4. **On écrit.** Chaque correction propose « ✍️ Sur ta copie, on peut écrire » ; chaque manche invite à expliquer son
   cheminement en une ou deux phrases ; l'épreuve écrite n'a aucune proposition.

## Le défi de maîtrise, à la fin de la manche 4

Sur feuille, sans propositions ni simulateur : construire l'algorigramme d'une machine qui contrôle quatre pièces, le
prouver sur quatre lots (A à D), puis trouver ce que changent deux erreurs (remise à zéro dans la boucle, « plus de deux »
au lieu de « au moins deux »). Il ne compte pas dans le score de la manche.

## Comment l'utiliser en classe

**En autonomie**, une manche à la fois. Consigne utile : « choisis, vérifie, puis explique un exercice en deux phrases
sur une feuille de brouillon ».

**En remédiation**, le bilan « 📍 Où en suis-je ? » et « 📄 Ma fiche bilan » (une page A4 en général, deux quand les erreurs sont nombreuses) disent ce qui reste à
revoir ; les manches sont indépendantes.

**Pour la préparation écrite**, l'épreuve de l'abri à vélos, sans propositions, en une dizaine de minutes. Grille à
trois critères : **suivre la branche** (questions 1 et 2), **justifier avec les données** (valeurs et signe du
comparateur), **modifier et vérifier** (questions 3 et 4). Pour un devoir blanc sur 10 (session 2027, si la technologie est l'une des deux disciplines retenues sur trois : 10 points,
30 minutes environ, dont 1 point de maîtrise de la langue pour la copie entière), cette activité n'est qu'un exercice
parmi d'autres, indépendants.

**À comparer sur quelques copies** : le score d'une manche et la justification autonome de l'épreuve. Un élève qui
réussit la manche 4 mais n'écrit pas « 80 < 80 est faux, car < exclut l'égalité » a encore besoin d'un guidage.

**Durées** : la page n'en donne pas par manche (rien n'a été mesuré en classe). Elle conseille 20 minutes pour le défi de
maîtrise et une dizaine de minutes pour l'épreuve écrite : ce sont des estimations.

## Accessibilité et différenciation

- **Mode essentiel** (n°29) : retire les textes d'accompagnement et la prédiction ; garde le rappel (replié), les
  aides, « Revoir mon erreur » et les corrections.
- **Deux aides** par exercice (un indice, puis la démarche) ; un **coup de pouce** (phrase à compléter) par question
  de l'épreuve écrite.
- **Rappel de cours** ouvert en manche 1 à la première visite, replié ensuite (n°311) ; il contient l'encadré « Comment
  suivre un algorigramme ? », un exemple guidé (deux voyants) et un exercice « À toi ».
- Questions en **boutons radio** dans un `<fieldset>` (n°300), contour ≈ 5:1 ; chaque schéma a sa description en
  étapes, la même que lit un lecteur d'écran ; un tableau qui défile au téléphone devient une région atteignable au
  clavier ; aucune information portée par la seule couleur.
- **Impression** : la manche ouverte seulement, replis fermés exclus (8, 4, 6, 5 et 2 pages A4) ; « 📄 Ma fiche bilan »
  tient sur une page, deux quand les erreurs sont nombreuses dans les quatre manches.

## Ce qui n'a pas été fait, et pourquoi

Pas de durée par manche : à mesurer en classe. Pas de QCM séparé : la page est l'entraînement. Pas de synthèse : les
synthèses de 3e_C6.2 couvrent les notions. Pas d'évaluation sommative : ce n'est pas la fonction de cette ressource,
et un score d'entraînement, aides ouvertes, ne suffit pas à apprécier une compétence.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 et 3 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 4 (le banc d'essai) dure 22 minutes ; la séance 3 garde la place des 3 minutes.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
