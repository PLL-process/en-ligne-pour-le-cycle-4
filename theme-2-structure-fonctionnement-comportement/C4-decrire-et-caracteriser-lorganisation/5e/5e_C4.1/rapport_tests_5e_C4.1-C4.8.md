# Rapport de tests — Lot 5e_C4.1 → C4.8 « Le lampadaire intelligent »

**Date** : 2026-07-23, **QCM rejoué le 2026-08-31** · **Agent** : Fable (Thème 2) ·
**Outil** : Playwright (Chromium headless), viewport mobile 390×844 ·
**Verdict global : 64 / 64 (séquence) + 25 / 25 (QCM) + 34 / 34 (règle n°311) — rejouables ✅** (au 04/11/2026, six séances, les deux chaînes animées, le constructeur de chaîne du Bonus)

> **Complément du 04/11/2026 — « dessine sa chaîne d'énergie » se fait à l'écran (Bonus, défi maison).** La consigne demandait un dessin, et la réponse était une ligne de texte. Le défi a maintenant un **constructeur** (`#bmChaine`) : un menu de fonction par bloc (ALIMENTER, STOCKER, DISTRIBUER, CONVERTIR, TRANSMETTRE, et cinq leurres : ACQUÉRIR, TRAITER, RÉGULER, ÉLECTRIQUE, MOTEUR), le composant écrit dessous, un menu de forme d'énergie par flèche (et trois leurres : Eau, Information, CONVERTIR), l'entrée (ou « aucune : déjà stockée » pour des piles), l'action finale, la fonction absente et sa raison ; de 2 à 5 blocs. La chaîne se dessine à mesure par le moteur des chaînes de la séance 2 (`ChainePasAPas`) : une ligne à 1 280 px (deux au-delà de quatre blocs), une colonne à 390 px, collée sous la barre du site et qui défile jusqu'à la pièce touchée. « Vérifier » juge la forme, un retour par manque, chacun mène à son champ. La zone de texte, sa version étayée et le corrigé restent. Neuf contrôles de plus (**64 / 64**) : **45** le constructeur et ses menus, 3 blocs « FONCTION ? » au départ, rien d'enregistré ; **46** la chaîne se dessine à mesure (ventilateur, 4 blocs sur une ligne, composants sous les blocs, énergies sur les flèches, aucun texte sous 14 px à 1 280 px) ; **47** le réveil du corrigé (sans entrée, STOCKER, TRANSMETTRE absent en pointillés avec sa raison) et 5 blocs sur deux lignes ; **48** « Vérifier » à vide puis avec les pièges ; **49** sauvegarde ; **50** impression ; **51** 390 px ; **52** clavier ; **53** aucune erreur JS. Hors suite : `controle_schemas.mjs` sur 12 états du dessin (vide, ventilateur, réveil, 5 blocs, pièges, textes longs ; 1 280 et 390 px) : 0 ✘, 0 ⚠. La séance 6 s'imprime toujours en 6 pages.

> **Complément du 30/10/2026 — les deux chaînes s'animent (séance 2).** Le schéma fixe des deux chaînes laisse sa place, à l'écran, à une animation pas à pas (bloc `#chaines-lampadaire-pas-a-pas`, 9 étapes, lecteur commun `_outils/lecteur_pas_a_pas/`, moteur `_generation/chaine_pas_a_pas/`, voix `_generation/voix_chaines/`) ; le schéma fixe reste dessous, replié, et c'est lui qui s'imprime. Quatre contrôles de plus dans `tests_5e_C4.1-C4.8_sequence.mjs` (**55 / 55**) : **41** l'animation est en séance 2 avant l'activité 2, « Étape 1 / 9 », huit blocs, en colonne à 390 px sans défilement de côté, schéma fixe replié, neuf prises de voix (.ogg et .mp3) ; **42** la prédiction de l'étape 4 propose trois réponses, en choisir une mène à l'étape 5 avec son retour ; **43** « Regarder » s'arrête à l'étape 4 tant que l'élève n'a pas répondu, puis reprend (« Suivant » ne bloque pas : le banc commun du lecteur doit parcourir toutes les étapes) ; **44** « À toi » mène à l'activité 2, le schéma fixe se déplie, et à l'impression c'est lui qui sort, pas l'animation. Les six onglets portent maintenant `aria-controls` : le banc commun ouvre ainsi la séance 2. Hors suite : `banc_lecteur.py` vert sur les cinq animations du dépôt ; la mesure n°315 (`controle_schemas.mjs`) passée sur chacune des 9 étapes, à 1 280 et 390 px, en image fixe : 0 ✘, 0 ⚠.

> **Complément du 24/10/2026 — clôture.** Le Bonus a maintenant, pour chacun de ses trois défis (maquette, maison, Filius), un champ, une version étayée et un corrigé replié : ce qu'il faut observer, pourquoi, les erreurs classiques. Le bilan a son « Je me positionne » : un groupe de quatre boutons radio par code, les huit, enregistré avec le travail. `controle_squelette.mjs --json` ne signale plus rien à rédiger. La suite de la séquence passe à **51 contrôles, 51 / 51** (contrôles 36 à 40 : corrigés du Bonus, positionnement, reprise).

> **Mise à jour du 24/10/2026 — six séances.** La séance 5 annonçait 25 + 25 + 25 = 75 min pour 55. Elle garde le réseau local (act. 5) et le jeu du courrier (act. 6) : 50 min. Une **séance 6** « Défi final et bilan » reçoit l'activité 7 « Le FAST du lampadaire, complet » (exercice 2 de l'atelier FAST, 10 min, inséré par `incrustations_lots/lampadaire_s6.py`), le réinvestissement de la sonnette (25 min) et la clôture (synthèse, Bonus, bilan, QCM) : 35 min d'activités annoncées. Minutes par séance : 50 · 40 · 40 · 40 · 50 · 35. La suite de la séquence compte **46 contrôles, 46 / 46** : en plus des précédents, l'activité 7 refusée tant que l'exercice inséré n'est pas réussi, l'exercice vérifié à vide puis rempli juste, ses choix écrits dans le schéma, ses 5 réponses retrouvées au rechargement, la sauvegarde de la page qui ne capte plus les champs des exercices insérés, six onglets et le bandeau « 6 séances de 55 min », chaque séance à 55 min au plus, le bouton de fin de séance 5 qui ouvre la séance 6, la clôture en séance 6 seulement, et la relecture d'une sauvegarde faite avec la version à cinq séances (7 / 8, séance 5 cochée). Banc n°311 : **33 / 33** (lien direct vers l'activité 7, séance 6). QCM inchangé : **25 / 25**.

> **Mise à jour du 24/10/2026.** L'exercice « Lire le FAST du lampadaire » (atelier FAST, 5e) est inséré en tête de l'activité 1, qui passe à 50 min et exige sa réussite. La suite de la séquence compte désormais **34 contrôles, 34 / 34** : l'activité 1 refusée sans l'exercice, l'exercice vérifié à vide puis rempli juste, et ses réponses retrouvées au rechargement.

> **Mise au point du 31/08/2026.** Ce rapport annonçait « 26 / 26 » et citait un script
> `tests_lot05.js` qui **n'a jamais été commité**. Vingt-six coches que personne ne
> pouvait relancer : c'est exactement ce que la règle d'or n°259 condamne. Le QCM — la
> partie modifiée ce jour-là, passée de 32 à 36 questions — a maintenant sa suite
> **livrée dans le dossier** : `tests_5e_C4.1-C4.8_qcm.mjs`, 25 contrôles, qui parcourt
> réellement les 36 questions et lit la note affichée.
>
> **Suite du même jour.** La séquence a reçu la sienne : `tests_5e_C4.1-C4.8_sequence.mjs`,
> **30 contrôles**, qui remplit les sept activités, manœuvre le simulateur et provoque un
> passage devant le détecteur. Les bonnes réponses n'y sont pas recopiées : elles sont
> extraites des fonctions `CHECKS` de la page.
>
> **Ce qu'elle a trouvé en naissant.** `window.__exp` valait `{"jour":"eteint"}` **dès
> l'ouverture de la page** : la fonction d'affichage du simulateur était appelée à
> l'initialisation et enregistrait l'état affiché comme une expérience observée. Le verrou
> de l'activité 3 en exige trois — il s'ouvrait donc **d'un tiers tout seul**, avant que
> l'élève ait touché le curseur. La ligne « refus de valider l'act. 3 sans expériences
> réelles » de ce tableau était donc **partiellement fausse depuis l'origine**. Corrigé.

## Séquence — suite rejouable `tests_5e_C4.1-C4.8_sequence.mjs` (30 contrôles)

```
node tests_5e_C4.1-C4.8_sequence.mjs
```

Les seize lignes d'origine, plus quatorze que le tableau ne faisait pas : aucun
verrou ouvert au chargement (n°226), les réponses lues dans la page et non
recopiées, le simulateur conduit situation par situation, les liens locaux et les
identifiants en double.

| Test | Résultat |
|---|---|
| Chargement sans erreur JS (console + pageerror filtrés hors réseau sandbox) | ✅ |
| Rappel d'hypothèse affiché après saisie | ✅ |
| Act. 1 fonctions/solutions + matériaux : validation 9/9 | ✅ |
| Act. 2 chaîne d'énergie + natures : validation 9/9 (chaîne fléchée exigée) | ✅ |
| **Verrou expérientiel** : refus de valider l'act. 3 sans expériences réelles | ✅ |
| Simulateur : jour → éteint · nuit → veille 30 % · nuit + passage → pleine puissance | ✅ |
| Act. 3 validée 10/10 après les 3 observations réelles | ✅ |
| Act. 4 descripteurs (batterie_pct, L5, L3, 2 posés 2025) : validation 7/7 | ✅ |
| Act. 5 réseau local : validation 6/6 | ✅ |
| Act. 6 jeu du courrier (conflit de noms, sans destinataire) : validation 5/5 | ✅ |
| Act. 7 réinvestissement sonnette connectée : validée | ✅ |
| Activité 7 de la séance 6 (FAST complété, exercice d'atelier inséré) : refusée puis validée 5/5 | ✅ |
| Six séances : temps ≤ 55 min chacune, bouton s5 → s6, clôture en s6, ancienne sauvegarde relue | ✅ |
| Bonus : un champ et un corrigé replié par défi ; bilan : positionnement sur les huit codes, sauvegardé | ✅ |
| Progression 8/8 activités + coches des 6 séances (24/10/2026) | ✅ |
| Reprise après rechargement : réponses restaurées | ✅ |
| Reprise : validations ET traces d'expériences (__exp) restaurées | ✅ |
| Zéro lien local cassé (SVG, QCM, synthèses, pointeurs) | ✅ |
| Zéro erreur JS après l'ensemble des interactions | ✅ |

## QCM — suite rejouable `tests_5e_C4.1-C4.8_qcm.mjs` (25 contrôles)

```
node tests_5e_C4.1-C4.8_qcm.mjs
```

| Test | Résultat |
|---|---|
| Chargement sans erreur JS, aucune requête locale échouée | ✅ |
| La banque porte 36 questions — **nombre lu dans le manifeste**, pas recopié | ✅ |
| Chaque code porte le nombre de questions que le manifeste annonce | ✅ |
| Tout code sous le seuil de 5 dans cette banque est **renforcé ailleurs**, et le manifeste dit où (n°250) | ✅ |
| Chaque banque de renfort nommée par le manifeste existe sur le disque | ✅ |
| Gabarit maison : 4 propositions, `d[r]` vide, 4 réfutations, noms uniques, « à retenir » partout | ✅ |
| Bonnes réponses réparties A/B/C/D = 9/9/9/9 (écart max 1) | ✅ |
| Aucune bonne réponse détachée de plus de 8 caractères des autres | ✅ |
| 6 questions illustrées, fichiers SVG présents sur le disque, nombre conforme au manifeste | ✅ |
| Les cinq nombres que la page affiche sur elle-même valent 36 | ✅ |
| Aucun verrou expérientiel ouvert au chargement (n°226) | ✅ |
| Parcours complet 36/36 bonnes réponses → note 20,0/20 · bilan par 8 codes | ✅ |
| Aucune boîte modale, zéro erreur JS après le scénario complet | ✅ |

## Synthèses (2 tests)

Synthèse élève et synthèse professeur : chargement sans erreur, tous les
schémas SVG référencés présents. ✅

## Index / badge NEW (3 tests)

| Test | Résultat |
|---|---|
| Badge NEW sur 5e_C4.1 + badge unique sur la compétence C4 | ✅ |
| Ancre `#5e_C4.1` : auto-ouverture du dépliant C4 + ciblage visuel | ✅ |
| Pointeurs 5e_C4.2 → C4.8 badgés NEW | ✅ |

## Limites connues

- Google Fonts inaccessible dans le bac à sable de test : erreurs réseau
  filtrées (la page utilise des polices de repli système, sans incidence).
- Tests exécutés en local (`file://`) ; le comportement GitHub Pages est
  identique (aucune requête serveur, liens relatifs).
- La version 🅰 (sortie parking + maquette Grove) n'est pas testable en
  sandbox : la page l'annonce comme option matérielle sans en dépendre.

## 15/11/2026 — Les chaînes sous les yeux (étiquettes posées dans le schéma)

Les questions des chaînes (activités 2 et 3) se jouent dans le schéma des deux chaînes, construit d'une activité à
l'autre ; un échauffement de mémoire ouvre la séance 6 (clé 9 de la progression). Outil commun :
`_outils/chaine_a_completer/`.

- `node tests_5e_C4.1-C4.8_sequence.mjs` : **65 / 65** (activité 2 sur 11 réponses, activité 3 sur 11, progression sur 9,
  séance 6 à 40 min, un test pour l'échauffement).
- `node tests_regle_311_5e_C4.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus ; les quatre schémas
  joués en étiquettes ; 224 / 224 pourquoi.
- `python3 _outils/controle_chaine_a_completer.py` : ✅.
- Fiche papier de la séance 2 imprimée en PDF et regardée : les deux schémas tiennent dans la page, cases vides à
  remplir au stylo, étiquettes écrites dessous.

Non exécuté : un vrai téléphone, une vraie tablette, Firefox, Safari.

## Reprise du 28/11/2026 — un billet de sortie (n°330)

- `node tests_5e_C4.1-C4.8_sequence.mjs` : **71 / 71** (cinq tests neufs : le billet existe à la séance 6 ; deux zones
  gardées et deux versions étayées ; deux critères, des contre-exemples, aucun bouton ; juste avant le Bonus ; la
  réponse survit au rechargement).
- `node tests_5e_C4.1-C4.8_qcm.mjs` : **25 / 25** ; `node tests_regle_311_5e_C4.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (P1 était à 1). `balayer_questions_qcm.mjs --apres` :
  36 questions, 0 écart. Contrôles des QCM, des schémas (0 ✘), de l'aération, des règles d'or, du squelette, du mode
  mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_5e_C4.1-C4.8_sequence.mjs →  71 / 71
- tests_regle_311_5e_C4.1.mjs →  ══ 5e_C4.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ | S5:vu,lien ok,l=390,✔ | S6:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 03/12/2026 — Le lampadaire en 3D, du jour à la nuit (activité 1)

Décision de Pascal du 03/12/2026 (« 1 et 2 oui ») : le lampadaire est le prochain objet en 3D. Branche
`fable/theme-2/lampadaire-3d`, partie de `main` du 03/12/2026. Rendu le 03/12/2026 sur le poste de Pascal (Blender
5.1.1, Cycles, OptiX, RTX 3070, dans un Blender lancé en arrière-plan, 160 échantillons : 2 à 3 s par image) ;
assemblage, bancs et contrôles dans cette session, avec Chromium, le 03/12/2026.

### Banc du film — `python3 tests_lampadaire_3d.py` : **29 / 29**

- les fichiers : `.mp4` (H.264) et `.webm` (VP9), 960 × 676, 24 images/s, 8 s (192 images), muets ; moins de 600 Ko
  par film et de 100 Ko pour l'affiche (363,6 Ko, 333,7 Ko, 76,5 Ko) ; la dernière image du film est son affiche ;
- les scripts de fabrication (`generer.py`, `habiller.py`, `assembler.sh`, et l'atelier commun) ;
- la légende porte les treize numéros de l'image, dans l'ordre, avec **les mots de la figure** (n°348) ;
- la page : le bloc est dans l'activité 1, entre le schéma annoté et la figure « pièce par pièce » ; rien n'est demandé
  avant « Lancer » (`preload="none"`) ; le film se joue une fois, sans boucle, et s'arrête sur l'image complète ; sa
  description ne nomme aucune fonction (c'est l'activité) ;
- à 390 et 1 280 px : aucun débordement ; aucune ressource distante, aucune erreur JavaScript ;
- à l'impression : le bloc est caché, la séquence garde ses **6 pages** ; « mouvement réduit » : l'affiche, aucun film ne
  part seul ; mode mission : le bloc se montre avec l'activité 1.

**Le banc sait échouer** (essai fait puis défait) : le `.webm` retiré du disque et la ligne 12 retirée de la légende
donnent 21 / 25 et la sortie 1. L'épinglé du contexte (n°375) de l'activité 1 ne copie pas le film (vérifié en
l'ouvrant).

### Bancs existants, rejoués

`node tests_5e_C4.1-C4.8_sequence.mjs` : 71 / 71 · `node tests_regle_311_5e_C4.1.mjs` : 34 / 34.

### Contrôles de `_outils/`

Verts : `controle_medias.py`, `controle_liens.py`, `controle_licence.py`, `controle_loupe.py`, `controle_tactile.py` ;
sur la page : `controle_impression.mjs`, `controle_page_ouverte.mjs`, `controle_hors_ligne.mjs`, `controle_squelette.mjs`,
`controle_mouvement.py` (M1 0, M2 0), `controle_debordement.py`.

### Revue d'écran

Quatre essais regardés avant le rendu final : le lampadaire trop petit dans l'image (caméra rapprochée) ; le jour qui ne
se distinguait pas de la nuit (un ciel bleu le jour, qui passe au bleu nuit ; un soleil plus fort) ; le passant visible,
immobile, dès la première image, puis hors champ au moment où le détecteur le repère (il entre par la droite, absent
avant). Sur l'affiche : la pastille 13 touchait le bas de l'image, et son trait finissait sur le trottoir (remontée, et
posée sur la face du socle). Captures avant/après à 390 px dans `_generation/film_lampadaire/captures/`.

### Ce qui n'est pas vérifié

- la lecture du film sur les postes du collège, sous Safari et sur tablette ;
- que le film soit clair pour un élève de 5e : cela se regarde en classe ;
- le rendu lui-même n'est pas rejoué ici (l'espace de travail n'a pas de carte graphique).

## 04/12/2026 — La version sans numéros du film (pour 5e_C5.1 et 5e_C6.1)

`habiller.py --sans-numeros` et `assembler.sh … --sans-numeros` tirent des mêmes rendus une version sans pastilles
(`Films/lampadaire_3d_sans_numeros.*`, `Images/lampadaire_3d_sans_numeros.jpg`), posée dans 5e_C5.1 et 5e_C6.1 ; aucune
page de ce lot ne l'affiche. Le film de ce lot n'a pas été réencodé. `python3 tests_lampadaire_3d.py` rejoué après le
changement des deux scripts : **29 / 29** (04/12/2026).

## 05/12/2026 — Passe n°378 « Moins à lire, plus à voir et à entendre »

Branche `fable/theme-2/cle378-lampadaire-c41`, partie de `main` du 05/12/2026 ; Chromium, 390 et 1 280 px.

**Ce qui change à l'écran** : les sept « ⚠ Erreurs fréquentes » passent dans un volet titré (le motif du pilote
4e_C9.1) ; la « 📝 Synthèse de la séquence » garde son titre, son contenu se déplie ; le billet de sortie montre la
fontaine (dessin légendé à la place de la phrase-liste) ; la sonnette du réinvestissement est dessinée. Le
positionnement reste visible : `controle_squelette.mjs` l'exige à la dernière séance (n°306, D2), un premier essai
qui le repliait a été refusé et défait. Rien n'est retiré ; à l'impression, les volets s'ouvrent.

**Mesures** (`mesurer_charge.mjs`, mots visibles à 390 px), avant → après : S1 1 345 → 1 322 · S2 1 116 → 1 067 ·
S3 723 → 697 · S4 502 → 478 · S5 713 → 657 · **S6 2 582 → 2 263**. Blocs de 60 mots et plus sans visuel
(`audit_densite_lecture.py`) : 17 / 23 → 14 / 22 ; les 14 restants, jugés : cinq reprises « sans regarder » et le bilan
(réflexion), trois blocs d'orientation hors séance, la chaîne à compléter de la séance 3 (dessinée par script : l'outil
ne la voit pas), la table des lampadaires (séance 4), les deux en-têtes des ateliers FAST incrustés (engendrés).

**Bancs** : `tests_cle378_5e_C4.1.py` (neuf) **9 / 9**, et il sait échouer (synthèse ouverte, dessin retiré : 7 / 9) ;
`tests_5e_C4.1-C4.8_sequence.mjs` 71 / 71 ; `tests_regle_311_5e_C4.1.mjs` 34 / 34 ; `tests_lampadaire_3d.py` 29 / 29 ;
`tests_5e_C4.1-C4.8_qcm.mjs` 25 / 25. **Contrôles** verts : squelette, page ouverte, élève qui ne lit pas, aération
(--strict), impression, débordement, tactile, palette, mode mission (site), médias, licence.
Captures avant / après à 390 px dans `_generation/captures_cle378/` (billet de sortie, sonnette), regardées, et le
billet à 1 280 px.

**Non fait** : la voix des consignes (n°379) — Piper et son modèle validé ne sont que sur le poste de Pascal ; la séance 6
reste à 2 263 mots (voir le journal) ; un vrai téléphone.
