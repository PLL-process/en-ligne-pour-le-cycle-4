---
name: un-visuel-par-ecran
description: Faire que chaque écran d'une page élève du dépôt en-ligne-pour-le-cycle-4 montre ce dont il parle, avec les mots posés sur l'image (règle d'or n°380, en essai, sous la clé de voûte n°378 « Moins à lire, plus à voir et à entendre »). Relever les écrans muets avec `_outils/audit_densite_lecture.py`, choisir le visuel (schéma, capture, photo, animation, objet 3D), poser les étiquettes. À utiliser en fin de rédaction d'un lot, dans une révision, et sur tout écran de plus de 60 mots qui ne montre rien.
---

# Un visuel par écran — l'élève regarde avant de lire

Le 05/12/2026, sur les 60 séquences, **82 % des blocs de 60 mots et plus ne montrent rien** (874 sur 1 061) : l'élève
lit une description de ce qu'il pourrait voir. Pour un élève qui lit mal, une image légendée fait le travail de dix
lignes, et elle reste sous les yeux quand il répond (n°331, n°375).
Les règles d'or du journal priment toujours sur ce skill.

## La règle (n°380, en essai)

> **L'écran montre ce dont il parle, et le mot est posé sur l'image.** Un écran qui décrit, explique ou questionne un
> objet, un montage, un programme, une interface ou une donnée le montre : schéma, capture, photo, animation, objet 3D,
> ou l'épinglé du contexte (n°375). Les noms des parties se lisent **sur** l'image, au bout d'un trait ; une pastille
> numérotée renvoie à une légende visible dans le même écran.

Pourquoi : principe multimédia (des mots et des images plutôt que des mots seuls) et contiguïté spatiale de Mayer
(le mot près de ce qu'il nomme, d = 0,82). Un écran de réflexion pure (bilan, « ce qui reste flou », auto-positionnement)
n'a pas besoin d'image : le relevé le signale, l'œil juge.

## 1. Relever les écrans muets

```bash
python3 _outils/audit_densite_lecture.py <page.html> --blocs 10   # « ⚠ aucun visuel (n°380) » bloc par bloc
python3 _outils/audit_densite_lecture.py --muet                   # le chiffre du site (dernière ligne : Bilan n°378)
```

Ce que l'outil compte comme visuel visible d'emblée : `<img>` (sauf `alt=""` ou 32 px et moins), `<svg>` d'au moins
64 unités de large ou `role="img"`, `<canvas>`, `<video>`, `<iframe>`, `<object>`, et le conteneur d'un visuel dessiné
par script (`schema`, `chaine`, `vpp`, `relais-anime`, `simulateur`, `objet3d`…). Un visuel replié ne compte pas : il
n'est pas sous les yeux. Il dit aussi si le bloc d'avant en a un (un schéma peut servir à deux écrans) : **à juger à
l'œil**, sur la page ouverte en mode mission à 390 px. Ce que le script ne voit pas : l'épinglé et le contexte que le
mode mission recopie (posés par script).

## 2. Choisir le visuel — le moins cher qui montre vraiment

| L'écran parle de… | Visuel | Outil |
|---|---|---|
| un objet réel (lampadaire, jardin, station, vélo-cargo) | photo réaliste ou vue 3D ; vue éclatée pour l'intérieur | Canva (autorisé par Pascal), `blender-visualisation-pedagogique`, `threejs-objet-3d-pedagogique`, `anatomy` (claude.ai) |
| une chaîne d'énergie ou d'information | schéma fonctionnel, horizontal, de gauche à droite (n°310, n°376) | `chaine-energie-fonctionnelle` |
| un programme en blocs | **capture réelle** de Vittascience, jamais un bloc dessiné (n°308) | capture |
| un geste dans un logiciel | capture de l'écran du geste (encart « échauffement ») | capture |
| un fonctionnement qui se déroule | animation pas à pas avec voix (lecteur commun) | `motion-design`, `remotion-film-pedagogique` |
| un mécanisme qui bouge pendant qu'un nombre change (une distance, une force, un angle), sur un objet que l'élève n'a pas sous la main | labo SimuLab : l'objet en perspective, piloté pas à pas par un essai prédit (prévoir, essayer, constater) ; au téléphone, le dessin se tait et la page écrit l'état juste dessous | `labo-simulab` (sonar `3e_C9.1`, casquette `3e_C7.7`, pince `4e_C9.1`) |
| des données, une mesure | graphique ou tableau lisible à 390 px | — |
| une représentation (bête à cornes, pieuvre, FAST) | le modèle exact de Pascal | `ateliers-representations-depot` |

Images v2 (n°1) : un document à lire, jamais un ornement ; SVG original ou image dont la provenance est écrite dans
`SOURCES_MEDIAS.md` (`licences-medias-education`). Schémas « premium » (préférence de Pascal) : entités qui ne se
touchent pas, simples, lisibles par un élève de 6e.

## 3. Poser les mots sur l'image

1. **L'étiquette touche ce qu'elle nomme**, au bout d'un trait court ; jamais une liste « 1. capteur, 2. pompe… » sous
   l'image quand l'étiquette peut se poser dessus.
2. Une **pastille numérotée** (film, éclaté chargé) a sa légende **dans le même écran** que l'image et que la question
   (n°375) ; le numéro de l'image et celui de la légende sont les mêmes partout (film, page, synthèse).
3. Texte du schéma d'au moins **13 px à l'écran à 390 px** (question 12 de `cadrage-cles-de-voute`).
4. La légende sous l'image dit **ce qu'il faut voir** (« la pompe ne démarre que si la terre est sèche »), en lignes
   aérées (`texte-clair-et-aere`), pas ce que l'image représente déjà.
5. Un visuel **remplace** du texte : retirer la description devenue inutile (`densite-lecture`, étape 3). Un visuel
   ajouté sans rien retirer alourdit l'écran.

## 4. Ne jamais

- Une image décorative, un fond d'écran, une illustration « pour faire joli » : elle détourne l'attention (cohérence).
- Une image qui donne la réponse à la question posée sur le même écran (n°341, n°348).
- Un schéma sous la question qu'il faut faire défiler pour lire (n°331, n°375).
- Un schéma montré à la première question d'une série et oublié aux suivantes (n°331, 23/12/2026) :
  `node _outils/controle_schema_chaque_question.mjs <page>`.
- Le schéma replié alors que la question en dépend.
- Un deuxième visuel animé pour ce qu'un banc, un établi, un film ou un objet 3D de la page montre déjà (n°208) :
  améliorer celui qui existe.

## 5. Livrer

- Le relevé avant / après de `audit_densite_lecture.py` (blocs muets de la page).
- La revue d'écran en trois tours (`revue-ecran-trois-tours`) en mode mission, à 390 et 1 280 px.
- `verifier-avant-de-dire-fini`.

## Sources

- R. E. Mayer, *Research-based principles for designing multimedia instruction* : principes multimédia et de
  contiguïté spatiale.
- DEPP, note d'information 2026-31 : fluence de lecture à l'entrée en 6e.

**Avant la PR** (audit du 10/12/2026) : les contrôles du site que toute vague rejoue — tableau « Les contrôles du site qu'une vague ou une page neuve rejoue » du skill `controle-qualite-lot` (`verif_regles_audit.py` pour les n°23 et n°54, `controle_mode_mission.py`, `hors_ligne/poser.py --verifier --tout`, `controle_contraste_liens.mjs`, `controle_code_colore.mjs`, `controle_hierarchie.py`…) ; « règles d'or : vertes » ne s'écrit au journal qu'après `verif_regles_audit.py` (n°299).
