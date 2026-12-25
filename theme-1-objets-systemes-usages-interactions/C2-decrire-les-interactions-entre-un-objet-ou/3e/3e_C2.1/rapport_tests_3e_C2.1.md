# Rapport de tests — lot Pékin 3e_C2.1

**Date** 8 août 2026 · **Suite** `tests_3e_C2.1_pekin.py` (Playwright, Chromium 1280×900)
**Résultat** **54 / 54 tests passés**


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
> 54 / 54 tests passés
> ```
Ce rapport ne mentionne que des tests **réellement exécutés**. La suite est livrée avec le lot :
elle se relance depuis le dossier du lot par `python3 tests_3e_C2.1_pekin.py`.

## Les données (6 tests)

La suite vérifie les **chiffres que la séquence et les corrigés affirment**, en relisant les CSV.
Si quelqu'un régénère les données sans refaire les corrigés, le test tombe.

| Ce qui a été vérifié | Résultat |
|---|---|
| 40 observations, 8 abandons — soit 20 %, « un sur cinq » | ✔ |
| **Aucun habitué n'abandonne (0 %)** | ✔ |
| Touristes **43 %**, personnes âgées **50 %** | ✔ |
| Durée moyenne **77 s**, habitué **41 s**, personne âgée **123 s** | ✔ |
| 8 verbatims et 3 incidents | ✔ |
| **Les six modes offerts ont tous leur corrigé** (règle n°43 précisée) | ✔ |

Le dernier contrôle est nouveau et il vaut d'être signalé : il lit les fichiers de corrigé et vérifie
qu'aucun des six modes proposés à l'élève n'y manque. C'est la garantie mécanique de la précision
apportée à la règle n°43 — *un choix offert engage un corrigé par option*.

## La séquence (28 tests)

| Ce qui a été vérifié | Résultat |
|---|---|
| Aucune erreur JavaScript, hors ligne intégral (n°40), lien d'accueil valide (n°11) | ✔ |
| Bandeau de tâches (n°30), 8 zones de rédaction / 8 versions étayées (n°31) | ✔ |
| Étiquettes (n°34), alternatives longues sur les figures (n°1) | ✔ |
| Compteur : 4 activités annoncées, 4 comptées (n°39) | ✔ |
| **n°44** — aucun badge ni bouton sans infobulle, légende lisible sans survol | ✔ |
| **n°42** — l'ambiguïté de « choisis » est **dite à l'élève** | ✔ |
| La marche du C2 sur trois niveaux est écrite à l'élève | ✔ |
| Billet d'entrée sans note (n°26), sauvegarde restaurée, un seul bouton QCM (n°4) | ✔ |

**Les quatre verrous, testés dans les deux sens** — et trois d'entre eux avec un refus *spécifique* :

| Verrou | Le refus vérifié |
|---|---|
| Act. 1 — la lecture par profil | une lecture qui **ne nomme pas les extrêmes** est refusée |
| Act. 2 — le vocabulaire | tant que les six mots ne sont pas reliés : « on ne choisit pas parmi des mots qu'on ne connaît pas » |
| Act. 3 — l'algorigramme | quand **seul l'ordre** est faux : « tout y est, sauf l'essentiel » |
| Act. 4 — la défense | sans le troisième point : « une représentation qui ne cache rien n'a rien choisi » |

**n°43** : les planches de corrigé sont présentes **et repliées** ; le Bonus a le sien, et il traite
les trois défis. **n°45** : le bouton propose le parcours court tant que la séquence n'est pas
terminée, et le parcours complet une fois les quatre activités validées.

## Le QCM (11 tests)

30 questions · répartition A/B/C/D **8 / 7 / 7 / 8** (graine 317) · 5 illustrées · aucune réfutation
de 20 caractères ou moins · explication, exemple, erreur classique et à-retenir partout · parcours
complet des 30 accepté · bilan par compétence affiché.

Deux contrôles propres à ce lot : la question « lequel des six modes est le meilleur » a bien pour
réponse **« aucun »** ; et l'arrivée `#depart=court` ouvre bien **10 questions**, tandis que
l'arrivée sans ancre ouvre le parcours complet.

## Les synthèses (7 tests)

Élève et professeur : aucune erreur JavaScript, figures au bon nombre, tous les liens résolus. Et un
contrôle de contenu : **les deux variantes d'usage** — l'élève choisit / l'enseignant impose — sont
bien écrites dans la synthèse professeur.

## Un test rouge, et qui avait raison

Le contrôle « une lecture qui ne nomme pas les extrêmes est refusée » a d'abord échoué, et
**c'était le vérificateur de la séquence qui avait tort** — pas le test.

Mon expression cherchait `0 %` sans garde. Or « 0 % » se trouve aussi dans « **3**0 % » et
« 4**0** % » : une lecture fausse, qui donnait 5 % aux habitués et 30 % aux personnes âgées, était
donc **acceptée**. Le vérificateur validait une réponse erronée.

Corrigé par une garde de chiffre — `(?:^|[^0-9])0\s*%` — et un commentaire dans le fichier explique
pourquoi. C'est la première fois dans ce dépôt qu'un test rouge désigne un défaut du **vérificateur
pédagogique** et non du test lui-même : la leçon « chercher lequel des deux a tort » vaut donc dans
les deux sens.

## Ce qui n'a pas été testé

- L'impression A4 : les feuilles `@media print` viennent du gabarit maison, aucune sortie papier
  n'a été produite ni relue.
- Un vrai lecteur d'écran : `aria-label`, `title`, `aria-describedby` et `desc` SVG sont en place et
  vérifiés dans le DOM, mais aucun test avec NVDA ou VoiceOver n'a été mené.
- Les infobulles **sur tablette** : c'est parce qu'on ne peut pas s'y fier que la règle n°44 impose
  une mention en clair — la mention, elle, a été vérifiée.
- La séquence sur mobile réel : seule la fenêtre 1280×900 a été utilisée.
- La **variante B** (l'enseignant impose le mode) : elle ne demande aucune modification de la page,
  donc rien de mécanique à vérifier — mais elle n'a pas été essayée en classe.

## Ajout du 21/11/2026 — audit du thème 1 : le QCM se lit seul, la séquence se ferme par un billet de sortie

Règles d'or n°343 (une question se lit seule), n°344 (ce qui est annoncé est cité en entier), n°345 (un QCM fait
lire des documents) et n°330 (la preuve faite seul).

- **QCM.** 4 questions retouchées : les abandons par profil et par étape se lisent dans deux relevés affichés sous la question (n°343) ; « En 4e à Hangzhou » devient « Dans une autre étude » ; la bonne réponse de la pièce refusée retrouve son sens (« l'idée d'un refus par erreur : il recommence », comme le relevé d'incidents). 5 → 7 questions sur document.
- **Billet de sortie** (fin de la dernière séance, ~5 min, avant le Bonus) : la borne du self, qui refuse une carte sur dix. Deux réponses écrites, chacune
  avec sa version étayée ; une correction complète avec ses critères. Il ne valide rien.

Exécuté le 21/11/2026 :
- `python3 tests_3e_C2.1_pekin.py` : **59 / 59** — dont le test du billet (deux zones sauvegardées, deux versions étayées,
  deux critères, avant le Bonus, aucun bouton) et le nouveau compte des questions sur document ;
- `node _outils/mode_mission/banc_generique.mjs` : la séquence jouée écran par écran à 390 px, aucun refus, le billet
  est un écran de la dernière séance ;
- `python3 _outils/controle_question_seule.py` : aucun refus sur le QCM (S1 à S4, E1) ;
- `python3 _outils/document_qcm.py documents_qcm_3e_C2.1.json --verifier` : les documents sont ceux des données ;
- les questions sur document regardées à 390 px dans le QCM (aucun débordement, l'image se charge).

Non testé : que le billet soit fait seul et sans aide — cela se voit en classe ; la lecture des réponses écrites
revient au professeur.

## Ajout du 21/11/2026 (soir) — la question 17 fait faire la compétence

Décision de Pascal (« oui pour tout »). « Storyboard et carte d'empathie sont des mots venus du monde professionnel »
était une anecdote. La question 17 fait maintenant remplir une carte d'empathie : « elle repart sans titre » est un acte
observé (case « fait »), pas un ressenti. Notion renommée « Remplir une carte d'empathie » (`qcm_aides_3e_C2.1.json`,
aides reposées). `q.py` à l'identique : 0 écart. « Mon bilan personnel » à 7 minutes (séance 3) : validé par Pascal.

Exécuté : banc 59 / 59 ; n°311 34 / 34 ; `controle_question_seule.py --strict` 0 refus ;
`balayer_questions_qcm.mjs --apres` sur le lot, 0 écart ; la question regardée à 390 px.

## 28/11/2026 — Pilote de la reprise espacée (n°369, n°372, en essai)

- `controle_reprise_espacee.py --strict` sur la page : 2 séances n°2 et suivantes, 0 sans reprise, 0 bilan sans
  « flou ».
- `python3 tests_3e_C2.1_pekin.py` : **59 / 59**. `node tests_regle_311_3e_C2.1.mjs` : **34 / 34**. Mode mission
  (`banc_generique.mjs`) : aucun refus. `audit_aeration.py --strict` : vert.
- Joué au navigateur à 390 px : une mauvaise réponse en séance 2 donne son pourquoi et le lien « ↩ Relis
  l'activité 1 », qui ouvre bien l'activité 1 (dans la séance 1) ; deux bonnes réponses en séance 3 donnent
  « 2 / 2 » ; aucun défilement de côté (390 px) ; aucune erreur dans la console.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.


## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 2 lien(s) logique(s) ; 4 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 56 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **164 gras dans le fil du texte.** 158 gardés, dont 61 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **4 retirés** (le mot reste, la balise part) : « Aucune note », « On ne choisit pas parmi des mots… », « Pour chaque question, choisis le mode qui… », « un ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 vigilances (« jamais bon en soi », « jamais »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — L'objet 3D à tourner, en rendu réaliste (n°397)

- `python3 tests_objet3d_pekin.py` : **78/78**, à 1 280 et 390 px : modèle dans ses limites de poids, rien de chargé avant le clic, page ouverte sans réseau, numéros, « Interroge-moi », zoom, retour, impression, sans WebGL, coupe.
- Au téléphone (390 px), l'objet et les films prennent maintenant 352 px de large, quels que soient les cadres autour d'eux.

Non exécuté : une vraie carte graphique, les postes du collège, un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 25/12/2026 — contrôle numérique de l’activité 1 (Sentinelle, n°340)

- Source : les 40 observations simulées du CSV d’origine. Abandons/effectifs : habitués 0/14, occasionnels 1/9, touristes 3/7, personnes âgées 3/6, avec poussette 1/4. Les arrondis entiers sont 0, 11, 43, 50, 25 %.
- Avant : cinq noms et cinq signes « % » suffisaient à valider des taux incorrects. Chrome sur Pages : 99 % pour les occasionnels accepté, 4/4 et 1/4 activités validées. Banc JS extrait de la page : 6/12.
- Après : le banc `node banc_taux_abandon.mjs` (CSV relu indépendamment) passe 12/12 : permutations, taux erroné, doublons, absence, valeur négative, plusieurs taux, décimaux et phrase. Le calcul est vérifié sans imposer l’ordre des profils, et la phrase reste une production à relire. Le score des quatre choix est séparé du contrôle de l’activité.
- Les clés, propositions, seuil 3/4, données, correction, aides, ressources, voix, films, autres scripts et moteur Mission sont conservés. Une ancienne validation incorrecte est retirée sans effacer les réponses ; la validation correcte est conservée.
- Vérification syntaxique Node du seul script modifié : réussie. La suite intégrale Playwright locale n’a pas démarré (binaire Chromium absent). La recette Pages du candidat doit être faite après déploiement.

## 25/12/2026 — Le vocabulaire de la séquence

Réponse de Pascal du 25/12/2026 (« 2. réécris ») : cette séquence n'avait pas de vocabulaire ; son lexique ne portait que les notions du QCM.
Skill `lexique-sequence` : les mots techniques et les mots simplement difficiles, chacun à la séance où l'élève le rencontre d'abord.
Un mot déjà défini dans un autre lexique du dépôt garde **la même définition** (l'exemple propre à l'autre séquence est retiré) ;
un mot neuf est défini d'après la page elle-même, citée en source.

- **Ce lot** : 37 mots : 22 repris d'un lexique du dépôt, même définition ; 10 écrits pour ce lot (usager, borne, destinataire, décideur, mode de représentation, moyenne, taux d'abandon, incident, acteur, cas d'utilisation) ; 5 par renvoi au vocabulaire commun (objet technique, système technique, comparer, décrire, relever).
- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est bien dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `tests_generer_lexique.py` 34/34 ; `controle_relief.py --strict` sans écart ; contrôles de la page et bancs du lot.
- **Non vérifié** : la lecture par des élèves ; le choix des mots reste à relire par Pascal (en cas de doute, le mot est entré).

## 25/12/2026 — Le vocabulaire relu, emploi par emploi

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche »). Ce matin, le sens de chaque mot repris d'un autre lexique n'avait été jugé que sur son **premier** emploi. Chaque mot repris est relu ici sur ses premiers emplois (trois à six, dans l'ordre de la page), puis, pour les mots simples, sur un emploi dans chaque séance où il revient ; un mot dont la définition ne dit pas le sens de la page est retiré, rangé à la bonne séance ou redéfini.

- **« relever » retiré** : le verbe n'est écrit qu'une fois, dans un autre sens (« il ne relève pas du même remède ») ; le nom « relevé » a sa définition.
- **« exigence » rangé à la séance 1** (au lieu de l'ouverture) : à l'ouverture le mot n'est écrit que dans une note d'aide (« on retire l'obstacle de la rédaction, pas l'exigence ») ; le sens défini, celui du cahier des charges, commence à la séance 1.

La page de la séquence n'est pas modifiée.

- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart.
- **Non vérifié** : la lecture par des élèves.

## 25/12/2026 — Pékin 3e C2.1 : relecture déclarée des productions A2 et A4 (Sentinelle, n°340)

- Avant : une production concise et argumentée (193 caractères à A2, 136 à A4) était rejetée malgré tous les choix corrects ; des répétitions de mots-clés sans argument étaient acceptées. Le banc extrait du script donne 8/14.
- Après : les résultats objectifs (A2 : au moins 5/6 de vocabulaire et 10/12 au total ; A4 : 3/4, et exercice de représentation préalable réussi) restent inchangés. La production libre doit être non vide et relue par l'élève à l'aide de quatre critères A2 ou trois A4, sans prétendre corriger sa qualité. Le professeur juge l'argumentation. Les textes enregistrés sont conservés ; l'ancienne validation non relue est retirée. Modifier le texte ou décocher un critère retire la validation.
- Vérifié : `node banc_pekin.mjs`, 14/14, dont seuils, prérequis, texte vide, relecture incomplète et productions concises. Chrome Windows avant/après en contexte isolé (service worker bloqué, même origine, HTML candidat injecté dans la réponse) : ancien texte conservé, 0/4 et 0/3 avant relecture, dépôt concis valide, sauvegarde/rechargement et invalidation vérifiés ; page complète et 390 px, aucune erreur JS. Les captures avant/après sont conservées. La suite historique Python a été adaptée et sa syntaxe vérifiée ; exécution intégrale non réalisée (téléchargement des ressources arrêté par limite API 403). La recette sur Pages reste à effectuer après déploiement. Pas de test sur téléphone physique.
- Périmètre : uniquement A2/A4 de la séquence, banc ciblé, suite existante, rapport et journal. Ni médias, voix, films, relief, moteur commun, autres activités ni clés de réponses modifiés.
