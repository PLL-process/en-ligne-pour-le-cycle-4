# Rapport de tests — Lot 4e_C4.1 → C4.9 « Le jardin connecté »

**Suite** : `tests_4e_C4.1-C4.9.mjs`, livrée dans ce dossier · **Outil** : Playwright
(Chromium headless), viewport mobile 390 × 844, pages en `file://` (hors ligne) ·
**Rejouée le 31/08/2026, puis le 04/11/2026** · **Verdict : 52 / 52 ✅** (35 / 35 le 31/08/2026)

> **Mise à jour du 24/10/2026.** L'exercice « Le cahier des charges : critère, niveau, flexibilité » (atelier du diagramme pieuvre, 4e) est inséré en tête de l'activité 5, qui passe à 55 min et exige sa réussite. La suite compte désormais **39 contrôles, 39 / 39** : l'activité 5 refusée sans l'exercice, l'exercice vérifié à vide puis rempli juste (classes F0 à F3 comprises), et ses réponses retrouvées au rechargement.

> **Mise à jour du 31/10/2026 — règle d'or n°317.** L'exercice 6 incrusté se complète maintenant dans le tableau du
> cahier des charges, par 22 menus déroulants (`pv_4e_e6__cdcf_<ligne>_<colonne>`), réincrusté depuis l'atelier. La
> suite le remplit par ses menus (bonnes options lues dans la définition JSON) et compte **41 contrôles, 41 / 41** :
> **15 ter bis** une case fausse exprès, son retour écrit sous la case (✘ et pourquoi) et relié au menu ;
> **18 ter** au rechargement, 1 choix radio, les 22 menus justes et affichés en texte, l'exigence écrite ;
> **18 quater** à l'impression, les 22 choix en texte, ni menu ni liste d'options. Banc n°311 : 34 / 34.
> La page retire à l'impression la liste d'options que la fiche papier ajoute sous chaque menu, et resserre à 390 px
> les marges des deux cadres de l'exercice (le tableau passe de 170 à 210 px de large).

> **Mise à jour du 04/11/2026 — « Trace la courbe ! » se fait à l'écran (Bonus, défi données).** La consigne demandait
> une table et une courbe, et la réponse était une zone de texte. Le défi a maintenant une **vraie table** (`#defiDonnees`,
> 6 lignes : horodatage date et heure, lieu, valeur ; la grandeur et son unité choisies en tête, l'unité écrite dans
> l'en-tête de la colonne) et **la courbe qui se trace** dès deux mesures complètes (SVG dans la page : le temps en
> abscisse, gradué régulièrement, la grandeur et son unité en ordonnée, les points reliés dans l'ordre du temps, une
> courbe par lieu avec sa légende). Une valeur impossible (un texte, « 24 °C », 140 %) est signalée sous sa case, sans
> bloquer le reste ; une unité qui ne va pas avec la grandeur, sous son menu. « Vérifier » donne un retour par manque, et
> un corrigé replié dit ce qu'on attend d'une table et d'une courbe justes, avec les erreurs classiques. La zone
> `bonusRep` reste. La suite compte **52 contrôles, 52 / 52** : **33** à **43** (la table et son cadre au départ ; une,
> deux, six mesures ; une valeur impossible ; l'unité ; « Vérifier » ; la sauvegarde ; 390 px et 1 280 px ; l'impression
> remplie et vide ; le clavier ; aucune erreur JS). Hors suite : `controle_schemas.mjs` sur 14 états de la courbe (vide,
> une mesure, six, deux lieux, une journée, un mois, des erreurs ; 1 280 et 390 px) : 0 ✘, 0 ⚠. La séance 4 imprimée
> passe de 3 à 4 pages (la table et le cadre de la courbe).

```
cd theme-2-.../C4-.../4e/4e_C4.1 && node tests_4e_C4.1-C4.9.mjs
```

> **Ce que ce rapport disait avant le 31/08/2026.** Il portait 21 coches et les
> attribuait à `tests_lot09.js`, un script qui n'a jamais été commité. Le relevé de
> `_outils/controle_rapports_tests.py` l'a mis en tête de la file des lots à payer ;
> la suite ci-dessus le paie (règles d'or n°259 et n°266). Les 21 lignes d'origine
> sont toutes reprises, et treize contrôles s'y ajoutent.

## Ce que cette suite éprouve en propre

Ce lot porte **deux verrous expérientiels de natures différentes**, et c'est ce qui le
rend intéressant à conduire :

- **l'explorateur de table** — trois bacs à filtrer, un compteur 3 / 3, et l'activité 3
  refusée tant que les trois n'ont pas été ouverts ;
- **le simulateur réseau** — trois pannes à diagnostiquer, où un **mauvais** diagnostic
  est refusé sans faire avancer le compteur.

La suite se trompe donc **exprès** une fois, vérifie que la page refuse et que le compteur
ne bouge pas, puis répare. Les deux verrous sont éprouvés dans les deux sens : l'activité
est d'abord refusée avec **toutes les réponses justes**, puis validée une fois le geste fait.

## Ce que la suite ne recopie pas

Les **32 champs** de réponse sont extraits des fonctions `CHECKS` de la page — billet
d'entrée compris, qui est rangé dans `CHECKS[0]`. La bonne cause de chaque panne est lue
dans la table `PANNES` de la page ; la mauvaise que la suite donne exprès est prise dans
les options réelles du menu déroulant, jamais écrite ici (règle d'or n°268).

## Séquence — 26 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 1 | Chargement, titre « Le jardin connecté », codes du lot en tête | ✅ |
| 2 | 4 onglets de séance, bascule vers S4 puis retour S1 | ✅ |
| 3 | **Aucune expérience enregistrée au chargement** — les deux verrous fermés (n°226) | ✅ |
| 4 | 32 champs attendus extraits des `CHECKS`, billet d'entrée compris | ✅ |
| 5 | Billet d'entrée : réclame d'abord les réponses manquantes, puis rend 3 / 3 | ✅ |
| 5 bis | **Le billet ne compte pas comme une activité** : la progression reste 0 / 5 | ✅ |
| 6 | Activité 1 validée **9 / 9** (alimenter, stocker, distribuer, convertir) | ✅ |
| 7 | Activité 2 validée **4 / 4** (acquérir, traiter, communiquer) | ✅ |
| 8 | **Activité 3 REFUSÉE malgré 6 réponses justes** — les bacs ne sont pas explorés | ✅ |
| 9 | Un bac filtré affiche sa requête et ses mesures ; compteur 1 / 3, verrou toujours fermé | ✅ |
| 10 | Les 3 bacs explorés → compteur 3 / 3 et `__exp.table` posé | ✅ |
| 11 | Activité 3 validée **6 / 6** une fois la table réellement explorée | ✅ |
| 12 | **Activité 4 REFUSÉE malgré 4 réponses justes** — les pannes ne sont pas résolues | ✅ |
| 13 | **Un mauvais diagnostic est refusé**, et le compteur ne bouge pas | ✅ |
| 13 bis | Les SYMPTÔMES de la panne sont affichés avant le diagnostic | ✅ |
| 14 | Les 3 pannes réparées → « 3 / 3 réseau réparé » et `__exp.reseau` posé | ✅ |
| 15 | Activité 4 validée **4 / 4** une fois les trois pannes diagnostiquées | ✅ |
| 16 | Activité 5 validée **6 / 6** (3D, injection, laser, perçage) | ✅ |
| 17 | Progression 5 / 5 et les quatre onglets portent leur coche | ✅ |
| 18 | Rechargement : réponses, validations **et les deux verrous** restaurés | ✅ |
| 18 bis | Les compteurs des deux simulateurs repartent à 3 / 3 après rechargement | ✅ |
| 19 | Blocs « Prêt·e » et « Bonus », un seul bouton vers le QCM | ✅ |
| 20 | Le bouton de fin de bilan tient dans sa largeur à 390 px (`scrollWidth` mesuré) | ✅ |
| 21 | Les 9 liens internes existent, y compris vers 4e_C4.7 et 4e_C6.2 | ✅ |
| 22 | Les 3 SVG référencés par la séquence existent sur le disque | ✅ |
| 23 | Hors ligne : aucune ressource distante, aucune modale, aucune erreur JS | ✅ |

Le contrôle 20 remplace la vérification visuelle d'origine (« bouton QCM sans
débordement ») par une **mesure** : `scrollWidth − clientWidth ≤ 1 px`. Un débordement
constaté à l'œil se reconstate à l'œil ; mesuré, il se rejoue.

## QCM — 9 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 24 | Chargement, titre, taille annoncée exacte (badge et compteur) | ✅ |
| 25 | 30 questions sur 4 familles : **EN 7 · ID 10 · RES 10 · PRO 3** | ✅ |
| 26 | Bonnes réponses A/B/C/D = **7 / 7 / 8 / 8** et `d[r]` vide partout | ✅ |
| 27 | **4** questions illustrées, fichiers présents sur le disque | ✅ |
| 28 | Gabarit maison complet : 4 options, 4 réfutations, `expl`, `ex`, `err`, `ret` | ✅ |
| 29 | Parcours **30 / 30 joué question par question** → **20,0 / 20**, bilan sur 4 familles | ✅ |
| 30 | La clé `localStorage` du QCM est écrite | ✅ |
| 31 | Le lien de retour vers la séquence pointe sur un fichier réel | ✅ |
| 32 | Aucune erreur JS sur le QCM | ✅ |

Le rapport d'origine annonçait **3** questions illustrées ; la banque en porte **4**. Le
manifeste de ce lot ne déclarait pas `questions_illustrees`, il n'était donc pas en écart —
mais le nombre écrit ici l'était, et il est corrigé.

## Six pictogrammes qui n'étaient documentés nulle part

`_outils/controle_medias.py`, livré en PR #322, relevait six SVG de ce dossier que le
`SOURCES_MEDIAS.md` ne nommait pas : les pictogrammes de la seconde banque,
`qcm_automatisation_premium.html`. Vérifiés un par un — SVG écrits à la main, sans raster
embarqué —, ils sont maintenant documentés. La dette du dépôt passe de 88 à **82** médias.

## Limites connues

- Tests exécutés uniquement en Chromium/Playwright — aucune compatibilité non testée n'est
  revendiquée.
- La version 🅰 (jardin réel) relève de l'enseignant : elle n'est pas simulable ici.
- Google Fonts inaccessible en sandbox : polices de repli, sans incidence — la suite ne
  compte pas ces requêtes comme des ressources distantes de la page (règle n°40).

## Reprise du 31/10/2026 — le plan du réseau du jardin, dessiné comme dans Packet Tracer

`Images/reseau_jardin_ip.svg` est redessiné dans le langage visuel des figures de SOS serre (4e_C4.7) : fond blanc, appareils
tels que le simulateur les montre (Home Router, Server-PT, AccessPoint-PT, SBC-PT, Tablet PC-PT), câbles droits avec le triangle
vert à chaque bout et le nom des ports (Ethernet 1, Ethernet 2, Fa0, Port 0), liaisons sans fil en pointillés. Les adresses ne
changent pas (box 192.168.1.1, serveur .10, carte .50 fixe, tablette .23 en DHCP) ; les encadrés « pour communiquer » et « les
trois pannes » restent ; le serveur est maintenant câblé à la box (il l'était en wifi). L'activité 4 et le QCM sont inchangés.

- `node _outils/controle_schemas.mjs` (n°315) sur le fichier : **0 ✘, 0 ⚠** (l'ancien dessin donnait 1 ⚠ : 28 textes sous 10 px
  à 800 px de large ; ici tous les textes sont à 14 px ou plus).
- `node tests_4e_C4.1-C4.9.mjs` : **41 / 41**. `node tests_regle_311_4e_C4.1.mjs` : 34 / 34.
- `controle_medias.py`, `controle_liens.py`, `controle_unites.py`, `controle_sigles.py` : verts. `SOURCES_MEDIAS.md` à jour
  (dessin original d'après le simulateur, aucune capture, marques citées).
- Regardé dans Chromium : la figure dans la séance 3 à 1280 et 390 px, aucune erreur JS.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle ; le fichier `.pkt` du jardin (à construire dans
Packet Tracer, sur le poste de Pascal).

## 15/11/2026 — Les chaînes sous les yeux (étiquettes posées dans le schéma)

Les activités 1 et 2 se jouent dans le schéma des deux chaînes du jardin (outil commun `_outils/chaine_a_completer/`) :
les fonctions dans les blocs, les formes d'énergie sur les flèches ; la chaîne d'énergie bâtie à l'activité 1 reste
écrite sous la chaîne d'information de l'activité 2. Le schéma complet se replie après la vérification.

- `node tests_4e_C4.1-C4.9.mjs` : **52 / 52** (activité 1 sur 16 réponses ; le banc trouve un groupe posé dans le schéma à son schéma).
- `node tests_regle_311_4e_C4.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus.
- `python3 _outils/controle_chaine_a_completer.py` : ✅.

Non exécuté : un vrai téléphone, une vraie tablette, Firefox, Safari.

## 20/11/2026 — Audit externe : les pannes 2 et 3 du réseau, l'électrovanne, le bilan, le retour de l'activité 5

Second audit externe transmis par Pascal. L'effacement incomplet est traité pour tout le site (#828, règle n°322,
point 4). Ici, le lot : les scénarios des pannes 2 et 3 (le plan, les symptômes, la réparation et la correction disent
la même chose), la correction de l'activité 1 sur l'électrovanne, le bilan qui ne dit plus « complet » avant l'heure,
le retour de l'activité 5 en deux résultats (C4.3, C2.2), l'exemple du QCM sur la plage DHCP, les deux synthèses.

- `node tests_4e_C4.1-C4.9.mjs` : **67 / 67** (60 avant). Sept essais nouveaux : 13 a (panne 2 : la plage dans les
  symptômes et dans la réparation), 13 b (panne 3 : le serveur reçoit toujours, c'est internet qui ne passe plus),
  13 c (la correction dit à quoi sert la passerelle), 13 d (le plan : internet, la plage, « rien ne SORT »),
  15 bis a et 16 bis (les deux résultats de l'activité 5), 16 ter (le bilan conditionnel, la correction de
  l'électrovanne). Refusés sur la version d'avant, par construction : ils lisent les textes corrigés.
- `node tests_regle_311_4e_C4.1.mjs` : 34 / 34.
- Mode mission : `banc_mission.mjs` 52 / 52 (51 avant ; 14 c : au bilan, ce qui reste et où reprendre) ;
  `banc_generique.mjs` sur la page : aucun refus ; `banc_defaut.mjs` : vert.
- `node _outils/banc_effacement.mjs` : la page efface tout (réponses, cahier des charges incrusté, étoiles).
- `node _outils/controle_schemas.mjs` sur `Images/reseau_jardin_ip.svg` : voir le journal du 20/11/2026.
- Contrôles du lot : unités, hiérarchie, aération (0 écart — trois corrections d'un seul tenant aérées), mêmes
  nombres, correction complète, schéma sous les yeux, validations, médias, liens, sigles, QCM (banque, effectifs,
  en-tête, longueurs, échantillonnage), sauvegarde locale, règles visibles : rien à signaler. Export Moodle régénéré.

Non exécuté : le fichier `4e_jardin_TECHNO-C4.pkt` (il faut Packet Tracer) — `SOURCES_MEDIAS.md` le décrit avec un
DHCP « de .23 à .72 », qui contient le .50 de la carte, alors que la page et le plan disent .20 à .49 : à régler sur le
poste de Pascal. Un vrai téléphone, un lecteur d'écran, Firefox, Safari, une impression réelle.

## 20/11/2026 — Le billet de sortie de la séance 3 (la ruche connectée)

Un billet de sortie, seul·e et sans aide (règle d'or n°330), ferme la séance 3 : un objet nouveau, deux réponses
écrites (l'énergie ; la phrase de preuve et le cas limite du seuil), une correction avec critères et les deux chaînes de
la ruche dessinées. Il ne valide rien et ne compte pas dans les cinq activités.

- `node tests_4e_C4.1-C4.9.mjs` : **72 / 72** (67 avant). BS 1 (place, objet nouveau, deux réponses, deux versions
  étayées, ni aide ni vérification), BS 2 (le seuil avec son unité en toutes lettres, trois lignes de table dont le cas
  limite), BS 3 (tableau de bord : « à faire » puis « fait » ; la progression reste sur cinq activités), BS 4 (la
  correction : deux critères, deux contre-exemples, le cas limite, le dessin des deux chaînes), BS 5 (rechargement).
- `node tests_regle_311_4e_C4.1.mjs` : 34 / 34. `banc_generique.mjs` : 49 écrans, aucun refus. `banc_effacement.mjs` :
  rien ne reste. `banc_papier.py` : 4 fiches, 15 pages (comme avant ; le billet en bas de la page 3 de la séance 3).
- Contrôles : unités, hiérarchie, aération, mêmes nombres, correction illustrée, schéma sous les yeux, chaîne à
  compléter, squelette, tactile, règles visibles, médias, `corriger_billet.py` (0 billet sans correction).
- Regardé dans Chromium à 390 et 1 280 px, page complète et mode mission, correction ouverte.

Non exécuté : un vrai téléphone, un lecteur d'écran, une impression réelle, une passation en classe (la durée de
5 min est une estimation).

## Reprise du 28/11/2026 — trois questions sur document de plus (n°345)

- `node tests_4e_C4.1-C4.9.mjs` : **75 / 75** (trois tests neufs : au moins six questions sur document ;
  `documents_qcm.py --verifier` à jour du lot ; le document porte trois questions, chacune décrite en entier).
  `node tests_regle_311_4e_C4.1.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 était à 1 : quatre questions sur document).
  `balayer_questions_qcm.mjs --apres` : 60 questions des deux QCM, 0 écart. Contrôles des QCM (aides comprises), des
  schémas (0 ✘), de l'aération, des règles d'or, du squelette, du mode mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C4.1-C4.9.mjs →  75 / 75
- tests_regle_311_4e_C4.1.mjs →  ══ 4e_C4.1 : 34 / 34 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 04/12/2026 — Le jardin en 3D, quand la terre sèche (activité 1)

Décision de Pascal du 04/12/2026 (« 1 et 2 OUI ») : le jardin connecté est le prochain objet en 3D. Branche
`fable/theme-2/jardin-3d`, partie de `main` du 04/12/2026. Rendu le 04/12/2026 sur le poste de Pascal (Blender 5.1.1,
Cycles, OptiX, RTX 3070, dans un Blender lancé en arrière-plan, 160 échantillons : 3 à 8 s par image pour la vue large) ;
assemblage, bancs et contrôles dans cette session, avec Chromium, le 04/12/2026.

### Banc du film — `python3 tests_jardin_3d.py` : **29 / 29**

- les fichiers : `.mp4` (H.264) et `.webm` (VP9), 960 × 676, 24 images/s, 8 s (192 images), muets ; moins de 600 Ko
  par film et de 100 Ko pour l'affiche (450,4 Ko, 422,6 Ko, 78,7 Ko) ; la dernière image du film est son affiche ;
- les scripts de fabrication (`generer.py`, `habiller.py`, `assembler.sh`, et l'atelier commun) ;
- la légende porte les douze numéros de l'image, dans l'ordre, avec **les mots du schéma des deux chaînes** (n°348) ;
  le boîtier, absent du schéma, avec le nom que lui donne la séquence (« le boîtier de la carte ») ;
- la page : le bloc est dans l'activité 1, avant sa consigne et le schéma à compléter ; rien n'est demandé avant
  « Lancer » (`preload="none"`) ; le film se joue une fois, sans boucle, et s'arrête sur l'image complète ; sa
  description ne nomme aucune fonction ni aucune forme d'énergie (c'est l'activité) ;
- à 390 et 1 280 px : aucun débordement ; aucune ressource distante, aucune erreur JavaScript ;
- à l'impression : le bloc est caché, la séquence garde ses **3 pages** ; « mouvement réduit » : l'affiche, aucun film
  ne part seul ; mode mission : le bloc se montre avec l'activité 1.

**Le banc sait échouer** (essai fait puis défait) : le `.webm` retiré du disque et la ligne 12 retirée de la légende
donnent 21 / 25 et la sortie 1.

### Bancs existants, rejoués

`node tests_4e_C4.1-C4.9.mjs` : 75 / 75 · `node tests_regle_311_4e_C4.1.mjs` : 34 / 34.

### Contrôles de `_outils/`

Verts : `controle_medias.py`, `controle_liens.py`, `controle_licence.py`, `controle_loupe.py`, `controle_tactile.py`,
`controle_rapports_tests.py` ; sur la page : `controle_impression.mjs`, `controle_page_ouverte.mjs`,
`controle_hors_ligne.mjs`, `controle_squelette.mjs`, `controle_mouvement.py` (M1 0, M2 0), `controle_debordement.py`.

### Revue d'écran

Essais regardés avant le rendu final : une dalle grise énorme et un jardin minuscule (sol en attrape-ombre, caméra
rapprochée, loupe de 380 px) ; tuyaux et câbles en boucles (tracés simplifiés) ; soleil trop gros. Sur l'affiche du
premier rendu complet : des ondes violettes et une batterie verte, couleurs que le schéma donne à d'autres fonctions
(n°120) — ondes et voyant du module Wi-Fi passés au vert de « communiquer », étiquette de la batterie au jaune de
« stocker », rendu de nouveau. Captures avant/après à 390 px dans `_generation/film_jardin/captures/`.

### Ce qui n'est pas vérifié

- la lecture du film sur les postes du collège, sous Safari et sur tablette ;
- que le film soit clair pour un élève de 4e : cela se regarde en classe ;
- le rendu lui-même n'est pas rejoué ici (l'espace de travail n'a pas de carte graphique).

## 24/12/2026 — Le jardin entier en film réaliste (n°397)

- `python3 tests_jardin_3d.py` (réécrit) : **25 / 25**, dont le banc commun des films, à 1 366 et 390 px.
- `node tests_4e_C4.1-C4.9.mjs` : **75 / 75** ; `node tests_regle_311_4e_C4.1.mjs` : **34 / 34**.
- Page imprimée : toujours trois pages A4.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 8 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 54 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_4e_C4.1.json`) : 66 mots — ouverture : 15, séance 1 : 21, séance 2 : 5, séance 3 : 9, séance 4 : 16. 1 renvoient au vocabulaire commun, 22 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 43 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 19 posée(s) (acquérir, adresse ip, alimenter, cahier des charges, chaîne d'information, chaîne d'énergie, donnée, désignation, flexibilité, ligne de joint, masque, passerelle, procédé, réseau local, traiter, téléverser). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **146 gras dans le fil du texte.** 125 gardés, dont 70 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **17 retirés** (le mot reste, la balise part) : « mesure », « adresse », « Le jardin pédagogique du collège vient d'être… », « « On appuie sur des boutons, mais… », « système complet », « aucune note », « ce que l'objet doit faire », « sortir », « exigence », « à la fois la FP et une… », « avant », « unité », « Complète le cahier des charges du système… », « verbe à l'infinitif », « colonne par colonne », « verbe à l'infinitif », « deux ».
- **6 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« cahier des charges ») ; 4 vigilances (« très basse tension uniquement », « sans unité », « et », « ne sert qu'à ») ; 1 verbe de consigne (« Complète »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 10 lignes) ; identifier (s2, 2 lignes) ; décrire (ouverture, 4 lignes) ; relever (s4, 1 ligne). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.

## 28/12/2026 : illustration du jardin connecté, révision ciblée

Récit initial : trois bacs, un arrosage connecté, club jardin perplexe. L'ancien visuel cadrait surtout un bac ; le nouveau montre les trois bacs et leurs équipements, les observateurs et un décor documenté de Brooklyn. Après deux retouches, séparation visuelle des fins câbles et tuyaux, collecteur protégé plutôt que schéma de raccordement approximatif. PNG original conservé. Image 1536 × 1024 inspectée, pas de valeur ni solution. La légende précise l'illustration fictive, non destinée au câblage, et crédite la référence.

Contrôle avant publication : remplacement réversible de l'unique figure (égalité du reste de l'HTML), 28 scripts inline et externes identiques, 584 → 585 attributs src/href/poster/id (un src modifié, un lien de crédit ajouté). Aucun média existant supprimé, aucun exercice, capture authentique de Packet Tracer, film, voix, modèle 3D ni simulation touché. Vérification du déploiement et chargement Chrome après fusion ; pas de test sur tablette physique ni de nouvelle recette exhaustive des activités.
