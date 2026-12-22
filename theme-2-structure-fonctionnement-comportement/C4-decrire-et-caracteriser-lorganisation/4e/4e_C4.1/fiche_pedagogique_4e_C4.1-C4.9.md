# Fiche pédagogique / inspection — Le jardin connecté (4e_C4.1 → C4.9)

> Cette fiche manquait. Son absence est ce qui a fait perdre au lot phare de la 4ᵉ son statut
> « complet et validable » au contrôle du 28/08/2026 (`_outils/controle_statut.py`, PR #263) —
> alors que le lot porte séquence, QCM, matrice, synthèses, images et rapport de tests. Elle est
> écrite **d'après la séquence elle-même**, pas d'après une intention : chaque durée, chaque
> production et chaque critère ci-dessous est recopié de la page.

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 4e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 4e_C4.1 · C4.2 · C4.3 · C4.4 · C4.5 · C4.6 · C4.7 · C4.8 · C4.9 — **les neuf codes de l'îlot C4** |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Compétence parente | C4 — Décrire et caractériser l'organisation d'un OST |
| Référentiel | BO n°9 du 29/02/2024 · codes arbitrés par `_outils/data_competences.py` (règle n°21) |
| Domaines du socle | D1.3, D2, D3, D4, D5 (déclarés en tête de séquence) |
| CRCN | 1.3 (traiter des données : table structurée, filtres) · 3.4 (programmer — amorce, par le comportement de la carte) · 5.1 (résoudre un problème technique : les trois pannes réseau) |
| Objet-fil | Le jardin pédagogique du collège, à Brooklyn (New York). Suite du lampadaire intelligent de 5ᵉ, préparation de la station d'alerte de 3ᵉ |
| Durée annoncée | 4 séances de 55 min (220 min) · **214 min écrites dans la page** : S1 49 (billet d'entrée 4 + act. 1), S2 55 (reprise 3 + act. 2 20 + act. 3 32), S3 55 (reprise 3 + act. 4 37 + act. 4 bis « adresse IP » 10 + billet de sortie 5), S4 55 (reprise 3 + act. 5 52). Le quart d'heure du cahier des charges est compris dans l'activité 5. Durées estimées, non mesurées en classe |
| Version | 🅰 réel / 🅱 simulation intégrée / 🅲 documents imprimés — déclarées en tête |

## Sous-compétences

| Code | Intitulé officiel (abrégé) | Activité | Durée | Production |
|---|---|---|---|---|
| 4e_C4.1 | Fonctions des constituants d'une chaîne d'énergie | Act. 1a | 45 min | 6 fonctions posées dans le schéma |
| 4e_C4.2 | Transformations et flux d'énergie | Act. 1b | (idem) | 8 formes d'énergie posées + 2 réponses |
| 4e_C4.4 | Constituants de la chaîne d'information | Act. 2 | 20 min | 4 associations |
| 4e_C4.5 | Transformation d'une donnée téléversée | Act. 3 | 32 min | exploration 3 bacs |
| 4e_C4.6 | Structure de la table qui range la donnée | Act. 3 | (idem) | 6 réponses |
| 4e_C4.7 | Adresse IP fixe sur un réseau local ; partie réseau / partie appareil (masque), passerelle | Act. 4 · Act. 4 bis | 37 min + 10 min | 3 pannes résolues · 6 réponses |
| 4e_C4.8 | Résoudre un problème de communication | Act. 4 | (idem) | 4 réponses |
| 4e_C4.9 | Compléter une simulation fournie | Act. 4 | (idem) | simulateur intégré |
| 4e_C4.3 | Forme d'une pièce → procédé de réalisation | Act. 5 | 52 min, dont 15 pour le rappel du cahier des charges | 4 diagnostics + 2 justifications |

Couverture détaillée notion par notion : `matrice_couverture_4e_C4.1-C4.9.csv` (28 lignes).

## Prérequis

Séquence 5ᵉ « Le lampadaire intelligent » (5e_C4.1–C4.8) : tracer une chaîne d'énergie, dire qui
décide, ranger les informations d'un parc, mettre en réseau. La séquence le rappelle elle-même en
ouverture (« Ce que tu as déjà fait ») et **prévoit l'élève qui n'était pas là** : « l'essentiel
tient en une image : l'information en haut, l'énergie en bas, et la flèche d'ordre qui descend ».

Billet d'entrée intégré : 3 questions, 4 min, **sans note et sans regard** — il aiguille, il ne
juge pas. Capsule de rattrapage de 3 minutes en dessous.

## Garde-fou de progressivité (4e = faire cohabiter deux chaînes, et faire voyager une donnée)

Ce qui change depuis la 5ᵉ, dit par la page : « l'objet arrose au lieu d'éclairer, et surtout il
**mesure** ». Une chaîne d'énergie est acquise ; la nouveauté est de la faire cohabiter avec une
chaîne d'information partant d'un capteur, et de donner une adresse à chaque machine.

Vocabulaire INTRODUIT : mesure brute vs donnée utile, horodatage, table structurée (1 ligne =
1 mesure), filtre, adresse IP fixe vs DHCP, conflit d'adresse, passerelle, portée, indices de
surface (stries, ligne de joint, bords brunis).
Vocabulaire EXCLU (réservé 3ᵉ) : routeur, table de routage, TTL, CAN, dimensionnement en Wh.

## Situation déclenchante et problématique

- **Situation** : le jardin pédagogique du collège vient d'être « connecté » — trois bacs, des
  capteurs d'humidité, une pompe alimentée par un panneau solaire, une électrovanne par bac, une carte
  reliée au wifi, une application de courbes. Le club jardin est dépassé : « on appuie sur des
  boutons, mais on ne comprend pas comment tout ça tient ensemble ». Le principal confie à la
  classe la production du **dossier technique du jardin**.
- **Problématique** : *Comment décrire l'organisation complète d'un système connecté — de
  l'énergie qui l'alimente aux données qu'il produit — pour pouvoir l'expliquer, l'entretenir et
  l'améliorer ?*
- **Hypothèse d'entrée** (reprise au bilan) : quel chemin parcourt la mesure d'humidité du bac B
  entre le capteur planté dans la terre et la courbe sur la tablette ? Version étayée fournie —
  phrases à trous, *même exigence scientifique, obstacle de rédaction retiré*.

## Déroulé

**S1 — La chaîne d'énergie du jardin (C4.1 · C4.2) · act. 1, 45 min.**
Question directrice : d'où vient l'énergie qui arrose les bacs, et sous quelles formes voyage-t-elle ?
Production : 6 fonctions et 8 formes d'énergie posées dans le schéma, puis 2 réponses. Pièges nommés dans la page : croire que la
batterie *fabrique* l'électricité ; confondre distribuer et convertir ; oublier le flux d'**eau**,
qui n'est pas un flux d'énergie électrique.
Critère : **15 réponses justes sur 16, et la chaîne recopiée avec les formes d'énergie**.

**S2 — De la mesure à la table de données (C4.4 · C4.5 · C4.6) · reprise (3 min) + act. 2 (20 min) + act. 3 (32 min).**
Question directrice : que devient la mesure entre la terre du bac B et la courbe sur la tablette ?
Act. 2 : chaîne d'information du jardin réel — critère 4 / 4 et la chaîne au cahier.
Act. 3 : le voyage de la donnée, avec l'explorateur de table intégré (filtres bac_A/B/C). La mesure
brute (612) devient donnée utile (60 %) et **horodatée**. Pièges : confondre brut et utile ; oublier
l'horodatage ; croire qu'une ligne = un bac.
Critère : 3 bacs explorés (3/3) et 6 / 6.

**S3 — Le réseau du jardin et ses adresses (C4.7 · C4.8 · C4.9) · reprise, 3 min, act. 4, 37 min, act. 4 bis « Même rue ou pas ? » (adresse IP, masque, passerelle, ping prédit puis vérifié dans Packet Tracer), 10 min, puis le billet de sortie, 5 min.**
Question directrice : pourquoi la carte a-t-elle une adresse FIXE, et que faire quand ça ne
communique plus ? Simulateur de dépannage intégré, **trois pannes** : conflit, passerelle, portée.
Pour chacune, l'élève désigne la cause, puis choisit la remise en service. Il ajoute ensuite la carte
du bac B au réseau (adresse IP fixe, masque, passerelle) et la valide par un ping.
À faire dire : la passerelle est la porte de **sortie** du réseau ; entre deux appareils du même
réseau, elle ne sert pas (panne 3 : le serveur du collège reçoit toujours, c'est le message envoyé
par internet qui ne sort plus).
Pièges : donner la même IP à deux appareils ; choisir une IP fixe dans la plage DHCP ; accuser le
wifi quand c'est la passerelle ; croire qu'il faut la passerelle pour parler à son voisin de réseau.
Critère : 3 pannes réparées au simulateur, la carte du bac B sur le réseau (ping 4 / 4) **ET** 4 / 4.

**Billet de sortie (fin de S3, 5 min, seul·e, sans aide)** — la preuve individuelle (règle d'or n°330).
Un objet que la séquence n'a pas étudié : la ruche connectée du toit du collège (un capteur de
température, un ventilateur, un panneau et une batterie, le wifi). Deux réponses écrites :
1. l'énergie, du soleil à l'air brassé, formes dans l'ordre, et où elle attend la nuit (retour sur S1) ;
2. la phrase de preuve — qui a mesuré, quelle valeur, quel seuil, qui a décidé — et le cas limite,
   35 °C pour un seuil à 35 °C (retour sur S2).
Il ne compte pas dans les cinq activités et la page ne le juge pas : la correction donne les critères
et dessine les deux chaînes de la ruche. Sur la fiche papier de la séance 3, il tient en bas de la
troisième page, avec ses lignes d'écriture : il se ramasse.
À regarder : la batterie est-elle nommée pour la nuit ? la phrase donne-t-elle la valeur ET le seuil ?
dit-elle que c'est la carte qui décide, et non le capteur ?

**S4 — La forme d'une pièce raconte sa fabrication (C4.3) · reprise, 3 min, act. 5, 52 min, dont le rappel du cahier des charges (C2.2), environ un quart d'heure.**
Question directrice : en regardant une pièce du jardin, peut-on deviner comment elle a été
fabriquée ? Quatre pièces, indices de surface → procédé, croisés avec la **quantité**. En 🅰, les
vraies pièces circulent en classe. Pièges : croire que tout plastique est injecté ; oublier le
critère de quantité ; confondre stries d'impression et rayures d'usure.
Critère : 6 / 6 et le tableau indices → procédés recopié.

**Bilan.** L'hypothèse d'entrée est ressortie et confrontée au trajet réel (capteur → carte →
wifi → table du serveur → application). Auto-positionnement par famille de codes.

## Rôle de l'enseignant et trace écrite, séance par séance

La revue du 10/12/2026 (grille « séance de techno cycle 4 ») a relevé le même manque sur les neuf lots
réseaux et chaînes : le déroulé dit ce que fait l'élève, pas ce que fait l'enseignant, et la trace écrite
n'est nulle part une rubrique. Cette table rend la fiche jouable par un remplaçant : une ligne par séance.

| Séance | Rôle de l'enseignant | Trace écrite attendue |
|---|---|---|
| S1 | Lancer la situation du dossier technique et l'hypothèse d'entrée (version étayée à qui en a besoin) ; circuler sur l'act. 1 en pointant les pièges nommés (la batterie ne FABRIQUE pas l'électricité) ; animer la correction. | La chaîne d'énergie recopiée au cahier avec les formes d'énergie (le critère de la page : 15 sur 16). |
| S2 | Rappel de la chaîne au tableau ; circuler sur les act. 2-3, débloquer l'explorateur de table sans lire à la place ; faire dire la différence mesure brute / donnée utile et le rôle de l'horodatage. | La chaîne d'information au cahier et une ligne de table lue : brute (612) → utile (60 %) → horodatée. |
| S3 | Cadrer le simulateur de dépannage et refuser le diagnostic au hasard (le verrou le fait, le dire aussi) ; vérifier l'ajout de la carte du bac B (ping 4/4) ; faire passer le billet de sortie seul et sans aide, et le ramasser. | Le tableau des trois pannes (symptôme → cause → remise en service) et le billet de sortie. |
| S4 | Faire circuler les vraies pièces (🅰) ; mener le rappel du cahier des charges ; animer le bilan : ressortir l'hypothèse d'entrée et la confronter au trajet réel. | Le tableau indices → procédés recopié (le critère 6/6 de la page). |

## Outils, versions, sécurité

Aucun logiciel tiers, aucun compte : tout est intégré à la page (schémas interactifs, explorateur
de table, simulateur réseau). Fonctionne hors ligne, en `file://`.
**Sécurité 🅰** : le jardin réel et toute maquette sont en **très basse tension uniquement** —
déclaré en tête de séquence. Aucun geste sur le secteur. L'eau reste à distance des postes.

## Différenciation, inclusion, accessibilité

Trois versions déclarées (🅰 réel · 🅱 simulation · 🅲 imprimé). Hypothèse en version étayée à
phrases trouées, *à exigence égale*. Billet d'entrée sans note avec capsule de rattrapage. Aides
à deux niveaux par activité. Exercices en listes déroulantes (DYS). Mode essentiel qui masque
référentiel et corrections. Sauvegarde locale, impression A4, dix SVG originaux lisibles en
niveaux de gris (étiquettes textuelles systématiques).

## Évaluation

Formatif : vérificateurs par activité avec critères chiffrés (15/16 · 4/4 · 3 bacs + 6/6 · 3 pannes
+ 4/4 · 6/6), verrous expérientiels sur l'explorateur (`__exp.table`) et le simulateur
(`__exp.reseau`) — un mauvais diagnostic est explicitement refusé —, hypothèse reprise au bilan,
auto-positionnement par famille.
QCM d'entraînement : `qcm_4e_C4.1-C4.9_jardin_connecte.html`, **30 questions dont 7 portent
un document à lire** (`doc_pieces_energie_jardin` sous q1 et q5 depuis le 22/12/2026,
`reseau_jardin_packet_tracer` (capture de Packet Tracer depuis le 11/12/2026, n°389 ; avant : `reseau_jardin_ip`), et depuis le 28/11/2026 `doc_table_mesures_jardin`, n°345 : un extrait de la table et la règle
du seuil, sans la raison des arrosages, sous les q9, q11, q12 et q13, lu dans le lot par `documents_qcm.py`).
> **Ce que le bilan du QCM permet de conclure.** Ses 30 questions se répartissent en quatre
> familles — Énergie (7 q., C4.1·C4.2), Information et données (10 q., C4.4·C4.5·C4.6), Réseau
> (10 q., C4.7·C4.8·C4.9) et **Forme et procédé (3 q., C4.3)**. Les trois premières familles
> portent assez de questions pour situer un élève ; la quatrième, non. **4e_C4.3 se lit dans la
> production de l'activité 5** — les quatre diagnostics et leurs deux justifications — pas dans
> le score du QCM. Mesure : `_outils/controle_echantillonnage.py`.

**Sommative** : à construire par l'enseignant sur un objet transféré. **Aucun corrigé sommatif
n'est publié dans le dépôt.**

## Traces et preuves (honnêteté du lot)

Dix SVG originaux CC0 (`SOURCES_MEDIAS.md`), aucune image tierce, aucun hotlinking ; adresses en
plage locale 192.168.x.x, valeurs électriques cohérentes en 12 V TBT.
Rapport de tests : **21 / 21 réussis**, réellement exécutés le 24/07/2026 sous Chromium/Playwright
en viewport 390×844, hors ligne, aucune erreur JavaScript sur les deux pages.

**Ce que le lot ne porte pas, et qu'il faut savoir avant d'entrer en classe :**

1. **La version 🅰 est déclarée, pas outillée.** La page propose « le vrai jardin du collège, ou
   une maquette capteur + pompe ». Le lot ne fournit ni liste de matériel, ni protocole de
   montage, ni fiche de sécurité imprimable. Sans préparation d'atelier, la classe bascule de
   fait en 🅱 — et les élèves qui ont besoin de la main pour comprendre restent en représentation.
   *(Défaut D02 des trois audits externes, vérifié.)*
2. ~~Deux boutons de QCM dans la page~~ — **c'était faux, corrigé le 29/08/2026.** Je comptais
   les liens `href` vers un fichier `qcm_`, pas les boutons. La page porte **un seul bouton**, et
   un renvoi « pour aller plus loin » vers `qcm_xxl_40_reseaux_ip_nfc_rfid_zigbee.html`, placé
   dans le bilan — ce que la règle d'or n°4 autorise expressément. Mesure refaite sur les
   17 séquences du Thème 2 : **17 boutons pour 17 séquences, un chacune.** La règle est tenue
   partout.
3. **Aucun rôle de groupe nommé.** L'outil existe (`poser_roles.py`). Le lexique, lui, est fait
   (`lexique_4e_C4.1.html`).
4. **Neuf codes en une séquence.** La couverture est réelle et la matrice le montre notion par
   notion ; la *maîtrise individuelle* de neuf repères en quatre séances ne se déduit pas de la
   couverture. Le lot gagne à être joué comme **vue système**, l'approfondissement réseau étant
   porté par « SOS serre » (`4e_C4.7-C4.9`) et l'approfondissement chaîne par le Book Train.
5. **6 minutes de marge sur les 220 annoncées**, toutes en séance 1 : les séances 2, 3 et 4 remplissent leurs 55 minutes.
   Si le temps manque en séance 3, l'activité 4 bis se finit à la maison.
6. **Le fichier Packet Tracer a une plage DHCP plus large que le plan** (de .23 à .72 d'après `SOURCES_MEDIAS.md`, .20 à .49 sur
   le plan) : la carte fixe (.50) y est dedans. La page le dit à l'élève ; le fichier est à corriger dans Packet Tracer
   (début .20, 30 adresses).


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2, 3 et 4 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 3 passe de 35 à 32 minutes ; séance 3 : l'activité 4 passe de 40 à 37 minutes (22/12/2026) ; séance 4 : l'activité 5 passe de 55 à 52 minutes. Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 4e_C4.1 | Act. 1a ; Act. 1b | 6 fonctions posées ; Identification | Act. 1a : 15 réponses justes sur 16, et la chaîne recopiée sur une feuille de brouillon avec les formes d'énergie. ; Act. 1b : 15 réponses justes sur 16, et la chaîne recopiée sur une feuille de brouillon avec les formes d'énergie. | q1, q2, q7 |
| 4e_C4.2 | Act. 1 ; Act. 1b | Trajet complet ; Distinction ; Lecture flux | Act. 1 : 15 réponses justes sur 16, et la chaîne recopiée sur une feuille de brouillon avec les formes d'énergie. ; Act. 1b : 15 réponses justes sur 16, et la chaîne recopiée sur une feuille de brouillon avec les formes d'énergie. | q3, q4, q5, q6 |
| 4e_C4.3 | Act. 5 | Diagnostic pièce ; Justification | Act. 5 : les vingt-deux cases du tableau justes, la bonne origine pour IPX4, et une exigence qui contient un nombre et son unité. ; Act. 5 : l'exercice du cahier des charges réussi, puis 6 / 6 et le tableau indices → procédés recopié sur une feuille de brouillon. | q28, q29, q30 |
| 4e_C4.4 | Act. 2 | 4 associations ; Distinction | Act. 2 : 4 / 4 et la chaîne sur une feuille de brouillon. | q8, q16 |
| 4e_C4.5 | Act. 3 ; Act. 3b | Explication calcul ; Justification ; Vocabulaire | Act. 3 : 3 bacs explorés (3/3) et 6 / 6 réponses. ; Act. 3b : 3 bacs explorés (3/3) et 6 / 6 réponses. | q9, q10, q15, q17 |
| 4e_C4.6 | Act. 3a ; Act. 3b | Règle énoncée ; Filtres exécutés ; Analyse ligne 356 | Act. 3a : 3 bacs explorés (3/3) et 6 / 6 réponses. ; Act. 3b : 3 bacs explorés (3/3) et 6 / 6 réponses. | q11, q12, q13, q14 |
| 4e_C4.7 | Act. 4 ; Act. 4 bis ; Act. 4b | Lecture du plan ; Justification ; Règle du technicien | Act. 4 : 3 pannes réparées au simulateur, la carte du bac B sur le réseau (ping 4 / 4) ET 4 / 4 réponses. ; Act. 4 bis : 6 réponses justes sur 6. ; Act. 4b : 3 pannes réparées au simulateur, la carte du bac B sur le réseau (ping 4 / 4) ET 4 / 4 réponses. | q18, q19, q20, q24, q27 |
| 4e_C4.8 | Act. 4a | Diagnostic simulé ; 3 pannes résolues | Act. 4a : 3 pannes réparées au simulateur, la carte du bac B sur le réseau (ping 4 / 4) ET 4 / 4 réponses. | q21, q22, q23, q25 |
| 4e_C4.9 | Act. 4 bis ; Act. 4a | Expérience vécue ; 6 réponses, dont 2 pings vérifiés dans Packet Tracer (version 🅰) | Act. 4 bis : 6 réponses justes sur 6. ; Act. 4a : 3 pannes réparées au simulateur, la carte du bac B sur le réseau (ping 4 / 4) ET 4 / 4 réponses. | q26 |

<!-- report-lsu : fin -->
