# Shenzhen 3e C3.1–C3.4 · lire un relevé de température dans l’espace

**Activité 3 d)** — document de repli optionnel, sans modifier la mesure réelle ni le barème.

| Avant | Après | Pourquoi |
|---|---|---|
| Tableau numérique seul, formulé comme des relevés d'une autre classe. | Même tableau, plus coupe schématique interactive originale : porte, milieu, haut de l'armoire, extérieur ; deux heures. | Relier la grandeur mesurée à son emplacement, sans inventer une carte thermique continue. |
| Point en haut d'une armoire, sans consigne de hauteur accessible. | Point haut seulement accessible sans monter ni grimper ; autre point élevé accessible possible, hauteur à noter. | Préserver le protocole et éviter toute incitation à grimper. |
| Hausse attribuée à la salle et aux élèves/appareils. | Variation intérieure constatée dans le jeu simulé ; cause non établie, hypothèses à vérifier. | Distinguer observation, hypothèse et preuve. |

## Données strictement conservées
10 h 00 : 22,5 / 23,1 / 24,0 / 19,0 °C. 10 h 10 : 22,8 / 23,6 / 24,7 / 19,0 °C. Ordre : porte, milieu, haut de l'armoire, extérieur. La correction de l'écart de 1,9 °C est conservée. Le dispositif reste une représentation de deux séries de données fictives, pas une simulation physique, ni une photo ou une mesure de Shenzhen. Aucune carte interpolée ni nouvel indice évaluatif. Le tableau est conservé comme repli sans JS et pour l'impression.

## Contrôles
- Test rouge exécuté sur la version initiale : absence du document spatial.
- 27 assertions DOM (Linkedom 0.18.12, Node v24) : aller-retour entre les deux séries, valeurs, état des boutons, message accessible, tableau et champ de l'élève présents, sécurité et nuance causale.
- 25 scripts préexistants comparés et strictement identiques ; un seul script local ajouté. Aucun son, film, QCM, synthèse, réponse enregistrée, notation ou ressource commune modifiés.
- SVG rendu avec Inkscape ; premier rendu retouché pour éliminer le chevauchement des deux cartouches ; second rendu inspecté.
- Chromium local non fonctionnel (binaire manquant) : pas de prétention à un test navigateur local, ni à une mesure physique. Le contrôle Pages suivra la garde et la fusion.

Sources : données fictives du tableau original de la séquence ; schéma original, non photographique, sans dépendance distante. La manipulation réelle reste prioritaire.
