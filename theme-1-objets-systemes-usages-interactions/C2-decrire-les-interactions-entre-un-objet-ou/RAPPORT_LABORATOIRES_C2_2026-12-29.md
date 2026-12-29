# Thème 1 · C2 · trois laboratoires visuels (boucle 5)

| Séquence | Avant | Après | Gain / garde-fou |
|---|---|---|---|
| 3e Pékin, activité 1 | La différence effectif/taux doit être déduite des questions et du CSV de 40 observations. | Mini-laboratoire à trois états sur un **autre exemple fictif** de bibliothèque : 2/10, 2/40, puis 4/50. Cases comptables avec symboles ✓/×. | Montre que 2 abandons ne donnent pas nécessairement le même taux (20 % puis 5 %) et que le taux agrégé est pondéré (8 %, pas 12,5 %). Ne livre ni les résultats du CSV ni les réponses à l'activité. |
| 4e Hangzhou, activité 2 | Exigence de produire moyenne et maximum par étape, sans contre-exemple compact avant manipulation. | Deux séries distinctes et fictives (10/10/10 et 1/1/28 s), trois barres de même échelle, zéro commun. | Même moyenne 10 s, maxima 10 et 28 s ; pas de réponse sur la borne Hangzhou ni remplacement du tableur. |
| 5e Shenzhen, activité 4 | Animation de pluie préexistante : plate = stagnation et exemple de panne, inclinée = évacuation. | Laboratoire facultatif après animation, quatre coupes schématiques (surface horizontale/inclinée et joint non vérifié/vérifié). | Sépare effet de géométrie et preuve de protection. Ni IP inventé, ni promesse d'étanchéité, ni modification du film/animation générée. |

## Contrôles
- Test rouge sur ancien HTML : nouveau laboratoire absent (`Il manque c2-pekin-denom`).
- Test vert DOM Linkedom + Node : 18 + 13 + 23 assertions (état des boutons exclusif, présence, libellé, panneau visible unique, réversibilité, éléments appariés).
- 24 + 31 + 52 scripts existants strictement identiques, un script additionnel autonome par page. Toutes les valeurs QCM et les contenus précédents inchangés. IDs comparés, aucun nouvel ID dupliqué. Aucun fichier commun, synthèse, film, voix, TP ou barème touché.
- Rendu Inkscape des quatre SVG de la coupe Shenzhen, planche inspectée ; dessins originaux schématiques sans sources externes. Aucun test physique d'étanchéité ou de débit, aucune image présentée comme une photo ou une mesure.
- Les exemples sont clairement signalés comme indépendants/fictifs. Tableur, CSV et anciennes animations restent prioritaires. Tous les boutons sont facultatifs, utilisables au clavier en HTML natif ; contenus alternatifs sans JavaScript par noscript.
- Les vérifications DOM ne constituent pas une recette Chrome ni un contrôle sur poste de collège. Captures avant/après réelles sur Pages à effectuer après déploiement ; les trois mini-pages HTML séparées sont uniquement des aperçus locaux, non prévues au dépôt.
