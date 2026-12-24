# Le relief, page par page — cas, exemples, reprise d'une page existante

À lire quand la page n'est pas un simple texte d'explication, ou quand on reprend une page qui a déjà beaucoup
de gras.

Dans les exemples, `<n>…</n>`, `<l>…</l>`, `<v>…</v>` et `<c>…</c>` abrègent le vrai balisage
(`<b data-relief="n">…</b>`, etc.) : ces balises courtes n'existent pas, ne pas les écrire dans une page.

## Sommaire

1. Écran de question (mode mission, QCM)
2. Explication, cours
3. Correction
4. Synthèse élève
5. Bête à cornes, cahier des charges
6. Code, algorithmes, schémas, captures d'écran
7. Évaluation, sujet blanc, lexique
8. Reprendre une page existante
9. Exemple réel : 5e_C3.1, essai du 23/12/2026

## 1. Écran de question (mode mission, QCM)

- **c** sur le verbe de la consigne, un seul : « <c>Compare</c> les deux véhicules. » Deux verbes au plus si la
  consigne demande deux actions (« <c>Mesure</c>, puis <c>note</c> »). Au-delà, la consigne se coupe en deux
  lignes (`texte-clair-et-aere`).
- **n** seulement si l'élève a besoin du mot pour comprendre la question. Dans l'énoncé (`legend`), jamais dans
  une proposition : un relief dans un choix le désigne comme la bonne réponse, ou comme un leurre
  (`propositions-sans-indice`). Le contrôle le refuse (R6).
- **La définition ne doit pas souffler la réponse.** Si la question porte sur le sens du mot (« Qu'est-ce qu'un
  matériau ? »), ce mot n'est pas marqué sur cet écran, ou la zone porte `data-relief-zone="aucun"`. Vu le 23/12/2026
  sur le billet d'entrée de 5e_C3.1 : la fiche de « matériau » s'ouvrait à côté de la proposition qui dit la
  même chose. Aucun contrôle ne le voit : c'est à relire.
- **v** dans l'énoncé si une négation décide de la réponse (« Lequel <v>ne conduit pas</v> l'électricité ? »).
  Mieux : tourner la question sans négation.
- Le contexte reste dans la même fenêtre que la question : un relief ne remplace jamais une donnée affichée.

## 2. Explication, cours

- **n** à la première rencontre du mot dans la séquence, pas à chaque fois. Trois notions nouvelles par écran
  au plus, deux par ligne. Les élèves de Pascal n'ont pas fait la séquence de l'an passé : un mot du programme
  déjà « vu » ailleurs est nouveau pour eux.
- **l** là où le raisonnement est l'objectif : « Il fait nuit, <l>donc</l> la carte allume la lampe. » Dans un
  récit ou une description, le connecteur reste du texte.
- **v** sur la confusion que font vraiment les élèves : « Un capteur <v>n'agit pas</v>. »
- Un repère en gras en tête de ligne (« Ce que tu dois voir : ») reste un `<b>` ordinaire : c'est un repère de
  lecture (n°307), pas un mot à retenir.

## 3. Correction

- Une correction exhaustive explique : ses liens logiques sont son cœur. **l** sur « parce que », « donc »,
  « sinon » ; une ligne par raison.
- **v** sur l'erreur fréquente (« <v>pas</v> la source : la forme d'énergie »).
- Pas de notion nouvelle dans une correction. Une notion déjà marquée dans l'écran de la question n'est pas
  marquée une seconde fois (R5).

## 4. Synthèse élève

- L'encadré `.retenir` reprend les notions de la partie, marquées **n** une fois. Il porte `data-relief-cache` :
  l'élève cache les mots, les retrouve, vérifie. Sept mots au plus par zone.
- L'encadré `.piege` est déjà une vigilance par lui-même : à l'intérieur, **v** seulement sur les deux ou trois
  mots qui portent le piège, ou rien.
- Une notion peut garder la couleur de son schéma (l'énergie en `--energie`, par exemple) : la forme dit que
  c'est une notion, la couleur dit laquelle.
- La légende (`<div data-relief-legende></div>`) se pose une fois, en tête de la synthèse et à l'ouverture de
  la séance 1.

## 5. Bête à cornes, cahier des charges

- Les quatre mots de référence de la méthode APTE — utilisateur, matière d'œuvre, produit, fonction — sont des
  notions **n**, à leur première rencontre dans chaque séquence qui s'en sert (5e, 4e, 3e : piqûre de rappel).
  Même définition partout : elle vient du vocabulaire, pas de la page.
- Dans le schéma lui-même (ellipses, corne, rectangle), aucun relief : le dessin a sa forme fixée.
- Cahier des charges en menus déroulants : **aucun relief dans le tableau**. Les pièges (une désignation qui ne
  commence pas par un verbe à l'infinitif) doivent rester à trouver. **c** sur la consigne au-dessus du tableau.

## 6. Code, algorithmes, schémas, captures d'écran

- Code et algorithmes : jamais de relief (le code a ses couleurs, `code-colore`). Le contrôle le refuse (R6).
  La phrase qui explique l'algorithme peut porter **l** : « <l>Si</l> il fait nuit, <l>alors</l> la lampe
  s'allume. »
- Schémas, chaînes d'énergie et d'information : pas de relief sur les étiquettes du dessin. Sous le schéma, la
  phrase peut marquer la notion.
- Captures d'écran et gestes d'outil : le mot exact du logiciel (« Cotation intelligente ») reste un `<b>`
  ordinaire. Ce n'est pas un mot à retenir, c'est un mot à retrouver à l'écran.

## 7. Évaluation, sujet blanc, lexique

- Évaluation, sujet de brevet blanc : pas de relief, ou la zone en `data-relief-zone="aucun"` si le texte est repris
  d'une séance. Le jour de l'épreuve, personne ne marque les mots. Le corrigé, lui, garde son relief.
- Page de lexique : pas de relief, chaque mot y est déjà un terme (`<dt>`).

## 8. Reprendre une page existante

Mesure du 23/12/2026 sur les 60 séquences : 19 121 passages en gras, 268 par séquence en médiane, un mot sur dix.
6 302 sont dans le fil du texte ; les autres sont des repères de tête de ligne (11 077) ou des titres, boutons
et légendes (1 742).

1. Mesurer : `python3 _outils/relief/proposer_relief.py proposer <page>`. Noter le nombre de gras dans le fil du texte.
2. Ne pas toucher : les repères de tête de ligne, les titres, les libellés de logiciel.
3. Pour chaque gras dans le fil du texte, une seule destination :
   - mot à retenir, indispensable à l'objectif, nouveau ou repris → `data-relief="n"` ;
   - piège ou négation décisive → `data-relief="v"` (et `<strong>`) ;
   - verbe de la consigne → `data-relief="c"` ;
   - simple insistance → retirer la balise, garder le mot.
4. Ajouter les liens logiques (**l**) là où le raisonnement est l'objectif : ils n'étaient jamais en gras.
5. Chaque notion marquée a son entrée dans le vocabulaire du lot (`vocabulaire_<lot>.json` : mot, formes,
   definition, seance, source). Sinon, l'y ajouter avec `lexique-sequence`. Puis
   `python3 _outils/relief/poser_relief.py <page> --definitions`.
6. Mesurer à nouveau, regarder la page à 390 px et à l'impression.
7. Aucun mot du texte ne change : un relief s'ajoute ou se retire, la phrase reste. Si une ligne porte trop de
   reliefs, c'est la ligne qui est trop dense : `texte-clair-et-aere` la coupe.

Une séquence pilote d'abord (une PR), puis des vagues : une séquence par PR.

## 9. Exemple réel : 5e_C3.1, essai du 23/12/2026

Capsule « Je révise en 3 minutes », telle qu'elle est dans le dépôt :

```html
<p>Un <b>capteur informe</b> (il mesure et transmet une information) ; un <b>actionneur
agit</b> (moteur, lampe, pompe). Entre les deux, un calculateur décide.</p>
```

Après (copie de travail, non livrée) :

```html
<p>Un <b data-relief="n">capteur</b> informe (il mesure et transmet une information) ;<br>
un <b data-relief="n">actionneur</b> agit (moteur, lampe, pompe). Entre les deux, un calculateur décide.</p>
```

Le relief porte sur le nom, pas sur le verbe : c'est le nom que l'élève doit retenir et retrouver.

Ce que le contrôle a dit de la capsule entière, une fois ses six mots marqués :

- R3 : six notions nouvelles dans un écran (trois au plus). À trancher par la règle de choix.
- « matériau » : repris 18 fois ensuite → il reste. « forme d'énergie » 5 fois, « capteur » 4, « source
  d'énergie » 3 → ils restent.
- « propriété » et « actionneur » : jamais repris dans la séquence → leur relief se retire, le mot reste.
- « À retenir » de la bête à cornes : « utilisateur » écrit 8 fois avant son premier relief, « matière
  d'œuvre » 10 fois → le relief va à la première rencontre (la bête à cornes de référence), l'encadré le
  reprend une fois.

Vérifié dans Chromium à 390 px, page complète et mode mission : la fiche s'ouvre au-dessus des barres, tient
dans la fenêtre, se ferme sur « Suivant » ; aucune erreur de script ; le bloc ajoute 20 Ko à une page de 841 Ko.
