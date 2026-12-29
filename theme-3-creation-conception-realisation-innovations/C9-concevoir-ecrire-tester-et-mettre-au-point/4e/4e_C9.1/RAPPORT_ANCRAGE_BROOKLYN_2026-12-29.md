# Jardin connecté 4e — cohérence géographique et scientifique, 29/12/2026

Mandat de Pascal : thème 1 Chine, thème 2 Martinique, thème 3 New York. La conception et les essais de ces quatre séquences du thème 3 ont lieu à Brooklyn dans des collèges fictifs ; l'installation du thème 2 à Sainte-Luce reste distincte. Les illustrations préalablement validées étaient déjà documentées à Brooklyn et restent strictement intactes, de même que les crédits.

| Séquence | Avant | Après et raison |
|---|---|---|
| C9.1 | Lieu générique, perte fixe de la moitié de l'eau au soleil | Brooklyn ; évaporation dépendant des conditions, plage horaire et seuils pédagogiques à tester, étalonnage réel nécessaire. |
| C7.3 | Lieu générique, sol supposé humide en permanence | Brooklyn, exposition saline posée comme hypothèse du scénario de 900 m ; exposition répétée des parois à l'eau sans saturation permanente. Même critères, seuils et calculs ; correction et QCM précisées. |
| C7.5 | Trois collèges non localisés, seuil 35 % sans statut | Trois collèges fictifs de Brooklyn ; 35 % est le seuil du modèle, pas une mesure universelle d'un Grove analogique. |
| C7.7 | Lieu générique, sonde annoncée longue de 20 mm | Brooklyn ; méplat du modèle étudié de 20 mm, distinct de la photographie du Grove réel. |

## Sources scientifiques relues
- University of Minnesota Extension, [Watering the vegetable garden](https://extension.umn.edu/yard-and-garden/watering-the-vegetable-garden) et [Gardening in hot weather](https://extension.umn.edu/yard-and-garden/gardening-in-minnesota/gardening-in-hot-weather) : évaporation, besoins variables et excès d'eau.
- Seeed Studio, [Grove Moisture Sensor](https://wiki.seeedstudio.com/Grove-Moisture_Sensor/) : valeurs analogiques indicatives selon le milieu, à interpréter et calibrer pour un usage réel.
- Le jardin fictif est illustré à partir du Sunshine Community Garden, Brooklyn, June 2026 (CastIronSeasoner, CC BY 4.0), crédits existants conservés. Aucune affirmation qu'un collège réel est à exactement 900 m.

## Contrôles effectués avant publication
- 4 HTML entièrement comparés : 103 blocs script au total, 102 strictement identiques ; un bloc C7.3 modifié uniquement pour le libellé et la migration ciblée des quatre champs. IDs, sources, liens, noms de champs identiques, autres valeurs inchangées.
- 87 scripts JavaScript contrôlés par node --check (y compris QCM). Test Node ciblé de l'expression de migration : 6/6 assertions (les quatre choix migrent, les deux champs hors périmètre restent intacts).
- Chrome sur version publiée avant correction : activité 0 C7.3, quatre réponses, 4/4 et texte initial observés.
- Playwright local n'a pas démarré (binaire Chromium absent) : aucun succès revendiqué. La vérification après déploiement doit être effectuée dans Chrome cloud, notamment la restauration du choix précédent et la présence du texte corrigé en mode Mission.
- Pas de test physique du capteur, de matériel scolaire, ni de contrôle hors ligne complet. Aucun film, voix, image, TP, donnée ou barème modifié.
