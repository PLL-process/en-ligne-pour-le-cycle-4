# Rapport de tests — lot Shanghai 5e_C3.1 à C3.4

**Date** 08/08/2026 · **Agent** Fable · **Branche** `fable/theme-1/lot-shanghai-5e-C3`


> **Correction du 31/08/2026 — la suite de ce lot était rouge, et c'est le test qui avait tort.**
> Réexécutée ce jour-là (personne ne l'avait relancée depuis sa livraison), elle échouait sur
> « séquence : hors ligne, aucune ressource distante (n°40) ». La cause n'était pas dans la
> page : le contrôle cherchait la chaîne `http://` dans le HTML sérialisé, où **chaque SVG en
> ligne porte son `xmlns="http://www.w3.org/2000/svg"** — un identifiant d'espace de noms, que
> nul navigateur ne va chercher. Le contrôle regarde désormais ce que la page **irait charger**
> (`src`, `link href`, `object data`, `iframe`, `use`), sans les hyperliens, qui ont le droit
> d'être distants. Vérifié dans les deux sens : la suite passe, et elle redevient rouge si l'on
> injecte une vraie ressource distante dans la page.
>
> ```
> 29 / 29 tests passés
> ```
Ce rapport ne déclare **que des tests réellement exécutés** :

```
python3 tests_5e_C3.1-C3.4_shanghai.py     # depuis ce dossier, Playwright + Chromium
```

## Résultat : 29 / 29 tests passés

**Séquence** — aucune erreur JavaScript · aucune ressource distante appelée (règle n°40) · bandeau
de tâches affiché (n°30) · 8 zones de rédaction pour 8 versions étayées (n°31) · chaque champ
étiqueté (n°34) · chaque figure dotée d'une alternative de plus de 120 caractères · billet d'entrée
qui oriente sans note (n°26) · activité 1 reconnue à 7/7 · progression mise à jour · **verrou de
rédaction de l'activité 2** : la justification écrite est exigée, et l'activité se valide une fois
rédigée · mode essentiel qui masque référentiel et corrections **en laissant les versions étayées
visibles** · sauvegarde et restauration après rechargement · blocs de la règle n°4 présents · un
seul bouton QCM · aucun défilement horizontal à 1280 px ni à 390 px.

**QCM** — aucune erreur JavaScript · aucune ressource distante · 30 questions · 3 illustrées avec
alternative longue · bonnes réponses réparties 8/7/7/8 sur A/B/C/D · aucune réfutation en face de la
bonne réponse · chaque distracteur réfuté · les quatre codes couverts · les cinq champs de
correction remplis partout.

## Vérificateur des règles d'or

```
python3 _outils/verif_regles_audit.py theme-1-.../C3-.../
```

**7 règles sur 7 au vert** — n°23 (145 min annoncés plus 10 de marge, pour 220 disponibles), n°26,
n°29, n°30, n°31, n°33, n°34.

## Deux défauts trouvés par les tests, et corrigés

**Le champ `img` du QCM était un tableau, pas un objet.** Ma fonction de construction rangeait le
couple `(source, alternative)` tel quel, alors que le gabarit du dépôt attend `{src, alt}`. Les
trois questions illustrées n'auraient affiché **aucune image** — et le défaut ne se voyait pas à la
lecture du fichier source, seulement à l'exécution.

**Un test qui interrogeait l'affichage au lieu du document.** Le contrôle des blocs de la règle n°4
utilisait `innerText`, qui ignore les panneaux de séance masqués : il déclarait absents des blocs
présents dans une séance non affichée. Le test lit désormais le document. C'est la troisième fois
de la journée qu'un test accuse à tort une page conforme — le réflexe est acquis : chercher lequel
des deux a tort avant de toucher au code.

## Ce que la suite ne couvre pas

Le rendu à l'impression A4, le contraste mesuré point par point, la lecture par un vrai lecteur
d'écran et le zoom navigateur à 200 % **n'ont pas été vérifiés automatiquement**. Ils sont déclarés
**non vérifiés**, et non « conformes ».

Le travail au tableur de l'activité 4 n'est pas testable automatiquement : il se fait hors de la
page, dans le logiciel de l'élève. La séquence en décrit précisément la trace attendue (colonne
calculée par formule, tri, filtre), et c'est cette trace qui fait la preuve du CRCN 1.3.

## Ajout du 09/09/2026 — le vérificateur de l'activité 3 est désormais testé

L'audit externe du 08/09 (points A01/A02) a relevé que le vérificateur de l'activité 3 acceptait
une production sur sa seule longueur. Deux cas sont ajoutés au banc : une production conforme
(mesures chiffrées avec unité, ou protocole à cinq étapes avec unité, appareil et conditions
constantes) est validée ; une production longue mais creuse ne l'est pas. Ce qui n'est toujours
pas testé : que la mesure ait vraiment été faite en classe — cela se relève en salle.

## Ajout du 21/11/2026 — audit du thème 1 : le QCM se lit seul, la séquence se ferme par un billet de sortie

Règles d'or n°343 (une question se lit seule), n°344 (ce qui est annoncé est cité en entier), n°345 (un QCM fait
lire des documents) et n°330 (la preuve faite seul).

- **QCM.** 10 questions retouchées : les véhicules sont nommés (plus de « S1 » seul), les cinq étapes du cycle de vie sont citées toutes les cinq, sans la figure qui les donnait, la batterie stocke en chimique et fournit en électrique, deux documents (les mesures, le cahier des charges) et une capture réelle du tableur se lisent sous la question. 3 → 7 questions sur document. Dans la séquence, « distance et masse vont dans le même sens » était faux pour les trois véhicules du tableau (le vélo-cargo, le plus léger, freine plus long que le robot) : la question, sa correction, le banc et la synthèse professeur le disent maintenant.
- **Billet de sortie** (fin de la dernière séance, ~5 min, avant le Bonus) : la lampe du kit cyclone de la maison (trois lampes, trois exigences). Deux réponses écrites, chacune
  avec sa version étayée ; une correction complète avec ses critères. Il ne valide rien.

Exécuté le 21/11/2026 :
- `python3 tests_5e_C3.1-C3.4_shanghai.py` : **36 / 36** — dont le test du billet (deux zones sauvegardées, deux versions étayées,
  deux critères, avant le Bonus, aucun bouton) et le nouveau compte des questions sur document ;
- `node _outils/mode_mission/banc_generique.mjs` : la séquence jouée écran par écran à 390 px, aucun refus, le billet
  est un écran de la dernière séance ;
- `python3 _outils/controle_question_seule.py` : aucun refus sur le QCM (S1 à S4, E1) ;
- `python3 _outils/document_qcm.py documents_qcm_5e_C3.1.json --verifier` : les documents sont ceux des données ;
- les questions sur document regardées à 390 px dans le QCM (aucun débordement, l'image se charge).

Non testé : que le billet soit fait seul et sans aide — cela se voit en classe ; la lecture des réponses écrites
revient au professeur.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_regle_311_5e_C3.1.mjs →  ══ 27 / 27 tests réussis ══
- tests_5e_C3.1-C3.4_shanghai.py →  36 / 36 tests passés
- tests_objet3d_velo_cargo.py →  35/35 tests passent
- tests_voix_velo_cargo.py →  24 / 24 tests passés
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Le vélo-cargo en film réaliste ; « cinétique » dans le dessin et la légende (n°397, n°310)

- `python3 tests_objet3d_velo_cargo.py` : **35 / 35** ; `python3 tests_voix_velo_cargo.py` : **24 / 24**.
- `python3 tests_5e_C3.1-C3.4_shanghai.py` : **37 / 37** ; `node tests_regle_311_5e_C3.1.mjs` : **27 / 27**.

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Les mots en relief, séquence et synthèse élève (n°398, en essai)

- `python3 tests_mots_en_relief_5e_C3.1.py --pose` : **37 / 37** (390 px au doigt, 1 280 px à la souris ; page complète et mode mission ; clavier ; impression). Sans `--pose`, 33 / 33.
- `controle_relief.py --strict` : aucun écart. Aucun mot du texte n'a changé, pas une page A4 de plus.
- Les autres suites, comme avant : 37 / 37, 35 / 35, 27 / 27, 24 / 24.
- Le choix des mots, écran par écran : `_generation/relief/choix_des_mots.md`.

Non exécuté : un vrai téléphone, Firefox, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — L'objet 3D à tourner, en rendu réaliste (n°397)

- `python3 tests_objet3d_velo_cargo.py` : **70/70**, à 1 280 et 390 px : modèle dans ses limites de poids, rien de chargé avant le clic, page ouverte sans réseau, numéros, « Interroge-moi », zoom, retour, impression, sans WebGL.
- Au téléphone (390 px), l'objet et les films prennent maintenant 352 px de large, quels que soient les cadres autour d'eux.

Non exécuté : une vraie carte graphique, les postes du collège, un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 25/12/2026 — Les mots de consigne entrent au lexique

Demande de Pascal (25/12/2026, 6 h 27 : « 2 ») : étendre aux thèmes 3 et 1 ce qui est fait dans le thème 2 depuis le 24/12 —
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 15 lignes) ; identifier (ouverture, 2 lignes) ; décrire (s1, 1 ligne) ; relever (s4, 1 ligne). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py` : 1 définition(s) circulaire(s) déjà dans ce vocabulaire avant la passe, les mêmes après (aucune ne vient des mots de consigne) ; contrôles de la page et bancs du lot.
- **Le banc du lot adapté** : `tests_mots_en_relief_5e_C3.1.py` lisait une définition dans chaque entrée du vocabulaire ; un renvoi au vocabulaire commun le faisait tomber (`KeyError: 'definition'`). Il prend maintenant cette définition dans `_outils/vocabulaire_commun.json`, comme `generer_lexique.py`. Ce qu'il vérifie ne change pas : chaque notion porte la définition du vocabulaire, mot pour mot.

## 25/12/2026 — Le tri des gras porté dans la source des ateliers

Réponse de Pascal du 25/12 (« 4. oui »). La source des exercices d'atelier (`ateliers-representations/_generation/`) n'écrit plus le gras que le tri
du 24/12 a retiré : une régénération ne le ramènera pas. Dans cette page, l'exercice incrusté perd la consigne « ② Choisis, pour chaque question, la phrase qui l'explique. », écrite en gras d'un bout à l'autre (« ① Lis le schéma. » reste un repère en gras). Aucun mot ne change.

- **Vérifié** : `incrustations.py --verifier` « à jour » ; contrôles de la page et bancs du lot identiques avant et après ; `controle_relief.py --strict` sans écart ; vu à 390 px.


## 25/12/2026 — A3 et A5 : mesures vérifiées, raisonnements relus

- **Avant, Chrome sur Pages :** A3 validée (6/6) avec « 99 m, 88 m » répétés, sans les mesures du tableau ; A5 validée (2/2) avec 45 répétitions de « 12. ». Les seuils de longueur et les regex n'établissaient pas la pertinence.
- **Après :** A3 contrôle séparément les trois distances du CSV simulé (3,2 ; 5,8 ; 1,6 m), accepte virgule/point et n'accepte pas une chaîne de valeurs arbitraires. Le tableau est rappelé au point d'usage. La conclusion en trois phrases et les trois critères déclarés sont enregistrés localement pour relecture par le professeur. En A5, les deux choix restent notés sur 2, le texte libre est enregistré après quatre autocontrôles déclarés, sans seuil de longueur ni jugement automatique. Les validations anciennes sont retirées si incomplètes ; les productions sont conservées. Modifier le texte invalide et remet les cases de relecture à zéro.
- **Banc ciblé :** `node banc_validations_shanghai.mjs sequence_5e_C3.1-C3.4_shanghai.html` : 9/15 avant, 15/15 candidat. Six choix/2 choix et seuils 5/6, 2/2 préservés ; 26 autres scripts identiques, aucun média/relief/moteur commun touché. Test Python du lot actualisé (les réponses sont des radios, pas des selects). Syntaxe vérifiée. Le binaire Chromium local est absent : suite Playwright locale intégrale non exécutée. Recette sur Pages à effectuer après déploiement.


## 27/12/2026 — Situation déclenchante, illustration premium

- Comparaison avant/après présentée et explicitement validée par Pascal à 16 h 47, illustration initiale conservée.
- PNG final effectivement décodé (1536 × 1024), SHA256 `443a65eafc50c5ac4e8d1977defebe83bc013eca01cab24332e419685656657a`. Contrôle visuel : quatre véhicules distincts à l'arrêt, proportions plausibles, aucun panache de fumée ni recommandation technique, environnement fictif. L'image ne démontre ni les émissions ni l'impact global des solutions.
- Comparaison textuelle réversible : seule la figure d'ouverture change (src, alt, légende et provenance), 27 scripts strictement identiques, 460 attributs src/href/poster/id, un seul src différent. Questions, données CSV, manipulations, corrigés, simulations, films, voix et autres médias préservés.
- Non rejoués dans cette passe avant publication : bancs historiques, hors ligne et tablette réelle.


## 27/12/2026 — Révision du décor documenté, Shanghai à l’aube

- Deux photographies réelles de 2025 et 2026, datées et licenciées, réellement consultées, téléchargées, décodées puis observées. Comparaison visuelle de la disposition des repères principaux, du fleuve et du traitement lumineux ; la scène créée n'est pas un relevé réel.
- PNG final effectivement décodé (1536 × 1024), SHA256 `4e91911fe507270cab8432b28d0344dd067cb0c22b4a19c1e5859897a27dec08`. Quatre véhicules à l'arrêt distincts, mêmes choix pédagogiques, pas de gagnant visuel ; légende explicite la fiction et crédite les photographes. Pascal approuve le résultat à 16 h 56.
- Comparaison textuelle réversible : seule la figure d'ouverture change (src, alt, source en légende), 27 scripts strictement identiques, 460 attributs src/href/poster/id, un seul src différent. Versions antérieures, CSV, exercices, films et voix préservés.
- Non rejoués dans cette passe avant publication : bancs historiques, hors ligne et tablette réelle.
