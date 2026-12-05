---
name: densite-lecture
description: Mesurer et alléger la quantité de texte qu'un élève a sous les yeux, écran par écran (règle d'or n°377, en essai : 150 mots visibles par écran du mode mission) et par séance (repère du 08/11/2026 : 1 200 mots, soit 9 min de lecture pure), sans rien retirer du fond — sous la clé de voûte n°378 « Moins à lire, plus à voir et à entendre ». Mesure avec `_outils/audit_densite_lecture.py` (mots, minutes, blocs sans visuel). À utiliser en fin de rédaction d'un lot, dans l'audit hebdomadaire, et sur toute séance qui « fait trop de texte ».
---

# Densité de lecture — moins de texte d'un coup

Beaucoup d'élèves de Pascal lisent mal, même en 3e. Le skill `texte-clair-et-aere` règle la **forme** du texte
(phrases courtes, une idée par ligne). Celui-ci règle la **quantité** : combien de mots l'élève doit lire avant de
pouvoir agir. Le repère par séance existe depuis le 08/11/2026 (skill `revision-sequence`, mesuré dans Chromium par
`_outils/mesurer_charge.mjs`) ; ce skill y ajoute la mesure **par écran**, statique et rapide. Mesure du 05/12/2026
sur les 60 séquences : 898 mots visibles par séance en médiane, 48 séances sur 175 au-delà de 1 200, 45 % des blocs
au-delà de 150 mots, alors que les phrases sont déjà courtes (8 mots en médiane).

Depuis le 05/12/2026 (après-midi), la n°377 se range sous la **clé de voûte n°378, « Moins à lire, plus à voir et à
entendre »** (en essai), avec la n°379 (une consigne s'écoute, skill `voix-consignes`), la n°380 (l'écran montre ce dont
il parle, skill `un-visuel-par-ecran`) et la n°381 (une couleur dit la même chose partout, skill
`identite-visuelle-commune`). La passe complète sur une séquence est le skill `moins-lire-voir-entendre` ; le suivi des
60 séquences, `docs/chantiers/SUIVI_CLE_378.md`.

Les règles d'or du journal priment toujours sur ce skill.

## 1. Mesurer

```bash
python3 _outils/audit_densite_lecture.py --muet                 # résumé des trois thèmes (audit hebdomadaire)
python3 _outils/audit_densite_lecture.py <page.html> --blocs 8  # une page : séances et blocs les plus lourds
python3 _outils/audit_densite_lecture.py <page.html> --strict   # code 1 au-delà des repères (lot pilote)
python3 _outils/banc_densite_lecture.py                         # le banc de l'outil
```

L'outil dit aussi, par séance, les **minutes de lecture pure** (mots ÷ 128) et, par bloc, les **visuels visibles**
(⚠ « aucun visuel (n°380) » pour un bloc de 60 mots et plus qui ne montre rien). Sa dernière ligne, « Bilan n°378 »,
est celle que garde l'audit hebdomadaire. Correction du 05/12/2026 : un panneau de séance se reconnaît aussi sur une
`section` et par `role="tabpanel"` (23 séquences comptaient une seule séance) ; départ recalculé : **904 mots visibles
par séance en médiane, 58 séances sur 195 au-delà de 1 200 mots, 82 % des blocs de 60 mots et plus sans visuel**.

Le texte **visible** est ce que l'élève a sous les yeux sans rien ouvrir. Le texte **replié** (`<details>` fermés,
`[hidden]`, corrigés) est compté à part : il ne pèse pas sur la première lecture. Le code et les SVG ne comptent pas.
Un bloc (`section`, `.card`, `.exercice`) correspond à peu près à un écran du mode mission.

**Ce que compte le repère par écran** (pilote du 05/12/2026 sur 4e_C9.1, séance 2) : le texte **propre** de l'écran —
consigne, question, propositions. Il ne compte ni le contexte que les règles d'or font répéter (situation et schéma sous
les yeux, n°331), ni la correction ouverte de l'écran « je retiens » (n°336) : les retirer pour tenir le repère
défairait ces règles. Dans le pilote, les écrans pesaient 292 mots en médiane, dont une grande part de ce contexte.
Tant qu'aucun outil ne fait cette part, le repère par écran reste une mesure en essai, lue écran par écran.

## 2. Repères

| Unité | Repère | Alerte |
|---|---|---|
| Écran de mission, texte propre (n°377, en essai) | ≤ 150 mots | > 300 |
| Séance (repère du 08/11/2026, `mesurer_charge.mjs`) | ≤ 1 200 mots visibles | — |
| Phrase | consigne ≤ 20 mots, explication ≤ 25 (`texte-clair-et-aere`) | — |

Ordre de grandeur : à l'entrée en 6e, un élève lit 128 mots par minute à voix haute en moyenne, et 38,9 % sont
« fragiles » ou « à besoins » (DEPP, septembre 2025). 1 200 mots, c'est 9 minutes de lecture pure pour un lecteur moyen.
Les deux outils ne comptent pas tout à fait pareil : `mesurer_charge.mjs` lit la page rendue à 390 px, celui-ci lit le
HTML ; pour une décision sur une séance, la mesure de Chromium fait foi.

## 3. Alléger, dans cet ordre

1. **Retirer le superflu** (principe de cohérence de Mayer, d = 0,86) : anecdote, répétition, phrase d'ambiance,
   commentaire sur la démarche (déjà interdit). Ce qui touche le fond pédagogique est proposé à Pascal, pas supprimé.
2. **Replier ce qui n'est pas utile à la première lecture** : aide, rappel, approfondissement, Bonus → `<details>`.
   Le corrigé reste exhaustif, simplement replié.
3. **Remplacer une description par une image légendée** (contiguïté spatiale, d = 0,82) : l'étiquette posée sur la
   partie qu'elle nomme. Skills de schémas du dépôt.
4. **Couper le bloc en deux écrans** (segmentation, d = 0,67) au-delà de 300 mots ou de deux consignes.
5. **Donner la voix** aux consignes longues (modalité) : skill `voix-consignes`.
6. **Réécrire** selon `texte-clair-et-aere` ; mot difficile → lexique (`lexique-sequence`).

Le pilote du 05/12/2026 a aussi montré la limite du repli : une séance qui annonce plus de 55 minutes d'activités
(n°23) ne passe pas sous 1 200 mots en repliant ; elle se découpe, et le découpage est une décision de Pascal.

## 4. Ne jamais

- Retirer une donnée dont dépend la réponse : situation, données et schéma restent dans le même écran que la question
  (n°331 et la règle du contexte dans la fenêtre).
- Retirer un mot du lexique, une correction, un sigle expliqué.
- Raccourcir en style télégraphique : un faible lecteur a besoin de phrases complètes.

## 5. Livrer

- Le tableau avant / après (mots visibles par séance et par bloc), sorti de l'outil.
- La revue d'écran en trois tours (`revue-ecran-trois-tours`), puis `verifier-avant-de-dire-fini`.

## Sources

- R. E. Mayer, *Research-based principles for designing multimedia instruction*.
- DEPP, note d'information 2026-31, fluence de lecture.
- Kandel et Moles (1958), adaptation française de l'indice de Flesch (repère seulement).
