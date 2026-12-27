# Rapport de tests — 5e_C1.5 + 5e_C1.6 « Le compte du club »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Cette page est la sortie de la dernière exécution, recopiée telle quelle.


> **Correction du 31/08/2026 — deux verrous expérientiels s'ouvraient au chargement.**
> `_outils/controle_verrous.mjs` ouvre chaque séquence du dépôt dans un navigateur **neuf** et
> lit `window.__exp` juste après le chargement. Cette page en portait **deux** avant tout
> geste : `anonyme` (un profil vide n'a aucun indice, donc la condition « zéro indice » était
> vraie d'emblée) et `regarde` (la fonction qui affiche ce que le profil laisse voir était
> appelée à l'initialisation). Les activités qui exigent « j'ai regardé ce que mon profil
> laisse voir » et « j'ai composé un profil anonyme » étaient donc déverrouillées avant que
> l'élève ait coché une seule case. `majPubli` et `regarder` prennent désormais un `tracer` et
> n'enregistrent que sur un geste ; l'initialisation passe `false`. Vérifié : `__exp` est
> **vide** à l'ouverture, et vaut `{anonyme, compose, regarde}` dès la première case cochée
> (règles d'or n°226 et n°265).
```bash
node tests_5e_C1.5-C1.6_sequence.mjs "$PWD/sequence_5e_C1.5-C1.6_le-compte-du-club.html" 5e reponses_5e_C1.5-C1.6.json
node tests_5e_C1.5-C1.6_qcm.mjs      "$PWD/qcm_5e_C1.5-C1.6_le-compte-du-club.html" 5e_C1.5 5e_C1.6 sequence_5e_C1.5-C1.6_le-compte-du-club.html 15 15
```

---

## 1. Séquence — **38 / 38**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ le banc part vide — [0,0]
✅ la publication du club compte 7 indices — [7,3]
✅ elle enfreint 3 règle(s) — [7,3]
✅ le banc énumère 9 constats — 9
✅ publier est refusé, et le banc dit pourquoi — Refusé — Droit à l'image : publier le visage d'une personne reconnaissable demande son acc
✅ « on retire le visage » → 6 indice(s) / 2 règle(s) — [6,2]
✅ « accord écrit des responsables légaux » → 6 indice(s) / 1 règle(s) — [6,1]
✅ « image sous licence CC BY, auteur cité » → 6 indice(s) / 0 règle(s) — [6,0]
✅ « on retire le nom et la classe » → 4 indice(s) / 0 règle(s) — [4,0]
✅ « on retire la rue, l'heure, le collège et la géolocalisation » → 0 indice(s) / 0 règle(s) — [0,0]
✅ la publication corrigée est acceptée — Publié. La photo montre le jardin connecté et rien d'autre :
✅ verrou « charge » ouvert
✅ verrou « regarde » ouvert
✅ verrou « compose » ouvert
✅ verrou « refuse » ouvert
✅ verrou « anonyme » ouvert
✅ verrou « legal » ouvert
✅ verrou « publie » ouvert
✅ bandeau de durée présent — ⏱ 3 séances de 55 min
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ encadré de règle de la séquence présent
✅ le numéro national est indiqué
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ activité 0 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 1 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 2 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 3 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 4 validée (7/7) — 🎉 Activité validée — 7/7. Ouvre la correction pour comparer.
✅ activité 5 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ une réponse fausse est refusée — 🟡 4/5 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a1q1 = son nom, sa classe et son collège le désignent toujours
✅ la publication survit au rechargement — jardin coché
✅ les verrous survivent au rechargement
```

## 2. QCM — **34 / 34**

> **Ce qui a changé le 02/09/2026.** La suite exigeait *« aucune image héritée du lot
> voisin »* — et le vérifiait en refusant **toute** image. Elle datait du jour où le
> commentaire du fichier annonçait « 3 illustrees » alors qu'il n'en portait aucune : la
> garde visait des images arrivées par copie du gabarit. Ce lot porte maintenant **une**
> image, la sienne, et la ligne dit enfin ce qu'elle voulait dire : une image, s'il y en a
> une, **vient du lot lui-même** (`Images/…`), porte un `alt` de plus de soixante caractères
> qui transcrit ce qui est visible, et **se charge réellement** (`naturalWidth > 0`).
> Deux contrôles de plus, et une garde qui n'interdit plus ce qu'elle devait seulement
> localiser : 32 → 34.

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ 30 questions — 30
✅ 4 options par question
✅ 3 réfutations par question
✅ la bonne réponse n’a pas de réfutation
✅ tous les champs du gabarit remplis
✅ aucune image héritée d’un autre lot — Images/licences_symboles.svg
✅ chaque image porte un alt qui transcrit ce qui est visible — 292 car.
✅ chaque image se charge réellement (naturalWidth > 0) — Images/licences_symboles.svg 660×240
✅ 30 notions distinctes — 30
✅ 15 questions sur 5e_C1.5 — {"5e_C1.5":15,"5e_C1.6":15}
✅ 15 questions sur 5e_C1.6 — {"5e_C1.5":15,"5e_C1.6":15}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 1.5
✅ une bonne réponse est déclarée correcte
✅ la correction déplie les trois réfutations
✅ la correction porte un « À retenir »
✅ une mauvaise réponse est déclarée incorrecte
✅ valider sans réponse n’ouvre aucune boîte modale
✅ valider sans réponse annonce et ne valide pas encore — Tu n'as choisi aucune réponse : elle comptera comme non répondue. — clique une seconde fois pour confirmer.
✅ le second clic valide bien
✅ « recommencer » n’ouvre aucune boîte modale
✅ « recommencer » demande confirmation sans rien effacer — 30
✅ le second clic remet bien à zéro — 0
✅ le mode « marquées » vide n’ouvre aucune boîte modale
✅ il affiche un bandeau à la place — Aucune question marquée « à revoir ». Utilise le bouton 🔖 sur une question.
✅ 30 bonnes réponses donnent 100 % — 100 %
✅ la note affichée est 20/20 — 20,0 /20
✅ le lien vers la séquence pointe le bon fichier — sequence_5e_C1.5-C1.6_le-compte-du-club.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours

34 / 34
```

## 3. Ce que ces tests vérifient de particulier

Cinq d'entre eux suivent **le compteur d'indices pas à pas**, et c'est là tout l'intérêt :

* la publication du club en compte **7**, et enfreint **3** règles ;
* retirer le visage : **6 indices** — un seul de moins, alors que c'est l'élément le plus visible ;
* obtenir l'accord écrit : **6 indices**, **1 règle**. *Le compteur d'indices ne bouge pas :*
  une autorisation rend licite, elle ne rend pas anonyme ;
* citer l'auteur de l'image sous CC BY : **0 règle** ;
* tout retirer sauf la photo du jardin : **0 indice**, et la publication est acceptée.

Un test qui se contenterait de vérifier « la publication est refusée » puis « la publication est
acceptée » passerait tout aussi bien — et ne prouverait rien du raisonnement que la séquence
demande. Ce sont les **valeurs intermédiaires** qui font la preuve.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur une publication réelle** : le banc simule, avec des personnes
  inventées. La version 🅰 le fait avec le compte du collège, et c'est elle qui engage.
* Ils ne prouvent rien sur la **qualité du texte rédigé** au réinvestissement : le vérificateur
  compte des caractères, et la page le dit à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe** — et cette séquence-là touche à des
  situations que des élèves vivent. Un test vert ne dit rien de cela.

## 5. Reprise du 04/11/2026 — la séquence passe à onglets (vague des séquences sans onglets)

La page était d'un seul tenant. Elle a maintenant trois séances à onglets (squelette n°306), le volet « 📖 Rappel » dès la
séance 2 (n°311) : séance 1 = ouverture + activités 0 et 1 ; séance 2 = activités 2 et 3 ; séance 3 = activité 4,
réinvestissement, synthèse, Bonus, bilan, QCM. Chaque séance a sa question directrice, son programme et son bouton vers la
suivante (n°101) ; l'onglet en cours est mémorisé. Le banc de publication reste **un seul** banc, hors du volet, qui suit
la séance ouverte et garde ce qui est coché. Le bilan reçoit « Comment j'ai travaillé » (seul manque relevé par
`controle_squelette`) ; la barre d'outils reçoit « 🖨 Imprimer / PDF ».

```bash
node tests_regle_311_5e_C1.5.mjs [--captures <dossier>]
```

```
✅ 1280 px : au chargement, le banc de publication (un seul nœud) est à sa place, dans l'activité 0 de la séance 1
✅ 1280 px : le sous-titre est visible hors du volet, à la séance 1 et à la séance 2
✅ 1280 px : un outil n'est pas du décor — .toolbar, #etabli hors du volet, visibles aux séances 1 et 2
✅ 1280 px : à la séance 2, le banc est juste après l'en-tête de la séance, avant l'activité 2
✅ 1280 px : déplacé, le banc garde son état (7 · une image trouvée sur un site, sans licence indiquée · 6 · 2 · 1)
✅ 1280 px : séance 2, le banc hors de sa carte ne déborde pas (0)
✅ 1280 px : à la séance 2, les onglets et l'en-tête de la séance sont dans le premier écran
✅ 1280 px : à la séance 3, le banc est juste avant le Bonus, avec son état
✅ 1280 px : retour à la séance 1, le banc retrouve sa place dans l'activité 0
✅ 1280 px : après rechargement (séance 2 mémorisée), le banc est de nouveau dans la séance 2 (séance s2, banc en s2)
✅ 1280 px : aucune erreur JS 
✅ 390 px : au chargement, le banc de publication (un seul nœud) est à sa place, dans l'activité 0 de la séance 1
✅ 390 px : le sous-titre est visible hors du volet, à la séance 1 et à la séance 2
✅ 390 px : un outil n'est pas du décor — .toolbar, #etabli hors du volet, visibles aux séances 1 et 2
✅ 390 px : à la séance 2, le banc est juste après l'en-tête de la séance, avant l'activité 2
✅ 390 px : déplacé, le banc garde son état (7 · une image trouvée sur un site, sans licence indiquée · 6 · 2 · 1)
✅ 390 px : séance 2, le banc hors de sa carte ne déborde pas (0)
✅ 390 px : à la séance 3, le banc est juste avant le Bonus, avec son état
✅ 390 px : retour à la séance 1, le banc retrouve sa place dans l'activité 0
✅ 390 px : après rechargement (séance 2 mémorisée), le banc est de nouveau dans la séance 2 (séance s2, banc en s2)
✅ 390 px : aucune erreur JS 
✅ sans JavaScript : la page reste d'un seul tenant (les trois séances à la suite, ni onglets ni boutons de séance), le banc dans l'activité 0
✅ lien direct #act4 : page chargée, volet replié, la cible à l'écran
✅ 1280 px : séance 1 = ouverture complète (6/6 titres, barre d'outils), sans volet
✅ 1280 px : séance 2 (s2) = volet « Rappel » replié, ouverture masquée
✅ 1280 px : séance 2 = titre, barre d'outils visible, badges masqués
✅ 1280 px : séance 2 sans défilement horizontal (0)
✅ 1280 px : séance dernière (s3) = volet « Rappel » replié, ouverture masquée
✅ 1280 px : séance dernière = titre, barre d'outils visible, badges masqués
✅ 1280 px : séance dernière sans défilement horizontal (0)
✅ 1280 px : clavier — Entrée sur le volet l'ouvre (ouverture et badges de nouveau visibles)
✅ 1280 px : ce qui a été saisi dans l'ouverture est conservé et visible dans le volet
✅ 1280 px : clavier — Espace referme le volet
✅ 1280 px : retour à la séance 1 : ouverture complète
✅ 1280 px : après rechargement (séance s3), le volet suit la séance
✅ 1280 px : la sauvegarde survit au rechargement
✅ 1280 px : aucune erreur JS 
✅ 390 px : séance 1 = ouverture complète (6/6 titres, barre d'outils), sans volet
✅ 390 px : séance 2 (s2) = volet « Rappel » replié, ouverture masquée
✅ 390 px : séance 2 = titre, barre d'outils visible, badges masqués
✅ 390 px : séance 2 sans défilement horizontal (0)
✅ 390 px : séance dernière (s3) = volet « Rappel » replié, ouverture masquée
✅ 390 px : séance dernière = titre, barre d'outils visible, badges masqués
✅ 390 px : séance dernière sans défilement horizontal (0)
✅ 390 px : clavier — Entrée sur le volet l'ouvre (ouverture et badges de nouveau visibles)
✅ 390 px : ce qui a été saisi dans l'ouverture est conservé et visible dans le volet
✅ 390 px : clavier — Espace referme le volet
✅ 390 px : retour à la séance 1 : ouverture complète
✅ 390 px : après rechargement (séance s3), le volet suit la séance
✅ 390 px : la sauvegarde survit au rechargement
✅ 390 px : aucune erreur JS 
✅ lien direct #act4 : ouvre s3, ouverture repliée
✅ lien direct #act0 : séance 1, ouverture complète
✅ sans JavaScript : ouverture et badges affichés, sans volet
✅ impression depuis s3 (fiche papier) : la séance seule, sans l'ouverture ni le bouton du volet
✅ après l'impression : le volet est replié de nouveau
✅ impression depuis la séance 1 (fiche papier) : l'ouverture, et l'en-tête qui porte Niveau 5e et 5e_C1.5

══ 5e_C1.5 : 34 / 34 tests réussis ══
```

- `tests_5e_C1.5-C1.6_sequence.mjs` : **38 / 38**, les mêmes lignes qu'avant. Un pas adapté : avant de remplir les champs
  d'une activité, le banc ouvre la séance qui la porte, comme l'élève.
- `tests_5e_C1.5-C1.6_qcm.mjs` : **34 / 34**, identique (le QCM n'a pas changé).
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- Avant et après, mêmes verdicts (0 refus) : `controle_hors_ligne`, `controle_contraste_liens`, `controle_hierarchie`,
  `controle_unites`, `controle_sigles`, `controle_impression_papier`, `controle_regles_visibles`, `controle_liens`,
  `controle_verrous`, `controle_impression` ; `verif_regles_audit.py` : 5 ✘ avant, 4 après, tous déjà là (n°29, 30, 34, 300). Le n°31 n'est plus
  relevé parce que la nouvelle zone « Comment j'ai travaillé » a sa version étayée ; les cinq zones d'avant n'en ont
  toujours pas.

- Fiche papier (`banc_papier.py`, PDF A4 de Chromium) : **3 fiches, une par séance, 10 pages en tout** ; aucun texte pâle,
  aucun champ d'écran imprimé, aucun grand fond foncé, aucune première page vide.

**Retouches du même jour.** Le `<title>` disait « Thème 3 » : il dit « Thème 1 ». La page a sa mission en une phrase sous
le titre (« 🎯 Ta mission : … », tirée de la situation et de la problématique), la ligne « Thème 1 · 5e — … » reste en
plus petit ; le banc n°311 la vérifie hors du volet aux séances 1 et 2. Le Bonus a un corrigé replié **par défi** : le
corrigé commun est réparti entre les deux, et chacun reçoit ses attendus et ses erreurs fréquentes (les chiffres cités
ont été relus sur les compteurs du banc : géolocalisation seule 1 indice, image non choisie 0 règle et publication
refusée, accord oral 7 indices et 2 règles). Après les retouches : n°311 **57 / 57**, séquence **38 / 38**, QCM
**34 / 34**, `controle_squelette` 0 défaut, aucun « à rédiger ».

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 21/11/2026 — Une question se lit seule : le QCM relu question par question, et le billet de sortie

- Les questions 2 et 29 parlaient du « compte du club » sans dire qu'il est partagé à six : l'énoncé le dit. La question 18 renvoyait au « banc » de la séquence ; la 22 avait un leurre sur « le compteur d'indices du banc » : retirés.

- Cinq questions de plus sur document (1 → 6, n°345) : la publication de Maël (19, 22), les propriétés d'une photo, position comprise (17), la fiche d'une image sous licence CC BY-NC (9, 14).

- Le banc de séquence échouait déjà sur `main` : il attendait « 1/1 » à l'activité 5, qui n'est plus notée aux mots-clés (n°340) et répond « Réponse enregistrée… ». L'attendu de `reponses_5e_C1.5-C1.6.json` suit.

- **Billet de sortie** (n°330), à la fin de la dernière séance, juste avant le Bonus : l'affiche de la fête du collège. Deux réponses écrites, chacune sa version étayée ; une correction avec ses deux critères et ses contre-exemples ; aucun bouton. Le banc le vérifie.

Exécuté : Banc de séquence 39 / 39 ; banc du QCM 34 / 34 ; n°311 34 / 34. `node _outils/balayer_questions_qcm.mjs --apres` sur les huit QCM de C1 : 247 questions jouées à 390 px, 741 écrans d'aide après une réponse fausse, 0 écart. `controle_question_seule.py --strict` : 0 refus ; le thème 1 n'a plus de chantier D1 ni P1. Mode mission joué (`banc_generique.mjs`) : aucun refus. La dernière séance compte maintenant 1368 mots visibles (repère : 1 200 ; `mesurer_charge.mjs`).

Non fait : les questions n'ont pas été essayées en classe.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C1.5-C1.6_sequence.mjs →  39 / 39
- tests_regle_311_5e_C1.5.mjs → /tmp/claude-0/-home-claude/e8b29bf1-6ef7-513a-8241-8f60896367dc/scratchpad/rp/lot.sh: line 22: dossier: No such file or directory
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 4 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 21 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script). Banc(s) rouge(s) avant aussi : tests_5e_C1.5-C1.6_qcm.mjs .

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **113 gras dans le fil du texte.** 102 gardés, dont 61 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **11 retirés** (le mot reste, la balise part) : « Six élèves, un seul compte, un seul… », « Tout le monde a trouvé ça très… », « Ne tape jamais un vrai mot de… », « retirer un élément », « Elles ne sont pas notées et ne… », « Le banc de publication : coche ce… », « le même », « le même », « être en règle et être discret sont… », « le même », « le même ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 vigilances (« Ne tape jamais », « ne veut pas dire »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.
- **Déjà rouge avant la passe, même résultat : tests_5e_C1.5-C1.6_qcm.mjs.** Ces contrôles ont été rejoués sur la page d'avant : même résultat, le tri n'y change rien.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 (soir) — Trois bonnes réponses ne se voient plus à leur longueur

- QCM : « Un mot de passe partagé », « Ce que le compte partagé ne distingue pas », « Ce que les traces permettent d'établir » :
  la bonne réponse a la longueur des autres. Ordre et bonne réponse inchangés. Liste avant / après au journal.
- `tests_5e_C1.5-C1.6_qcm.mjs` : 34 / 34 (il était rouge sur ce point). Séquence 39 / 39, n°311 34 / 34.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Le vocabulaire de la séquence

Réponse de Pascal du 25/12/2026 (« 2. réécris ») : cette séquence n'avait pas de vocabulaire ; son lexique ne portait que les notions du QCM.
Skill `lexique-sequence` : les mots techniques et les mots simplement difficiles, chacun à la séance où l'élève le rencontre d'abord.
Un mot déjà défini dans un autre lexique du dépôt garde **la même définition** (l'exemple propre à l'autre séquence est retiré) ;
un mot neuf est défini d'après la page elle-même, citée en source.

- **Ce lot** : 23 mots : 5 repris d'un lexique du dépôt, même définition ; 13 écrits pour ce lot (compte, mot de passe, publication, réseau social, indice, auteur, ENT, métadonnée, licence, droit à l'image, domaine public, identifiant, rôle) ; 5 par renvoi au vocabulaire commun (système technique, comparer, identifier, relever, décrire).
- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est bien dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `tests_generer_lexique.py` 34/34 ; `controle_relief.py --strict` sans écart ; contrôles de la page et bancs du lot.
- **Non vérifié** : la lecture par des élèves ; le choix des mots reste à relire par Pascal (en cas de doute, le mot est entré).

## 25/12/2026 — Le vocabulaire relu, emploi par emploi

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche »). Ce matin, le sens de chaque mot repris d'un autre lexique n'avait été jugé que sur son **premier** emploi. Chaque mot repris est relu ici sur ses premiers emplois (trois à six, dans l'ordre de la page), puis, pour les mots simples, sur un emploi dans chaque séance où il revient ; un mot dont la définition ne dit pas le sens de la page est retiré, rangé à la bonne séance ou redéfini.

- **« relever » retiré** : le verbe « relever » n'est écrit nulle part dans la séquence : seul le nom « relevé » y est, et il a sa définition.
- **« géolocalisation » redéfini** : la définition reprise disait « envoyée sur le réseau » ; dans cette séquence, la position est d'abord écrite dans le fichier de la photo. Avant : « La position d'un appareil, envoyée sur le réseau. En anglais : geolocation. » ; maintenant : « La position d'un appareil sur la Terre. Un téléphone peut l'écrire dans le fichier d'une photo, ou l'envoyer sur le réseau. En anglais : geolocation. »

La page de la séquence n'est pas modifiée.

- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart.
- **Non vérifié** : la lecture par des élèves.


## 27/12/2026 — Situation déclenchante, illustration premium

- Original montré avant création, résultat présenté et explicitement validé par Pascal à 16 h 26. Image initiale préservée.
- PNG final effectivement décodé (1536 × 1024), SHA256 `1ed63381da0487f30fec3449ac06efdc23656481b99a73202d11b2541886abeb`. Contrôle visuel : collégiens fictifs, écran marqué « Brouillon » et « Publier », photos fictives du jardin et tournesol, aucune donnée privée ni mot de passe ; aucun téléphone individuel. Aucun indice sur les critères de publication.
- Comparaison textuelle réversible : seule la figure d'ouverture change (src, alt, source en légende), 20 scripts strictement identiques, 306 attributs src/href/poster/id, un seul src différent. Questions, manipulations, corrigés, simulations, synthèses, voix et autres médias préservés.
- Non rejoués dans cette passe avant publication : bancs historiques, hors ligne et tablette réelle.
