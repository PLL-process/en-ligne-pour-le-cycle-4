---
name: premium-dashboard-professeur
description: "Construire vue professeur locale des séquences/compétences, contrôles et manques sans données élèves nominatives. Complément spécialisé pour le site de technologie cycle 4 : dashboard professeur."
---

# Dashboard professeur — extension Ultra Premium

**But.** Construire vue professeur locale des séquences/compétences, contrôles et manques sans données élèves nominatives.

**Quand l’utiliser.** Lors d’un lot explicitement consacré à ce besoin ; point de départ proposé : Tableau de bord enseignant. Ne pas déclencher une refonte générale ni modifier une page hors périmètre.

## Prérequis et routage

Lire la règle ou méthode existante applicable ; réutiliser ses composants et tests, ne pas la remplacer : [audit-couverture-cycle4](../audit-couverture-cycle4/SKILL.md), [controle-qualite-lot](../controle-qualite-lot/SKILL.md). Lire le journal et réserver les fichiers selon le relais avant mutation.

## Protocole ciblé

1. Inventorier pages/repères et états vérifiés à partir de la matrice officielle ; séparer « couvert », « partiel » et « non testé ».
2. Créer une vue filtrable locale par thème, niveau et état, aucun élève nominatif ni mesure scolaire téléchargée.
3. Vérifier chaque lien et total par rapport à la source, y compris zéro résultat, et prévoir export imprimable.

## Preuve attendue

Tableau validé contre inventaire exact, liste des écarts.

Critère proposé : Tous liens accessibles ; état du contrôle et sources consultables. Cible à mesurer, pas un résultat déjà obtenu.

## Limites

Préserver textes, réponses, barèmes, programmes et médias validés sauf instruction explicite ; palette canonique et états scientifiques. Pas de donnée élève nominative ni d’appel à un service externe sans mandat. Jouer les écrans modifiés à 390 et 1280 px (n°399), contrôler le périmètre, recalculer les ressources hors ligne si affectées. Aucun droit de fusion supplémentaire.

## Inspiration et provenance

Workflow n°19 du catalogue Genspark (Concevoir des tableaux de bord et applications, éditeur : Dammyjay, observé 02/01/2027) : https://www.genspark.ai/fr/skills. Adaptation locale originale, non importée de Genspark ; aucune dépendance nouvelle, aucun code externe.
