# Fiche pédagogique — Ajuster le programme du jardin (4e_C6.1 · C6.3)

## Identification

| | |
|---|---|
| **Niveau** | 4e (cycle 4) |
| **Thème** | 2 — Structure, fonctionnement et comportement des objets et systèmes techniques |
| **Compétence parente** | C6 — Comprendre et modifier un programme associé à une fonctionnalité d'un objet ou d'un système technique |
| **Codes travaillés** | 4e_C6.1 (analyser les données et en déduire des modifications à apporter au programme) · 4e_C6.3 (tester et valider, dans un environnement simulé ou réel, une modification du programme) |
| **Code volontairement non traité** | 4e_C6.2 (compléter un programme) — couvert par la séquence modèle existante `4e_C6.2/sequence-jardin-connecte-arrosage-automatique.html`, non modifiée, référencée au bilan |
| **Socle** | D1.3, D2, D4 |
| **CRCN / Pix** | 1.3 Traiter des données (lecture de relevés) · 3.4 Programmer — usage transversal |
| **Durée** | 2 séances de 55 min |
| **Objet-fil** | « Le jardin connecté » (clôture de l'arc 4e : C4 structure → C6.2 programme → C5 dépannage → C6.1/C6.3 ajustement) |
| **Place dans l'année** | Après le LOT 10 (« SOS jardin connecté ») : le matériel vient d'être innocenté, la panne restante est logicielle |

## Problématique

Comment corriger un programme qui « marche »… mais qui fatigue la pompe et gaspille
l'eau — sans risquer de casser ce qui fonctionne ?

## Déroulé

| Séance | Question directrice | Activités | Production |
|---|---|---|---|
| 1 — Analyser et déduire (C6.1) | Que racontent les relevés — et comment les transformer en corrections ? | Act. 1 (20 min) : lecture de trois extraits de relevés simulés, sans verdict (battement 47 démarrages, arrosage 13 h, cas normal de contrôle) · Act. 2 (25 min) : spécifier l’hystérésis (35/45) et l’interdiction d’un nouveau départ de 8 h à 17 h inclus, compléter l’algorigramme (la remise en ordre des six blocs est repliée et facultative). Les 13 cas du banc comprennent 8 h, 17 h et 18 h ; à 8 h on distingue départ, maintien et arrêt | 2 anomalies + causes au cahier · algorithme corrigé en 3 lignes SI/ALORS |
| 2 — Tester et valider (C6.3) | Comment modifier sans casser ? | Act. 3 : méthode en 5 étapes, 4 verdicts prédits, puis banc de test à 4 scénarios (verrou 4/4), sauvegarde, non-régression · Act. 4 : transfert (lampadaire qui clignote au crépuscule) | Tableau scénario→verdict · 4/4 au transfert |

## Différenciation

- **Versions** : 🅰 maquette + programme réel Vittascience/mBlock (sauvegarde du fichier d'origine obligatoire ; TBT uniquement) · 🅱 banc de test intégré · 🅲 relevés imprimés + cahier.
- **Aides à 2 niveaux** partout ; corrections complètes après vérification.
- **Élèves rapides** : défis bonus (seuils cachés des appareils de la maison, compromis 35/45 vs 30/50, enquête « mise à jour qui casse »).
- **EBEP / DYS** : listes déroulantes exclusivement, banc au clic en ordre libre, navigation clavier, reduced-motion.

## Évaluation

- **Formative** : vérificateurs intégrés (verrou : 4 scénarios joués) + auto-positionnement par code.
- **Entraînement** : QCM 30 questions (15 par code, 6 sur document, dont quatre sur « Le programme corrigé du jardin », n°345, corrections exhaustives, réponses réparties 8/7/7/8).
- **Sommative** : à construire par l'enseignant (corrigé non publié dans le dépôt public). Items suggérés : relevés inédits à diagnostiquer (réfrigérateur qui bat) ; scénarios de test d'une hystérésis donnée.
- **LSU** : saisie par code (C6.1 / C6.3) via les critères de réussite affichés.

**Billet de sortie** (28/11/2026, n°330), en fin de séance 2 : le brasseur d'air de la salle informatique, un système
neuf. Question 1 (4e_C6.1) : lire les relevés, séparer le normal de l'anomalie (il tourne la nuit, salle vide), nommer
la ligne fautive et ajouter UNE condition d'heure avec ET. Question 2 (4e_C6.3) : deux scénarios chiffrés avec leur
verdict (la modification, la non-régression), puis une validation réelle limitée lue dans les relevés. Le
réinvestissement (activité 4) passe de 15 à 10 minutes : la séance tient en 55.

## Sécurité (transversale à la séquence)

- Très basse tension uniquement (maquette de classe : 5 V au plus) pour la version 🅰, carte et alimentation au sec, alimentation coupée avant de toucher un fil ; le secteur 230 V est explicitement désigné comme interdit.
- Règle logicielle de sécurité enseignée comme telle : sauvegarde AVANT modification, simulation AVANT réel, périmètre limité (plant témoin) AVANT généralisation.

## Matériel (version 🅰)

Maquette jardin des lots précédents (carte, capteur d'humidité, module horloge — ou une variable `heure` réglée à la main —, pompe 5 V), ordinateur avec
Vittascience ou mBlock, le fichier programme d'origine À SAUVEGARDER avant toute modification,
un verre d'eau et le plant témoin pour la validation réelle.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 3 (le banc de test) passe de 40 à 37 minutes. Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 4e_C6.1 | Act. 1 ; Act. 1a ; Act. 1b ; Act. 2 | Anomalie n°1 nommée ; Comparaison verbalisée ; Cas normal identifié | Act. 1 : 5/5, et les 2 anomalies + leurs causes recopiées sur une feuille de brouillon. ; Act. 1a : 5/5, et les 2 anomalies + leurs causes recopiées sur une feuille de brouillon. ; Act. 1b : 5/5, et les 2 anomalies + leurs causes recopiées sur une feuille de brouillon. | q1, q2, q3, q4, q5, q6, q7, q8 |
| 4e_C6.3 | Act. 3 ; Act. 3a ; Act. 3b ; Act. 3c ; Act. 4 | Méthode restituée ; Justification écrite ; Rôle de la simulation | Act. 3 : 4 scénarios joués au banc (4/4), 6/6 réponses, et le tableau scénario→verdict recopié sur une feuille de brouillon. ; Act. 3a : 4 scénarios joués au banc (4/4), 6/6 réponses, et le tableau scénario→verdict recopié sur une feuille de brouillon. ; Act. 3b : 4 scénarios joués au banc (4/4), 6/6 réponses, et le tableau scénario→verdict recopié sur une feuille de brouillon. | q16, q17, q18, q19, q20, q21, q22, q23 |

<!-- report-lsu : fin -->
