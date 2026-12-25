# Rapport de tests — 5e_C7.4 « L'indicateur du hall »

Tests **réels**, joués dans un navigateur Chromium par Playwright, sur les fichiers du lot tels
qu'ils sont livrés. Les scripts sont dans ce dossier : on peut les rejouer, et cette page est la
sortie de la dernière exécution, recopiée telle quelle.


> **Correction du 31/08/2026 — le verrou expérientiel s'ouvrait en partie au chargement.**
> `_outils/controle_verrous.mjs`, écrit ce jour-là, ouvre chaque séquence du dépôt dans un
> navigateur **neuf** et lit `window.__exp` juste après le chargement. Cette page en portait
> déjà `stock` et la source sélectionnée par défaut dans `src` **avant tout geste** : la fonction d'affichage du banc était appelée à
> l'initialisation, et elle enregistrait ce qu'elle affichait. Le verrou « les cinq sources » n'en réclamait donc plus que quatre. La fonction ne trace plus que
> sur un geste ; vérifié après correction : `__exp` est **vide** à l'ouverture, et le verrou
> s'ouvre normalement dès les manipulations réelles (règles d'or n°226 et n°265).

> **Correction du 30/10/2026 — le capteur de présence du sac tire 0,5 mA, pas 2 mA.** C'est un
> contact que le sac enfonce (bouton Grove) : 5 V à travers 10 kΩ. `energie.py` (ses trois copies,
> restées identiques) et toutes les pages du lot sont alignés : **2,78 Wh par jour** au lieu de
> 2,85 — le total exact, 2,775, arrondi au centième « demi vers le haut » comme au collège :
> `energie.py` et le banc appliquent désormais cette règle, là où un arrondi machine écrivait
> 2,77. La pile 9 V tient une journée de classe (10 h de fonctionnement ; « 24 h » jusqu'au 10/12/2026, corrigé), les quatre piles AA 45 h, l'accu 34 h ; le panneau
> suffit toujours (3,7 Wh pour 2,78). Les deux suites ci-dessous ont été rejouées ce jour-là.
```bash
node tests_5e_C7.4_sequence.mjs "$PWD/sequence_5e_C7.4_indicateur-du-hall.html" 5e "$PWD/reponses_5e_C7.4.json"
node tests_5e_C7.4_qcm.mjs      "$PWD/qcm_5e_C7.4_indicateur-du-hall.html" 5e_C7.4 5e_C3.1 sequence_5e_C7.4_indicateur-du-hall.html
python3 energie.py          # recalcule toutes les valeurs du banc
```

---

## 1. Séquence — **34 / 34**

```
✅ charge sans erreur JS
✅ aucune requête échouée
✅ aucune boîte modale
✅ le total du jour est juste — 2,78 Wh
✅ autant de lignes que de consommateurs — 5
✅ pile 9 V : énergie stockée 4,95 Wh — 4,95 Wh
✅ pile 9 V : rendement 56 % (5 V ÷ 9 V) — 56 %
✅ pile 9 V : énergie utile 2,8 Wh — 2,8 Wh
✅ pile 9 V : autonomie annoncée — 🔋 Autonomie : 10 heures de fonctionnement  (2,8 Wh utiles ÷ 2,78 Wh par jour)
✅ 4 AA : rendement 83 % (5 V ÷ 6 V) — 83 %
✅ accu : énergie utile 9,4 Wh — 9,4 Wh
✅ secteur : autonomie illimitée — ⚡ Autonomie illimitée — tant qu'il y a du réseau.
✅ panneau : le verdict raisonne en Wh PAR JOUR — 3,7 Wh PAR JOUR
✅ panneau : il suffit à ce montage — ☀ Il récolte 3,7 Wh par jour pour 2,78 consommés : il suffit, avec 33 % de marge.
✅ éteindre la carte fait chuter le total — 2,78 Wh → 0,53 Wh
✅ la ligne éteinte est barrée
✅ la barre donne la part exacte de la carte — 81.0811
✅ verrou des cinq sources ouvert
✅ verrou « un consommateur éteint » ouvert
✅ bandeau de durée présent — ⏱ 2 séances de 55 min
✅ un seul bouton QCM
✅ hypothèse d’entrée présente
✅ encadré de sécurité TBT présent
✅ les trois versions A/B/C sont annoncées
✅ aucun marqueur de gabarit non remplacé
✅ activité 0 validée (2/2) — 🎉 Activité validée — 2/2. Ouvre la correction pour comparer.
✅ activité 1 validée (6/6) — 🎉 Activité validée — 6/6. Ouvre la correction pour comparer.
✅ activité 2 validée (5/5) — 🎉 Activité validée — 5/5. Ouvre la correction pour comparer.
✅ activité 3 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 4 validée (4/4) — 🎉 Activité validée — 4/4. Ouvre la correction pour comparer.
✅ activité 5 validée (1/1) — 🎉 Activité validée — 1/1. Ouvre la correction pour comparer.
✅ un relevé approximatif est refusé (3) — 🟡 4/5 — les encoches ✘ te montrent où regard
✅ les réponses survivent au rechargement — rel1 = 12,5
✅ les verrous survivent au rechargement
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
✅ 20 questions sur 5e_C7.4 — {"5e_C7.4":20,"5e_C3.1":10}
✅ 10 questions sur 5e_C3.1 — {"5e_C7.4":20,"5e_C3.1":10}
✅ les deux codes dépassent le seuil de 5 questions
✅ bonnes réponses réparties sur les 4 positions — 8/7/7/8
✅ aucune bonne réponse détachée par sa longueur — 0
✅ écart moyen de longueur sous 5 caractères — 0.9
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
✅ le lien vers la séquence pointe le bon fichier — sequence_5e_C7.4_indicateur-du-hall.html
✅ la progression survit au rechargement — 30
✅ aucune boîte modale sur tout le parcours
```

## 3. Les valeurs du banc — recalculées, pas recopiées

Consommation du montage : **2,78 Wh par jour**.

```
2.78 Wh/jour
   Carte Arduino UNO                45 mA ×     10 h =  2.250 Wh  (81.1 %)
   DEL indicatrice                  10 mA ×     10 h =  0.500 Wh  (18.0 %)
   Capteur de présence du sac      0.5 mA ×     10 h =  0.025 Wh  ( 0.9 %)
   autonomies :
      Pile 9 V alcaline                  1.01 jour(s) = 10 h de fonctionnement
      4 piles AA alcalines               4.50 jour(s) = 45 h de fonctionnement
      Accu Li-ion 18650 rechargeable     3.39 jour(s) = 34 h de fonctionnement
      Secteur — adaptateur USB scellé    illimitée tant qu'il y a du réseau
      Panneau solaire 1 W crête + accu   suffit chaque jour (3.7 Wh récoltés pour 2.78 consommés)
```

Le rendement d'un régulateur linéaire vaut V<sub>sortie</sub> ÷ V<sub>entrée</sub> : 56 % pour
la pile 9 V, 83 % pour les quatre piles AA. Ce n'est pas un réglage, c'est de la physique.

## 4. Ce que ces tests ne prouvent pas

* Ils ne prouvent **rien sur le matériel réel** : le banc calcule à partir de valeurs
  constructeur usuelles. La version 🅰 mesure au multimètre, et ce sont ces mesures qui font foi.
* Ils ne prouvent rien sur la **qualité des justifications rédigées** : le vérificateur compte
  des caractères et des lignes. C'est écrit dans la page, à l'élève.
* Ils ne prouvent rien sur ce qui se passe **en classe**. Un test vert dit que la page fait ce
  qu'elle annonce, pas qu'un élève apprend.

## 5. Reprise du 04/11/2026 — la séquence passe à onglets (vague n°311, sur le modèle du pilote 4e_C8.1)

Deux séances à onglets : séance 1 = ouverture + activités 0 et 1 ; séance 2 = activités 2, 3 et 4, réinvestissement, synthèse,
Bonus, bilan, QCM. L'ouverture, dont l'encadré Sécurité, est repliée dans le volet « 📖 Rappel » dès la séance 2 ; l'en-tête de
la séance 2 rappelle la très basse tension. Le banc d'énergie sert aux deux séances : un seul nœud, rangé dans la séance
ouverte, sous son en-tête ; « (volts) » est rendu à la question 1 de l'activité 0, que le banc emportait (n°312). Une barre
d'outils (« 🖨 Imprimer / PDF ») est posée. La clôture est complétée : un corrigé replié par défi du Bonus (pile : 180 jours ×
3,50 € = 630 € ; Martinique : le panneau suffit tant qu'il reste environ 4 h d'équivalent plein soleil ; dynamo), et
« Je me positionne » sur 5e_C3.1 (appui).

- `node tests_regle_311_5e_C7.4.mjs` (relais du thème 3 → banc commun) : **34 / 34**.
- `node tests_5e_C7.4_sequence.mjs …` : **35 / 35** (34 avant) — les activités de la séance 2 s'ouvrent par leur onglet ; un
  test ajouté (deux séances, le volet). `node tests_5e_C7.4_qcm.mjs …` : **32 / 32** (inchangé).
- `controle_squelette.mjs` : 0 défaut (D1 à D6), aucun « à rédiger », aucun signalement.
- Verts : `controle_impression.mjs`, `controle_verrous.mjs`, `controle_hors_ligne.mjs`, `controle_contraste_liens.mjs`,
  `controle_impression_papier.py`, `controle_regles_visibles.py`, `controle_liens.py`, `controle_hierarchie.py`,
  `controle_unites.py`, `controle_sigles.py`, `controle_navigation_seances.py`, `controle_mode_essentiel.py`,
  `controle_competences.py`. Fiche papier (`banc_papier.py`) : une fiche par séance, sans champ d'écran ni texte pâle.
- `verif_regles_audit.py` : les mêmes ✘ qu'avant la reprise (vérifié sur `main`), hors périmètre de cette vague.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Révision du 15/11/2026 (ligne 50 du suivi) — gabarit commun, chaîne d'énergie, grille, mode mission

Migration au gabarit commun (`migrer_gabarit_306.py`, étayage dans `etayage_sequence_5e_C7.4_indicateur-du-hall.json`) :
17 listes en boutons radio, la liste des sources du banc déclarée commande (`data-interface`). L'activité 1 se joue
dans la chaîne d'énergie de l'indicateur (`_outils/chaine_a_completer/`, dessin `hall`) : six cases, cinq étiquettes
réutilisables (énergie chimique, électrique, lumineuse, mécanique, thermique). La grille de l'activité 4 est lettrée,
avec une réponse de trop. Le mode mission reçoit 53 pourquoi et 4 indices (`mission_5e_C7.4.json`). Bonus et note
technique du banc repliés ; aération 16 → 0.

- `node tests_5e_C7.4_sequence.mjs "$PWD/sequence_5e_C7.4_indicateur-du-hall.html" 5e "$PWD/reponses_5e_C7.4.json"` : **35 / 35**
  (34 / 35 sur `main` : le banc attendait « 1/1 » sous le réinvestissement, la page dit « Réponse enregistrée » pour
  une réponse libre. Shim `_groupesRadio(page)` en tête du banc ; `reponses_5e_C7.4.json` : les réponses de
  l'activité 1 sont maintenant les étiquettes de la chaîne).
- `node tests_5e_C7.4_qcm.mjs "$PWD/qcm_5e_C7.4_indicateur-du-hall.html" 5e_C7.4 5e_C3.1 sequence_5e_C7.4_indicateur-du-hall.html` : **32 / 32**.
- `node tests_regle_311_5e_C7.4.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `controle_chaine_a_completer.py`, `controle_ordre_propositions.py`, `controle_unites.py` : verts. `verif_regles_audit.py` : 0 ✘. `audit_aeration.py --strict` : 0.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## Reprise du 27/11/2026 — sept questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_5e_C7.4_sequence.mjs "$PWD/sequence_5e_C7.4_indicateur-du-hall.html" 5e "$PWD/reponses_5e_C7.4.json"` :
  **40 / 40** (cinq tests neufs : le billet existe ; deux zones gardées et deux versions étayées ; deux critères, des
  contre-exemples, aucun bouton ; juste avant le Bonus ; la réponse survit au rechargement).
- `node tests_5e_C7.4_qcm.mjs "$PWD/qcm_5e_C7.4_indicateur-du-hall.html" 5e_C7.4 5e_C3.1 sequence_5e_C7.4_indicateur-du-hall.html` :
  **35 / 35** (« aucune image héritée » remplacé par quatre tests : au moins six questions sur document, chaque
  document un `doc_` du lot présent dans `Images/`, une description qui dit ses nombres, `documents_qcm.py --verifier`
  à jour de `energie.py`).
- `node tests_regle_311_5e_C7.4.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `controle_annee_precedente.py` : 0.
- `controle_unites.py` : 0 (les deux documents nommaient « V » sans « volts » au premier passage ; corrigé).
- `balayer_questions_qcm.mjs --apres` : 30 questions jouées à 390 px, 7 illustrées, 90 écrans d'aide, 0 écart.
- `controle_schemas.mjs` : 0 ✘, 0 ⚠ ; les deux documents regardés à 312 px de large (une colonne trop étroite,
  « Capteur du sac » contre « 0,5 mA », a été élargie).
- Contrôles des QCM (banque, en-tête, effectifs, sigles, indices, cohérence, aides) : verts ; `verif_regles_audit.py`,
  `audit_aeration.py --strict`, `controle_squelette.mjs`, mode mission, `controle_liens.py`, `controle_statut.py` : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C7.4_sequence.mjs →  40 / 40
- tests_regle_311_5e_C7.4.mjs →  ══ 5e_C7.4 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 3 notion(s) — forme d'énergie, pile, très basse tension ; 2 vigilance(s) ; 0 lien(s) logique(s) ; 3 verbe(s) de consigne ; 1 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Reste à juger à la main** : 13 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **81 gras dans le fil du texte.** 67 gardés, dont 42 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **13 retirés** (le mot reste, la balise part) : « Repérer, c'est lire ; choisir, c'est décider. », « notre », « c'est l'adaptateur USB fermé », « Côté élève, il n'y a que du… », « Elles ne sont pas notées et ne… », « Passe les cinq sources en revue », « le même », « même indicateur », « mais il n'y a pas de prise… », « Quelle source choisis-tu maintenant, et pourquoi la… », « le même », « le même », « le même ».
- **5 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 4 vigilances (« par jour », « jamais la prise », « que du 5 V », « pas de prise ») ; 1 verbe de consigne (« Passe »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 12 lignes) ; décrire (ouverture, 2 lignes) ; relever (s2, 4 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
