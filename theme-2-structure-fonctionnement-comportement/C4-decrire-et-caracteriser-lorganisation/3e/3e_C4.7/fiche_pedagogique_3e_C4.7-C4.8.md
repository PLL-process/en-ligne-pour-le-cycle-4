# Fiche pédagogique / inspection — Internet jusqu'à Sainte-Luce

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 3e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 3e_C4.7 · 3e_C4.8 |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Compétence parente | C4 — Décrire et caractériser l'organisation interne d'un OST et ses échanges avec son environnement (énergies, données) |
| Référentiel | BO n°9 du 29/02/2024 · cahier Nathan 3e (éd. 2024) |
| Domaines du socle | D1.3, D2, D4, D5 |
| CRCN | 5.2 Évoluer dans un environnement numérique (1.3 et 2.2 retirés le 26/10/2026, règle n°314 : aucune activité ne les travaille) |
| Durée | 3 séances de 55 min |
| Discipline pilote | Technologie |

## Sous-compétences

| Code | Intitulé | Activités |
|---|---|---|
| 3e_C4.7 | Identifier et représenter la circulation d'une information dans le réseau Internet. | 1, 2, 3, R |
| 3e_C4.8 | Justifier la nécessité d’un protocole de routage pour faire communiquer plusieurs réseaux (activité débranchée, table de routage donnée). | 4, 5, R |

## Prérequis

- Lot précédent « Station d'alerte cyclonique » (3e_C4.3→C4.6) : chaîne d'information, données, fichiers ;
- 5e_C4.7/C4.8 et 4e_C4.7 : réseau local, identification des terminaux (rebrassage rapide possible via le QCM 4e existant) ;
- divisions et puissances de 10.

## Situation déclenchante et problématique

- **Situation** : la sirène de la station ne couvre que le quartier — l'alerte doit atteindre en quelques secondes des téléphones partout en Martinique et jusqu'à Paris.
- **Problématique** : *Comment l'information circule-t-elle de réseau en réseau à travers Internet, et pourquoi arrive-t-elle à destination même quand une route est coupée ?*

## Déroulé

### Séance 1 — Par où passe le message ? (C4.7)
Accroche + hypothèses + billet d'entrée (10 min) · Activité 1 : le réseau local du collège (13 min) · Activité 1 bis : l'adresse IP, partie réseau et partie machine, passerelle, ping prédit puis vérifié dans Packet Tracer ou Filius (12 min, 19/12/2026) · Activité 2 : le grand voyage Sainte-Luce → Paris, schéma fléché au cahier (20 min).

### Séance 2 — Paquets et routage (C4.7 → C4.8)
Activité 3 : simulateur de découpage/réassemblage (30 min) · Activité 4 : jeu du routeur — en ligne ou débranché par équipes avec enveloppes (22 min) ; reprise en tête de séance (3 min).

### Séance 3 — Résilience + réinvestissement (C4.8)
Activité 5 : simulateur de panne, coupures successives jusqu'à l'isolement (25 min) · Réinvestissement « Un mail pour Tokyo » (17 min, achevable à la maison) · bilan personnel + annonce du QCM (5 min) · **billet de sortie** (5 min, seul et sans aide, 28/11/2026, n°330) : la photo envoyée à une école de Montréal — son voyage en paquets ; la table d'un routeur et la panne contournée. Avec la reprise (3 min), le réinvestissement est à 17 minutes : la séance tient en 55 (estimation, 22/12/2026).

## Rôle de l'enseignant et trace écrite, séance par séance

La revue du 10/12/2026 (grille « séance de techno cycle 4 ») a relevé le même manque sur les neuf lots
réseaux et chaînes : le déroulé dit ce que fait l'élève, pas ce que fait l'enseignant, et la trace écrite
n'est nulle part une rubrique. Cette table rend la fiche jouable par un remplaçant : une ligne par séance.

| Séance | Rôle de l'enseignant | Trace écrite attendue |
|---|---|---|
| S1 | Lancer l'accroche et conserver les hypothèses ; circuler sur le réseau local du collège ; guider le schéma fléché sans le tracer. | Le schéma fléché du voyage Sainte-Luce → Paris au cahier. |
| S2 | Faire la démonstration du simulateur de découpage ; arbitrer le jeu du routeur (distribuer tables et enveloppes, trancher les litiges) — c'est le meilleur poste d'observation de la séquence. | La définition du paquet et la règle du routeur : transmettre selon sa table, jamais au hasard. |
| S3 | Lancer le simulateur de panne et exiger les coupures successives jusqu'à l'isolement (verrou) ; accompagner « Un mail pour Tokyo » ; faire passer le billet de sortie seul et sans aide. | La phrase de résilience (une route coupée n'isole pas tant qu'un chemin existe) et le billet de sortie. |

## Organisation, matériel, logiciels

- Travail seul ou à plusieurs sur postes/tablettes ; activité 4 possible **entièrement débranchée** (enveloppes, tables imprimées).
- Version A : **Filius** (solution de rechange) — construction d'un inter-réseau, mode simulation, ping, coupure de liaison.
- Version B : **Packet Tracer**, déjà employé en 5e et en 4e (comptes à préparer avant la séance). Le `.pkt` fourni ne contient
  aucune adresse : l'élève règle PC-Techno et Station-Alerte (activité 1 bis) ; les routeurs ne sont pas configurés.
- Version C : simulateurs HTML intégrés à la séquence (paquets, routage, panne), hors connexion après chargement.
- Aucune donnée personnelle ne quitte l'appareil (localStorage uniquement).

## Différenciation, inclusion, accessibilité

Aides graduées ×2 par activité ; corrections exhaustives repliables ; trois versions A/B/C ; navigation clavier + skip-link ; textes alternatifs sur tous les SVG ; `prefers-reduced-motion` ; impression A4 ; minuteur du QCM désactivable ; vocabulaire FR/EN.

## Évaluation

- **Formative** : vérificateurs intégrés (score + feedback + verrous d'expérience : le simulateur doit avoir été réellement utilisé) ; bilan personnel guidé.
- **Entraînement** : QCM séparé 30 questions (15 par code), bilan par compétence, note indicative /20. Six questions s'y lisent sur un document dessiné pour le téléphone (n°345, 28/11/2026) : « La table de routage de R2 » (q16, q17, q18, q26) et « Trois paquets, à l'arrivée » (q8, q10), lus dans la séquence.
- **Sommative éventuelle** : à construire par l'enseignant à partir de la matrice de couverture ; **aucun corrigé sommatif publié**.
- **LSU** : maîtrise ≥ 75 % · en cours 50-74 % · fragile < 50 %, à croiser avec l'observation (jeu débranché = excellent moment d'observation).

## Bilan et prolongements

Vers 3e_C4.1/C4.2 (infrastructures : énergie et matériaux des câbles) ; vers P2 (programmer l'envoi de l'alerte) ; EMC : gouvernance ouverte d'Internet ; EDD : dépendance insulaire aux câbles sous-marins et résilience territoriale.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 et 3 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 4 passe de 25 à 22 minutes ; en séance 3, le réinvestissement passe de 20 à 17 minutes.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 3e_C4.7 | Act. 1 ; Act. 1 bis ; Act. 2 ; Act. 3 ; Act. 5 | Vrai/faux justifié ; 6 attributions ; Sélection justifiée | Act. 1 : 6 réponses justes sur 6. ; Act. 1 bis : 6 réponses justes sur 6. ; Act. 2 : les 6 étapes bien ordonnées, la bonne réponse « câbles sous-marins », et un schéma légendé sur une feuille de brouillon. | q1, q2, q3, q4, q6, q7, q5, q8 |
| 3e_C4.8 | Act. 4 ; Act. 5 | 4 aiguillages ; Aiguillage justifié ; Rédaction | Act. 4 : 4 aiguillages justes et une justification qui mentionne les règles communes ET la mise à jour des routes. ; Act. 5 : un détour et une absence de chemin réellement observés, 2 bonnes réponses, et une explication mentionnant maillage + mise à jour des tables. | q16, q17, q18, q19, q20, q24, q29, q21 |

<!-- report-lsu : fin -->
