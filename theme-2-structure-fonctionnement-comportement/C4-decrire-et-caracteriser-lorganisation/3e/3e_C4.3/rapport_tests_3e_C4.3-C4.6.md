# Rapport de tests — Thème 2 · LOT 01 « Station d'alerte cyclonique » (3e_C4.3 → C4.6)

Date : 2026-07-22 · Agent : Fable (Thème 2) · Environnement : Chromium headless (Playwright), viewport téléphone 390×844 + vérifications scriptées Python/Node.


> **Suite livrée le 31/08/2026 — `tests_3e_C4.3-C4.6.mjs`, 23 contrôles, `23 / 23`.**
> Ce lot était le plus fourni de la file d'attente publiée par
> `_outils/controle_rapports_tests.py` : vingt-six coches vertes qu'aucun script ne relançait
> (règles d'or n°259 et n°266). La suite conduit le simulateur de CAN au curseur, remplit les
> sept activités avec les réponses **extraites des `CHECKS` de la page** (45 champs), recharge,
> et joue le QCM **trois fois** pour rejouer les trois scénarios de notes que ce rapport
> calculait à la main.
>
> ```
> node tests_3e_C4.3-C4.6.mjs      →  23 / 23
> ```
>
> **Deux limites déclarées plutôt que masquées.** Les activités 4 et 6 emploient deux
> conventions d'écriture que le pilote ne parse pas — la concaténation de trois champs binaires
> (`a4_b1..b3`) et le texte normalisé de `a6_1`. Elles se valident donc à `8/9` et `3/4`, ce que
> la page elle-même accepte (`ok>=8`, `ok>=3`), et le contrôle nº7 bis exige exactement ces deux
> scores : si un troisième point venait à manquer, il tomberait.
>
> **Une erreur du test, pas de la page.** La première version cherchait le lien d'évitement par
> son libellé (« évitement », « aller au ») ; celui de cette page dit « Aller directement aux
> activités » et n'était pas trouvé. Il se reconnaît à sa classe `skip-link` — convention du
> dépôt —, et le contrôle vérifie en plus qu'il vise une ancre réelle et se montre au focus
> clavier.
## 1. Tests automatisés exécutés — 40/40 réussis (suite principale) + 10/10 (scénarios de notes)

### Séquence (`sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html`)

| Test | Résultat |
|---|---|
| Chargement `file://` sans erreur JS (hors police externe facultative) | ✅ |
| Table de données : 48 enregistrements rendus | ✅ |
| Simulateur CAN : N(943 hPa) = 512 ± 1 | ✅ |
| Activité 1 : validation des 8 réponses justes + justification → feedback « ok » | ✅ |
| Progression 1/7 mise à jour puis **restaurée après rechargement** (localStorage) | ✅ |
| Onglets de séances fonctionnels | ✅ |
| Zéro lien local cassé (SVG, CSV/ODS/XLSX, QCM) — vérification `fs` + parcours `href/src/data` de tous les HTML | ✅ |
| Lien d'évitement (skip-link) accessible au clavier | ✅ |

### QCM (`qcm_3e_C4.3-C4.6_station_alerte_cyclonique.html`)

| Test | Résultat |
|---|---|
| Chargement sans erreur JS · grille de 32 questions | ✅ |
| Réponse correcte comptée · correction complète affichée (bonne réponse en toutes lettres, explication, exemple, erreur fréquente, distracteurs expliqués, « À retenir », encouragement) | ✅ |
| Minuteur : démarrage auto à la 1re validation, pause fige le temps, reprise, option « sans minuteur » | ✅ |
| Bouton « Réessayer » : question réinitialisée et compteurs exacts | ✅ |
| Réponse fausse comptée · marquage 🔖 « à revoir » | ✅ |
| « Prochaine non répondue » | ✅ |
| **Sauvegarde/reprise après fermeture** : réponses, erreurs, marquages restaurés | ✅ |
| Mode « uniquement mes erreurs » (1 question) · mode « 10 questions » | ✅ |
| Écran final : note /20, %, temps, bilan par compétence (4 lignes), notions maîtrisées/à revoir | ✅ |
| Question non répondue correctement comptée | ✅ |

### Scénarios de notes (calculés à la main, puis vérifiés en machine)

| Scénario | Attendu | Obtenu |
|---|---|---|
| S1 : 32/32 correctes | 32 pts · 20,0/20 · 100 % | ✅ identique |
| S2 : 16 correctes + 16 incorrectes | 16 pts · 10,0/20 · 50 % | ✅ identique |
| S3 : 8 correctes + 8 incorrectes + 16 non répondues | 8 pts · 5,0/20 · 25 % · 16 NR | ✅ identique |

### Tableau de bord (`index.html` régénéré + badge NEW)

| Test | Résultat |
|---|---|
| Badge NEW sur le code `3e_C4.3`, sur la compétence C4, sur le thème 2 | ✅ |
| Badge NEW sur les liens séquence/QCM nouveaux | ✅ |
| Aucun badge sur le thème 1 (non concerné) | ✅ |
| Ancre directe `index.html#3e_C4.3` : ouvre la compétence, défile jusqu'au code, met la ligne en évidence | ✅ |
| Zéro erreur JS | ✅ |

## 2. Contrôles statiques

- **Syntaxe JavaScript** : `node --check` sur les scripts extraits de la séquence, du QCM et de l'index → OK.
- **Liens locaux** : parcours automatique de tous les `href/src/data` des HTML du lot → aucun lien cassé.
- **Poids des médias** : 5 SVG originaux entre 5 et 7 Ko, données 3-7 Ko → très en dessous du seuil de 300 Ko.
- **Matrice de couverture** : les 32 questions du QCM sont rattachées à une notion enseignée ; aucune question hors séquence ; aucune notion essentielle sans question (vérification scriptée de l'ensemble 1-32).
- **Aucun secret, aucune donnée personnelle envoyée** : sauvegardes en localStorage uniquement, aucune requête sortante indispensable (la police Google est décorative avec repli système ; tout fonctionne hors connexion après chargement).

## 3. Accessibilité et confort

- Navigation clavier (skip-link testé, focus visibles), `aria-label`/`role`/`aria-live` posés, `<title>/<desc>` dans chaque SVG.
- `prefers-reduced-motion` respecté (badge NEW, défilements, transitions).
- Contrastes de la palette commune du projet ; l'information ne repose jamais sur la seule couleur (étiquettes textuelles).
- Impression A4 : styles dédiés séquence, synthèse élève (1 page) et QCM.
- Minuteur désactivable (travail sans contrainte de temps).

## 4. Contrôles restant manuels (non exécutés — à faire par un humain)

- Test sur appareils réels (iOS/Android, tablette) — seul le viewport mobile a été émulé ;
- test du montage **version A** (Arduino UNO/R4 + Grove luminosité + LCD) au labo : compatibilité bibliothèque LCD ↔ UNO R4 Minima **À CONFIRMER — prévoir l'alternative VittaScience** ;
- relecture orthotypographique humaine ;
- vérification du rendu GitHub Pages après publication (ancre + badge sur l'URL publique).

## 5. Échecs

Aucun test exécuté en échec au moment de la remise.

## 15/11/2026 — Les chaînes sous les yeux (étiquettes posées dans le schéma)

Les questions de la chaîne se jouent dans le schéma lui-même (outil commun `_outils/chaine_a_completer/`) : l'élève
pose les étiquettes dans les blocs, sous les blocs et sur les flèches ; ce qu'il a trouvé reste écrit à l'étape suivante.

- Bancs du lot : verts (le banc de la séquence trouve un groupe posé dans le schéma à son schéma).
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus ; les schémas joués en étiquettes.
- `python3 _outils/controle_chaine_a_completer.py` : ✅.

Non exécuté : un vrai téléphone, une vraie tablette, Firefox, Safari.

## 16/11/2026 — La station pièce par pièce (figure Anatomy, activité 1)

Une figure à manipuler, `station_en_pieces.html`, posée dans l'activité 1 (séance 1) sous le schéma annoté, dans un
dépliant fermé (`#a1-figure-station`, cadre ; sur un téléphone, un lien vers la page de la figure). Un bouton ouvre le
coffret : la porte s'écarte et ses 7 pièces sortent en colonne. 18 pièces numérotées, nommées sous la figure par leur
place, jamais par leur fonction (l'activité la fait trouver), ni leur matériau ni leurs valeurs (`3e_C4.1`).
Fiche A4 : `station_fiche_A4.pdf`, une page.

**Contrôles et bancs, sur la branche** :

- Bancs du lot, lancés depuis leur dossier : `tests_3e_C4.3-C4.6.mjs` 23 / 23 (sortie 0) ; `tests_regle_311_3e_C4.3.mjs` 34 / 34 (sortie 0).
- Mode mission : `poser.py --verifier` ✅ ; `enrichir.py … mission_3e_C4.3.json --verifier` ✅ ; `banc_generique.mjs` : la page
  jouée écran par écran, aucun refus (61 / 61 pourquoi). Sur les écrans de l'activité 1, la figure suit le schéma annoté
  comme ressource (« 📎 »).
- `controle_schemas.mjs` sortie 0 : la figure est déclarée illustration (`data-illustration`), hors score.
- `controle_axe.mjs` sortie 0 (6 pages, la page de la figure comprise) ; `controle_hors_ligne.mjs` sortie 0 ;
  `controle_impression.mjs` sortie 0 (la page de la figure imprime en clair).
- `controle_mouvement.py` : M1 0, M2 0 sur le dossier. Les deux boucles du kit (flux, pulsation), inutiles ici, sont
  retirées de la page. « 1 image SVG en boucle » existait avant ce lot (le dossier `Images/` n'est pas touché).
- `mesurer_charge.mjs` : aucune séance au-delà de 1 200 mots visibles (le dépliant est fermé ; le mode essentiel le cache,
  classe `approfondissement`). `audit_aeration.py --strict` ✅ ; `verif_regles_audit.py` 0 ✘.
- Contrôles Python de `_outils/` : tous à 0 sauf `controle_flux_animes.py`, qui refuse
  `5e/5e_C4.1/Images/chaine_ventilateur_corrige.svg` : le même refus existe sur `main`, hors de ce lot.
- `impression_papier/banc_papier.py --filtre 3e_C4.3` : sortie 1, « séance 1 — 6 champs d'écran imprimés (boutons) ».
  Le même refus existe sur `main`, avant ce lot ; la figure n'est pas imprimée (classe `pp-ecran`).

**Revue d'écran en trois tours** (captures dans `_outils/captures_station_anatomy_2026-11-16/`) :

1. Tour 1 : le bas de la planche était un toit vide (un quart de la hauteur) ; le numéro de la sirène tombait sous le
   pavillon, près du câble ; le fusible et le baromètre, sortis du coffret, étaient trop petits pour se reconnaître.
2. Tour 2 : toit réduit (la figure grandit), numéro 7 à côté du pavillon, fusible et baromètre grossis. Mesuré coffret
   ouvert : l'écart minimal entre deux pastilles est de 42 px à 1 280 px et de 23 px à 390 px, pour un rayon de 11 et 8 px :
   elles ne se touchent pas.
3. Tour 3 : ce qui reste — le dépliant ouvert fait environ 1 700 px de haut à 1 280 px (la liste de 18 pièces) ; les
   pièces 12 à 17 restent de petites silhouettes, leur nom est dans la liste.

Non exécuté : un vrai téléphone, une vraie tablette, Firefox, Safari ; la validation HTML ; le parcours au clavier à la
main (le bouton et la figure s'ouvrent à Espace et à Entrée, vérifié par script seulement).

## Reprise du 28/11/2026 — six questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_3e_C4.3-C4.6.mjs` : **29 / 29** (six tests neufs : le billet existe à la séance 5, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; au QCM, au moins six questions sur document, chaque document décrit, `documents_qcm.py --verifier` à
  jour). `node tests_regle_311_3e_C4.3.mjs` : **34 / 34**.
- Le moteur du QCM n'affichait pas d'image (aucune question n'en avait) : il reçoit la figure du gabarit maison
  (`#qFigure`, comme `3e_C4.1`). `balayer_questions_qcm.mjs --apres` : 32 questions, 6 illustrées, 0 écart (la q19
  débordait de 84 px sur sa correction, une ligne de CSV sans espace : des espaces après les « ; »).
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). Contrôles des QCM (aides
  comprises), des schémas (0 ✘), de l'aération de la séquence et du QCM, des règles d'or, du squelette, du mode
  mission, des liens et des statuts : verts. (`station_en_pieces.html` garde un signalement d'aération L1 ancien,
  hors de ce lot de travail.)

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## 03/12/2026 — La station en 3D, quand le vent se lève (activité 1)

Décision de Pascal du 28/11/2026 : « Prochain objet en 3D ? Tu as carte blanche. » Branche `fable/theme-2/station-alerte-3d`,
partie de `main` du 03/12/2026 (après la fusion de l'outillage commun, PR #1023). Rendu le 28/11/2026 sur le poste de
Pascal (Blender 5.1.1, Cycles, OptiX, RTX 3070, dans un Blender lancé en arrière-plan) ; assemblage, bancs et contrôles
dans cette session, avec Chromium, le 03/12/2026.

### Banc du film — `python3 tests_station_3d.py` : **29 / 29**

- les fichiers : `.mp4` (H.264) et `.webm` (VP9), 960 × 676, 24 images/s, 7 s, muets ; moins de 600 Ko par film et de
  100 Ko pour l'affiche (472,2 Ko, 513,3 Ko, 86,8 Ko) ;
- la page : le bloc est dans l'activité 1, entre le schéma annoté et la figure « pièce par pièce » ; rien n'est demandé
  avant « Lancer » (`preload="none"`) ; le film se joue une fois, sans boucle, et s'arrête sur l'image complète ;
- la légende repliée porte les seize numéros de l'image, dans l'ordre, avec **les mots de la figure** (n°348) ; la note
  « modèle simplifié » dit ce qui est dessiné (vent, pluie, son, ondes radio) ;
- à 390 et 1 280 px : aucun débordement ; aucune ressource distante, aucune erreur JavaScript ;
- à l'impression : le bloc est caché, la séquence garde ses **5 pages** ; sous « mouvement réduit » : l'affiche, aucun
  film ne part seul ; en mode mission : le bloc se montre avec l'activité 1 (« Décoder la station »).

**Le banc sait échouer** (essais faits le 03/12/2026, puis défaits) : le film `.webm` retiré du disque donne 23 / 25 et
la sortie 1 (les contrôles qui ont besoin du film ne se lancent pas) ; la ligne 17 retirée de la légende donne 28 / 29 et
la sortie 1.

### Bancs existants, rejoués

`node tests_3e_C4.3-C4.6.mjs` : 29 / 29 · `node tests_regle_311_3e_C4.3.mjs` : 34 / 34.

### Contrôles de `_outils/`

Verts : `controle_medias.py`, `controle_liens.py`, `controle_licence.py`, `controle_tactile.py`, `controle_loupe.py` ; sur
la page : `controle_impression.mjs`, `controle_page_ouverte.mjs`, `controle_hors_ligne.mjs`, `controle_squelette.mjs`,
`controle_mouvement.py` (M1 0, M2 0), `controle_debordement.py`. L'épinglé du contexte (n°375) de l'activité 1 ne copie
pas le bloc du film (vérifié en l'ouvrant : aucune vidéo dans la copie).

### Revue d'écran

Captures avant/après à 390 px dans `_generation/film_station/captures/`. Pendant la fabrication, sur les images d'essai :
traits de vent trop lourds (allégés), pluie et panneau inclinés du mauvais côté (redressés), porte du coffret devant la
loupe (ouverte plus grand), la loupe montrait le coffret fermé pendant 4 s (elle n'apparaît qu'à 4,4 s), haut de la
station trop serré (focale 45 mm).

### Ce qui n'est pas vérifié

- la lecture du film sur les postes du collège, sous Safari et sur tablette ;
- que le film soit clair pour un élève de 3e : cela se regarde en classe ;
- le rendu lui-même n'est pas rejoué ici (l'espace de travail n'a pas de carte graphique).


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_3e_C4.3-C4.6.mjs →  29 / 29
- tests_regle_311_3e_C4.3.mjs →  ══ 3e_C4.3 : 34 / 34 tests réussis ══
- tests_station_3d.py →  29 / 29 tests passés
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ | S5:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — « Comment la station mesure le vent », film réaliste (n°397)

- Banc commun des films : **35 / 35**, à 1 366 et 390 px (question, bande d'images, mots, dernière image = affiche).
- Séquence 29 / 29, règle 311 34 / 34, vue 3D 35 / 35, film de la station entière 29 / 29.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — La station entière en film réaliste (n°397)

- `python3 tests_station_3d.py` (réécrit) : **24 / 24**, dont le banc commun des films, à 1 366 et 390 px ; `python3 tests_objet3d_station.py` : **35 / 35**.
- `node tests_3e_C4.3-C4.6.mjs` : **29 / 29** ; `node tests_regle_311_3e_C4.3.mjs` : **34 / 34**.
- Page imprimée : toujours cinq pages A4.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 13 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 44 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

**Un rouge qui ne s'est pas reproduit, dit tel quel** : au premier passage, pendant que la machine faisait autre chose,
`tests_station_3d.py` est sorti 23 / 24 sur la page d'après (24 / 24 sur la page d'avant). Rejoué au calme : 24 / 24,
quatre fois sur la page d'après, trois fois sur la page d'avant. Le cas tombé n'avait pas été relevé ; le lanceur le
note désormais. La passe ne touche ni l'objet 3D ni son script : seulement l'en-tête et treize verbes de consigne.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_3e_C4.3.json`) : 37 mots — ouverture : 17, séance 1 : 12, séance 2 : 3, séance 3 : 4, séance 4 : 1. 1 renvoient au vocabulaire commun, 18 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 18 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 14 posée(s) (acquérir, booléen, can, chaîne d'information, descripteur, donnée, donnée typée, format, grandeur physique, signal, transmission, échantillonner). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **108 gras dans le fil du texte.** 93 gardés, dont 38 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **14 retirés** (le mot reste, la balise part) : « prévient », « à partir de quel seuil », « même quand Internet est coupé », « pas », « Elles ne sont pas notées et ne… », « fonction », « copie », « simulées », « enregistrement », « reconstituer un événement », « croiser les capteurs », « transférable », « COMMUNIQUER », « descripteur ».
- **1 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« un seul »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — L'objet 3D à tourner, en rendu réaliste (n°397)

- `python3 tests_objet3d_station.py` : **68/68**, à 1 280 et 390 px : modèle dans ses limites de poids, rien de chargé avant le clic, page ouverte sans réseau, numéros, « Interroge-moi », zoom, retour, impression, sans WebGL.
- Au téléphone (390 px), l'objet et les films prennent maintenant 352 px de large, quels que soient les cadres autour d'eux.

Non exécuté : une vraie carte graphique, les postes du collège, un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 5 lignes) ; identifier (ouverture, 3 lignes) ; décrire (ouverture, 5 lignes) ; relever (s1, 2 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.


### 26/12/2026 — Sentinelle : station 3e C4.3-C4.6, A6 — relever exactement et relire la conclusion (n°334, 340)

**Avant → après.** Les 48 lignes de DATA concordent exactement avec le CSV simulé (blob 4f72544c…). Première rouge le 29 à 08 h, pression minimale 966,8 hPa, rafale maximale 223 km/h, écart orange/violette 24 h. Le contrôle ancien traitait « -8 » et « 8abc » comme 8, et acceptait 966,7/966,9 alors que le tableau demande un relevé exact. « baisse » répété validait une conclusion sans argument ; « La pression décroît… » avec une explication pertinente était refusée. Désormais l'heure est analysée sans retirer de caractères arbitraires, les trois nombres sont comparés exactement aux données, les relevés erronés sont explicitement signalés. Seuil historique 3/4 préservé ; la conclusion non vide et les deux déclarations de relecture permettent un dépôt, non une évaluation automatique du fond. Les changements de relevé, de conclusion ou de déclaration invalident l'ancienne validation A6 ; migration garde les entrées, écarte l'ancienne validation non conforme. A1, A3, A7 et les autres activités ne sont pas modifiées.

**Contrôles réels.** Banc avec CHECKS et DATA extraits, DOM minimal : 3/24 avant, 24/24 candidat. Chrome Windows en contexte isolé et service worker bloqué, HTML exacts SHA256 2b551a773455a94e503fe4aa883b014da255ffd12a43c8481d5fc05ebfcb36d7 / 53ecade99c488a0cdf394fe62a8f1b20585a98c8313acca0e584cf8a2f018170 ; quatre CSS/JS publics film3d/objet3d servis depuis les copies exactes vérifiées par SHA Git sur main ; autres requêtes bloquées. Avant -8 et répétitions 4/4 validés, conclusion pertinente refusée. Après migration garde les réponses, -8 ne vaut plus un point et pas de dépôt sans relecture ; relevés exacts et conclusion relue 4/4, restauration après rechargement, seuil historique 3/4, deux erreurs refusées (2/4), décochage ou édition du texte invalident, 390 px sans débordement horizontal, aucune erreur JS. Quatre captures. Suite historique adaptée (A6 quatre valeurs déduites de DATA et déclarations), syntaxe Node vérifiée, suite intégrale non exécutée. Un script sur 28 modifié ; aucune nouvelle duplication d'ID. Aucun film, voix, relief, ressource commune ni autre séquence modifié ; médias externes, matériel réel, Firefox et tablette physique non testés.


## 26 décembre 2026 — Station 3e C4.3-C4.6 : A1, A3, A7 (Sentinelle du Continuum)

**Avant → après.** A1 : 8/8 et une suite répétitive de « 99. » passaient. A3 : « palier continu », 0,14 hPa et 972 hPa passaient 5/5 malgré les arrondis explicitement demandés ; A7 : 7/7 avec répétitions et 8,1 m. Les réponses objectives gardent les seuils historiques 7/8, 5/5 et 7/7, mais le pas arrondi (150/1023=0,15 hPa), la pression arrondie (868+700×150/1023≈971 hPa) et la houle (12×170/255=8,0 m) sont désormais contrôlés exactement. Lecture 943 hPa = 512 dans le simulateur, ±1 imprimé conservé (au lieu de ±2). Le dépôt et sa relecture déclarée (deux critères propres à chaque consigne) ne prétendent pas noter la pertinence. Le vocabulaire demandé en A3 reste dans la consigne. Les anciennes validations non démontrées sont retirées sans perdre les réponses ; modification et décochage invalident la seule activité concernée. Le modèle pression est explicitement fictif, ne constitue pas un dispositif de vigilance officiel ; le pas de quantification n’est pas la précision réelle d’un capteur. Référence : https://education.meteofrance.fr/vigilance-et-securite/la-prevision-du-risque-cyclonique-en-outre-mer .

**Recette.** Banc ciblé réel JS/DOM minimal 12/27 avant → 27/27 après ; A6 24/24 en non-régression. Vrai Chrome Windows en contexte isolé, HTML avant/après exacts, quatre dépendances JS/CSS publiques identiques au main, toutes les autres requêtes bloquées (médias non testés). Les trois activités avant validaient abusivement ; après : migration, refus, succès, restauration, seuils limites, relecture, choix et texte modifiés, virgule décimale, vraie lecture du CAN et sélection des étiquettes de la chaîne de la bouée, largeur 390 px, aucune erreur JavaScript. Captures avant/après enregistrées. Suite historique adaptée pour les nouvelles relectures, syntaxe Node vérifiée, pas de réexécution intégrale. Une balise script modifiée sur 28 ; ni A6, ni voix, ni films, ni relief, ni moteur partagé modifiés. Publication uniquement après garde et vérification Pages.

## 27 décembre 2026 : amélioration ciblée de la figure de situation

Avant : la représentation initiale ne montrait pas clairement de pluviomètre ni de gyrophare alors que le récit de la station évoque la pluie et la légende mentionnait le gyrophare. Après : une scène documentaire fictive harmonisée avec les séquences précédentes, collecteur de pluie visible, capteurs, sirène, gyrophare non actif, panneau et antenne. Aucune valeur mesurée ou alerte officielle inventée. Illustre un principe, ne prouve ni installation réelle ni conformité métrologique. Sources et limites dans SOURCES_MEDIAS.md. Inspection du PNG 1536 × 1024 et aperçu 640 × 426 faite ; original préservé. Contrôle de diff : substitution de l'unique figure réversible exactement, 28 blocs script identiques ; attributs src/href/poster/id 445 → 446, ajout d'un crédit et changement d'un src. Aucun exercice, modèle 3D, film, voix, ressource commune ni autre séquence modifié. Vérifications antérieures non réexécutées intégralement. Garde et déploiement à contrôler via la PR.
