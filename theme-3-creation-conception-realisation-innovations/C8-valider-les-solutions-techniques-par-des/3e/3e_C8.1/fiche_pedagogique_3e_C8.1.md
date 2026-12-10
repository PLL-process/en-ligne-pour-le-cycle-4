# Fiche pédagogique — 3e_C8.1 « Le mât de la station »

> **Mettre en œuvre une simulation pour valider la tenue mécanique d’un matériau.**
> Programme 2024, cycle 4, thème 3 — Création, conception, réalisation, innovations : des objets à concevoir et à réaliser.

| | |
|---|---|
| **Niveau** | 3<sup>e</sup> |
| **Code principal** | `3e_C8.1` — 20 questions de QCM |
| **Code d'appui** | `3e_C3.4` — *définir et mettre en œuvre un protocole pour mesurer une caractéristique, une performance d’un ost.* — 10 questions |
| **Socle** | D1.3 · D2 · D4 · D5 |
| **Durée** | 3 séances de 55 min — 115 min d'activités en classe (25 ; 30 + 25 ; 30 + 5), et 30 min à la maison, ou en classe s'il reste du temps (réinvestissement 20, écrit « comme au brevet » 10) |
| **Matériel** | un navigateur, hors ligne. Aucune installation, aucun compte. |
| **Prérequis** | `3e_C8.2` « proposer un protocole » — ce lot en reprend les cinq profilés |

---

## 1. Le geste de la 3<sup>e</sup>

Utiliser (5<sup>e</sup>) → paramétrer (4<sup>e</sup>) → **mettre en œuvre** (3<sup>e</sup>). Ici,
l'élève choisit **la hauteur**, **le cas de charge** et **la limite de comparaison**. Douze
réglages possibles, quatre verdicts différents.

## 2. Ce que le lot démontre

| Profilé | Section | Moment du banc | Moment du vent | Écart |
|---|---|---|---|---|
| Tube aluminium Ø50 × 3 | ronde | 200 N·m | 204 N·m | +2 % |
| Barre pleine acier Ø20 | ronde | 200 N·m | 128 N·m | -36 % |
| Tube PVC Ø50 × 3 | ronde | 200 N·m | 204 N·m | +2 % |
| Poutre bois 40 × 40 | carrée | 200 N·m | 247 N·m | +23 % |
| Tube acier galvanisé Ø33,7 × 2,6 | ronde | 200 N·m | 163 N·m | -19 % |

Le banc appliquait 200 N·m **à tout le monde**. Le vent, non :
il dépend de la largeur offerte et de la forme de la section (1.2 pour un tube rond,
2 pour un carré).

| Réglage à 2000 mm | Retenus |
|---|---|
| poussée du banc + rupture | 1 — Tube aluminium Ø50 × 3 |
| poussée du banc + limite élastique | 1 — Tube aluminium Ø50 × 3 |
| vent + rupture | 2 — Tube aluminium Ø50 × 3, Tube acier galvanisé Ø33,7 × 2,6 |
| vent + limite élastique | 1 — Tube aluminium Ø50 × 3 |

## 3. Le piège délibéré

Un élève qui recopie le réglage du banc obtient **le bon profilé**. Le lot ne le sanctionne pas
par une mauvaise réponse : il montre, à l'activité 2, que ce bon résultat reposait sur une charge
fausse pour deux candidats sur cinq. *Un bon résultat obtenu par un mauvais raisonnement ne se
reproduira pas.*

## 4. Déroulé

| Séance | Activité | Durée | Verrou exigé | Production |
|---|---|---|---|---|
| 1 | 1 — Refaire dire au calcul ce que le banc a dit | 25 min | `regle` | 2 réponses |
| 2 | 2 — Le vent ne pousse pas comme le banc | 30 min | `vent` | 3 réponses |
| 2 | 3 — À quelle limite compares-tu ? | 25 min | `bonreglage` | 2 nombres + 1 réponse |
| 3 | 4 — Le bon réglage, et ce qu'il ne voit pas | 30 min | `bonreglage` | 1 profilé + 1 réserve |
| 3 | 5 — Réinvestissement (le quai du port, 180 km/h) | ~20 min, à la maison ou en classe s'il reste du temps | — | 2 réponses |
| 3 | Explique comme au brevet (le quai du port, sans propositions — n°346, 22/11/2026) | ~10 min, faisable à la maison | — | 3 réponses écrites, comparées à la correction, grille cochée par l'élève |

## 5. Les trois versions

- **🅰** avec le banc réel de `3e_C8.2` — consigne de sécurité : personne dans l'axe du mât
  pendant l'essai, charge par paliers, lunettes à la rupture.
- **🅱** avec le simulateur de la page — hors ligne, voie par défaut.
- **🅲** sans écran — tableau des moments imprimé, coefficients calculés à la main.

Aucune manipulation électrique : ni très basse tension, ni secteur.

## 6. Les limites du modèle, à dire aux élèves

- La **vitesse du vent n'est pas réglable** : c'est volontaire, et c'est l'objet du
  réinvestissement.
- L'**encastrement est supposé parfait** : une platine qui tourne augmente la flèche (bonus).
- La **fatigue** est hors modèle, comme elle l'était hors du banc : c'est l'angle mort partagé.
- Le **coefficient de forme** est une valeur d'ordre de grandeur, suffisante au collège.

## 7. Évaluation

Les 20 questions `3e_C8.1` et les 10 questions `3e_C3.4` sont toutes au-dessus du seuil
d'évaluabilité. Le bilan propose un auto-positionnement sur `3e_C8.1` et `3e_C3.4`, aux quatre niveaux du livret scolaire.

**Les questions sur document** (26/11/2026, n°345) : sept questions du QCM se lisent sur un document dessiné pour le
téléphone — le moment au pied, banc et vent (questions 5, 6, 7) ; le mât sous le vent, profilé par profilé (15, 27) ;
combien de profilés passent selon la hauteur et la limite (8, 10). Leurs nombres sont calculés par `documents_qcm.py`
avec le modèle `mat_station.py` (n°233) ; le banc du QCM vérifie qu'ils sont à jour. La question 1 ne demande plus
« ce qu'on attend de toi en 3e, après la 5e et la 4e » (n°304) : elle demande ce que la compétence fait faire. La
question 3 ne renvoie plus à un code de séquence ; la 23 est corrigée (« et l'écran ne le dit pas »).

**Le billet de sortie** (26/11/2026, n°330) : à la fin de la séance 3, avant le Bonus, environ 5 minutes, seul et sans
aide, sur un objet que la séquence n'a pas étudié : le poteau d'un panneau d'affichage à l'entrée d'un collège de
Martinique. Deux questions écrites, chacune avec sa version étayée :
- **3e_C8.1** — choisir le réglage du simulateur (cas de charge, limite, hauteur) et justifier chaque choix. On
  regarde : « vent », « élastique », la hauteur réelle, chacun justifié par ce que vit l'objet réel. Qui note que le
  simulateur ne connaît, en tête, que le petit boîtier de la station va plus loin.
- **3e_C3.4** — écrire le protocole qui mesure si le panneau reste lisible au vent. On regarde : ce qu'on mesure, avec
  quoi, dans quelles conditions, et un attendu chiffré écrit avant.

Il ne valide rien : aucun bouton, aucune note (n°333). **La séance 3 passe le réinvestissement et l'écrit « comme au
brevet » à la maison**, comme Pascal l'a décidé pour 5e_C8.1 (25/11/2026) : avec le billet, elle aurait fait
30 + 20 + 5 = 55 minutes avant la synthèse et le bilan. Les deux portaient déjà la pastille « peut se faire à la
maison ».

## 8. Découpage en séances à onglets (04/11/2026, vague de la règle d'or n°311)

La page était d'un seul tenant ; elle a maintenant trois séances à onglets, sur le modèle du pilote 4e_C8.1. Le déroulé
ci-dessus est mis à jour : l'activité 2 passe à la séance 2, l'activité 4 à la séance 3 — la séance 1 aurait sinon porté
l'ouverture et 60 min d'activités.

| Séance | Question directrice | Contenu | Temps annoncé |
|---|---|---|---|
| 1 — Vérifier l'instrument | Réglée comme le banc, la simulation retrouve-t-elle son verdict ? | Ouverture (situation, problématique, hypothèse, cahier des charges, billet), activité 1 | ouverture + 25 min |
| 2 — Un réglage à la fois | Que change au verdict le cas de charge, puis la limite ? | Activités 2 et 3 | 30 + 25 = 55 min |
| 3 — Décider, refaire, conclure | Quel réglage répond au cahier des charges, et que ne voit-il pas ? | Activité 4, activité 5 (depuis le 10/12/2026 : l'élève **pose lui-même le cas** du quai du port — matière, tube, hauteur, vent — dans le calcul ouvert), synthèse, billet de sortie, Bonus (corrigé par défi), bilan ; à la maison, ou en classe s'il reste du temps : réinvestissement, écrit « comme au brevet », QCM | 30 + 20 + 5 min + clôture ; 20 + 10 min à la maison |

**Séance 2 ramenée à 55 min** (26/11/2026, carte blanche de Pascal) : elle annonçait 60 min d'activités. L'activité 2
passe de 35 à 30 min : un seul réglage change (le cas de charge), et ses trois questions se lisent sur le tableau des
moments. Si la séance déborde quand même, l'activité 3 se termine au début de la séance 3, qui en a la place depuis que
le réinvestissement et l'écrit « comme au brevet » se font à la maison.

Dès la séance 2, l'ouverture est repliée dans le volet « 📖 Rappel ». Restent visibles à chaque séance : le titre, la
mission, la barre d'outils (🖨 Imprimer / PDF) et **le simulateur**, sorti de l'activité 1 parce qu'il sert aux activités
1 à 4 : c'est un seul bloc, que le script des onglets place dans la séance ouverte, juste après son en-tête (sans
JavaScript, il reste au-dessus des séances). Le bilan reçoit « Comment j'ai travaillé » et « Je me positionne » sur
`3e_C8.1` (le menu existant passe aux quatre niveaux du livret ; une réponse sur l'ancienne échelle se relit) et `3e_C3.4`.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 et 3 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 3 peut se faire à la maison (pastille déjà présente), ce qui laisse les 3 minutes de la reprise ; séance 3 : le réinvestissement se fait à la maison.
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
