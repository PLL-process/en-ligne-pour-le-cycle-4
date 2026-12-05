---
name: densite-lecture
description: Mesurer et alléger la quantité de texte qu'un élève a sous les yeux, par écran et par séance (règle d'or n°377, en essai : 150 mots visibles par bloc, 600 par séance), sans rien retirer du fond. Mesure avec `_outils/audit_densite_lecture.py`. À utiliser en fin de rédaction d'un lot, dans l'audit hebdomadaire, et sur toute séance qui « fait trop de texte ».
---

# Densité de lecture — moins de texte d'un coup

Beaucoup d'élèves de Pascal lisent mal, même en 3e. Le skill `texte-clair-et-aere` règle la **forme** du texte
(phrases courtes, une idée par ligne). Celui-ci règle la **quantité** : combien de mots l'élève doit lire avant de
pouvoir agir. Mesure du 05/12/2026 sur les 60 séquences : 898 mots visibles par séance en médiane, 45 % des blocs
au-delà de 150 mots, alors que les phrases sont déjà courtes (8 mots en médiane).

Les règles d'or du journal priment toujours sur ce skill.

## 1. Mesurer

```bash
python3 _outils/audit_densite_lecture.py --muet                 # résumé des trois thèmes (audit hebdomadaire)
python3 _outils/audit_densite_lecture.py <page.html> --blocs 8  # une page : séances et blocs les plus lourds
python3 _outils/audit_densite_lecture.py <page.html> --strict   # code 1 au-delà des repères (lot pilote)
python3 _outils/banc_densite_lecture.py                         # le banc de l'outil
```

Le texte **visible** est ce que l'élève a sous les yeux sans rien ouvrir. Le texte **replié** (`<details>` fermés,
`[hidden]`, corrigés) est compté à part : il ne pèse pas sur la première lecture. Le code et les SVG ne comptent pas.
Un bloc (`section`, `.card`, `.exercice`) correspond à peu près à un écran du mode mission.

## 2. Repères (n°377, en essai)

| Unité | Repère | Alerte |
|---|---|---|
| Bloc ou écran de mission | ≤ 150 mots visibles | > 300 |
| Séance | ≤ 600 mots visibles | > 1 000 |
| Phrase | consigne ≤ 20 mots, explication ≤ 25 (`texte-clair-et-aere`) | — |

Ordre de grandeur : à l'entrée en 6e, un élève lit 128 mots par minute à voix haute en moyenne, et 38,9 % sont
« fragiles » ou « à besoins » (DEPP, septembre 2025). 900 mots, c'est 7 minutes de lecture pure pour un lecteur moyen.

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
