# 4e_C4.1 — Jardin — abaque indicatif des procédés (29/12/2026)

## Avant / après / pourquoi

L'abaque de l'aide 1 affirmait qu'une plaque plate se découpe au laser quelle que soit la quantité et présentait ses zones comme des choix déterministes. Or le procédé dépend aussi de la matière, de l'épaisseur, des capacités machine, de la géométrie exacte et des coûts ; un bord brun n'est qu'un indice possible et non un signe universel. Le dessin conserve ses zones et exemples de quantités, ajoute leurs limites, remplace les formulations absolues par des repères indicatifs. Le matériau et l'épaisseur compatibles sont requis, les coûts comptent et les indices sont à confronter à la pièce. Les deux aides existantes et l'alt sont harmonisés ; les formulations des questions, barèmes, réponses attendues et corrections restent inchangés.

[Trotec, documentation officielle de découpe des métaux](https://www.troteclaser.com/en/resources/faqs/laser-processing-metal) : compatibilité liée notamment au matériau, à l'épaisseur et à la qualité de coupe. [Protolabs, comparaison des coûts injection / impression 3D](https://www.protolabs.com/en-gb/resources/design-tips/comparing-cost-between-injection-moulding-and-3d-printing/) : coûts dépendant notamment de la quantité, du matériau et de la géométrie. Ces sources de fabricants documentent les limites du modèle sans transformer les zones pédagogiques en seuils industriels.

## Contrôles effectués

- Base main `52e71818a25e693c080213c354521ca714ea0a18`, blobs d'origine HTML `f73bac9d37a0ef1fe8c9c7dd271f9ac190fc7d39`, SVG `c9168811fcf237787515f5ad0ecc692efc9eb0e3`, sources `01c0e7c8e491808e20cc9834c3a96ac8902ddc48`. XML bien formé avant et après.
- 28 éléments script strictement identiques, 21 scripts JavaScript contrôlés `node --check` sans erreur ; 7 scripts externes ou blocs JSON non concernés. 523 ID, 282 noms, 378 valeurs et 7 attributs `data-check` inchangés ; tous les liens, images et ressources inchangés ; tous les fieldsets, textareas, labels et volets de correction identiques.
- SVG d'origine et corrigé exportés par Inkscape avec dimensions identiques ; comparatif réel inspecté. Aucun QCM, barème, correction, voix, film, programme ou prototype modifié. Contrôles Chrome/CI/Pages après intégration à réaliser ; navigateur Chromium local indisponible.

Note intégration : nouveau fichier de lecture abaque_procedes_jardin_lecture_premium.svg ; ancienne URL et SVG d’origine strictement conservés, seul le lien de la séquence a changé.
