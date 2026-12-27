# Rapport de tests — 5e_C7.3 « Le banc de la cour »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Cette page est la sortie de la dernière exécution, recopiée telle quelle —
les scripts et le jeu de réponses sont dans ce dossier, on peut tout rejouer.

```bash
node tests_5e_C7.3_sequence.mjs "$PWD/sequence_5e_C7.3_banc-de-la-cour.html" 5e reponses_5e_C7.3.json
node tests_5e_C7.3_qcm.mjs      "$PWD/qcm_5e_C7.3_banc-de-la-cour.html" 5e_C7.3 5e_C4.4 sequence_5e_C7.3_banc-de-la-cour.html
```

---

## 1. Séquence — **41 / 41**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ aucun verrou ouvert à l’ouverture de la page
✅ un seul établi dans la page
✅ aucun identifiant en double
✅ les seuils sont écrits à la française — 25 8 3 55 35
✅ « le cahier des charges tel qu'il est écrit » : 2 retenu(s) — lu 2
✅ « le cahier des charges tel qu'il est écrit » : ce sont les bons — Bois — pin traité autoclave classe 4 · Bois — teck (ou bois exotique dense)
✅ « le cahier des charges tel qu'il est écrit » : le moins cher est 47 € — 47 €
✅ « le cahier des charges tel qu'il est écrit » : le verdict le dit — 2 candidats tiennent : Bois — pin traité autoclave classe 4 (47 €) · Bois — teck
✅ « le cahier des charges tel qu'il est écrit » : le verrou evalue s’ouvre
✅ « sans « température au soleil » » : 3 retenu(s) — lu 3
✅ « sans « température au soleil » » : ce sont les bons — Bois — pin traité autoclave classe 4 · Bois — teck (ou bois exotique dense) · PVC rigide (
✅ « sans « température au soleil » » : le verrou retireCritere s’ouvre
✅ « sans « tenue au soleil » ni « tenue au sel » » : 3 retenu(s) — lu 3
✅ « sans « tenue au soleil » ni « tenue au sel » » : ce sont les bons — Bois — pin non traité · Bois — pin traité autoclave classe 4 · Bois — teck (ou bois exotiq
✅ « sans « tenue au soleil » ni « tenue au sel » » : le moins cher est 26 € — 26 €
✅ « sans « tenue au soleil » ni « tenue au sel » » : le verrou retireCritere s’ouvre
✅ « cahier des charges remis » : 2 retenu(s) — lu 2
✅ « cahier des charges remis » : ce sont les bons — Bois — pin traité autoclave classe 4 · Bois — teck (ou bois exotique dense)
✅ « cahier des charges remis » : le verrou evalue s’ouvre
✅ bandeau de durée présent — ⏱ 2 séances de 55 min
✅ le bandeau annonce plus de temps que les activités n’en demandent — 110 contre 95
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ consigne de sécurité d’atelier présente
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ la formulation officielle est recopiée — Choisir un matériau parmi plusieurs prop
✅ activité 0 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 1 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 2 validée (7/7) — 🎉 Activité validée — 7/7. Ouvre la correction pour comparer.
✅ activité 3 validée (3/3) — 🎉 Activité validée — 3/3. Ouvre la correction pour comparer.
✅ activité 4 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ le verrou fermé refuse la validation — 🔒 Décoche d'abord au moins une exigence sur le banc et ré-é
✅ une réponse fausse est refusée — 🟡 4/5 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — a3j = Je retiens ce matériau parce qu'il tient toutes les exigences écrites du cahier des charges, et parce que le critère que j'ajoute pour trancher entre les derniers candidats est le coût sur la durée que nous avons fixée, et non le prix d'achat. Je dis aussi ce que ce choix engage ailleurs dans le projet, et qui en porte la charge.
✅ les seuils du banc survivent au rechargement — 55
✅ les verrous survivent au rechargement
✅ le tableau est reconstruit au rechargement
```

## 2. QCM — **32 / 32**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ 30 questions — 30
✅ 4 options par question
✅ 3 réfutations par question
✅ la bonne réponse n’a pas de réfutation
✅ tous les champs du gabarit remplis
✅ aucune image héritée du lot voisin
✅ 30 notions distinctes — 30
✅ 20 questions sur 5e_C7.3 — {"5e_C7.3":20,"5e_C4.4":10}
✅ 10 questions sur 5e_C4.4 — {"5e_C7.3":20,"5e_C4.4":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 0.8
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
✅ le lien vers la séquence pointe le bon fichier — sequence_5e_C7.3_banc-de-la-cour.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Ce que ces tests ont attrapé pendant la fabrication

* **le tableau affichait deux fois la masse.** « Masse de la pièce » est une exigence, donc
  une colonne — et le banc ajoutait par-dessus une colonne « Masse » générique. Deux en-têtes
  différents pour la même mesure : l'élève cherche ce qui les distingue, et il n'y a rien à
  trouver. La colonne générique n'apparaît plus que si la masse n'est pas une exigence ;
* **les seuils s'écrivaient à l'anglaise.** Le champ de la masse maximale affichait `1.2` au lieu
  de `1,2`. Le calcul acceptait les deux, l'élève n'en voit qu'un — et c'est celui qui est faux.

Et un troisième que **les tests ne pouvaient pas voir**, trouvé en recalculant les valeurs :
l'activité 2 demandait si l'économie de cent euros apportée par le PVC valait un banc brûlant.
**Il n'y avait pas d'économie.** Le PVC entre à 109,76 € quand le pin traité autoclave, déjà
retenu, coûte 46,82 € — les cent euros n'existaient que par rapport au *teck*, qui n'est pas le
candidat auquel il faut comparer. Tous les nombres étaient exacts et vérifiés ; c'était le point
de comparaison qui était faux. L'activité relève désormais **deux** chiffres par essai — le
nombre de retenus *et* le moins cher des retenus — et elle montre que le premier retrait n'en
change qu'un seul.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur les valeurs elles-mêmes**. Elles sont cohérentes entre elles et
  calculées par `materiaux.py` ; ce sont des ordres de grandeur, pas des fiches fournisseurs.
  La version 🅰 les remplace par des mesures ou des devis réels, et l'écart se commente.
* Ils ne prouvent rien sur la **qualité des phrases rédigées** : le vérificateur compte des
  caractères. C'est écrit dans la page, à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait ce
  qu'elle annonce, pas qu'un élève apprend.

## 5. Reprise du 04/11/2026 — la séquence passe à onglets (vague n°311, sur le modèle du pilote 4e_C8.1)

Deux séances à onglets : séance 1 = ouverture + activités 0 et 1 ; séance 2 = activités 2 et 3, réinvestissement, synthèse,
Bonus, bilan, QCM. L'ouverture est repliée dans le volet « 📖 Rappel » dès la séance 2. Le banc des matériaux sert aux deux
séances : un seul nœud (`#etabli`, toujours unique), rangé dans la séance ouverte, sous son en-tête. Une barre d'outils
(« 🖨 Imprimer / PDF ») est posée. La clôture est complétée : le corrigé replié du Bonus (le béton : trois exigences à toucher,
valeurs relues sur le banc), « Comment j'ai travaillé », et « Je me positionne » aux quatre niveaux du livret sur 5e_C7.3 et
5e_C4.4 (une réponse sur l'ancienne échelle se relit au niveau voisin).

- `node tests_regle_311_5e_C7.3.mjs` (relais du thème 3 → banc commun) : **34 / 34**.
- `node tests_5e_C7.3_sequence.mjs …` : **42 / 42** (41 avant) — les activités de la séance 2 s'ouvrent par leur onglet ; un
  test ajouté (deux séances, le volet). `node tests_5e_C7.3_qcm.mjs …` : **32 / 32** (inchangé).
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- Verts : `controle_impression.mjs`, `controle_verrous.mjs`, `controle_hors_ligne.mjs`, `controle_contraste_liens.mjs`,
  `controle_impression_papier.py`, `controle_regles_visibles.py`, `controle_liens.py`, `controle_hierarchie.py`,
  `controle_unites.py`, `controle_sigles.py`, `controle_navigation_seances.py`, `controle_mode_essentiel.py`,
  `controle_competences.py`. Fiche papier (`banc_papier.py`) : une fiche par séance, sans champ d'écran ni texte pâle.
- `verif_regles_audit.py` : les mêmes ✘ qu'avant la reprise (vérifié sur `main`), hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Révision du 15/11/2026 (ligne 49 du suivi) — gabarit commun, grilles, places, aération, mode mission

Migration au gabarit commun (`migrer_gabarit_306.py`, étayage dans `etayage_sequence_5e_C7.3_banc-de-la-cour.json`) :
15 listes en boutons radio, rangées en deux grilles lettrées (`grilles_radio.py`) ; mode essentiel, tableau de bord,
étiquettes, quatre versions étayées. Les réponses de la grille de l'activité 0 ne portent plus de pronom (« elle dit » /
« il ne dit » trahissait la ligne du prix) ; dans l'activité 1, l'acier et le béton ont chacun une seule réponse juste.
Une réponse de trop dans chaque grille, réfutée dans la correction ; 7 groupes mélangés, 9 propositions fausses
allongées. Le mode mission reçoit 47 pourquoi, 9 indices, 2 leurres (`mission_5e_C7.3.json`). La phrase de la fabrique
sous les renvois au banc est retirée ; le Bonus se replie ; aération 15 → 0.

- `node tests_5e_C7.3_sequence.mjs "$PWD/sequence_5e_C7.3_banc-de-la-cour.html" 5e reponses_5e_C7.3.json` : **42 / 42**
  (41 / 42 sur `main` : le banc attendait « 1/1 » sous le réinvestissement, la page dit « Réponse enregistrée » pour
  une réponse libre. Shim `_groupesRadio(page)` en tête du banc ; `reponses_5e_C7.3.json` accordé aux nouveaux textes).
- `node tests_5e_C7.3_qcm.mjs "$PWD/qcm_5e_C7.3_banc-de-la-cour.html" 5e_C7.3 5e_C4.4 sequence_5e_C7.3_banc-de-la-cour.html` : **32 / 32**.
- `node tests_regle_311_5e_C7.3.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_5e_C7.3_sequence.mjs "$PWD/sequence_5e_C7.3_banc-de-la-cour.html" 5e reponses_5e_C7.3.json` : **47 / 47**
  (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des contre-exemples,
  aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_5e_C7.3_qcm.mjs "$PWD/qcm_5e_C7.3_banc-de-la-cour.html" 5e_C7.3 5e_C4.4 sequence_5e_C7.3_banc-de-la-cour.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, chaque document
  un `doc_` du lot présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier` à jour du
  modèle).
- `node tests_regle_311_5e_C7.3.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : S1 à S4, E1, D1 et P1 à 0 (E1 était à 1 : la q13 annonçait
  « deux matériaux » sous trois critères ; elle les nomme). `controle_annee_precedente.py` : 0.
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 7 illustrées, 90 écrans d'aide, 0 écart.
- `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; les deux documents regardés à 312 px de large.
- Contrôles des QCM (banque, en-tête, effectifs, unités, sigles, indices, cohérence, aides, entraînement mélangé) : verts.
- `verif_regles_audit.py`, `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission (`enrichir.py
  --verifier-tout`, `banc_generique.mjs`), `controle_liens.py`, `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C7.3_sequence.mjs →  47 / 47
- tests_regle_311_5e_C7.3.mjs →  ══ 5e_C7.3 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 2 notion(s) — cahier des charges, caractéristique ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 2 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 17 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **81 gras dans le fil du texte.** 65 gardés, dont 39 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **15 retirés** (le mot reste, la balise part) : « pour quoi faire », « en quoi », « Les catalogues de fournisseurs ne disent presque… », « retirer une exigence », « Elles ne sont pas notées et ne… », « Le banc des matériaux : six candidats,… », « retirer », « deux chiffres à chaque fois », « le même », « laquelle tu ajoutes », « le même », « On compare au moins cher de ceux… », « Un cahier des charges qu'on assouplit jusqu'à… », « le même », « le même ».
- **1 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« Aucun n'est mauvais. »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 13 lignes) ; identifier (ouverture, 2 lignes) ; décrire (ouverture, 7 lignes) ; relever (s2, 1 ligne). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 27/12/2026 : illustration du banc de la cour validée par Pascal

- Contrôle ciblé : remplacement de l'unique figure réversible à l'identique ; 19 scripts inchangés ; un seul src modifié sur 236 attributs src/href/poster/id. Alt adapté, légende et situation-problème conservées, provenance IA actualisée. Trois bancs distincts visibles, élèves en lecture, discussion et partie d'échecs. Pas de téléphone, correction de l'anatomie du joueur à gauche du plateau, deux jambes et deux chaussures bien visibles. Aucun matériau recommandé.
- PNG final validé par Pascal : 1536 × 1024, SHA256 23ece5e3dd568954e3c932349bf66f1c3b169f1794cfa23876979f11779f0218. Ancienne image Canva intacte. Aucune modification du cahier des charges, des comparaisons de matériaux, des exercices, des réponses, des simulations, des voix. Nouvelle référence locale littérale, aucun changement de moteur commun.
- Tests 390 px, coupure réseau, bancs Playwright historiques non effectués avant fusion. Contrôle du déploiement ensuite.
