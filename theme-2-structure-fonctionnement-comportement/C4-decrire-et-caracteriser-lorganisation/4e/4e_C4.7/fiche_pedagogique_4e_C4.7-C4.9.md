# Fiche pédagogique / inspection — SOS serre : l'objet connecté muet (Packet Tracer)

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 4e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 4e_C4.7 · 4e_C4.8 · 4e_C4.9 (atelier réseau dédié, complément de l'îlot C4) |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Compétence parente | C4 — Décrire et caractériser l'organisation d'un OST |
| Référentiel | BO n°9 du 29/02/2024 · codes arbitrés par `_outils/data_competences.py` (règle n°21) |
| Domaines du socle | D1 « Les langages pour penser et communiquer » (lire un plan d'adressage comme un document technique, rédiger un diagnostic en 6 lignes) · D2 « Les méthodes et outils pour apprendre » (coopération si travail à plusieurs, revue de plan croisée, fichier .pkt nommé et rangé) · D4 « Les systèmes naturels et les systèmes techniques » (conception du plan d'adressage, démarche de diagnostic) — détail par activité dans la séquence |
| CRCN | **2.3 Collaborer** et **5.2 Évoluer dans un environnement numérique** : compétences explicitement citées par le programme 2024 pour ces codes. **5.1 Résoudre des problèmes techniques** travaillée en complément — repère verbatim « Identifier des problèmes techniques liés à un environnement informatique. » (niv. 2 consolidé, niv. 3 visé : l'élève élabore SA démarche ; cartouche règle n°7 en act. 4 et défi sans procédure en séance 4) |
| Logiciel embarqué | Cisco Packet Tracer **8.2** (vérifié en conditions réelles) — doctrine « obligatoire sur classique » |
| Durée | 4 séances de 55 min |

## Sous-compétences

| Code | Intitulé officiel | Activités | QCM |
|---|---|---|---|
| 4e_C4.7 | Paramétrer une adresse IP fixe pour ajouter un objet connecté à un réseau local. | Passeport, 1, 3 | 10 q |
| 4e_C4.8 | Résoudre des problèmes pour assurer la communication entre les différents terminaux dans un réseau informatique (simulation ou réseau local déconnecté du réseau pédagogique). | 2, 4, Intervention réelle | 10 q |
| 4e_C4.9 | Compléter une simulation fournie pour valider le comportement d'un réseau informatique. | 5, Défi sans tutoriel | 10 q |

## Prérequis

Séquence 5e « Le réseau de la salle techno » (5e_C4.7-C4.8) : composants, topologie en étoile, lecture
d'une adresse « rue + maison », premier ping. La séance 3 de « SOS jardin connecté » (4e_C4.1→C4.9) peut
précéder ou suivre : l'atelier approfondit les mêmes codes. Fonctionne aussi en autonomie : l'activité 2
reprend en version courte les gestes de construction.

## Garde-fou de progressivité (4e = paramétrer et dépanner)

Vocabulaire INTRODUIT : adresse fixe (statique) vs DHCP (et réservation DHCP, en approfondissement),
passerelle (gateway), masque de sous-réseau (lecture 255.255.255.0), plan d'adressage, deux familles de pannes
(adressage, dont le cas adressage (masque), et liaison), démarche de diagnostic, fiche d'intervention, PDU/scénario de simulation,
verdict Successful.
Vocabulaire EXCLU (réservé 3e) : routeur, table de routage, protocole de routage, adresse publique/privée.
Progressivité du dépôt : décrire (5e) → **paramétrer une IP fixe et dépanner (4e, ce lot)** → routage
Internet (3e, « Internet jusqu'à Sainte-Luce » + atelier routage MQ→NY).

## Situation déclenchante et problématique

- **Situation** : la serre du collège, à Sainte-Luce. Un capteur d'ambiance neuf,
  correctement branché, ne donne aucune mesure — et l'imprimante à étiquettes est muette. M. Firmin
  missionne la classe : concevoir le plan d'adressage, paramétrer l'adresse fixe (passerelle comprise),
  et dépanner avec méthode — dans le simulateur, jamais sur le réseau pédagogique.
- **Problématique** : *Comment ajouter un objet connecté à un réseau local — et comment retrouver, avec
  méthode, la panne qui l'empêche de communiquer ?*

## Déroulé

S1 (55 min) : passeport réseau — 5 questions de diagnostic sans note, avec capsule de rattrapage 5e —
puis CONCEPTION guidée de SON plan d'adressage (recette en 4 étapes : recenser, rue, numéros uniques + .1
réservé, masque), production écrite, revue croisée, puis plan de référence en correction (act. 1).
S2 (55 min) : montage express du banc d'essai — recette A→G, ou départ direct depuis `4e_serre_DEPART.pkt`
(câblé, adresses vides) si le temps manque (act. 2) ; adressage des 4 terminaux avec passerelle et LA preuve
n°1 — `ping 192.168.20.50` vers le capteur qu'on vient d'adresser — puis deux preuves complémentaires aux
valeurs réellement observées (act. 3).
S3 (55 min) : la clinique du réseau — panne « mauvaise rue » (192.168.21.50) avec la boucle du dépanneur,
le mini-simulateur à verrou et les phrases guidées « J'observe / Je pense / Le test montre » (act. 4) ;
**intervention réelle** : les trois fichiers `4e_serre_PANNE_A/B/C.pkt` à diagnostiquer, fiche d'intervention
en 6 lignes.
S4 (55 min) : panne « liaison coupée » (Port Status Off) + validation par simulation sur le fichier fourni
`4e_serre_TECHNO-C4.pkt` (act. 5) ; **défi SANS tutoriel** — prouver la communication capteur↔serveur sans
procédure sous les yeux, en justifiant le test choisi ; bilan, auto-positionnement par code, QCM 30 q.

Un **mode essentiel** (bouton en tête de page) masque référentiel, corrections et approfondissements pour
les élèves que la densité de la page met en difficulté.

## Rôle de l'enseignant et trace écrite, séance par séance

La revue du 10/12/2026 (grille « séance de techno cycle 4 ») a relevé le même manque sur les neuf lots
réseaux et chaînes : le déroulé dit ce que fait l'élève, pas ce que fait l'enseignant, et la trace écrite
n'est nulle part une rubrique. Cette table rend la fiche jouable par un remplaçant : une ligne par séance.

| Séance | Rôle de l'enseignant | Trace écrite attendue |
|---|---|---|
| S1 | Faire passer le passeport réseau sans note et orienter vers la capsule 5e ; faire concevoir SON plan d'adressage avant la référence ; organiser la revue croisée des plans. | Le plan d'adressage conçu, annoté en revue croisée, puis corrigé. |
| S2 | Avoir préparé les comptes Cisco AVANT la séance ; circuler pendant la recette A→G (ou le départ .pkt) ; valider l'adressage pour chaque élève ou groupe sur LA preuve n°1 (ping vers le capteur). | La table d'adressage des 4 terminaux (IP, masque, passerelle) et le résultat du ping de preuve. |
| S3 | Lancer la clinique et imposer la boucle du dépanneur (« J'observe / Je pense / Le test montre ») ; distribuer les trois fichiers PANNE ; ramasser les fiches d'intervention. | La fiche d'intervention en 6 lignes — la production maîtresse du lot. |
| S4 | Cadrer le défi SANS tutoriel : n'aider que sur la rigueur du raisonnement, jamais sur la procédure ; traiter la panne « doublon d'adresse » à l'oral (Packet Tracer la refuse) ; animer le bilan et lancer le QCM. | La justification écrite du test choisi au défi. |

## Outils, versions, sécurité

Packet Tracer 8.2 (compte Cisco de classe à préparer AVANT la séance : la fenêtre de connexion est
obligatoire). Mini-simulateur « clinique du réseau » intégré à la page (hors ligne, aucune donnée envoyée).
Versions : 🅰 **matériel réel sur réseau ISOLÉ** — soit l'observation d'une étiquette IP d'un objet du collège
(**observation seulement, on ne touche jamais au réseau pédagogique**), soit, si l'établissement dispose d'un
switch dédié non relié au réseau pédagogique, un TP à 2 PC + switch (192.168.50.10 / .20, puis panne provoquée
192.168.51.20) ; 🅱 Packet Tracer (cœur de l'atelier) ; 🅲 sans
matériel — plan papier + schémas + clinique intégrée. Aucune manipulation électrique : tout est logiciel.

**Billet de sortie** (28/11/2026, n°330), en fin de séance 4, environ 5 minutes, seul et sans aide : le réseau de la
salle de sciences, où un capteur a reçu la mauvaise rue (192.168.3.50). Question 1 : la cause lue dans les adresses,
et une adresse libre dans la rue 192.168.30. Question 2 : deux essais dans la simulation, dont un qui vérifie que rien
d'autre n'est cassé. La séance 4 passe de 45 à 50 minutes d'activités.

Les QCM d'adressage et de Zigbee ont chacun six questions sur document (n°345) : « Le plan d'adressage de la serre »,
lu dans la séquence, et « Quatre liaisons sans fil », dont les ordres de grandeur sont ceux des corrections du QCM
Zigbee (`documents_qcm.py` refuse si une correction change).

Les trois QCM de complément (réseau local, adressage, Zigbee) dépassent la séquence : routeur, adresse publique ou privée,
couches, VLAN, Zigbee, NFC. Une phrase le dit en tête de chacun (22/12/2026). Le QCM de la séquence est « SOS serre ».

## Différenciation, inclusion, accessibilité

Règle « concevoir guidé, comme une recette » : l'élève conçoit SON plan avant de voir la référence, chaque
étape essentielle est illustrée par une figure fidèle au logiciel avec explication exhaustive. Travail seul ou à plusieurs, organisation libre ; aides ×2 par activité ; corrections exhaustives ; exercices à choix
exclusivement (DYS), en boutons radio depuis la révision du 14/11/2026 (chaque question fausse est marquée « à revoir ») ; navigation clavier + skip-link ; reduced-motion respecté (clinique comprise) ;
impression A4 ; minuteur QCM désactivable ; vocabulaire FR/EN ; langue calibrée 13 ans.

## Évaluation

Formatif : passeport d'entrée sans note (S1), vérificateurs par activité, production de concepteur exigée
(act. 1), verrou expérientiel de la clinique (act. 4), diagnostic rédigé, fiche d'intervention en 6 lignes
(S3), justification du test choisi au défi (S4), QCM 30 q avec bilan par compétence (report LSU direct sur
les 3 codes). Auto-positionnement par code.
Évaluation pratique proposée (10 min, S4) : « Serre de Rivière-Salée — intervention n°47 » — un des trois
fichiers PANNE remis à l'élève, diagnostic + réparation + fiche d'intervention avec preuve du re-test ;
grille à 3 niveaux (fragile / satisfaisante / très bonne) dans la synthèse professeur. Les trois pannes et leur remède sont écrits dans la synthèse professeur, le README et cette fiche, tous publics : pour une évaluation notée, changer la panne avant de distribuer le fichier.
Sommative écrite : à construire par l'enseignant sur un objet transféré (ex. ajouter une caméra au réseau
du CDI) — **aucun corrigé sommatif dans le dépôt public**.

## Traces et preuves (honnêteté du lot)

Depuis le 11/12/2026 (clé de voûte n°389), les figures du logiciel sont de **vraies captures** de Packet Tracer
8.2, faites sur le poste de Pascal : le montage posé sur le plan des lieux (salle de techno, local technique, serre ;
arrière-plan généré avec Canva, embarqué dans `4e_serre_TECHNO-C4.pkt`), la palette (Switches, 2960), le câble
droit, le Display Name, la fenêtre IP Configuration avec passerelle, les pings (`<1ms` à `17ms`, moy. 4 ms,
TTL=128), la panne « mauvaise rue » (`Request timed out` ×4, 100 % de perte), la panne « liaison coupée » (triangles
rouges), les boutons Simulation et Add Simple PDU, l'enveloppe sur Switch0, la liste d'événements et le verdict
Successful. Les pannes ont été reproduites dans le fichier maître le temps de la capture, puis défaites. Les onze
reconstitutions SVG sont archivées ; les trois dessins de méthode (recette, plan d'adressage, démarche) restent.
Cinq fichiers Packet Tracer accompagnent le lot, tous construits ET vérifiés au ping sur le poste
enseignant : `4e_serre_DEPART.pkt` (câblé, adresses vides), `4e_serre_TECHNO-C4.pkt` (maître, 5 équipements
adressés, pings validés), `4e_serre_PANNE_A.pkt` (mauvaise rue, 100% loss vérifié),
`4e_serre_PANNE_B.pkt` (Port Status Off, triangle rouge), `4e_serre_PANNE_C.pkt` (adressage (masque) : 255.255.255.240,
100% loss vérifié). La panne « doublon d'adresse » n'a pas pu être fabriquée : Packet Tracer refuse la saisie d'une IP déjà utilisée — elle reste traitée à l'oral. Le bonus ne la propose donc plus (22/12/2026).


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2, 3 et 4 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 3 passe de 25 à 22 minutes ; l'activité 2 passe de 30 à 25 minutes le 22/12/2026, pour laisser 5 minutes à l'échauffement « les quatre gestes » (3 + 5 + 25 + 22 = 55 ; durées estimées, le fichier `4e_serre_DEPART.pkt` aide les élèves qui ont besoin de davantage de temps) ; séance 3 : l'activité 4 passe de 35 à 32 minutes ; la séance 4 (50 minutes) garde la place des 3 minutes.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 4e_C4.7 | Act. 1 ; Act. 3 | Plan rédigé (≥25 car., rue 192.168.20) + revue croisée ; Choix justifié dans la recette ; Lecture d'adresse rue/maison | critères de l'atelier, sous le tableau | q7, q3, q5, q4, q9, q8, q1, q2 |
| 4e_C4.8 | Act. 2 ; Act. 3 ; Act. 4 ; Act. 5 | Fichier serre_4X_NOM_Prenom.pkt câblé vert ; Relevé e2_3 + choix raisonné ; Relevé e2_5 | critères de l'atelier, sous le tableau | q9, q1, q7, q2, q3, q4, q5, q6 |
| 4e_C4.9 | Act. 5 | Choix e5 + manipulation 🅱 ; Ajout du PDU au fichier fourni ; Scénario créé | critères de l'atelier, sous le tableau | q1, q2, q3, q4, q5, q6, q7, q8 |

Cette séquence est un atelier : ses activités ne portent pas de numéro dans la page. Ses critères de réussite, dans l'ordre de la page (la maîtrise attendue pour les repères ci-dessus) :

- **🎫 Passeport réseau — je vérifie mes bagages de 5e (5 min, sans note)** — au moins 4 réponses justes sur 5.
- **② COMPARER — le plan de référence de M. Firmin** — 9 bonnes réponses + TON plan rédigé et relu avec les critères donnés, et par un camarade si possible.
- **🔎 Tes relevés de chantier (à lire sur TON écran)** — 5 bons relevés + le fichier .pkt nommé et sauvegardé.
- **🧪 Preuves n°2 et 3 — la validation du reste du quartier** — 5 bonnes réponses + TON ping vers le capteur (192.168.20.50) réussi dans TON fichier, puis les deux pings de validation.
- **🏥 La clinique du réseau — tes deux consultations (obligatoires)** — 5 bonnes réponses + les DEUX consultations de la clinique réellement jouées + ton diagnostic rédigé.
- **🎬 Compléter la simulation fournie — le contrat de 4e_C4.9** — 6 bonnes réponses — et, en version 🅱, ton enveloppe ajoutée au fichier fourni avec verdict Successful.

<!-- report-lsu : fin -->
