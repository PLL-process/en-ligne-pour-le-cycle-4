# Fiche pédagogique / inspection — Le jardin connecté : arrosage automatique (4e_C6.2)

> **Correction préalable.** J'avais annoncé à Pascal que ce lot « ne se répare pas avec une
> fiche : il se refait ». C'était faux, et pour la troisième fois cette semaine de la même
> manière : **j'avais jugé le lot sur ce que son dossier ne contenait pas, sans lire la page.**
> La page porte un contrat de séquence (règle n°18), un référentiel avec capacité observable,
> huit activités minutées, deux verrous expérientiels, une grille LSU à quatre niveaux, un bloc
> de différenciation, un bonus à trois défis, une fiche professeur intégrée — et un rapport de
> tests réels à 27/27. Ce lot n'est pas à refaire. Il lui manquait trois pièces et un bandeau.

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 4e (programme 2024, applicable rentrée 2026-2027) |
| Code principal | 4e_C6.2 — *Compléter un programme pour répondre à une fonctionnalité d'un OST* |
| Codes mobilisés | 4e_C4.1 (chaîne d'énergie) · 4e_C4.4 (chaîne d'information) · 4e_C4.5 (transformation des données) · 4e_C1.4 (usage raisonné) |
| Thème | Thème 2 — Structure, fonctionnement, comportement |
| Socle | D1.3 · D2 · D4 |
| Objet-fil | Le jardin connecté du collège — même objet que `4e_C4.1-C4.9`, vu ici par son **programme** |
| Durée | **3 séances de 55 min** (bandeau posé le 28/08/2026) · **122 min d'activités**, plus l'échauffement (10), les reprises (3 et 3), la piqûre de rappel (3), le billet de sortie (5) et l'auto-positionnement (5) |
| Version | 🅰 prototype réel (5 V au plus) / 🅱 éditeur Python de la page, avec capteur et pompe simulés / 🅲 sans matériel — déclarées en tête |
| Éditeur | Python intégré à la page, hors ligne ; Vittascience en lien facultatif, dans un nouvel onglet — voir « Dépendances » ci-dessous |

## Découpage en séances

La page énonce elle-même trois **problèmes intermédiaires, « un par séance »**. Le découpage
ci-dessous est le sien, pas le mien :

| Séance | Problème intermédiaire (texte de la page) | Activités | Durée |
|---|---|---|---|
| S1 | *Comment mesurer l'humidité du sol et transmettre cette information ?* | 1 · 2 · échauffement · 3 | 45 min |
| S2 | *Comment décider si la plante doit être arrosée, et commander la pompe ?* | reprise · 4 · 5 · 6 | 55 min |
| S3 | *Comment vérifier que le système répond au besoin, et quel est son impact ?* | reprise · rappel · 7 · 8 · billet · auto-positionnement | 51 min |

*(Ces trois séances sont trois onglets de la page. Les durées sont des estimations, à ajuster en classe.
La séance 1 garde 10 minutes pour la situation et le billet d'entrée.)*

## Situation, problématique, mission

- **Situation** : le prototype d'arrosage automatique du jardin connecté du collège.
- **Mission** (texte de la page) : compléter le programme du prototype — les blocs à remettre en
  ordre, puis les trous du Python —, le tester dans l'éditeur Python de la page, et valider son
  comportement sur un banc de tests, **cas frontière compris**.
- **Production attendue** : un programme complété et testé, le banc de tests au vert, et un court
  argumentaire justifiant le seuil choisi.

## Capacité attendue (observable), telle que la page l'écrit

> Remettre en ordre puis compléter la condition (seuil d'humidité) d'un programme **fourni**,
> l'exécuter dans l'éditeur, et prouver son comportement par un banc de tests.

C'est bien « **compléter** », le verbe du code 4e_C6.2 — et non « programmer », qui est le verbe
de la 3ᵉ. Le lot ne surestime pas ce qu'il fait faire.

## Déroulé, activité par activité

| # | Activité | Durée | Production | Verrou |
|---|---|---|---|---|
| 1 | La chaîne d'information du prototype | 5 min | 3 cases complétées | — |
| 2 | Le capteur parle en nombres (0–1023 → %) | 10 min | conversion justifiée | — |
| — | Échauffement : les quatre gestes de l'éditeur Python | 10 min | gestes cochés | — |
| 3 | Les blocs en désordre — programme de MESURE | 20 min | 5 lignes ordonnées + exécution | **éditeur 🧪 exigé** |
| 4 | La décision — en français d'abord | 10 min | règle complétée, pseudo-code généré | — |
| 5 | Le Python à trous | 22 min | 3 trous **prédits** puis exécutés | **banc d'essai de l'éditeur, 6/6** |
| 6 | Le banc de tests — seuil et preuve | 20 min | seuil à 10 % puis à 90 %, 3 tests prédits (menu « Ma prédiction ») puis exécutés | **3 prédictions et banc 3/3** |
| 7 | Le verdict — cahier des charges | 20 min | verdict ligne par ligne, preuve citée | — |
| 8 | L'impact — moins d'eau, vraiment ? | 15 min | 2 arguments pour le débat, un seuil choisi et justifié | — |
| — | Où en es-tu ? | 5 min | auto-positionnement 4 niveaux | — |

La démarche **prédire → exécuter → comparer** est présente aux activités 5 et 6 : l'élève écrit
son attendu *avant* de cliquer. C'est précisément ce que l'audit ChatGPT réclamait pour la 3ᵉ ;
ici, en 4ᵉ, c'est déjà en place.

## Différenciation, inclusion, accessibilité

Deux niveaux d'aide par activité (un indice, puis la démarche), à ouvrir **avant** la correction.
Élèves rapides : bloc bonus à trois défis (condition de nuit, seuil réglable, défi maison). Pont vers
la 3ᵉ explicitement nommé : la version multi-conditions attend dans `3e_C9.1`.
Le mode essentiel est dans la page (bouton en tête).

## Évaluation

Grille LSU à quatre niveaux, appliquée à 4e_C6.2 en séance 3, sur la capacité observable :
insuffisante (condition non complétée même aidée) · fragile (complétée avec les deux aides) ·
satisfaisante (complétée et exécutée seul·e) · très bonne (banc au vert, frontière justifiée).
QCM d'entraînement : `qcm_4e_C6.2_arrosage_automatique.html` — **30 questions, 90 réfutations**
(une par distracteur), 30 notions nommées, codes 4e_C6.2 (16) · C4.4 (5) · C4.5 (4) · C4.1 (3) ·
C1.4 (2), répartition A/B/C/D 8/7/7/8. Écrit le 28/08/2026 à partir des 24 questions du QCM
hérité du lot, qui portaient sur le bon sujet mais exposaient la bonne réponse dans le code de
la page (`value="v0"`). Correspondance notion → numéro de question dans
`matrice_couverture_4e_C6.2.csv`.
> **Ce que ce QCM évalue, et ce qu'il ne fait que mobiliser.** Un seul code y est assez
> échantillonné pour être conclu seul : **4e_C6.2, avec 16 questions**. Les quatre autres sont des
> appuis — C4.4 (5 q.), C4.5 (4 q.), C4.1 (3 q.), C1.4 (2 q.) : ils donnent au QCM son ancrage
> dans l'objet, ils ne se reportent pas au LSU. Deux questions ne valident pas une compétence.
> Mesure : `_outils/controle_echantillonnage.py`.

**Questions sur document** (28/11/2026, n°345) : six par QCM. Au QCM de l'arrosage, quatre se lisent sur
« Le programme de l'arrosage » (q14, q16, q19, q27) et deux sur « Le banc de tests de l'arrosage » (q21, q22) ; au QCM
de l'éclairage, six sur « Le programme de l'éclairage » (q11 à q14, q18, q19).

**Billet de sortie** (28/11/2026, n°330), en fin de séance 3 : le brumisateur du préau, un programme neuf à trous.
Question 1 : compléter le symbole et l'action — on regarde que `>` traduit « dépasse » et que l'action du SI est
l'inverse de celle du SINON. Question 2 : trois tests chiffrés, un de chaque côté et un pile sur le seuil — on regarde
que la frontière départage `>` et `>=`. La séance 3 passe de 40 à 45 minutes d'activités.

**Sommative** : à construire par l'enseignant. Aucun corrigé sommatif publié.

## Dépendances — à lire avant de réserver la salle

**Aucune dépendance pour la voie principale** : depuis le 04/11/2026, l'éditeur Python est dans la page et
fonctionne hors ligne. Trois liens facultatifs ouvrent `fr.vittascience.com/python/` dans un nouvel onglet — le site
refuse d'être encadré (`X-Frame-Options: SAMEORIGIN`, mesuré le 13/09/2026). Pour ces liens seulement :

- il faut du réseau, et selon la configuration de l'ENT, un compte ;
- le rapport de tests du lot **le dit lui-même** : « Non testé (hors périmètre local) : le contenu
  de l'iframe Vittascience (cross-origin, connexion requise) — seul le suivi d'ouverture est
  vérifié ». 27 tests sur 27 passent ; aucun ne prouve que l'éditeur fonctionne ;
- la mention « données conservées localement » vaut pour la page, **pas** pour l'éditeur : ce que
  l'élève tape dans l'éditeur Vittascience part chez un tiers.

**Si le réseau tombe** : rien ne change, sauf les liens facultatifs. Sans ordinateur, les activités 3 et 5 peuvent
se faire sur papier — l'élève ordonne les lignes et complète les trous —, mais le **verrou expérientiel** ne s'ouvrira
pas, et c'est normal : il atteste d'une exécution qui n'aura pas eu lieu.

## Traces et preuves (honnêteté du lot)

Deux SVG originaux (`schema_chaines_arrosage.svg`, `schema_eclairage_automatique.svg`).
Rapport de tests : **27 / 27**, suite Playwright réelle sous Chromium en 390×844, zéro erreur JS.

**Ce que le lot ne porte pas :**

1. ~~Le mode essentiel~~ — **présent** depuis la révision de la page.
2. ~~Les séances ne sont pas navigables~~ — **trois onglets** dans la page.
3. ~~Aucun bouton de QCM dans la page~~ — **corrigé le 28/08/2026** : le lot a désormais son QCM
   au gabarit, et un seul bouton (règle n°4). Des trois fichiers `qcm_` historiques, un seul reste
   un QCM : celui de l'**éclairage**, au gabarit mais codé en vocabulaire privé (CAP/PRG/SYS). Le
   19/11/2026, le QCM hérité de 24 questions, devenu matière première du nouveau, est archivé ; et
   le TP dont le nom de fichier mentait s'appelle désormais `tp_algorigrammes_domotique.html`. Les
   deux anciennes adresses portent une page de redirection.
   Le 28/11/2026, à la demande de Pascal, le QCM de l'éclairage est relié à la séquence : un lien simple
   « Pour aller plus loin » sous le bouton du QCM (le bouton reste seul, règle n°4), et le retour vers la
   séquence en tête et en pied du QCM.
   *(Le lexique du lot suit le bouton, pas le dossier : il tient 30 notions, pas 60.)*
4. ~~Les synthèses élève et professeur ne sont pas des fichiers~~ — **faites** : `synthese_eleve_4e_C6.2.html` et
   `synthese_professeur_4e_C6.2.html`, à la racine du dossier.
5. **La chaîne d'énergie est lue, jamais tracée** : le code 4e_C4.1 est mobilisé par un schéma
   fourni, pas par une production de l'élève.

## Ce qui reste à faire, dans l'ordre

1. ~~Un QCM du lot au gabarit maison~~ — **fait le 28/08/2026.**
2. ~~Le mode essentiel~~ — **fait.**
3. ~~Les onglets de séances~~ — **fait.**
4. ~~Les deux synthèses en fichiers~~ — **fait.**


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 et 3 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 5 (le Python à trous) passe de 25 à 22 minutes ; la séance 3 (40 minutes) garde la place des 3 minutes. Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 4e_C1.4 | Act. 3 ; Act. 8 | 2 arguments pour le débat de classe, seuil choisi et justifié ; usage raisonné de l'éditeur | Act. 3 : 5/5 : les cinq blocs sont dans le bon ordre, ET ton programme, exécuté (▶) dans l'éditeur Python, affiche « Humidité du sol ». ; Act. 8 : 3/3 : tu expliques que le prototype n'arrose que si le sol est sec, tu écris au moins une phrase complète sur l'eau économisée, et tu justifies ton seuil, avec sa valeur. | q29, q30 |
| 4e_C4.1 | réinvestissement, bilan | lecture du schéma SVG | voir le critère de réussite de l'activité dans la séquence | q6, q8 |
| 4e_C4.4 | Act. 1 | 3 cases complétées | Act. 1 : 3/3 : tu places le capteur d'humidité (il acquiert), la carte programmable (elle traite) et l'écran LCD (il communique) dans la chaîne d'information. | q1, q5 |
| 4e_C4.5 | Act. 2 | conversion vers 0-100 % ; principe de la table de données | Act. 2 : 4/4 : tu donnes le pourcentage d'humidité pour les trois valeurs du capteur, et tu dis que c'est le programme de la carte qui fait la conversion. | q9, q11, q12 |
| 4e_C6.2 | Act. 3 ; Act. 4 ; Act. 5 ; Act. 6 ; Act. 7 | 5 lignes remises en ordre + exécution dans l'éditeur ; règle complétée, pseudo-code généré en direct ; 3 trous prédits puis exécutés dans l'éditeur | Act. 3 : 5/5 : les cinq blocs sont dans le bon ordre, ET ton programme, exécuté (▶) dans l'éditeur Python, affiche « Humidité du sol ». ; Act. 4 : 3/3 : tu écris la condition « humidité inférieure au seuil » et tu prévois l'état de la pompe, y compris au cas frontière (30 < 30 est faux : la pompe reste à l'arrêt). ; Act. 5 : 4/4 : les trois trous du programme sont justes, tu prévois que la pompe démarre à 12 %, ET le programme complété passe l'essai dans l'éditeur. | q19, q27, q13, q15, q25, q16, q18, q26 |

<!-- report-lsu : fin -->
