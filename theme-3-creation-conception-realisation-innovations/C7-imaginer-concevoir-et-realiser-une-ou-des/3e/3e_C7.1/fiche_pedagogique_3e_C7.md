# Fiche pédagogique — 3e Capteur de confort scolaire (NY)

**Codes** : 3e_C7.1 (COMPLET) · 3e_C8.1 (COUVERT) · 3e_C7.2 (ENSEIGNÉ en séances 3 et 4 ; évalué par le QCM de 3e_C7.6)  
**Ancrage** : New York — îlot de chaleur / salle scolaire  
**Durée** : 4 × 55 min sur la page de la séquence (170 min d'activités annoncées depuis le 10/12/2026 : l'activité 6b, « Élaborer le planning du capteur », 25 min en séance 3) ; le projet se prolonge par le TP « Le boîtier étanche » et l'atelier de planification (une séance)  
**Socle** : D2 · D4 · D5

## Déroulé en quatre séances (trois du 24/10 au 14/11/2026, quatre depuis le 15/11/2026)

| Séance | Activités | Minutes annoncées |
|---|---|---|
| 1 — Faire, concevoir, valider | activité 0 (simulateur, 10) · activité 1 (concevoir, 20) · activité 2 (valider par des essais, 25) | 55 / 55 |
| 2 — L'algorigramme, puis le code | gestes Vittascience · activité 3 (algorigramme, code, mise au point, 30) · REFAIRE (15) | 45 / 55 |
| 3 — Contrôler le FAST | activité 6 (contrôler un FAST, 13) ; le reste : finir la séance 2 | 13 / 55 |
| 4 — Proposer, puis représenter | activité 7 (trois croquis, puis choisir la représentation, 25) · synthèse · la suite du projet (TP « Le boîtier étanche », atelier de planification) · Bonus facultatif · bilan (7) · renvoi au QCM | 32 / 55 |

La page a un onglet par séance (depuis le 04/11/2026) : chaque séance s'ouvre par un en-tête « 🗓 Séance N », et se ferme
par un bouton vers la suivante. La clôture (synthèse → la suite du projet → Bonus → bilan → QCM) vient à la séance 4.

**Pourquoi une séance 4** (révision du 15/11/2026, décision de Pascal). La séance 3 donnait 3 147 mots à lire (26 minutes
de lecture seule pour 55 minutes) : les deux exercices d'atelier, la synthèse, le Bonus, le bilan, puis deux cartes
**après** le bilan, contre la n°301. L'activité 7 et la clôture passent en séance 4, déplacées sans être réécrites ; les
deux cartes de la suite du projet remontent avant le Bonus. La séance 3 est courte : de la marge pour finir la séance 2,
la plus longue à lire.

**Pourquoi une séance 3.** Demande du professeur (24/10/2026) : aucune des deux séances n'avait le temps d'accueillir un
exercice des ateliers des représentations (séance 1 pleine, séance 2 à 45 min pour des exercices de 12 à 13 min). La
séance 3 est faite de trois exercices des ateliers, au service de 3e_C7.2 : « Trouver les erreurs d'un FAST » (atelier
FAST, 3e), « Trois croquis rapides pour fixer la sirène » et « Du croquis au schéma ou à la modélisation » (atelier croquis,
3e). Ils portent sur la **station d'alerte cyclonique**, système voisin du capteur (mesurer → comparer à un seuil →
prévenir) ; l'introduction de chaque bloc le dit, et l'« À retenir » de chaque activité ramène au capteur de confort. Les
exercices gardent leur clé de sauvegarde d'atelier (`rep_fast_3e_e6`, `rep_croquis_3e_e4`, `rep_croquis_3e_e6`) : le
travail fait ici se retrouve dans l'atelier et dans le cahier de 3e. Les vérificateurs des activités 6 et 7 exigent leur
réussite.

**Bilan complété** : retour à l'hypothèse de départ, une question sur la démarche (« où as-tu hésité… »), « Je me
positionne » sur 3e_C7.1, 3e_C8.1 et 3e_C7.2 (boutons radio) ; le Bonus a désormais son corrigé replié.

## CRCN règle 7

| Compétence | Niveau | Repère (verbatim orienté PIX/CRCN) | Action observable | Trace |
|---|---|---|---|---|
| 3.4 Programmer | 2–3 | Réaliser / mettre au point un programme simple | Pseudo-code SI + correction hystérésis | Texte algo + tests |
| 1.3 Traiter des données | 2 | Saisir et exploiter des données | 4 lignes de protocole | Tableau renseigné |
| 5.1 Résoudre des problèmes techniques | 2 | Résoudre un dysfonctionnement simple | Cause + test discriminant | Fiche diagnostic |

## Versions B/C
B simulation · C papier.

La version 🅰 (maquette TBT) a été **retirée le 05/10/2026** : l'éditeur Python ne pilote aucune carte. Elle pourra revenir avec la future version carte réelle, en interface Arduino (voir `JOURNAL_DES_DECISIONS.md`).

## Sécurité
TBT uniquement.

## Harmonisation du 26 août 2026

Dispositifs communs du dépôt installés — billet d'entrée hors progression, mode essentiel,
tableau de bord des six activités, versions étayées, durées à la convention, sélecteur de
parcours 🅱/🅲 réellement agissant, barre de progression reliée aux validations.
Contrôle mécanisé : **quatre manquements → zéro**. Suite committée : **37 tests, tous verts**
(`node tests_3e_C7.mjs .`).

**Le QCM avait ses 26 bonnes réponses toutes en position B** : cliquer la deuxième
proposition à chaque question donnait 26/26 sans rien savoir. Elles sont redistribuées sur
les quatre positions (outil `repartir_qcm.mjs`, dans `4e/4e_C7.1/`). Le QCM reste de la
génération ancienne — 26 questions, sans réfutation par distracteur : la mise à niveau au
standard des lots C9 n'est pas faite, et c'est dit plutôt que sous-entendu.

## Les séances passent à onglets (04/11/2026, vague de la règle d'or n°311)

Le découpage en séances de 55 min ne change pas (activités 0, 1 et 2 | gestes de Vittascience, activité 3 et REFAIRE | activités 6 et 7, puis la clôture) : chaque en-tête « 🗓 Séance N » devient la tête de son onglet, chaque bouton de fin de séance ouvre la suivante, et l'onglet en cours est mémorisé. L'ouverture (étiquettes, « Avant de commencer », situation, problématique, hypothèse, billet d'entrée, contrat, « Deux façons ») est complète à la séance 1 et repliée dans le volet « 📖 Rappel » dès la séance 2, jamais supprimée. Sans JavaScript, la page reste d'un seul tenant.

Restent visibles à chaque séance : le titre, la mission (le sous-titre devient « 🎯 Ta mission : … », comme au pilote), l'identité, la barre d'outils, le sélecteur de parcours et ses deux notes, la progression et « 🗺 Où j'en suis ». Celui-ci est ouvert à la séance 1 et replié dès la séance 2 derrière une ligne qui garde le compte (« 2 / 8 activités validées ») ; un clic le rouvre. Le simulateur thermique ne sert qu'à la séance 1 : il reste dans son activité. L'enveloppe de carte qui réunissait barre d'outils, billet et tableau de bord est dissoute ; le billet, le contrat et « Deux façons » suivent l'hypothèse, dans l'ordre du squelette.

Clôture : rien à rédiger (Bonus corrigé, bilan complet) ; le bilan relit désormais l'hypothèse écrite au début, comme au pilote. « Je me positionne » garde son échelle (« Je ne sais pas encore le faire » … « Je sais l'expliquer à quelqu'un »), qui n'est pas celle du livret.

## Le billet de sortie et le document neuf du QCM (27/11/2026, règles d'or n°330 et n°345)

**Billet de sortie**, en séance 4, juste avant le Bonus (environ 5 min, seul et sans aide ; la séance annonçait déjà
l'activité 7, la synthèse et le bilan en 55 minutes). Un objet que la séquence n'a pas étudié : **le détecteur de bruit
de la cantine**, voyant allumé au-delà de 80 dB.
- Question 1 (3e_C7.1) : élaborer le processus — au moins quatre tâches, dans l'ordre, avec une durée. On regarde des
  tâches écrites par l'élève, dans un ordre où chacune a ce qu'elle attend, chacune avec sa durée.
- Question 2 (3e_C8.1) : un protocole de trois essais au simulateur. On regarde chaque attendu écrit avant l'essai, et
  le cas frontière à 80 dB.

**QCM** : sept questions sur trente se lisent sur un document (trois l'étaient déjà). Le document neuf, « Le protocole
d'essai du capteur », est LU dans la séquence par `documents_qcm.py` (le tableau des quatre scénarios de l'activité 2 et
la règle « strictement supérieure à 28 °C ») ; il sert aux q13, q14, q15 et q16. La q1 demandait « En 5e on suit, en 4e
on organise. Qu'attend-on de toi en 3e ? » : elle évaluait la connaissance du programme et supposait les deux années
précédentes faites avec nous (n°304) ; elle demande maintenant ce qu'on attend quand personne ne donne la liste des
tâches. La q14 disait « le tableau de l'activité 2 » : elle le montre.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2, 3 et 4 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Les séances 2 à 4 comptent 45, 13 et 37 minutes d'activité : les 3 minutes de la reprise y tiennent, aucune durée ne change.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
