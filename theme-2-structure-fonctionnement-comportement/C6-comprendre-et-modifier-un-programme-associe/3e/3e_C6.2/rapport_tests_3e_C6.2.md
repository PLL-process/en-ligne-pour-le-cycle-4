# Rapport de tests — 3e_C6.2 « L'auto-test de la station »

**Date** 08/08/2026 · **Agent** Fable (Thème 2) · **Branche** `fable/theme-2/lot-algorigrammes-3e`

Ce rapport ne déclare **que des tests réellement exécutés**. La suite est reproductible :

```
python3 tests_3e_C6.2.py     # depuis ce dossier, Playwright + Chromium
```

## Résultat : 22 / 22 tests passés

| Test exécuté | Résultat |
|---|---|
| séquence : aucune erreur JS au chargement | ✅ passé |
| séquence : bandeau de tâches affiché (n°30) | ✅ passé |
| billet d'entrée : oriente sans sanctionner (n°26) | ✅ passé |
| banc d'essai : compte 2 défauts et ne redescend pas | ✅ passé |
| banc d'essai : détecte la défaillance silencieuse | ✅ passé |
| verrou expérientiel : l'activité 4 refuse sans les deux essais | ✅ passé |
| mode essentiel : bascule et masque le référentiel (n°29) | ✅ passé |
| sauvegarde puis restauration après rechargement | ✅ passé |
| onglets de séance : le bandeau suit la séance affichée | ✅ passé |
| blocs règle n°4 présents (entraînement + bonus) | ✅ passé |
| un seul bouton QCM dans toute la séquence | ✅ passé |
| n°34 : tout champ de saisie porte une étiquette | ✅ passé |
| n°34 : pas de défilement horizontal à 1280 px | ✅ passé |
| n°34 : pas de défilement horizontal à 420 px | ✅ passé |
| n°34 : le focus clavier reste visible (Tab) | ✅ passé |
| QCM : aucune erreur JS au chargement | ✅ passé |
| QCM : 30 questions | ✅ passé |
| QCM : 3 questions illustrées, alt renseigné | ✅ passé |
| QCM : bonnes réponses réparties sur A/B/C/D | ✅ passé |
| QCM : aucune réfutation en face de la bonne réponse | ✅ passé |
| QCM : chaque distracteur est réfuté | ✅ passé |
| QCM : les 5 champs obligatoires sont remplis partout | ✅ passé |

## Ce que la suite couvre, et ce qu'elle ne couvre pas

Elle couvre : l'absence d'erreur JavaScript sur les deux pages, le bandeau de tâches et son
suivi des onglets de séance, le billet d'entrée sans note et son message d'orientation, le banc
d'essai (comptage à deux pannes, détection de la défaillance silencieuse), le verrou
expérientiel de l'activité 4, le mode essentiel, la sauvegarde et la restauration après
rechargement, les blocs de la règle n°4, l'unicité du bouton QCM, l'étiquetage de tous les
champs de saisie, l'absence de défilement horizontal à 1280 px et à 420 px, la persistance du
focus clavier, puis côté QCM le compte de questions, les figures et leurs alternatives, la
répartition des bonnes réponses sur A/B/C/D, l'absence de réfutation en face de la bonne
réponse, la réfutation de chaque distracteur et la présence des cinq champs de correction.

Elle ne couvre **pas** : le rendu à l'impression A4, le contraste mesuré point par point, la
lecture réelle par un lecteur d'écran, et le comportement sous zoom navigateur à 200 %. Ces
quatre points de la check-list n°34 n'ont pas été vérifiés automatiquement — ils sont donc
déclarés **non vérifiés**, et non « conformes ».

## Vérificateur des règles d'or

```
python3 _outils/verif_regles_audit.py theme-2-.../C6-.../3e/
```

Sur `sequence_3e_C6.2_auto_test_station.html` : **7 règles sur 7 au vert** — n°23 (144 min
annoncés plus 10 de marge de service, pour 165 disponibles), n°26, n°29, n°30, n°31 (5 versions
étayées pour 5 zones de rédaction), n°33, n°34.

## Écarts assumés dans le dossier

`sequence_algorigrammes_dnb.html`, la banque d'entraînement héritée, reste signalée en échec sur
la règle n°29 : elle n'est pas bâtie sur le gabarit maison, et l'outil de rétrofit a refusé de la
traiter plutôt que d'y poser un mode essentiel à moitié câblé. Elle n'est pas modifiée ici ; son
statut devient **ressource d'entraînement**, ce qui est la vérité, et non « séquence incomplète ».

## Correction faite au passage

Le lien « ⌂ Accueil » de la séquence pointait cinq niveaux au-dessus du dossier au lieu de
quatre, et ne menait donc nulle part. Corrigé. Le même défaut existe dans
`qcm_book-train.html` (lot 4e_C4.1, déjà fusionné) : corrigé également, puisqu'il s'agit d'un
lien mort dans un lot dont je suis l'auteur.

## Reprise du 28/11/2026 — quatre questions sur document de plus, et un billet de sortie (n°345, n°330)

- `python3 tests_3e_C6.2.py` : **27 / 27** (cinq tests neufs : le billet existe à la séance 3, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; au QCM, au moins six questions sur document, chaque document décrit ; `documents_qcm.py --verifier` à
  jour. Le test des questions illustrées passe de 3 à 7). `node tests_regle_311_3e_C6.2.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `balayer_questions_qcm.mjs
  --apres` : 30 questions, 7 illustrées, 0 écart. Contrôles des QCM (aides comprises), des schémas (0 ✘ ; deux ⚠
  anciens sur `trace_banc_essai.svg`), de l'aération, des règles d'or, du squelette, du mode mission, des liens et des
  statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 3 vigilance(s) ; 0 lien(s) logique(s) ; 10 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 35 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_3e_C6.2.json`) : 13 mots — ouverture : 5, séance 1 : 4, séance 2 : 4. 0 renvoient au vocabulaire commun, 8 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 5 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 11 posée(s) (algorithme, boucle, comportement, compteur, initialiser, organe). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **79 gras dans le fil du texte.** 64 gardés, dont 23 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **12 retirés** (le mot reste, la balise part) : « vérifie », « Il se teste tout seul, tous les… », « nouvelle fonctionnalité », « C'est toi qui vas l'écrire. », « Aucune note », « donnée », « une fois la boucle finie », « avant », « une fois tout testé », « l'ordre et l'indentation portent du sens », « Quelle valeur change », « information exploitable par la personne qui la… ».
- **3 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 3 vigilances (« totalement indépendant », « l'indentation compte », « que »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 (nuit) — Les quatre formes à côté de chaque question (n°331)

- **Activité 2** : cinq questions sur l'algorigramme n'avaient rien à montrer. « Les quatre formes » les accompagne, avec la consigne de garder sa feuille sous les yeux. Le dessin de référence reste dans la correction : on conçoit d'abord.
- **Mode mission** : « 👥 Seul ou à plusieurs » se lit au départ, plus au-dessus de six questions. À 1 280 × 720, on ne voyait que l'énoncé, tout en bas ; on voit maintenant la question et trois réponses et demie.
- `tests_3e_C6.2.py` 27 / 27 ; n°311 34 / 34 ; DNB 54 / 54. Quatre pages A4, comme avant (la figure s'imprime à 6 cm).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran, une classe.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 3 lignes) ; identifier (s1, 1 ligne) ; décrire (s3, 1 ligne) ; relever (ouverture, 1 ligne). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
