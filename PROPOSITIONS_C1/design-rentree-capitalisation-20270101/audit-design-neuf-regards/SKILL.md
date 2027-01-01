---
name: audit-design-neuf-regards
description: Auditer le design d'une page élève du dépôt en-ligne-pour-le-cycle-4 (séquence, TP, atelier) sous neuf regards de designers réécrits pour un élève de collège qui lit mal — Refactoring UI, la typographie web, les heuristiques de Krug et Nielsen, Norman, les Human Interface Guidelines, les microinteractions, le « top design », le Lean UX, la revue à la Steve Jobs — avec ce qu'une machine mesure (`node _outils/audit_design.mjs`) et ce qui se lit à l'œil sur une capture à 390 px. À utiliser pour un audit du design des trois thèmes, avant de livrer une page neuve, et quand Pascal dit « ça fait amateur », « trop chargé », « on ne sait pas où cliquer ».
---

# Audit du design, neuf regards — pour une page qu'un élève lit sur un téléphone

Demandé par Pascal le 21/12/2026 : « Installe tout cela et après fais un audit du design et autres pour les trois
thèmes pour toutes les séquences et TP » — « tout cela », le plugin `ux-design` de `wondelai/skills` (MIT, neuf skills
qui résument chacun un livre ou une doctrine, et finissent par un diagnostic de six à douze questions oui/non).
Rien n'est copié : chaque regard est réécrit ici pour **nos** pages — fond marine, un écran à la fois (n°391), lu sur
un téléphone de 390 px par un élève qui lit mal (clé de voûte n°378), hors ligne (n°305), sans police distante (n°40).
Les règles d'or du journal priment toujours ; ce skill dit seulement par où regarder, et quel outil a déjà mesuré.

## Déjà décidé, à ne pas rejuger

- La palette et les composants communs sont ceux d'`identite-visuelle-commune` (n°381 : une couleur dit la même chose
  partout) ; un audit propose de les corriger **dans la source commune**, jamais page par page.
- Le mouvement s'arrête (n°M1 de `controle_mouvement.py`, `prefers-reduced-motion`) ; aucun défilement personnalisé,
  aucun curseur dessiné, aucune animation d'entrée « chorégraphiée » : ce que le « top design » admire est, pour
  l'élève qui lit mal, du bruit (n°331, l'attention partagée).
- La hiérarchie des titres, la densité (n°377 : 150 mots visibles par écran), la lisibilité dys, le zoom à 200 %, le
  contraste, le focus, les cibles de 24 px ont chacun leur contrôle ; ce skill les cite, il ne les refait pas.

## Ce qu'une machine mesure : `node _outils/audit_design.mjs [pages…] [--json f] [--detail]`

Sur chaque page, à 390 px puis 1280 px, sur les styles calculés : T1 corps sous 16 px · T2 lignes de plus de 90
caractères au poste (médiane et pire) · T3 interligne sous 1,4 · T4 plus de 8 tailles de police · T5 plus de deux
familles · H1 pas exactement un `h1` · H2 niveau de titre inversé · C1 cibles sous 44 px (hors liens dans une phrase
et cases dans leur étiquette) · M1 commande sans nom · L1 lien de la couleur du texte sans souligné · S1 « Vérifier »
sans zone `role="status"` · D1 commandes au premier écran du téléphone · E1 espacements hors échelle de 4 px.
Mesure, sortie 0 ; `--strict` refuse T1, H1, M1. Banc : `node _outils/tests_audit_design.mjs` (17 cas).

## Les neuf regards, et ce que chacun demande à une page élève

### 1. Refactoring UI (Wathan & Schoger) — la hiérarchie avant la couleur
*L'idée* : un bon écran se lit en gris et flou ; la hiérarchie vient de la taille, de la graisse et de l'espace, la
couleur arrive en dernier ; tout espacement vient d'une échelle.
- Plisse les yeux sur la capture à 390 px : voit-on **une** chose d'abord (la consigne ou le visuel), puis le reste ?
- Les étiquettes sont-elles plus discrètes que ce qu'elles nomment (un « Durée : » plus léger que « 55 min ») ?
- Y a-t-il de l'air entre les groupes — plus qu'à l'intérieur d'un groupe ?
- Les espacements suivent-ils l'échelle 4 / 8 / 12 / 16 / 24 / 32 (E1) ? Les tailles de police, une échelle (T4) ?
- Les ombres et bordures disent-elles une profondeur (une carte posée, un volet replié), ou décorent-elles ?
Mesuré : T4, E1. À l'œil : le flou, le gris, les étiquettes.

### 2. Typographie web (Butterick, Bringhurst) — la voix du contenu
*L'idée* : la typographie est invisible quand elle est bonne : 16 px au moins, 45 à 75 caractères par ligne, un
interligne de 1,4 à 1,6, deux familles au plus, des liens qu'on reconnaît, une page qui tient à 200 %.
- Corps à 16 px ou plus sur téléphone (T1) ; lignes sous 90 caractères au poste (T2, n°331) ; interligne 1,5 (T3) ;
  deux familles au plus (T5) ; les liens soulignés ou colorés (L1).
- Une pile système sans police distante (n°40) — la police Luciole se règle sur le poste.
- Les titres ne finissent pas par un mot orphelin sur sa ligne (à l'œil, `text-wrap: balance` si besoin).
Mesuré : T1, T2, T3, T4, T5, L1 ; `controle_zoom_espacement.mjs` (200 %), `controle_lisibilite_dys.mjs` (italique,
capitales, interligne). À l'œil : les orphelins, le rythme vertical.

### 3. Heuristiques (Krug, Nielsen) — « ne me fais pas réfléchir »
*L'idée* : l'élève balaie, il ne lit pas ; il prend la première chose qui marche ; tout ce qui demande de réfléchir
est un défaut. Les dix heuristiques de Nielsen, et le test du tronc de Krug : sur n'importe quel écran, sais-tu où tu
es, ce qu'on te demande, comment revenir ?
- Sur un écran du mode mission : le nom de la séquence, la séance et l'étape se lisent-ils (test du tronc) ?
- L'action principale est-elle unique et évidente (un bouton, pas trois) ?
- Après « Vérifier », l'élève voit-il ce qui s'est passé, sans scroller (S1 ; n°M de `mode-mission` : « quoi faire
  ensuite ») ? Le message d'erreur dit-il quoi faire, en mots d'élève ?
- Peut-il revenir en arrière, effacer, recommencer (`controle_sauvegarde_locale.py`) ?
- Rien ne dépend du survol seul (tactile) ; chaque icône a son mot (M1).
- Peut-on enlever la moitié des mots sans rien perdre (`audit_densite_lecture.py`, n°377) ?
Mesuré : S1, M1, D1. À l'œil : le test du tronc, le « huh ? ».

### 4. Norman, « The Design of Everyday Things » — affordances, signifiants, retour
*L'idée* : quand l'élève se trompe, c'est la page qui a mal dit. Un bon objet montre ce qu'on peut faire (signifiant),
dit ce qui s'est passé (retour), range ses commandes comme ce qu'elles commandent (correspondance), cache ce qui est
impossible (contrainte), et pardonne (annuler).
- Ce qui se touche a-t-il l'air de se toucher — un bouton en bouton, une étiquette à glisser avec une poignée ?
- Chaque geste a-t-il un retour immédiat et proportionné (une coche pour une réponse, pas un feu d'artifice ;
  n°M3 des étapes de mission) ?
- Les commandes sont-elles à côté de ce qu'elles commandent (le « Vérifier » sous ses questions, pas en bas de page) ?
- Une option impossible est-elle cachée ou grisée, plutôt que refusée après coup ?
Mesuré : S1, C1. À l'œil : signifiants, correspondance, contraintes.

### 5. Human Interface Guidelines (Apple) — clarté, retrait, profondeur
*L'idée* : chaque élément est lisible et utile ; l'interface s'efface devant le contenu ; la profondeur dit la hiérarchie.
Ce qu'on en garde pour une page web lue sur un téléphone : cibles de 44 × 44 pt, texte qui grossit avec le réglage
du téléphone, mode sombre complet, chaque commande nommée pour VoiceOver ; ce qu'on écarte : les gestes natifs, les
barres d'onglets, SF Symbols (une page web n'est pas une app iOS).
- Cibles de 44 px (C1 ; la n°370 tient le seuil WCAG de 24 px, la HIG vise 44) ; les boutons dans les figures (repères
  de 16 px) sont la famille à reprendre dans la source commune.
- Le texte en `rem`/`em`, jamais en `px` fixe pour le corps, pour suivre le réglage du téléphone (à lire dans la source).
- La page est sombre par construction (fond marine) : vérifier qu'aucun bloc neuf n'est clair sur clair (`controle_axe.mjs`).
Mesuré : C1, M1 ; `controle_axe.mjs`, `controle_tactile.py` (16 px au toucher).

### 6. Microinteractions (Saffer) — déclencheur, règles, retour, boucles
*L'idée* : un petit geste bien fini (cocher, vérifier, écouter) fait la différence entre une page qu'on tolère et une
page qu'on aime : un déclencheur visible qui montre son état, des règles simples, un retour sous 100 ms proportionné,
pas de mode caché, et une interaction qui s'allège avec l'usage.
- Le bouton 🔊 montre-t-il qu'il joue (`aria-pressed`, texte « Pause ») ? Le « Plus lent » son état ?
- Un volet replié dit-il qu'il se replie (`summary` avec son triangle) ; une case cochée se voit-elle sans la couleur
  seule (n°119) ?
- Le retour arrive-t-il sans délai, sans animation longue, et dit-il la suite (« quoi faire ensuite ») ?
- Pas de mode invisible : en mission forcée, l'élève sait-il qu'il est en mission (barre, numéro d'étape) ?
Mesuré : S1 ; `controle_mouvement.py`, `controle_focus_visible.py`. À l'œil : les états des commandes.

### 7. « Top design » (agences primées) — l'intention
*L'idée* : rien par défaut, rien par accident ; la typographie est le design ; l'espace est une arme. Ce qu'on en
garde : **chaque choix se justifie** (un ton de bleu, une taille, un espacement : pourquoi ?). Ce qu'on écarte, par
règle d'or : les courbes d'animation signées, le défilement personnalisé, les curseurs dessinés, la « tension
asymétrique » — pour un élève qui lit mal, une page prévisible vaut mieux qu'une page qui surprend (n°331, n°M1).
- Y a-t-il une valeur, une seule, qui ne se justifie pas (un rouge de plus, une taille de police orpheline, T4) ?
- Le premier écran donne-t-il envie de lire — un visuel, un titre, une phrase — ou une grille de commandes (D1) ?
Mesuré : T4, D1, `controle_jetons_couleurs.py` (n°381). À l'œil : l'intention.

### 8. Lean UX (Gothelf) — des hypothèses, pas des avis
*L'idée* : un design est une hypothèse (« si nous faisons X, les élèves feront Y, et nous le verrons à Z ») qu'on
teste au plus bas coût, et qu'on sait avoir invalidée. Dans le dépôt, c'est **la règle en essai** (n°147) : une règle
neuve se mesure avant de refuser quoi que ce soit, et la mesure en classe la valide ou la défait.
- Un chantier de design proposé par cet audit dit-il quel comportement d'élève changera, et quelle mesure le verra ?
- Une règle en essai depuis plus d'un mois sans mesure en classe est-elle encore une hypothèse, ou un avis ?
Pas d'outil : une question à poser aux « Décisions pour Pascal » de chaque audit.

### 9. La revue à la Steve Jobs — partir de l'élève, pas de la fonctionnalité
*L'idée* : « commencer par l'expérience et remonter à la technique » ; une chose que la page doit faire, dite en une
phrase ; la valeur atteinte en trois gestes ; le relecteur essaie à froid, sur le vrai appareil, sans qu'on lui
raconte ; on coupe ce qui ne sert pas la chose.
- Peut-on dire en une phrase ce que l'élève doit faire sur cette page ? Est-ce la première chose qu'il voit ?
- Combien de gestes avant la première action utile (ouvrir, lire la consigne, répondre) ? Plus de trois = à couper.
- L'audit a-t-il **ouvert la page à 390 px et joué le premier écran** avant de lire le code ? (skill `eleve-qui-ne-lit-pas`)
- Qu'est-ce qu'on retire sans que l'élève perde quoi que ce soit ?
Pas d'outil : la capture à 390 px, jouée, et une phrase par page.

## Démarche d'un audit du design

1. `node _outils/audit_design.mjs --json <f>` sur les pages visées (séquences et TP : sans argument) ; lire le résumé,
   puis **ranger les constats par famille de source** (un composant commun, un gabarit, un générateur) avant de
   compter les pages : 64 cibles de 16 px dans une page sont un seul bouton d'un seul composant.
2. Choisir six pages témoins (deux par thème, dont un TP) ; capture à 390 px du premier écran, puis de l'écran d'une
   activité ; passer les neuf regards sur chaque capture, une ligne par regard, et un score sur 10 par regard comme
   les skills d'origine (le nombre de questions satisfaites, ramené sur 10) — le score ne sert qu'à comparer d'une
   semaine à l'autre.
3. Écrire le rapport dans `docs/audits/` : résumé chiffré, familles, les six témoins lus, puis les chantiers dans
   l'ordre — **source commune d'abord** (composant, gabarit, générateur), page ensuite — chacun avec l'hypothèse Lean
   (quel comportement, quelle mesure) et le contrôle qui le vérifiera.
4. Avant de livrer une correction : le banc du lot, `audit_design.mjs` sur la page, et les contrôles du site que toute
   vague rejoue (`controle-qualite-lot`).

## Sources (idées, pas de code)

`wondelai/skills`, plugin `ux-design` (MIT, Wondel.ai sp. z o.o., commit `a060189`) : `refactoring-ui`,
`web-typography`, `ux-heuristics`, `design-everyday-things`, `ios-hig-design`, `microinteractions`, `top-design`,
`lean-ux`, `steve-jobs-design-review` — qui résument A. Wathan et S. Schoger (*Refactoring UI*), M. Butterick
(*Practical Typography*), S. Krug (*Don't Make Me Think*), J. Nielsen (dix heuristiques), D. Norman (*The Design of
Everyday Things*), Apple (HIG), D. Saffer (*Microinteractions*), J. Gothelf et J. Seiden (*Lean UX*). Les deux skills
du plugin laissés de côté (`hooked-ux`, `improve-retention`) parlent d'habitude et de rétention d'un produit : rien pour
une page de cours.

## Complément C1 proposé — lire ce qui est vraiment visible dans chaque cadre (01/01/2027)

Le zéro débordement de la page ne suffit pas : une étiquette ou une colonne peut être coupée par `overflow:hidden` à l'intérieur d'une carte. Regarder à 390×844 puis 1280×900, à l'ouverture et après interaction. Mesurer les rectangles du viewport **et du conteneur visible**, les scrollWidth/clientWidth, le bord droit des contenus, la position du pied de Mission. Un cadre défilable volontaire est nommé, utilisable au clavier et au toucher ; une coupure invisible ne passe pas.

- Accueil fractionné uniquement si le volume le justifie : une unité de sens (repères, situation, problème/hypothèses, outil, parcours), étapes numérotées et reprise du dernier écran. Lire la fin et le début de deux écrans successifs : jamais « M. » / « Firmin », mot coupé, pronom sans référent, consigne amputée. Le texte et la voix d'origine restent à l'identique ; si une petite correction est nécessaire, la faire approuver et vérifier la référence audio.
- Identité lisible : étiquettes CRCN/niveau/compétences se replient dans le cadre, texte entier ; pas d'ellipsis cachant un code. Les couleurs sémantiques et les quatre piliers restent.
- Tableau de lecture : au téléphone, réutiliser la recette sémantique de cartes **à source unique**, étiquettes dérivées des en-têtes existants. Garder toutes les lignes/colonnes, ordre, unités, liens, abréviations et définitions. S'il y a des éléments inline (PIR/LED), garder le texte et ces éléments dans le même item de grille. Contrôler 16 px visés pour le texte courant, 12 px plancher pour le document graphique lorsqu'il est agrandissable ; pas de réduction du corps pour cacher une coupure. Sur grand écran, conserver le vrai tableau et sa structure. Ne pas convertir les tableaux interactifs ou les simulateurs dynamiques à l'aveugle.
- Pendant l'accueil uniquement, masquer les commandes sans rapport immédiat (footer/téléchargement répété), jamais les contrôles en séance ni une option hors connexion nécessaire. Le retour Page complète restitue le gabarit natif.

**Exemples réels** : réseau CRCN x767 pour écran 390 avant, x370 après ; serre « M. Firmin » réuni ; lampadaire accueil 4/5 : trois colonnes auparavant dont la fin coupée, trois cartes à 390, neuf cellules à 16 px et x60–333 ; à 1280 le tableau natif x197–1083. Ces preuves sont des tests d'ergonomie, pas encore des résultats d'apprentissage ni un contrôle lecteur d'écran. En fin de lot : captures du début et de la fin de chaque carte/cadre, pas uniquement de la page du haut.
