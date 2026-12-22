# Fiche pédagogique / inspection — Station d'alerte cyclonique connectée

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 3e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 3e_C4.3 · 3e_C4.4 · 3e_C4.5 · 3e_C4.6 |
| Thème | Thème 2 — Structure, fonctionnement, comportement : des objets et des systèmes techniques à comprendre |
| Compétence parente | C4 — Décrire et caractériser l'organisation interne d'un OST et ses échanges avec son environnement (énergies, données) |
| Référentiel | BO n°9 du 29/02/2024 · cahier Nathan 3e (éd. 2024) |
| Domaines du socle | D1.3, D1.4, D2, D4, D5 |
| CRCN | 1.2 Gérer des données · 1.3 Traiter des données · 3.4 Programmer (initiation, pseudo-code) · 5.2 Évoluer dans un environnement numérique |
| Durée | 5 séances de 55 min |
| Discipline pilote | Technologie |

## Sous-compétences travaillées

| Code | Intitulé (Nathan 3e / BO 2024) | Activités |
|---|---|---|
| 3e_C4.3 | Décrire un OST en caractérisant sa chaîne d'information. | 1, 2, R |
| 3e_C4.4 | Associer des grandeurs analogiques issues d'un OST à des données exploitables. | 3, R |
| 3e_C4.5 | Représenter sous forme de données les informations de diverses natures utilisées par un OST. | 4, R |
| 3e_C4.6 | Identifier, selon les cas, leur mise en forme, leur transmission ou leur stockage dans des fichiers (texte, image, nombre) afin de comprendre le fonctionnement de l’OST. | 5, 6, R |

## Prérequis

- Cycle 4 (5e/4e) : notion de capteur et d'actionneur, chaînes d'énergie et d'information abordées en 5e_C4.5 et 4e_C4.4 ;
- Mathématiques : proportionnalité, puissances (2ⁿ introduit progressivement) ;
- Usage élémentaire d'un tableur (5e_C1.x).

## Situation déclenchante et problématique

- **Situation** : vigilance météo en Martinique ; le collège de Sainte-Luce veut une station d'alerte autonome capable de prévenir le quartier même sans Internet.
- **Problématique** : *Comment la station transforme-t-elle des grandeurs physiques (vent, pluie, pression) en données numériques fiables, afin de déclencher l'alerte au bon moment ?*
- **Ancrage local** : risque cyclonique réel, mémoire des épisodes récents, autonomie énergétique et redondance des communications.

## Déroulé séance par séance

### Séance 1 — Qui fait quoi dans la station ? (C4.3)
1. Accroche (10 min) : situation déclenchante, recueil des hypothèses (traces conservées dans la page).
2. Activité 1 (25 min) : décoder la station — attribution des fonctions aux 8 constituants + justification énergie/information.
3. Activité 2 (20 min) : construction de la chaîne d'information, nature des signaux, seuil d'alerte.

### Séance 2 — Du signal à la donnée (C4.4)
1. Reprise de deux questions, dans la page (3 min), puis la chaîne complète au tableau.
2. Activité 3 (40 min) : simulateur de CAN intégré (version C), calculs de paliers/précision/conversion. Atelier parallèle possible en version A (Arduino + Grove, lecture analogRead) ou B (VittaScience).
3. Bilan intermédiaire (10 min) : formule de conversion verbalisée.

### Séance 3 — Représenter les informations en données (C4.5)
1. Reprise de deux questions, dans la page (3 min).
2. Activité 4 (40 min) : typage, descripteurs, enregistrement, codage binaire de la vigilance, dimensionnement 2ⁿ ≥ V.
3. Synthèse partielle (10 min) : lecture commune du SVG « types et codage ».

### Séance 4 — Fichiers et enquête dans les données (C4.6)
1. Reprise de deux questions, dans la page (3 min).
2. Activité 5 (15 min) : formats de fichiers, transmission = copie, redondance.
3. Activité 6 (32 min) : enquête dans les 48 h de données (page ou LibreOffice Calc).

### Séance 5 — Réinvestir et conclure (bilan) — ajoutée le 11/11/2026
1. Reprise de deux questions, dans la page (3 min).
2. Réinvestissement (30 min) : bouée houlographe — transfert intégral sans modèle.
3. Synthèse de la séquence (8 min), Bonus pour les rapides.
4. Bilan personnel (8 min). Le QCM d'entraînement se fait à la maison ou en AP (accompagnement personnalisé) : ses 5 minutes de lancement laissent la place au billet de sortie, et la séance tient en 55 minutes.
5. Billet de sortie (5 min, seul et sans aide, 28/11/2026, n°330) : le thermomètre connecté de la cantine — sa chaîne d'information et le N de son CAN 8 bits à 25 °C ; le type de ses trois données et le format du fichier de la journée.

## Rôle de l'enseignant et trace écrite, séance par séance

La revue du 10/12/2026 (grille « séance de techno cycle 4 ») a relevé le même manque sur les neuf lots
réseaux et chaînes : le déroulé dit ce que fait l'élève, pas ce que fait l'enseignant, et la trace écrite
n'est nulle part une rubrique. Cette table rend la fiche jouable par un remplaçant : une ligne par séance.

| Séance | Rôle de l'enseignant | Trace écrite attendue |
|---|---|---|
| S1 | Lancer l'accroche et conserver les hypothèses ; circuler pendant les act. 1-2 ; animer la mise en commun de la chaîne d'information. | La chaîne d'information de la station, avec la nature des signaux et le seuil d'alerte. |
| S2 | Rappel de la chaîne au tableau ; encadrer l'îlot version 🅰 (câblage validé AVANT mise sous tension) pendant que 🅱/🅲 tournent ; faire verbaliser la formule de conversion au bilan intermédiaire. | La formule de conversion du CAN et un exemple chiffré (paliers, précision). |
| S3 | Rappel express ; circuler sur le typage et le codage ; mener la lecture commune du SVG « types et codage ». | Le tableau des types de données et le codage binaire de la vigilance (2ⁿ ≥ V). |
| S4 | Cadrer l'act. 5 ; accompagner l'enquête dans les 48 h de données (ouvrir les fichiers, débloquer les filtres sans donner la réponse). | Les relevés de l'enquête et la conclusion : l'alerte aurait-elle dû partir, et quand. |
| S5 | Laisser faire le réinvestissement houlographe SANS modèle et observer (moment d'évaluation) ; animer la synthèse ; faire passer le billet de sortie seul et sans aide, puis le ramasser. | La chaîne d'information de la bouée houlographe (transfert) et le billet de sortie. |

## Organisation de la classe

- Travail en binômes sur postes ou tablettes ; activités individualisables à la maison (page autonome, hors connexion après chargement).
- Version A en îlot encadré (6-8 élèves en rotation) pendant que le reste travaille en versions B/C.
- Aucune donnée personnelle ne quitte l'appareil (sauvegarde localStorage uniquement).

## Matériel et logiciels

| Type | Retenu | Alternatives |
|---|---|---|
| Matériel (version A) | Arduino UNO / UNO R4 Minima + Grove Base Shield V2 (5 V) + capteur luminosité + LCD RGB Grove | — |
| Simulation (version B) | VittaScience (en ligne, gratuit) | mBlock 5 |
| Sans matériel (version C) | Simulateur HTML intégré + jeu de données CSV/ODS/XLSX | — |
| Tableur | LibreOffice Calc | tableau intégré à la page ; XLSX fourni |

**MATÉRIEL À CONFIRMER — prévoir une alternative par simulation** : compatibilité bibliothèque LCD ↔ UNO R4 Minima non testée.

**Sécurité** : très basse tension uniquement ; jamais de secteur manipulé par les élèves ; sélecteur 3,3 V/5 V du shield vérifié ; câblage validé par l'enseignant avant mise sous tension.

## Différenciation, inclusion, accessibilité

- Aides graduées à deux niveaux dans chaque activité ; corrections exhaustives repliables.
- Trois versions (A/B/C) : aucun élève pénalisé par l'absence de matériel.
- Accessibilité : navigation clavier, contrastes conformes, textes alternatifs sur tous les SVG, `prefers-reduced-motion` respecté, minuteur du QCM désactivable, impression A4.
- Élèves allophones : vocabulaire FR/EN dans la synthèse ; schémas très visuels.

## Évaluation

- **Formative** : vérificateurs intégrés à chaque activité (score + feedback), progression visible, bilan personnel guidé.
- **Entraînement** : QCM séparé de 32 questions (8 par code) avec bilan par compétence et note indicative /20. Six questions s'y lisent sur un document dessiné pour le téléphone (n°345, 28/11/2026) : « Un extrait des mesures de la station » (q17, q20, q25, lu dans le fichier de données du lot) et « Le baromètre et son CAN » (q11, q13, q14, lu dans la séquence).
- **Sommative éventuelle** : à construire par l'enseignant à partir de la matrice de couverture ; **aucune correction sommative publiée dans le dépôt public**.
- **Critères LSU** (par code) : maîtrise ≥ 75 % des items du code au QCM = « maîtrisé » ; 50-74 % = « en cours » ; < 50 % = « fragile » — à croiser avec l'observation en classe.

## Bilan et prolongements

- Vers P2 (3e_C6.x, C9.x) : programmer réellement le seuil d'alerte (mBlock/Arduino/Python).
- Vers P3 (3e_C4.7, C4.8) : connecter la station au réseau, circulation de l'information sur Internet (Filius).
- EDD : sobriété énergétique des transmissions, résilience des infrastructures en milieu insulaire.
- EPI possible : Physique-Chimie (pression atmosphérique), Géographie (risques naturels aux Antilles).


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2, 3, 4 et 5 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 4 : reprise 3, activité 5 en 15 minutes (22/12/2026), activité 6 en 32 : 50 minutes. Les séances 2 et 3 comptent
  3 + 40 minutes, et la séance 5, 3 + 30 : la reprise prend la place du rappel oral. Durées estimées, à ajuster en classe.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 3e_C4.3 | Act. 1 ; Act. 2 | Tableau des rôles + chaîne ordonnée ; Justification rédigée ; Sélections + schéma recopié | Act. 1 : au moins 7 attributions correctes sur 8 et une justification qui distingue information et énergie. Ton travail est sauvegardé automatiquement sur cet appareil. ; Act. 2 : les 3 fonctions dans l'ordre, les 3 natures de signaux exactes et le seuil correct (7/7). | q1, q2, q5, q6, q7, q8, q3, q4 |
| 3e_C4.4 | Act. 3 | Explication rédigée (paliers/continu) ; Lectures au simulateur ; Calculs vérifiés | Act. 3 : 5 réponses numériques justes sur 5 et une explication utilisant correctement « continu » et « paliers ». | q13, q9, q10, q11, q12, q15, q14, q16 |
| 3e_C4.5 | Act. 4 | 6 typages ; Choix justifié du descripteur ; Ligne d'enregistrement + lecture de table | Act. 4 : 6 typages justes, le bon descripteur, le code du rouge trouvé en comptant en binaire, et le nombre de bits pour 12 niveaux justifié par une puissance de 2. Au moins 8 réponses justes sur 9 suffisent à valider. | q17, q18, q24, q19, q20, q21, q22, q23 |
| 3e_C4.6 | Act. 5 ; Act. 6 | 5 associations de formats ; Vrai/faux ; Justification redondance | Act. 5 : 5 formats justes + les 2 vrai/faux corrects. ; Act. 6 : 4 réponses chiffrées exactes et une conclusion qui mentionne la variation en sens inverse ET l'intérêt du croisement des mesures. Au moins 3 réponses justes sur 4 suffisent à valider. | q25, q26, q30, q31, q32, q27, q28, q29 |

<!-- report-lsu : fin -->
