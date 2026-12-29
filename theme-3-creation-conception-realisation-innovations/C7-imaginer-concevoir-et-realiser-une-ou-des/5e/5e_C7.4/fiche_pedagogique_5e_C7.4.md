# Fiche pédagogique — 5e_C7.4 « L'indicateur du hall »

> **Choisir une source d'énergie parmi plusieurs proposées et une forme d'énergie possible.**
> Programme 2024 · cycle 4 · thème 3 · socle D1.3 · D4 · D5

| | |
|---|---|
| **Niveau** | 5e |
| **Code principal** | 5e_C7.4 — 20 questions de QCM |
| **Code d'appui** | 5e_C3.1 — *Repérer pour un OST les matériaux, les sources et les formes d'énergies, le traitement de l'information.* — 10 questions |
| **Durée** | 2 séances de 55 min — 95 min d'activités obligatoires |
| **Matériel** | un navigateur, hors ligne. Aucune installation, aucun compte. |
| **Version A** | montage réel + multimètre en série ; les mesures remplacent alors le banc |

---

## 1. Le pari didactique

Le verbe du code est **choisir parmi plusieurs sources proposées**. Le piège que
la séquence installe est le meilleur outil pour l'évaluer : **le panneau solaire suffit sur le
papier** — 3,7 Wh récoltés pour 2,78 consommés — **et ne marche pas**, parce qu'il n'y a pas
de soleil dans un hall.

L'élève qui décide au seul vu du banc se trompe. L'élève qui a compris que le lieu fait partie
du choix ne se trompe pas. Le REFAIRE ferme la démonstration : le même objet, posé sur le portail
à vélos, retrouve le panneau — **sans qu'un seul chiffre change**.


## 2. Déroulé

| # | Activité | Durée | Réponses attendues | Verrou expérientiel |
|---|---|---|---|---|
| 0 | FAIRE d'abord : brancher les cinq sources | ~15 min | 2 | srcAll |
| 1 | D'où vient l'énergie, et sous quelle forme | ~20 min | 6 | — |
| 2 | Relever ce que chaque source donne vraiment | ~20 min | 5 | srcAll |
| 3 | Choisir, et le dire | ~20 min | 4 | — |
| 4 | Ce que le banc ne compte pas | ~10 min | 4 | — |
| — | REFAIRE | ~10 min | 1 | — |

## 3. Ce que le montage consomme

| Ce qui consomme | Courant | Par jour | Énergie | Part |
|---|---|---|---|---|
| Carte Arduino UNO | 45 mA | 10 h | 2,250 Wh | 81,1 % |
| DEL indicatrice | 10 mA | 10 h | 0,500 Wh | 18,0 % |
| Capteur de présence du sac | 0,5 mA | 10 h | 0,025 Wh | 0,9 % |
| **Total** | | | **2,78 Wh** | 100 % |

## 4. Ce que les sources donnent

| Source | Énergie disponible | Face à 2,78 Wh/jour |
|---|---|---|
| Pile 9 V alcaline | 2,8 Wh | ≈ 10 h, une journée de classe |
| 4 piles AA alcalines | 12,5 Wh | 4,5 jours |
| Accu Li-ion 18650 rechargeable | 9,4 Wh | 3,4 jours |
| Secteur — adaptateur USB scellé | illimitée | tant qu'il y a du réseau |
| Panneau solaire 1 W crête + accu | 3,7 Wh/jour | suffit (un tiers de marge) |

Tout est recalculé par [`energie.py`](energie.py), livré dans le dossier. Le rendement d'un
régulateur linéaire y vaut V<sub>sortie</sub> ÷ V<sub>entrée</sub> — c'est de la physique, pas
un réglage : il dissipe la différence en chaleur. Mission à Brooklyn, données comparatives historiques inchangées ; aucune irradiation new-yorkaise n’est affirmée. Ensoleillement retenu pour la Martinique :
5,3 heures équivalent plein soleil par jour, avec 30 % de pertes de chaîne.

## 5. Sécurité

Très basse tension **5 V** partout. Le « secteur » de la liste est un **adaptateur USB fermé** :
on ne l'ouvre pas, on ne le modifie pas, on ne coupe pas son câble. Côté élève, il n'y a que du
5 V. Piles et accus : jamais de court-circuit, jamais percés, jamais chauffés ; bac de collecte
en fin de vie.

## 6. Différenciation

* **🅰 avec le matériel** — montage réel, multimètre en série. Les valeurs mesurées remplacent
  celles du banc, et ce sont elles qui font foi.
* **🅱 avec le banc de la page** — hors ligne, sans installation. Seule voie qui permette
  d'éteindre un consommateur pour voir ce qu'il pesait.
* **🅲 sans écran** — les tableaux s'impriment, toutes les valeurs sont dans les corrections.

## 7. Ce que ce lot ne fait pas

* **Aucune mesure réelle.** Les courants sont des valeurs constructeur usuelles, les capacités des ordres de grandeur du commerce. La version 🅰 (multimètre en série) remplace ces valeurs par des mesures, et ce sont elles qui font foi.
* **Le banc ignore l'éclairement intérieur.** Il compte l'ensoleillement extérieur de la Martinique. C'est exactement ce qui rend l'activité 3 intéressante — mais un élève qui lit vite peut croire le panneau bon partout, et il faut le reprendre.
* **Le vieillissement n'est pas modélisé.** Une pile alcaline stockée deux ans a déjà perdu une partie de sa charge.

## 8. Prolongements


  **🔋 Défi pile :** une pile 9 V coûte 3,50 € et tient une journée de classe (une dizaine d'heures). Combien coûterait une année
  scolaire d'indicateur alimenté ainsi ? Compare au prix de l'adaptateur, une fois pour toutes.
  **☀ Défi Martinique :** le banc compte 5,3 heures d'équivalent plein soleil par jour, en
  moyenne annuelle. Cherche ce que devient ce chiffre en saison des pluies, et dis ce que ça
  change pour le panneau du portail.
  **🔦 Défi dynamo :** une sixième source existe et n'était pas dans la liste : la dynamo,
  qui transforme un mouvement en électricité. Où faudrait-il installer l'indicateur pour qu'elle
  soit un bon choix ?


## 9. La skill `arduino-grove-college`, et ce qui est sans objet ici

Cette skill impose **20 éléments** à toute séquence mettant en jeu une carte, un capteur ou un
actionneur. Ce lot met bien une carte en jeu — mais **rien n'y est programmé** : on choisit une
source d'énergie, on ne code pas. Plutôt que d'ignorer la skill en silence, voici la lecture
retenue, ligne par ligne.

| Élément de la skill | Ici |
|---|---|
| Rôle de chaque composant | **tenu** — chaque ligne du banc nomme le composant et son courant |
| Chaîne d'énergie | **tenue** — c'est l'objet même de la séquence |
| Versions A / B / C étiquetées | **tenues** — matériel réel, banc de la page, sans écran |
| Solution sans matériel | **tenue** — la version 🅲 se fait entièrement sur papier |
| Sécurité TBT, EPI, gestes interdits, arrêt | **tenue** — encadré dédié, jamais de secteur manipulé |
| QCM | **tenu** — 30 questions, 90 réfutations |
| Grille d'évaluation | **tenue** — repères LSU dans la synthèse professeur |
| Approfondissement | **tenu** — trois défis bonus |
| Photo / SVG du matériel | **partiel** — le banc figure les consommateurs, pas les modules |
| Tableau des broches, niveaux logiques, type des signaux | **sans objet** — aucun câblage n'est demandé |
| Algorithme, algorigramme, programme par blocs, C++ ligne par ligne | **sans objet** — rien n'est programmé |
| Moniteur série, test progressif, dépannage | **sans objet** — il n'y a pas de programme à mettre au point |
| Chaîne d'information | **sans objet** — la séquence porte sur la chaîne d'énergie |

Autrement dit : **les éléments matériels et de sécurité sont tenus, les éléments de programmation
sont sans objet.** Cette liste est écrite ici pour qu'on puisse la contester — pas pour clore le
sujet.

## 10. Fichiers du lot

```
5e_C7.4/
├── sequence_5e_C7.4_indicateur-du-hall.html
├── qcm_5e_C7.4_indicateur-du-hall.html
├── lexique_5e_C7.4.html
├── synthese_eleve_5e_C7.4.html
├── synthese_professeur_5e_C7.4.html
├── fiche_pedagogique_5e_C7.4.md
├── matrice_couverture_5e_C7.4.csv
├── rapport_tests_5e_C7.4.md
├── tests_5e_C7.4_sequence.mjs · tests_5e_C7.4_qcm.mjs · reponses_5e_C7.4.json
└── energie.py
```

## 11. Découpage en séances à onglets (04/11/2026, vague n°311, sur le modèle du pilote 4e_C8.1)

| Séance | Question directrice | Contenu | Temps |
|---|---|---|---|
| 1 — Brancher, puis nommer | Que donne chacune des cinq sources à l'indicateur, et sous quelle forme l'énergie y entre-t-elle ? | Ouverture (avant de commencer, situation, problématique et idée de départ, sécurité, trois façons, billet), activités 0 et 1 | ouverture + 15 + 20 min |
| 2 — Relever, choisir, refaire | Quelle source choisir pour le hall, chiffre à l'appui, et qu'est-ce que le banc ne compte pas ? | Activités 2, 3 et 4, billet de sortie, synthèse, Bonus (un corrigé replié par défi), bilan (« Je me positionne » sur 5e_C7.4 et 5e_C3.1), renvoi au QCM | 20 + 20 + 10 + 5 min + clôture ; réinvestissement (10 min) à la maison |

La séance 2 est la plus chargée : depuis le 27/11/2026, le réinvestissement (10 min) passe à la maison — ou en classe
s'il reste du temps — et le billet de sortie (5 min) ferme la séance, qui tient en 55 min. C'est le découpage que donnent les durées
écrites sur les activités ; l'activité 2 ne tient pas dans la séance 1 avec l'ouverture. Dès la séance 2, l'ouverture — dont
l'encadré Sécurité — est repliée dans le volet « 📖 Rappel » ; l'en-tête de la séance 2 rappelle la très basse tension et renvoie
au volet. Le banc d'énergie sert aux deux séances : un seul exemplaire, rangé dans la séance ouverte, sous son en-tête.

## 12. Le billet de sortie et les documents du QCM (27/11/2026, règles d'or n°330 et n°345)

**Billet de sortie**, en fin de séance 2, juste avant le Bonus (environ 5 min, seul et sans aide). Un objet que la
séquence n'a pas étudié : **l'afficheur des scores du plateau sportif**, dehors, loin de toute prise (3 Wh par jour).
- Question 1 (5e_C7.4) : les 4 piles AA ou le panneau et son accumulateur. On regarde l'autonomie des piles calculée
  (12,5 ÷ 3, environ 4 jours), la récolte du panneau comparée à la consommation (3,7 pour 3), et le lieu.
- Question 2 (5e_C3.1) : la chaîne d'énergie, rayonnement → électrique → chimique dans l'accumulateur → lumineuse. On
  regarde trois formes nommées, dans l'ordre, et la forme chimique dans l'accumulateur.
Les 12,5 Wh et les 3,7 Wh sont ceux de `energie.py` (4 piles AA ; panneau 1 W crête en Martinique).

**QCM** : sept questions sur trente se lisent sur un document dessiné pour le téléphone (q4, q5, q7, q8, q9, q11,
q12), calculé par `documents_qcm.py` depuis `energie.py` — « Ce que consomme l'indicateur du hall » (courant, durée,
énergie de chaque composant ; total 2,78 Wh) et « Cinq sources pour l'indicateur » (énergie stockée, rendement,
énergie utile ; le secteur et le panneau). La q4 avait un leurre que personne ne choisit (« sa couleur et sa taille ») :
il devient « sa tension seule, puisque tout est sous 5 V », une vraie lecture fausse du relevé.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 4 (ce que le banc ne compte pas) passe de 10 à 7 minutes. Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
