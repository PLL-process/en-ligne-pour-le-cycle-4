---
name: "manim-film-pedagogique"
description: "Film 2D d'explication (schéma qui s'anime, objet dessiné à plat, pastilles numérotées) avec Manim Community, en Python, rendu en une commande, voix Piper posée par ffmpeg. À essayer quand un film 2D doit être net et sobre ; pas pour un objet en volume (Blender) ni une chaîne lue dans une page (lecteur pas à pas)."
---

# Manim : un film 2D d'explication, en Python

Ajouté le 20/12/2026. Pascal : « cherche et installe quelques choses qui donneraient de meilleurs résultats », « puis
essaie de refaire un film existant », « dans les GitHub également fais tes recherches et installations ».

**Pourquoi Manim.** Manim Community (MIT) est le moteur des vidéos d'explication mathématique de 3Blue1Brown, entretenu
par sa communauté. Tout s'écrit en Python (comme nos générateurs), le rendu se fait en une commande, sans navigateur
(Remotion en demande un) ni carte graphique (Blender en demande une pour Cycles). Il dessine en vecteurs : traits nets,
textes nets à toute taille.

**Ce qu'il ne remplace pas.** Le film en 3D de Blender reste plus riche pour montrer un **objet réel** (matières,
lumière, volume) : comparé le 20/12/2026 sur le lampadaire, le film Blender l'emporte pour « voir l'objet » ; le film
Manim est plus sobre et plus lisible pour « comprendre le fonctionnement ». Choisir selon ce que le film doit faire
comprendre.

| Besoin | Outil |
|---|---|
| un objet en volume, réaliste | `blender-visualisation-pedagogique` |
| un schéma, un fonctionnement, des pastilles, en 2D | **ce skill**, ou `remotion-film-pedagogique` (TypeScript) |
| une chaîne lue dans la page | le lecteur pas à pas du site, pas de film |

**L'esthétique** est celle de `remotion-film-pedagogique/esthetique.md` (un sujet par image, 2 à 6 mots lisibles le
double du temps de lecture, fonds unis, couleurs du site, mouvements doux sans rebond, dernière image complète tenue
1,5 s) : la planche de 12 points s'y applique telle quelle.

## Installer (testé le 20/12/2026, session cloud Ubuntu 24.04)

```bash
apt-get update && apt-get install -y libpango1.0-dev libcairo2-dev pkg-config   # sinon manimpango ne se construit pas
pip install --break-system-packages manim                                       # Manim Community 0.22.1
python3 -c "import manim; print(manim.__version__)"
```

Pas besoin de LaTeX si l'on n'écrit que du texte (`Text`) ; `MathTex` en demande un. Sur le PC de Pascal (Windows) :
`pip install manim` suffit en général (les bibliothèques y sont fournies) ; non essayé.

Pour l'agent, les règles détaillées de Manim (scènes, animations, texte, couleurs, caméra, 3D) : le skill
`manimce-best-practices` de `github.com/adithya-s-k/manim_skill` (MIT, 1 200 étoiles), à installer sur le poste par
`npx skills add adithya-s-k/manim_skill/skills/manimce-best-practices`. Lu le 20/12/2026 (`SKILL.md`, `rules/timing.md`,
`rules/text.md`) ; rien n'en est recopié ici.

## La recette

`exemple_lampadaire.py` (ce dossier) : « Le lampadaire, du jour à la nuit » (5e_C4.1) refait en 2D, 26 s, avec la
voix existante.

```bash
manim -qh --fps 30 -r 1440,1014 exemple_lampadaire.py Lampadaire      # 26 s rendues en moins de 3 min, 2 cœurs
# la voix (Piper, déjà dans Audio/) posée aux instants DEBUT_PHRASES du script :
ffmpeg -i media/videos/exemple_lampadaire/1014p30/Lampadaire.mp4 \
  -i film_lampadaire_phrase1.mp3 -i film_lampadaire_phrase2.mp3 -i film_lampadaire_phrase3.mp3 -i film_lampadaire_phrase4.mp3 \
  -filter_complex "[1]adelay=400|400[a1];[2]adelay=5600|5600[a2];[3]adelay=11600|11600[a3];[4]adelay=17000|17000[a4];[a1][a2][a3][a4]amix=inputs=4:normalize=0,apad[a]" \
  -map 0:v -map "[a]" -shortest -c:v libx264 -preset veryfast -crf 23 -pix_fmt yuv420p -vf scale=960:676 \
  -c:a aac -b:a 96k -movflags +faststart film.mp4
```

Ce qu'il faut savoir :
- **Le cadre** : fixer `config.frame_height` ET `config.frame_width` au rapport des pixels (`-r 1440,1014` →
  largeur = 8 × 1440 / 1014). Sans `-r`, Manim rend en 16:9 et coupe le haut et le bas.
- **Les couleurs** : celles de `_outils/jetons/palette.json`, écrites en tête du script.
- **La police** : `Inter` (installée dans la session) ; vérifier `fc-list | grep Inter` sur la machine qui rend.
- **Les mouvements** : `rate_functions.ease_out_expo` pour une arrivée, `linear` pour un flux (lumière, énergie),
  jamais `ease_out_bounce` ni `ease_out_back` (rebond : interdit par l'esthétique).
- **Les sous-titres** : une bande unie en bas, 2 à 6 mots, remplacés d'un coup (pas de fondu qui remonte).
- **Les pastilles** : rayon 0,3, chiffre 26 ; plus petites, elles sont illisibles à 390 px (vu au premier essai).
- **Un objet ajouté plus tard passe devant** : `bring_to_back` pour le fond de nuit, le cône de lumière, le passant.

## Dans la page

Comme pour tout film (`remotion-film-pedagogique`, « Dans la page et au dépôt ») : `<video controls playsinline
preload="none" poster>`, jamais `loop` ni `autoplay` (n°175), dernière image complète (n°176), légende numérotée dans
la page (n°119, n°178), ligne dans `SOURCES_MEDIAS.md` (script, version de Manim, voix Piper).

**Non vérifié** : un film Manim en classe ; le rendu sur le PC de Pascal.

## Outils communs (chantier « animations uniformes », 20/12/2026)

- `_outils/film_narre/narrer.py` : pose les phrases Piper sur un film (`--fixe` pour un rendu Manim ; sinon ralenti
  avec interpolation et dernière image d'origine tenue, n°176), écrit `.mp4`, `.webm`, `.fr.vtt`.
- **Retiré le 24/12/2026** : le film « pièce par pièce » d'un objet 3D (`_outils/film_2d/`). Un film montre l'objet qui marche : skill
  `film-3d-comment-ca-marche` (clé de voûte n°397).
- Exemples de films 2D dessinés : `5e_C4.1/_generation/film_lampadaire_2d/`, `4e_C4.1/_generation/film_jardin_2d/`,
  `3e_C4.3/_generation/film_station_2d/`, `5e_C1.2/_generation/films_freins_2d/` (trois scènes, une classe par frein).
- Suivi et recette : `docs/chantiers/SUIVI_ANIMATIONS_UNIFORMES.md`.
