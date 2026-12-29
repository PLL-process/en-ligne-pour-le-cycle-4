# Boucle 8 — 20 supports / 20 transferts ciblés T2 5e–4e

Base : 489b7fb9919ac930fb7497c49dbec742027b6bb6

10 séquences + 1 TP puis 9 synthèses élèves. Aucun QCM noté ni PRONOTE. Après contrôle du journal, chaque transfert traite une situation nouvelle, un contre-exemple, une méthode de comparaison ou un test discriminant : il ne remplace ni le travail initial ni les synthèses.

## Avant / après / pourquoi
1. **sequence_5e_C4.1-C4.8_lampadaire_intelligent.html** — Comparer deux solutions — puissance et service rendu
   - Avant : note ou section existante (« À retenir : la démarche marche pour TOUT objet technique »), sans ce transfert.
   - Après : Deux lampadaires fictifs éclairent un parking. Leur puissance en fonctionnement est de 20 W et 12 W. Quelles informations manquent pour comparer réellement leur service et leur consommation d’énergie ?
   - Pourquoi : Il faut comparer les services à éclairement et zone comparables, puis les durées. Une puissance plus faible ne suffit pas à prouver une meilleure solution ni sa consommation totale.
2. **sequence_4e_C4.1-C4.9_jardin_connecte.html** — Comparabilité — relire une mesure
   - Avant : note ou section existante (« À retenir : une donnée téléversée »), sans ce transfert.
   - Après : Deux bacs du jardin affichent chacun 60 %. Les sondes sont différentes et l’on ignore leur calibration. Quelle conclusion peut-on défendre ?
   - Pourquoi : Deux indices égaux ne prouvent pas des quantités d’eau égales. On vérifie les sondes, leur calibration et les conditions de mesure.
3. **sequence_4e_C4.1-C4.2-C4.4_book-train.html** — Chaîne de travail — le fichier reste modifiable
   - Avant : note ou section existante (« À retenir : un même contenu, trois fichiers »), sans ce transfert.
   - Après : Le professeur te demande de changer un losange puis d’envoyer un aperçu net. Replace les trois opérations dans l’ordre logique.
   - Pourquoi : On modifie le .drawio, on contrôle les branches puis on exporte. Un SVG est adapté au zoom, un PNG à une image matricielle selon le besoin.
4. **sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html** — Tester une autre couche — ping et service
   - Avant : note ou section existante (« À retenir : la démarche du dépanneur »), sans ce transfert.
   - Après : Dans un réseau simulé, le capteur répond au ping mais aucune mesure ne s’affiche dans l’application. Quel test est désormais pertinent ?
   - Pourquoi : Un ping réussi n’établit pas le fonctionnement complet de l’application. On teste la transmission de données prévue, sans toucher au réseau réel.
5. **sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html** — Contre-exemple — imprimer est un autre service
   - Avant : note ou section existante (« À retenir : le ping est le test de livraison »), sans ce transfert.
   - Après : PC0 reçoit une réponse au ping du serveur. Peut-on en déduire que l’imprimante de la salle fonctionne ? Choisis les deux affirmations justes.
   - Pourquoi : La réponse prouve cet aller-retour vers le serveur. Elle ne prouve ni la disponibilité de l’imprimante, ni celle de tous les terminaux.
6. **sequence_4e_C5.1-C5.3_depanner_jardin.html** — Contre-test — un seul résultat ne suffit pas
   - Avant : note ou section existante (« À retenir : remplacer sans protocole »), sans ce transfert.
   - Après : Une sonde vient d’être remplacée dans une maquette hors danger. Le premier relevé est plausible. Quelle suite permet de distinguer un hasard d’un fonctionnement attendu ?
   - Pourquoi : Une mesure plausible isolée ne valide pas toute la chaîne. Des essais contrôlés en conditions distinctes permettent de vérifier le fonctionnement dans ce périmètre.
7. **sequence_5e_C5.1-C5.3_depanner_lampadaire.html** — Diagnostic prudent — distinguer anomalie et preuve
   - Avant : note ou section existante (« À retenir : l’inspection visuelle »), sans ce transfert.
   - Après : Un capot est fissuré, le capteur paraît intact. Quels éléments peux-tu inscrire dans le carnet avant toute manipulation ?
   - Pourquoi : Les deux observations sont recevables. La cause demande un test encadré par le professeur ; aucune intervention électrique n’est demandée ici.
8. **sequence_4e_C6.1-C6.3_ajuster_programme_jardin.html** — Test révélateur — le besoin n’est pas toujours le code
   - Avant : note ou section existante (« À retenir : une modification de programme »), sans ce transfert.
   - Après : Le programme démarre avant 8 h ou après 17 h, à moins de 35 %, et arrête au-dessus de 45 %. À 13 h, la pompe était déjà allumée, puis on lit 40 %. Que fait ce programme ?
   - Pourquoi : Il maintient l’état précédent. Si le besoin impose l’arrêt absolu aux heures chaudes, ce cas révèle une autre exigence à spécifier et tester, pas une preuve de panne réelle.
9. **sequence_5e_C6.1-C6.3_programmer_lampadaire.html** — Comparaison contrôlée — ne changer qu’un paramètre
   - Avant : note ou section existante (« À retenir : paramètre modifié »), sans ce transfert.
   - Après : Tu veux mesurer l’effet d’une durée qui passe de 5 à 8 s. Quelles conditions gardes-tu identiques pour comparer deux essais de nuit ?
   - Pourquoi : La durée change, les trois autres conditions restent identiques. Une comparaison ainsi contrôlée isole l’effet de la durée dans le modèle.
10. **sequence-jardin-connecte-arrosage-automatique.html** — Distinguer deux algorithmes concurrents
   - Avant : note ou section existante (« À retenir (séance 2) »), sans ce transfert.
   - Après : Deux programmes utilisent respectivement H < 30 et H ≤ 30 pour décider l’arrosage. Quel essai unique permet de les distinguer ?
   - Pourquoi : À 30 %, H < 30 est faux et H ≤ 30 est vrai. Le test à la frontière discrimine ces deux variantes hypothétiques.
11. **tp_algorigrammes_domotique.html** — Inspection d’un algorigramme — construire la preuve
   - Avant : note ou section existante (« bonus »), sans ce transfert.
   - Après : Tu veux prouver qu’un automatisme simulé ne réagit que si deux conditions sont vraies. Compose les essais en partant d’aucune condition vraie et en terminant par les deux vraies, de façon à isoler chaque condition.
   - Pourquoi : Les quatre combinaisons booléennes permettent de vérifier la condition ET dans ce modèle. Cela ne valide pas à lui seul un équipement réel.
12. **synthese_eleve_5e_C4.1-C4.8.html** — Bilan utile/pertes — l’énergie ne disparaît pas
   - Avant : note ou section existante (« Quelle énergie entre, et laquelle sort »), sans ce transfert.
   - Après : Le bloc LED du lampadaire reçoit de l’énergie électrique. Il éclaire et son boîtier chauffe un peu. Quelles formes d’énergie en sortent ?
   - Pourquoi : La lumière est l’effet utile, de la chaleur est également transférée. Toute l’énergie reçue ne devient pas uniquement de la lumière.
13. **synthese_eleve_4e_C4.1-C4.2-C4.4.html** — Limite d’un capteur — mesurer n’est pas localiser
   - Avant : note ou section existante (« Comment le wagonnet sait-il où aller »), sans ce transfert.
   - Après : Le wagonnet compte les tours d’une roue. Après un patinage, le nombre de tours est identique à celui prévu. Cela prouve-t-il qu’il est arrivé ?
   - Pourquoi : L’encodeur renseigne sur les rotations. Un repère ou un capteur de présence à l’arrivée, si le dispositif en dispose, fournit une preuve distincte.
14. **synthese_eleve_4e_C4.7-C4.9.html** — Plan d’adresses — écarter deux défauts différents
   - Avant : note ou section existante (« Comment préparer les adresses avant de brancher »), sans ce transfert.
   - Après : Le capteur possède 192.168.20.50 avec le masque 255.255.255.0. Pour un nouvel appareil sur ce même réseau fictif, quelles propositions sont à écarter d’emblée ?
   - Pourquoi : On écarte l’adresse déjà attribuée et celle du réseau .21. L’adresse annoncée libre reste à contrôler dans le plan avant de la configurer.
15. **synthese_eleve_5e_C4.7-C4.8.html** — Identifier sans confondre nom et adresse
   - Avant : note ou section existante (« Pourquoi chaque appareil a-t-il besoin »), sans ce transfert.
   - Après : Le lundi, l’appareil « Tablette-07 » reçoit une nouvelle adresse automatique. Son étiquette reste identique. Qu’est-ce qui a changé ?
   - Pourquoi : Le nom de l’appareil peut rester stable tandis que son adresse change. À un instant donné, l’adresse doit être unique sur le réseau.
16. **synthese_eleve_4e_C5.1-C5.3.html** — Arbitrage multicritère — un procédé ne suffit pas
   - Avant : note ou section existante (« Quel procédé choisir pour refaire le clip »), sans ce transfert.
   - Après : Pour remplacer un clip de capteur en volume, quelles informations dois-tu réunir avant de retenir un procédé de fabrication ?
   - Pourquoi : Forme, matériau, nombre de pièces et moyens disponibles guident le choix. Un essai encadré d’ajustement confirme ensuite la compatibilité dans le périmètre prévu.
17. **synthese_eleve_5e_C5.1-C5.3.html** — Lecture critique du carnet — la trace de validation
   - Avant : note ou section existante (« Rebrancher le câble, est-ce assez »), sans ce transfert.
   - Après : Une pièce de lampadaire pédagogique à très basse tension a été remplacée sous contrôle du professeur. Remets les trois éléments du carnet dans l’ordre logique.
   - Pourquoi : Le carnet donne l’état initial, l’action effectuée puis les essais et leurs résultats. Il rend la réparation compréhensible et vérifiable.
18. **synthese_eleve_4e_C6.1-C6.3.html** — Non-régression — conserver l’ancien service
   - Avant : note ou section existante (« Comment modifier le programme sans rien casser »), sans ce transfert.
   - Après : Une modification corrige des arrosages intempestifs. Quel contrôle complémentaire faut-il prévoir en plus de la vérification de ce défaut ?
   - Pourquoi : Le contrôle de non-régression rejoue les comportements qui fonctionnaient auparavant. La conformité d’un cas ne prouve pas tous les autres.
19. **synthese_eleve_4e_C6.2.html** — Échelle et unité — une valeur brute n’est pas un pourcentage
   - Avant : note ou section existante (« Comment le programme lit-il le capteur »), sans ce transfert.
   - Après : Une entrée analogique renvoie 512. Une autre page affiche 50 %. Quelle précaution dois-tu prendre avant de dire que ces valeurs décrivent la même humidité ?
   - Pourquoi : Une valeur brute ne devient un indice en pourcentage qu’après la conversion prévue et, si nécessaire, un étalonnage.
20. **synthese_eleve_5e_C6.1-C6.3.html** — Suivre origine et destination — reconnaître un ordre
   - Avant : note ou section existante (« Quelle est la carte d'identité du programme »), sans ce transfert.
   - Après : Lors d’un passage au pied du lampadaire pédagogique, le capteur fournit une information, la carte décide et la LED reçoit un ordre. Quelles données sont utilisées par le programme, avant sa décision ?
   - Pourquoi : Le programme utilise les mesures et ses paramètres pour décider, puis produit une commande vers la sortie.

## Contrôles
- 20/20 RED/GREEN du DOM, mauvaises réponses, deux indices, accès méthode, réussite et reset.
- 20/20 plan Mission natif, sans nouveau champ évalué.
- Les scripts d’origine et les contrôles/médias existants restent identiques. Toutes les bases correspondent aux blobs du main indiqué.
- Accessibilité : boutons 44 px, état aria-pressed, retour aria-live, clavier natif, contraste foncé sur clair, grille responsive, aucun motif uniquement coloré. Impression : panneau facultatif masqué, contenu original intact.
- Les résultats restent locaux à l’écran, non notés ; aucun stockage supplémentaire ni crédit automatique.
- Contrôle visuel Chrome réel, hors connexion en navigateur et classe physique à effectuer. Aucun push.
