# Fiche pédagogique / inspection — Le réseau de la salle techno (Packet Tracer)

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 5e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 5e_C4.7 · 5e_C4.8 (approfondissement dédié « réseaux » de l'îlot C4) |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Compétence parente | C4 — Décrire et caractériser l'organisation d'un OST |
| Référentiel | BO n°9 du 29/02/2024 · codes arbitrés par `_outils/data_competences.py` (règle n°21) |
| Domaines du socle | D2 « Les méthodes et outils pour apprendre » (coopération si travail à plusieurs, jeu de rôles, outils numériques) · D4 « Les systèmes naturels et les systèmes techniques » (conception-réalisation du schéma, démarche scientifique du doublon) — rattachement officiel du référentiel du dépôt. En complément, D1 « Les langages pour penser et communiquer » est réellement mobilisé (lire un schéma technique, écrire une adresse normalisée, rédiger ce qu'un test prouve) : utile pour le LSU, explicité dans la séquence |
| CRCN | 5.1 Résoudre des problèmes techniques (niv. 2, cartouche règle n°7 en act. 5) · 5.2 Évoluer dans un environnement numérique et 2.3 Collaborer, travaillées non évaluées (coopération si travail à plusieurs, jeu du facteur) |
| Logiciel embarqué | Cisco Packet Tracer **8.2** (version vérifiée en conditions réelles) — doctrine « obligatoire sur classique » |
| Durée | 3 séances de 55 min |

## Sous-compétences

| Code | Intitulé officiel | Activités | QCM |
|---|---|---|---|
| 5e_C4.7 | Identifier les composants qui constituent un réseau local (terminaux, commutateurs, liaisons filaires et sans fil (WiFi)) et sa topologie. | 2, 3 | 16 q |
| 5e_C4.8 | Justifier la nécessité d'identifier les terminaux pour communiquer sur un réseau local (activité débranchée et vérification par un outil de simulation). | 1, 4, 5 | 14 q |

## Prérequis

Séquence-îlot « Le lampadaire intelligent » (5e_C4.1→C4.8) recommandée en amont — ses activités 5-6 posent
la première rencontre avec le réseau du collège. Le présent atelier fonctionne aussi en autonomie :
**aucun vocabulaire réseau n'est supposé connu** (première découverte : chaque mot est introduit par le jeu
ou par le schéma, jamais par une définition parachutée).

## Garde-fou de progressivité (5e = première découverte)

Vocabulaire INTRODUIT : terminal, commutateur, liaison filaire / sans fil (WiFi), point d'accès, topologie
(étoile), adresse IP (lecture « rue + numéro de maison »), SSID, ping.
Vocabulaire EXCLU (réservé 4e/3e) : masque de sous-réseau (montré uniquement comme « case qui se remplit
toute seule »), passerelle, routeur, serveur, table de routage, protocole, débit. Progressivité du dépôt :
décrire (5e, ce lot) → paramétrer une IP fixe et dépanner (4e, « SOS jardin connecté ») → routage Internet
(3e, « Internet jusqu'à Sainte-Luce »).

## Situation déclenchante et problématique

- **Situation** : salle de technologie, Sainte-Luce. L'imprimante de la salle imprime le compte rendu d'un
  autre élève ; M. Firmin, gestionnaire du réseau du collège, missionne la classe : reconstruire le réseau de
  la salle dans Packet Tracer — tablette et smartphone compris — et prouver que chaque message arrive au bon
  appareil.
- **Problématique** : *Comment organiser et identifier les appareils de la salle pour que chaque message
  arrive, à coup sûr, au bon destinataire ?*

## Déroulé

S1 : jeu du facteur débranché — prénoms, doublon, enveloppe sans nom (act. 1) ; CONCEPTION guidée de son
propre schéma (recette en 4 étapes, règle n°22) puis lecture du schéma de référence comme correction, et
les 4 mots du réseau (act. 2). S2 : construction complète dans Packet Tracer 8.2 — guide inclusif A→H
(règle n°20) avec figures reconstituées d'après le vrai logiciel, coopération si travail à plusieurs, 4 relevés 🔎 faits
dans le logiciel, sauvegarde `reseau_5X_NOM_Prenom.pkt` (act. 3). S3 : adresses IP par l'analogie de la rue,
table .10→.50 (act. 4) ; preuves — ping filaire vs WiFi, enveloppe du mode Simulation, « panne interdite » du
doublon d'adresse, mini-simulateur intégré à verrou expérientiel (act. 5) ; bilan, auto-positionnement par
code, QCM 30 q.

**Durées** (estimations, 22/12/2026) : S1, billet 4 min, activité 1 20 min, activité 2 25 min, situation et hypothèse
6 min ; S2, reprise 3 min, échauffement 5 min, activité 3 45 min ; S3, reprise 3 min, activité 4 20 min, activité 5
25 min, billet de sortie 5 min ; le bilan personnel et le QCM se font à la maison.

**Billet de sortie** (28/11/2026, n°330), en fin de séance 3, environ 5 minutes, seul et sans aide : le réseau du CDI,
un réseau neuf. Question 1 (5e_C4.7) : terminaux et appareils qui relient, liaisons filaires et sans fil — on regarde
l'imprimante rangée parmi les terminaux, et le câble de la borne. Question 2 (5e_C4.8) : un doublon d'adresse — on
regarde une adresse libre, dans la même « rue » 192.168.20. La séance 3 passe de 45 à 50 minutes d'activités.

## Rôle de l'enseignant et trace écrite, séance par séance

La revue du 10/12/2026 (grille « séance de techno cycle 4 ») a relevé le même manque sur les neuf lots
réseaux et chaînes : le déroulé dit ce que fait l'élève, pas ce que fait l'enseignant, et la trace écrite
n'est nulle part une rubrique. Cette table rend la fiche jouable par un remplaçant : une ligne par séance.

| Séance | Rôle de l'enseignant | Trace écrite attendue |
|---|---|---|
| S1 | Animer le jeu du facteur (prénoms, doublon, enveloppe sans nom) ; faire concevoir SON schéma avant de montrer la référence ; introduire les 4 mots du réseau par le jeu, jamais par une définition parachutée. | Le schéma du réseau conçu puis corrigé, et les 4 mots du réseau avec leur rôle. |
| S2 | Avoir préparé les comptes Cisco AVANT la séance ; circuler pendant le guide A→H, travail à plusieurs si possible, organisation libre ; vérifier les 4 relevés 🔎 et la sauvegarde nommée. | Les 4 relevés faits dans le logiciel et le nom du fichier .pkt enregistré. |
| S3 | Dérouler l'analogie de la rue ; provoquer la « panne interdite » du doublon ; vérifier le verrou du mini-simulateur ; faire passer le billet de sortie seul et sans aide. | La table d'adresses .10 → .50, une phrase « ce que le ping prouve », et le billet de sortie. |

## Outils, versions, sécurité

Packet Tracer 8.2 (compte Cisco de classe à préparer AVANT la séance : la fenêtre de connexion est
obligatoire). Mini-simulateur d'enveloppe intégré à la page (hors ligne, aucune donnée envoyée).
Versions : 🅰 **matériel réel sur réseau ISOLÉ** — observation des prises et de la borne de la salle
(**observation seulement, on ne touche jamais au réseau pédagogique**), ou, si l'établissement dispose d'un
commutateur dédié non relié au réseau pédagogique, un TP à 2 PC (192.168.50.10 / .20, ping puis doublon
provoqué : l'ordinateur signale un conflit d'adresse ; autoriser d'abord le ping dans le pare-feu) ; 🅱 Packet Tracer (cœur de l'atelier) ; 🅲 sans matériel — jeu du
facteur + schémas + mini-simulateur. En 🅱 et 🅲, aucune manipulation
électrique ; en 🅰, le professeur branche les alimentations au secteur.

## Différenciation, inclusion, accessibilité

Pratique exhaustivement guidée « comme une recette » (règle n°22) : l'élève conçoit son schéma avant de
voir la référence, et pose les appareils selon SON plan dans Packet Tracer. Guide logiciel inclusif A→H
sans étape implicite, chaque geste illustré par une figure fidèle au logiciel
(règle n°20) ; travail seul ou à plusieurs, organisation libre ; aides ×2 par activité ; corrections exhaustives ; exercices en
questions à choix exclusivement (DYS), en boutons radio depuis la révision du 14/11/2026 (chaque question fausse est marquée « à revoir ») ; navigation clavier + skip-link ; reduced-motion respecté (y compris
par l'animation du mini-simulateur) ; impression A4 ; minuteur QCM désactivable ; vocabulaire FR/EN ;
langue calibrée 12 ans.

## Évaluation

Billet d'entrée (4 min, 3 questions, **sans note**) : diagnostic des acquis de 6e avec capsule de
rattrapage « Les mots de départ » ; il oriente, il ne sanctionne pas.
Un **mode essentiel** (bouton en tête de page, persistant) masque référentiel, corrections et compléments
pour les élèves que la densité met en difficulté.

Formatif : vérificateurs par activité (encoches ✔/✘, messages gradués), 4 relevés logiciels, verrou
expérientiel du mini-simulateur, QCM 30 q avec bilan par compétence (report LSU direct sur les 2 codes).
Auto-positionnement par code en fin de séquence. Sommative : à construire par l'enseignant sur un objet
transféré (ex. le réseau du CDI) — **aucun corrigé sommatif dans le dépôt public**.

## Traces et preuves (honnêteté du lot)

Depuis le 11/12/2026 (clé de voûte n°389), les figures des activités 2 à 5 sont de **vraies captures** de
Packet Tracer 8.2, faites sur le poste de Pascal : le réseau de la salle posé sur le plan de la salle de techno
(arrière-plan généré avec Canva, embarqué dans le `.pkt`), l'écran du logiciel, les deux menus de câblage, le SSID
de la borne, le module WPC300N du portable, la fenêtre IP Configuration de PC0, le terminal des deux pings
(`<1ms` filaire après une première réponse à 96 ms ; `133, 23, 23, 5 ms` en WiFi) et l'enveloppe du mode
Simulation sur Switch0. Les six reconstitutions SVG du 05/08/2026 sont archivées
(`_archive-anciennes-versions/…/5e_C4.7/Images/`). Le fichier maître `5e_reseau_local_TECHNO-C4.pkt`
(7 équipements adressés, ping validé, plan de la salle en fond) est proposé dans la page.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 et 3 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Les panneaux de séance s'appellent « seance2 », « seance3 » : le contrôle ne les reconnaît pas, la reprise est posée quand même. Les séances 2 et 3 gardent la place des 3 minutes. Le champ « à revoir » du bilan devient « ce qui reste flou, et quand je le reprends ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 5e_C4.7 | Act. 1 ; Act. 2 ; Act. 3 ; Act. 5 | Association rôle du jeu → mot du réseau ; Identification sur le schéma d'ensemble ; Règle rédigée + observation du trajet | Act. 1 : 4 bonnes réponses + une règle qui contient « unique ». ; Act. 2 : 11 bonnes réponses sur 11 + ton schéma dessiné sur une feuille de brouillon et décrit dans la page. ; Act. 3 : les 4 relevés 🔎 justes + les 2 questions de contrôle + ton fichier .pkt enregistré au bon nom. | q1, q2, q3, q4, q5, q6, q7, q8 |
| 5e_C4.8 | Act. 1 ; Act. 4 ; Act. 5 | Constat de jeu + règle rédigée ; Constat de jeu + schéma du facteur ; Lecture guidée de l'adresse | Act. 1 : 4 bonnes réponses + une règle qui contient « unique ». ; Act. 4 : 4 bonnes réponses + une justification qui relie doublon et livraison. ; Act. 5 : 5 bonnes réponses + les DEUX expériences du mini-simulateur réellement faites. | q17, q18, q19, q20, q21, q22, q23, q24 |

<!-- report-lsu : fin -->
