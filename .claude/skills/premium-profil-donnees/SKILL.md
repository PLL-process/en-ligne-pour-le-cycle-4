---
name: premium-profil-donnees
description: "Vérifier colonnes, types, capteurs, valeurs manquantes et horodatages avant générer un exercice. Complément spécialisé pour le site de technologie cycle 4 : profil donnees."
---

# Profil donnees — extension Ultra Premium

**But.** Vérifier colonnes, types, capteurs, valeurs manquantes et horodatages avant générer un exercice.

**Quand l’utiliser.** Lors d’un lot explicitement consacré à ce besoin ; point de départ proposé : Gestion des données, jardin. Ne pas déclencher une refonte générale ni modifier une page hors périmètre.

## Prérequis et routage

Lire la règle ou méthode existante applicable ; réutiliser ses composants et tests, ne pas la remplacer : [studio-doc-preuves](../studio-doc-preuves/SKILL.md), [audit-couverture-cycle4](../audit-couverture-cycle4/SKILL.md). Lire le journal et réserver les fichiers selon le relais avant mutation.

## Protocole ciblé

1. Vérifier schéma, type de variable, unité, statut réel/fictif, valeurs manquantes, doublons et horodatages ; ne pas corriger silenceusement.
2. Créer table d'anomalies avec exemple, règle de contrôle et décision ; conserver valeurs brutes.
3. Calculer indépendamment les réponses d'exercices et cas limites, annoncer lorsque total ou moyenne est non déterminable.

## Preuve attendue

Table de profils et cas tests vérifiés ; trace des décisions.

Critère proposé : Chaque jeu fictif identifié ; cas valeurs manquantes, doublons et limites. Cible à mesurer, pas un résultat déjà obtenu.

## Limites

Préserver textes, réponses, barèmes, programmes et médias validés sauf instruction explicite ; palette canonique et états scientifiques. Pas de donnée élève nominative ni d’appel à un service externe sans mandat. Jouer les écrans modifiés à 390 et 1280 px (n°399), contrôler le périmètre, recalculer les ressources hors ligne si affectées. Aucun droit de fusion supplémentaire.

## Inspiration et provenance

Workflow n°21 du catalogue Genspark (Profiler de nouveaux jeux de données, éditeur : Anthropic, observé 02/01/2027) : https://www.genspark.ai/fr/skills. Adaptation locale originale, non importée de Genspark ; aucune dépendance nouvelle, aucun code externe.
