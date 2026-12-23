# Fiche pédagogique — 4e_C7.8 « Le jardin publie sa mesure »

> **Interfacer un objet technique avec un réseau.**
> Programme 2024 · cycle 4 · thème 3 · socle D1.3 · D2 · D4 · D5

| | |
|---|---|
| **Niveau** | 4e |
| **Code principal** | 4e_C7.8 — 20 questions de QCM |
| **Code d'appui** | 4e_C1.4 — *Identifier et appliquer les règles pour un usage raisonné des objets communicants et des environnements numériques (propriété intellectuelle, identité numérique, témoins de connexion, géolocalisation).* — 10 questions |
| **Durée** | 2 séances de 55 min — 95 min d'activités obligatoires |
| **Matériel** | un navigateur, hors ligne. Aucune installation, aucun compte. |
| **Version A** | deux cartes réelles + moniteur série ; les trames observées font alors foi |

---

## 1. Le pari didactique

Le verbe du code est **interfacer**, et le piège de la séance est là : l'adressage
est déjà fait. Le jardin a une adresse IP fixe depuis l'atelier SOS serre, il est joignable, et
il ne dit rien. **Un objet branché n'est pas un objet qui communique.**

Le geste qui porte la séance est le bouton **✂ Couper le lien**. Un élève qui a composé un
message parfait mais n'a pas décidé ce que l'objet fait hors ligne n'a pas fini le travail — et
la page le lui montre plutôt que de le lui dire.

**Le moment le plus réussi du lot** est l'apparition différée du champ `t` :
coché à l'activité 1 sans qu'on voie bien pourquoi (le récepteur sait quand il reçoit, non ?),
il trouve sa raison d'être deux activités plus tard, quand douze mesures libérées d'un coup
seraient toutes datées de la même minute.


## 2. Déroulé

| # | Activité | Durée | Réponses attendues | Verrou expérientiel |
|---|---|---|---|---|
| 0 | FAIRE d'abord : composer un message | ~20 min | 3 | msgEssaye |
| 1 | Composer le message qui suffit | ~20 min | 5 | msgOk |
| 2 | Qui prend l'initiative, et à quel rythme | ~15 min | 3 | — |
| 3 | Couper le lien, et voir ce que l'objet devient | ~20 min | 4 | coupe |
| 4 | Ce qu'on n'envoie pas, et pourquoi | ~10 min | 4 | — |
| — | REFAIRE, à la maison (ou en classe s'il reste du temps) | ~10 min | 1 | — |
| — | Billet de sortie, seul et sans aide | ~5 min | 2 | — |

## 3. Le message du lot

| Champ | Ce que c'est | |
|---|---|---|
| `id` | l'identifiant de l'objet qui parle | ✅ à envoyer |
| `h` | la valeur lue par le capteur d'humidité | ✅ à envoyer |
| `u` | l'unité de cette valeur | ✅ à envoyer |
| `t` | l'heure à laquelle la mesure a été prise | ✅ à envoyer |
| `pompe` | l'état de la pompe au moment de la mesure | ✅ à envoyer |
| `etat` | les 127 variables internes de la carte | ❌ à ne pas envoyer |
| `eleve` | le prénom de l'élève qui a programmé la carte | ❌ à ne pas envoyer |

## 4. Les comportements hors liaison

| Comportement | Ce que le banc en dit |
|---|---|
| perd la mesure et passe à la suivante | ✘ PERDUE  la mesure n'existe plus nulle part |
| garde les mesures en file et les envoie au retour du lien | ⚠ en file (N en attente) — elles partiront au retour |
| cesse d'arroser jusqu'au retour du lien | ✘ l'objet s'est ARRÊTÉ — et le réseau n'y était pour rien |

## 5. Sécurité et usage raisonné

Très basse tension **5 V**. **Aucune donnée personnelle** dans une mesure, **aucun secret,
aucune clé** dans un message : tout ce qui circule est lisible sur le chemin. Le réseau utilisé
est celui du collège ; on n'ouvre pas un objet vers l'extérieur sans l'accord de la personne qui
l'administre.

## 6. Différenciation

* **🅰 avec le matériel** — deux cartes, un vrai réseau, le moniteur série pour lire les trames.
* **🅱 avec le banc de la page** — hors ligne, sans installation. Seule voie qui permette de
  **couper le lien** pour voir ce que l'objet devient.
* **🅲 sans écran (débranché)** — À plusieurs, deux élèves représentent les objets et le professeur peut intercepter le message. Seul, pose deux cartes nommées (un objet par carte), fais circuler un papier-message puis teste la perte en gardant ce message de côté.

## 7. Ce que ce lot ne fait pas

* **Aucune liaison réelle.** Le banc simule l'échange ; la version 🅰 le fait avec deux cartes et le moniteur série, et ce sont les trames observées qui font foi.
* **L'adressage n'est ni travaillé ni évalué ici.** Il l'est par l'atelier SOS serre (4e_C4.7), et ce lot s'appuie dessus sans le refaire — c'est délibéré, et c'est écrit dans la première section de la séquence.
* **Le format est imposé.** Le banc écrit du JSON ; le choix d'un format est traité en question de QCM et en défi bonus, pas en activité.
* **Le vérificateur ne lit pas la phrase rédigée** de l'activité 3 : il compte des caractères. C'est écrit dans la page.

## 8. Prolongements


  **🔤 Défi format :** le message du banc est en JSON. Cherche à quoi ressemblerait le même
  message en CSV, et dis ce qu'on gagne et ce qu'on perd en changeant de format.
  **📏 Défi taille :** compte les caractères du message complet, puis de la version où tous
  les champs porteraient leur nom en entier (`humidite`, `horodatage`…).
  Sur 288 envois par jour, combien de caractères d'écart ? Et est-ce que ça vaut la perte de
  lisibilité ?
  **🔌 Défi réel :** avec ta carte et le réseau du collège, fais afficher une seule mesure
  sur le moniteur série d'un autre poste. Note ce qui a été plus difficile que dans le banc.


## 9. Fichiers du lot

```
4e_C7.8/
├── sequence_4e_C7.8_le-jardin-publie.html
├── qcm_4e_C7.8_le-jardin-publie.html
├── lexique_4e_C7.8.html
├── synthese_eleve_4e_C7.8.html · synthese_professeur_4e_C7.8.html
├── fiche_pedagogique_4e_C7.8.md · matrice_couverture_4e_C7.8.csv
├── rapport_tests_4e_C7.8.md
└── tests_4e_C7.8_sequence.mjs · tests_4e_C7.8_qcm.mjs · reponses_4e_C7.8.json · tests_regle_311_4e_C7.8.mjs
```

## Découpage en séances à onglets (04/11/2026, vague de la règle d'or n°311)

La page était d'un seul tenant ; elle a maintenant deux séances à onglets, sur le modèle du pilote 4e_C8.1 et de la vague C8. Les blocs sont déplacés, pas réécrits ; le nombre de séances annoncé (2 × 55 min) ne change pas.

| Séance | Question directrice | Contenu | Temps annoncé |
|---|---|---|---|
| 1 — Composer le message qui suffit | Qu'est-ce que le jardin doit envoyer pour qu'on en fasse quelque chose, à l'autre bout ? | Ouverture, activités 0 et 1 | ouverture + 20 + 20 min |
| 2 — Rythme, coupure, ce qu'on n'envoie pas | Qui prend l'initiative, à quel rythme — et que fait l'objet quand le lien tombe ? | Activités 2, 3 et 4, billet de sortie, synthèse, Bonus (corrigé par défi), bilan ; réinvestissement et QCM à la maison | 15 + 20 + 10 + 5 min + clôture |

**À trancher par Pascal :** la séance 2 porte 55 min d'activités, plus la clôture.

Dès la séance 2, l'ouverture (étiquettes, « Avant de commencer », situation, problématique et idée de départ, ce qui ne sort pas du collège, trois façons, billet d'entrée) est repliée dans le volet « 📖 Rappel » ; elle est complète à la séance 1. L'en-tête de la séance 2 rappelle en une ligne la consigne de sécurité de la carte, et renvoie au volet. Restent visibles à chaque séance : le titre, la mission (elle remplace le sous-titre « Thème 3 · 4e — … », comme au pilote), la barre d'outils (🖨 Imprimer / PDF, que la page n'avait pas) et **le banc de liaison**, qui sert aux deux séances : un seul bloc ; à la séance 1, il reste à sa place, dans l'activité 0 ; dès la séance 2, le script des onglets le place juste après l'en-tête de la séance ouverte. Sans JavaScript, toutes les séances s'affichent à la suite, l'outil à sa place.

La clôture reçoit un corrigé replié par défi (format : le CSV en 28 caractères, ce qu'on gagne et perd ; taille : 61 contre 90 caractères, 8 352 d'écart sur 288 envois ; défi réel) ; au bilan, « Comment j'ai travaillé » et « Je me positionne » aux quatre niveaux du livret scolaire, sur `4e_C7.8` et `4e_C1.4` (appui).

## Le billet de sortie et le document du QCM (27/11/2026, règles d'or n°330 et n°345)

**Billet de sortie**, en fin de séance 2, juste avant le Bonus (environ 5 min, seul et sans aide). La séance 2 était
pleine (55 minutes d'activités) : le réinvestissement (10 min) passe à la maison — ou en classe s'il reste du temps —,
comme en `5e_C8.1`. Un objet que la séquence n'a pas étudié : **le compteur d'entrées du CDI**.
- Question 1 (4e_C7.8) : le message, sa règle d'émission, son comportement sans lien. On regarde l'identifiant, la
  valeur, son unité et l'heure de la mesure ; une règle d'émission ; un comportement qui ne perd rien.
- Question 2 (4e_C1.4) : envoyer ou non la photo de chaque élève. On regarde la donnée personnelle reconnue, et le
  refus justifié par ce dont l'usage a vraiment besoin.

**QCM** : six questions sur trente se lisent sur un document dessiné pour le téléphone, LU dans la séquence par
`documents_qcm.py` (`const CHAMPS` du banc) — « Ce que le jardin pourrait envoyer » : les sept champs possibles, une
valeur d'exemple, ce que dit chacun, sans dire lesquels envoyer (q3, q5, q6, q7, q16, q21).


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- La séance 2 garde la place des 3 minutes sans retouche. Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
