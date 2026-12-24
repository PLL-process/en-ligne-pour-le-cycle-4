# Fiche pédagogique / inspection — Un Book Train pour la bibliothèque Schœlcher

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 4e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 4e_C4.1 · 4e_C4.2 · 4e_C4.4 (atelier d'analyse de système, complément de l'îlot C4) |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Compétence parente | C4 — Décrire et caractériser l'organisation d'un OST |
| Référentiel | BO n°9 du 29/02/2024 · codes arbitrés par `_outils/data_competences.py` (règle n°21) |
| Domaines du socle | D1.3 « Les langages mathématiques, scientifiques et informatiques » (lire un diagramme fonctionnel, respecter une norme de représentation, rédiger une justification technique) · D2 « Les méthodes et outils pour apprendre » (binôme, draw.io, fichiers nommés et rangés) · D4 « Les systèmes naturels et les systèmes techniques » (analyse d'un système automatisé réel) |
| CRCN | **3.4 Programmer** (niv. 2) — lire et construire un algorigramme normalisé · **3.3 Adapter les documents à leur finalité** (niv. 2) — choisir ET justifier un format d'export. Travaillées par les activités, pas par le QCM : le CRCN est le résultat d'une activité authentique, jamais une étiquette (règle d'or n°7) |
| Logiciels | **draw.io** (installé ou `app.diagrams.net` — aucun compte, aucun envoi de fichier) et **LibreOffice Impress** |
| Durée | 4 séances de 55 min — 194 min d'activités annoncées (+10 de marge de service) pour 220 disponibles (règle d'or n°23). Passée de 3 à 4 séances le 24/10/2026 : en trois séances, la vidéo et trois activités sans durée écrite (≈ 35 min) faisaient déborder la première séance d'environ 25 min |

## Sous-compétences

| Code | Intitulé officiel | Activités | QCM |
|---|---|---|---|
| 4e_C4 (compétence-mère) | Décrire et caractériser l'organisation interne d'un objet ou système technique et ses échanges avec son environnement (énergies, données). | 1.1 (mise en route) | — |
| 4e_C4.1 | Identifier les constituants d'une chaîne d'énergie et les associer à leurs fonctions. | 1.3, 2.2 | 10 q |
| 4e_C4.2 | Repérer les transformations d'énergie et les flux d'énergie au sein de l'OST. | 2.1 | 10 q |
| 4e_C4.4 | Identifier les constituants de la chaîne d'information d'un objet réel et les associer à leur fonction. | 1.2, 2.3 | 4 q |
| Algorigramme (CRCN 3.4) | Lire et construire un algorigramme normalisé : l'outil qui décrit le traitement ; il prépare 4e_C6. | 3.1, 3.2 | 6 q, partie « Lire un algorigramme » |

## Prérequis

Le geste de 5e « associer une solution technique à une fonction technique » (5e_C4.1). Un **billet d'entrée de
4 minutes, sans note**, vérifie trois acquis (fonction technique, rôle d'un capteur, transformation d'énergie)
et oriente vers une capsule de rattrapage de 3 minutes. Il oriente, il ne sanctionne jamais — et le
vérificateur le dit à l'élève en toutes lettres (règle d'or n°26).

## Situation déclenchante et problématique

- **Situation** : la bibliothèque Schœlcher de Fort-de-France — joyau de fer et de mosaïques présenté à Paris
  en 1889, puis remonté pièce par pièce en Martinique — doit acheminer des ouvrages précieux entre réserves et
  salles de lecture, dans un monument où l'on ne perce pas un mur sans autorisation. Des mécènes financent une
  modernisation. Avant de dessiner quoi que ce soit, la Collectivité charge la classe d'**étudier le meilleur
  système du monde** : le Book Train des Milstein Stacks, sous la pelouse de Bryant Park, à New York.
- **Problématique** : *Comment un système automatisé achemine-t-il un objet fragile, tout seul, jusqu'au bon
  endroit — et comment le décrire assez précisément pour qu'un autre ingénieur puisse le comprendre ?*

## Déroulé

**Départ — Le vrai Book Train (24/10/2026).** Après la situation, une vidéo du système (Tech Insider, 2016,
1 min 44 s, sans voix ; lien et QR code, repli hors ligne). Ses phrases, incrustées en anglais, sont traduites et
minutées juste en dessous. Puis deux questions d'observation en boutons radio : les wagonnets roulent-ils seuls ? la
nacelle reste-t-elle à plat dans la montée verticale ? Sans connexion, les deux réponses sont dans la situation.

**Séance 1 — Décoder le Book Train.** Billet d'entrée et vidéo, puis remise en ordre du trajet d'un livre (act. 1.1),
tri information / énergie (act. 1.2) et diagramme fonctionnel fonction ↔ solution (act. 1.3).

**Séance 2 — Les deux chaînes, dans draw.io.** D'abord un exemple résolu sur un autre objet (23/12/2026, environ 5 min) :
le film « Voyage dans la borne » suit l'information, puis l'énergie, dans une borne de vélos de Hangzhou, et les deux
chaînes se construisent sous l'image. À projeter, ou seul avec un casque ; le film s'arrête sur une question avant de
donner le nom des énergies. Puis les transformations d'énergie bloc par bloc (act. 2.1), la chaîne d'énergie complétée dans
draw.io (act. 2.2), et la chaîne d'information complétée de ses capteurs (act. 2.3).

**Séance 3 — Traduire en algorigramme.** Chaque forme normalisée et son métier (act. 3.1), puis construction
complète de l'algorigramme du trajet dans draw.io, avec ses deux tests et sa boucle d'attente (act. 3.2),
guide pas à pas inclus. Symboles de la norme ISO 5807 (règle d'or n°393) : la commande, « rouler », « repartir à vide » et la
remise du livre entrent ou sortent (parallélogrammes) ; les gestes du magasinier sont des rectangles.

**Séance 4 — Exporter et présenter.** Expérience du zoom (act. 4.1), tableau comparatif SVG / PNG et **justification
écrite** du choix (act. 4.2), puis export et construction d'un diaporama de 6 diapositives sous Impress
(act. 4.3). Bilan, confrontation à l'hypothèse de départ, auto-positionnement par code. Le QCM de 30 questions se fait à la maison.

**Billet de sortie** (28/11/2026, n°330), en fin de séance 4, environ 5 minutes, seul et sans aide : le monte-plats de
la cantine, un objet neuf. Question 1 (4e_C4.2) : sa chaîne d'énergie — on regarde le moteur qui convertit, et le
treuil qui change la rotation en translation. Question 2 (CRCN 3.4) : son algorigramme — on regarde les symboles, et
chaque NON qui revient avant son test. L'activité 4.3 passe de 35 à 30 minutes, et la 4.2 de 15 à 10 minutes (22/12/2026) : S1 46, S2 45, S3 48, S4 50, soit 189 minutes ; depuis le 23/12/2026, l'exemple de la borne porte la séance 2 à 50 min, soit 194. Le QCM se fait à la maison.
Au QCM, sept questions sur document (22/12/2026) : quatre sur « Les constituants du Book Train, dans le désordre », trois
(q25 à q27) sur « Le trajet du livre, dans l'ordre », les deux documents écrits par `documents_qcm.py` (n°345). Les figures
des chaînes, qui portaient le corrigé, n'y sont plus. L'activité 3.2 compte dans la progression (0 / 10).

Chaque séance se termine par un bouton qui ouvre la suivante (règle d'or n°101).

**Bonus (avant le bilan).** Six défis, chacun avec sa case de réponse, un début de phrase pour chacun (version étayée) et un
corrigé commun : algorigramme du retour, adaptation à la Schœlcher, coût comparé, évolution du système (tubes
pneumatiques, convoyeur, monte-charge), audit d'un brouillon d'IA contre le communiqué officiel, et un calcul
« 5 minutes : tout le circuit ? » (114 m de trajet pour 290 m de rail).

Un **mode essentiel** (bouton en tête de page, persistant) masque corrections et
approfondissements pour les élèves que la densité met en difficulté (règle d'or n°29). Le billet d'entrée y reste
visible : jusqu'au 24/10/2026, il portait par erreur la classe du référentiel et disparaissait justement pour ces élèves.

## Rôle de l'enseignant et trace écrite, séance par séance

La revue du 10/12/2026 (grille « séance de techno cycle 4 ») a relevé le même manque sur les neuf lots
réseaux et chaînes : le déroulé dit ce que fait l'élève, pas ce que fait l'enseignant, et la trace écrite
n'est nulle part une rubrique. Cette table rend la fiche jouable par un remplaçant : une ligne par séance.

| Séance | Rôle de l'enseignant | Trace écrite attendue |
|---|---|---|
| S1 | Lancer la vidéo du vrai Book Train (ou le repli hors ligne) et faire voter les deux questions d'observation ; faire passer le billet d'entrée sans note ; circuler sur les act. 1.1-1.3. | Le trajet du livre remis en ordre et le tri information / énergie. |
| S2 | Faire la démonstration draw.io (ouvrir la bibliothèque de formes du lot) ; circuler pendant les deux chaînes ; animer la mise en commun. | Les deux chaînes complétées (exportées ou recopiées au cahier). |
| S3 | Présenter chaque forme normalisée et son métier ; accompagner la construction de l'algorigramme (les deux tests, la boucle d'attente) sans le construire. | L'algorigramme normalisé du trajet — la production maîtresse du lot. |
| S4 | Cadrer l'expérience du zoom ; exiger la justification écrite du format AVANT l'export ; accompagner le diaporama Impress ; animer le bilan et faire passer le billet de sortie. | Le tableau comparatif SVG / PNG et la justification écrite du choix. |

## Outils, versions, sécurité

Trois façons de vivre la séquence sont proposées dans la page. Aucune manipulation électrique : tout est
logiciel ou papier. draw.io fonctionne hors ligne et n'envoie aucun fichier ; la page enregistre le travail
en local, rien n'est transmis à un serveur.

## Différenciation, inclusion, accessibilité

Billet d'entrée avec capsule de rattrapage ; **version étayée** (phrases à compléter) proposée pour chacune
des trois productions écrites — l'exigence scientifique est identique, seul l'obstacle linguistique est
retiré (règle d'or n°31) ; mode essentiel ; aides à deux niveaux par activité ; corrections complètes
repliées ; questions à choix en boutons radio dans le flux de la page, l'énoncé dans la légende du groupe
(règle d'or n°300 : plus aucune liste déroulante depuis le 24/10/2026) ; guides logiciels
pas à pas sans étape implicite ; impression A4.

## Évaluation

Formatif : vérificateurs par activité, productions draw.io (chaîne d'information complétée, algorigramme
normalisé), justification écrite du format d'export, QCM 30 questions avec bilan par partie : trois codes, et « Lire un algorigramme » à part (22/12/2026 : ces six
questions étaient comptées en 4e_C4.4, à tort). Avec quatre questions, 4e_C4.4 ne se conclut pas sur le seul QCM : regarder
les activités 1.2 et 2.3.

**La compétence s'évalue sur les productions, pas sur le score du QCM** (règle d'or n°28) : l'algorigramme
construit dans draw.io et la justification du format sont les traces qui prouvent le savoir-faire. Grille à
trois niveaux par code dans la synthèse professeur.

Sommative : à construire par l'enseignant sur un système transféré (par exemple le monte-charge du collège) —
**aucun corrigé sommatif dans le dépôt public**.

## Honnêteté des ressources

Le schéma d'ensemble en coupe a été **généré avec une IA à partir de sources documentaires, puis vérifié et
corrigé par l'enseignant** : c'est écrit sous la figure, et la séquence en fait un objet d'apprentissage —
quatre points y restent volontairement à préciser (dont la place des capteurs, que le schéma cite dans COMMUNIQUER), et ce
sont les élèves qui les précisent. Les deux
diagrammes fonctionnels sont des **SVG originaux** produits pour ce lot avec draw.io, livrés avec leurs
sources `.drawio` modifiables et une bibliothèque de formes réutilisable. Le Book Train de la New York Public
Library est un système réel. Relu le 24/10/2026 contre le communiqué de la bibliothèque (21/09/2016) : 24 wagonnets de
30 lb (13,6 kg), 950 pieds de rail (≈ 290 m), 75 pieds par minute, environ 5 minutes et 375 pieds (11 niveaux) des
réserves à la salle de lecture, **24 V continu**, 2,6 millions de dollars. **Le 480 V ~ n'y figure pas** : la page le
présente comme la tension habituelle des grands bâtiments américains. Le 13,2 kV qu'affichait la figure 5 et les
« 4 niveaux » de la situation ont été corrigés.

**Vocabulaire de l'énergie (24/10/2026).** Un seul usage dans la séquence, le QCM, les synthèses et le lexique : la
*forme* d'énergie (électrique, cinétique) ne change que dans CONVERTIR ; ALIMENTER change le *type de courant*,
TRANSMETTRE le *type de mouvement*. Le programme de 5e dit « nature » de l'énergie : la page signale que c'est le même
sens. Le rail porte et amène l'énergie ; c'est la commande de puissance (variateur) qui DISTRIBUE, sur ordre.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- Cette page n'a pas d'onglets de séance que le contrôle reconnaisse : pas de reprise posée ici. Seul le bilan change : il demande ce qui reste flou, et quand on le reprend.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 4e_C4.1 | Act. 1 | 3 réponses + orientation automatique ; Remise en ordre des 6 étapes ; Les 6 étapes ordonnées | Act. 1 : de la séance 1 : je sais raconter le trajet complet d'un livre dans l'ordre ET dire, pour chaque élément du système, s'il appartient à la chaîne d'information ou d'énergie. ; Act. 1 : je sais associer chaque solution technique du Book Train à sa fonction — un geste de 5e, ici sur un système réel. | q1, q5, q2, q8, q4, q3, q6, q7 |
| 4e_C4.2 | Act. 1 ; Act. 2 | Tableau entrées/sorties complété ; Énergies d'entrée et de sortie ; Repérage argumenté | Act. 1 : de la séance 1 : je sais raconter le trajet complet d'un livre dans l'ordre ET dire, pour chaque élément du système, s'il appartient à la chaîne d'information ou d'énergie. ; Act. 1 : je sais associer chaque solution technique du Book Train à sa fonction — un geste de 5e, ici sur un système réel. ; Act. 2 : je sais étiqueter chaque flèche de la chaîne d'énergie avec l'énergie qu'elle transporte, et pointer le bloc où l'énergie change de forme. | q6, q1, q2, q3, q4, q5, q7, q8 |
| 4e_C4.4 | Act. 1 ; Act. 2 | Classement des 5 éléments ; Capteurs placés dans le schéma ; Classement argumenté | Act. 1 : de la séance 1 : je sais raconter le trajet complet d'un livre dans l'ordre ET dire, pour chaque élément du système, s'il appartient à la chaîne d'information ou d'énergie. ; Act. 1 : je sais associer chaque solution technique du Book Train à sa fonction — un geste de 5e, ici sur un système réel. ; Act. 2 : je sais étiqueter chaque flèche de la chaîne d'énergie avec l'énergie qu'elle transporte, et pointer le bloc où l'énergie change de forme. | q1, q2, q3, q4 |

<!-- report-lsu : fin -->
