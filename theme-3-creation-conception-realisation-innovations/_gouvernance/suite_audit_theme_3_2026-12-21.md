# Thème 3 · Concevoir, tester et rendre la preuve vérifiable

**21 décembre 2026 · Technologie cycle 4.** Suite de l’audit du 20/12 et des corrections déjà fusionnées. Base : `main` après #1391. Conformité lue au [BO n°9 du 29 février 2024](https://www.education.gouv.fr/sites/default/files/ensel802_annexe.pdf). C7 à C9 sont les codes de classement du site, pas les numéros du BO. Le fil X cité dans le cadrage n’était pas accessible ; aucune citation ou recommandation ne lui est attribuée.

## Sept supports et huit pages élève

| Support | Ce qui change | Ce que l'élève peut prouver |
|---|---|---|
| 5e C7.1 · Mini-projet objet | Comparer les solutions avec le même critère d’installation, puis tester séparément la fiabilité. À 3 m, faire reconnaître quatre états du voyant dans un ordre non annoncé, éclairage constant. | Distingue la logique dans le modèle de la visibilité mesurée sur le prototype. |
| 4e · TP CAO Socle et assemblage | Le contrôle de fin vérifie le réglage millimètre et deux STL distincts, pas seulement le nom du ZIP. Source JSON et page générée alignées. | Un camarade peut vérifier l’unité à l’export et retrouver le Dé et le Socle dans l’archive. |
| 5e C8.2 · Patère | Distinguer les kg affichés et la force appliquée en N, sans changer l’unité des réponses du simulateur. | Interprète correctement ce que signifie une masse suspendue sur Terre. |
| 3e C8.2 · Mât | Décrire la décision quand les mesures plausibles sont toutes ≤ 40 mm, toutes > 40 mm ou de part et d’autre. | « À confirmer » n’est ni « conforme » ni « non conforme ». 40 mm reste inclus. |
| 4e C9.1 · Jardin | Comparer les parcours 34→35→45→46 et 46→45 ; rappeler l’état précédent. | Explique pourquoi à 45 % la même mesure peut donner deux états différents. |
| 3e C9.1 · Types Python | Isoler l’erreur virgule/point avec la même valeur de départ et afficher le type. | Observe le couple (45.0, 8), puis le décimal 25.0, sans que les autres erreurs cachent la preuve. |
| 3e C9.2 · Station d’alerte, tout-en-un et page 1 | Acquisition A1 en parallélogramme, conversion en rectangle, trois décisions et quatre commandes inchangées. Couloirs de retour hors blocs, points de jonction et sens fléché. Lecture textuelle et corrigé alignés. | Suit les trois seuils dans l’ordre. À 200 km/h, tester 63 d’abord conduit à tort à « tempête tropicale ». Le schéma reste celui d’une maquette scolaire, pas une vigilance officielle. |

Les aides et corrections restent là où l’élève en a besoin. Les textes enregistrés, scripts d’évaluation, valeurs de réponse, seuils et clés de sauvegarde sont intacts. Le critère affiché de l’activité 2 de la station est aligné sur le seuil déjà programmé : 13 sur 14, sans changer la validation. Le générateur des quatre pages a été relancé ; seule la page 1 change.

## Vérifié

- **173/173** dans le banc historique de la station, avec QCM, seuils, délais simulés, sauvegardes et accès par les quatre pages courtes. Lien interthème existant chargé dans le checkout pour le banc. **14 trajets fléchés**, aucune traversée d’un des cinq blocs de traitement dans le contrôle de géométrie.
- **16 ouvertures locales** à 390 px en profil tactile émulé et 1280 px : huit pages, aucune exception JavaScript, requête HTTP(S) ni débordement horizontal constatés. Un export autonome de la page courte de la station charge le nouveau SVG sans réseau ; les anciens renvois complémentaires interthèmes ne font pas partie de cette preuve.
- **112/112** pages éligibles au mode Mission sur le thème, **186/186** consignes avec bouton de lecture et zéro voix de navigateur seule au contrôle strict, **73** pages à champs sans écart tactile. Le contrôle mécanique du guidage du TP retourne **0 manquement**.
- Règles des bornes du jardin et 40 mm, et exemple Python, rejoués. Contrôle avant/après de la stabilité des scripts, valeurs de réponses, voix et liens sur les huit pages. Aucun nouveau barème ni fichier partagé.

## Limites

Pas d’essai sur tablette physique, de reconnaissance de voyant mesurée en classe, ni d’export Onshape effectué sur un compte. Le guide CAO reste consultable hors ligne, mais l’interface Onshape requiert une connexion pour faire le modèle. Aucun changement de programme, de stratégie de vigilance ou des autres thèmes. Premier lot ciblé issu de l’audit, pas une notation externe du thème.
