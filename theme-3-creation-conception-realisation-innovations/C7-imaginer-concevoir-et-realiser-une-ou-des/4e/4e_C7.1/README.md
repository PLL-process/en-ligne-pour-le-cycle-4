

## Harmonisation du 26 août 2026

Dispositifs communs du dépôt installés (billet d'entrée hors progression, mode essentiel,
tableau de bord, versions étayées, durées à la convention, carte de référentiel, sélecteur
de parcours agissant, barre de progression). Contrôle mécanisé : **5 manquements → 0**.

- **`tests_4e_C7.mjs`** — la suite du lot, rejouable : `node tests_4e_C7.mjs .` (41 tests).
- **`repartir_qcm.mjs`** — l'outil qui a redistribué les bonnes réponses du QCM. Ses 28
  bonnes réponses étaient **toutes en position B** : cliquer la deuxième proposition
  partout donnait 28/28. Elles sont désormais réparties 7 par position, selon une suite
  écrite en clair dans l'outil — reproductible, pas tirée au hasard.

Le QCM a été mis au standard depuis : **30 questions** (10 par code : `4e_C7.1`, `4e_C7.2`,
`4e_C7.3`), chaque proposition fausse réfutée, dix questions illustrées, aides et révision par
pièges. Depuis le 11/12/2026 (audit du 10/12), les dix questions `4e_C7.1` portent toutes sur
l'organisation du projet, et trois questions `4e_C7.2` sur l'ajout d'une fonction au FAST.
