# Boucle 7 — Banc simulé du mât et protocole

Base main 4b495e0c.

Avant : Le banc de flexion/traction en tête de séance peut être éloigné des questions et du relevé.

Après : Le banc de flexion/traction en tête de séance peut être éloigné des questions et du relevé. On rapproche l’instance existante sans modifier modèle, valeurs, protocole, sécurité ou résultats.

Une seule instance originale, déplacement et retour au titre réellement actif du mode Mission (séquence 6, #1906), pas de duplication du moteur, ni des ID ou des réglages. Le bouton rapproche le véritable banc sans recharger la page ; la séquence conserve ses verrous et ses sauvegardes. Aucun corrigé ni réponse ajouté ; aucune modification des voix, films, TP externes ou de l'évaluation. 24 scripts originaux strictement identiques.

Tests avant/après : script de test local vérifie présence/absence du dock, déplacement, conservation des éléments, retour à l’activité originale lorsque le titre se masque, contrôle des ID/scripts. Essai navigateur réel après déploiement, et pas de manipulation physique revendiquée.
