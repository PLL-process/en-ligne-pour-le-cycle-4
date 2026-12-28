# Rapport de tests — LOT 03 « SOS station : réparer plutôt que jeter » (3e_C5.1 → C5.4)

**Suite** : `tests_3e_C5.1-C5.4.mjs`, livrée dans ce dossier · **Outil** : Playwright
(Chromium headless), viewport téléphone 390 × 844, pages en `file://` ·
**Rejouée le 31/08/2026** · **Verdict : 34 / 34 ✅**

```
cd theme-2-.../C5-.../3e/3e_C5.1 && node tests_3e_C5.1-C5.4.mjs
```

> **Ce que ce rapport disait avant le 31/08/2026.** Il portait 18 coches et ne citait
> **aucun** script : une dette honnête, pas une promesse fausse (règle d'or n°259). Son
> titre annonçait pourtant « 30/30 réussis » alors que ses tableaux comptaient 18 lignes —
> un nombre écrit en prose, que `_outils/controle_effectifs_qcm.py` ne lit pas et ne
> prétend pas lire. Les 18 lignes sont toutes reprises ci-dessous, et seize s'y ajoutent.

## Ce que cette suite éprouve en propre

Le simulateur de dépannage de ce lot est **le plus exigeant du dépôt** : il ne demande pas
seulement de faire un geste, il fait **payer le mauvais**. Remplacer une pièce saine est
refusé (« cet élément était sain ») **et** incrémente le compteur de mesures — une
réparation inutile coûte cher, exactement comme en atelier.

La suite se trompe donc exprès, vérifie le refus **et le coût**, puis répare les deux pannes
successives — la seconde s'activant toute seule après la première.

## Ce que la suite ne recopie pas

Ce lot n'emploie pas la convention `att = {id: "valeur"}`, sauf pour une de ses six
activités. Il écrit ses attendus en **quatre formes**, toutes extraites du source des
`CHECKS` : **20 égalités** (`$("id").value === "…"`), **9 préfixes**
(`.startsWith("…")`, l'option exacte étant retrouvée dans le menu réel de la page),
**5 nombres** (`num("id") === N`) et **1 objet `att`**. Les relevés du simulateur et le
coupable de chaque panne sont lus dans la table `PANNES` (règle d'or n°268).

### La prose, et ce que cette suite n'affirme pas

Trois activités demandent une justification rédigée, que la page juge par **mots-clés et
longueur**. La suite lit ces contraintes dans le code et compose un texte qui les satisfait :
elle montre donc que le verrou de rédaction s'ouvre **aux conditions déclarées**, et non que
la page sait reconnaître une bonne justification. Elle vérifie surtout l'inverse, qui est la
partie utile : le contrôle 6 donne les trois parcours justes avec une justification de quatre
mots, et **l'activité est refusée**.

## Séquence — 24 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 1 | Chargement, titre « SOS station », les quatre codes 3e_C5.1 → C5.4 | ✅ |
| 2 | 4 onglets de séance, bascule vers S4 puis retour S1 | ✅ |
| 3 | **Aucun état de simulateur au chargement** — le verrou de l'activité 4 est fermé | ✅ |
| 4 | 20 égalités, 9 préfixes, 5 nombres, 3 rédactions extraits des `CHECKS` | ✅ |
| 5 | Activité 1 validée **7 / 7** (symptôme ou hypothèse, trois pistes classées) | ✅ |
| 6 | **Activité 2 REFUSÉE** : 3 parcours justes, justification de quatre mots | ✅ |
| 7 | Activité 2 validée **3 / 3** une fois la justification aux conditions déclarées | ✅ |
| 8 | Activité 3 validée **9 / 9** (protocole ordonné, localisation, sécurité) | ✅ |
| 9 | **Activité 4 REFUSÉE** malgré 2 réponses justes — pannes non résolues | ✅ |
| 10 | Le test sirène constate le symptôme, panne n°1 active | ✅ |
| 11 | T1 → T2 → T3 → T4 mesurés dans l'ordre : les relevés de la page s'affichent | ✅ |
| 12 | **Remplacer une pièce saine est refusé** : « cet élément était sain » | ✅ |
| 13 | **Et la réparation inutile COÛTE** : le compteur passe de 4 à 5 | ✅ |
| 14 | La bonne pièce réparée → la panne n°2 **s'active seule** | ✅ |
| 15 | Panne n°2 localisée en **2 mesures** (premier relevé anormal) et réparée | ✅ |
| 16 | Le retest final déclare « SIRÈNE OPÉRATIONNELLE » | ✅ |
| 17 | Activité 4 validée **2 / 2** une fois les deux pannes réellement résolues | ✅ |
| 18 | Activité 5 validée **8 / 8** (plan coté et procédés de fabrication) | ✅ |
| 19 | Activité 6 validée **5 / 5** (réparer ou jeter : la décision pèse deux critères) | ✅ |
| 20 | Progression 6 / 6 et les quatre onglets portent leur coche | ✅ |
| 21 | Rechargement : réponses, validations **et l'état du simulateur** restaurés | ✅ |
| 22 | Les 4 liens internes existent | ✅ |
| 23 | Les 5 SVG référencés existent sur le disque | ✅ |
| 24 | Hors ligne : aucune ressource distante, aucune modale, aucune erreur JS | ✅ |

## QCM — 10 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 25 | Chargement, titre, taille annoncée exacte (badge et compteur) | ✅ |
| 26 | **32 questions, 4 compétences à 8 chacune** | ✅ |
| 27 | Bonnes réponses A/B/C/D = **8 / 8 / 8 / 8** et `d[r]` vide partout | ✅ |
| 28 | **10** questions illustrées : fichiers présents, `alt` renseigné partout | ✅ |
| 29 | Gabarit maison complet : 4 options, 4 réfutations, `expl`, `ex`, `err`, `ret` | ✅ |
| 30 | Moteur étendu : zone figure **masquée** sans image, **visible** avec | ✅ |
| 31 | Parcours **32 / 32 joué question par question** → **20,0 / 20**, bilan 4 lignes à 8 / 8 | ✅ |
| 32 | La clé `localStorage` du QCM est écrite | ✅ |
| 33 | Le lien de retour vers la séquence pointe sur un fichier réel | ✅ |
| 34 | Aucune erreur JS sur le QCM | ✅ |

## Ce que la suite a fait apparaître, et qui dépasse ce lot

Le contrôle 22 ne trouve que **4 liens internes** dans cette séquence : l'index, le lexique,
le QCM, et une ancre. **Ses deux synthèses n'y sont pas liées.**

Vérification faite sur le dépôt entier, en marchant depuis `index.html` de lien en lien :
**56 des 76 synthèses ne sont atteignables par aucun chemin** — ni depuis le tableau de bord,
ni depuis la séquence à laquelle elles appartiennent. Une page de plus est dans ce cas,
`_reperes/carte_des_representations.html`.

Ce n'est pas un défaut de ce lot : 40 séquences sur 46 sont dans la même situation, ce qui
en fait la règle et non l'exception. La synthèse est pourtant le document que l'élève
emporte. Le contrôle et le correctif — qui se fait au générateur d'index, en un endroit
plutôt qu'en quarante — font l'objet d'une PR à part.

## Contrôles restant manuels

Appareils réels ; atelier version 🅰 (multimètres **MATÉRIEL À CONFIRMER**) ; relecture humaine.

L'impression 3D **n'est plus à confirmer** : la salle porte une FlashForge Adventurer 5M Pro
(confirmée par Pascal le 02/09/2026). Ce qui reste manuel, c'est l'impression elle-même — aucune
suite de tests ne lance une machine.

## Limites connues

- Tests exécutés uniquement en Chromium/Playwright — aucune compatibilité non testée n'est
  revendiquée.
- Google Fonts inaccessible en sandbox : polices de repli, sans incidence — la suite ne
  compte pas ces requêtes comme des ressources distantes de la page (règle n°40).

## 16/11/2026 — La station pièce par pièce, dans l'activité 1

La figure de `3e_C4.3` (`station_en_pieces.html`), posée sous le relevé des symptômes, dans un dépliant fermé
(`#a1-figure-station`) : un cadre, et sur un téléphone un lien vers la page de la figure. Aucune copie dans ce dossier.
L'élève y repère les pièces dont parle l'activité (la LED, la sirène, son câble, le fusible) ; la figure ne dit pas
laquelle est en panne. La page de la figure ramène désormais, par son lien de retour, à la séquence qui l'a ouverte.

- Bancs du lot, lancés depuis leur dossier : `tests_3e_C5.1-C5.4.mjs` 34 / 34 (sortie 0) ; `tests_regle_311_3e_C5.1.mjs` 34 / 34 (sortie 0).
- Ceux de `3e_C4.3`, dont la page de la figure a changé : 23 / 23 et 34 / 34 (sortie 0).
- Mode mission : `poser.py --verifier` ✅ ; `enrichir.py --verifier` ✅ ; `banc_generique.mjs` aucun refus.
- `controle_axe.mjs` sortie 0 (5 pages) ; `controle_hors_ligne.mjs` sortie 0 ; `controle_mouvement.py` M1 0, M2 0.
- `mesurer_charge.mjs` : séance 1, 843 mots visibles (le dépliant est fermé) ; `audit_aeration.py --strict` ✅ ;
  `verif_regles_audit.py` 0 ✘ ; `banc_papier.py --filtre 3e_C5.1` sortie 0 (la figure n'est pas imprimée).
- Contrôles Python de `_outils/` : tous à 0 sauf `controle_flux_animes.py` ; `controle_impression.mjs` sortie 1. Les deux
  refusent une page de `5e_C4.1` ou de `4e_C4.1`, que cette PR ne touche pas (refus déjà sur `main`).
- Au navigateur, servi en local : pas d'erreur de script ; le cadre prend la hauteur de la figure (1 722 px) ; ouverte
  par le lien du téléphone, la page de la figure ramène à `3e_C5.1`, ouverte seule à `3e_C4.3`.
- Revue d'écran : un tour (captures dans `_outils/captures_station_c5_2026-11-16/`), à 1 280 et 390 px ; aucun défaut
  à corriger, la figure ayant fait ses trois tours dans `3e_C4.3`.

**Un incident, corrigé avant livraison** : la première version du lien de retour cassait tout le script de la figure
(une expression régulière abîmée par le gabarit du générateur : le coffret ne s'ouvrait plus). Repérée au navigateur,
réécrite sans barre oblique, revérifiée sur les deux pages.

Non exécuté : un vrai téléphone, Firefox, Safari ; la validation HTML ; le parcours au clavier à la main.

## Reprise du 28/11/2026 — un billet de sortie (n°330)

- `node tests_3e_C5.1-C5.4.mjs` : **37 / 37** (trois tests neufs : le billet existe à la séance 4, juste avant le
  Bonus ; deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse
  survit au rechargement). `node tests_regle_311_3e_C5.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (P1 était à 1 ; le QCM avait déjà dix questions
  illustrées). `balayer_questions_qcm.mjs --apres` : 32 questions, 0 écart. Contrôles des QCM, des schémas (0 ✘), de
  l'aération, des règles d'or, du squelette, du mode mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C5.1-C5.4.mjs →  37 / 37
- tests_regle_311_3e_C5.1.mjs →  ══ 3e_C5.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 03/12/2026 — Le film de la station, quand tout marche (activité 1)

Décision de Pascal du 03/12/2026 (« 1 et 2 oui ») : le film de `3e_C4.3` posé tel quel dans l'activité 1, entre le relevé
des symptômes et la figure, sans copie. Branche `fable/theme-2/sos-station-film-3d`, partie de `main` du 03/12/2026.
Lancé dans cette session, avec Chromium, le 03/12/2026.

- `python3 tests_station_3d_sos.py` : **18 / 18** — la pose (adresses vers les fichiers de `3e_C4.3`, qui existent ;
  légende identique à celle de `3e_C4.3`, numéro pour numéro et mot pour mot ; texte « avant le cyclone, quand tout
  marche », qui fait comparer avec le relevé et ne nomme aucune panne ; bloc entre le relevé et la figure) ; le lecteur
  (muet, sans boucle ni lecture automatique, `preload="none"`) ; dans Chromium : rien de demandé à l'ouverture, le film
  joué une fois jusqu'à sa dernière image, seul le `.mp4` demandé, l'épinglé qui ne copie pas le film, aucune erreur ni
  ressource distante, aucun débordement à 390 et 1 280 px, « mouvement réduit », mode mission ; à l'impression : bloc
  caché, **4 pages comme avant**.
- **Le banc sait échouer** (essai fait puis défait) : une source vers un fichier absent et la ligne 17 retirée de la
  légende donnent 16 / 18 et la sortie 1.
- `node tests_3e_C5.1-C5.4.mjs` : 37 / 37 · `node tests_regle_311_3e_C5.1.mjs` : 34 / 34.
- Contrôles verts : `controle_medias.py`, `controle_liens.py`, `controle_licence.py`, `controle_loupe.py`,
  `controle_tactile.py` ; sur la page : `controle_impression.mjs`, `controle_page_ouverte.mjs`, `controle_hors_ligne.mjs`,
  `controle_squelette.mjs`, `controle_mouvement.py` (M1 0, M2 0), `controle_debordement.py`.
- Captures avant/après à 390 px : `_generation/captures_film_station/`.

Non vérifié : que la comparaison aide l'élève à poser ses hypothèses (cela se regarde en classe) ; la lecture du film sur
les postes du collège, sous Safari et sur tablette.

## 22/12/2026 — Relecture ligne à ligne : l'arbre avec son fusible, deux vérificateurs qui refusaient des réponses justes

Lancé dans cette session, avec Chromium, le 22/12/2026.

- L'arbre de diagnostic pose une quatrième question (le fusible) : avant, il faisait remplacer une sirène saine dans la
  panne n°2. Le schéma de la chaîne montre le microcontrôleur alimenté à part ; quatre figures ne donnent plus le verdict.
- Justification de l'activité 2 et protocole de l'activité 3 : la version étayée, complétée, était refusée. Joué : six
  réponses justes acceptées, cinq incomplètes refusées.
- `node tests_3e_C5.1-C5.4.mjs` : 39 / 39 (34 / 39 avant : la suite ne lisait plus les nombres attendus, écrits sur les
  champs, et cherchait un ancien message). `node tests_regle_311_3e_C5.1.mjs` : 34 / 34. `python3 tests_station_3d_sos.py` :
  18 / 18, quatre pages à l'impression.

Non vérifié : un vrai téléphone, l'essai en classe, l'écoute des voix.

## 24/12/2026 — La station entière en film réaliste (n°397)

- `python3 tests_station_3d_sos.py` (réécrit) : **20 / 20**.
- `node tests_3e_C5.1-C5.4.mjs` : **39 / 39** ; `node tests_regle_311_3e_C5.1.mjs` : **34 / 34**.
- Page imprimée : toujours quatre pages A4.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 27 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_3e_C5.1.json`) : 28 mots — ouverture : 9, séance 1 : 12, séance 2 : 1, séance 3 : 1, séance 4 : 5. 1 renvoient au vocabulaire commun, 12 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 15 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 11 posée(s) (arbre de diagnostic, constat, entraxe, hypothèse, inspection, panne, plan coté, protocole, symptôme). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **63 gras dans le fil du texte.** 41 gardés, dont 26 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **17 retirés** (le mot reste, la balise part) : « Lundi matin, après le passage du cyclone. », « silence total », « « On diagnostique, on répare, on refabrique… », « Elles ne sont pas notées et ne… », « avant le cyclone, quand tout marche », « une seule chose à la fois », « entre le dernier point correct et le… », « ordonnées », « entre le dernier point correct et le… », « retest complet », « réparer/remplacer », « hypothèse », « une chose à la fois », « mesures ordonnées », « retest complet », « entre le dernier point correct et le… », « matériau ».
- **6 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 2 notions (« arbre de diagnostic », « entraxe ») ; 4 vigilances (« très basse tension uniquement », « dans l'ordre », « Étude sur papier seulement : », « une seule chose »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 3 lignes) ; identifier (ouverture, 1 ligne) ; relever (s4, 3 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


## 28/12/2026 : visuel de situation après le cyclone

Carte blanche de Pascal pour les futures images (27/12 à 20 h 40). Ancienne illustration avant cyclone : pas de dommage ni témoin d'état visible. Nouveau récit visuel après le passage, lundi matin ; contraste perceptible entre girouette tombante, équipement intact et voyant vert. Réutilisation de la station de toit fictive #1856, façade inspirée de la photo officielle 2015 consultée. Aucun diagnostic révélé. Le silence provient du relevé de symptômes, non d'une image fixe.

- 4 fichiers seulement : figure de situation HTML, nouveau PNG, SOURCES_MEDIAS, présent rapport. Ancien PNG conservé.
- Contrôle visuel du PNG 1536 × 1024 et aperçu 640 × 427 : fixation rompue, voyant discernable, pluie passée, pas de personne en zone dangereuse. Illustration fictive explicite, alt descriptif et lien source.
- Substitution inverse de la figure : HTML initial exact. 23 scripts identiques, 345 → 346 attributs src/href/poster/id. Pas de modification de capture, film, voix, exercice, programme ou barème.
- PNG SHA256 `d747830b7f4c995215cd9289a15c0b6625c9cff01c687f430ef4f9107ab9c37d`.
- Point de vigilance distinct à traiter lors d'un audit de fiabilité : « fonctionne à 90 % » est une appréciation narrative non quantifiée ; une LED allumée ne certifie pas tous les sous-systèmes. Pas de changement du texte métier dans ce lot visuel.
- Non exécuté au stade de ce commit : tests physiques, mobile réel, fonctionnement hors ligne. Garde et déploiement à contrôler après PR.
