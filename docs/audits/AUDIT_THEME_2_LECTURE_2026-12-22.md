# Thème 2 lu en entier — audit, corrections, liaisons séance / atelier (22/12/2026)

**Demande** : Pascal, « Oui » à « voulez-vous la même relecture sur le thème 2 ? ». **Lu** : 17 séquences, 23 banques de QCM
(700 questions), l'entraînement binaire et hexadécimal, l'entraînement au brevet, l'atelier Toulouse, le TP de domotique, l'atelier
Pix, le labo et l'évaluation Smart City, le relevé de 48 h de la station : environ 335 000 mots.

**Méthode** : la même que pour le thème 1 (skill `relecture-ligne-a-ligne`) : neuf relecteurs en lecture seule, constats prouvés,
points les plus graves revérifiés, arbitrage, application, puis intégration et tests. Programmes, algorigrammes et vérificateurs ont
été exécutés ; deux fichiers Packet Tracer ont été ouverts pour lire leurs adresses. Les cinq lots V3 de la Sentinelle, arrivés pendant
la lecture (#1480 à #1484), sont gardés et combinés.

## Ce qui a été trouvé : 306 constats

| Lot | Constats | Les plus graves |
|---|---|---|
| 5e lampadaire (C4.1, C5.1) | 30 | la voix des films dit que le détecteur allume la LED ; le nom d'un appareil pris pour son adresse ; « ce test vérifie tout » |
| 5e et 3e réseaux (C4.7) | 21 | une ancienne mesure (57 à 260 ms) dans la correction ; un doublon d'adresse dont on promet qu'il « échoue » |
| 4e serre, 3e pont numérique | 50 | le routeur « traducteur » ; un corrigé qui parle d'un autre essai ; une panne que Packet Tracer refuse |
| 4e jardin (C4.1, C5.1) | 32 | « un verre d'eau : la mesure chute » ; un bouton de lampe 230 V refait en plastique d'atelier ; un ordre de tests à deux réponses |
| 4e Book Train, eCall, domotique | 39 | un défi à deux réponses ; un programme qui ne compile pas ; un store qui ne remonte jamais |
| 5e et 4e programmes (C6.1, C6.2) | 45 | des relevés impossibles avec le seuil annoncé ; le schéma qui donne les six réponses |
| 3e station (C4.1, C4.3, C4.5) | 37 | un calcul juste refusé ; « transmettre = déplacer » ; l'image des matériaux qui est le corrigé |
| 3e réparer et programmer (C5.1, C6.1) | 25 | un arbre de diagnostic qui oublie le fusible ; des justifications justes refusées ; l'axe et le trou de même diamètre |
| 3e auto-test, brevet, Toulouse (C6.2) | 27 | l'ordre inverse, juste aussi, refusé ; un exercice du brevet recopié de la séance |

**Appliqués : 305, dont 4 en partie. Écarté : 1** (câble droit entre deux routeurs : à voir dans Packet Tracer). En partie : couleur
des triangles à chaque bout d'un câble, borne Wi-Fi de Filius, place du capteur de luminosité (sur la tête ou sur le mât), figure des
symboles restée sans page.

**Trouvé en corrigeant** : en 3e_C6.1, écrire la version 2 du programme dévalidait l'activité 3 : personne ne pouvait finir à 6 / 6
depuis le 21/12. En 4e_C4.1, le fichier Packet Tracer distribue les adresses .23 à .72, qui contiennent l'adresse fixe .50 de la carte :
la page le dit, le fichier est à corriger dans le logiciel.

**La reprise arrivait trop tard** : dans sept séquences du thème 2 et une du thème 3, la « 🔁 Reprise » qui doit ouvrir la séance était
posée après les activités (23 séances). Elles sont remontées, et `controle_reprise_espacee.py` le vérifie (repère R5, banc 12 / 12).

**L'image qui souffle**, tout le site : réponse lue dans l'image 62 → 50, image de corrigé 17 → 16, capitales dans la seule bonne
réponse 12 → 7. Ce qui reste signalé dans le thème 2 a été lu : ce sont de vraies lectures de document.

## Fusion : ce qui relie séance et atelier

| Séquence | Atelier ou entraînement | Ajout |
|---|---|---|
| 5e_C4.1 | coupes de composants | déplacées après l'activité 3, là où l'on parle du capteur |
| 5e_C5.1 | « D'où vient le trou ? » | rappelé au début de l'activité 3 |
| 4e_C4.1 | cahier des charges, Pix, eCall | l'exigence « résister à la pluie » reprise au boîtier ; eCall en fin de page, facultatif |
| 4e_C6.2 | TP de domotique | lien facultatif après l'activité 4 : la règle se dessine |
| 3e_C4.1 | loi d'Ohm, chaîne à compléter | une phrase avant le dimensionnement ; lien depuis « Réparer » |
| 3e_C4.3, C4.5 | binaire et hexadécimal | lien de retour vers le codage du rouge |
| 3e_C6.1 | brevet, auto-test | le brevet à la maison ; la suite annoncée |
| 3e_C6.2 | brevet, Toulouse | un renvoi après chaque activité, jamais avant la réponse ; mêmes formes dans les trois pages |
| 5e_C4.7, 4e_C4.7, 3e_C4.7, 3e_C4.8, 4e_C5.1, 4e_C6.1, 5e_C6.1, Book Train | aucun | rien d'inutile : la simulation ou le schéma EST l'atelier |

Demande de Pascal passée par la Sentinelle : dix séquences reçoivent, avant le QCM, le lien vers leur synthèse élève.

## Reste

- **À écouter par Pascal** : 17 consignes refaites, et la phrase 3 des trois films du lampadaire (« la carte met la LED à pleine puissance »).
- **À trancher** : dans un algorigramme, « commander » se dessine en rectangle en 5e et 4e_C6.2, en parallélogramme en 3e et dans un
  dessin de 4e_C6.1.
- **Réservé à une autre session depuis le 08/12, non touché** : l'activité de la séance 2 de 5e_C6.1 (ordre des questions ; deux refus
  du mode mission, déjà sur `main`).
- **À corriger dans Packet Tracer** : la plage DHCP du fichier du jardin (début .20, 30 adresses).
- **Non vérifié** : les durées en classe (estimées) ; le doublon d'adresse dans Packet Tracer 8.2 ; la maquette réelle ; un vrai
  téléphone ; l'impression à l'œil. Plusieurs schémas en ligne restent sous 14 px au téléphone.
- **Rouges déjà sur `main`** : 4e_C4.1 test 18 quater (cahier des charges imprimé), Book Train test 9 (repli sans Internet).
