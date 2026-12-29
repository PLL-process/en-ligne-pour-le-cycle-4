# 4e C6.1 — Chronogramme d'hystérésis

Avant : les deux courbes différaient ; la pompe était dessinée éteinte quand la mesure initiale était sous le seuil et l'état final du panneau droit contredisait le redémarrage sous 35 %. Les barres n'étaient pas déduites des mesures. Après : une même série de 19 mesures illustratives, points visibles et barres calculées à chaque mesure, pendant une plage horaire autorisée. Le seuil unique (<40 %) démarre cinq fois, le programme à hystérésis (<35 %, arrêt >45 %) une fois puis s'arrête une fois. Le texte indique l'étendue totale des variations, 2–4 points, et non leur seule amplitude ; l'affirmation excessive selon laquelle tous les systèmes utilisent l'hystérésis disparaît. Il ne s'agit pas de relevés expérimentaux. La règle est celle du programme de l'activité elle-même et correspond à l'aide 2.

## Tests effectivement exécutés

- Valeurs : [42, 39, 41, 38, 42, 39, 41, 38, 42, 36, 33, 36, 38, 41, 44, 46, 43, 41, 40]. États seuil unique : [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]. États deux seuils : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0]. Assertions de 5 démarrages à gauche, 1 démarrage et 1 arrêt à droite, conservation entre seuils (bornes comprises), barres produites directement des suites. XML bien formé.
- 21 éléments script identiques ; 17 scripts inline passent node --check ; {'id': 280, 'name': 147, 'value': 146, 'data-check': 5} attributs inchangés. Tous champs, exercices, corrections et liens inchangés hormis l'objet SVG de l'activité 2 ; anciens médias préservés.
- Comparatif écran rendu Inkscape (copie temporaire sans feuille CSS @media print, conservée dans les SVG livrés). Vérifications CI / Pages restant après fusion.
