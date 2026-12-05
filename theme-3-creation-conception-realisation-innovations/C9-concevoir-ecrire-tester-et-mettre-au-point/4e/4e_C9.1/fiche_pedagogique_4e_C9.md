# Fiche pédagogique — 4e_C9 « Le jardin connecté se programme »

**Objet-fil** : le jardin connecté du collège (suite de C7 — concevoir le support — et C8 — le valider)
**Codes** : 4e_C9.1 · 4e_C9.2 · 4e_C9.3
**Durée** : 4 séances de 55 min (depuis le 05/12/2026) — **169 min d'activités annoncées** pour 220 disponibles, plus trois reprises de 3 min et le billet de sortie de 5 min — S1 25 + 25 · S2 3 + 30 + 22 · S3 3 + 12 (enquête) + 30 · S4 3 + 5 (essai prédit) + 20 + 5 (billet), soit 50 · 55 · 45 · 33 min ; la séance 4 garde une vingtaine de minutes pour le bilan, le QCM d'entraînement et le Bonus.

**Pourquoi quatre séances** (05/12/2026, « Oui » de Pascal, pilote de la densité de lecture n°377) : la séance 2 annonçait 64 min avec l'enquête et 2 696 mots visibles ; replier ne suffisait pas. L'enquête, facultative depuis le 19/11 faute de temps, ouvre maintenant la séance 3 en classe et compte dans la progression (7 activités) ; « À 40 % », l'activité 6 et la clôture forment la séance 4. Le classeur de progression de 4e compte une séance de plus pour 4e_C9.

Historique : le 22/11/2026 (audit #867, n°23), l'activité 6 passe de 25 à 20 min : l'activité 1 était passée de 20 à 25 min le 19/11 (les deux chaînes bâties par l'élève) sans reprise ailleurs, et les séances 2 et 3 n'avaient plus une minute de service. Le programme du lampadaire reprend la structure que l'activité 5 vient de construire : c'est un transfert, pas une découverte.
**Socle évalué** : D1.3 · D2 · D4 — *D5 est du contexte, non évalué (règle n°126)*
**CRCN** : 3.4 (programmer, niveaux 2-3) · 1.3 (traiter des données, niveau 2)

---

## 1. Ce que dit le référentiel — au mot près

| Code | Formulation officielle | Verbe | Où |
|---|---|---|---|
| **4e_C9.1** | Modifier un algorithme permettant de répondre au besoin ou au problème posé. | **modifier** | Act. 2 (ajout de la plage horaire) · Act. 5 (correction par hystérésis) |
| **4e_C9.2** | Traduire un algorithme permettant de répondre à un besoin ou à un problème simple en un programme. | **traduire** | Act. 3 (algorigramme → blocs → Python) |
| **4e_C9.3** | Réaliser et mettre au point un programme commandant un système réel incluant éventuellement une interaction entre un humain et une machine. | **réaliser · mettre au point** | Act. 4, 5 et 6 |

> **Correction d'une erreur héritée.** La version précédente annonçait « concevoir »
> pour C9.1 et « réinvestir » pour C9.3. Ce ne sont pas les verbes du programme —
> et « concevoir » est un verbe de 3e. La séquence a été remise en face des bons
> codes (règles d'or n°105 et n°106), ce qui a d'ailleurs simplifié le découpage :
> chaque activité tombe naturellement sur un verbe.

**Ce que « modifier » impose en classe** : on ne demande jamais la page blanche en
4e. L'algorithme d'arrosage est **fourni** à l'activité 2, amputé de la plage
horaire ; l'élève doit trouver **où** intervenir. Beaucoup préfèrent tout
réécrire — c'est précisément le réflexe à corriger.

---

## 2. Intention et fil conducteur

Faire vivre les quatre gestes — concevoir, écrire, tester, mettre au point — sur
un objet dont l'élève connaît déjà le support, et faire découvrir que **le plus
long n'est pas d'écrire**.

Le pivot de la séquence est l'activité 5 : la pompe s'affole (elle s'allume et s'éteint sans arrêt), et **il n'y a aucun
bug**. Chaque décision du programme est juste ; c'est la règle qui est mal
choisie. Cette idée — *un programme peut être juste et inutilisable* — est ce qui
reste quand tout le reste est oublié.

---

## 3. Déroulé

| Séance | Activité | Durée | Production |
|---|---|---|---|
| **1** — Comprendre et dessiner | 1. Les deux chaînes et le relais | 25 min | Les deux chaînes **bâties dans le schéma** (six fonctions, puis ce qui circule sur les sept flèches) + deux réponses sur le relais + justification écrite sur « l'heure est une entrée » |
| | 2. De la règle à l'algorigramme | 25 min | Numéros des 5 blocs, les deux chemins après le losange + pseudo-code **modifié** |
| **2** — Écrire et tester | 3. Écrire et exécuter | 30 min | Programme enregistré + journal chiffré |
| | 4. Le jeu d'essais | 25 min | Tableau à 6 essais, ATTENDU rempli **avant**, OBSERVÉ lu sur l'écran du banc (les six essais réellement exécutés, 250 % compris) |
| **3** — Enquêter et mettre au point | Enquête. « POMPE ON… et l'eau ne coule pas » (en classe depuis le 05/12/2026) | 12 min ; elle compte dans la progression | Le maillon en panne de trois jardins (ALIMENTER, DISTRIBUER, le circuit d'eau) + une vérification écrite |
| | 5. La pompe qui s'affole | 30 min | Diagnostic + programme à trois cas, construit et exécuté dans l'atelier du programme + démonstration sur le même tremblement |
| **4** — Vérifier et réinvestir | Essai prédit « À 40 %, la pompe est-elle allumée ou éteinte ? » | 5 min | La prévision écrite avant l'essai, puis l'essai |
| | 6. Le lampadaire | 20 min | Les deux chaînes du lampadaire (cinq étiquettes, seul, 2 à 3 min) + programme écrit **sans squelette** + justification chiffrée |

---

## 4. Le banc d'essai — le cœur du dispositif

Intégré à la page, **fonctionne hors connexion**, trace les manipulations.
Curseurs d'humidité et d'heure, sélecteur de règle (un seuil / deux seuils),
compteur de basculements, bouton « faire trembler la mesure ».

**La démonstration décisive tient en trente secondes** : mode UN seuil, on fait
trembler → le compteur monte à 6 ou 8. Mode DEUX seuils, on remet à zéro, **même
tremblement** → 0 ou 1. La mesure n'a pas changé d'un point ; c'est la règle qui a
changé.

> Le tremblement est une suite de valeurs **figée dans le code**, pas un tirage au
> hasard : c'est ce qui rend la comparaison honnête et reproductible d'un poste à
> l'autre.

**Six verrous expérientiels** : humidité variée · essai hors plage horaire ·
frontières 39 et 40 · les six essais du tableau de l'activité 4 · pompe affolée · pompe calmée.
Le champ « valeur exacte » accepte une valeur hors de 0–100 (250 : le capteur débranché de l'essai 6). Les activités
3, 4 et 5 **refusent** de se valider sans eux. Depuis le 31/10/2026, les deux derniers
se cochent dans **l'atelier du programme** de l'activité 5 (sous l'animation) : il exécute
le programme que l'élève a construit en blocs, sur le même tremblement que le banc, puis sur
une « vraie matinée » figée — et le vérificateur juge le programme par cette exécution.

---

## 5. Les deux parcours

| Version | Ce qu'il faut | Ce qu'on y fait |
|---|---|---|
| **🅱 Simulation** | une connexion (éditeur Vittascience) | Écriture réelle du programme + banc d'essai |
| **🅲 Sans matériel** | rien | Banc d'essai + traces fournies — **mêmes validations** |

Le sélecteur de parcours, en haut de page, masque ce qui ne concerne pas l'élève
sans retirer aucune question (règle n°122).

La version 🅰 « Matériel réel » (montage et téléversement) a été **retirée le 05/10/2026** : l'éditeur Python ne pilote aucune carte. Elle pourra revenir avec la future version carte réelle, en interface Arduino (voir `JOURNAL_DES_DECISIONS.md`).
Aucun matériel n'est monté dans cette séquence : le relais s'étudie sur le schéma (activité 1).

---

## 6. Les trois obstacles à anticiper

| Obstacle | Ce qu'on observe | Remédiation |
|---|---|---|
| **« Entre 6 et 10 »** | L'élève écrit `6 < heure < 10` d'un trait, comme en maths | Faire dire à voix haute : « il est **au moins** 6 h **et au plus** 10 h ». Deux affirmations, deux tests. |
| **ET / OU** | Le programme tourne sans erreur et arrose n'importe quand | Le banc, en une manipulation : sol à 90 %, 8 h. Avec OU, la pompe s'allume. Il faut le **voir**. |
| **« Cherchons le bug »** | Vingt minutes à relire un code correct | C'est le moment pédagogique : laisser chercher un peu, puis demander « et si aucune ligne n'était fausse ? ». La question 2 de l'act. 5 y amène. |

---

## 7. Évaluation — ce qui fait trace

- **Act. 2** : le pseudo-code modifié — on évalue **l'endroit** de l'intervention
  autant que le résultat (4e_C9.1) ;
- **Act. 3** : le programme enregistré + le journal chiffré (4e_C9.2, D1.3) ;
- **Act. 4** : le tableau d'essais, colonne ATTENDU remplie **avant** — c'est le
  seul indicateur fiable de la compétence « tester » ;
- **Act. 5** : le diagnostic écrit et le programme à trois cas (4e_C9.3) ;
- **Act. 6** : le lampadaire **sans squelette** et la justification chiffrée de
  l'écart entre les seuils — c'est elle qui distingue la copie du transfert.

Le **QCM** (30 questions, 10 par code, 6 illustrées, réfutation de chaque
distracteur) donne un bilan par compétence ; il sert d'entraînement autonome, pas
d'évaluation sommative.
Deux questions (q9, q21) se lisent sur « La règle et ses six essais », un document dessiné pour le téléphone et lu
dans la séquence par `documents_qcm.py` (n°345, 27/11/2026) ; la q1 ne parle plus du « programme officiel de 4e ».

Le **billet de sortie** (27/11/2026, n°330), en fin de séance 4 (séance 3 avant le 05/12/2026), environ 5 minutes, seul et sans aide : le ventilateur
de la salle informatique, un objet neuf. Question 1 (4e_C9.1) : ajouter la plage des heures de cours — on regarde que
l'heure entre dans le SI existant, avec un ET et les deux bornes comprises. Question 2 (4e_C9.3) : corriger le
ventilateur qui s'affole, et deux essais qui le prouvent — on regarde les deux seuils et la bande morte, et des essais
choisis dedans et au-delà, l'attendu écrit avant. La séance 3 passe de 50 à 55 minutes d'activités.

---

## 8. Amont et aval

**Amont** — 5e : l'élève avait **testé et modifié** un programme fourni (la boîte
étiquetée). 4e, C7 et C8 : le support de capteur a été conçu puis validé.

**Aval** — 3e : les mêmes gestes se disent **écrire** et **concevoir**, et le
protocole de test devient une **recette** avec procès-verbal (lot 3e_C9.2 +
3e_C8.3, la station d'alerte cyclonique). Les deux lots forment d'ailleurs une
paire sur la chaîne d'énergie : la flèche d'ORDRE arrive toujours sur **DISTRIBUER**,
mais ici DISTRIBUER est un **relais** (la pompe est trop gourmande) ; là-bas, c'est la
**broche de la carte** (la sortie n'est qu'un voyant). C'est en les comparant que la
règle devient visible.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2, 3 et 4 (la séance 4 depuis le 05/12/2026 : « Que prouve l'écran ? », « Pourquoi essayer aussi H = 40 pile ? ») : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité « Tester » passe de 25 à 22 minutes ; la séance 3 garde la place des 3 minutes. La consigne de la reprise prend sa propre classe, pour que le banc lise la consigne de l'activité 3 sans la confondre. Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
