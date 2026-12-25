# Rapport de tests — lot Hangzhou 4e_C2.1 · C2.2

**Date** 8 août 2026 · **Suite** `tests_4e_C2.1-C2.2_hangzhou.py` (Playwright, Chromium 1280×900)
**Résultat** **60 / 60 tests passés**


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
> 60 / 60 tests passés
> ```
Ce rapport ne mentionne que des tests **réellement exécutés**. La suite est livrée avec le lot :
elle se relance depuis le dossier du lot par `python3 tests_4e_C2.1-C2.2_hangzhou.py`.

## Les données (5 tests)

C'est nouveau dans ce dépôt : la suite **vérifie les chiffres que la séquence affirme**, en relisant
les CSV. Si quelqu'un régénère les données sans refaire les corrigés, le test tombe.

| Ce qui a été vérifié | Résultat |
|---|---|
| 30 retraits × 5 étapes = 150 lignes | ✔ |
| « choisir » est bien la plus longue en moyenne (40 s) | ✔ |
| « déverrouiller » : 29 s de moyenne, **83 s au maximum** | ✔ |
| 9 reprises sur 30 à l'étape déverrouiller | ✔ |
| 12 verbatims, les 5 étapes représentées | ✔ |

## La séquence (32 tests)

| Ce qui a été vérifié | Résultat |
|---|---|
| Aucune erreur JavaScript au chargement ni pendant le parcours | ✔ |
| Hors ligne intégral : aucune ressource distante (n°40) | ✔ |
| Lien d'accueil résolu sur le fichier réel (n°11) | ✔ |
| Bandeau de tâches affiché et mis à jour par séance (n°30) | ✔ |
| 8 zones de rédaction, 8 versions étayées (n°31) | ✔ |
| Chaque champ porte une étiquette ou un `aria-label` (n°34) | ✔ |
| Les trois figures sont chargées, alternative longue (n°1) | ✔ |
| Le compteur annonce 4 activités et en compte 4 (n°39) | ✔ |
| Billet d'entrée : oriente sans note, hors progression (n°26) | ✔ |
| Mode essentiel, rappel d'hypothèse, sauvegarde restaurée | ✔ |
| Blocs « Prêt·e à t'entraîner » et « Bonus », **un seul** bouton QCM (n°4) | ✔ |

**Les quatre verrous de production, testés dans les deux sens :**

| Verrou | Refus vérifié | Validation vérifiée |
|---|---|---|
| Activité 1 — le relevé | un relevé **sans code de verbatim** est refusé | ✔ |
| Activité 2 — le graphique | dix valeurs et une lecture nommant les deux étapes exigées | ✔ |
| Activité 3 — l'algorigramme | un algorigramme **sans sortie d'échec** est refusé | ✔ |
| Activité 4 — les exigences | quatre exigences **d'une seule famille** sont refusées | ✔ |

## Les trois règles neuves (9 tests)

| Ce qui a été vérifié | Résultat |
|---|---|
| **n°43** — le corrigé du graphique est présent **et replié** | ✔ |
| **n°43** — le bloc Bonus porte un corrigé, qui traite les trois défis | ✔ |
| **n°44** — aucun badge ni bouton sans infobulle (0 élément nu) | ✔ |
| **n°44** — la légende des badges est lisible **sans survol** | ✔ |
| **n°44** — le mode essentiel est expliqué en clair | ✔ |
| **n°45** — au départ, le bouton vise le parcours complet | ✔ |
| **n°45** — après l'activité 1, il vise `#codes=C2.1` et annonce 15 questions | ✔ |
| **n°45** — les deux compétences faites, retour au parcours complet | ✔ |
| **n°45** — le QCM ouvert sur `#codes=C2.1` propose **15 questions du seul C2.1** | ✔ |

Les quatre arrivées possibles du QCM ont été ouvertes une par une, dans des contextes de navigateur
séparés : `#codes=C2.1`, `#codes=C2.2`, les deux codes, et sans ancre.

## Le QCM (8 tests)

| Ce qui a été vérifié | Résultat |
|---|---|
| Aucune erreur JavaScript | ✔ |
| 30 questions, 15 par code | ✔ |
| Bonnes réponses réparties A/B/C/D = **8 / 7 / 7 / 8** (graine 421) | ✔ |
| 5 questions illustrées | ✔ |
| Aucune réfutation de 20 caractères ou moins ; `d[r]` vide partout | ✔ |
| Explication, exemple, erreur classique et à-retenir sur chaque question | ✔ |
| Parcours complet : les 30 bonnes réponses acceptées | ✔ |
| Bilan par compétence affiché avec les deux codes | ✔ |

## Les synthèses (6 tests)

Élève et professeur : aucune erreur JavaScript, figures référencées au bon nombre (3 et 0), et
**tous les liens de navigation résolus sur des fichiers existants**.

## Un test rouge, et qui avait tort

Le contrôle « le corrigé du Bonus traite les trois défis » a d'abord échoué. Le corrigé était bien
là : le test lisait `inner_text` sur un `<details>` **replié**, qui n'expose que son `summary`.

C'est la **quatrième fois** que ce piège se présente dans ce dépôt. Le réflexe est désormais acquis
— chercher lequel des deux a tort avant de toucher au contenu — mais le piège, lui, ne s'use pas.
Le test lit maintenant `textContent`, et un commentaire dans le fichier dit pourquoi.

## Ce qui n'a pas été testé

- L'impression A4 : les feuilles `@media print` viennent du gabarit maison, mais aucune sortie
  papier n'a été produite ni relue.
- Un vrai lecteur d'écran : les `aria-label`, `title`, `aria-describedby` et les `desc` SVG sont en
  place et vérifiés dans le DOM, mais aucun test avec NVDA ou VoiceOver n'a été mené.
- Le comportement des **infobulles sur tablette** : c'est précisément parce qu'on ne peut pas s'y
  fier que la règle n°44 impose une mention en clair — mais la mention, elle, a été vérifiée.
- La séquence sur mobile réel : seule la fenêtre 1280×900 a été utilisée.

## Ajout du 21/11/2026 — audit du thème 1 : le QCM se lit seul, la séquence se ferme par un billet de sortie

Règles d'or n°343 (une question se lit seule), n°344 (ce qui est annoncé est cité en entier), n°345 (un QCM fait
lire des documents) et n°330 (la preuve faite seul).

- **QCM.** 7 questions retouchées : « au programme de 4e » et « dans notre travail » retirés des énoncés (n°343) ; « Les six familles » citées toutes les six, sans la figure qui les donnait (n°344) ; quatre questions de classement (« … relève de… ») se lisent avec les six familles et leurs questions sous les yeux, sans les exemples de la borne. 5 → 7 questions sur document.
- **Billet de sortie** (fin de la dernière séance, ~5 min, avant le Bonus) : la fontaine à eau de la cour. Deux réponses écrites, chacune
  avec sa version étayée ; une correction complète avec ses critères. Il ne valide rien.

Exécuté le 21/11/2026 :
- `python3 tests_4e_C2.1-C2.2_hangzhou.py` : **66 / 66** — dont le test du billet (deux zones sauvegardées, deux versions étayées,
  deux critères, avant le Bonus, aucun bouton) et le nouveau compte des questions sur document ;
- `node _outils/mode_mission/banc_generique.mjs` : la séquence jouée écran par écran à 390 px, aucun refus, le billet
  est un écran de la dernière séance ;
- `python3 _outils/controle_question_seule.py` : aucun refus sur le QCM (S1 à S4, E1) ;
- `python3 _outils/document_qcm.py documents_qcm_4e_C2.1.json --verifier` : les documents sont ceux des données ;
- les questions sur document regardées à 390 px dans le QCM (aucun débordement, l'image se charge).

Non testé : que le billet soit fait seul et sans aide — cela se voit en classe ; la lecture des réponses écrites
revient au professeur.

## Ajout du 21/11/2026 (soir) — la question 1 fait faire la compétence

Décision de Pascal (« oui pour tout »). « Décrire l'expérience d'un utilisateur, c'est aller… » récitait le programme.
La question 1 fait maintenant ranger une parole d'usager (« Je ne savais pas où poser ma carte… ») à son étape du
parcours, sur un document dessiné pour le téléphone : `Images/doc_parcours_cinq_etapes.svg`, les cinq étapes et ce que
fait l'usager à chacune (les libellés du fichier de données du lot). La planche `du_verbatim_a_l_algorigramme.svg`,
large de 900 unités, ne se lisait pas à 390 px ; elle reste sous la question 7, avec une description complète.
Notion renommée « De la parole à l'étape » (`qcm_aides_4e_C2.1.json`, aides reposées). `q.py` à l'identique : 0 écart.

Exécuté : banc 66 / 66 ; n°311 34 / 34 ; `controle_question_seule.py --strict` 0 refus ;
`balayer_questions_qcm.mjs --apres` sur le lot, 0 écart ; `controle_schemas.mjs` 0 ✘, aucun ⚠ sur le nouveau document ;
la question regardée à 390 px. Le QCM garde 7 questions illustrées, dont 5 sur un document dessiné pour le téléphone.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_regle_311_4e_C2.1.mjs →  ══ 4e_C2.1 : 34 / 34 tests réussis ══
- tests_4e_C2.1-C2.2_hangzhou.py →  66 / 66 tests passés
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 2 vigilance(s) ; 1 lien(s) logique(s) ; 7 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 105 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **288 gras dans le fil du texte.** 273 gardés, dont 96 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **13 retirés** (le mot reste, la balise part) : « Aucune note », « à quel moment du retrait cette personne… », « Choisis le croquis qui montre comment on… », « Dis ce qui ne va pas », « Coche ce qui rend le bon croquis… », « exigence », « à la fois la FP et une… », « avant », « unité », « Qu'est-ce que la borne B change pour… », « Complète ces deux lignes du cahier des… », « colonne par colonne », « qu'est-ce que la borne devrait garantir ».
- **3 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 vigilances (« sans unité », « et ») ; 1 verbe de consigne (« Complète »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — L'objet 3D à tourner, en rendu réaliste (n°397)

- `python3 tests_objet3d_hangzhou.py` : **78/78**, à 1 280 et 390 px : modèle dans ses limites de poids, rien de chargé avant le clic, page ouverte sans réseau, numéros, « Interroge-moi », zoom, retour, impression, sans WebGL, coupe.
- Au téléphone (390 px), l'objet et les films prennent maintenant 352 px de large, quels que soient les cadres autour d'eux.

Non exécuté : une vraie carte graphique, les postes du collège, un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 (nuit) — L'algorigramme se voit : les quatre formes, puis le corrigé dessiné (n°331, n°43)

- **Activité 3** : « Les quatre formes d'un algorigramme » remplace un paragraphe de cinq lignes et reste à côté de chaque question. Ses exemples viennent d'ailleurs : ils ne soufflent rien.
- **Correction** : l'algorigramme demandé était corrigé en six lignes de texte. Il est maintenant dessiné aussi, la reprise et la sortie d'échec visibles (`_generation/corrige_algorigramme_deverrouiller.py`).
- **Mode mission** : « 👥 Seul ou à plusieurs » se lit au départ, plus au-dessus de cinq questions.
- `tests_4e_C2.1-C2.2_hangzhou.py` 66 / 66 (il nomme maintenant ses figures au lieu de les compter) ; n°311 34 / 34 ; objet 3D 78 / 78. Norme ISO 5807 : aucun écart. Six pages A4, comme avant.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran, une classe.

## 25/12/2026 — contrôle numérique du graphique de l’activité 2 (Sentinelle, n°340)

- Les 150 lignes du CSV simulé (30 par étape) donnent les sommes 246, 427, 1194, 879 et 377 s, les moyennes arrondies 8, 14, 40, 29 et 13 s, les maximums 14, 27, 62, 83 et 23 s.
- Avant : dix nombres et la présence de deux mots suffisaient (maximum de 999 s accepté au lieu de 83 s ; Chrome Pages : 4/4 et 1/4 activités validées). Banc 9/15.
- Après : `node banc_mesures_graphique.mjs` 15/15, à partir du CSV relu indépendamment : deux valeurs par étape, erreurs ciblées, inversions et doublons refusés, décimaux et ordre des étapes libres, libellés explicites maximum puis moyenne acceptés, seuil 3/4 intact. Les phrases et le graphique restent des productions à relire, sans minimum arbitraire de caractères.
- Le retour sépare les quatre choix du contrôle des dix valeurs, sans révéler les bonnes mesures. La sauvegarde antérieure reste intacte ; la validation d'une activité 2 devenue fausse est remise à vérifier, et une juste demeure.
- Les questions, réponses, données, aides, corrections, lecteur des voix, films, modèles 3D, bloc Mission et 30 autres scripts sont inchangés. Syntaxe Node du script modifié vérifiée. Le test Playwright existant est aligné sur le nouveau retour ; son exécution intégrale locale reste non réalisée (binaire Chromium absent). Recette Chrome Pages après déploiement.

## 25/12/2026 — Le vocabulaire de la séquence

Réponse de Pascal du 25/12/2026 (« 2. réécris ») : cette séquence n'avait pas de vocabulaire ; son lexique ne portait que les notions du QCM.
Skill `lexique-sequence` : les mots techniques et les mots simplement difficiles, chacun à la séance où l'élève le rencontre d'abord.
Un mot déjà défini dans un autre lexique du dépôt garde **la même définition** (l'exemple propre à l'autre séquence est retiré) ;
un mot neuf est défini d'après la page elle-même, citée en source.

- **Ce lot** : 43 mots : 29 repris d'un lexique du dépôt, même définition ; 8 écrits pour ce lot (usager, borne, ressenti, langage naturel, croquis, contrainte, moyenne, pire cas) ; 6 par renvoi au vocabulaire commun (système technique, comparer, décrire, objet technique, identifier, relever).
- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est bien dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `tests_generer_lexique.py` 34/34 ; `controle_relief.py --strict` sans écart ; contrôles de la page et bancs du lot.
- **Non vérifié** : la lecture par des élèves ; le choix des mots reste à relire par Pascal (en cas de doute, le mot est entré).

## 25/12/2026 — Un mot, une seule définition

Le vocabulaire livré ce matin définissait « exigence », « sécurité », « langage naturel », « contrainte », que le QCM du lot définit déjà sous le même nom, à un article près (« La fonction technique », « Une exigence »…). Le lexique portait donc deux textes pour un même mot. Le mot du vocabulaire est retiré : il reste la phrase du QCM, mot pour mot (skill `lexique-sequence`, « ne pas contredire le QCM »).

- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` : 0.

## 25/12/2026 — Le vocabulaire relu, emploi par emploi

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche »). Ce matin, le sens de chaque mot repris d'un autre lexique n'avait été jugé que sur son **premier** emploi. Chaque mot repris est relu ici sur ses premiers emplois (trois à six, dans l'ordre de la page), puis, pour les mots simples, sur un emploi dans chaque séance où il revient ; un mot dont la définition ne dit pas le sens de la page est retiré, rangé à la bonne séance ou redéfini.

- **« condition » retiré** : la définition reprise est celle de la programmation (« une question qui a deux réponses, OUI ou NON ») ; ici le mot veut dire « ce que l'objet doit respecter » et « ce qui entoure un essai », et la page l'explique elle-même.
- **« niveau » rangé à la séance 3** (au lieu de l'ouverture) : avant la séance 3 le mot désigne la classe ou le niveau d'une aide ; le sens défini, celui du cahier des charges, commence à la séance 3.
- **« besoin » rangé à la séance 3** (au lieu de la séance 1) : à la séance 1 le mot n'est écrit que dans « pas besoin de savoir dessiner » ; le sens défini (« l'expression du besoin ») commence à la séance 3.

La page de la séquence n'est pas modifiée.

- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart.
- **Non vérifié** : la lecture par des élèves.
