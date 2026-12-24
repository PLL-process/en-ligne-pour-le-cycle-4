# Fiche pédagogique — 3e_C6.2 « L'auto-test de la station »

**Niveau** 3e · **Thème 2** Structure, fonctionnement et comportement des objets et systèmes
**Code visé** 3e_C6.2 — *Programmer un algorithme lié à une nouvelle fonctionnalité*
**Durée** 3 séances de 55 min (135 min d'activités annoncées, plus deux reprises de 3 min, pour 165 disponibles ; durées estimées, à mesurer en classe)
**Objet-fil du niveau** la station d'alerte cyclonique de Sainte-Luce

## Pourquoi cet atelier existe

Le libellé officiel du code dit **programmer**, et il dit **nouvelle fonctionnalité**. Ni lire,
ni modifier. C'est ce qui le sépare de ses deux voisins :

- **3e_C6.1** — déterminer les données utilisées et produites : l'élève *lit* un programme ;
- **3e_C6.2** — cet atelier : l'élève *écrit*, à partir d'un besoin exprimé en français ;
- **3e_C6.3** — modifier et tester : l'élève *retouche* un programme existant.

Le dossier contenait jusqu'ici une excellente banque d'entraînement DNB (30 exercices,
13 schémas) qui fait *lire* des algorigrammes. Elle est conservée telle quelle et devient la
ressource d'appui facultative (un lien à la fin des activités 2, 3 et 5, jamais avant la réponse de l'élève) ; elle ne couvre pas, à elle seule, le verbe du libellé.

## La situation déclenchante

Début juin, avant la saison cyclonique. La station n'a plus servi depuis huit mois, et M. Firmin demande
si elle marche encore. Le club écrit une fonctionnalité nouvelle : **un auto-test quotidien**. Chaque matin à 7 h, la station teste ses
quatre organes (anémomètre, gyrophare, sirène, liaison radio), compte les défauts et envoie
**un seul** message.

C'est un besoin réel, formulé par une personne, et il est impossible à satisfaire sans un
compteur, une boucle et une décision — exactement les notions du code.

## Problématique

> Comment écrire, de zéro, l'algorithme d'une fonctionnalité qui n'existe pas encore ?

## Déroulé

### Séance 1 — Comprendre la demande et concevoir (55 min)

| Temps | Activité | Production |
|---|---|---|
| 4 min | **Billet d'entrée sans note** — variable, test, boucle (acquis de 4e) | 3 réponses + aiguillage automatique vers les rappels |
| ~15 min | **Activité 1** — de quoi l'auto-test a-t-il besoin ? | Classement de quatre informations (entrée ou sortie) et nombre d'organes |
| ~28 min | **Activité 2** — CONCEVOIR l'algorigramme, **avant toute référence** (règle n°22) | Algorigramme dessiné sur feuille, recopié dans la page, relu et annoté avec les critères donnés, par un camarade si possible |

### Séance 2 — Écrire l'algorithme (55 min)

| Temps | Activité | Production |
|---|---|---|
| 3 min | Reprise : deux questions de mémoire | ne valide rien |
| ~26 min | **Activité 3** — remettre 8 instructions dans l'ordre, et écrire celle qui manque | Algorithme complet et indenté |
| ~22 min | **Activité 4** — le banc d'essai, face à la panne (**verrou expérientiel : 2 essais exigés**) | Deux exécutions tracées, dont une sans panne et une à deux pannes |

### Séance 3 — Éprouver et valider (55 min)

| Temps | Activité | Production |
|---|---|---|
| 3 min | Reprise : deux questions de mémoire | ne valide rien |
| ~28 min | **Activité 5** — cas limites et message utile à un humain | Tableau de suivi déroulé, analyse du cas radio, message rédigé |
| ~12 min | **Billet de sortie** — les cinq fenêtres, seul et sans aide | Algorithme écrit, déroulé à la main, second essai |
| reste | Synthèse, bilan avec auto-positionnement, QCM d'entraînement | 30 questions, 6 illustrées, dont cinq sur « Le programme de l'auto-test » (n°345) |

## Les trois obstacles, dans l'ordre où ils tombent

1. **Le compteur placé dans la boucle.** Il finit toujours à 0 ou 1. Ne pas prévenir : le banc
   d'essai le montre mieux qu'une explication.
2. **L’envoi demandé dans la boucle.** Le programme peut préparer quatre messages ; le gardien peut en recevoir quatre si le canal fonctionne. Question qui débloque :
   « à quel moment sais-tu combien il y a de défauts ? ».
3. **La panne qui arrête tout.** Sortir de la boucle au premier défaut, c'est ignorer les
   organes suivants — un auto-test partiel rassure à tort.

## Le cas limite, qui n'est pas un bonus

La liaison radio est **à la fois** un organe testé et le canal du message. Si elle tombe, le
message est calculé correctement et ne part jamais : le système est en panne **et** muet. Le
remède ne s'écrit pas dans la boucle — c'est le gardien qui doit s'inquiéter de *l'absence* de
message. La classe découvre là que tout système d'alerte doit prouver qu'il est vivant.

## Évaluation

Conformément à la **règle d'or n°28**, la compétence se prouve **en situation** : la preuve
retenue est l'algorigramme conçu par l'élève avant toute référence, puis éprouvé sur deux jeux
d'essai qu'il choisit. Le QCM de 30 questions est un **entraînement**, jamais la mesure.

Indicateurs de réussite :

- le compteur est initialisé **avant** la boucle ;
- la boucle couvre les quatre organes et ne s'interrompt pas au premier défaut ;
- la décision est **unique** et postérieure à la boucle ;
- le message nomme les organes en défaut ;
- l'élève sait dire ce que son test **ne prouve pas**.

**Billet de sortie** (28/11/2026, n°330), en fin de séance 3 : les cinq fenêtres de la salle informatique, un
besoin neuf. Question 1 : écrire l'algorithme (boucle, compteur, liste) — on regarde que le compteur et la liste
naissent avant la boucle, que le test est dedans et que la décision du message vient après. Question 2 : dérouler à
la main pour deux fenêtres ouvertes, puis un second essai sans panne — on regarde que le compteur ne redescend pas.
La séance 3 tient en 55 minutes : reprise 3, activité 5 environ 28, billet environ 12, puis le bilan.

**Questions sur document** (n°345, revu le 22/12/2026) : cinq questions se lisent sur « Le programme de l'auto-test »
(q7, q17, q18, q19, q22) et une sur l'algorigramme sans repère écrit (q11) ; le QCM en a six illustrées.

## Socle et CRCN

**Socle** : D1.3 (langages scientifiques et techniques), D2 (méthodes et outils pour
apprendre), D4 (systèmes naturels et techniques).

**CRCN réellement travaillé par l'activité** — et non collectionné en étiquettes (règle n°7) :

- **3.4 Programmer**, niveau 3 : l'élève écrit un algorithme comportant une boucle et une
  condition, l'éprouve sur des jeux d'essai et corrige à partir du résultat observé ;
- **2.3 Collaborer**, niveau 2 : la relecture de l'algorigramme par un camarade si possible, en séance 1,
  est une étape obligatoire du parcours, pas un ajout décoratif.

## Différenciation

- **Mode essentiel** (n°29) : masque référentiel, corrections et compléments, à tout moment.
- **Versions étayées** (n°31) : les cinq productions écrites existent en phrases à compléter,
  à exigence scientifique identique.
- **Bandeau de tâches** (n°30) : libellés écrits à la main, séance par séance.
- **Billet d'entrée sans note** (n°26) : il oriente, il ne sanctionne pas — et la page le dit.
- **Pour les plus rapides** : ajouter un cinquième organe sans réécrire la boucle ; proposer
  une fréquence d'auto-test et la justifier ; concevoir le journal des auto-tests.

## Matériel

Aucun. L'atelier se mène sur la page, hors ligne, sans compte et sans envoi de données. Le
banc d'essai est intégré à la séquence. Le papier et le crayon restent l'outil de la séance 1 :
l'algorigramme se conçoit à la main.

<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->

## Report LSU — activité → repère → maîtrise attendue

Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).

| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |
|---|---|---|---|---|
| 3e_C6.2 | Act. 1 ; Act. 2 ; Act. 3 ; Act. 4 ; Act. 5 | 3 réponses + orientation automatique ; Classement de 4 informations et nombre d'organes ; Message classé en sortie | critères de l'atelier, sous le tableau | q1, q2, q3, q4, q5, q9, q11, q12 |

Cette séquence est un atelier : ses activités ne portent pas de numéro dans la page. Ses critères de réussite, dans l'ordre de la page (la maîtrise attendue pour les repères ci-dessus) :

- **🔎 Activité 1 — De quoi l'auto-test a-t-il besoin ? (~15 min)** — je sais dire, pour chaque information, si mon algorithme la reçoit ou la produit.
- **✏️ Activité 2 — CONCEVOIR l'algorigramme, avant toute référence (~28 min)** — mon algorigramme contient un compteur bien placé, une boucle sur les organes, un test par organe et une décision finale. Aucune flèche ne mène nulle part.
- **⌨️ Activité 3 — Écrire l'algorithme, instruction par instruction (~26 min)** — mes huit instructions sont dans l'ordre, et j'ai écrit celle qui manquait.
- **🧪 Activité 4 — Le banc d'essai : l’auto-test face à la panne (~22 min)** — j'ai lancé le banc au moins deux fois : une fois sans panne, une fois avec au moins deux pannes. Je sais lire le journal produit.
- **🔬 Activité 5 — Les cas limites, et le message qu'un humain doit comprendre (~28 min)** — je sais dérouler mon algorithme à la main, nommer la défaillance silencieuse, et rédiger un message qu'un non-technicien peut utiliser.

<!-- report-lsu : fin -->
