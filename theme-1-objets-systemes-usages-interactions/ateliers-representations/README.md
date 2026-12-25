# Les ateliers des représentations

Une représentation technique par atelier, des exercices en spirale de la 5e à la 3e quand le référentiel le permet, un QCM de 30 questions, une synthèse élève (deux pages A4) et une synthèse professeur. Les cahiers de niveau (`cahiers/`) rassemblent tous les ateliers d'un niveau. Certains exercices sont aussi insérés dans les séquences des codes qu'ils servent : la sauvegarde est la même partout.

| Atelier | Niveaux | Codes | Exercices |
|---|---|---|---|
| [Le besoin](besoin-bete-a-cornes/README.md) — Besoin | 5e, 4e, 3e | 3e_C3.1, 4e_C1.3, 4e_C3.1, 5e_C3.3 | 10 |
| [Le diagramme des interacteurs extérieurs](interacteurs-pieuvre/README.md) — Interacteurs | 5e, 4e | 4e_C2.2, 5e_C2.1, 5e_C2.2 | 7 |
| [Le diagramme des exigences](exigences-sysml/README.md) — Exigences | 4e, 3e | 3e_C3.3, 4e_C2.2, 4e_C8.3 | 6 |
| [Le diagramme de cas d'utilisation](cas-utilisation-sysml/README.md) — Cas d'utilisation | 5e, 4e, 3e | 3e_C2.1, 4e_C2.1, 5e_C2.1 | 7 |
| [Le croquis](croquis/README.md) — Croquis | 4e, 3e | 3e_C7.2, 4e_C2.1, 4e_C7.2 | 6 |
| [Des fonctions aux solutions techniques](fast/README.md) — FAST | 5e, 4e, 3e | 3e_C7.2, 4e_C4.4, 4e_C7.2, 5e_C1.2, 5e_C4.1 | 7 |
| [La carte mentale](carte-mentale/README.md) — Carte mentale | 5e, 4e, 3e | 3e_C1.3, 4e_C1.2, 5e_C1.4 | 6 |

Fabrication : `_generation/` (lire `CONSIGNES_REDACTION.md` avant d'écrire un atelier). Assembler : `build.py`, `build_qcm.py`, `incrustations.py` ; tester : `banc_ateliers.py`, `banc_rappels_cdc.py` ; gouvernance : `gouvernance.py`.

Après un changement des étiquettes (`reserve_choix.css`, `reserve_cdc_dock.css`, `reserve_choix.js`) : `build.py` pour les ateliers, puis `reserve_choix.py --poser` pour les séquences qui portent le bloc, et `--verifier`. Dans un banc, un tableau à étiquettes se remplit par le geste de l'élève (`geste_menu.choisir` : la case, puis l'étiquette), jamais par une valeur posée par script.
