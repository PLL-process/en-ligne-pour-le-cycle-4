# 5e C8.1 · Patère du hall — fiabilité du simulateur de flexion

**Anomalie reproduite :** à 250 kg, le PLA affiche 245,3 MPa (valeur calculée exacte 245,25 MPa) et « le crochet plie pour toujours » alors que la résistance à la rupture tabulée est de 50 MPa et la limite élastique tabulée de 45 MPa. La forme du crochet est schématique et statique ; le modèle de flexion élastique ne calcule aucun comportement post-élastique ou rupture de la pièce.

**Correction :** distinguer domaine élastique avec marge, domaine élastique sans marge, limite atteinte, limite dépassée, résistance à la rupture tabulée atteinte ou dépassée. Afficher la résistance tabulée ; annoncer qu'au-delà de la limite la contrainte calculée est une extrapolation et que la résistance à la rupture du matériau ne prédit pas la rupture de la pièce complète. Le coefficient de sécurité et la décision sur la marge restent ceux du modèle existant. L'exploration conserve un statut lisible dans le récapitulatif sans toucher aux relevés de service à 12 kg. Aucune animation de forme n'a été ajoutée hors du domaine. Le bloc de description accessible et trois explications environnantes rappellent la limite du modèle sans modifier aucune question, réponse, correction QCM codée ni barème.

## Preuves avant et après

- Avant : sortie JS réelle sous PLA 250 kg, « le crochet plie pour toujours », 245,3 MPa, limite 45 MPa, coefficient 0,2, décision écarté.
- Après : même calcul, même coefficient et décision ; « Rupture tabulée dépassée », résistance tabulée 50 MPa, message explicite « le modèle élastique ne calcule pas la rupture de la pièce ni sa forme réelle ; cette valeur est une extrapolation ».
- Comparatif avant_apres.jpg : schéma à partir des valeurs relevées du vrai code via Node, **pas** une capture du navigateur. Valeurs brutes avant.json et apres.json. 
- Le générateur simulateur.py, situé dans le dossier 5e C8.1 et source du bloc, reçoit le même classificateur et les mêmes libellés ; son fragment généré a réellement été importé et comparé pour éviter la réapparition de l'anomalie. patere.py (modèle de calcul et matériaux) reste intact.

## Tests réels

- Avant correction, le nouveau test échoue car le classificateur ne distingue pas les états.
- Après, **5 083 assertions réussies** sur 5 matériaux × 250 masses, seuils exacts avant/à/après marge, limite et résistance à la rupture tabulée, accès boutons et feedback via DOM minimal, 250 kg, valeurs invalides 0/251/12,5/NaN, service 12 kg (5 essais, 4 retenus, preuve bois écarté intacte), séparation service/exploration.
- Modèle numérique MAT, GEO, formule contrainte(kg), ATTENDUS, totalité des fieldsets questions/choix, liens et sources médias strictement inchangés. 18 autres scripts identiques sur 19, 202 identifiants anciens conservés, deux nouveaux identifiants de lecture seulement. Transformation réversible exactement vers le HTML de base. Les fichiers QCM, Blender et films ne font pas partie du diff.
- Le test de régression tests_domaine_patere.mjs est ajouté au dossier de la séquence, exécutable avec Node.
- Le fichier de base provient du commit 52e71818a25e693c080213c354521ca714ea0a18 et le git hash-object correspond au tree. 
- Chromium réellement indisponible sur l'environnement local (binaire Playwright absent), pas de test visuel ou d'intégration navigateur déclaré passé. Tests GitHub Pages et rendu tactile à réaliser.
