# Boucle 6 — Thème 3 · précision scientifique et lecture (5e / 4e)

**Base contrôlée :** ec2ce3b241d362feb1b9b7199c549d8608d7bab0. 6 séquences de Brooklyn/New York, six repères situés dans les activités. Les mini-cas ne remplacent ni les exercices ni leurs données.

| Séquence | Avant | Après / raison |
|---|---|---|
| 4e_C7.1 | Niveau → IPX4 au moins : un nombre et l'unité de son critère. | Distinction mesure/classe, exemples hors réponses et feedback corrigé. |
| 5e_C7.3 | Retirer une exigence, c'est toujours faire entrer quelqu'un. | Contre-exemple logique à deux critères, prudence sur les durées, maintien des valeurs du banc et du transfert Brooklyn. |
| 5e_C7.4 | Une source d'énergie n'est pas de l'électricité : c'est ce qui va devenir de l'électricité. | Schéma de lecture réserve/apport/alimentation, formulations et correction affinées, chiffres et réponses historiques inchangés. |
| 5e_C7.5 | Une entrée numérique ne sait répondre que « il y a de la tension » ou « il n'y en a pas ». | Distinction 1 024 codes / deux états, feedback de simulateur précisé ; fonction ALIMENTER du chemin USB conservée. |
| 4e_C7.5 | Le câble USB en fournit 500. | Lecture graphique du budget et garde-fou source/circuit/protections, aucun branchement réel nouveau. |
| 4e_C7.8 | Tout ce qui part est lisible par qui se trouve sur le chemin. | Chiffrement vs codage vs minimisation, transfert trames MAC et exceptions, formulation contextualisée. |

## Vérifications réellement effectuées

- 337 assertions structurelles et numériques : succès. 1 216 contrôles préexistants, noms, valeurs, options, IDs anciens, liens, images, films et styles d’origine inchangés. Tous les états ouverts/repliés historiques préservés ; 5 repères restent dans la correction repliée, le repère IP utilise des exemples différents du tableau.
- 130 scripts d’origine : 127 identiques, 3 modifiés uniquement dans les libellés de rétroaction (4 champs JSON du CdC, un retour du banc préau, un retour du banc jardin). Aucun changement de logique, de barème, de valeur radio ni de stockage. Deux scripts JS modifiés passent node --check ; le troisième est un JSON analysé et comparé structurellement.
- Contraste calculé : textes 7,90:1 à 12,97:1 sur blanc ; 9,43:1 à 11,85:1 sur panneau clair. Repères HTML autonomes, mise en page adaptative auto-fit, pas d’asset distant.
- Aucun nouveau câblage, essai physique, intervention réseau ou validation de matériel. Les modèles et nombres de l’exercice restent des hypothèses.
- Tentative Chromium CLI : impossible (exécutable véritable absent). Aucun test réel de rendu Chromium ou de parcours complet revendiqué ici ; à vérifier après déploiement. Aucun push effectué par ce banc.

## Références techniques publiquement vérifiables
- 4e_C7.1 : <https://iec.ch/ip-ratings>
- 5e_C7.5 : <https://docs.arduino.cc/tutorials/uno-rev3/DigitalReadSerial>
- 5e_C7.5 : <https://docs.arduino.cc/retired/boards/arduino-uno-rev3-with-long-pins/>
- 4e_C7.5 : <https://www.usb.org/sites/default/files/D1T1-2%20-%20USB%20Type-C%20System%20Overview.pdf#page=17>
- 4e_C7.5 : <https://compliance.usb.org/index.asp?UpdateFile=Policies>
- 4e_C7.8 : <https://www.cisco.com/c/en/us/support/docs/lan-switching/ethernet/12006-chapter22.html>
- 4e_C7.8 : <https://www.cnil.fr/fr/securite-securiser-les-sites-web>

## Non-régression
Aucun fichier SB3, audio, vidéo, QCM, synthèse, image ni TP modifié. Les textes de labels corrigés gardent leurs valeurs radio historiques pour préserver les réponses déjà sauvegardées. Les six cartes complètent l’apprentissage sans ajouter une évaluation.
