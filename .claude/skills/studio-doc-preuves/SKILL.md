---
name: studio-doc-preuves
description: "À utiliser pour établir ou vérifier le dossier de preuves scientifiques, les affirmations, données, unités, sources et incertitudes d'un film pédagogique."
---

# Dossier de preuves et fact-check

Entrée : 00-brief.md. Sorties : 01-recherche.md et 02-affirmations.csv (contrat dans studio-doc-showrunner/references/contrat-livrables.md). En L3, rechercher l'erreur autant que la confirmation.

1. Délimiter le phénomène, l'échelle, les conditions, le modèle et la compétence visée. Distinguer une donnée de simulation d'une mesure.
2. Collecter à partir des sources **ouvertes et réellement consultées** : documents de fabricants ou notices pour le fonctionnement d'un produit, revues et publications scientifiques pour la physique, mesures institutionnelles, référentiel officiel pour le programme. Une source secondaire réputée peut orienter ; on remonte à la source primaire quand elle existe et est accessible.
3. Donner un ID stable Sxx à chaque référence, URL ou DOI exact, auteur/institution, date et localisation (page, section, tableau, mesure). Axx pour chaque affirmation atomique. Relier les nombres, unités, scènes et corrections à leurs IDs.
4. Recouper en priorité les affirmations structurantes, chiffrées, disputées (deux sources indépendantes quand c'est possible ; à défaut source unique et limite explicite). Verrouiller toute affirmation centrale non vérifiée. Aucune invention de référence, citation, valeur ou expérience.
5. Chercher activement les erreurs possibles : confusion causalité/corrélation, unités, arrondis aux seuils, signes, changement d'échelle, modèle trop général, date, sélection de données, limites d'un capteur, conditions d'un essai. Pour un dispositif nouveau, ne pas annoncer une conformité industrielle non mesurée.
6. Étiqueter le statut : FAIT ÉTABLI, CONSENSUS MAJORITAIRE, DÉBAT ACTIF, HYPOTHÈSE DE TRAVAIL, CONTESTÉ, RÉFUTÉ, À VÉRIFIER. Le script reflète exactement le statut. Pas de fausse controverse, pas de fausse certitude.

Exemple de ligne : A04 | valeur et conditions | formulation autorisée | S02 p.3 | S03 table 2 | CONSENSUS | unité/limite | vérifié le ... | ne pas dessiner de flèche si le mécanisme ne le justifie pas.

**G1 :** synthèse de ce qui est établi/nuancé/incertain/à retirer ; bibliographie exploitable ; aucun chiffre central orphelin. Si l'accès est bloqué, noter ce qui manque et chercher la source primaire alternative, jamais simuler une lecture. Relecture qualifiée humaine pour les sujets à risque ; un agent ne remplace pas un expert.
