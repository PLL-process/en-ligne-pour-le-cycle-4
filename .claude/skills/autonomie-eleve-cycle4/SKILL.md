---
name: autonomie-eleve-cycle4
description: "Rendre l'élève plus autonome dans une séquence, un TP ou un entraînement du dépôt en-ligne-pour-le-cycle-4 : sept portes à vérifier (démarrer, planifier, se débloquer, vérifier et corriger, reprendre, ajuster, transférer), sans ajouter un outil quand la page l'a déjà. À utiliser à chaque révision ou audit de séquence, quand les élèves demandent sans cesse « on fait quoi ? » ou « c'est où ? », et après une absence ou un changement de poste."
---

# L'autonomie de l'élève, objectif de chaque séquence

Demande de Pascal du 31/12/2026 : l'autonomie est un des objectifs principaux de ses séquences. Première version écrite
par la Sentinelle (C1), relue et harmonisée par Claude (C2, C3) le même jour. Le journal fait foi (n°10).

Être autonome, ce n'est pas être laissé seul. L'élève sait commencer, choisir une aide, vérifier, comprendre une
erreur, reprendre son travail et dire ce qu'il a appris. Le professeur reste là pour la sécurité, le matériel et le fond.

Ce skill dit **quoi vérifier**. Les autres disent **comment faire** : ne rien recopier d'eux ici.

## Les sept portes

| Porte | L'élève peut… | Déjà dans le dépôt : à réutiliser |
|---|---|---|
| 1. Démarrer | trouver l'objectif, la ressource et la première action sans aide orale | `avant-de-commencer-trois-lignes` (n°337), mode mission (n°391) |
| 2. Planifier | voir les étapes, ce qu'il doit rendre, et prévoir son essai | `texte-clair-et-aere` (n°342), prévision écrite (n°374) |
| 3. Se débloquer | nommer son blocage et ouvrir la bonne aide | `differenciation-dans-la-page` (aides 1 et 2), `correction-demontree` (n°394) |
| 4. Vérifier, corriger | comprendre pourquoi c'est faux, corriger, refaire l'essai | `validations-qui-disent-vrai` (n°340, n°347) |
| 5. Reprendre | fermer, revenir, retrouver la première action non faite | sauvegarde locale, `site-hors-ligne` (n°384), fichier de travail (plus bas) |
| 6. Ajuster | dire une réussite, une difficulté et la prochaine action | bilan (`self-regulated-learning`), échelle LSU |
| 7. Transférer | refaire seul, de mémoire, sur un objet nouveau | billet de sortie (n°330), `reprise-espacee` |

## La méthode

1. **Lire la page ouverte**, en mode mission et en page complète, avant de proposer quoi que ce soit. Le code seul ne
   suffit pas : le mode mission et les bilans sont fabriqués par script, une absence dans le HTML n'est pas une preuve.
2. **Jouer cinq élèves** : celui qui arrive, celui qui était absent, celui qui change de poste, celui dont le réseau
   coupe, celui qui se trompe.
3. **Noter chaque porte** : vue et démontrée · présente, à vérifier · partielle · absente · sans objet. Citer l'ancre.
4. **Corriger dans cet ordre** : ne peut pas commencer ou reprendre (P0) · se trompe sans savoir pourquoi (P0) · ne sait
   pas quoi faire ensuite (P1) · ne réinvestit pas (P2).
5. **Un seul ajout par porte manquante.** Si la page a déjà de quoi répondre, on améliore l'existant (n°208).

## Trois gestes qui manquent souvent

**Se débloquer en nommant son blocage.** Près de l'exercice, dans le volet d'aide qui existe déjà :

| L'élève pense | La page lui ouvre |
|---|---|
| « Je ne trouve pas le bouton. » | le vrai nom du bouton et sa capture |
| « Je n'obtiens pas le bon résultat. » | quoi observer, et l'essai qui permet de trancher |
| « Je ne comprends pas la notion. » | l'aide 1, puis l'aide 2 |
| « Toujours bloqué. » | la phrase à dire au professeur : « J'ai essayé…, j'obtiens…, j'attendais… » |

**Reprendre sur un autre poste.** Seul le lampadaire (`5e_C4.1`) enregistre et rouvre le travail dans un fichier
(`sc-export`, `sc-import`). C'est le modèle. L'étendre demande de lire d'abord la sauvegarde de la page visée :
- le fichier porte le nom de la séquence et une version ; un fichier d'une autre séquence est refusé, avec un message ;
- rien n'est écrasé sans un « oui », et l'ancienne sauvegarde est gardée jusque-là ;
- rien ne part sur un serveur ; la page dit que le fichier contient le travail de l'élève et qu'il l'efface du poste partagé.

**Finir par une prochaine action.** « Je reprends l'activité 3 », avec le lien. Pas « je dois m'améliorer ».

## Ce qu'on ne fait pas

- Pas de note, pas de pastille, pas de compteur ajouté pour l'autonomie. Pas de cases à cocher qui ne servent à rien.
- Pas de réponse soufflée dans une évaluation. L'aide ciblée vit dans l'entraînement ; barèmes et questions notées ne
  bougent pas (TP mBot2 compris).
- Un choix réservé au professeur le reste : distribuer les pannes A, B, C, autoriser le matériel, la sécurité.
- Pas de nouveau test « maison » quand un skill du tableau en a déjà un.

## La preuve

1. Les contrôles des skills appelés, sur la page touchée.
2. Un essai réel : fermer la page au milieu, la rouvrir, vérifier que rien n'est perdu et que l'élève sait où il en est.
3. À 390 px, en mode mission : la première action se fait sans explication orale.
4. Le gain chez les élèves se mesure en classe, jamais sur l'écran. Pascal peut compter, sans aucun nom, les questions
   d'organisation (« où ? », « on fait quoi ? ») sur quinze minutes, avant et après. Tant que ce n'est pas mesuré, on écrit
   « non mesuré ».

## État au 31/12/2026

Lecture du code de cinq pages de la rentrée par la Sentinelle : objectif d'entrée, aides et bilan présents sur les cinq ;
billet de sortie repéré sur quatre ; fichier de travail repéré sur une seule. À confirmer page ouverte.

## Sources

CSEN, *La métacognition* et *L'enseignement explicite* (csen.education.gouv.fr/publications). Education Endowment
Foundation, *Metacognition and self-regulated learning* (2e édition, novembre 2025). Elles justifient la démarche ; elles ne prouvent pas un gain ici.

**Une aide de plus ne suffit pas.** Aleven et ses collègues (2016, résumé lu le 31/12/2026) : un retour sur la façon de
demander de l'aide a rendu les élèves plus réfléchis dans l'usage des aides, sans améliorer leurs résultats dans la
matière. Donc l'aide se juge sur la réponse suivante de l'élève, seul, et pas sur le nombre d'aides ouvertes.
Source : *Help Helps, But Only So Much*, International Journal of Artificial Intelligence in Education, 26(1).
