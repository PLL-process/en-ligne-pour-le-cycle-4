# Uniformiser toutes les animations des séquences — suivi

Pascal, 20/12/2026, 9 h 44 : « Puis uniformiser toutes les animations des séquences ». Précisé (questionnaire) : **même
rythme et voix**, **même esthétique 2D**, **tout refaire en Manim** ; pour **les films vidéo, les animations pas à pas
et les objets 3D**. Pilote : le lampadaire 5e_C4.1 (film 3D narré ralenti ×1,3, film Manim 2D narré, numéros
touchables — #1348, #1351, #1352).

## Le patron commun (ce qui doit être pareil partout)

| | Film 3D (Blender) | Film 2D (Manim) | Animation pas à pas | Objet 3D (three.js) |
|---|---|---|---|---|
| Rythme | ralenti ×1,3 (fait, #1348) | rendu au rythme du pilote | durées d'étape ×1,3 | — |
| Voix | Piper siwis, une phrase par temps, sous-titres `.vtt` + piste intégrée | la même voix que le film 3D | déjà parlée (n°387, 20/20) | voix du film 2D qui l'accompagne |
| Esthétique 2D | — | planche du pilote (`remotion-film-pedagogique/esthetique.md`, palette `_outils/jetons/palette.json`, légende-bandeau en bas, pastilles blanches) | même palette, même bandeau, mêmes pastilles | — |
| Numéros | touchables (n°392, fait) | touchables (n°392) | légende numérotée sous l'écran | touchables (n°392, fait) |
| Lecture | pas de boucle ni d'autoplay (n°175), dernière image = affiche (n°176), bouton « ▶ Lancer avec le son (N s) » | idem | lecteur pas à pas | bouton « Tourner » |

## Décisions prises sur la carte blanche du 05/12/2026 (défaisables)

1. **Films « document d'observation »** (trois freins, 5e_C1.2) : ils étaient muets pour qu'une voix ne dise pas la
   réponse (n°177). Ils reçoivent une voix qui **dit où regarder sans nommer la réponse** (« Regarde ce qui frotte,
   et où »), écrite pour cela.
2. **Films joués sous une étape déjà parlée** (trois principes, 5e_C1.1) : la voix du film **remplace** celle de
   l'étape pendant le film (une seule voix à la fois) ; le texte de l'étape reste affiché.
3. **Objets 3D** : « refaire en Manim » = un **film 2D court, narré**, « pièce par pièce », posé dans le volet de
   l'objet, à côté de la vue qu'on fait tourner (la vue reste : on ne la remplace pas).
4bis. **Trois principes (5e_C1.1)** — refaits en films réalistes le 24/12/2026 (n°397), un extrait muet dans le lecteur : leur version 2D existe déjà — le schéma animé du lecteur pas à pas, dans le même cadre ; pas de film Manim en double (vague 6 lui donne l'esthétique commune).
4. **Animations pas à pas** : l'esthétique commune passe par une feuille commune du lecteur
   (`_outils/lecteur_pas_a_pas/lecteur.css`) quand c'est possible, sinon page par page ; les voix restent.

## Les vagues (une séquence par PR, dans cet ordre)

| Vague | Quoi | Pages | État |
|---|---|---|---|
| 0 | Pilote lampadaire | 5e_C4.1 | ✔ (#1348, #1351, #1352) |
| 1 | Jardin : film 3D narré + film Manim 2D | 4e_C4.1 (4e_C6.1 ne montre que l'affiche) | ✔ (#1354) — voix validées (#1358) ; film 3D remplacé par un film réaliste le 24/12/2026 (n°397) |
| 2 | Station : film 3D narré + film Manim 2D | 3e_C4.3, 3e_C5.1 | ✔ (#1355) — voix validées (#1358) ; film 3D remplacé par un film réaliste le 24/12/2026 (n°397) |
| 3 | Trois freins : voix « où regarder » + 3 films Manim | 5e_C1.2 | ✔ (branche `fable/animations-uniformes-vague3`) |
| 4 | Trois principes : voix (3 films narrés) ; leur 2D est le schéma animé du lecteur, restylé en vague 6 | 5e_C1.1 | ✔ (branche `fable/animations-uniformes-vague4`) |
| 5 | Objets 3D : un film Manim narré par objet (9) | 3e_C2.1, 4e_C2.1, 5e_C3.1, 3e_C4.3, 5e_C4.1 ×2, TP CAO 4e, 3e_C9.1, 4e_C9.1 | ✔ (branche `fable/animations-uniformes-vague5`) |
| 6 | Animations pas à pas : esthétique commune (20 animations, 12 pages) | voir `audit_animations_son.py` | ✔ (branche `fable/animations-uniformes-vague6`) : rythme ×1,3, cadre et bandeau communs |

Chaque prise de voix neuve reste « à écouter » jusqu'à l'écoute de Pascal (skill `voix-consignes`).

## Recette d'une vague « film » (éprouvée sur le jardin et la station)

1. Quatre phrases dans `<lot>/_generation/voix_film_<objet>/` (`animation.json`, `voix.json` copié d'un film voisin),
   sans verbe de fonction quand le film précède des questions sur les fonctions ; `voix.py` (Piper).
2. Film 3D narré : le rendu Blender d'origine (avant #1348) ralenti ×3,5 à ×3,8 avec `minterpolate`, les deux dernières
   images remplacées par la dernière image d'origine tenue ≈ 2 s (n°176, écart < 4) ; phrases posées par `adelay`.
3. Film 2D : un script Manim dans `<lot>/_generation/film_<objet>_2d/` sur la planche du lampadaire, rendu
   `-r 1440,1014 --fps 30`, mêmes instants de voix ; affiche = dernière image ; repères par `detecter.py` + planche.
4. Page : lecteur `controls` (le film parle), sources `_narre`, piste `.vtt` écrite dans la page, « ▶ Lancer avec le son
   (N secondes) », volet « 🎬 Le même film en 2D » sous la légende ; `film_reperes/poser.py` ; bancs mis à jour.
5. `SOURCES_MEDIAS.md`, `audit_animations_son.py` (le film source passe dans les « muets voulus »), journal.

## Bilan (20/12/2026)

Toutes les vagues sont faites. Chaque film du site parle (`audit_animations_son.py` : 59 films, « à voiser » 0) ; les
films des séquences ont leur version 2D (Manim) ou leur schéma animé ; chaque objet 3D a son film « pièce par pièce » ;
les numéros se touchent partout (n°392) ; les animations pas à pas ont le rythme des films (×1,3) et le cadre et le
bandeau des films 2D. Outils : `_outils/film_narre/narrer.py`, `_outils/film_2d/` (`piece_par_piece.py`, `objets.py`).
Un film neuf suit la recette ci-dessus ; un objet 3D neuf : `python3 _outils/film_2d/objets.py <figure-id>`.

**Depuis le 24/12/2026** : les films « pièce par pièce » ont quitté le site, avec `_outils/film_2d/`. Chaque objet 3D a son film réaliste
« Comment ça marche ? » (clé de voûte n°397, `_outils/film_3d/`, skill `film-3d-comment-ca-marche`).
