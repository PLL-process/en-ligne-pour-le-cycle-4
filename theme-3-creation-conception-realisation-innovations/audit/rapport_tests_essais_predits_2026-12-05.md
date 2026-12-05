# Rapport de tests — essais prédits, thème 3 (05/12/2026)

Branche `fable/theme-3/essais-predits-audit-chatgpt`, partie de `main` (0c6a36e, après #1097). Chromium (Playwright),
axe-core 4.10.2. Moteur commun : `_outils/essai_predit/`, inchangé par ce lot.

## Pages du lot

| Page | Essai | Où |
|---|---|---|
| `4e_C9.1` séquence du jardin programmé | À 40 %, la pompe est-elle allumée ou éteinte ? | séance 3, après l'activité 5 (`#act5-memoire`) |
| `3e_C9.1` TP mBot2 en Python | 14, 15, 16 cm : le robot s'arrête-t-il ? | séance 2, après A7 (`#essai-15cm`) |
| atelier CAO, TP « le dé, en mieux » (5e) | Même angle, deux points, et « Voir en coupe » | palier 6 (`#palier-6`) |
| atelier CAO, TP « le dé sur sa pointe » (4e) | Quel volume va disparaître ? | palier 9, avant le Booléen (`#palier-9`) |

Les deux TP de l'atelier sont engendrés : `build_tp.py` lit le champ `essai_predit` du palier et pose le moteur ;
les pages se régénèrent à l'identique (`verif_chaine.py`).

## Ce qui a tourné

| Contrôle ou banc | Sortie | Périmètre |
|---|---|---|
| `python3 _outils/controle_essai_predit.py` | 0 | 416 pages lues, 9 avec le moteur, 10 figures (les deux TP CAO par l'exception `data-ep-tp`, n°81) |
| `node _outils/essai_predit/banc_essai_predit.mjs <4 pages>` | 0 | 4 figures jouées à 1 280 et 390 px (mouvement réduit à 390), rechargement, impression, erreurs de console, plus petite lettre ≥ 10 px |
| `python3 verif_guidage.py` (atelier CAO) | 1 | les deux TP du lot : 0 manquement, n°374 compris ; les 2 manquements restants sont ceux de `tp_modele_demonstration.html`, **déjà sur `main`** |
| `python3 verif_chaine.py` (atelier CAO) | 0 | 4 pages régénérées à l'identique, empreintes recalculées |
| bancs du jardin, lancés dans `4e_C9.1` : tests_4e_C9, tests_regle_311_4e_C9.1 | 0 | 169 / 169 et 34 / 34 |
| banc du TP, lancé dans `3e_C9.1` : tests_tp_mbot2_3e_C9.1 | 0 | 104 / 104 |
| `node _outils/controle_page_ouverte.mjs <4 pages> --axe` | 1 | L 0 · D 0 · B 0 · C 0 · S 0 ; A 1 : le tableau des rôles de l'activité 5 du jardin (`scrollable-region-focusable`), **identique sur la page d'avant le lot** |
| `node _outils/controle_axe.mjs <page>` (une par une) | 0 | 4 pages, aucun défaut grave |
| `node _outils/controle_schemas.mjs <3 dossiers>` | 0 | 0 ✘ |
| `node _outils/controle_hors_ligne.mjs <3 dossiers>` | 0 | aucune page ne dépend du réseau |
| `node _outils/controle_impression.mjs` | 0 | — |
| `node _outils/controle_code_colore.mjs 3e_C9.1` | 0 | 100 listings, dont l'extrait d'A7 de l'essai |
| `node _outils/banc_effacement.mjs <jardin, TP mBot2>` | 0 | effacer efface aussi la trace de l'essai |
| `node _outils/controle_squelette.mjs <jardin>` | 0 | — |
| `node _outils/mode_mission/banc_generique.mjs <4 pages>` | 0 | aucun refus |
| `python3 _outils/controle_mode_mission.py` | 0 | — |
| `python3 _outils/controle_consignes_a_la_ligne.py --strict <4 pages>` | 0 | 39 consignes |
| `python3 _outils/audit_aeration.py --strict <4 pages>` | 0 | une correction du TP mBot2 aérée pendant le lot |
| `python3 _outils/controle_sigles.py`, `controle_regles_visibles.py`, `controle_liens.py`, `controle_medias.py` | 0 | — |
| `python3 _outils/controle_unites.py` | 1 | 4 écarts, tous au thème 2, **hors de ce lot** (dont le schéma de l'essai de la station, `#1095` : repris au thème 2) |
| `python3 _outils/controle_sigles_expliques.py` | 1 | USB, DHCP, DNS au thème 2, **déjà sur `main`** |
| `python3 _outils/mesurer_temps_seances.py 4e_C9.1` | — | 168 min déclarées pour 3 × 55 : **−3 min**, décision laissée à Pascal |

## Revue d'écran (trois tours)

Captures de chaque pas, à 390 px (et 1 280 px pour le jardin). Corrigé : le chronogramme du jardin, illisible à
390 px (lettres de 9,8 px, « pompe » rogné, « 34 » posé sur le seuil de 35) → dessin resserré, valeurs écrites sous
la courbe ; l'extrait de programme du mBot2 qui se repliait (commentaires raccourcis, bulles de réponse courtes) ;
la flèche du robot posée sur son corps → devant lui quand il avance, derrière quand il recule ; l'étiquette du dé
rognée quand il se soulève → fixe ; la vue de face du dé trop contrastée (elle soufflait la réponse) → ombre légère,
même bord.

## Non vérifié

Un vrai téléphone, une tablette, Safari ; un lecteur d'écran ; la durée en classe ; un élève. Sur le vrai robot, la
mesure suivante arrête le robot environ 2 cm plus loin : c'est écrit dans la correction, pas mesuré.
