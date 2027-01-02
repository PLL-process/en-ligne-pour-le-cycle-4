---
name: premium-playground-preuve
description: "Simuler un paramètre à la fois avec prédiction, manipulation, résultat explicable, réinitialisation. Complément spécialisé pour le site de technologie cycle 4 : playground preuve."
---

# Playground preuve — extension Ultra Premium

**But.** Simuler un paramètre à la fois avec prédiction, manipulation, résultat explicable, réinitialisation.

**Quand l’utiliser.** Lors d’un lot explicitement consacré à ce besoin ; point de départ proposé : mBot2 (simulation), chaîne énergie station, réseau. Ne pas déclencher une refonte générale ni modifier une page hors périmètre.

## Prérequis et routage

Lire la règle ou méthode existante applicable ; réutiliser ses composants et tests, ne pas la remplacer : [labo-simulab](../labo-simulab/SKILL.md), [labo-a-hauteur-d-eleve](../labo-a-hauteur-d-eleve/SKILL.md), [banc-essai-programme](../banc-essai-programme/SKILL.md). Lire le journal et réserver les fichiers selon le relais avant mutation.

## Protocole ciblé

1. Extraire le modèle causal et les valeurs limites depuis source validée ; choisir un seul paramètre réglable pour la première exploration.
2. Construire prédire → modifier → observer → expliquer → réinitialiser ; séparer état d'interface et état scientifique.
3. Programmer cas nominal, limites, invalides, reset et répétabilité ; tester outils au point de question et à connexion coupée.

## Preuve attendue

Table d'essais attendus/obtenus, captures, code et résultats conservés.

Critère proposé : 10 cas normaux/limites ; résultat déterministe ; écran utile au point de question. Cible à mesurer, pas un résultat déjà obtenu.

## Limites

Préserver textes, réponses, barèmes, programmes et médias validés sauf instruction explicite ; palette canonique et états scientifiques. Pas de donnée élève nominative ni d’appel à un service externe sans mandat. Jouer les écrans modifiés à 390 et 1280 px (n°399), contrôler le périmètre, recalculer les ressources hors ligne si affectées. Aucun droit de fusion supplémentaire.

## Inspiration et provenance

Workflow n°17 du catalogue Genspark (Créer un terrain de jeu HTML interactif, éditeur : Anthropic, observé 02/01/2027) : https://www.genspark.ai/fr/skills. Adaptation locale originale, non importée de Genspark ; aucune dépendance nouvelle, aucun code externe.
