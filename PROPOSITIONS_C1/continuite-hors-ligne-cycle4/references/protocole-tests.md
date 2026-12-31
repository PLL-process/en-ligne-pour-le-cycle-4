# Recette C1 · preuves reproductibles

| Cas | RED attendu | GREEN attendu |
|---|---|---|
| Document .pkt/.sb3 explicitement lié | Non découvert malgré fichier existant | Présent, empreinte exacte, ouverture native testée séparément |
| Ressource dynamique de simulation | HTML seul ne voit pas le chargement | Trace navigateur + entrée acquisition/cache, manipulable hors ligne |
| Média lazy, poster, VTT, modèle GLTF et ses textures | Un seul fichier principal gardé | Ensemble de dépendances utilisable |
| Lien inter-dossier vers synthèse/atelier | Ne figure pas dans sélection du dossier | Acquis si nécessaire ou alternative explicitée |
| Ressource manquante, taille limite, 404/HTML renvoyé | Copie partielle | Indicateur ROUGE avec noms/chemins, aucune prétention de succès |
| Coupure pendant acquisition | Date sauvegarde trompeuse | Conserver ancienne copie complète, distinguer dernière tentative et dernière réussite |
| URL externe/compte/logiciel absent | Faux mode hors ligne | Préparation et parcours de secours documentés, pas de contournement |
| Mise à jour du service worker | Efface copie précédente/réponses | Cache conservé, version actualisée et données locales intactes |

## Résultats de référence 31/12/2026
- Séquences de rentrée, 7 .pkt : détecteur initial 0/7, candidat 7/7 ; 48 assertions de simulation du cache avec octets exacts et refus d'élargir à d'autres formats ou domaines. Ce n'est pas un test Chrome hors connexion.
- Publication #1981, garde et Pages vertes, contrôle HTTP des 14 fichiers exacts (5 séquences, JSON, service worker et 7 .pkt).
- Chrome connecté : réseau salle techno « 90 fichiers, 10,6 Mo » ; SOS serre première tentative 1/80 non gardé, relance réussie « 80 fichiers, 10,2 Mo ». Lampadaire copie incomplète : 31/119 puis 103/103 sur une relance ; cause non établie, arrêter les relances, ne pas annoncer un résultat complet. Le signal de copie partielle justifie la porte qualité.
- .sb3 et autres formats : contrôler dans le dépôt entier ; pas d'extension ajoutée sans inventaire et accord.
