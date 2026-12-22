# Fiche pédagogique / inspection — Le lampadaire intelligent

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 5e (programme 2024, applicable rentrée 2026-2027) |
| Codes | 5e_C4.1 · C4.2 · C4.3 · C4.4 · C4.5 · C4.6 · C4.7 · C4.8 (îlot 5e complet de la compétence) |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Compétence parente | C4 — Décrire et caractériser l'organisation d'un OST |
| Référentiel | BO n°9 du 29/02/2024 · cahier Nathan 5e (éd. 2024) |
| Domaines du socle | D1.3, D2, D3, D4, D5 |
| CRCN | 1.3 Traiter des données · 5.1 Résoudre des problèmes techniques |
| Durée | 6 séances de 55 min |

## Sous-compétences

| Code | Intitulé | Activités |
|---|---|---|
| 5e_C4.1 | Associer des solutions techniques à une ou des fonctions techniques. | 1, 7, R |
| 5e_C4.2 | Identifier des constituants de la chaîne d’énergie d’un objet technique (l’organisation de la chaîne d’énergie étant fournie). | 2, R |
| 5e_C4.3 | Indiquer la nature des énergies en entrée et en sortie des constituants de la chaîne d’énergie. | 2, R |
| 5e_C4.4 | Identifier les principaux matériaux constitutifs d’un OST. | 1, R |
| 5e_C4.5 | Identifier des constituants de la chaîne d’information d’un OST (l’organisation de la chaîne d’information étant fournie). | 3, R |
| 5e_C4.6 | Déterminer des descripteurs permettant de décrire des objets sous forme de données en précisant leurs types et leurs formats. | 4 |
| 5e_C4.7 | Identifier les composants qui constituent un réseau local (terminaux, commutateurs, liaisons filaires et sans fil (WiFi)) et sa topologie. | 5, 6 bis, R |
| 5e_C4.8 | Justifier la nécessité d’identifier les terminaux pour communiquer sur un réseau local (activité débranchée et vérification par un outil de simulation). | 6, 6 bis |

## Prérequis

Cycle 3 : fonction d'usage, premiers objets techniques. Aucun prérequis de cycle 4 : c'est la **séquence d'entrée du niveau 5e** dans le Thème 2.

## Situation déclenchante et problématique

- **Situation** : le parking du collège est sombre le soir ; la mairie propose d'y installer des lampadaires solaires intelligents. Avant de voter le projet, le conseil du collège demande à la classe de 5e d'expliquer comment ils marchent, comment ils résistent au climat et comment la mairie les surveillera à distance.
- **Problématique** : *Comment le lampadaire capte, stocke et utilise-t-il son énergie, et comment « décide-t-il » tout seul de s'allumer au bon moment ?*

## Déroulé

S1 : fonctions/solutions du lampadaire (un lampadaire de rue proche si possible, sinon les images) + matériaux et critères de choix (act. 1). S2 : chaîne d'énergie fournie à compléter + natures des énergies à chaque étape (act. 2). S3 : chaîne d'information + **simulateur interactif** du lampadaire — jour / nuit / nuit + passage / jour + passage, avec verrou expérientiel (act. 3). S4 : décrire les 6 lampadaires d'un autre parking de la commune, déjà équipé, par des données — descripteurs, types, formats, lecture pour agir (act. 4). S5 : le réseau local du collège (act. 5) + **jeu du courrier débranché** sur l'identification (act. 6) + l'adresse IP (act. 6 bis, question 6 facultative) — 50 min. S6 : le diagramme FAST du lampadaire complété (act. 7, exercice 2 de l'atelier FAST : trois solutions, un intrus, une lecture « pourquoi ? » — il reprend le FAST lu en séance 1 avec ce que les séances 2 et 3 ont établi) + réinvestissement sonnette connectée (R) — 40 min avec l'échauffement — puis synthèse, Bonus, bilan et QCM.

> **24/10/2026 — six séances au lieu de cinq.** La séance 5 annonçait 25 + 25 + 25 = 75 min pour 55. Le réinvestissement et la clôture sont passés dans une séance 6, complétée par l'exercice 2 de l'atelier FAST (10 min). Minutes d'activités annoncées par séance : 50 · 40 · 40 · 40 · 50 · 35. L'exercice « Compléter la bête à cornes du lampadaire » (atelier besoin) a été écarté : son code, 5e_C3.3, n'est pas un code de la séquence. Une sauvegarde faite avec la version à cinq séances se relit (activités 1 à 7 gardent leur clé ; la progression passe à 7 / 8).

> **22/12/2026 — durées et progression.** Minutes d'activités par séance : 45 · 45 · 40 · 40 · 50 · 40 (estimations, à vérifier en classe). L'activité 1 passe de 50 à 45 min : l'ouverture et les hypothèses tiennent dans la séance 1. L'activité 6 bis passe de 12 à 10 min et sa question 6 (ping dans Packet Tracer) devient facultative. L'activité 6 bis compte dans la progression : 10 activités.

> **30/10/2026 — en séance 2, les deux chaînes s'animent.** À la place du schéma fixe, une animation pas à pas (9 étapes, voix de synthèse) déroule une journée du lampadaire : le jour, le panneau convertit et la batterie stocke ; le soir, le capteur de luminosité acquiert (de 80 lux à 10 lux) ; un passant, le détecteur acquiert ; **prédiction** « Que va faire la carte ? » (veille / pleine puissance / le détecteur allume) ; la carte traite (« si nuit et passage : allumer », la nuit sous 30 lux) ; l'ordre descend ; l'interrupteur distribue ; la LED convertit — elle obéit, elle n'est pas dans la chaîne d'information ; « À toi » renvoie à l'activité 2. Sa dernière étape est le schéma complet, à la même place ; le schéma fixe reste en dessous, replié (à agrandir), et c'est lui qui s'imprime. « Regarder » s'arrête à la prédiction tant que l'élève n'a pas choisi ; « Suivant » ne bloque pas. Usage conseillé : projetée en ouverture de séance 2, l'étape 4 votée à main levée.

## Rôle de l'enseignant et trace écrite, séance par séance

La revue du 10/12/2026 (grille « séance de techno cycle 4 ») a relevé le même manque sur les neuf lots
réseaux et chaînes : le déroulé dit ce que fait l'élève, pas ce que fait l'enseignant, et la trace écrite
n'est nulle part une rubrique. Cette table rend la fiche jouable par un remplaçant : une ligne par séance.

| Séance | Rôle de l'enseignant | Trace écrite attendue |
|---|---|---|
| S1 | Mener une sortie vers un lampadaire solaire proche (ou projeter les images) ; recueillir fonctions et solutions ; animer la correction de l'act. 1. | Le tableau fonctions ↔ solutions ↔ matériaux du lampadaire. |
| S2 | Projeter l'animation des deux chaînes et faire voter la prédiction de l'étape 4 à main levée ; circuler sur l'act. 2. | La chaîne d'énergie complétée, avec la nature de l'énergie à chaque étape. |
| S3 | Faire la démonstration du simulateur puis exiger les quatre situations réellement observées (jour / nuit / nuit + passage / jour + passage — le verrou le vérifie) ; circuler sur l'act. 3. | La chaîne d'information et la règle de décision (« si nuit ET passage : pleine puissance »). |
| S4 | Cadrer les descripteurs ; faire lire la table des 6 lampadaires POUR AGIR (lequel dépanner en premier, pourquoi). | Le tableau descripteurs / types / formats des lampadaires de la mairie. |
| S5 | Animer le jeu du courrier débranché : distribuer les enveloppes, provoquer le doublon et l'enveloppe sans nom ; circuler sur l'act. 5 ; act. 6 bis (10 min) : lire, vérifier et choisir une adresse IP sur la capture ; si le temps le permet, `ping` dans Packet Tracer ou Filius (Bonus). | Le schéma du réseau local en étoile et la règle d'identification des terminaux. |
| S6 | Accompagner le FAST (act. 7) ; laisser le réinvestissement sonnette SANS modèle et observer ; animer la synthèse, le bilan, lancer le QCM. | Le FAST complété et les deux chaînes de la sonnette connectée (transfert). |

## Outils, versions, sécurité

Simulateur de lampadaire intégré à la page (curseur de luminosité, bouton passage, états éteint/veille/pleine puissance) — aucune donnée envoyée, fonctionne hors ligne. Versions : 🅰 sortie sur le parking + maquette Grove (capteur lumière, PIR, LED — **très basse tension uniquement**) ; 🅱 simulateur dans la page ; 🅲 fiches papier + jeu du courrier avec enveloppes réelles.

## Différenciation, inclusion, accessibilité

Aides ×2 par activité ; corrections exhaustives ; listes déroulantes (limite la charge d'écriture, adapté DYS) ; navigation clavier ; reduced-motion ; impression A4 ; minuteur QCM désactivable ; vocabulaire FR/EN ; langue calibrée 12 ans.

## Évaluation

Formative : vérificateurs intégrés à chaque activité, verrou expérientiel au simulateur (les 4 situations doivent être réellement observées). QCM 36 q (4 par code, et 5 pour C4.1, C4.2, C4.3 et C4.6 — les quatre que nulle autre banque ne renforce ; 6 illustrées). Sommative à construire par l'enseignant, corrigé non publié.

**Billet de sortie** (28/11/2026, n°330), en fin de séance 6, environ 5 minutes, seul et sans aide : la fontaine à eau de la cour, un objet neuf. Question 1 : la chaîne d'information (détecteur, carte, voyant) — on regarde les trois fonctions dans l'ordre, et que c'est la carte qui décide. Question 2 : la chaîne d'énergie (prise et bloc, relais, pompe, tuyau) — on regarde les quatre fonctions, et les formes électrique puis cinétique. La séance 6 passe de 40 à 45 minutes d'activités.

> **Réserve sur le report au LSU — mesurée le 29/08/2026.** Le QCM porte **quatre questions par
> code**, sur les huit codes du lot (`_outils/controle_echantillonnage.py`). Quatre questions ne
> font pas une mesure : un élève qui maîtrise la moitié d'une notion obtient 2/4 ou 4/4 selon
> lesquelles il connaît, et l'écart part au bulletin. Le **bilan par code de ce QCM se lit comme
> un repérage** — ce qu'il faut revoir — et non comme une validation code par code. Ce que le lot
> permet de valider solidement, ce sont les productions des activités et le verrou du simulateur.
> *(L'audit externe ChatGPT du Thème 2 formulait exactement cette réserve ; vérification faite,
> elle est fondée.)*

## Bilan et prolongements

Vers 4e_C4 (chaînes complètes, flux) et l'îlot 5e_C6 (comportement programmé du même lampadaire — objet-fil réutilisable) ; EDD : pollution lumineuse, sobriété de l'éclairage public ; lien mairie/commune (usage citoyen des données).


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2, 3, 4, 5 et 6 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Les séances 2 à 6 gardent la place des 3 minutes sans retouche. Le champ « à revoir » du bilan devient « ce qui reste flou, et quand je le reprends ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 5e_C4.1 | Act. 1 ; Act. 7 | 5 associations élément→fonction + 3 cases du FAST et l'intrus ; Lecture du lampadaire annoté ; Discussion guidée | Act. 1 : six étiquettes bien rangées, et deux lectures justes : tu sais dire dans quel sens tu as lu. ; Act. 1 : l'exercice du diagramme FAST réussi, puis 9 réponses justes + une justification qui parle du sel/des embruns. Au moins 8 réponses justes sur 9 suffisent à valider. ; Act. 7 : les trois cases sont justes, tu donnes la bonne raison pour l'intrus, et tu remontes de la batterie jusqu'à la fonction d'usage. | q1, q2, q3, q4, q5 |
| 5e_C4.2 | Act. 2 | Ordre des 4 blocs ; Classement + nature ; Discussion | Act. 2 : les fonctions 5/5, les formes d'énergie 6/6, la chaîne recopiée sur une feuille de brouillon, et les cinq conversions 5/5. | q6, q7, q8, q9, q10 |
| 5e_C4.3 | Act. 2 | Liste des natures ; Chaîne fléchée recopiée ; Explication orale ou écrite du devenir des pertes | Act. 2 : les fonctions 5/5, les formes d'énergie 6/6, la chaîne recopiée sur une feuille de brouillon, et les cinq conversions 5/5. | q11, q12, q13, q14, q15 |
| 5e_C4.4 | Act. 1 | 4 matériaux associés ; Justification rédigée (sel marin) ; Discussion | Act. 1 : six étiquettes bien rangées, et deux lectures justes : tu sais dire dans quel sens tu as lu. ; Act. 1 : l'exercice du diagramme FAST réussi, puis 9 réponses justes + une justification qui parle du sel/des embruns. Au moins 8 réponses justes sur 9 suffisent à valider. | q16, q17, q18, q19 |
| 5e_C4.5 | Act. 3 | 3 blocs identifiés ; Tableau des comportements ; 4 situations observées | Act. 3 : les 3 constituants et l'ordre + 4 expériences réellement faites + la règle complète. | q20, q21, q22, q23 |
| 5e_C4.6 | Act. 4 | Choix batterie_pct + colonne ajoutée ; Lecture de la table des 6 lampadaires ; 3 réponses extraites | Act. 4 : 7 réponses justes sur 7. | q24, q25, q26, q27, q28 |
| 5e_C4.7 | Act. 5 ; Act. 6 bis | Identification sur schéma ; 2 liaisons qualifiées ; 5 réponses, et une prédiction facultative (ping) | Act. 5 : 6 réponses justes sur 6. ; Act. 6 bis : questions 1 à 5 justes ; la question 6 est facultative. | q29, q30, q31, q32 |
| 5e_C4.8 | Act. 6 ; Act. 6 bis | Justification rédigée ; 5 réponses, et une prédiction facultative (ping) ; Analyse du doublon (jeu du courrier, puis adresse IP) | Act. 6 : 5 réponses justes + une justification claire sur l'unicité. ; Act. 6 bis : questions 1 à 5 justes ; la question 6 est facultative. | q33, q34, q35, q36 |

<!-- report-lsu : fin -->
