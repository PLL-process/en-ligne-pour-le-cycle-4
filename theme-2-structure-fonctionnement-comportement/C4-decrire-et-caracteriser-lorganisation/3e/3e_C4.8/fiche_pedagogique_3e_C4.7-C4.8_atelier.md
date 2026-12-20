# Fiche pédagogique / inspection — Le pont numérique Martinique → New York (Packet Tracer)

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 3e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 3e_C4.7 · 3e_C4.8 (atelier routage dédié, complément de la séquence-îlot 3e_C4.7) |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Compétence parente | C4 — Décrire et caractériser l'organisation d'un OST |
| Référentiel | BO n°9 du 29/02/2024 · codes arbitrés par `_outils/data_competences.py` (règle n°21) |
| Domaines du socle | D2 « Les méthodes et outils pour apprendre » (jeu de rôle coopératif du poste-frontière, binômes pilote/copilote, fichier .pkt nommé et rangé) · D4 « Les systèmes naturels et les systèmes techniques » (conception du schéma à deux réseaux, démarche expérimentale preuve/contre-épreuve) — rattachement officiel du référentiel du dépôt. En complément, D1 « Les langages pour penser et communiquer » est réellement mobilisé (lire une table de routage comme un document normalisé, écrire adresses et masques dans une notation stricte, rédiger ce qu'une preuve établit) : utile pour le LSU, explicité dans la séquence |
| CRCN | 5.1 Résoudre des problèmes techniques (niv. 3 — l'élève monte, prouve et contre-éprouve son propre pont ; cartouche règle n°7 en act. 4) · 5.2 et 2.3 Collaborer travaillées non évaluées — le pont se construit à deux, les routes sont miroir : une erreur d'un côté fait échouer les deux · 1.3 travaillée non évaluée |
| Logiciel embarqué | Cisco Packet Tracer **8.2** (vérifié en conditions réelles) — doctrine « obligatoire sur classique » |
| Durée | 3 séances de 55 min |

## Sous-compétences

| Code | Intitulé officiel | Activités | QCM |
|---|---|---|---|
| 3e_C4.7 | Identifier et représenter la circulation d'une information dans le réseau Internet. | 1, 4, 5 | 12 q |
| 3e_C4.8 | Justifier la nécessité d'un protocole de routage pour faire communiquer plusieurs réseaux (activité débranchée, table de routage donnée). | 2, 3, 5 | 18 q |

## Prérequis

Séquence 4e « SOS serre » (4e_C4.7-C4.9) : adresse IP fixe, masque, **passerelle** (le routeur lui donne
enfin un corps), ping, familles de pannes. La séquence-îlot 3e « Internet jusqu'à Sainte-Luce »
(dossier `3e_C4.7`) peut précéder ou suivre : elle traite les mêmes codes côté Internet mondial,
l'atelier les traite côté construction réelle du pont. Fonctionne aussi en autonomie : l'activité 3
reprend pas à pas tous les gestes de montage.

## Garde-fou de progressivité (3e = franchir la frontière)

Vocabulaire INTRODUIT : routeur (poste-frontière), interfaces G0/0-G0/1, table de routage, route
statique, prochain saut (next hop), rue-pont /30, câble croisé, TTL, tracert, protocole de routage.
Réinvesti de 4e : adresse fixe, masque, passerelle, ping, Port Status, mode Simulation.
Conformité au libellé : l'argumentation du protocole passe par une **activité débranchée** (act. 2)
avec **table de routage donnée** — la table réelle du montage, recopiée telle quelle.

## Situation déclenchante et problématique

- **Situation** : le club journal du collège de Sainte-Luce monte un partenariat avec une école
  partenaire de New York (bibliothèque NYPL) : les articles doivent voyager du réseau du collège
  jusqu'au réseau américain. Deux réseaux, un océan — la classe construit et prouve le pont numérique.
- **Problématique** : *Comment un message franchit-il la frontière entre deux réseaux — et pourquoi
  Internet a-t-il besoin d'un protocole de routage ?*

## Déroulé

S1 : CONCEPTION guidée de SON schéma à deux réseaux (recette 4 étapes : deux rues, un routeur par porte,
la rue-pont, les commutateurs restent), production écrite, puis schéma de référence en correction
(act. 1) ; jeu du poste-frontière avec la table DONNÉE — transmettre / distribuer / détruire — et
justification rédigée de la nécessité du protocole (act. 2). S2 : construction complète du pont dans
Packet Tracer — recette A→H : deux réseaux, deux routeurs 1941, câble croisé, 2×2 interfaces, routes
statiques miroir (act. 3). S3 : les preuves — ping (TTL=126), tracert (3 sauts), valeurs réellement
mesurées (act. 4) ; le film en mode Simulation (Event List 0.000→0.010 s) + contre-épreuve « route
effacée » sur le mini-simulateur à verrou (act. 5) ; trois explications écrites sans propositions sur un ping et un tracert imaginés, comme au brevet (n°346, 22/11/2026, ~10 min, faisable à la maison) ; bilan, auto-positionnement par code, QCM 30 q.

**Billet de sortie** (28/11/2026, n°330), en fin de séance 3, environ 5 minutes, seul et sans aide : deux salles du
collège, deux réseaux, un routeur. Question 1 : pourquoi le commutateur ne suffit pas, et la passerelle du poste. Question
2 : lire un tracert saut par saut, et situer la panne après le dernier saut qui répond. Les explications « comme au
brevet » (~10 min) se font à la maison, comme leur pastille le dit déjà : la séance tient en 55 minutes.

## Rôle de l'enseignant et trace écrite, séance par séance

La revue du 10/12/2026 (grille « séance de techno cycle 4 ») a relevé le même manque sur les neuf lots
réseaux et chaînes : le déroulé dit ce que fait l'élève, pas ce que fait l'enseignant, et la trace écrite
n'est nulle part une rubrique. Cette table rend la fiche jouable par un remplaçant : une ligne par séance.

| Séance | Rôle de l'enseignant | Trace écrite attendue |
|---|---|---|
| S1 | Faire concevoir SON schéma à deux réseaux avant de montrer la référence (ne rien projeter trop tôt) ; animer le jeu du poste-frontière avec la table DONNÉE ; exiger la justification rédigée de la nécessité du protocole. | Le schéma à deux réseaux conçu puis corrigé, et la justification rédigée du protocole. |
| S2 | Avoir préparé les comptes Cisco AVANT la séance ; circuler pendant la recette A→H, débloquer les interfaces (no shutdown) sans faire à la place ; vérifier les routes statiques miroir binôme par binôme. | Le fichier .pkt nommé et rangé, et les deux routes statiques recopiées au cahier. |
| S3 | Cadrer les preuves (ping, tracert) ; projeter le film du mode Simulation ; vérifier les DEUX passages du simulateur à verrou (avec et sans route) ; faire passer le billet de sortie seul et sans aide. | Les valeurs réellement mesurées (TTL=126, 3 sauts) et, pour chaque preuve, une ligne : ce qu'elle établit. |

## Outils, versions, sécurité

Packet Tracer 8.2 (compte Cisco de classe à préparer AVANT la séance : la fenêtre de connexion est
obligatoire). Mini-simulateur « le poste-frontière à l'épreuve » intégré à la page (hors ligne, aucune
donnée envoyée). Versions : 🅰 **matériel réel sur réseau ISOLÉ** — `tracert` vers un site lointain sur un poste
autorisé, **observation seulement, jamais de modification du réseau pédagogique** — ou, si l'établissement
dispose de deux commutateurs dédiés non reliés au réseau pédagogique, un TP à deux groupes d'adresses
(192.168.50.x / 192.168.60.x) qui fait constater que *sans routeur, les deux moitiés ne se voient pas* ;
🅱 Packet Tracer
(cœur de l'atelier) ; 🅲 sans matériel — schémas + jeu débranché + simulateur intégré (le fichier
`3e_routage_MQ_NY_TECHNO-C4.pkt` sert alors de corrigé à lire). Aucune manipulation électrique :
tout est logiciel.

## Différenciation, inclusion, accessibilité

Règle « concevoir guidé, comme une recette » : l'élève conçoit SON schéma avant de voir la référence,
chaque étape essentielle est illustrée par une figure fidèle au logiciel avec explication exhaustive.
Binômes à rôles tournants ; aides ×2 par activité ; corrections exhaustives ; exercices en listes
déroulantes exclusivement (DYS) ; navigation clavier + skip-link ; reduced-motion respecté (simulateur
compris) ; impression A4 ; minuteur QCM désactivable ; vocabulaire FR/EN ; langue calibrée 14 ans.

## Évaluation

Billet d'entrée (4 min, 3 questions, **sans note**) : diagnostic des acquis de 4e (masque, passerelle,
lecture d'un ping) avec capsule « Je révise la 4e en 3 minutes » ; il oriente, il ne sanctionne pas.
Un **mode essentiel** (bouton en tête de page, persistant) masque référentiel et corrections pour les
élèves que la densité met en difficulté.

Formatif : vérificateurs par activité, production de concepteur exigée (act. 1), justification rédigée
du protocole (act. 2), verrou expérientiel du poste-frontière — les DEUX passages, avec et sans route —
(act. 5), QCM 30 q avec bilan par compétence (report LSU direct sur les 2 codes). Auto-positionnement
par code. Sommative : à construire par l'enseignant sur un objet transféré (ex. relier le réseau du
collège à celui de la mairie de Sainte-Luce) — **aucun corrigé sommatif dans le dépôt public**.

## Traces et preuves (honnêteté du lot)

Depuis le 11/12/2026 (clé de voûte n°389), les figures sont de **vraies captures** de Packet Tracer 8.2, faites sur
le poste de Pascal : le montage posé sur le plan des lieux (salle de techno en Martinique, océan et câble sous-marin,
salle serveur à New York ; arrière-plan généré avec Canva, embarqué dans le `.pkt`), la fenêtre Config G0/0 de R-MQ
et son journal (`ip address 192.168.10.1 255.255.255.0`, puis `no shutdown` → `changed state to up`), la fenêtre
Static Routes et sa commande `ip route 192.168.30.0 255.255.255.0 10.0.0.2`, le terminal de PC-MQ (ping : 2
`Request timed out` puis `Reply… TTL=126` ; second ping 4/4, 0 % de perte, 0-6 ms ; tracert : 3 sauts
`192.168.10.1 → 10.0.0.2 → 192.168.30.10`, `Trace complete`), l'enveloppe sur R-MQ et l'Event List du retour
(0.005 → 0.010 s). Les cinq reconstitutions SVG du 07/08/2026 sont archivées. Le fichier maître
`3e_routage_MQ_NY_TECHNO-C4.pkt` (montage validé, plan des lieux en fond) est proposé dans la page.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- Cette page n'a qu'une séance : pas de reprise. Seul le bilan change : il demande ce qui reste flou, et quand on le reprend.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 et 3 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Les onglets de cette page s'appellent « seance2 », « seance3 » : le contrôle ne les voyait pas, la PR #1033 n'avait posé que le champ « flou ». Les reprises des séances 2 et 3 sont posées ici. Séance 3 : l'activité 5 (la simulation saut par saut) passe de 25 à 22 minutes ; « Explique comme au brevet » se fait à la maison. Vérifié aussi avec le contrôle qui reconnaît les onglets « seanceN » (PR transversale à venir) : 2 séances, 0 manque.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 3e_C4.7 | Act. 1 ; Act. 2 ; Act. 3 ; Act. 4 ; Act. 5 | Plan rédigé (≥25 car., routeur/pont/10.0.0) ; Choix e1c_1 ; Choix e1c_2 | critères de l'atelier, sous le tableau | q4, q7, q2, q12, q1, q11, q3, q10 |
| 3e_C4.8 | Act. 2 ; Act. 3 ; Act. 4 ; Act. 5 | Jeu joué e2_1 à e2_5 ; Choix e2_2 e2_3 e2_4 ; Choix e2_4 + verrou frontiere_sans | critères de l'atelier, sous le tableau | q4, q8, q1, q2, q12, q3, q5, q6 |

Cette séquence est un atelier : ses activités ne portent pas de numéro dans la page. Ses critères de réussite, dans l'ordre de la page (la maîtrise attendue pour les repères ci-dessus) :

- **② COMPARER — le schéma de référence** — 7 bonnes réponses + TON schéma rédigé et relu par le binôme voisin.
- **🎲 À toi de jouer le routeur R-MQ — quatre enveloppes arrivent** — 5 bonnes décisions + ta justification rédigée de la nécessité du protocole.
- **🔎 Tes relevés de chantier (à lire sur TON écran)** — 4 bons relevés + tes 5 liaisons vertes + les 2 routes ajoutées dans TON fichier.
- **🧾 Activité 4 — Les preuves du voyage : ping, TTL et tracert (~25 min)** — 5 bonnes interprétations — et, en version 🅱, tes trois commandes rejouées dans TON fichier.
- **🛃 Le poste-frontière à l'épreuve — tes deux expériences (obligatoires)** — 4 bonnes réponses + les DEUX expériences du poste-frontière réellement jouées.

<!-- report-lsu : fin -->
