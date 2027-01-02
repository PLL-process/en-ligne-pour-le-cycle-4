---
name: premium-decision-architecture
description: "Enregistrer pourquoi un composant commun a été choisi et les conditions de réutilisation. Complément spécialisé pour le site de technologie cycle 4 : decision architecture."
---

# Decision architecture — extension Ultra Premium

**But.** Enregistrer pourquoi un composant commun a été choisi et les conditions de réutilisation ; éviter duplication CSS/JS.

**Quand l’utiliser.** Lors d’un lot explicitement consacré à ce besoin ; point de départ proposé : Charte, Mission, hors ligne. Ne pas déclencher une refonte générale ni modifier une page hors périmètre.

## Prérequis et routage

Lire la règle ou méthode existante applicable ; réutiliser ses composants et tests, ne pas la remplacer : [cadrage-cles-de-voute](../cadrage-cles-de-voute/SKILL.md), [session-autonome](../session-autonome/SKILL.md). Lire le journal et réserver les fichiers selon le relais avant mutation.

## Protocole ciblé

1. Écrire le problème, périmètre, contraintes et au moins deux options réalistes ; relever composants existants avant créer.
2. Choisir l'option minimale réutilisable, expliquer compromis et compatibilité, préciser migrations et rollback.
3. Lier décision au journal, règle applicable et PR ; ne pas inventer nouvelle règle ni répéter un composant commun.

## Preuve attendue

Fiche décision avec options, raison, preuves, réversibilité et référence.

Critère proposé : Chaque dérogation motivée et PR liée ; composants communs testés. Cible à mesurer, pas un résultat déjà obtenu.

## Limites

Préserver textes, réponses, barèmes, programmes et médias validés sauf instruction explicite ; palette canonique et états scientifiques. Pas de donnée élève nominative ni d’appel à un service externe sans mandat. Jouer les écrans modifiés à 390 et 1280 px (n°399), contrôler le périmètre, recalculer les ressources hors ligne si affectées. Aucun droit de fusion supplémentaire.

## Inspiration et provenance

Workflow n°34 du catalogue Genspark (Documenter les décisions d’architecture, éditeur : WSH Obson, observé 02/01/2027) : https://www.genspark.ai/fr/skills. Adaptation locale originale, non importée de Genspark ; aucune dépendance nouvelle, aucun code externe.
