# Contrôles Scratch T2
Base : 52e71818a25e693c080213c354521ca714ea0a18, 17 pages récupérées et hash Git vérifié.
Les archives .sb3 sont des projets Scratch 3 nativement structurés (project.json + 3 SVG locaux, identifiants MD5). 4/4 CRC ZIP, références parent/next/inputs et XML, empreintes et absence de dépendances externes contrôlés dans check_zip.py.
Le runtime officiel scratch-vm 5.0.300 (scratch-storage adjoint) a été installé dans un dossier de travail isolé (aucune installation chez Pascal). Exécution réelle Node :
- Minuterie élève : drapeau vert, costume éteint ; corrigé : allumé dès le lancement, encore allumé vers 9,35 s, éteint vers 10,55 s. Le bloc attend exactement 10 s ; la vérification mesurée encadre la commutation, sans prétendre une précision à la milliseconde.
- Jardin élève : aucun ordre avant ajout des conditions ; 33 % à 6 h puis 38 % à 6,5 h restent à 0. Touche T, saisie précise 34.9/17.1 sans commande ; touche Espace envoie une mesure simulée. 
- Jardin corrigé : T saisie contrôlée ; 13 cas consécutifs (33/6 ON, 38/6.5 ON, 46/7 OFF, 33/13 OFF, 35/6 OFF, 33/8 OFF, 33/17 OFF, 33/18 ON, 45/18 ON, 40/13 ON, 46/18 OFF, 34.9/17.1 ON, 45.1/13 OFF) validés par vraie exécution Scratch VM + cohérence du costume. Reset drapeau vert : 40%,7 h, état 0.
- Les restrictions exactes du programme source sont respectées (strictement H<35 et heure<8 ou >17 ; H>45 pour arrêt). Pas de mise en marche à 8 ni 17, pas d'arrêt uniquement à cause du passage dans les heures chaudes. 
- 4/4 projets chargés/exécutés. Avertissement de moteur graphique absent attendu en Node headless : pas de vue d'éditeur GUI. Les SVG réellement extraits ont été rendus séparément via Inkscape et inspectés (ASSETS_SB3.jpg). Aucun résultat de test Scratch Desktop GUI / navigateur / tactile réel n'est prétendu.
- Diff HTML : tous scripts et contrôles historiques inchangés ; volet facultatif seul ajouté. Jardin rebasé sur le payload du document d'hystérésis corrigé ; insert_scratch.html permet de réappliquer exactement l'insertion à une version plus récente.
- Aucun élève, compte, ni publication Scratch ; corrigés séparés dans Scratch/prof, non liés depuis la page élève. Dépôt public : séparation pédagogique, pas une confidentialité technique.

## Book Train / auto-test (complément)
Source des deux séquences : main a570c80ea290ffcd0aff58ad583e1492b573bb43. Insertions uniques, scripts et contrôles historiques à l'octet. Chaque dossier fournit insert_scratch.html et insert_marker.txt pour rebase ultérieur.
Quatre nouveaux projets .sb3 validés CRC ZIP, références blocs/MD5/XML, ouverts et réellement exécutés dans Scratch VM 5.0.300 headless. 
- Book Train starter n'exécute que Recherche, aucune décision fournie. Corrigé : attente si wagonnet indisponible, chargement, en déplacement tant que l'arrivée n'est pas signalée, remise après arrivée, drapeau vert réinitialise. Signal arrivé précoce avant départ ignoré (remise à zéro au départ), puis nouveau signal A nécessaire ; position du sprite cohérente au sous-sol/en déplacement/3e étage. Modèle schématique non à l'échelle, aucune exploitation physique. Retour vide/dessin complet toujours dans draw.io.
- Auto-test starter : entrées/listes valides, aucune décision ni compteur de pannes exécuté sur Espace. Corrigé : reset des compteurs et liste à chaque test, boucle sur quatre organes, noms de panne conservés, message unique préparé, réception simulée indépendante. 0/1/1 sans panne, 2/1/1 avec pannes anémomètre + sirène, 2/1/0 sirène + radio, 4/1/0 toutes pannes ; reset et nouveau test normal vérifiés. Aucune commande réelle.
- Log runtime/test_more.log, rendu séparé des SVG natifs via Inkscape (assets), planches ASSETS_SB3.jpg. Pas de test graphique Scratch GUI ni tactile : rendu du moteur absent en Node. 

Toulouse : 2/2 projets chargés et exécutés dans Scratch VM 5.0.300, 7 cas de la situation p.9 contrôlés : absence de choix, absence de pièce, eau 100, jus 200 rendu 100, 50 refus restitution, jeton 0 refus distinct, 500 refus restitution, pas de distribution répétée. Reset, starter sans réponse. Aucun paiement réel. ZIP et structures vérifiées ; log de test test_toulouse.log.

URL directe et fichier local dans le premier geste ; GUI Scratch non testée.
