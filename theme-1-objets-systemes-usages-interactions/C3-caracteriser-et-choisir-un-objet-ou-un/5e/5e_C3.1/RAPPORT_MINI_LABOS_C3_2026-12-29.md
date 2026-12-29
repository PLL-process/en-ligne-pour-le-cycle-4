# 5e Shanghai — deux mini-labos d’entraînement facultatifs

Ajouts indépendants, données fictives distinctes des exercices existants, sans score, sauvegarde de réponses ni dépendance réseau. Les documents et les TP restent prioritaires.

| Avant | Après | Gain pédagogique |
|---|---|---|
| A2 : effet cumulé expliqué par un QCM. | Mini-labo d’un écart de 15 Wh/km sur trois distances, échelle fixe 150 kWh et unités explicites. | Comprendre l’effet de la distance, sans confondre énergie et CO₂ ni extrapoler à tout le cycle de vie. |
| A3 : questions de protocole avant lecture des résultats. | Comparaison de trois paires d’essais fictifs avec facteurs contrôlés ou confondants. | S’entraîner à identifier ce que les données autorisent à conclure ; aucun résultat du dossier fourni. |

## Contrôles
- Test initial échoue sur l’absence de mini-labos ; après ajout, 91 assertions DOM pour les quatre panneaux : changement des choix, état `aria-pressed`, résultats, unités et calculs indépendants, aucun champ évaluatif dans les ajouts.
- Test via Node et Linkedom ; pas de test navigateur ou physique exécuté ici.
- 27 scripts d’origine conservés octet pour octet ; aucun fichier commun ni QCM, synthèse, film, voix, TP ou barème touché.
- Composants fermés par défaut, clavier natif, message annoncé, animation uniquement d’une barre informative avec option mouvement réduit, repli textuel sans JS.
- Exemple indépendant et hypothèses explicitement fictives ; pas de nouvelle affirmation contextuelle sur la Chine.
