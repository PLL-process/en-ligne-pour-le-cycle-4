# Rapport de tests — lot Shenzhen 3e_C3.1 à C3.4

**Date** 08/08/2026 · **Agent** Fable · **Branche** `fable/theme-1/lot-shenzhen-3e-C3`


> **Correction du 31/08/2026 — la suite de ce lot était rouge, et c'est le test qui avait tort.**
> Réexécutée ce jour-là (personne ne l'avait relancée depuis sa livraison), elle échouait sur
> « séquence : hors ligne, aucune ressource distante (n°40) ». La cause n'était pas dans la
> page : le contrôle cherchait la chaîne `http://` dans le HTML sérialisé, où **chaque SVG en
> ligne porte son `xmlns="http://www.w3.org/2000/svg"** — un identifiant d'espace de noms, que
> nul navigateur ne va chercher. Le contrôle regarde désormais ce que la page **irait charger**
> (`src`, `link href`, `object data`, `iframe`, `use`), sans les hyperliens, qui ont le droit
> d'être distants. Vérifié dans les deux sens : la suite passe, et elle redevient rouge si l'on
> injecte une vraie ressource distante dans la page.
>
> ```
> 30 / 30 tests passés
> ```
```
python3 tests_3e_C3.1-C3.4_shenzhen.py     # depuis ce dossier, Playwright + Chromium
```

## Résultat : 30 / 30 tests passés

**Séquence** — aucune erreur JavaScript · aucune ressource distante (n°40) · bandeau de tâches
(n°30) · 9 zones de rédaction pour 9 versions étayées (n°31) · chaque champ étiqueté (n°34) ·
alternative longue sur la figure · billet d'entrée sans note (n°26) · **verrou de la liste** :
l'activité 1 exige une liste nommant les trois familles, et se valide une fois écrite ·
**verrou de la grille** en activité 2 · mode essentiel qui masque référentiel et corrections en
laissant les versions étayées visibles · sauvegarde et restauration · blocs de la règle n°4 · un
seul bouton QCM · aucun défilement horizontal à 1280 ni à 390 px.

**QCM** — aucune erreur JavaScript · aucune ressource distante · 30 questions · 1 illustrée avec
alternative longue · réponses réparties 8/7/7/8 · aucune réfutation en face de la bonne réponse ·
chaque distracteur réfuté · les quatre codes couverts · les cinq champs de correction remplis.

## Vérificateur des règles d'or

**7 règles sur 7 au vert** — n°23 (145 min annoncés plus 10 de marge pour 220 disponibles), n°26,
n°29, n°30, n°31, n°33, n°34.

## Un défaut trouvé par les tests, pour la deuxième fois

Quatre réfutations de distracteurs étaient **trop courtes** — « Aucun lien. », « Rien ne le
garantit. » Le même contrôle qui les avait attrapées dans le lot de 4e les a rejetées ici. Elles
ont été réécrites pour dire *pourquoi* la réponse est fausse.

C'est un défaut que je reproduis : quand une réponse fausse me paraît évidente, j'écris une
réfutation courte. Or c'est exactement là qu'un élève a besoin d'explication. Le test compense un
biais que la relecture ne voit pas.

## Ce que la suite ne couvre pas

Impression A4, contraste mesuré, lecteur d'écran réel, zoom 200 % : **non vérifiés**, donc **non
déclarés conformes**. Le travail au tableur de la séance 2 et la mise en œuvre réelle du protocole
de la séance 3 se font hors de la page et ne sont pas testables automatiquement ; les traces
attendues sont décrites dans la séquence et dans la synthèse professeur.

## Ajout du 09/09/2026 — le vérificateur de l'activité 3 est désormais testé

L'audit externe du 08/09 (points A01/A02) a relevé que le vérificateur de l'activité 3 acceptait
une production sur sa seule longueur. Deux cas sont ajoutés au banc : une production conforme
(mesures chiffrées avec unité, ou protocole à cinq étapes avec unité, appareil et conditions
constantes) est validée ; une production longue mais creuse ne l'est pas. Ce qui n'est toujours
pas testé : que la mesure ait vraiment été faite en classe — cela se relève en salle.

## Révision du 15/11/2026 (révision des trois thèmes, 56)

- `python3 tests_3e_C3.1-C3.4_shenzhen.py` : **37 / 37** ; le banc suit les bonnes réponses raccourcies.
- `node tests_regle_311_3e_C3.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus ; 78 pourquoi sur 78 mauvaises propositions, chacun avec son étape suivante (`enrichir.py --etapes` : 0 sans étape).
- `verif_regles_audit.py` : 0 ✘ ; `audit_aeration.py --strict` (séquence et atelier) : 0 ; `controle_ordre_propositions.py`, `controle_unites.py` : verts ; `incrustations.py --verifier --seq 3e_C3.1` : à jour.
- `mesurer_charge.mjs` : 1 136 · 1 181 · 425 · 823 mots visibles (Bonus replié), chaque séance sous le repère.
- `banc_rappels_cdc.py` (ateliers des représentations) : **302 / 302** — le banc déplie désormais un rappel replié, comme l'élève (`shenzhen-3e` et `hangzhou-4e` échouaient sur ce point) ; `banc_ateliers.py besoin` : **128 / 128**.
- Non testé : la lecture par un élève en classe ; le rendu sur un autre navigateur que Chromium.

## Ajout du 21/11/2026 — audit du thème 1 : le QCM se lit seul, la séquence se ferme par un billet de sortie

Règles d'or n°343 (une question se lit seule), n°344 (ce qui est annoncé est cité en entier), n°345 (un QCM fait
lire des documents) et n°330 (la preuve faite seul).

- **QCM.** 6 questions retouchées : cinq se lisent sur document (le coût sur dix ans, les cases vides, la performance qui se paie, le relevé d'une journée, les baisses additionnées) ; « Dans ce projet, le pilier social… » devient une question qui se lit seule ; « au gramme près » ne se dit plus d'une température. 1 → 6 questions sur document.
- **Billet de sortie** (fin de la dernière séance, ~5 min, avant le Bonus) : le bruit à la cantine. Deux réponses écrites, chacune
  avec sa version étayée ; une correction complète avec ses critères. Il ne valide rien.

Exécuté le 21/11/2026 :
- `python3 tests_3e_C3.1-C3.4_shenzhen.py` : **38 / 38** — dont le test du billet (deux zones sauvegardées, deux versions étayées,
  deux critères, avant le Bonus, aucun bouton) et le nouveau compte des questions sur document ;
- `node _outils/mode_mission/banc_generique.mjs` : la séquence jouée écran par écran à 390 px, aucun refus, le billet
  est un écran de la dernière séance ;
- `python3 _outils/controle_question_seule.py` : aucun refus sur le QCM (S1 à S4, E1) ;
- `python3 _outils/document_qcm.py documents_qcm_3e_C3.1.json --verifier` : les documents sont ceux des données ;
- les questions sur document regardées à 390 px dans le QCM (aucun débordement, l'image se charge).

Non testé : que le billet soit fait seul et sans aide — cela se voit en classe ; la lecture des réponses écrites
revient au professeur.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_regle_311_3e_C3.1.mjs →  ══ 3e_C3.1 : 34 / 34 tests réussis ══
- tests_3e_C3.1-C3.4_shenzhen.py →  38 / 38 tests passés
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 1 notion(s) — OST ; 3 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 1 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 71 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **247 gras dans le fil du texte.** 234 gardés, dont 98 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **10 retirés** (le mot reste, la balise part) : « aucune proposition », « trouver ce qu'il est possible de faire », « Aucune note », « ton », « Dans chaque case du dessin vide, choisis… », « Reconnais-les sur le local des serveurs du… », « Établis la liste des OST qui pourraient… », « Complète cette ligne du cahier des charges… », « colonne par colonne », « Complète la colonne Flexibilité du cahier des… ».
- **4 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 3 vigilances (« aucune solution », « sans solution », « et ») ; 1 verbe de consigne (« Complète »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 (soir) — Les indices IP : la règle juste, et la bonne explication du mot

- Atelier incrusté des exigences : « chacun doit être au moins égal » laissait passer IP67 pour IP65. La séquence reprend le texte
  de l'atelier, corrigé le 21/12 : « IP67 seul ne démontre pas la protection contre les jets ».
- La bulle de « IP » disait « Internet Protocol » : elle dit « indice de protection d'un boîtier, contre la poussière et l'eau ».
- `tests_3e_C3.1-C3.4_shenzhen.py` 39 / 39, n°311 34 / 34, `incrustations.py --verifier` : à jour.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Le vocabulaire de la séquence

Réponse de Pascal du 25/12/2026 (« 2. réécris ») : cette séquence n'avait pas de vocabulaire ; son lexique ne portait que les notions du QCM.
Skill `lexique-sequence` : les mots techniques et les mots simplement difficiles, chacun à la séance où l'élève le rencontre d'abord.
Un mot déjà défini dans un autre lexique du dépôt garde **la même définition** (l'exemple propre à l'autre séquence est retiré) ;
un mot neuf est défini d'après la page elle-même, citée en source.

- **Ce lot** : 61 mots : 52 repris d'un lexique du dépôt, même définition ; 3 écrits pour ce lot (solution, climatiseur, solution passive) ; 6 par renvoi au vocabulaire commun (système technique, comparer, identifier, objet technique, OST, relever).
- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est bien dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `tests_generer_lexique.py` 34/34 ; `controle_relief.py --strict` sans écart ; contrôles de la page et bancs du lot.
- **Non vérifié** : la lecture par des élèves ; le choix des mots reste à relire par Pascal (en cas de doute, le mot est entré).

## 25/12/2026 — Un mot, une seule définition

Le vocabulaire livré ce matin définissait « cycle de vie », que le QCM du lot définit déjà sous le même nom, à un article près (« La fonction technique », « Une exigence »…). Le lexique portait donc deux textes pour un même mot. Le mot du vocabulaire est retiré : il reste la phrase du QCM, mot pour mot (skill `lexique-sequence`, « ne pas contredire le QCM »).

- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` : 0.

## 25/12/2026 — Le vocabulaire relu, emploi par emploi

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche »). Ce matin, le sens de chaque mot repris d'un autre lexique n'avait été jugé que sur son **premier** emploi. Chaque mot repris est relu ici sur ses premiers emplois (trois à six, dans l'ordre de la page), puis, pour les mots simples, sur un emploi dans chaque séance où il revient ; un mot dont la définition ne dit pas le sens de la page est retiré, rangé à la bonne séance ou redéfini.

- **« niveau » rangé à la séance 1** (au lieu de l'ouverture) : à l'ouverture le mot désigne un niveau de compétence ; le sens défini, celui du cahier des charges, commence à la séance 1 (« ce que l'objet doit faire, et à quel niveau »). *Corrigé le soir même : la première relecture l'avait rangé à la séance 2, où le mot est expliqué ; une seconde lecture, séance par séance, a montré qu'il sert déjà dans ce sens à la séance 1.*
- **« limite » rangé à la séance 4** (au lieu de la séance 1) : à la séance 1 le mot veut dire « le seuil » (« où est la limite ») ; le sens défini, la limite d'une solution, est celui de la séance 4.
- **« exigence » redéfini** : l'exemple « au moins 80 kg » venait d'une autre séquence : rien ne pèse 80 kg dans celle-ci. Avant : « Ce qu'il faut atteindre, avec son seuil : au moins 80 kg. » ; maintenant : « Ce qu'il faut atteindre, avec son seuil. »
- **« autonomie » redéfini** : l'exemple du drone venait d'une autre séquence : ici il s'agit de la station d'alerte, 72 heures sur batterie. Avant : « Le temps pendant lequel un appareil fonctionne sans être rechargé : l'autonomie d'un drone se compte en minutes. » ; maintenant : « Le temps pendant lequel un appareil fonctionne sans être rechargé. »

La page de la séquence n'est pas modifiée.

- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart.
- **Non vérifié** : la lecture par des élèves.
