# Boucle 6 — relecture de la production au point de décision (variables)

Base : bf884cb7.

Avant : mode Mission séparait la production de sa question d’exploitation.
Après : une trace en lecture seule associée à chaque question concernée (document partagé pour les variables, décision pour les essais). Elle ne contient aucune valeur attendue, ne fait aucun calcul et lit uniquement les choix du tableau existant. Les blancs restent « — ». Aucun nouveau champ, aucune nouvelle clé de sauvegarde, aucun changement aux simulateurs, corrections, scripts existants, films ni voix. Impression : tableaux d’origine seuls.

Test : comparer DOM et scripts d’origine ; reproduire valeurs erronées, blancs, changements et restauration dans un DOM d’essai. Le contrôle visuel Mission sur Chrome est à effectuer après intégration.
