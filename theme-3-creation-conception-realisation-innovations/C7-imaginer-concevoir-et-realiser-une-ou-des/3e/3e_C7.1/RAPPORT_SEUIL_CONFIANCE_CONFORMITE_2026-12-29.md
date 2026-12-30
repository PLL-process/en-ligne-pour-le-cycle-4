# Capteur de confort, 3e — une preuve au lieu d'une réponse soufflée (29/12/2026)

## Correctif local
- Avant, Chrome réel, activité 0, page complète : au premier déplacement du curseur de 24 à 25 °C, le texte affichait le seuil de 28 °C. Cela contredisait le seuil caché de la consigne.
- Après : le texte décrit l'état et invite à localiser la transition degré par degré, sans afficher le seuil. La règle stricte, la plage 15–40 °C et les verrous de montée/descente demeurent.
- Avant, QCM « Trouver le seuil » : renvoi implicite au simulateur de la séquence, sans banc à côté de la question.
- Après : le modèle thermique à seuil unique est utilisable sous la question, par curseur accessible au clavier. Il reproduit exactement la règle du modèle de la séquence et ne donne que l'état du voyant. La manipulation ne révèle pas directement la valeur du seuil et ne modifie ni réponses, ni barème ni sauvegarde. Ce n'est pas une mesure réelle.

## Vérification
Avant : le test de fuite échoue et les quatre contrôles d'intégration du simulateur échouent.
Après : les six contrôles structurels/algorithmiques et le test de comportement passent ; 26 valeurs entières et 7 transitions montantes/descendantes contrôlées par Node. Les 30 questions, choix, indices des bonnes réponses et clé de sauvegarde sont intacts. Tous les scripts JavaScript natifs passent node --check. Ce test n'est ni un essai d'un capteur réel, ni un essai réseau coupé. Chromium local n'est pas disponible pour les bancs Playwright existants ; le contrôle de publication se fait sur Pages dans Chrome.

## Audit de couverture : autre correction distincte, non réalisée ici
Le BO n°9 du 29 février 2024, annexe technologie cycle 4, p. 15, ainsi que _outils/data_competences.py associent **3e_C8.1** à la simulation de tenue mécanique d'un matériau et **3e_C8.3** à la proposition de protocole pour valider comportement et performances d'un objet. L'activité thermique 0/2 n'éprouve aucun matériau. La matrice de couverture range déjà 11–16 sous C8.3, 17–19 sous C9.2, 20 sous CRCN et 21–29 sous C9.1 ; elle ne concorde donc pas avec l'étiquette générale SIM → C8.1. Le générateur d'audit _outils/build_audit.py signale déjà cette anomalie ; elle est antérieure à ce correctif.

À traiter ensemble : séquence, QCM (étiquetage question par question, pas substitution aveugle), synthèses élève/professeur, fiche, manifest, lexique généré, couverture via le générateur et tests de cohérence. Conserver les clés historiques de sauvegarde, le référentiel global, les vrais lots mécaniques et toutes les compétences de la progression. Ne pas modifier PRONOTE avant une vérification indépendante des associations. Aucun changement de compétence dans cette PR.

Source officielle : https://www.education.gouv.fr/sites/default/files/ensel802_annexe.pdf#page=15

## Prudence didactique
La frontière est un choix de ce modèle pédagogique : aucun seuil médical ou réglementaire n'est affirmé.
