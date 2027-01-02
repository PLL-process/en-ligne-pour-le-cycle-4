---
name: premium-revue-skill-tiers
description: "Examiner chaque skill externe avant exécution : commandes, réseau, permissions, données sortantes, licence. Complément spécialisé pour le site de technologie cycle 4 : revue skill tiers."
---

# Revue skill tiers — extension Ultra Premium

**But.** Examiner chaque skill externe avant exécution : commandes, réseau, permissions, données sortantes, licence.

**Quand l’utiliser.** Lors d’un lot explicitement consacré à ce besoin ; point de départ proposé : Compétences tierces et IA locale. Ne pas déclencher une refonte générale ni modifier une page hors périmètre.

## Prérequis et routage

Lire la règle ou méthode existante applicable ; réutiliser ses composants et tests, ne pas la remplacer : [controle-qualite-lot](../controle-qualite-lot/SKILL.md), [licences-medias-education](../licences-medias-education/SKILL.md). Lire le journal et réserver les fichiers selon le relais avant mutation.

## Protocole ciblé

1. Lire la source et la licence dans dépôt officiel (version pin si disponible). Inspecter références, scripts, dépendances, commandes, accès, réseau et sortie de données sans exécuter.
2. Comparer capacité locale existante ; privilégier adaptation originale sans code tiers quand source ou droits incertains.
3. Interdire exécution aveugle, secrets, accès PRONOTE et mutation externe non mandatée ; effectuer un banc isolé si l'installation de code est explicitement autorisée et nécessaire.

## Preuve attendue

Inventaire source/licence/version, classification adapté/importable/refusé, dépendances et preuve de sécurité.

Critère proposé : Revue complète de SKILL.md, dépendances et version ; aucun script tiers lancé à l’aveugle. Cible à mesurer, pas un résultat déjà obtenu.

## Limites

Préserver textes, réponses, barèmes, programmes et médias validés sauf instruction explicite ; palette canonique et états scientifiques. Pas de donnée élève nominative ni d’appel à un service externe sans mandat. Jouer les écrans modifiés à 390 et 1280 px (n°399), contrôler le périmètre, recalculer les ressources hors ligne si affectées. Aucun droit de fusion supplémentaire.

## Inspiration et provenance

Workflow n°39 du catalogue Genspark (Examen de la sécurité des prompts, éditeur : GitHub, observé 02/01/2027) : https://www.genspark.ai/fr/skills. Adaptation locale originale, non importée de Genspark ; aucune dépendance nouvelle, aucun code externe.
