# Fiche pédagogique / inspection — Programmer le lampadaire

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 5e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 5e_C6.1 · 5e_C6.2 · 5e_C6.3 (îlot 5e complet de la compétence C6) |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Compétence parente | C6 — Comprendre et modifier un programme associé à une fonctionnalité d'un OST |
| Référentiel | BO n°9 du 29/02/2024 · cahier Nathan 5e (éd. 2024) |
| Domaines du socle | D1.3, D2, D4 |
| CRCN | 3.4 Programmer (Niv. 1-2) |
| Durée | 4 séances de 55 min (la séance 3 découpée le 05/12/2026, passe n°378) |

## Sous-compétences

| Code | Intitulé | Activités |
|---|---|---|
| 5e_C6.1 | Identifier les données utilisées et produites par le programme associé à une fonctionnalité d'un OST (à partir d'un programme existant). | 1, R |
| 5e_C6.2 | Comprendre et traduire en un algorithme en langage naturel le programme associé à une fonctionnalité d'un OST. | 2, R |
| 5e_C6.3 | Modifier les paramètres d'un programme et identifier ou évaluer ses effets en termes de fonctionnalité. | 3, R |

## Prérequis

Îlot 5e_C4 « Le lampadaire intelligent » (l'objet, ses chaînes et son simulateur sont connus) ; aucune expérience de programmation requise.

## Situation déclenchante et problématique

- **Situation** : les riverains trouvent le parking sombre trop longtemps les soirs nuageux ; le gardien veut une pleine puissance plus longue. Le technicien : « tout est dans le programme » — la classe doit le lire, l'expliquer à la mairie, puis le régler.
- **Problématique** : *Comment lire, traduire et régler le programme du lampadaire pour adapter son comportement — sans rien casser et en évaluant chaque effet ?*

## Déroulé

S1 : carte d'identité du programme par blocs (données utilisées / produites / paramètres, lecture fine). S2 : traduction en algorithme en langage naturel (6 étapes à ordonner, mots-clés SI/ET/SINON, recopie au cahier). S3 : simulateur paramétrable (SEUIL_NUIT, DURÉE, luminosité en lux, de 0 à 100 lux : le crépuscule) — mission mairie (seuil > 45 lux vérifié à 45 lux, verrou expérientiel exigeant AUSSI le test du réglage d'origine, à 45 lux), DURÉE à 10 s pour le gardien + prédictions d'effets. S4 : réinvestissement (arrosage) + billet de sortie + bilan + QCM.

## Outils, versions, sécurité

Simulateur paramétrable intégré (aucune donnée envoyée, hors ligne). Versions : 🅰 maquette carte + capteur + LED (très basse tension uniquement) avec le même programme VittaScience/mBlock ; 🅱 simulateur intégré ; 🅲 programme imprimé + travail au cahier.

## Différenciation, inclusion, accessibilité

Aides ×2 ; corrections exhaustives ; listes déroulantes exclusivement (aucune rédaction obligatoire — adapté DYS) ; navigation clavier ; reduced-motion ; impression A4 ; vocabulaire FR/EN ; langue calibrée 12 ans.

## Évaluation

Formative : vérificateurs + verrou expérientiel (mission mairie réellement effectuée). QCM 30 q (10 par code, 7 illustrées, dont quatre sur « L'algorithme du lampadaire », n°345, réponses réparties) → bilan par code → LSU. Sommative à construire (corrigé non publié).

**Billet de sortie** (28/11/2026, n°330), en fin de séance 4 (séance 3 jusqu'au 05/12/2026) : la sonnerie de récréation du collège, un programme neuf.
Question 1 (5e_C6.1) : ranger les données (utilisées, produites, paramètres) et traduire la ligne « si » — on regarde
que l'heure et le jour sont lus, que HEURE_RECRE et DURÉE sont des paramètres, et que les deux conditions sont dites.
Question 2 (5e_C6.2, 5e_C6.3) : modifier un paramètre, prédire l'effet, dire un inconvénient — on regarde que le
programme ne change pas, seule une valeur. Le réinvestissement de l'activité 4 passe de 15 à 10 minutes : la séance
tient en 55.

## Bilan et prolongements

C4 (8/8) et C6 (3/3) de 5e complets sur le même objet-fil. Vers 4e_C6 (compléter un programme — jardin connecté), 3e_C6 (modifier du Python réel — station). L'arrosage du réinvestissement devient l'objet-fil de 4e.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2, 3 et 4 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 3 : l'activité 3 (les paramètres au simulateur) passe de 40 à 37 minutes ; la séance 2 garde la place des 3 minutes. Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

## Quatre séances (05/12/2026, passe n°378)

La séance 3 annonçait 55 minutes sans compter le bilan (reprise 3, paramètres au simulateur 37, arrosage du jardin 10,
billet 5), et 1 451 mots visibles. La clé de voûte n°378 la découpe (décision prise sur la carte blanche de Pascal du
05/12/2026, comme pour 5e_C5.1) : **séance 3** = reprise, film, paramètres au simulateur (40 min) ; **séance 4** = une
reprise neuve (la DURÉE et son compromis, séance 3 ; RÉPÉTER, séance 2), l'arrosage du jardin, le billet, le Bonus, le
bilan et le QCM. Mots visibles à 390 px : séance 3, 1 451 → 646 ; séance 4, 965.
Le classeur de progression de 5e (à macros) n'est pas modifié : il compte une séance de plus pour cette séquence.

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 5e_C6.1 | Act. 1 | Classement 6 données ; Classement ; Valeur relevée | Act. 1 : 8 / 8 réponses et la carte d'identité recopiée sur une feuille de brouillon (entrées / paramètres / sorties). | q1, q5, q2, q7, q3, q4, q6, q8 |
| 5e_C6.2 | Act. 2 | Algorithme recopié ; 6 étapes ordonnées ; Trous complétés | Act. 2 : 9 / 9, l'algorithme recopié sur une feuille de brouillon, et les 4 formes justes. | q11, q19, q12, q13, q14, q15, q16, q17 |
| 5e_C6.3 | Act. 3 | Prédiction q3_3 ; q3_1 + essais ; Lecture | Act. 3 : mission mairie vérifiée au simulateur (réglage d'origine testé AUSSI) et 3 prédictions justes. | q21, q22, q23, q24, q25, q26, q27, q28 |

<!-- report-lsu : fin -->
