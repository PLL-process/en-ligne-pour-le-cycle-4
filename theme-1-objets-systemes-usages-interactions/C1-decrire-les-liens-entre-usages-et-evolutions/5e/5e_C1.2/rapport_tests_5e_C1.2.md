# Rapport de tests — lot 5e_C1.2 « Sainte-Luce »

**Exécuté le 24 octobre 2026**, après l'ajout de la **séance 4** (exercices) · Chromium via Playwright
· `python3 tests_5e_C1.2_sainte_luce.py` et `node tests_regle_311_5e_C1.2.mjs`
**Résultat : 50 contrôles sur 50 au banc du lot (33 séquence + 17 QCM), 33 sur 33 au banc de la règle
n°311, aucune erreur JavaScript.**

Ne figurent ici que des tests **réellement exécutés**. Première exécution du lot : 9 août 2026,
36 / 36 (19 séquence + 17 QCM), sur la page à trois séances.

## Périmètre déclaré (règle n°47)

**Vérifié** — les six verrous (billet + cinq activités), fermés sur une page vide et ouverts sur une
production complète ; celui de l'activité 4 ne s'ouvre qu'après l'exercice du diagramme FAST
**réellement rempli et vérifié dans la page** ; le **refus argumenté** du frein à patins en séance 3
et du frein à tambour pour Léa en séance 4 ; la progression sur cinq activités, la sauvegarde et sa
restauration ; l'exclusion des champs de l'exercice inséré hors de la sauvegarde de la séquence ; la
reprise d'un travail enregistré **avant** l'ajout de la séance 4 ; quatre onglets, le passage de la
séance 3 à la séance 4, la clôture dans la séance 4 seule ; la cible du bouton d'entraînement ; les
deux blocs de la règle n°4, corrigé du Bonus compris ; la manipulation obligatoire ; pour le QCM
(inchangé), le titre **affiché** et son sous-titre, le nombre de questions et d'illustrées, la
répartition des bonnes réponses, la réfutation de chaque distracteur, la formulation du référentiel,
l'ouverture ciblée, le chargement effectif des images et le lien de retour.

**Non vérifié** — l'exactitude pédagogique des corrigés, le rendu à l'impression au-delà de ce que
mesure `controle_impression`, l'ergonomie en classe, **la faisabilité de la manipulation sur le
vélo**, qui se vérifie devant un vélo, et la tenue réelle de la séance 4 en 50 minutes.

## Séquence — 33 contrôles

| Contrôle | Résultat |
|---|---|
| Quatre onglets de séance, s1 à s4 | ✅ |
| La clôture (Bonus, Bilan, QCM) est dans la séance 4, et nulle part ailleurs | ✅ |
| Le bouton de fin de séance 3 ouvre la séance 4 | ✅ |
| Les six verrous refusent une page vide | ✅ 6/6 |
| Le bouton QCM à zéro validation ouvre le parcours court | ✅ |
| L'exercice FAST inséré, rempli et vérifié dans la page, est enregistré réussi (`rep_fast_5e_e3`) | ✅ |
| Les six verrous s'ouvrent sur une production complète | ✅ 6/6 |
| **Le tambour est refusé pour Léa, et la raison chiffrée (10,4 m freins chauds) est donnée** | ✅ |
| **Le choix du frein à patins est refusé en séance 3, et la raison chiffrée est donnée** | ✅ |
| La progression atteint 5 / 5, et les quatre onglets portent leur ✔ | ✅ 2/2 |
| Le bouton QCM en fin ouvre le parcours complet | ✅ |
| La sauvegarde de la séquence contient la séance 4, et aucun champ de l'exercice inséré | ✅ |
| Après rechargement : zones de rédaction (séance 1 et séance 4), exercice inséré (sa propre mémoire), progression | ✅ 4/4 |
| **Un travail enregistré à trois séances se rouvre à 3 / 5**, champs rendus, séance 4 à faire | ✅ |
| Blocs « Prêt·e à t'entraîner ? », « Bonus » et corrigé du Bonus présents (règle n°4) | ✅ 3/3 |
| La manipulation est annoncée comme obligatoire (règle n°58) | ✅ |
| Zéro erreur JavaScript | ✅ |

> Rejoué sur la page d'avant (trois séances, copie de `main` dans un dossier de travail) : le banc
> s'arrête au troisième contrôle — aucun bouton ne mène à une séance 4. Il mesure donc bien ce qui
> a changé.

Le vérificateur de l'activité 5 a en plus été éprouvé à la main sur **neuf réponses d'élève**
(script hors banc) : quatre conseils justes acceptés (phrases de la version étayée, réponse courte,
« je ne conseille pas le tambour, je conseille le disque », décimales à point) ; cinq refusés avec
le bon message (tambour, patins, sans perte, sans ce qui distingue Léa du collège, sans chiffres).

## QCM — 17 contrôles (QCM inchangé)

| Contrôle | Résultat |
|---|---|
| Titre **affiché** et sous-titre propres au lot (règle n°51) | ✅ |
| Aucune trace du lot d'origine du gabarit | ✅ |
| 30 questions, 8 illustrées | ✅ |
| Bonnes réponses réparties A/B/C/D — 8/7/7/8, graine 218 | ✅ |
| Chaque distracteur porte une réfutation de plus de 20 caractères | ✅ 90/90 |
| La réfutation de la bonne réponse est vide | ✅ 30/30 |
| Chaque question a explication, exemple, erreur classique et à-retenir | ✅ 30/30 |
| La formulation du référentiel est celle du texte officiel (règle n°42) | ✅ |
| `#depart=court` ouvre 10 questions, bandeau visible | ✅ |
| Les 8 images se chargent réellement | ✅ |
| Le lien de retour vers la séquence est présent et exact | ✅ |
| Clé de sauvegarde propre au lot | ✅ |
| Zéro erreur JavaScript | ✅ |

## Règle n°311 — 33 contrôles (`tests_regle_311_5e_C1.2.mjs`)

Séance 1 complète, séance 2 et **dernière séance (s4)** repliées, à 1280 et 390 px (titre, barre
d'outils, badges masqués, aucun défilement horizontal), clavier, hypothèse conservée dans le volet,
retour à la séance 1, rechargement, sauvegarde, liens directs `#a5_1__1` (ouvre s4) et `#be_1__1`,
sans JavaScript, impression. **33 / 33.**

## À 390 px (script de vérification, hors banc)

Chaque séance s'ouvre sans défilement horizontal ; les boutons de fin de séance 1, 2 et 3 ouvrent la
suivante ; une saisie de la séance 4 revient après rechargement ; l'ouverture y est repliée ; zéro
erreur JS. **10 / 10.**

## Contrôles du dépôt (dernière ligne de chacun, 24/10/2026)

| Contrôle | Sortie | Dernière ligne |
|---|---|---|
| `controle_squelette.mjs` (dossier) | 0 | ✅ ouverture au premier écran, clôture à la dernière séance (s4), dans l'ordre — 0 défaut, 0 « à rédiger » |
| `controle_navigation_seances.py` (dépôt) | 0 | ✅ chaque séance (hors la dernière de sa page) mène explicitement à la suivante |
| `controle_hierarchie.py` | 0 | ✅ aucune énumération en ligne, aucun mur sans repère… |
| `controle_regles_visibles.py` | 0 | ✅ aucune page lue par un élève ne laisse voir la fabrique |
| `controle_liens.py` | 0 | ✅ aucun lien mort, aucune ancre introuvable |
| `controle_debordement.py` | 0 | ✅ aucun tableau de 3 colonnes ou plus sans filet mobile |
| `controle_longueurs.py` | 0 | aucune banque signalée |
| `controle_medias.py` | 0 | ✅ chaque image a une provenance écrite |
| `controle_verrous.mjs`, `controle_impression.mjs`, `controle_contraste_liens.mjs`, `controle_hors_ligne.mjs` | 0 | ✅ |
| `mesurer_temps_seances.py` | 0 | 4 × 55 min = 220 ; 190 annoncés (le script compte aussi les 5 min de la manipulation 🅰) ; marge +30 |
| `incrustations.py --verifier --seq 5e/5e_C1.2/` | 0 | à jour |

## Vérificateur de règles

`python3 _outils/verif_regles_audit.py` sur le dossier : **15 ✔, 1 ✘**. n°23 (190 min pour 220),
n°31 (8 versions étayées pour 16 zones, dont les 2 de l'exercice inséré), n°33 (aucun pavé), n°300
(aucune liste déroulante), n°301 (le bilan clôt, le Bonus le précède)… Le **✘ n°298** (la carte du
référentiel et la légende des étiquettes sur la page élève) est **antérieur** à la séance 4 et hors
de ce lot.

## Incidents

1. Un pavé de 113 mots (l'introduction du bloc inséré) a fait lever la n°33 : raccourci, le bloc
   reposé par `incrustations.py`.
2. Le tableau du vendeur montait sur huit lignes d'en-tête à 390 px : en-têtes raccourcis, unités
   insécables, la condition « freins chauds » dite dans la phrase d'avant.

## 16/11/2026 — la figure « Trois freins, la même roue » (skill anatomy)

Ne figure ici que ce qui a **réellement tourné**, sur la branche `fable/skills-motion-anatomy` après fusion de `main`
(révision, lot 1, compris).

**Bancs du lot**, lancés comme ils se lancent : `python3 tests_5e_C1.2_sainte_luce.py` **50 / 50** (33 séquence + 17 QCM), zéro erreur JS ;
`node tests_regle_311_5e_C1.2.mjs` **34 / 34**. Bancs des autres pages touchées (le lecteur commun) : voir le journal.

**La figure seule** (`Images/freins_iso.html`, Chromium via Playwright, script de vérification hors banc) : les trois freins
choisis tour à tour, levier serré puis relâché, à 640, 780 et 390 px ; la ligne du bas dit « ça frotte à 28,5 cm / 7 cm /
3,5 cm de l'axe » levier serré, l'écart levier relâché ; zéro erreur JavaScript. À l'impression (PDF A4 d'une page
d'essai qui pose la figure dans un cadre) : thème clair, les trois freins côte à côte, la légende en trois colonnes.

**Contrôles du dépôt** — les 39 contrôles Python `_outils/controle_*.py` lancés sur la branche et sur `main` : mêmes codes de
sortie, tous 0 sur la branche ; `controle_lecteur_pas_a_pas` refusait sur `main` (`4e_C9.1` en retard sur la source) et
passe ici. Au navigateur : `controle_squelette.mjs` (page) 0 · `controle_hors_ligne.mjs` 0 (411 pages, aucune requête) ·
`controle_impression.mjs` 0 (409 pages) · `controle_verrous.mjs` 0 · `controle_contraste_liens.mjs` (dossier) 0 ·
`controle_schemas.mjs` (dossier) 0 — 0 ✘, 7 ⚠ comme sur `main`, la figure et la planche comptées à part comme
illustrations déclarées (`data-illustration`) · `controle_axe.mjs` (dossier) 0 après correction (voir les incidents) ·
`verif_regles_audit.py` (dossier) 0 · `audit_aeration.py --strict` (page) 0 · `controle_mouvement.py` (dossier) : M1 0, M2 0.

**Revue d'écran en trois tours** (captures `_outils/captures_skills_motion_anatomy_2026-11-16/`, tours 1 et 3) :
1. 1 280 px : la figure prenait toute la largeur, 1 373 px de haut → largeur ramenée à 600 px.
   390 px : numéros illisibles → agrandis.
2. 1 280 px : la consigne du coin bas-gauche recouvrait la ligne du bas → consigne retirée (le bouton la dit).
   390 px : numéros encore petits → agrandis de nouveau.
3. Reste, écrit ici : à 390 px, les numéros 6, 7 et 8 se serrent en haut de la fourche (frein à patins), et la loupe
   est petite ; la liste sous la figure dit tout.

**Incidents**
1. `controle_schemas.mjs` : 288 ✘ « contact » sur la figure — une vue isométrique d'objet réel a des pièces qui se
   touchent. Déclarée illustration (`data-illustration`, mécanisme du contrôle depuis #721), les schémas du lot restent jugés.
2. `controle_axe.mjs` : 9 nœuds « contraste » (la page de la figure, fond transparent lu comme blanc) → fond du site
   (`#050f24`), gris « muet » éclairci ; plus un `<main>` et un titre `h1` caché à l'écran.
3. `controle_licence.py` : la page de la figure n'avait pas la mention du dépôt → mention de `_outils/licence_cc.py`.
4. Un `node_modules` posé à la racine du dépôt pour les bancs Node faisait lever `controle_liens` et
   `controle_atteignabilite` (pages de Playwright) → déplacé hors du dépôt.

**Non exécuté** : la fiche A4 « dessin technique » du kit (`scripts/print.mjs`, titres fixes en anglais) ; la validation
HTML ; le parcours au clavier seul, à la main (la figure se commande au clavier : Espace, Entrée, 1, 2, 3, Échap).

## 21/11/2026 — Une question se lit seule : le QCM relu question par question, et le billet de sortie

- Question 7 : « les trois freins de la séquence » devient « les trois freins de la figure — à patins, à disque, à tambour ». Question 27 : « Dans un collège de montagne sèche… le frein à patins deviendrait le meilleur choix » demandait le tableau sans le montrer ; elle porte maintenant le tableau comparatif. Le QCM passe de 8 à 9 questions illustrées : badge, ligne « Banque », séquence, `build_qcm.py` et banc suivent. `q.py` et la page à l'identique : banque régénérée (graine 218) = page.

- **Billet de sortie** (n°330), à la fin de la dernière séance, juste avant le Bonus : l'éclairage avant d'un vélo. Deux réponses écrites, chacune sa version étayée ; une correction avec ses deux critères et ses contre-exemples ; aucun bouton. Le banc le vérifie.

Exécuté : Banc 51 / 51 ; n°311 34 / 34. `node _outils/balayer_questions_qcm.mjs --apres` sur les huit QCM de C1 : 247 questions jouées à 390 px, 741 écrans d'aide après une réponse fausse, 0 écart. `controle_question_seule.py --strict` : 0 refus ; le thème 1 n'a plus de chantier D1 ni P1. Mode mission joué (`banc_generique.mjs`) : aucun refus. La dernière séance compte maintenant 2039 mots visibles (repère : 1 200 ; `mesurer_charge.mjs`).

Non fait : les questions n'ont pas été essayées en classe.

## 28/11/2026 — Les trois freins en 3D (`tests_trois_freins_3d.py`, 47 contrôles)

Demande de Pascal du 26/11/2026. Ce qui a tourné, dans cette session (Chromium de Playwright 1.63, ffmpeg 6.1.1, Pillow 12.3) :

| Banc ou contrôle | Résultat |
|---|---|
| `tests_trois_freins_3d.py` (nouveau) | **47 / 47** |
| le même banc, sur quatre défauts posés exprès puis retirés (`preload="auto"`, `loop`, adresse du tambour faussée, un mot de légende ôté) | 41, 45, 38 et 46 / 47 : les quatre sont vus |
| `tests_5e_C1.2_sainte_luce.py` | 51 / 51 (34 séquence, 17 QCM) |
| `tests_regle_311_5e_C1.2.mjs` | 34 / 34 |
| `_outils/` : `controle_hors_ligne.mjs`, `controle_page_ouverte.mjs`, `controle_squelette.mjs`, `controle_axe.mjs` (axe-core 4.10.2), `controle_contraste_liens.mjs`, `controle_zoom_espacement.mjs`, `controle_impression.mjs`, `controle_medias.py`, `controle_liens.py`, `controle_mouvement.py`, `controle_tactile.py`, `controle_loupe.py`, `controle_boutons_vivants.py`, `controle_sigles.py`, `controle_sigles_expliques.py`, `controle_consignes_a_la_ligne.py`, `controle_hierarchie.py`, `controle_debordement.py`, `controle_impression_papier.py`, `audit_aeration.py` | même verdict qu'avant le bloc, page par page (`main` du 28/11 et branche, côte à côte) |

Ce que le banc vérifie : les douze fichiers (forme, poids, 960 × 676, 24 images/s, 108 images, sans son), la dernière image
de chaque film égale à son affiche (n°176), les scripts de fabrication ; le bloc posé après les trois vidéos et avant la
manipulation, les trois blocs « ressource » intacts ; le lecteur muet, sans boucle ni lecture automatique,
`preload="none"` ; les douze adresses écrites en entier ; à l'ouverture, aucun film demandé ; le choix du frein (bouton,
affiche, description, légende, coupe) sans téléchargement ; un film joué une fois jusqu'à l'image complète, seul le film
choisi demandé ; 390 et 1 280 px sans débordement ; « mouvement réduit » ; le mode mission ; aucune ressource distante,
aucune erreur JavaScript ; à l'impression, la bande des trois images (720 px, 50 mm au moins) et cinq pages A4.

Trois défauts trouvés en chemin, et corrigés : le changement de frein téléchargeait le film (Chromium télécharge dès
`load()`, même avec `preload="none"` : on pose un lecteur neuf) ; les légendes imprimées étaient des énumérations en ligne
(`controle_hierarchie.py`, H1 : ce sont des listes) ; les images d'impression faisaient 720 × 508 au lieu de 507.

Captures : `_generation/films_trois_freins/captures/` (avant et après à 390 px, à la même place ; le bloc à 1 280 px ;
six instants de chaque film ; les pages 4 et 5 de l'impression).

**Non vérifié** : que les films soient justes et clairs pour un élève (cela se regarde en classe) ; leur lecture sur les
postes du collège, sous Safari et sur tablette ; l'impression hors Chromium ; `controle_mode_mission.py` ne lit pas cette
page, ni avant ni après (« aucune page élève lue ») : le mode mission n'est vu que par le banc.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_regle_311_5e_C1.2.mjs →  ══ 5e_C1.2 : 34 / 34 tests réussis ══
- tests_5e_C1.2_sainte_luce.py →  ═══ 51 / 51 contrôles passés ═══
- tests_trois_freins_3d.py →  47 / 47 tests passés
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Les trois freins en films réalistes (n°397)

- `python3 tests_trois_freins_3d.py` (réécrit) : **28 / 28**, dont le banc commun des films **99 / 99** (trois films, à 1 366 et 390 px).
- `python3 tests_5e_C1.2_sainte_luce.py` : **51 / 51** ; `node tests_regle_311_5e_C1.2.mjs` : **34 / 34**.
- Séance 1 imprimée : toujours cinq pages A4, avec la bande des trois freins.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 2 vigilance(s) ; 0 lien(s) logique(s) ; 6 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 99 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **234 gras dans le fil du texte.** 215 gardés, dont 68 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **16 retirés** (le mot reste, la balise part) : « arrêtent », « Il va falloir choisir — et savoir… », « regarder ce qui serre quoi », « Aucune note », « ce que l'objet doit faire », « fais tourner la roue à la main,… », « fais tourner la roue à la main,… », « les deux surfaces qui viennent de se… », « lire un tableau et à voir ce… », « une par une », « le plus petit est le meilleur », « Léa », « où », « chargé comme celui de Léa », « en bas de la grande descente », « le plus petit est le meilleur ».
- **6 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 4 vigilances (« lentement », « tous », « le plus petit gagne », « le plus petit ») ; 2 verbes de consigne (« fais tourner », « fais tourner »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Le tri des gras porté dans la source des ateliers

Réponse de Pascal du 25/12 (« 4. oui »). La source des exercices d'atelier (`ateliers-representations/_generation/`) n'écrit plus le gras que le tri
du 24/12 a retiré : une régénération ne le ramènera pas. Dans cette page, l'exercice incrusté perd les cinq mots d'insistance du cours du FAST (« nom », « plusieurs », « deux », « compare », « dans la situation »), déjà retirés dans 5e C4.1 le 24/12. Aucun mot ne change.

- **Vérifié** : `incrustations.py --verifier` « à jour » ; contrôles de la page et bancs du lot identiques avant et après ; `controle_relief.py --strict` sans écart ; vu à 390 px.

## 25/12/2026 — Le vocabulaire de la séquence

Réponse de Pascal du 25/12/2026 (« 2. réécris ») : cette séquence n'avait pas de vocabulaire ; son lexique ne portait que les notions du QCM.
Skill `lexique-sequence` : les mots techniques et les mots simplement difficiles, chacun à la séance où l'élève le rencontre d'abord.
Un mot déjà défini dans un autre lexique du dépôt garde **la même définition** (l'exemple propre à l'autre séquence est retiré) ;
un mot neuf est défini d'après la page elle-même, citée en source.

- **Ce lot** : 31 mots : 18 repris d'un lexique du dépôt, même définition ; 10 écrits pour ce lot (principe technique, jante, patin, frottement, moyeu, étrier, plaquette, mâchoire, durite, distance d'arrêt) ; 3 par renvoi au vocabulaire commun (comparer, relever, décrire).
- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est bien dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `tests_generer_lexique.py` 34/34 ; `controle_relief.py --strict` sans écart ; contrôles de la page et bancs du lot.
- **Non vérifié** : la lecture par des élèves ; le choix des mots reste à relire par Pascal (en cas de doute, le mot est entré).

## 25/12/2026 — Un mot, une seule définition

Le vocabulaire livré ce matin définissait « fonction technique », que le QCM du lot définit déjà sous le même nom, à un article près (« La fonction technique », « Une exigence »…). Le lexique portait donc deux textes pour un même mot. Le mot du vocabulaire est retiré : il reste la phrase du QCM, mot pour mot (skill `lexique-sequence`, « ne pas contredire le QCM »).

- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` : 0.

## 25/12/2026 — Le vocabulaire relu, emploi par emploi

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche »). Ce matin, le sens de chaque mot repris d'un autre lexique n'avait été jugé que sur son **premier** emploi. Chaque mot repris est relu ici sur ses premiers emplois (trois à six, dans l'ordre de la page), puis, pour les mots simples, sur un emploi dans chaque séance où il revient ; un mot dont la définition ne dit pas le sens de la page est retiré, rangé à la bonne séance ou redéfini.

- **« besoin » retiré** : le mot n'est écrit que dans « avoir besoin de » (« le frein a besoin de 10,4 m ») ; la définition reprise était celle du besoin en technologie.
- **« avantage » retiré** : la définition reprise disait « ce que l'évolution apporte de mieux » : ici il s'agit des avantages et des inconvénients d'un principe de freinage, et le mot se comprend seul.
- **« relevé » retiré** : ici un relevé est une observation écrite en trois lignes, pas « une mesure notée à un moment précis » ; « relever », du vocabulaire commun, reste et dit le bon sens (noter par écrit ce qu'on vient de lire ou de mesurer).
- **« problématique » redéfini** : la définition parlait de « l'atelier » : c'est celle des ateliers de programmation, alors que la page est une séquence. Avant : « La grande question à laquelle l'atelier cherche à répondre. » ; maintenant : « La question à laquelle la séquence cherche à répondre. »

La page de la séquence n'est pas modifiée.

- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart.
- **Non vérifié** : la lecture par des élèves.


## 27/12/2026 : illustration du freinage à Sainte-Luce validée par Pascal

- Contrôle ciblé : remplacement de l'unique figure réversible à l'identique ; 26 scripts inchangés ; un seul src modifié sur 403 attributs src/href/poster/id. Alt adapté et légende précise qu'il s'agit d'une fiction inspirée d'une photographie officielle de 2015. Le scénario des quinze vélos, les contraintes météo/sel/pente et l'hypothèse de départ restent inchangés ; le nouveau dessin met en scène un sous-ensemble des vélos à l'arrêt, ne suggère aucun résultat.
- PNG validé par Pascal : 1536 × 1024, SHA256 caf581e0f20e4ba41f538dcb6df87817dda63a41ebbc08bb7c7fae6e9008b510. Deux collégiens casqués, vérification visuelle de la scène, des appuis et accessoires. Ancienne image Canva intacte. Aucune modification des trois animations mécaniques 3D, des essais de freinage, des exercices, des réponses, des simulations, des voix. Nouvelle référence locale littérale, aucun changement de moteur commun.
- Tests 390 px, coupure réseau, bancs Playwright historiques non effectués avant fusion. Contrôle du déploiement ensuite.
