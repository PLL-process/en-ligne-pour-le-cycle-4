# Rapport de tests — essais prédits et freins, thème 1 (05/12/2026)

Branche `fable/theme-1/essais-predits-audit-chatgpt`, partie de `main` (8235cc0, après #1097 et #1098). Chromium (Playwright),
axe-core 4.10.2. Moteur commun : `_outils/essai_predit/`, inchangé par ce lot.

## Pages du lot

| Page | Ce qui change | Où |
|---|---|---|
| `5e_C1.2` séquence des freins de Sainte-Luce | figure et fiche papier numérotées comme le film ; bouton « ⏸ Arrêt au premier contact » | `#freins-3d` |
| `5e_C1.1` séquence de l'air de Chengdu | Le tableau est bien trié… mais dit-il encore vrai ? | `#tri-essai`, avant « c) Au tableur » |
| `5e_C2.1` séquence de la station de Shenzhen | Même téléphone, même vélo… pourquoi reste-t-il verrouillé ? | `#essai-identifiant` |
| `4e_C2.1` séquence de la borne de Hangzhou | Deux bornes, la même attente (8 s, en temps réel) | `#essai-deux-bornes` |

## Ce qui a tourné

| Contrôle ou banc | Sortie | Périmètre |
|---|---|---|
| `python3 _outils/controle_essai_predit.py` | 0 | 416 pages lues, 12 avec le moteur (5 du thème 2, 4 du thème 3, les 3 de ce lot), le moteur à jour partout ; la page des freins n'en porte plus (posé sans essai, retiré) |
| `node _outils/essai_predit/banc_essai_predit.mjs <3 pages>` | 0 | 3 figures jouées à 1 280 et 390 px (mouvement réduit à 390), rechargement, impression, erreurs de console, plus petite lettre ≥ 10 px ; à Hangzhou, le banc appuie sur les boutons du dessin |
| film des freins, au navigateur : « Arrêt au premier contact » sur les patins et le tambour | — | le film s'arrête à 1,458 s (35 images sur 24 par seconde), la phrase s'affiche, « ▶ Reprendre le film » repart jusqu'à la fin ; aucune erreur de console |
| bancs n°311 des quatre séquences, lancés dans leur dossier | 0 | 34 / 34 chacun |
| `node _outils/controle_page_ouverte.mjs <4 pages> --axe` | 0 | L 0 · D 0 · B 0 · C 0 · A 0 · S 0 |
| `node _outils/controle_axe.mjs <page>` (une par une) | 0 | 4 pages, aucun défaut grave |
| `node _outils/controle_schemas.mjs <4 dossiers>` | 0 | 0 ✘ |
| `node _outils/mode_mission/banc_generique.mjs <4 pages>` | 0 | aucun refus |
| `python3 _outils/controle_mode_mission.py` | 0 | — |
| `node _outils/controle_contexte_fenetre.mjs <4 pages>` | 0 | mesure (n°375 en essai) |
| `python3 _outils/controle_consignes_a_la_ligne.py --strict <4 pages>` | 0 | — |
| `python3 _outils/audit_aeration.py --strict <4 pages>` | 0 | — |
| `python3 _outils/controle_liens.py`, `controle_medias.py`, `controle_mode_mission.py` | 0 | — |
| `python3 _outils/controle_mouvement.py theme-1-…` | 0 | M1 0, M2 0 |
| `python3 _outils/controle_sigles_expliques.py` | 1 | USB, DHCP, DNS au thème 2, **déjà sur `main`** |
| `python3 _outils/mesurer_temps_seances.py <4 dossiers>` | 0 | marges : +14, +46, +18, +44 min |

## Revue d'écran (trois tours)

Captures de chaque pas, à 390 et 1 280 px. Corrigé pendant le lot : la mémoire des essais perdue au rechargement à
Chengdu (la page ne sauvegarde que ses zones de texte → le moteur accepte un `textarea` caché, #1097) ; à Shenzhen, la
mémoire passe par un champ `.bac-champ` et l'état du cadenas, rogné, remonte ; deux consignes qui enchaînaient deux
actions (n°342), réécrites ; la version étayée (n°31) de chaque question écrite.

## Non vérifié

Un vrai téléphone, une tablette, Safari ; un lecteur d'écran ; la durée en classe ; un élève ; le film des freins sur
un poste du collège.
