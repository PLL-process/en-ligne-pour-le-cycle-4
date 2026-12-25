# Rapport de tests — lot 5e_C1.1 à C1.6 « Chengdu »

**Exécuté le 8 août 2026** · Chromium via Playwright · `python3 tests_5e_C1.1_chengdu.py`
**Résultat : 43 contrôles, 43 verts, aucune erreur JavaScript.**

Ne figurent ici que des tests **réellement exécutés**. La suite est livrée avec le lot : elle se
rejoue en une commande.

## Périmètre déclaré (règle n°47)

**Ce que cette suite vérifie** — les six verrous de la séquence, fermés sur une page vide et ouverts
sur une production complète ; la progression ; la sauvegarde et sa restauration après rechargement ;
la cible du bouton d'entraînement aux trois moments prévus ; la présence des deux blocs de la
règle n°4, corrigé du Bonus compris ; pour le QCM : le titre **affiché** et son sous-titre, le
nombre de questions, la répartition des bonnes réponses, la réfutation de chaque distracteur, le
filtre par compétence, l'ouverture ciblée, le chargement effectif des images, l'absence d'erreur JS.

**Ce qu'elle ne vérifie pas, et qui reste à l'œil** — l'exactitude pédagogique des corrigés et des
explications ; le rendu à l'impression ; l'ergonomie réelle en classe. La conformité des
formulations du référentiel est couverte ailleurs, par `_outils/verif_regles_audit.py` (règle n°42).

## Séquence — 22 contrôles

| Contrôle | Résultat |
|---|---|
| Les six verrous refusent une page vide (checks 0 à 5) | ✅ 6/6 |
| Les six verrous s'ouvrent sur une production complète | ✅ 6/6 |
| La progression atteint 5 / 5 activités validées | ✅ |
| Le bouton QCM à zéro validation ouvre le parcours court | ✅ |
| Le bouton QCM à mi-parcours ouvre `#codes=C1.2,C1.1` | ✅ |
| Le bouton QCM en fin ouvre le parcours complet | ✅ |
| Les zones de rédaction survivent à un rechargement | ✅ |
| La progression survit à un rechargement | ✅ |
| Bloc « Prêt·e à t'entraîner ? » présent (règle n°4) | ✅ |
| Bloc « Bonus » présent (règle n°4) | ✅ |
| Corrigé du Bonus présent — lu par `textContent` | ✅ |
| Zéro erreur JavaScript | ✅ |

> Le corrigé du Bonus se lit par `textContent` et non par `inner_text` : un `<details>` replié ne
> rend que son `<summary>`. C'est la cinquième fois que ce piège se présente dans le dépôt ; le
> commentaire est dans le fichier de tests.

## QCM — 21 contrôles

| Contrôle | Résultat |
|---|---|
| Titre **affiché** et sous-titre propres au lot (règle n°51) | ✅ |
| Aucune trace du lot d'origine du gabarit dans la page | ✅ |
| 30 questions, 13 illustrées | ✅ |
| Bonnes réponses réparties A/B/C/D — 8/7/7/8, graine 512 | ✅ |
| Chaque distracteur porte une réfutation de plus de 20 caractères | ✅ 90/90 |
| La réfutation de la bonne réponse est vide | ✅ 30/30 |
| Les six codes présents, filtre par compétence complet | ✅ |
| `#codes=C1.2,C1.1` ouvre 11 questions, mode « cible », bandeau visible | ✅ |
| `#depart=court` ouvre 10 questions | ✅ |
| Un code inconnu est ignoré, le QCM reste complet, bandeau caché | ✅ |
| La progression enregistrée survit au retour depuis la séquence | ✅ |
| Les 13 images se chargent réellement | ✅ |
| Clé de sauvegarde propre au lot | ✅ |
| Zéro erreur JavaScript | ✅ |

## Vérificateur de règles

`python3 _outils/verif_regles_audit.py` sur le dossier du lot : **8 contrôles sur 8 verts** pour la
séquence — n°23 (durée), n°26 (diagnostic), n°29 (mode essentiel), n°30 (tableau de bord), n°31
(versions étayées : 10 pour 13 zones), n°33 (aération), n°34 (accessibilité), n°42 (les six
formulations du référentiel sont celles du texte officiel).

## Trois contrôles ont été rouges — les trois fois, c'était le contrôle

Consigné parce que la règle n°50 s'est appliquée trois fois dans la même journée.

1. **`#codes=` semblait sans effet.** Changer seulement le fragment d'une adresse **ne recharge pas
   la page** : le code d'ouverture ne rejouait pas. Le test appelle désormais `reload()`.
2. **Le cas du code inconnu échouait.** Il mesurait en réalité la restauration de l'essai précédent,
   faute d'avoir vidé la sauvegarde. Corrigé — et le piège a produit un contrôle de plus, celui qui
   vérifie qu'un élève qui revient ne perd pas ce qu'il avait commencé.
3. **Les schémas des synthèses semblaient introuvables.** `fetch()` est bloqué sur `file://`, et
   `contentDocument` est nul d'une origine à l'autre. Les SVG se chargeaient parfaitement : on mesure
   maintenant la hauteur rendue et l'étiquette accessible, qui sont observables depuis la page hôte.

Un seul défaut réel a été trouvé et corrigé pendant cette phase : le générateur du QCM appelait
`rendre()`, qui n'existe pas — la fonction s'appelle `rendreTout()`.

---

## 25/10/2026 — L'animation des trois principes (activité 1)

**Exécuté le 25 octobre 2026** · Chromium via Playwright (Python et Node) · espace de travail cloud.
Ne figurent ici que des tests réellement exécutés.

### Banc de l'animation — `python3 tests_animation_trois_principes.py` : **50 / 50**

| Contrôle | Résultat |
|---|---|
| Les 22 fichiers audio (11 Opus, 11 MP3) existent, de bonne forme, moins de 100 Ko | ✅ 11/11 |
| Les phrases dites (`phrases.json`) sont celles de la page, mot pour mot | ✅ |
| À l'écran : animation affichée, 3 schémas et 3 « À repérer » masqués, étapes des cartes visibles | ✅ 3/3 |
| À l'impression : animation masquée, schémas affichés | ✅ |
| À l'ouverture : aucun fichier audio demandé ni joué ; « Écouter » proposé | ✅ 2/2 |
| Onze étapes, chacune avec sa phrase ; description du dessin pour les étapes 1 à 10 ; boutons désactivés aux bornes ; finale | ✅ 4/4 |
| Les cinq chapitres mènent à leur étape et se marquent (`aria-current`) | ✅ |
| « Écouter » (étape 2), « Regarder » (étape 1 puis 2 à la fin de l'audio), « Pause » | ✅ 4/4 |
| Bouton « lentille » absent à l'étape 3 ; compteur qui monte à l'étape 4 ; lentille sale : il monte plus vite, la note s'affiche | ✅ 3/3 |
| Étape 5 : horloge de 0 h à 24 h, puis arrêt ; étape 6 : balance « après » à 100 020 µg ; étape 10 : jauge de « beaucoup » à « peu » | ✅ 3/3 |
| Finale : l'horloge tourne seule ; remise à 0 h ; P1 immédiat, P3 à l'heure, P2 à la journée (scénarios ci-dessous) | ✅ 7/7 |
| Mouvement réduit : grains immobiles avec un éclat montré ; horloge en attente d'un geste ; zéro erreur JS | ✅ 3/3 |
| 390 px : aucune des onze étapes ne fait défiler la page en largeur | ✅ |
| Lien direct `#trois-principes-pas-a-pas` depuis la séance 3 : séance 1 ouverte, animation à l'écran | ✅ |
| Sans Opus : le MP3 ; fichier refusé : la voix locale dit la phrase ; ni l'un ni l'autre : « lis les phrases » | ✅ 4/4 |
| Aucune ressource distante, zéro erreur JavaScript | ✅ |

**Scénarios de la finale, calculés à la main** (horloge en pause, bouton « + 1 h ») :
- curseur 40 → P1 = 40 µg/m³ tout de suite ; après 1 h, P3 = 40, P2 sans résultat ;
- 40 pendant 1 h, 20 pendant 11 h, 60 pendant 12 h → à 24 h : P2 = (40 + 220 + 720) / 24 = 40,8 → **41**, P3 = **60** ;
- puis 80 pendant 1 h → P3 = **80**, P2 garde **41** (moyenne de la veille).

**Ce que ce banc ne vérifie pas** : la qualité de la voix et sa prononciation (cela s'écoute) ; la clarté de l'animation pour
un élève (cela se voit en classe) ; Safari, iPad, téléphone réel.

### Bancs existants, rejoués

- `python3 tests_5e_C1.1_chengdu.py` : **43 / 43** (sortie 0).
- `node tests_regle_311_5e_C1.1.mjs` : **33 / 33** (sortie 0).

### Contrôles de `_outils/` (lancés depuis la racine, sur la branche)

| Outil | Sortie | Périmètre, remarque |
|---|---|---|
| `controle_atteignabilite.py`, `controle_banque_qcm.py`, `controle_blocs_dessines.py`, `controle_boutons_vivants.py`, `controle_cadres.py`, `controle_couverture.py`, `controle_echantillonnage.py`, `controle_effectifs_qcm.py`, `controle_entete_qcm.py`, `controle_fichiers_telechargeables.py`, `controle_formulations.py`, `controle_gestes_outil.py`, `controle_hierarchie.py`, `controle_longueurs.py`, `controle_marqueurs.py`, `controle_navigation_seances.py`, `controle_rapports_tests.py` | 0 | dépôt entier |
| `controle_liens.py` | 0 | aucun lien mort, aucune ancre introuvable (le lien du README vers `#trois-principes-pas-a-pas` compris) |
| `controle_medias.py` | 0 | provenance de chaque image, captures de la PR comprises |
| `controle_regles_visibles.py` | 0 | n°309 : aucune trace de fabrique dans ce que lit l'élève |
| `controle_debordement.py` | 0 | 194 pages lues |
| `controle_regle4.py` | 1 | **préexistant** : 18 ateliers des représentations refusés ; sortie identique sur `main` (comparée ligne à ligne) |
| `verif_regles_audit.py` (dossier du lot) | 0 | 1 ✘ n°298 (référentiel en toutes lettres) : **préexistant**, même résultat sur `main` |
| `controle_contraste_liens.mjs`, `controle_hors_ligne.mjs`, `controle_impression.mjs`, `controle_squelette.mjs` | 0 | dépôt entier |
| `controle_verrous.mjs` | 0 | 118 pages à verrous ouvertes dans un contexte neuf ; l'animation ne pose aucun verrou |

**Non exécutés** : validation HTML (aucun outil du dépôt) ; parcours au clavier seul rejoué touche par touche (les commandes
sont des boutons natifs).

**Validé par Pascal le 25/10/2026** : les onze prises de voix, à l'écoute, et l'animation, telle que publiée
(sans podiums dans la finale ; balance 100 000 → 100 020 µg gardée).

## 21/11/2026 — Une question se lit seule : le QCM relu question par question, et le billet de sortie

- Question 6 : « Une fois les quatre anomalies repérées » nomme maintenant les quatre anomalies. Question 23 : « cet incident » renvoyait à la question précédente ; l'énoncé dit l'incident. `q.py` et la page modifiés à l'identique : la banque régénérée (graine 512) est celle de la page.

- **Billet de sortie** (n°330), à la fin de la dernière séance, juste avant le Bonus : le thermomètre connecté de la serre du collège. Deux réponses écrites, chacune sa version étayée ; une correction avec ses deux critères et ses contre-exemples ; aucun bouton. Le banc le vérifie.

Exécuté : Banc 44 / 44 ; n°311 34 / 34. `node _outils/balayer_questions_qcm.mjs --apres` sur les huit QCM de C1 : 247 questions jouées à 390 px, 741 écrans d'aide après une réponse fausse, 0 écart. `controle_question_seule.py --strict` : 0 refus ; le thème 1 n'a plus de chantier D1 ni P1. Mode mission joué (`banc_generique.mjs`) : aucun refus. La dernière séance compte maintenant 1439 mots visibles (repère : 1 200 ; `mesurer_charge.mjs`).

Non fait : les questions n'ont pas été essayées en classe.

## 26/11/2026 — Les trois appareils en 3D (activité 1, étapes 2, 5 et 8)

Demande de Pascal du 26/11/2026 : à la première étape de chaque principe, un film court en 3D prend la place du dessin.
Branche `fable/blender-trois-appareils-chengdu`. Tout ce qui suit a été lancé sur cette branche, le 26/11/2026, avec Chromium.

### Banc de l'animation — `python3 tests_animation_trois_principes.py` : **67 / 67**

Les 50 contrôles du 25/10/2026, inchangés et verts, et 17 nouveaux :

- 3 sur les fichiers : par appareil, le `.mp4`, le `.webm` et l'affiche `.jpg` existent, ont la bonne forme, pèsent moins de
  400 Ko par film et de 100 Ko par affiche ;
- à l'ouverture : aucun film ni affiche demandé, rien de joué ; à l'étape 1 : ni film, ni légende, ni bouton ;
- étapes 2, 5 et 8 (deux contrôles chacune) : le bon film à la place du dessin, son affiche, sa description pour les lecteurs
  d'écran, 4, 3 et 4 repères en légende, la note « modèle simplifié », le dessin caché aux lecteurs d'écran ; le film se joue ;
- le film ne tourne pas en boucle et s'arrête sur sa dernière image (4,5 s) ;
- « ✏️ Voir le schéma » rend le dessin, le bouton propose de revoir l'appareil en 3D, puis ramène le film ;
- aux étapes 3, 4, 6, 7, 9, 10 et 11 : ni film, ni légende, ni bouton ;
- aucune ressource distante, aucune erreur JavaScript ;
- sous « mouvement réduit » : l'affiche est montrée, aucun film ne se joue.

**Le banc sait échouer** : un film retiré du disque et l'étape 5 privée de son film donnent 63 / 67 et la sortie 1 (essai fait,
puis défait).

### Bancs existants, rejoués

`python3 tests_5e_C1.1_chengdu.py` : 44 / 44 · `node tests_regle_311_5e_C1.1.mjs` : 34 / 34 ·
`python3 _outils/lecteur_pas_a_pas/banc_lecteur.py` : vert (les six animations, 1280 et 390 px, mouvement réduit, impression, lien).

### Contrôles de `_outils/` (lancés depuis la racine)

Verts : `controle_lecteur_pas_a_pas.py`, `controle_medias.py`, `controle_licence.py`, `controle_liens.py`, `controle_loupe.py`,
`controle_tactile.py`, `controle_debordement.py`, `controle_squelette.mjs`, `controle_atteignabilite.py`,
`controle_rapports_tests.py`, `controle_verification_execute.py` ; sur la page seule : `controle_hors_ligne.mjs`,
`controle_page_ouverte.mjs` (390 px), `controle_impression.mjs`, `controle_mouvement.py` (M1 0, M2 0).
`controle_hors_ligne.mjs` sur le site entier n'a pas fini dans le délai de cette session (280 s) : non compté.

### Ce qui n'est pas vérifié

- la lecture des films sur les postes du collège, sous Safari et sur tablette ;
- que les films soient clairs pour un élève de 5e : cela se regarde en classe ;
- `controle_medias.py` ne lit pas les fichiers vidéo (seules les images) : leur provenance est écrite dans `SOURCES_MEDIAS.md`,
  mais aucun contrôle ne le vérifie.

## 26/11/2026 — Les trois appareils en 3D, à l'impression

Décision de Pascal du 26/11/2026 (« 2b ») : imprimer aussi les trois images en 3D, sur fond clair. Elles forment **une bande**
sous la planche des trois schémas (trois de front, environ 6 cm de large, leur légende dessous), cachée à l'écran.
Branche `fable/theme-1/chengdu-3d-a-l-impression`. Lancé sur cette branche, le 26/11/2026, avec Chromium.

- **Nombre de pages** : la séance 1 s'imprime en **4 pages A4, comme avant** (PDF de Chromium, compté avant et après).
- `python3 tests_animation_trois_principes.py` : **72 / 72** — les 67 du matin, et 5 nouveaux : les trois images sur fond clair
  (présentes, de bonne forme, moins de 100 Ko) ; à l'impression, la bande est affichée, ses trois images sont chargées, font au
  moins 50 mm de large, sont décrites et légendées (4, 3 et 4 repères) ; à l'écran, la bande est cachée.
- `python3 tests_5e_C1.1_chengdu.py` : 44 / 44 · `node tests_regle_311_5e_C1.1.mjs` : 34 / 34.
- Contrôles verts : `controle_medias.py`, `controle_liens.py` ; sur la page : `controle_impression.mjs`,
  `controle_page_ouverte.mjs`, `controle_hors_ligne.mjs`.

**Un choix mesuré** : les trois images se chargent avec la page (141 Ko à trois), bien qu'elles ne servent qu'au papier. Marquées
« à charger plus tard », Chromium les demandait quand même à l'ouverture, et un autre navigateur pourrait les oublier à
l'impression.

**Non vérifié** : l'impression depuis Firefox, Edge ou un poste du collège ; le rendu sur une imprimante noir et blanc.
**Vu en passant, non corrigé** : à l'impression, le titre de la carte « P3 · Freiner un rayonnement » reste en bas de la page 2,
son contenu passe page 3. C'était déjà le cas sur `main`.

## 28/11/2026 — Les trois appareils refaits en Cycles (rendus sur le poste de Pascal, livrés le 03/12/2026)

Décision de Pascal du 28/11/2026 : « Refaire les films de Chengdu avec l'outillage commun ? Oui si le résultat est plus
réaliste et esthétiquement premium. » Branche `fable/blender-premium-chengdu`, partie de `main` du 03/12/2026. Rendus :
Blender 5.1.1, Cycles sur la carte graphique (OptiX, RTX 3070), dans un Blender lancé en arrière-plan ; 128 échantillons,
débruités ; 3 à 8 s par image. Assemblage et bancs dans cette session, avec Chromium, le 03/12/2026.

- **Comparé avant de livrer** : `_generation/films_trois_appareils/captures/refonte-cycles-avant-apres.png`, les trois
  affiches EEVEE du dépôt (à gauche) et les trois nouvelles (à droite). Deux défauts vus sur les images d'essai, corrigés
  avant le rendu final : une carte électronique au fond du boîtier P1 se lisait comme le repère 3 (retirée) ; le filtre de
  P2 paraissait gris dès la première image, la lumière ne traversait pas le verre (`verre()` la laisse passer). Vérifié sur
  quatre images du film P2 (0,2 s, 2 s, 3,5 s, 4,4 s) : le filtre est blanc au début, les grains s'y posent ensuite.
- **Poids** : films de 220,0 à 372,5 Ko (seuil du banc : 400 Ko), affiches de 57,0 à 64,1 Ko, images d'impression de 54,8 à
  60,6 Ko (seuil : 100 Ko). Les trois images d'impression pèsent 170 Ko ensemble (141 Ko avant).
- `python3 tests_animation_trois_principes.py` : **72 / 72** · `python3 tests_5e_C1.1_chengdu.py` : **44 / 44** ·
  `node tests_regle_311_5e_C1.1.mjs` : **34 / 34**.
- **Impression** : la page s'imprime en **4 pages A4**, comme sur `main` (PDF de Chromium, compté avant et après).
- Contrôles verts : `controle_medias.py`, `controle_liens.py`, `controle_licence.py` ; sur la page :
  `controle_impression.mjs`. `atelier.py`, `composer.py` et `generer.py` se compilent (`py_compile`).

**Non vérifié** : que les nouveaux films soient plus clairs pour un élève (cela se regarde en classe) ; leur lecture sur les
postes du collège, sous Safari et sur tablette. Le rendu lui-même n'est pas rejoué ici : l'espace de travail n'a pas de
carte graphique.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_regle_311_5e_C1.1.mjs →  ══ 5e_C1.1 : 34 / 34 tests réussis ══
- tests_5e_C1.1_chengdu.py →  ═══ 44 / 44 contrôles passés ═══
- tests_animation_trois_principes.py →  72 / 72 tests passés
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ | S5:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 03/12/2026 — « Et en Martinique ? » : Madininair (activité 1, synthèse élève, corrigé du Bonus)

Demande de Pascal du 03/12/2026. Branche `fable/theme-1/chengdu-madininair`, partie de `main` du 03/12/2026. Lancé dans
cette session, avec Chromium, le 03/12/2026.

- **Vérifié à la source** : la page « Particules en suspension » de Madininair nomme une microbalance à élément oscillant
  (TEOM) et un spectromètre optique (FIDAS) pour les PM10 et PM2.5 ; elle ne parle pas d'un appareil à rayonnement.
- **Impression** : l'encadré imprimé ajoutait une page (5 au lieu de 4, l'encadré seul en page 5, PDF de Chromium) ; il
  est caché à l'impression : **4 pages**, comme sur `main`. La synthèse élève, avec sa ligne en plus, tient toujours en
  **2 pages**.
- `python3 tests_5e_C1.1_chengdu.py` : 44 / 44 · `python3 tests_animation_trois_principes.py` : 72 / 72 ·
  `node tests_regle_311_5e_C1.1.mjs` : 34 / 34.
- Contrôles verts : `controle_impression.mjs` (séquence et synthèse), `controle_page_ouverte.mjs`, `audit_aeration.py`
  (0 partout), `controle_sigles_expliques.py` (séquence et synthèse : tous expliqués, TEOM compris).
- Captures avant/après à 390 px : `_generation/captures_madininair/`.

Non vérifié : que l'encadré soit lu par les élèves (il est hors des questions) ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 2 vigilance(s) ; 0 lien(s) logique(s) ; 8 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 64 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **212 gras dans le fil du texte.** 205 gardés, dont 64 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **7 retirés** (le mot reste, la balise part) : « Entre les deux, il y a tout… », « Aucune note », « reconnaître ce qui n'est pas une mesure », « Le capteur a-t-il changé sa mesure ?… », « y compris celui qui a rangé », « qu'est-ce qui lui arrive ici ? », « si cette valeur changeait, qui aurait pu… ».
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 24/12/2026 — Les trois appareils en films réalistes (n°397)

- `python3 tests_trois_appareils_3d.py` (nouveau) : **26 / 26**, dont 105 / 105 au banc commun des films, à 1 366 et 390 px.
- `python3 tests_animation_trois_principes.py` (contrôles « 3D » réécrits : extraits des films, le film couvre le dessin au pixel près) : **75 / 75**.
- `python3 tests_5e_C1.1_chengdu.py` : **46 / 46** ; `node tests_regle_311_5e_C1.1.mjs` : **34 / 34**.
- Page imprimée : toujours quatre pages A4 ; la bande des trois appareils sur fond clair n'a pas changé.

Non exécuté : un vrai téléphone, Firefox, Safari, les postes du collège ; l'essai en classe.

## 25/12/2026 — Le vocabulaire de la séquence

Réponse de Pascal du 25/12/2026 (« 2. réécris ») : cette séquence n'avait pas de vocabulaire ; son lexique ne portait que les notions du QCM.
Skill `lexique-sequence` : les mots techniques et les mots simplement difficiles, chacun à la séance où l'élève le rencontre d'abord.
Un mot déjà défini dans un autre lexique du dépôt garde **la même définition** (l'exemple propre à l'autre séquence est retiré) ;
un mot neuf est défini d'après la page elle-même, citée en source.

- **Ce lot** : 34 mots : 19 repris d'un lexique du dépôt, même définition ; 10 écrits pour ce lot (donnée, particules fines, principe technique, microgramme (µg), moyenne, diffusion optique, gravimétrie, atténuation, TEOM, anonyme) ; 5 par renvoi au vocabulaire commun (système technique, comparer, identifier, décrire, relever).
- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est bien dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `tests_generer_lexique.py` 34/34 ; `controle_relief.py --strict` sans écart ; contrôles de la page et bancs du lot.
- **Non vérifié** : la lecture par des élèves ; le choix des mots reste à relire par Pascal (en cas de doute, le mot est entré).

## 25/12/2026 — Le vocabulaire relu, emploi par emploi

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche »). Ce matin, le sens de chaque mot repris d'un autre lexique n'avait été jugé que sur son **premier** emploi. Chaque mot repris est relu ici sur ses premiers emplois (trois à six, dans l'ordre de la page), puis, pour les mots simples, sur un emploi dans chaque séance où il revient ; un mot dont la définition ne dit pas le sens de la page est retiré, rangé à la bonne séance ou redéfini.

- **« exigence » retiré** : dans cette page le mot veut dire « ce qu'une solution demande » (« chacune a un prix, un délai, une exigence ») ; la définition reprise parlait d'une règle imposée au concepteur, dans le diagramme pieuvre.
- **« besoin » retiré** : le mot n'est écrit que dans « avoir besoin de » (« tu n'as besoin de rien d'autre ») ; la définition reprise était celle du besoin en technologie, point de départ d'un objet.
- **« relever » retiré** : le verbe « relever » n'est écrit nulle part dans la séquence : seul le nom « relevé » y est, et il a sa définition.
- **« problématique » redéfini** : la définition parlait de « l'atelier » : c'est celle des ateliers de programmation, alors que la page est une séquence. Avant : « La grande question à laquelle l'atelier cherche à répondre. » ; maintenant : « La question à laquelle la séquence cherche à répondre. »

La page de la séquence n'est pas modifiée.

- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart.
- **Non vérifié** : la lecture par des élèves.
