# Lot 20 · Thème 3 · Trois outils didactiques nouveaux

Validation de Pascal le 30 décembre à 11 h 19 (« Parfait continue ») après livraison des comparatifs. Les nouvelles activités complètent les exercices existants sans modifier les films ni voix. Aucun résultat PRONOTE. Bancs fictifs, aucune mesure physique revendiquée.

## Casquette imprimée : l’appui en coupe
- Support : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.7/sequence_3e_C7.7_produire-le-boitier.html#essai-casquette`
- Essayer un angle libre et une autre hauteur de couche ; visualiser les deux cordons et comparer deux expériences en ne changeant qu’un réglage.
- Contrôles : 1 532 assertions cumulées pour les deux laboratoires : grille de 76 angles × 5 hauteurs, contrôles et carnet A/B (Node, DOM simulé).
- Sources : ['theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.7/Images/labo_casquette_impression_complet.jpg', 'theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.7/sequence_3e_C7.7_produire-le-boitier.html']

## Pince à œuf : la limite de lecture
- Support : `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1/sequence_4e_C9_jardin-programme.html#essai-pince`
- Faire varier le seuil, activer la garde du modèle et comparer les courbes force simulée/lecture ; conserver deux essais réellement calculés.
- Contrôles : 1 532 assertions cumulées pour les deux laboratoires : grille de 30 seuils × 2 modes, contrôles et carnet A/B (Node, DOM simulé).
- Sources : ['theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1/Images/labo_pince_oeuf_complet.jpg', 'theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1/sequence_4e_C9_jardin-programme.html']

## Cyclone : carnet des quatre essais du programme
- Support : `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/5e/5e_C9.1/sequence_5e_C9.1-C9.3_boite_etiquetee.html#barriereSim`
- Trace indépendante des quatre exécutions du moteur Python : attendu/obtenu par cas, invalidation sur changement de code et stricte reconnaissance d’une seule ligne d’ordre.
- Contrôles : 30 assertions : éditeur Python + Skulpt exacts du dépôt en Node avec DOM simulé, ancien faux positif reproduit, nouveau rejet, quatre sorties, panne, invalidation et cas limite.
- Sources : ['theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/5e/5e_C9.1/sequence_5e_C9.1-C9.3_boite_etiquetee.html']

Les contrôles Node ont été rejoués avant fusion. Les essais UI simulés ne constituent pas une validation dans Chrome ni un essai du matériel réel. Vérification du site en navigateur à effectuer après déploiement.
