# 3e — capteur de confort, New York : alignement didactique proposé

**État : candidat contrôlé hors publication.** Base main 770aa6fb. L'alignement exige une livraison coordonnée du thème 3 et du générateur d'audit transversal, puis régénération globale sur l'arbre final. Aucun changement de PRONOTE, de note, de référentiel global, de film ou de voix.

Le BO du 29 février 2024, p. 15, porte la validation mécanique (C8.1 dans notre référentiel) et la validation du comportement/performance (C8.3). L'objet thermique n'est pas une simulation mécanique. Les exercices de programme utilisent un modèle et préparent C9.1 ; ils ne démontrent ni la conception d'un programme structuré en fonctions, ni le pilotage d'un système réel C9.2.

## Avant → après

- Ancien : 10 questions attribuées à C8.1 (mécanique), toutes les 10 questions SEU à trois compétences CRCN, et les 10 ELA à C7.1. La matrice historique attribuait plusieurs questions de planning à un FAST/croquis qui n'apparaît pas dans ces questions.
- Candidat : attribution question par question, 7 C7.1, 1 C7.2, 6 C8.3, 10 C9.1 (notions et préparation), 1 C5.1 et 1 C5.2 (rappels), 1 CRCN 1.3, 3 questions de contexte sans code de compétence. Le QCM ne prétend pas à lui seul certifier la maîtrise. Aucun changement des choix, indices des bonnes réponses, ordre des questions, clé locale ou positionnement.
- Deux énoncés précisés : Q17, mesures autour du seuil pour éviter diagnostic sans preuve ; Q19, test distinguant deux hypothèses d'un modèle limité. Quatre lectures produisent trois changements d'état consécutifs (et non quatre). Une valeur correcte ne suffit pas à prouver la santé du capteur ou du câblage.
- Les sélections ciblées historiques restent utilisables grâce aux indices sauvegardés ; les nouvelles révisions ciblent les compétences réelles.
- Les badges et infobulles s'appuient sur les données du dépôt. Le lexique de 30 notions est régénéré par son générateur officiel, sans édition manuelle.

Le tableau CSV et le JSON de correspondance portent les 30 attributions exactes, et distinguent entraînement notionnel et production à observer.

## Contrôles effectués

- Tests RED/GREEN du défaut d'attribution ; 8 codes vérifiés avec le contrôleur du dépôt (dont zéro pour C8.1 et C9.2).
- 30/30 choix, bonnes réponses, ordre des questions et notions conservés ; 28 énoncés identiques, deux précisés. 30/30 correspondances de la matrice.
- 11 assertions de reprise ciblée testées avec Node et interface simulée (pas un navigateur réel).
- Le banc du seuil de #1926 reste vert (26 valeurs, 7 transitions). Syntaxe JavaScript des cinq HTML modifiés, OK.
- Générateur lexique : baseline à jour, nouveau lexique de 30 notions, vérificateur à jour.
- Générateur audit : 5 631 chemins thématiques exacts de l'arbre public et 69 fichiers QCM aux contenus SHA exacts ; les autres fichiers sont représentés uniquement par leurs noms, puisque le générateur n'inspecte que l'existence des pièces et lit le QCM. 114 lignes, seule la ligne 3e_C7.1 change sémantiquement entre deux régénérations. Il faut relancer les générateurs globaux sur le checkout complet final, avec les fichiers supplémentaires réellement intégrés.

Source officielle : https://www.education.gouv.fr/sites/default/files/ensel802_annexe.pdf#page=15

## À vérifier avant publication

Véritable navigation complète, révision ciblée historique/nouvelle, bilan et infobulles dans Chrome après intégration coordonnée. Générer les artefacts communs sur l'arbre final par le circuit de gouvernance ; ne pas fusionner à moitié. Aucun test de matériel réel ou hors réseau n'est revendiqué.
