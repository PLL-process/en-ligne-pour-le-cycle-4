# Vérifier sur l’écran où l’on répond
Réservé aux exercices formatifs dont la réponse numérique est déjà déterminée par le cours et son vérificateur.
Sur le champ numérique, indiquer data-nombre-attendu, avec unité, indice et marge si nécessaire.
Utiliser le même attendu dans le vérificateur global. Ce contrôle local ne valide ni une activité entière, ni une expérience, ni un score.
L’indice d’une réponse fausse invite à chercher sans afficher la bonne réponse. Une réponse ouverte ou un résultat dépendant d’un choix de simulateur nécessite une autre forme de retour.

Intégration autonome : python _outils/verification_numerique/poser.py suivi des chemins HTML des pages opt-in. La pose est idempotente et ne fait aucun appel réseau. Les boutons et verdicts ne s’impriment pas.

Pour des champs qui complètent un même pseudo-code, marquer leur bloc data-nombre-groupe et chaque champ data-nombre-nom. Le bouton commun termine le bloc sans couper ses phrases. Les seuils restent des hypothèses tant que l’élève ne vérifie pas. Les mises à l’essai du simulateur conservent leurs propres verrous.

Les champs texte à réponse numérique, et eux seuls, peuvent aussi déclarer data-nombre-attendu. La lecture suit nb() du gabarit (virgule ou point, unité finale facultative). Pour des relevés formant un tableau, indiquer data-nombre-groupe-auto : le même bouton contrôle toutes les valeurs au pied du tableau ; l'élève peut corriger une ligne sans perdre les autres. Ne jamais annoter une valeur de réglage, une mesure personnelle non déterminée, ni une réponse à rédiger.
