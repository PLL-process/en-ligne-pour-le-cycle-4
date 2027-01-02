---
name: premium-gate-avant-partage
description: "Contrôler preuves, cas limites, résultats réellement joués, journal et SHA. Complément spécialisé pour le site de technologie cycle 4 : gate avant partage."
---

# Gate avant partage — extension Ultra Premium

**But.** Contrôler preuves, cas limites, résultats réellement joués, journal et SHA ; distinguer testé/non testé.

**Quand l’utiliser.** Lors d’un lot explicitement consacré à ce besoin ; point de départ proposé : Toutes PR de refonte. Ne pas déclencher une refonte générale ni modifier une page hors périmètre.

## Prérequis et routage

Lire la règle ou méthode existante applicable ; réutiliser ses composants et tests, ne pas la remplacer : [controle-qualite-lot](../controle-qualite-lot/SKILL.md), [audit-double-regard](../audit-double-regard/SKILL.md). Lire le journal et réserver les fichiers selon le relais avant mutation.

## Protocole ciblé

1. Séparer code, média, contenus, barèmes et apparence avant développement ; identifier base et head exacts.
2. Comparer contrôles de périmètre, scripts existants, jeu élève, états correct/faux, contrastes et hors ligne ; rejouer les cas modifiés.
3. Noter les tests non réalisés, ne pas annoncer « prêt » si un blocage subsiste ; demander revue indépendante si nécessaire et respecter consignes de fusion.

## Preuve attendue

Rapport exact SHA avec preuves, écarts, blocants et tests non joués.

Critère proposé : Exact commit validé, n°399, 0 régression code/barème/voix/film. Cible à mesurer, pas un résultat déjà obtenu.

## Limites

Préserver textes, réponses, barèmes, programmes et médias validés sauf instruction explicite ; palette canonique et états scientifiques. Pas de donnée élève nominative ni d’appel à un service externe sans mandat. Jouer les écrans modifiés à 390 et 1280 px (n°399), contrôler le périmètre, recalculer les ressources hors ligne si affectées. Aucun droit de fusion supplémentaire.

## Inspiration et provenance

Workflow n°32 du catalogue Genspark (Valider une analyse avant partage, éditeur : Anthropic, observé 02/01/2027) : https://www.genspark.ai/fr/skills. Adaptation locale originale, non importée de Genspark ; aucune dépendance nouvelle, aucun code externe.
