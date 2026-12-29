# 3e C7.8 — Deux stations : correction du temps et de la numérotation du banc

Base GitHub vérifiée : main 52e71818a25e693c080213c354521ca714ea0a18, arbre ec6b26c22d0d52ca85932cc98d5d5a7b96e4dc2b. Fichiers utiles téléchargés, chaque SHA Git vérifié.

## Avant → Après → Pourquoi

| Avant | Après | Pourquoi |
|---|---|---|
| Chaque mesure porte seq 417, y compris les nouvelles. | Nouvelles mesures : 417, 418, 419… même si elles ne sont pas reçues. | Le numéro d'ordre permet réellement de repérer une copie et un numéro manquant. |
| Couper/rétablir avançait arbitrairement l'heure. | Seule une nouvelle mesure avance l'horloge de 5 min simulées. | Une action de liaison n'est pas une nouvelle mesure. |
| Premier envoi coupé affiche « muette depuis 15 min ». | À 5 et 10 min : surveillance, seuil non atteint. À 15 min : troisième envoi manqué, comportement choisi évalué. Ensuite la durée affichée évolue. | La règle du lot et les corrections existantes sont enfin cohérentes avec le banc. |
| Pas d'expérience de retransmission distincte. | « Renvoyer le dernier message » conserve son seq et son heure de mesure, sans avancer le temps. Une copie numérotée déjà reçue est ignorée ; un manque est signalé comme possiblement perdu/en retard, sans en affirmer la cause. | Préparer la lecture de séquence et l'activité de doublons, sans confondre message nouveau et copie. |
| Le rétablissement contenait du code de file d'attente inutilisé. | Rétablissement ne prétend pas recevoir de mesure : prochaine mesure attendue. | Aucune livraison fantôme, le prochain numéro révèle les envois manqués. |
| Vider le journal mélangeait le besoin de reprendre l'expérience et d'effacer son affichage. | Vider journal conserve l’état. Nouveau bouton « Recommencer le banc » rétablit 14:00, seq 417, liaison disponible, sans effacer réponses ni preuves. | Favoriser l'expérimentation et préserver les acquis. |

## Périmètre et hypothèses

Le banc simule un lien supposé sain juste avant la coupure, puis des envois réguliers toutes les 5 minutes. Le temps simulé n'est pas le temps de l'ordinateur ; la coupure et son rétablissement sont décidés par l'élève. Pas de simulation détaillée de deux horloges indépendantes ni d'ACK réel. Aucune connexion réseau réelle, aucune donnée d'élève. Le scénario d’alerte est une étude pédagogique et non une alerte authentique ni un dispositif de sécurité certifié. Seuils et règles de comportement métier du lot conservés. Le choix sans comportement continue d'afficher que l'objet ne sait pas quoi faire. La preuve de chaque comportement est enregistrée quand effectivement observée après le seuil ; les anciennes preuves validées ne sont pas effacées.

## Contrôles réels

Test de régression créé avant correction sur le code effectivement extrait de la séquence, dans un DOM de test. Avant : 2/10 réussis, 8/10 échouent dont deux anomalies d'origine reproduites exactement (journaux avant). Après : 10/10 réussis. Cas : numérotation normale, coupure sans avancement, seuils 5/10/15/20, comportement non choisi, trois comportements et preuves, rétablissement et trou, doublon, retransmission perdue, omission du seq, vider/recommencer. Fichiers RED.txt, GREEN.txt et trace_avant/apres.jsonl disponibles à l'orchestrateur. Le test autonome est livré au dépôt. Suite Playwright historique ajustée à l'attente de deux mesures préalables et nouveaux contrôles 5/10 ; son exécution a été tentée mais le binaire Chromium headless n'est pas présent, donc pas de réussite navigateur revendiquée. Tests navigateur, QCM et ressources complètes à rejouer en CI ou environnement équipé.

18 scripts de séquence, **un seul modifié** (banc et texte du verrou expérientiel), 16 checks syntaxiques Node effectués. IDs 263 existants tous inchangés + 2 nouveaux uniques ; 397 contrôles existants inchangés + 2 boutons nouveaux. Valeurs des réponses, questions, évaluations, barèmes, QCM, voix/films, données et ressources communes préservés. Fiche pédagogique explicite le nouveau fonctionnement. Le visuel AVANT_APRES.jpg est un schéma de résultats fondé sur les journaux réellement obtenus, **pas** une capture de navigateur. Aucun GitHub écrit.

Livrables : changes.json, quatre fichiers payload (séquence, fiche pédagogique, ancien test navigateur adapté, nouveau test autonome), rapport et illustration AVANT_APRES.jpg/SVG.
