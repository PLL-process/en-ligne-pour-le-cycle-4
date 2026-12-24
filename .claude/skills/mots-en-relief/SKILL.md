---
name: mots-en-relief
description: Mettre en relief les mots importants d'une page élève (séquence, TP, synthèse, correction) du dépôt en-ligne-pour-le-cycle-4 sans tout mettre en gras — peu de mots, choisis depuis l'objectif, quatre fonctions codées par une forme (notion n, lien logique l, vigilance v, consigne c), définition au toucher, mots cachés pour réviser, excès mesurés par `controle_relief.py`. À utiliser dès qu'on écrit ou relit un texte que lit l'élève, quand une page « a trop de gras », quand Pascal parle de mots importants, de mots-clés, de surlignage, de soulignement ou de mise en relief, et avant la livraison d'un lot.
---

# Mots en relief — quatre formes, quatre fonctions

Un relief n'aide que s'il est rare et s'il dit pourquoi il est là. Mesure du 23/12/2026 sur les 60 séquences :
un mot sur dix est en gras (268 passages par séquence en médiane), et le même gras sert à cinq choses — titre de
bloc, repère de ligne, notion, libellé d'un logiciel, insistance. L'élève ne peut pas savoir lequel retenir.

Ce skill garde le gras de structure et donne au reste **une fonction, une forme**. Les règles d'or du journal
priment toujours sur lui. Ce que la recherche établit, et ce qu'elle n'établit pas : `references/recherche.md`.

## Les quatre reliefs

| Code | Fonction | On marque | Forme | Balisage |
|---|---|---|---|---|
| **n** | notion à retenir | le nom de la notion, 4 mots au plus | gras, trait plein ; se touche : la définition s'ouvre | `<b data-relief="n">capteur</b>` |
| **l** | lien logique | le connecteur : donc, car, parce que, si… alors, sinon, mais | trait pointillé | `<span data-relief="l">donc</span>` |
| **v** | vigilance | la négation ou les mots du piège, 4 mots au plus | encadré | `<strong data-relief="v">n'agit pas</strong>` |
| **c** | consigne | le verbe d'action, un seul | étiquette pleine | `<b data-relief="c">Compare</b>` |

La forme porte le sens : le code tient en noir et blanc, à l'impression, pour un élève daltonien. La couleur
vient de la palette gelée, dans son rôle (`--hl` mise en avant, `--warn` attention) ; aucune couleur nouvelle.
Un mot qui n'entre dans aucune des quatre fonctions ne reçoit pas de relief.

## La procédure

### 1. Écrire l'objectif de l'écran, en une phrase

« À la fin de cet écran, l'élève sait expliquer comment le lampadaire s'allume seul. » Il vient des étiquettes
de compétences et de la fiche de l'activité. Sans objectif écrit, pas de relief : on ne peut pas choisir.

### 2. Trier les mots candidats par deux tests

Une notion est marquée seulement si elle passe **les deux** :

1. **Le retrait.** Sans ce mot, l'élève peut-il atteindre l'objectif ? Si oui, pas de relief.
2. **Nouvelle, ou réutilisée.** La notion est nouvelle pour l'élève (aucune séance d'avant, dans cette séquence,
   ne l'a enseignée), ou bien il la connaît déjà mais elle resservira dans la suite (question, synthèse, QCM).
   Un mot connu qui ne ressert pas reste du texte. Les élèves de Pascal n'ont pas fait la séquence de l'an
   passé : un mot du programme « déjà vu » ailleurs compte comme nouveau.

Le relief va à la **première rencontre** du mot dans la séquence, puis une fois dans l'encadré « À retenir ».
Pas à chaque fois : un mot marqué partout ne se distingue plus. Le contrôle aide à trancher : il dit, notion par
notion, combien de fois elle est reprise ensuite et si elle était déjà écrite plus haut sans relief.

### 3. Donner sa fonction à chaque relief

Se demander ce que l'élève doit **faire** du mot : le retenir (n), suivre le raisonnement (l), éviter une erreur
(v), agir (c). Écrire le connecteur avant de le marquer : c'est sa présence dans la phrase qui aide d'abord.

### 4. Poser le balisage, dans les repères

| Repère | Valeur |
|---|---|
| Longueur d'un relief | n et v : 4 mots · l : 3 · c : 2 ; jamais une phrase |
| Par ligne de lecture | 3 reliefs, dont 2 notions et 2 consignes au plus |
| Par écran | 10 % des mots en relief · 3 notions nouvelles · 2 vigilances |
| Par séance | 7 notions nouvelles |
| Zone de mots cachés | 7 mots |

Ces nombres sont des repères de travail : la recherche dit « rare », pas « 10 % ». Ils se règlent par les options
de `controle_relief.py`. Quand une ligne dépasse, c'est souvent la ligne qui est trop dense : la couper
(`texte-clair-et-aere`) avant de retirer un relief.

Chaque notion a sa définition dans le vocabulaire du lot (`vocabulaire_<lot>.json`, ou le vocabulaire commun).
Elle n'est jamais inventée dans la page : un mot, une seule définition sur tout le site (`lexique-sequence`).

### 5. Vérifier

```bash
python3 _outils/relief/poser_relief.py <page.html> --definitions   # le bloc (feuille + script) et les définitions
python3 _outils/relief/controle_relief.py <page.html> --detail     # les écarts, les notions, le gras sans code
python3 _outils/relief/controle_relief.py <page.html> --strict     # code 1 s'il reste un écart (pages d'un lot)
python3 _outils/relief/tests_controle_relief.py                    # le banc des deux outils
```

Puis regarder, parce qu'aucun script ne juge le choix des mots :

- **Lire seulement les reliefs** de l'écran. On doit y retrouver ce qu'il faut faire, les mots à retenir, le
  piège. Sinon le choix est à reprendre.
- La page à 390 px et à l'impression (`revue-ecran-trois-tours`).
- La définition qui s'ouvre **ne donne pas la réponse** de la question du même écran.

## Ce qui ne reçoit jamais de relief

- Un titre, un bouton, un lien, un résumé de volet, la barre de navigation : ils se voient déjà.
- Une proposition de QCM, une cellule de cahier des charges à compléter : le relief soufflerait la réponse.
- Du code ou un algorithme (ils ont leurs couleurs), une étiquette dans un schéma.
- Une phrase entière ; un mot marqué seulement « pour insister ».
- L'italique et les capitales : ils gênent les élèves qui lisent mal.

## Le gras qui reste

Le repère en tête de ligne (« Ce que tu dois voir : », trois mots au plus, n°307), les titres de bloc et le mot
exact d'un logiciel restent des `<b>` ordinaires : ce sont des repères de lecture, pas des mots à retenir. Le
contrôle les compte à part et ne les refuse jamais. Il cite le gras posé **dans le fil du texte** : c'est lui
qu'il faut trier (`references/cas-par-page.md`, section 8).

## Dans la page

- **Bloc commun.** `poser_relief.py` écrit la feuille et le script avant `</head>`, entre deux marqueurs, comme
  le mode mission. Source unique : `_outils/relief/relief.css` et `_outils/relief/relief.js`. Ne jamais modifier le bloc dans
  une page ; modifier la source, reposer. `--verifier` dit si une page est à jour.
- **Définition.** `data-def` (posé par `--definitions`), et au besoin `data-terme` (le mot du lexique quand la
  forme écrite est au pluriel), `data-ex` (l'exemple de la séquence), `data-audio` (fichier de `voix-consignes`).
  La fiche s'ouvre près du mot, au doigt et au clavier, au-dessus des barres du mode mission.
- **Légende.** `<div data-relief-legende></div>` reçoit la légende repliée des formes employées. Une fois, à
  l'ouverture de la séance 1 et en tête de la synthèse.
- **Mots cachés.** `data-relief-cache` sur un encadré « À retenir » pose le bouton « Cacher les mots à retenir » :
  l'élève retrouve chaque mot, puis touche le trou pour vérifier. Imprimée dans cet état, la zone sort en texte
  à trous. C'est l'entraînement à retrouver qui fait apprendre, plus que le relief lui-même.
- **Relief éteint.** `data-relief-zone="aucun"` sur une zone (évaluation, sujet blanc) : même texte, aucun relief.
  `data-relief-zone="allege"` retire seulement les liens logiques.

Cas particuliers — QCM, correction, synthèse, bête à cornes, cahier des charges, code, schémas, reprise d'une
page qui a déjà beaucoup de gras : `references/cas-par-page.md`.

## Installé dans le dépôt (24/12/2026)

- Feuille, script et outils : `_outils/relief/` (`relief.css`, `relief.js`, `poser_relief.py`, `controle_relief.py`, `tests_controle_relief.py`).
- Règle d'or n°398, **en essai** : une séquence pilote d'abord (5e_C3.1), l'essai en classe, puis une séquence par PR.
- Le bloc est écrit dans la page : rien à ajouter au service worker ni au fichier autonome.

## Avant de livrer

- [ ] Chaque écran modifié a son objectif écrit ; les reliefs lus seuls en donnent l'ossature.
- [ ] `controle_relief.py --strict` : aucun écart sur les pages du lot ; les « à juger » sont lus un par un.
- [ ] Chaque notion s'ouvre sur une définition du vocabulaire du lot ; aucune ne souffle une réponse.
- [ ] `poser_relief.py --verifier` : le bloc est à jour partout où il y a un relief.
- [ ] Vu à 390 px, au clavier, et imprimé ; aucun mot du texte n'a changé (les empreintes de `voix-consignes`
      portent sur le texte : rejouer son banc).
- [ ] Puis `controle-qualite-lot`, `verifier-avant-de-dire-fini`, `livraison-depot-cycle4`.

## Avec les autres skills

- `lexique-sequence` écrit les définitions ; ce skill les affiche près du mot.
- `texte-clair-et-aere` coupe la ligne trop dense ; `densite-lecture` compte les mots ; ce skill ne réécrit rien.
- `synthese-vulgarisee` fixe les encadrés « À retenir » et « Le piège » ; ce skill dit quels mots y marquer.
- `identite-visuelle-commune` tient la palette ; ce skill n'y ajoute aucun rôle.
- `propositions-sans-indice` et `question-qui-se-lit-seule` : un relief ou une définition ne donne pas la réponse.
- `voix-consignes` : poser un relief ne change pas le texte dit.

## Ce que ce skill ne fait pas

- Il ne choisit pas à la place de l'auteur : le test du retrait demande de connaître l'objectif.
- Il ne réécrit pas le texte et n'invente pas de définition.
- Il ne prouve pas que ce code à quatre formes fait mieux apprendre : c'est une construction à partir de
  résultats de recherche, à éprouver en classe (`references/recherche.md`, section 10).
