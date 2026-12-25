---
name: mots-en-relief
description: Mettre en relief les mots importants d'une page élève (séquence, TP, synthèse, correction) du dépôt en-ligne-pour-le-cycle-4 sans tout mettre en gras — peu de mots, choisis depuis l'objectif, quatre fonctions codées par une forme (notion n, lien logique l, vigilance v, consigne c), définition au toucher, mots cachés pour réviser, excès mesurés par `_outils/relief/controle_relief.py`, reprise d'une page existante préparée par `_outils/relief/proposer_relief.py`. À utiliser dès qu'on écrit ou relit un texte que lit l'élève, quand une page « a trop de gras », quand Pascal parle de mots importants, de mots-clés, de surlignage, de soulignement ou de mise en relief, et avant la livraison d'un lot.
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

Exemples à ouvrir : les trois séquences pilotes, reprises le 24/12/2026 — `3e_C9.1` (thème 3), `3e_C6.1` (thème 2), `3e_C1.1` (thème 1).

Cas particuliers — QCM, correction, synthèse, bête à cornes, cahier des charges, code, schémas, reprise d'une
page qui a déjà beaucoup de gras : `references/cas-par-page.md`.

## Reprendre une séquence existante

La page a déjà son gras. On le trie ; on n'en ajoute que là où une des quatre fonctions manque.

```bash
python3 _outils/relief/proposer_relief.py proposer <page.html>          # chaque gras à trier, numéroté, avec une proposition
python3 _outils/relief/proposer_relief.py appliquer <page.html> --essai \
    --changer "12=n 13=- 14==" --envelopper "L3367:variable#1=n" --retirer "L3120:types" \
    --cacher L3367 --legende-apres L3004                                 # --essai : tout vérifier, ne rien écrire
python3 _outils/relief/poser_relief.py <page.html> --definitions
python3 _outils/relief/controle_relief.py <page.html> --strict --detail
```

- **Une proposition n'est pas une décision.** « n » dit « mot du vocabulaire, première rencontre en gras » ; savoir
  s'il sert l'objectif de l'écran reste à juger. « ? » reste en gras tant qu'on ne tranche pas.
- **Les notions d'un « À retenir » sont souvent en texte ordinaire ou en CAPITALES** : elles se codent par
  `--envelopper`, à l'adresse que l'outil imprime (`L<ligne>:<mot>#<rang>`). Les capitales restent : le texte ne change pas.
- **Le verbe d'une consigne** se code de la même façon (`=c`), un par ligne de consigne.
- **Ce qui est entre « nom : début » et « nom : fin »** vient d'un outil : l'outil l'écarte, on le reprend à la source.
- **L'outil refuse d'écrire si un mot du texte changeait.** Les voix des consignes gardent donc leur empreinte ;
  `python3 _outils/voix_consignes/poser.py --verifier <page>` le confirme.
- Garder la ligne de commande dans la description de la PR : elle dit chaque décision, et se rejoue.

### La vague : reprendre beaucoup de pages (Pascal, 24/12/2026 : « maintenant »)

```bash
python3 _outils/relief/proposer_relief.py vague <page.html> --json bilan.json
```

La vague pose **seulement ce qui est sûr**, dans les repères, puis le bloc et les définitions, et vérifie au contrôle :
le verbe en tête d'une ligne de consigne (c) ; un mot du vocabulaire du lot dans un « À retenir », ou déjà en gras à sa
première rencontre (n) ; dans un « À retenir », le premier groupe « ne … pas / plus / jamais » (v) et un connecteur sans
ambiguïté — donc, car, parce que, « Sinon, » (l) ; les mots cachés ; la légende sous la carte d'ouverture.

- **Elle ne retire aucun gras et ne juge aucune insistance** : ce tri reste à faire à la main, page par page.
- **Hors d'un « À retenir », elle ne pose aucune vigilance.** Essai à blanc du 24/12 sur 57 séquences : une négation en
  gras y est trop souvent un réglage (« aucun »), un terme (« sans fil »), une réassurance (« Aucune note »), un récit.
- **Sans vocabulaire, pas de notion** : la séquence reçoit ses consignes, ses vigilances et ses liens ; les notions
  viennent après `lexique-sequence`.
- **Elle ne repasse pas sur une page triée à la main** (une page qui porte déjà un relief).
- **Quand le vocabulaire d'un lot arrive après la vague** (`lexique-sequence`) : `… vague <page> --completer` ajoute les
  notions, et elles seules. Les reliefs déjà posés et la légende ne bougent pas ; les repères et le contrôle s'appliquent.
- **Le mot qui limite une négation entre dans le relief** : « ne correspondent pas **tous** », « n'est pas **toujours** ».
  Marquer « ne … pas » seul dirait le contraire de la phrase. Au-delà de quatre mots, rien n'est posé : cela se juge.
- **Un encadré « retenir » qui parle de la page** (« Le sélecteur en haut de page masque seulement ce qui ne te concerne
  pas ») est un mode d'emploi, pas un savoir : ni vigilance ni lien. Relevé le 24/12 dans les lots C7.
- Lire le bilan de chaque page avant de livrer : il cite chaque notion, chaque vigilance, chaque lien. Puis **relire
  chaque vigilance dans sa phrase** : c'est là qu'un faux positif se voit.

### Ce que la vague a appris (24/12/2026 : 49 séquences, une par PR)

- **Relire dans la phrase, pas dans le bilan** : chaque vigilance, chaque lien, chaque notion posée sur du texte
  ordinaire. Trois défauts trouvés ainsi — une négation partielle, un encadré « mode d'emploi », la locution « n'a pas
  besoin de » prise pour la notion « besoin » (`LOCUTIONS` dans l'outil).
- **Un contrôle rouge se rejoue sur la page d'avant** : toléré seulement s'il donne le même résultat, mot pour mot.
  Sinon on ne sait pas si la passe l'a causé.
- **Un banc qui mesure du temps (film, animation) ne se juge pas sur une machine chargée** : le rejouer seul.
- **Plusieurs dossiers de travail (`git worktree`) : pas de `git stash`**, la pile est commune. Copier la page.
- **Relire chaque branche telle qu'elle est commitée** avant de pousser : un commit, les fichiers du lot, texte
  inchangé, nombre de reliefs égal au bilan.
- **Une PR de thème peut rester ouverte, garde verte, sans aucun rouge** : la fusion automatique avertit et termine en
  succès quand `main` bouge au même instant. Après une livraison groupée, lire l'état de chaque PR par son numéro.
- **Un mot souligné (`<u>`) est une insistance** : le coder (souvent une vigilance) ou le retirer ; le contrôle le refuse.
- **Un mot pris dans un nom de colonne ou de variable (`batterie_pct`) n'est pas la notion** : l'outil le passe
  (24/12/2026, 5e_C4.1 — avant, toute la page était refusée à l'application).
- **Un participe n'est pas le nom** : « les objets programmés » ne reçoit pas la définition de « programme ». L'outil
  le passe, sauf si le mot du vocabulaire est lui-même un participe (« galvanisé »), un nom en -é ou un verbe en -er.
- **Une notion posée par la vague se relit avec la définition qui s'ouvre** : la définition doit convenir à CETTE phrase.
  Un mot du vocabulaire écrit dans un encadré qui parle d'autre chose (la disposition d'un schéma) se retire à la main.
- **Une définition corrigée dans un vocabulaire ne suit pas toute seule dans la page** : `--definitions` ne remplit que les
  définitions manquantes. Après la correction : `poser_relief.py <pages> --definitions --rafraichir`. Pour mesurer le site
  sans rien écrire : les mêmes options avec `--verifier` (code 1 s'il reste une page à reprendre — bloc ou définition).
- **Qu'une fiche s'ouvre ne dit pas qu'elle se lit** : mesurer dans le navigateur le contraste de la fiche et des boutons
  du relief sur chaque page reposée (24/12/2026 : 12 pages sous 4,5:1 — une fiche blanche à 1,21:1, onze boutons « Cacher
  les mots » à 1,05:1 — alors que tous les essais « au doigt » étaient verts). La feuille n'emprunte plus aucune couleur
  au système : le repli d'une variable que la page ne nomme pas est la valeur de la palette (`_outils/jetons/palette.json`).

### Ce que le tri des gras a appris (24/12/2026 : les trois séquences du lampadaire de 5e)

- **La plupart des gras du fil du texte restent** : ce sont des réponses de correction (176 sur 314 ici). Le tri porte sur
  le reste ; il retire peu (48), mais ce qu'il retire se voit — les phrases entières en gras de la situation.
- **Une phrase d'avertissement en gras se réduit à ses mots décisifs** : retirer le gras (`N=-`), puis coder deux à quatre
  mots en vigilance (`--envelopper "L3411:ne touche jamais=v"`). De même une consigne entière en gras : son verbe en consigne.
- **Un long message cité n'a pas besoin de gras** : les guillemets suffisent. Une citation courte reste.
- **Une série parallèle ne se code pas à moitié** : trois verbes de mission, quatre fonctions d'une chaîne. Si les repères
  (deux notions ou deux consignes par ligne, trois notions nouvelles par écran) ne laissent pas tout coder, la série reste
  en gras ordinaire, entière.
- **Un mot en gras, expliqué là et repris ensuite, mérite d'entrer au vocabulaire** (« lux », 30 fois ; « verbe à
  l'infinitif ») : l'ajouter, régénérer le lexique, puis le coder en notion. Un mot écrit une seule fois (« éclairement »)
  perd son gras.
- **Le code de sortie d'un contrôle se lit sans `| tail`** : derrière un tube, c'est celui du dernier maillon.

### Ce que le tri des soixante séquences a appris (25/12/2026)

- **Le tri retire peu** : 694 gras sur 7 551 (9 %). 38 % sont des réponses de correction, gardées ; puis viennent les libellés
  de logiciel, les termes d'un cours, les séries. Annoncer ce chiffre avant de commencer évite d'attendre une page « allégée ».
- **Une phrase-titre n'est pas une insistance** : en tête d'un paragraphe de bilan, d'« À retenir » ou de sécurité, la phrase en
  gras est le titre du paragraphe — elle reste. Au milieu d'un paragraphe, la même phrase perd son gras.
- **Changer un gras en vigilance se fait sur place** (`N=v`). Retirer puis envelopper (`N=-` et `--envelopper`) ne marche que si
  les mots à envelopper sont tous dans l'ancien gras, ou tous dehors ; et sur une longue ligne l'enveloppe peut tomber sur une
  autre phrase qui dit la même chose : relire où elle s'est posée.
- **Un gras peut être lu par un script du lot** (un document de QCM tiré de la séquence) : le banc du lot le dit. On garde le
  gras ; on ne retouche pas le script pour faire passer le tri.
- **Les repères décident souvent à notre place** : dans un « À retenir » qui a déjà deux notions, une troisième ne se code pas
  (R2, R3, R5) — elle reste en gras ordinaire avec sa série.
- **Un banc à la fois** : sur une machine à deux processeurs, deux bancs de lot lancés ensemble font tomber un cas qui passe
  seul (4e_C4.1 : 74 sur 75, puis 75 sur 75). Les livraisons se font en file, jamais en parallèle.
- **Un contrôle rouge avant et après se nomme** : relever la ligne du cas (pas seulement « 34 / 35 ») permet de dire qu'il ne
  vient pas du tri, et de le passer à la session qui le corrigera.
- **Un exercice d'atelier incrusté est un bloc engendré** (`<!-- ateliers-representations:debut … -->`). Un générateur relancé
  n'y efface plus un relief (`_outils/couches_posees.py`), mais un gras retiré dans la copie revient quand la source de
  l'atelier change. Ces choix se font dans la source de l'atelier ; le banc de la séquence pilote refuse un relief dans le bloc.
- **Ne pas modifier un script pendant qu'il tourne** : une livraison en cours a été coupée ainsi. Écrire à côté, puis renommer.

### Trois attributs de plus (24/12/2026)

- **Au survol de la souris**, la définition s'ouvre ; elle se ferme quand la souris s'éloigne, reste si on clique. Au
  doigt et au clavier, rien ne change. C'est le bloc (version 2) : `poser_relief.py` le met à jour dans une page.
- **`data-relief-cle`** : le mot-clé de la séquence — le mot du programme, « innovation de rupture » en `3e_C1.1`. Il se
  marque partout où il s'enseigne ; le contrôle ne lui applique pas « une fois par écran » (R5). Un ou deux par séquence.
- **`data-relief-renvoi`** : dans un bloc écrit par un outil (la carte « Avant de commencer »), la notion ne porte pas
  sa définition ; elle prend celle de la même notion ailleurs dans la page. Le relief s'écrit alors dans les données de
  l'outil (`trois_lignes_<lot>.json`), avec `data-terme`, et l'outil repose son bloc.
- **Une vraie définition pour une notion de QCM** : dans `vocabulaire_<lot>.json`, `"definition_propre": true` dit que
  l'entrée porte la définition du mot ; l'« à retenir » du QCM reste ce qu'il est, plus bas dans le lexique.

### Ce que les trois pilotes ont appris (24/12/2026 : `3e_C9.1`, `3e_C6.1`, `3e_C1.1`)

- **La carte « Avant de commencer » ne se touche pas.** Elle est posée par `trois_lignes.py` d'après ses données, sans
  marqueurs ; son `--verifier` compare la page à l'octet. L'outil l'écarte. Tout bloc écrit par un outil d'après un
  fichier de données est dans ce cas : rejouer le `--verifier` de chaque poseur avant et après.
- **Première rencontre et « À retenir » dans le même écran** : le contrôle refuse la même notion deux fois (R5). Coder
  alors l'encadré « À retenir » — c'est lui qui porte les mots cachés — et laisser la première ligne en gras.
- **Une notion sans définition propre reste en gras, sans code**, et se note dans le rapport de tests du lot : on ne
  retire pas le signal sans rien donner à la place. Cas vu : une notion du QCM (« valeur frontière ») dont le lexique ne
  donne que l'« à retenir », qui n'est pas une définition. `lexique-sequence` d'abord, le relief ensuite.
- **Le mot écrit n'est pas toujours le mot du lexique** (« rupture » pour « Innovation de rupture ») : ajouter
  `data-terme="Innovation de rupture"` sur le relief, puis `poser_relief.py --definitions`.
- **Les liens logiques sont rares dans les « À retenir »** (un seul dans les trois pilotes). Le raisonnement vit dans
  les corrections, que des outils posent : les coder dans leurs sources est un chantier à part.
- **Un relief d'une ligne de la source** : un groupe de mots à cheval sur deux lignes ne s'enveloppe pas par l'outil.
- **Les bancs du lot se jouent depuis son dossier**, les `.py` comme les `.mjs` ; un banc lancé d'ailleurs tombe en
  panne sans rien dire de la page.
- **Les gras qu'on garde** : la réponse d'une correction, une aide, un libellé de logiciel ou de fichier, un sigle
  expliqué dans sa phrase, une question en gras. Ceux qu'on retire : un mot souligné « pour insister » dans un récit.

## Dans le dépôt

- Outils : `_outils/relief/` — `relief.css`, `relief.js`, `poser_relief.py`, `controle_relief.py`, `proposer_relief.py`,
  bancs `tests_controle_relief.py` (38 cas) et `tests_proposer_relief.py` (38 cas).
- Règle d'or **n°398, en essai** (journal, 24/12/2026). Audit des 60 séquences : `docs/audits/audit_relief_2026-12-24.md`.
  Suivi, séquence par séquence : `docs/chantiers/SUIVI_RELIEF.md` (engendré par `proposer_relief.py audit … --suivi`).
- Une séquence par PR (`fable/theme-N/relief-<lot>`), qui ne contient que la page, et le vocabulaire du lot s'il change.
- Le bloc est écrit dans la page : rien à ajouter au service worker ni au fichier autonome.
- Un essai voisin existe (`_outils/mise_en_relief/`, PR #1563, classes `mr-`) : la convention de ce skill est celle que
  Pascal a validée le 24/12/2026 ; ne pas mêler les deux dans une même page.

## Avant de livrer

- [ ] Chaque écran modifié a son objectif écrit ; les reliefs lus seuls en donnent l'ossature.
- [ ] `controle_relief.py --strict` : aucun écart sur les pages du lot ; les « à juger » sont lus un par un.
- [ ] Les contrôles du dépôt rejoués sur la page avant et après donnent les mêmes résultats (tableau du skill `controle-qualite-lot`).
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
