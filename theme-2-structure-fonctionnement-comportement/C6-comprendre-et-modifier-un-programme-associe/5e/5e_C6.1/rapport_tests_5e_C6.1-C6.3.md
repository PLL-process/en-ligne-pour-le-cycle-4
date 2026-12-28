# Rapport de tests — Lot 5e_C6.1 → C6.3 « Programmer le lampadaire »

> **Mise à jour du 22/12/2026 — relecture ligne à ligne.** Programme par blocs redessiné sans les listes de données. La suite suit le nouveau verrou (seuil 30, puis plus de 45, à la même luminosité de 45 lux) : 39 / 39 ; `tests_regle_311` : 34 / 34 ; `tests_cle378` : 11 / 11 ; `tests_lampadaire_3d_programme` : 18 / 18. En mode mission, deux refus restent à la séance 2 (algorigramme), déjà là avant cette relecture.

**Suite** : `tests_5e_C6.1-C6.3.mjs`, livrée dans ce dossier · **Outil** : Playwright
(Chromium headless), viewport mobile 390 × 844 · **Rejouée le 31/08/2026** ·
**Verdict : 32 / 32 ✅**

```
cd theme-2-.../C6-.../5e/5e_C6.1 && node tests_5e_C6.1-C6.3.mjs
```

> **Ce que ce rapport disait avant le 31/08/2026.** Il portait 23 coches et les
> attribuait à un script nommé `tests_lot07.js` — qui n'a jamais été commité. Le
> relevé de `_outils/controle_rapports_tests.py` l'a mis en tête de la file des
> lots à payer ; la suite ci-dessus le paie (règles d'or n°259 et n°266). Les
> observations d'origine sont conservées plus bas, sous leur date.

> **Correction du 31/08/2026 — le verrou expérientiel s'ouvrait à moitié tout seul.**
> `_outils/controle_verrous.mjs` ouvre chaque séquence du dépôt dans un navigateur
> neuf et lit `window.__exp` juste après le chargement. Cette page en portait déjà la
> clé `defaut` **avant tout geste** : la fonction d'affichage du simulateur était
> appelée à l'initialisation et enregistrait l'état affiché comme une observation. Le
> verrou de l'activité 3 s'ouvrait donc en partie sans que l'élève ait rien manœuvré,
> ce que la règle d'or n°226 interdit. La fonction ne trace plus que sur un geste. Les
> contrôles 3, 9, 12, 14, 15 et 19 ci-dessous éprouvent maintenant les deux moitiés de
> ce verrou, dans les deux sens.

## Ce que la suite ne recopie pas

Aucune réponse attendue n'est écrite dans le script : elles sont extraites des
fonctions `CHECKS` de la page — **28 champs**, selon les deux conventions que ce lot
emploie, l'objet `att = {id: "valeur"}` **et** le champ numérique comparé à part,
`num("e1_7") === 30`. Ne lire que la première rendait 7 / 8 à une activité que la page
compte juste : une convention oubliée fait accuser la page à tort.

Les trois nombres de la mission (réglage d'origine, seuil minimal, luminosité) sont
lus dans le source de `majSim`, et les positions de curseur sont bornées par les `min`
et `max` réels des curseurs — la suite ne pilote pas des valeurs qu'elle aurait
décidées elle-même (règle d'or n°268).

## Séquence — 22 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 1 | Chargement, titre, les trois codes 5e_C6.1 / C6.2 / C6.3 annoncés | ✅ |
| 2 | Trois onglets de séance, bascule S3 puis S1 | ✅ |
| 3 | **Aucune expérience enregistrée au chargement** — `__exp` vide (n°226) | ✅ |
| 4 | 28 champs attendus extraits des `CHECKS` de la page | ✅ |
| 5 | Rappel d'hypothèse : caché tant que rien n'est écrit, puis affiché mot pour mot | ✅ |
| 6 | Activité 1 validée **8 / 8** (entrées, sorties, paramètres, états) | ✅ |
| 7 | Activité 2 validée **9 / 9** (six étapes + SI / ET / SINON) | ✅ |
| 8 | Formes de l'algorigramme **4 / 4** (parallélogramme pour l'entrée et la sortie, losange, boucle) | ✅ |
| 9 | **Activité 3 REFUSÉE malgré 3 réponses justes** — le verrou tient | ✅ |
| 10 | Réglage de la mission lu dans la page : origine 30, seuil > 45, luminosité 45 ; curseur seuil borné à [10 ; 60] | ✅ |
| 11 | Au réglage d'origine, la lampe passe de « éteint » (jour) à « veille » (nuit) | ✅ |
| 12 | Le premier essai est enregistré comme expérience — **et lui seul** | ✅ |
| 13 | Passage détecté → PLEINE PUISSANCE, durée annoncée suivant le curseur (2 s → 10 s) | ✅ |
| 13 bis | Le passage retombe seul après les 2 s **en vigueur au moment du clic** | ✅ |
| 14 | Mission mairie : seuil à 50 puis luminosité à 45 → vérifiée, lampe en veille | ✅ |
| 15 | Activité 3 validée **3 / 3** une fois les deux essais faits — le verrou s'ouvre | ✅ |
| 16 | Activité 4 validée **4 / 4** (réinvestissement : arrosage du jardin) | ✅ |
| 17 | Progression 4 / 4 et les trois onglets portent leur coche | ✅ |
| 18 | Le tableau de bord des tâches suit l'onglet actif et coche ce qui est fait | ✅ |
| 19 | Rechargement : réponses, validations **et les deux moitiés du verrou** restaurées | ✅ |
| 20 | Les 7 liens internes (QCM, lexique, synthèses, îlot 5e_C4.1, index) existent | ✅ |
| 21 | Les 2 SVG référencés par la séquence existent sur le disque | ✅ |
| 22 | Hors ligne : aucune ressource distante, aucune modale, aucune erreur JS | ✅ |

Le contrôle 13 bis note un comportement de la page qui n'est pas un défaut, mais qui
se raconte : le minuteur du passage retient la durée **en vigueur au clic**. Déplacer
le curseur pendant un passage change l'affichage, pas la durée déjà lancée.

## QCM — 9 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 23 | Chargement, titre, taille annoncée exacte (badge et compteur) | ✅ |
| 24 | 30 questions, **10 par code** sur les trois codes | ✅ |
| 25 | Bonnes réponses A/B/C/D = **7 / 7 / 8 / 8** (écart 1) et `d[r]` vide partout | ✅ |
| 26 | **3** questions illustrées, fichiers SVG présents sur le disque | ✅ |
| 27 | Gabarit maison complet : 4 options, 4 réfutations, `expl`, `ex`, `err`, `ret` | ✅ |
| 28 | Parcours **30 / 30 joué question par question** → **20,0 / 20**, bilan sur 3 compétences à 10 / 10 | ✅ |
| 29 | La clé `localStorage` du QCM est écrite | ✅ |
| 30 | Le lien de retour vers la séquence pointe sur un fichier réel | ✅ |
| 31 | Aucune erreur JS sur le QCM | ✅ |

## Deux nombres du manifeste remis d'aplomb

Le contrôle 26 a fait apparaître un écart que `manifest_lot_07.json` portait depuis le
25/07/2026 : il annonçait **2** questions illustrées et **2** images, alors que le LOT 12
avait ajouté un troisième SVG (`Images/lampadaire_seuil_jour_nuit.svg`) — documenté
dans `SOURCES_MEDIAS.md`, mais jamais reporté dans le manifeste. Les trois champs
concernés (`questions_illustrees`, `fichiers.images`, `medias_licences`) sont corrigés.

**Ce lot n'est pas le seul.** La mesure faite le 31/08/2026 sur les 32 manifestes du
dépôt en trouve **dix** dans ce cas — dont un second écart de `questions_illustrees`
(`5e_C2.1`, thème 1) et huit listes `images` incomplètes.
`_outils/controle_effectifs_qcm.py` ne confronte pas encore ces deux champs : le
contrôle est à étendre, et c'est le prochain travail annoncé (règle d'or n°261 —
corriger l'occurrence qu'on a sous les yeux, c'est croire qu'il n'y en a qu'une).

## Ce que le manifeste ne disait pas non plus

Le bloc `fichiers` de ce manifeste — et de six autres manifestes du thème 2 — ne
nommait aucune suite de tests, alors qu'une suite était livrée à côté. La convention
`suite_de_tests`, née au thème 1, y est maintenant portée. Les huit manifestes du
thème 3 dans le même cas sont hors du périmètre d'une branche « thème 2 » : ils feront
l'objet d'une PR sœur.

## Observations d'origine du 23/07/2026 (non rejouables telles quelles)

Le rapport initial portait 23 coches : séquence 13, QCM 5, synthèses 2, index 3. La
suite ci-dessus reprend et élargit les 18 premières. Les 5 dernières — synthèses élève
et professeur sans erreur, badge NEW sur l'index, ancre auto-ouverte, pointeur 5e_C6.3
— portent sur des pages hors de ce dossier et restent couvertes par les contrôles de
dépôt (`_outils/build_audit.py`, `_outils/make_index.py`, `_outils/controle_verrous.mjs`).

## Limites connues

- Google Fonts inaccessible en sandbox : polices de repli, sans incidence — la suite
  ne compte pas ces requêtes comme des ressources distantes de la page (règle n°40).
- Version 🅰 (maquette + VittaScience) non testable en sandbox : annoncée comme option,
  **très basse tension uniquement**.

## Reprise du 28/11/2026 — quatre questions sur document de plus, et un billet de sortie (n°345, n°330)

- `node tests_5e_C6.1-C6.3.mjs` : **38 / 38** (six tests neufs : le billet existe à la séance 3, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; au QCM, au moins six questions sur document, chaque document décrit, `documents_qcm.py --verifier` à
  jour). `node tests_regle_311_5e_C6.1.mjs` : **34 / 34** (le programme du billet passe à la ligne à 390 px).
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `balayer_questions_qcm.mjs
  --apres` : 30 questions, 7 illustrées, 0 écart. Contrôles des QCM (aides comprises), des schémas (0 ✘), de
  l'aération (deux lignes cousues du défi maison séparées), des règles d'or, du squelette, du mode mission, des liens
  et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.



## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C6.1-C6.3.mjs →  38 / 38
- tests_regle_311_5e_C6.1.mjs →  ══ 5e_C6.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 04/12/2026 — Le film du lampadaire, version sans numéros (activité 3)

Décision de Pascal du 04/12/2026 (« 1 et 2 OUI »). Le film de `5e_C4.1`, dans sa version sans numéros, posé sans copie
avant le document « paramètres et effets ». Branche `fable/theme-2/lampadaire-3d-ailleurs`, partie de `main` du 04/12/2026. Lancé dans cette
session, avec Chromium, le 04/12/2026.

- `python3 tests_lampadaire_3d_programme.py` (neuf) : **18 / 18** — la pose (adresses vers les fichiers sans numéros de `5e_C4.1`, qui existent ;
  aucune légende numérotée ; le texte dit le vrai lampadaire, avec ses réglages d'origine, que le simulateur fait varier ; ce que le modèle simplifie) ; le lecteur (muet, sans boucle ni lecture
  automatique, `preload="none"`) ; dans Chromium : rien de demandé à l'ouverture, le film joué une fois jusqu'à sa
  dernière image, seul le `.mp4` demandé, l'épinglé qui ne copie pas le film, aucune erreur ni ressource distante, aucun
  débordement à 390 et 1 280 px, « mouvement réduit », mode mission ; à l'impression : bloc caché, **3 pages comme avant**.
- **Le banc sait échouer** (essai fait puis défait) : une source vers un fichier absent et une légende numérotée ajoutée
  donnent 16 / 18 et la sortie 1.
- `node tests_5e_C6.1-C6.3.mjs` : 38 / 38 · `node tests_regle_311_5e_C6.1.mjs` : 34 / 34.
- Contrôles verts : `controle_medias.py`, `controle_liens.py`, `controle_licence.py` ; sur la page :
  `controle_impression.mjs`, `controle_page_ouverte.mjs`, `controle_hors_ligne.mjs`, `controle_squelette.mjs`,
  `controle_mouvement.py` (M1 0, M2 0), `controle_debordement.py`.
- Captures avant/après à 390 px : `_generation/captures_film_lampadaire/`.

Non vérifié : que le film aide l'élève (cela se regarde en classe) ; sa lecture sur les postes du collège, sous Safari et
sur tablette.

## 05/12/2026 — Passe n°378 : la séance 3 découpée, les pièges repliés

Branche `fable/theme-2/cle378-lampadaire-c61`, partie de `main` du 05/12/2026 ; Chromium, 390 px.

**Ce qui change.** La séance 3 annonçait 55 minutes sans compter le bilan (reprise 3, simulateur 37, arrosage 10,
billet 5) et 1 451 mots visibles : la n°378 la découpe, comme 5e_C5.1. **Séance 3** : reprise, film, paramètres au
simulateur (40 min). **Séance 4** (nouvelle) : une reprise de deux questions (la DURÉE et son compromis ; RÉPÉTER),
l'arrosage du jardin, le billet de sortie, le Bonus, le bilan, le QCM. Les trois « ⚠ Pièges classiques » passent dans
un volet titré, ouvert à l'impression.

**Mesures** (`mesurer_charge.mjs`, mots visibles à 390 px), avant → après : S1 447 → 421 · S2 699 → 659 ·
**S3 1 451 → 646** · S4 → 965. Aucune séance au-delà de 1 200.

**Bancs** : `tests_cle378_5e_C6.1.py` (neuf) **11 / 11**, et il sait échouer (un volet ouvert : 10 / 11) ;
`tests_5e_C6.1-C6.3.mjs` 38 / 38 (quatre onglets ; le billet attendu en séance 4) ; `tests_regle_311_5e_C6.1.mjs`
34 / 34 ; `tests_lampadaire_3d_programme.py` 18 / 18. **Contrôles** verts : squelette, reprise espacée (--strict), page
ouverte, élève qui ne lit pas, aération (--strict), impression, débordement, tactile, palette, mode mission (site).
Captures à 390 px dans `_generation/captures_cle378/` (l'arrosage avant ; la séance 4 après), regardées.

**Non fait** : la voix des consignes (n°379, sur le poste de Pascal) ; la séance 4 en classe ; le classeur de
progression de 5e (non modifié).

## 24/12/2026 — Le lampadaire que commande le programme, en film réaliste (n°397)

- `python3 tests_lampadaire_3d_programme.py` (réécrit) : **19 / 19**, dont le banc commun des films **70 / 70** (deux pages, 1 366 et 390 px).
- Séquence 39 / 39, cle378 11 / 11, règle 311 34 / 34. Page imprimée : toujours trois pages A4.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 13 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_5e_C6.1.json`) : 27 mots — ouverture : 7, séance 1 : 8, séance 2 : 5, séance 3 : 4, séance 4 : 3. 0 renvoient au vocabulaire commun, 10 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 17 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 10 posée(s) (algorithme, capteur, donnée, paramètre, programme, prédire, seuil). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; « Ok » à 12 h 01 pour commencer par le lampadaire). Skill
`mots-en-relief`, « Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **45 gras dans le fil du texte.** 34 gardés : 26 sont la réponse d'une correction ; les autres sont un titre ou un libellé de
  bloc, les trois verbes de la mission (« lire », « traduire en français », « régler ses paramètres »), l'avis « Vittascience
  demande une connexion Internet » et le nom du concept « structure d'un programme » (sa ligne porte déjà deux notions).
- **10 retirés** (le mot reste, la balise part) : la première phrase de la situation, la phrase citée du technicien, « capteur
  étalonné », « éclairement » (écrit une seule fois), « valeur relative », « quand », « combien de temps », le nom du programme
  du billet de sortie, « arrosage du jardin » et « lampadaire ».
- **1 notion codée** : « lux », écrit 30 fois dans la séquence. Le mot entre au vocabulaire du lot (28 mots), avec les repères
  que la page donne ; le lexique est régénéré.
- **Vérifié** : texte inchangé (empreinte de l'outil) ; `controle_relief.py --strict` sans écart ; bloc et définitions à jour ;
  lexique à jour, aucune définition circulaire ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ;
  page ouverte à 390 px ; bancs du lot ; essai au doigt ; l'encart « La lumière se mesure en lux » regardé à 390 px.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 3 lignes) ; identifier (s1, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 27/12/2026 — Illustration programmer le lampadaire (mandat visuels autonome)

Avant : lampadaire allumé dans un parking générique. Après : continuité avec la projection de parking documentée #1849, luminaires éteints alors que le récit décrit un déclenchement trop tardif. Pas de valeur de seuil, temporisation ou programme révélé. PNG 1536 × 1024 décodé et inspecté, original préservé. Vérification statique : rétablir l'ancienne figure restitue exactement le HTML ; 24 blocs script identiques ; 332 → 333 attributs src/href/poster/id, un src et un lien de provenance. Aucun exercice, film, voix, schéma, composant partagé ou synthèse modifié. Recette Pages et navigateur à vérifier après fusion. Non testé sur appareil réel ni en classe.


## 27/12/2026 — Retouche nocturne

Demande Pascal : rendre l'obscurité suffisamment nette pour que la panne de réglage soit immédiatement compréhensible. PNG décodé 1536 × 1024, aperçu à 640 px effectivement inspecté : ciel nettement plus sombre, deux luminaires éteints, silhouettes et matériel toujours discernables. Moyenne de luminance numérique 8 bits V1 64,3 / V2 21,9 (contrôle de retouche, **pas** une mesure physique en lux). Anciennes images préservées. Figure seule : src et précision de l'alt ; rétablir l'ancienne figure restitue exactement le HTML ; 24 blocs script identiques ; 333 → 333 attributs src/href/poster/id. Aucun exercice, voix, film, composant partagé ni autre séquence modifié. Recette Pages et navigateur à vérifier après fusion. Non testé sur appareil réel ni en classe.
