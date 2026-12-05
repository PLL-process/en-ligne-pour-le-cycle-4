# Rapport de tests — essais prédits, thème 2 (05/12/2026)

Branche `fable/theme-2/essais-predits-audit-chatgpt`, partie de `main` (f394c34). Chromium (Playwright), axe-core 4.10.2.

## Pages du lot

`3e_C4.1` (séquence de la station : deux essais), `3e_C4.8` (pont numérique), `5e_C5.1` (dépanner le lampadaire),
`4e_C6.2` (TP algorigrammes de domotique), `3e_C6.2` (entraînement DNB des algorigrammes).

## Ce qui a tourné

| Contrôle ou banc | Sortie | Périmètre |
|---|---|---|
| `python3 _outils/controle_essai_predit.py` | 0 | 416 pages lues, 5 avec le moteur, 6 figures |
| `node _outils/essai_predit/banc_essai_predit.mjs` | 0 | 6 figures jouées à 1 280 et 390 px (mouvement réduit à 390), rechargement, impression, erreurs de console |
| `node _outils/controle_page_ouverte.mjs <5 pages> --axe` | 0 | 5 pages ouvertes à 390 px : L 0 · D 0 · B 0 · C 0 · A 0 · S 0 |
| `node _outils/controle_axe.mjs <page>` (une par une) | 0 | 5 pages, aucun défaut grave |
| `node _outils/controle_schemas.mjs <dossier>` | 0 | 5 dossiers, 0 ✘ (⚠ de proximité d'étiquette sur les deux algorigrammes des stores) |
| `node _outils/mode_mission/banc_generique.mjs <5 pages>` | 0 | 5 pages jouées écran par écran, aucun refus |
| `node _outils/controle_contexte_fenetre.mjs <5 pages>` | 0 | mesure (n°375 en essai) : 2 questions sur 46, dans une page, déjà candidates sur `main` |
| `python3 _outils/controle_consignes_a_la_ligne.py --strict <5 pages>` | 0 | 29 consignes (une N2 de ce lot corrigée) |
| `python3 _outils/audit_aeration.py --strict <5 pages>` | 1 | **mêmes chiffres que `main`** (C1 22, C2 1) : rien d'ajouté par ce lot |
| `python3 _outils/controle_sigles_expliques.py` | 1 | **même refus que `main`** (USB, DHCP, DNS dans deux pages du thème 2) : antérieur |
| `python3 _outils/controle_sigles.py` | 0 | 757 pages |
| `python3 _outils/controle_regles_visibles.py` | 0 | — |
| `python3 _outils/controle_mouvement.py theme-2-…` | 0 | M1 0, M2 0 |
| `python3 _outils/controle_mode_mission.py` | 0 | 262 pages élève |
| `python3 _outils/controle_liens.py` | 0 | aucun lien mort |
| `python3 _outils/controle_medias.py` | 0 | — |
| Bancs des séquences, lancés dans leur dossier (`node` ou `python3`) : tests_3e_C4.1-C4.2, tests_regle_311_3e_C4.1, tests_3e_C4.8_billet, tests_regle_311_3e_C4.8, tests_5e_C5.1-C5.3, tests_lampadaire_3d_depanner, tests_regle_311_5e_C5.1, tests_3e_C6.2, tests_entrainement_dnb, tests_regle_311_3e_C6.2, tests_regle_311_4e_C6.2 | 0 | — |
| tests_tp_algorigrammes_4e_C6.2 (dossier de `4e_C6.2`) | 0 | 35 / 35 (le compte des aides du TP laisse de côté celles de la question écrite des stores) |
| tests_4e_C6.2 (dossier de `4e_C6.2`) | 1 | 70 / 70 affiché, sortie 1 : **identique sur `main`** (défaut antérieur du banc, non corrigé ici) |

## Revue d'écran (trois tours)

Captures des pas de chaque essai à 390 et 1 280 px. Corrigé : chaîne de la station illisible à 390 px (6 px) → cadre
`.cel` qui défile (n°376) et zone de chaque pas amenée au milieu ; texte du graphique des batteries à 8 px → cartes en
HTML, graphique resserré ; « 97 % » collé à « énergie chimique stockée » ; le bloc plein du trou découpé en trois traits,
la mèche absente à l'étape 1 ; trois étiquettes rognées dans le plan réseau ; calcul des losanges écrit sur la flèche
et « oui » rogné dans les stores. Le banc mesure maintenant la plus petite lettre de chaque dessin à 390 px.

## Non vérifié

Un vrai téléphone, une tablette, Safari ; un lecteur d'écran ; la durée en classe (7, 7, 6, 6 min annoncées, dans la
marge mesurée par `mesurer_temps_seances.py`) ; un élève.
