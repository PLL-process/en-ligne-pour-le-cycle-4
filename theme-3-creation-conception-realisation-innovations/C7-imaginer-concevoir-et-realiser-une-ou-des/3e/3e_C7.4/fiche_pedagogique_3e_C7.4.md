# Fiche pédagogique — 3e_C7.4 « La station doit tenir 72 heures sans secteur »

> **Choisir une source d'énergie pour un OST.**
> Programme 2024 · cycle 4 · thème 3 · socle D1.3 · D2 · D3 · D4 · D5

| | |
|---|---|
| **Niveau** | 3e |
| **Code principal** | 3e_C7.4 — 20 questions de QCM |
| **Code d'appui** | 3e_C3.2 — *Choisir un OST et argumenter ce choix en prenant en compte son cycle de vie et les trois piliers du développement durable.* — 10 questions |
| **Durée** | 3 séances de 55 min (depuis le 24/10/2026, au lieu de 2 séances de 90 min) — 150 min d'activités obligatoires : 45 + 55 + 50 |
| **Matériel** | un navigateur, hors ligne. Aucune installation, aucun compte. |
| **Version A** | montage réel + multimètre en série ; les mesures remplacent alors le banc |

---

## 1. Le pari didactique

Le verbe du code est **choisir une source pour un OST** — sans liste fermée, sans
grille fournie. Le lot pose donc un objet réel, une contrainte réelle, et un avis à signer.

**Le pivot :** la station est alimentée par le secteur, et le réseau tombe exactement au
moment où elle sert. La réponse attendue n'est pas UNE source, c'est une **architecture** :
qui alimente d'habitude, qui prend le relais, qui recharge.

**La contre-intuition à faire vivre :** « un panneau solaire, c'est autonome ». Sous un
cyclone, un panneau récolte moins d'un dixième de sa production — et une plaque plate à 180 km/h
s'arrache. Le panneau ne *tient* pas : il *recharge*.

**Et la spirale se referme :** deux accus donnent 18,8 Wh pour 18,12 exigés, soit 3,8 % de
marge. C'est le bois qui cassait à 41 kg pour 40 en 5ᵉ et le mât recalé pour 1,1 mm en
3ᵉ. **Tout juste n'est pas assez**, trois fois, sur trois objets sans rapport.


## 2. Déroulé

Trois séances de 55 min (une heure de cours par semaine). La page défile d'un seul tenant : un
en-tête « 🗓 Séance N » ouvre chaque séance (durée, question de la séance, et à partir de la
séance 2 ce dont l'élève repart), un bouton « ➡ Séance N+1 » la ferme, et des liens sous le titre
mènent à chacune. Aucune activité n'est coupée ni raccourcie : on coupe entre deux activités.

| Séance | # | Activité | Durée | Réponses attendues | Verrou expérientiel |
|---|---|---|---|---|---|
| **1 — Combien d'énergie, pour combien de temps** (45 min) | 0 | FAIRE d'abord : quel jour faut-il dimensionner | ~20 min | 3 | srcAll |
| | 1 | Le besoin sur 72 heures, et ce qu'il faut de réserve | ~25 min | 5 | — |
| **2 — Recharger ou tenir, et à quel prix** (55 min) | 2 | Pourquoi le panneau ne fait pas l'autonomie | ~25 min | 4 | — |
| | 3 | Le cycle de vie, pas seulement l'autonomie | ~30 min | 6 | — |
| **3 — L'avis à signer, puis l'îlet** (50 min) | 4 | L'avis à la mairie | ~30 min | 4 | — |
| | — | REFAIRE | ~20 min | 1 | — |
| | — | Billet de sortie, seul et sans aide | ~5 min | 2 | — |
| | | puis synthèse, Bonus facultatif, bilan, renvoi au QCM | | | |

**Pourquoi ce découpage.** C'est le seul en trois séances qui ne coupe aucune activité (la
séance 1 ne peut finir qu'après l'activité 1, la séance 2 qu'après l'activité 3), et il suit le
raisonnement : la séance 1 établit le besoin (le pire jour, la réserve sur 72 h), la séance 2
compare les sources (recharger n'est pas tenir, le cycle de vie), la séance 3 décide et
transfère (l'avis à la mairie, l'îlet sans secteur). Les 10 min libres de la séance 1 servent
à la situation, à l'idée de départ et à l'encadré de sécurité ; les 5 min de la séance 3, à la
synthèse et au bilan. **La séance 2 est pleine (55 min, sans marge)** : si elle déborde, la fin
de l'activité 3 (le calcul des 787 piles) peut ouvrir la séance 3.

## 3. Ce que le montage consomme

| Ce qui consomme | Courant | Par jour | Énergie | Part |
|---|---|---|---|---|
| Carte Arduino UNO | 45 mA | 24 h | 5,400 Wh | 89,4 % |
| Buzzer d'alerte | 30 mA | 2 h | 0,300 Wh | 5,0 % |
| Anémomètre à impulsions | 1 mA | 24 h | 0,120 Wh | 2,0 % |
| Girouette | 1 mA | 24 h | 0,120 Wh | 2,0 % |
| DEL indicatrice | 10 mA | 2 h | 0,100 Wh | 1,7 % |
| **Total** | | | **6,04 Wh** | 100 % |

## 4. Ce que les sources donnent

| Source | Énergie disponible | Face à 6,04 Wh/jour |
|---|---|---|
| Pile 9 V alcaline | 2,8 Wh | 11 heures |
| 4 piles AA alcalines | 12,5 Wh | 2,1 jours |
| Accu Li-ion 18650 rechargeable | 9,4 Wh | 37 heures |
| Secteur — adaptateur USB scellé | illimitée | tant qu'il y a du réseau |
| Panneau solaire 1 W crête + accu | 3,7 Wh/jour | **ne suffit pas** (−2,34 Wh/jour) |

Tout est recalculé par [`energie.py`](energie.py), livré dans le dossier. Le rendement d'un
régulateur linéaire y vaut V<sub>sortie</sub> ÷ V<sub>entrée</sub> — c'est de la physique, pas
un réglage : il dissipe la différence en chaleur. Ensoleillement retenu pour la Martinique :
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

* **Aucune mesure réelle.** Consommations et capacités sont des ordres de grandeur du commerce ; la version 🅰 les remplace par des mesures au multimètre.
* **« Moins d'un dixième » sous cyclone est un ordre de grandeur**, pas une mesure : l'éclairement sous couche épaisse tombe à quelques pour cent, ce qui suffit largement à la conclusion mais ne doit pas être présenté comme un relevé.
* **Le vieillissement des accus est traité en un seul chiffre** (≈ 20 % après quelques centaines de cycles). La réalité dépend de la température, de la profondeur de décharge et du courant — la chaleur martiniquaise mérite d'être discutée, et le défi bonus s'en charge.
* **La bascule secteur/accu n'est pas conçue ici.** Le lot dit qu'elle existe, qu'elle se teste, et renvoie au défi bonus. Ce serait un lot C7.5 à part entière.

## 8. Prolongements


  **⚡ Défi bascule :** cherche comment on fait basculer automatiquement une alimentation
  du secteur vers une batterie sans que l'appareil s'éteigne une seule milliseconde. Écris le
  nom du composant et ce qu'il faudrait tester pour être sûr qu'il marche.
  **🌡 Défi température :** un accu Li-ion perd de la capacité au froid — mais en
  Martinique, c'est la **chaleur** qui l'use. Cherche à partir de quelle température un accu
  vieillit vite, et dis où tu ne placerais surtout pas le boîtier sur un toit-terrasse.
  **🔌 Défi Martinique :** l'électricité du réseau martiniquais vient encore largement de
  centrales thermiques. Cherche la part des énergies renouvelables dans le mix de l'île, et dis
  ce que ça change à l'argument « le secteur, c'est plus écologique que des accus ».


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
3e_C7.4/
├── sequence_3e_C7.4_energie-de-la-station.html
├── qcm_3e_C7.4_energie-de-la-station.html
├── lexique_3e_C7.4.html
├── synthese_eleve_3e_C7.4.html
├── synthese_professeur_3e_C7.4.html
├── fiche_pedagogique_3e_C7.4.md
├── matrice_couverture_3e_C7.4.csv
├── rapport_tests_3e_C7.4.md
├── tests_3e_C7.4_sequence.mjs · tests_3e_C7.4_qcm.mjs · reponses_3e_C7.4.json
└── energie.py
```

## Les séances passent à onglets (04/11/2026, vague de la règle d'or n°311)

Le découpage en séances de 55 min ne change pas (activités 0 et 1 | activités 2 et 3 | activité 4 et REFAIRE, puis la clôture) : chaque en-tête « 🗓 Séance N » devient la tête de son onglet, chaque bouton de fin de séance ouvre la suivante, et l'onglet en cours est mémorisé. L'ouverture (étiquettes, liens « Aller à », « Avant de commencer », situation, problématique et hypothèse, sécurité, « Trois façons », billet d'entrée) est complète à la séance 1 et repliée dans le volet « 📖 Rappel » dès la séance 2, jamais supprimée. Sans JavaScript, la page reste d'un seul tenant.

Restent visibles à chaque séance : le titre, la mission, la barre d'outils et le banc d'énergie, qui sert aux séances 1 et 2 : dans l'activité 0 à la séance 1, juste après l'en-tête à la séance 2 ; à la séance 3, ni à l'écran ni sur la fiche papier.

Clôture : un corrigé par défi du Bonus (bascule secteur/accu, chaleur et accus Li-ion, mix électrique de la Martinique — un quart de renouvelable en 2024, bilan d'EDF en Martinique de mars 2025), « Comment j'ai travaillé », la ligne des quatre niveaux du livret, « Je me positionne » sur 3e_C3.2.

### Sources des corrigés du Bonus (04/11/2026)

- **Défi Martinique** — « environ un quart de l'électricité produite en Martinique en 2024 venait d'énergies
  renouvelables » : EDF Martinique, communiqué « Bilan et perspectives », publié le 26 mars 2025
  (<https://www.edf.mq/sites/sei_mq/files/2025-04/CP_EDF_Bilan%20et%20Perspectives_26mars25.pdf>, lu le 04/11/2026).
  Le communiqué ne détaille pas la part de chaque source ; le corrigé ne la donne donc pas. Le chiffre change d'une année
  à l'autre : le corrigé demande à l'élève une source et une année.
- **Défi température** — les températures (recharge évitée au-delà de 45 °C environ, vieillissement nettement plus rapide
  au-delà de 40 °C environ, une quinzaine de degrés de plus dans un boîtier fermé au soleil) sont des **ordres de grandeur**
  courants pour les accus Li-ion, pas les valeurs d'une fiche constructeur précise ; le corrigé les écrit comme tels.

Sécurité visible (retouche du 04/11/2026) : l'encadré reste dans le volet, mais l'en-tête de la séance 2, où l'on manipule (voie 🅰), en rappelle la consigne en une ligne — le 5 V côté élève et les accus Li-ion — avec un lien qui ouvre le volet sur l'encadré.

## Le billet de sortie et les documents du QCM (27/11/2026, règles d'or n°330 et n°345)

**Billet de sortie**, en séance 3, juste avant le Bonus (environ 5 min, seul et sans aide ; la séance 3 annonçait
50 minutes d'activités : elle en compte 55). Un objet que la séquence n'a pas étudié : **la balise lumineuse du ponton de
pêche** (3 Wh par jour, 3 jours de tempête à tenir, 20 % de marge).
- Question 1 (3e_C7.4) : le nombre d'accus 18650. On regarde le besoin calculé sur la durée à tenir, la marge ajoutée,
  puis le nombre d'accus arrondi au-dessus (2, pour 10,8 Wh).
- Question 2 (3e_C3.2) : piles jetables ou accus rechargés, argumentés avec le cycle de vie. On regarde au moins deux
  étapes nommées, et un chiffre qui compare les deux solutions sur une même durée.
Les 9,4 Wh d'un accu et les 2,8 Wh d'une pile 9 V sont ceux de `energie.py`.

**QCM** : sept questions sur trente se lisent sur un document dessiné pour le téléphone, calculé par
`documents_qcm.py` depuis `energie.py` — « Ce que consomme la station, un jour d'alerte » (q2, q3, q18) et « Les
sources de la station » (q4, q5, q8, q26). Deux pourquoi écrivaient « watts-heures » : « wattheures ».


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 et 3 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 3 passe de 30 à 27 minutes ; séance 3 : le REFAIRE passe de 20 à 17 minutes. L'en-tête de chaque séance annonce la reprise ; le banc de la séquence compte 52 et 47 minutes d'activités (144 en tout, plus 6 de reprise).
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
