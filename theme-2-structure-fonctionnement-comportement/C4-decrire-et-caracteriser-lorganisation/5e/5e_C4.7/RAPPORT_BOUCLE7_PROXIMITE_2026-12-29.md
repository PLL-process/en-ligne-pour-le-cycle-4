# Boucle 7 — Les deux traces d’envoi au moment de tirer la règle

Base : 4b495e0c255bfc219f2d1417fa339214466a28cd

Avant : Les questions de panne et de règle générale ne montrent pas les deux envois réellement joués dans le mini-simulateur, séparé dans son propre écran.

Après : Une seule table en lecture seule relit les observations exactes des deux envois et l’état de comparaison natives. Rien n’est calculé ni prérempli : les essais manquants restent manquants.

Ressource native : b7-traces. Questions ciblées : e5_3, e5_4. Aucun nouveau simulateur, aucune donnée inventée, aucune correction avancée ; les contrôles natifs, vidéos, voix, TP, évaluations et synthèses restent présents.

Vérifications RED/GREEN du DOM, de l’état natif et de la sauvegarde dans le dossier de fabrication. Validation graphique Chrome réelle après intégration nécessaire.
