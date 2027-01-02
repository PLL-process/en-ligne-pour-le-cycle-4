---
name: premium-risques-lot
description: "Établir registre de non-régression, conflits Claude, dépendances externes, hors connexion, licences. Complément spécialisé pour le site de technologie cycle 4 : risques lot."
---

# Risques lot — extension Ultra Premium

**But.** Établir registre de non-régression, conflits Claude, dépendances externes, hors connexion, licences.

**Quand l’utiliser.** Lors d’un lot explicitement consacré à ce besoin ; point de départ proposé : Chaque lot. Ne pas déclencher une refonte générale ni modifier une page hors périmètre.

## Prérequis et routage

Lire la règle ou méthode existante applicable ; réutiliser ses composants et tests, ne pas la remplacer : [controle-qualite-lot](../controle-qualite-lot/SKILL.md), [session-autonome](../session-autonome/SKILL.md). Lire le journal et réserver les fichiers selon le relais avant mutation.

## Protocole ciblé

1. Recenser risques précis : réservations, dépendances, régression, données élèves, sécurité, licence, cache et classe.
2. Évaluer gravité et possibilité de détection ; définir prévention, test, responsable et rollback pour chaque risque important.
3. Recontrôler au head exact, arrêter si blocage ou périmètre conflit ; ne pas dérouler un plan destructif sans autorisation.

## Preuve attendue

Registre risques avec état, mesure et décision de livraison.

Critère proposé : 0 changement hors périmètre ; restauration définie ; vérification service worker. Cible à mesurer, pas un résultat déjà obtenu.

## Limites

Préserver textes, réponses, barèmes, programmes et médias validés sauf instruction explicite ; palette canonique et états scientifiques. Pas de donnée élève nominative ni d’appel à un service externe sans mandat. Jouer les écrans modifiés à 390 et 1280 px (n°399), contrôler le périmètre, recalculer les ressources hors ligne si affectées. Aucun droit de fusion supplémentaire.

## Inspiration et provenance

Workflow n°36 du catalogue Genspark (Évaluer et atténuer les risques du projet, éditeur : Anthropic, observé 02/01/2027) : https://www.genspark.ai/fr/skills. Adaptation locale originale, non importée de Genspark ; aucune dépendance nouvelle, aucun code externe.
