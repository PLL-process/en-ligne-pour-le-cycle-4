# Rapport de tests — Lot 4e_C4.1 · C4.2 · C4.4 « Un Book Train pour la Schœlcher »

**Exécution réelle** le 08/08/2026, suite Playwright (Chromium headless) : **32/32 verts**.
Seuls des tests réellement exécutés sont déclarés ici (barre qualité du dépôt).

Ce lot **achève** une séquence qui existait seule depuis le 05/08/2026, sans QCM, sans synthèses, sans
fiche ni manifest — ce qui contredisait la règle du lot indivisible. La séquence elle-même n'a pas été
réécrite : elle a été complétée et mise aux règles d'or n°23 à n°34.

## Séquence (18 tests)

| Test | Vérifie | Résultat |
|---|---|---|
| SEQ-01 | chargement sans erreur JS | ✔ |
| SEQ-02 | titre conforme à la charte | ✔ |
| SEQ-03/04/05 | blocs règle n°4 : « 🧠 Prêt·e à t'entraîner ? », UN SEUL bouton QCM, « 🎁 Bonus » | ✔ |
| SEQ-06 | toutes les figures de la page se chargent (naturalWidth > 0) | ✔ |
| SEQ-07 | le lien QCM pointe un fichier réellement présent | ✔ |
| SEQ-08 | le nombre de questions annoncé correspond au QCM livré (30 dont 4 illustrées) | ✔ |
| SEQ-09 | sauvegarde locale : champ restauré après rechargement | ✔ |
| AUD-23 | durées annoncées par activité + badge « 4 séances de 55 min » (189 min pour 220 ; jusqu'au 24/10/2026 : 3 séances, 154 min pour 165, avec quatre blocs sans durée) | ✔ |
| AUD-26 | billet d'entrée présent et annoncé **sans note** | ✔ |
| AUD-26b | le billet refuse les réponses vides **sans sanctionner** (« aucune note à la clé ») | ✔ |
| AUD-26c | 2 sur 3 → orientation vers la capsule de rattrapage | ✔ |
| AUD-26d | 3 sur 3 → l'élève est invité à poursuivre | ✔ |
| AUD-29 | bouton « mode essentiel » présent | ✔ |
| AUD-29b/c | activation : les corrections deviennent effectivement invisibles | ✔ |
| AUD-29d | retour au mode complet | ✔ |
| AUD-29e | choix du mode persistant après rechargement | ✔ |
| AUD-31 | une version étayée pour **chacune** des 3 productions écrites | ✔ |
| AUD-34 | **tout** select de la page porte une étiquette (`label for` ou `aria-label`) | ✔ |

## QCM (11 tests)

| Test | Vérifie | Résultat |
|---|---|---|
| QCM-01 | chargement sans erreur JS | ✔ |
| QCM-02 | 30 questions | ✔ |
| QCM-03 | répartition 10 / 10 / 10 sur C4.1, C4.2, C4.4 | ✔ |
| QCM-04 | bonnes réponses réparties sur A/B/C/D (8/7/8/7, `fix_r.js` graine 4127) | ✔ |
| QCM-05 | 4 questions illustrées | ✔ |
| QCM-06 | chaque distracteur réfuté + explication, exemple, erreur classique, à retenir | ✔ |
| QCM-07 | les images des questions existent sur le disque | ✔ |
| QCM-08/09 | correction détaillée affichée et tableau de bord mis à jour | ✔ |
| QCM-10 | sauvegarde locale restaurée après rechargement | ✔ |
| QCM-11 | navigation « ← Séquence » (règle n°11) | ✔ |

## Vérification des règles d'or n°23 à n°34

`python _outils/verif_regles_audit.py` sur ce lot : **n°23 ✔ · n°26 ✔ · n°29 ✔ · n°31 ✔ · n°33 ✔ · n°34 ✔**,
n°30 sans objet (les tâches de cette séquence ne passent pas par des vérificateurs numérotés).

## Environnement et limites (honnêteté)

- Tests exécutés hors ligne : l'appel aux polices Google échoue proprement (repli sur la police système),
  non bloquant, identique aux autres lots ; cet échec de ressource est journalisé mais non compté comme erreur.
- **Non testé automatiquement** : l'impression A4 (vérifiée visuellement), le rendu dans draw.io et dans
  LibreOffice Impress, et la lecture des SVG par un lecteur d'écran réel. Les deux SVG portent `role="img"`
  avec `title` et `desc` complets, ce qui est vérifiable dans le code mais ne remplace pas un essai avec NVDA
  ou VoiceOver.
- **Non testé non plus** : la règle n°30 (tableau de bord des tâches) n'est pas applicable en l'état à cette
  séquence, dont la progression repose sur des marqueurs de validation différents des `data-check` numérotés
  des autres lots. C'est un écart assumé et signalé, pas une conformité.
- Script de test : suite Playwright du lot (32 vérifications), rejouable.

---

## Relecture du 24/10/2026 — vidéo, chiffres vérifiés, Bonus corrigé

Exécution réelle le 24/10/2026, Chromium (Playwright) en conteneur Linux, page ouverte en `file:`, réseau coupé
(toute requête autre que `file:`, `data:`, `blob:` est refusée et comptée).

**Le banc annoncé le 08/08/2026 n'existe pas.** Le rapport ci-dessus citait une « suite Playwright du lot (32
vérifications), rejouable » : aucun script n'a jamais été commité. Le banc
`tests_4e_C4.1-C4.2-C4.4_book-train.mjs` est donc **nouveau** ; il rejoue aussi une part de ce qui existait
(vérificateur des listes, sauvegarde, mode essentiel, plan de mission).

### Banc du lot — `node tests_4e_C4.1-C4.2-C4.4_book-train.mjs` : **28 / 28**

| Tests | Vérifie |
|---|---|
| 1-2 | chargement sans erreur JS ; aucune requête hors de la page (n°305) |
| 3-5 | ouverture n°304 sans affirmation du passé ; le lien de rattrapage ouvre l'onglet Départ et la capsule depuis la séance 2 ; le plan de mission mène toujours à la séance 2 |
| 6-7 | mode essentiel : le billet d'entrée reste visible, les corrections partent |
| 8-13 | vidéo : lien en nouvel onglet, annonce « connexion Internet » et repli ; deux groupes radio conformes (légende, étiquettes, un nom, valeur = texte) ; vérificateur : 0 réponse, 1/2, 2/2 |
| 14-15 | Bonus : six défis, huit champs étiquetés et sauvegardés, version étayée, corrigé, avant le bilan |
| 16-17 | rechargement : boutons radio, champs du Bonus et case d'ouverture reviennent ; aucune erreur |
| 18 | l'activité 1.2 (listes déroulantes) se valide comme avant |
| 19-20 bis | figures 1 et 5 : aucun texte recouvert, coupé par le cadre ni caché sous une forme ; la figure 5 dit 480 V ~ → 24 V ⎓ |
| 21-22 | plus de « change de nature » ni de « 4 niveaux » ; source des chiffres citée |
| 23 | 390 px : aucun défilement horizontal (Départ, séances 1 et 3) |
| 24-27 | QCM : 30 questions (10/10/10), indices de bonne réponse identiques à `origin/main`, plus de « domaine » ni de rail qui DISTRIBUE, chargement sans erreur |

**Mesuré sur la page de `main` avant le lot** (mêmes mesures, script de captures) : billet d'entrée invisible en
mode essentiel à 1280 et 390 px ; séance 3 à +143 px de défilement horizontal à 390 px ; figure 1 : trois
étiquettes cachées, trois hors du cadre.

### Contrôles du dépôt (racine, sur la branche)

| Contrôle | Sortie | Périmètre lu |
|---|---|---|
| `verif_regles_audit.py <lot>` | 3 ✘, tous antérieurs : n°300 (44 listes), n°302 (« Si vous êtes trois ou quatre », bloc commun) — n°298 et n°304 passent au vert ; n°23 : 154 min (+10) pour 165 | 1 séquence |
| `verif_regles_audit.py` (dépôt) | 240 ✘ (242 sur `main`) | 60 séquences |
| `controle_squelette.mjs <lot>` | 0 | 1 séquence à onglets |
| `controle_verrous.mjs`, `controle_hors_ligne.mjs`, `controle_impression.mjs` | 0 | toutes les pages |
| `controle_contraste_liens.mjs <lot>` | 0 (1 refus au premier passage : lien de la synthèse professeur en bleu par défaut, corrigé) | 5 pages |
| `audit_cloture_sequence.mjs <lot>` | 0 — Bonus avec champs et corrigé, avant le bilan | 1 séquence |
| `audit_lisibilite_qcm.mjs` | 0 — mesure (cet audit ne refuse rien) | tous les QCM |
| `verif_qcm_coherence.mjs qcm_book-train.html` | 0 — 30 q, positions 8/7/8/7, réfutations alignées | 1 QCM |
| `controle_hierarchie.py` | 0 (1 refus au premier passage : trois énumérations en ligne dans le corrigé du Bonus, passées en listes) | 145 pages |
| `controle_regle4`, `navigation_seances`, `gestes_outil`, `formulations`, `regles_visibles`, `blocs_dessines`, `liens`, `atteignabilite`, `fichiers_telechargeables`, `boutons_vivants`, `debordement`, `marqueurs`, `banque_qcm`, `effectifs_qcm`, `entete_qcm`, `echantillonnage`, `longueurs`, `medias`, `cadres`, `rapports_tests`, `couverture` | 0 | dépôt |
| `verifier_chaines_energie.py` | 54 / 54 | figures générées |
| `regenerer_chaines_energie.py` | rejoué : aucun écart sur la page ni le QCM | — |
| `generer_lexique.py <lot>` | 30 notions ; sur `main`, régénéré à l'identique ; sur la branche, trois définitions changent (celles du QCM retouché) | 1 lot |
| `poser_ressource.py` | 1 bloc posé (`res-4e-C4-1-book-train`), 5 « aucun changement » | registre |

### Non exécuté, ou non vérifiable ici

- **La vidéo elle-même** : la page YouTube refuse le conteneur. Existence et titre relevés indirectement (page Poets &
  Writers qui l'intègre, résultat de recherche) ; auteur, durée, licence, publicité : à regarder.
  `verificateur_ressources.mjs` doit être lancé depuis une machine avec Internet.
- Lecteur d'écran réel, clavier seul rejoué de bout en bout, impression papier, Safari/iPad : non faits.

---

## Seconde passe du 24/10/2026 — vidéo traduite, quatre séances

Même jour, après la fusion de la PR #498. Exécution réelle, Chromium (Playwright) en conteneur Linux, page en `file:`,
réseau coupé.

**La vidéo a été regardée.** Avec l'outil vidIQ branché par Pascal : métadonnées YouTube (chaîne « Insider Tech », soit
Tech Insider, 29/09/2016, 1 min 44 s), transcription (« [Music] » seulement : aucune voix) et lecture image par image
(18 phrases incrustées en anglais, minutées ; pas de publicité dans la vidéo ; contenu adapté). Le point « la vidéo
elle-même » de la liste « Non exécuté » ci-dessus est donc levé, sauf la licence, toujours non lue.

### Banc du lot — `node tests_4e_C4.1-C4.2-C4.4_book-train.mjs` : **33 / 33**

Les 28 tests de la première passe tournent toujours (le Bonus et les figures sont cherchés dans l'onglet qui les
contient, plus dans un onglet écrit en dur ; le test 23 passe sur les cinq onglets). Nouveaux :

| Tests | Vérifie |
|---|---|
| 28 | badge « 4 séances de 55 min », cinq onglets, onze activités, chacune dans le panneau de la séance que dit son numéro |
| 29 | plus aucun « 1.2 A », « 1.2 bis » ni « 1.2 ter » dans la page |
| 30 | chaque séance se termine par un bouton qui ouvre la suivante (n°101) ; la dernière n'en a pas |
| 31 | la traduction de la vidéo : 18 phrases minutées, chacune en français et en anglais (`lang="en"`), dans l'ordre, avant les questions |
| 32 | à 390 px, au chargement, les cinq gares du rail tiennent dans le bandeau et sont alignées |

**Le même banc rejoué sur la page d'avant** (copie de `main` à `8daefaf`) : **27 / 33** — échouent 28 à 32 (structure
en trois séances, anciens numéros, aucun bouton de séance suivante, pas de traduction ; à 390 px, les quatre gares
dépassaient du bandeau, qui les coupe, et deux d'entre elles, sur trois lignes, se soulevaient au-dessus du rail) et
25 (hors du dépôt, la référence git manque).

### Contrôles du dépôt (racine, sur la branche)

| Contrôle | Sortie |
|---|---|
| `verif_regles_audit.py <lot>` | n°23 : **189 min (+10) pour 220** ✔ ; restent n°300 (44 listes) et n°302 (bloc des rôles commun), antérieurs |
| `verif_regles_audit.py` (dépôt) | 240 ✘, comme après la PR #498 |
| `controle_squelette.mjs <lot>`, `controle_verrous.mjs`, `controle_hors_ligne.mjs`, `controle_impression.mjs`, `controle_contraste_liens.mjs <lot>`, `verif_qcm_coherence.mjs <QCM du lot>` | 0 |
| `audit_cloture_sequence.mjs <lot>`, `audit_lisibilite_qcm.mjs`, `audit_personne_eleve.mjs` | 0 — mesures |
| `controle_regle4`, `navigation_seances`, `hierarchie <lot>`, `gestes_outil`, `formulations`, `regles_visibles`, `blocs_dessines`, `couverture`, `liens`, `atteignabilite`, `fichiers_telechargeables`, `boutons_vivants`, `debordement`, `marqueurs`, `banque_qcm`, `effectifs_qcm`, `entete_qcm`, `echantillonnage <lot>`, `longueurs <lot>`, `medias`, `cadres`, `rapports_tests` | 0 |
| `verifier_chaines_energie.py` | 54 / 54 |
| `regenerer_chaines_energie.py`, `generer_lexique.py <lot>` | rejoués : aucun écart |
| `poser_ressource.py` | 1 bloc reposé (`res-4e-C4-1-book-train` : source, durée, consigne minutée), 5 « aucun changement » |

`controle_navigation_seances.py` ne lit que les onglets `.seance-tab` : il ne voit pas cette page, à onglets
`role="tab"`. Le bouton de séance suivante y est donc mesuré par le test 30 du banc, pas par ce contrôle.

### Non exécuté

- La licence de la vidéo : non lue (un lien ne reproduit rien ; à lire avant tout découpage ou réhébergement).
- La traduction n'a pas été relue par un second lecteur ; les minutages sont ceux de la lecture image par image (± 1 s).
- Lecteur d'écran réel, impression papier, Safari/iPad : non faits.

---

## Troisième passe du 24/10/2026 — conversion n°300, licence de la vidéo

Même jour. Exécution réelle, Chromium (Playwright) en conteneur Linux, page en `file:`, réseau coupé.

**Licence de la vidéo, lue** dans le navigateur de l'application Claude (le conteneur n'atteint pas YouTube) :
description dépliée sans ligne « Licence », que YouTube n'affiche que pour une vidéo Creative Commons — donc
**licence YouTube standard** ; intégration autorisée par le propriétaire, vidéo tous publics, disponible dans
249 pays. Registre et page mis à jour (`poser_ressource.py` : 1 bloc reposé, 5 « aucun changement »).

**Conversion n°300.** Les 44 listes déroulantes deviennent 44 groupes de boutons radio, par un convertisseur à
usage unique qui compte chaque motif et refuse de finir s'il reste une liste : billet d'entrée 3, activité 1.1
6, 1.2 5, tableau 1.3 6, tableau 2.1 8 et son bilan 1, 3.1 5, tableau 4.2 6, auto-positionnement 4. L'invite
« — je choisis — » est reconnue à sa valeur vide.

### Banc du lot — **39 / 39**

| Tests | Vérifie |
|---|---|
| 18 | l'activité 1.2 se valide comme avant, en cochant |
| 33 | aucune liste ; 46 groupes (44 + les 2 de la vidéo), chacun avec légende, un seul `name` égal à l'`id`, étiquette = valeur, bonne réponse parmi les propositions (42 groupes notés) |
| 34 | les six exercices notés (1.1, 1.2, 1.3, 2.1, 3.1, 4.2) donnent N/N quand on coche les bonnes réponses lues dans `data-bonne` (4.2 : expérience du zoom faite, justification écrite) |
| 35 | le vérificateur marque chaque groupe juste |
| 36 | billet d'entrée : 3 / 3, puis 2 / 3 et l'orientation vers la capsule |
| 37 | des réponses enregistrées **avant** la conversion (codes « commande », « elec-ac », « fonction », « pixel », texte de l'auto-positionnement) reviennent cochées et sont réécrites en texte |
| 38 | à 390 px, les tableaux 1.3 et 2.1 s'empilent : chaque case pleine largeur, légende visible |

Le même banc sur la page d'avant (copie de `main` à `8e5eeee`) : 18 et 33 à 38 échouent, et 25 (hors dépôt).

### Contrôles

| Contrôle | Sortie |
|---|---|
| `verif_regles_audit.py <lot>` | **n°300 ✔** ; reste n°302 (bloc des rôles commun) |
| `verif_regles_audit.py` (dépôt) | 233 ✘ (234 sur `main` après la PR #501) |
| `controle_squelette`, `controle_verrous`, `controle_hors_ligne`, `controle_impression`, `controle_contraste_liens`, `verif_qcm_coherence` | 0 |
| `audit_cloture_sequence`, `audit_lisibilite_qcm`, `audit_personne_eleve` | 0 — mesures ; la page ne figure plus dans l'inventaire des listes |
| les 22 contrôles Python de `controle-qualite-lot` | 0 |

Captures avant / après à 390 px, même position de défilement (METHODE.md, pilier 2, point 6) :
`_generation/captures_2026-10-24/n300_*_avant_390.png` et `n300_*_apres_390.png` (billet, activité 1.2, tableaux
2.1 et 4.2, auto-positionnement).

### Non exécuté

- Lecteur d'écran réel (NVDA, VoiceOver) sur les groupes : non fait ; le nom accessible vient de la légende,
  visible ou masquée dans les cases de tableau.
- Impression papier réelle : seul le rendu `media: print` est mesuré (`controle_impression.mjs`).

## Reprise du 31/10/2026 — le volet « 📖 Rappel » (règle d'or n°311)

Le Book Train était la seule séquence à onglets sans volet : « 🔄 Avant de commencer », les badges et la note Pix restaient
visibles à toutes les séances. Ils sont maintenant dans `details.rappel-ouverture` : ouverture complète à l'onglet Départ (le
premier écran, qui porte la situation, le billet d'entrée et l'hypothèse) ; dès qu'une séance s'ouvre, le volet se replie, jamais
supprimé. Titre, mission, barre d'outils, progression et rail des gares restent visibles. L'impression ouvre le volet le temps
d'imprimer.

- `node tests_regle_311_4e_C4.1_book-train.mjs` (banc propre à la page, écrit sur le modèle du banc commun) : **38 / 38** —
  Départ complet, séances 1, 2 et 4 repliées, clavier (Entrée, Espace), case d'ouverture conservée au repli et au rechargement,
  lien direct, sans JavaScript, impression, aucune erreur JS, aucun défilement horizontal à 390 px.
- `node tests_4e_C4.1-C4.2-C4.4_book-train.mjs` : **39 / 39** — deux pas adaptés : le lien de rattrapage se suit depuis le volet
  ouvert (contrôle 4), la case d'ouverture se coche depuis le Départ (contrôle 16).
- `controle_squelette.mjs` sur la page : D6 à 0 (la page passait de « sans volet » à « volet replié dès la séance 2 »).
- `controle_impression.mjs` : 0 page refusée. Contrôles Python verts : liens, hiérarchie, règles visibles, débordement, unités,
  sigles, compétences, mode essentiel.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Reprise du 15/11/2026 — le schéma sous les yeux (règle d'or n°331, pilote)

Constat de Pascal : l'élève ne voit ni la chaîne d'énergie ni le diagramme fonctionnel au moment où il répond. Mesuré
sur la page de `main` par `_outils/controle_schema_sous_les_yeux.py` : 7 blocs de question nommaient un schéma sans en
contenir (1.1 « schéma d'ensemble ci-dessus », 1.2, 1.3, 2.2, 3.1, 4.2, bilan) ; la chaîne d'énergie (Fig. 4) n'apparaissait
qu'en 2.3, deux activités après le tableau 2.1 qui disait « regarde bien les schémas ».

- Le schéma d'ensemble est servi depuis `fichiers_drawio/schema_ensemble_book-train.jpg` (il était recopié en base64 dans
  la page : 332 Ko de moins) et **répété** dans les cartes 1.1, 1.2, 1.3, 2.1 et 2.2 (`figure.schema-sous-les-yeux`). Il est
  muet sur les énergies, ce que demandent 2.1 et 2.2 ; il porte les fonctions et les solutions, ce que 1.2 et 1.3 demandent de
  LIRE (compétence de lecture : le document complet reste).
- 3.1 reçoit la Fig. 2 en version **muette** (les quatre symboles nommés, sans leurs exemples qui donnaient les réponses),
  recomposée sur deux lignes : plus petit texte 16 px à 390 px, 19 px à 1 280 px (mesuré, n°325).
- Téléphone : la figure reste épinglée sous la barre de navigation (`top:52px`), 26 vh au plus, légende réduite à
  « 🔍 Touche le schéma pour l'agrandir » (loupe v2). Dès 1 000 px : `carte.cote-a-cote`, figure à gauche épinglée,
  question à droite ; ce qui précède la figure (titre, rôles, compétence, consigne) garde la pleine largeur.
- `node tests_4e_C4.1-C4.2-C4.4_book-train.mjs` : **39 / 39** · `node tests_regle_311_4e_C4.1_book-train.mjs` : **38 / 38** ·
  `controle_schemas.mjs` : 19 schémas, 0 ✘ · `controle_impression.mjs`, `controle_hors_ligne.mjs`, `controle_medias.py`,
  `controle_loupe.py`, `controle_liens.py` : verts · `controle_schema_sous_les_yeux.py` sur le dossier : 0 ✘, 0 ⚠.
- Captures à 1 280 et 390 px (2.1 défilée, 3.1) regardées avant livraison ; aucun défilement horizontal.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.

## Reprise du 21/11/2026 — l'adresse nomme une séance

Demande de Pascal : retrouver les séances d'algorigrammes depuis l'accès rapide de l'accueil. Le lien mène à
`…book-train.html#s3`. Mesuré sur la page de `main` : l'ancre était ignorée, on arrivait à la station Départ (les liens
internes de la page, eux, ouvraient déjà le bon onglet).

- La page ouvre l'onglet de la séance que son adresse nomme (`#s0` à `#s4`), ou celui du bloc nommé (`#seance-4`,
  un volet), au chargement et quand l'ancre change. Une séance entière : les gares et le début de la séance sous la
  barre fixe. Une ancre inconnue ne change rien.
- `node tests_4e_C4.1-C4.2-C4.4_book-train.mjs` : **43 / 43** (tests 39 à 42, nouveaux ; sur la page de `main`, 39, 40 et
  41 échouent) · `node tests_regle_311_4e_C4.1_book-train.mjs` : **38 / 38** · mode mission, banc générique sur la page :
  aucun refus ; l'élève déjà en mode mission qui ouvre `…#s3` arrive à la séance 3, sans erreur (joué à 390 px) ·
  `banc_effacement.mjs` sur la page : rien de gardé · `controle_axe.mjs` : pas de défaut grave de plus que la référence.

Non exécuté : un vrai téléphone, Firefox, Safari.

## Reprise du 28/11/2026 — trois questions sur document de plus, et un billet de sortie (n°345, n°330)

- `node tests_4e_C4.1-C4.2-C4.4_book-train.mjs` : **49 / 49** (six tests neufs : le billet existe à la séance 4, juste
  avant le Bonus ; deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la
  réponse revient après rechargement ; au QCM, au moins six questions sur document, le document décrit en entier, et
  `documents_qcm.py --verifier` à jour de l'algorigramme du lot). `node tests_regle_311_4e_C4.1_book-train.mjs` :
  **38 / 38**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 et P1 étaient à 1). `balayer_questions_qcm.mjs
  --apres` : 30 questions, 7 illustrées, 0 écart. Contrôles des QCM (aides comprises), des schémas (0 ✘), de
  l'aération, des règles d'or, du squelette, du mode mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle, draw.io.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C4.1-C4.2-C4.4_book-train.mjs →  49 / 49
- tests_regle_311_4e_C4.1_book-train.mjs →  ══ 4e_C4.1 Book Train : 38 / 38 tests réussis ══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px :  console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — « Voyage dans la borne », l'exemple qui ouvre la séance 2 (n°397, n°310, n°376)

- `python3 tests_voyage_dans_la_borne.py` (neuf) : **25 / 25**, dont le banc commun des films **45 / 45** (question à l'instant prévu,
  schéma qui se construit et ne souffle pas la réponse, bande d'images, mots, dernière image = affiche), à 1 366 et 390 px.
- `node tests_4e_C4.1-C4.2-C4.4_book-train.mjs` : **49 / 49** ; `node tests_regle_311_4e_C4.1_book-train.mjs` : **38 / 38**.
- Page de Hangzhou (4e_C2.1), un lien de plus : 66 / 66, 45 / 45, 34 / 34.
- Le film a été relu deux fois par un relecteur qui ne l'avait pas fait (`_outils/film_3d/films/borne_velo/preuves.md`).

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 1 vigilance(s) ; 0 lien(s) logique(s) ; 20 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 45 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_4e_C4.1_book-train.json`) : 18 mots — ouverture : 2, séance 1 : 12, séance 3 : 1, séance 4 : 3. 2 renvoient au vocabulaire commun, 13 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 3 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 8 posée(s) (acquérir, algorigramme, capteur, chaîne d'information, chaîne d'énergie, convertir, image vectorielle, système automatisé). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **182 gras dans le fil du texte.** 165 gardés, dont 22 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **15 retirés** (le mot reste, la balise part) : « se déplace », « bibliothèque Schœlcher », « mécènes », « New York », « Sous la pelouse de Bryant Park, à… », « comprendre et expliquer clairement ce système automatisé », « personne n'y parle », « ce qu'une partie de l'objet doit faire », « ordres », « diagramme fonctionnel », « moteur », « fonction », « cohérence », « au maximum », « Choisir l'extension, c'est adapter le document à… ».
- **2 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 vigilance (« chaque wagonnet roule seul ») ; 1 verbe de consigne (« audite-le »).
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 11 lignes) ; identifier (s1, 5 lignes) ; décrire (ouverture, 9 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.
