# 4e Hangzhou — deux mini-labos d’entraînement facultatifs

Ajouts indépendants, données fictives distinctes des exercices existants, sans score, sauvegarde de réponses ni dépendance réseau. Les documents et les TP restent prioritaires.

| Avant | Après | Gain pédagogique |
|---|---|---|
| A2 : calcul g/kg/km présenté textuellement avant le tableur. | Manipulation de trois distances et calcul en g équivalent CO₂/km avec échelle fixe, exemple différent des flottes. | Relier la masse, la distance et l’unité ; faire émerger une hypothèse et les limites du modèle. |
| A3 : deux questions comparant masses et précision. | Affichage simulé d’une balance au dixième sur trois valeurs différentes. | Distinguer résolution d’affichage, arrondi, exactitude et incertitude. |

## Contrôles
- Test initial échoue sur l’absence de mini-labos ; après ajout, 91 assertions DOM pour les quatre panneaux : changement des choix, état `aria-pressed`, résultats, unités et calculs indépendants, aucun champ évaluatif dans les ajouts.
- Test via Node et Linkedom ; pas de test navigateur ou physique exécuté ici.
- 23 scripts d’origine conservés octet pour octet ; aucun fichier commun ni QCM, synthèse, film, voix, TP ou barème touché.
- Composants fermés par défaut, clavier natif, message annoncé, animation uniquement d’une barre informative avec option mouvement réduit, repli textuel sans JS.
- Exemple indépendant et hypothèses explicitement fictives ; pas de nouvelle affirmation contextuelle sur la Chine.
