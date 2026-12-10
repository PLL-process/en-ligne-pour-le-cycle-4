---
name: moins-lire-voir-entendre
description: Appliquer à une séquence du dépôt en-ligne-pour-le-cycle-4, en une passe, la clé de voûte n°378 « Moins à lire, plus à voir et à entendre » (en essai) et ses règles n°377 (150 mots par écran, 1 200 par séance), n°379 (une consigne s'écoute), n°380 (l'écran montre ce dont il parle) et n°381 (une couleur dit la même chose partout) — mesurer, alléger, montrer, donner la voix, harmoniser, vérifier, livrer, et tenir `docs/chantiers/SUIVI_CLE_378.md`. À utiliser pour chaque vague de la mise en œuvre décidée par Pascal le 05/12/2026 (« pour tous les thèmes et pour toutes les séquences »), et sur toute séquence neuve.
---

# Moins à lire, plus à voir et à entendre — la passe par séquence

Décision de Pascal du 05/12/2026, sur l'audit premium : ses élèves lisent mal, même en 3e (à l'entrée en 6e, 128 mots
lus par minute en moyenne, 38,9 % d'élèves fragiles ou à besoins — DEPP, note 2026-31). La mise en œuvre est
« impérativement » pour les trois thèmes et toutes les séquences, vague après vague.
Les règles d'or du journal priment toujours sur ce skill ; le fond ne bouge jamais (corrections exhaustives, contexte et
schéma sous les yeux, lexique, sigles expliqués).

## 0. Avant la passe

- `main` du jour ; une branche par séquence, avec le motif du thème (`fable/theme-N/cle378-<lot>`) : elle se fusionne
  seule au vert (n°5 amendée).
- Lire la ligne de la séquence dans `docs/chantiers/SUIVI_CLE_378.md` (`python3 _outils/suivi_cle_378.py` la recalcule).
- Ouvrir la page en mode mission à 390 px et lire chaque écran comme un élève de 5e qui lit mal.

## 1. Mesurer (avant)

```bash
python3 _outils/audit_densite_lecture.py <page> --blocs 12     # mots par séance, minutes, blocs lourds, blocs muets
python3 _outils/controle_voix_consignes.py <page> --detail     # consignes, boutons 🔊, voix du navigateur
python3 _outils/controle_jetons_couleurs.py <page>             # écarts de palette
node _outils/mesurer_charge.mjs <page>                         # la mesure de Chromium, qui fait foi par séance
```

## 2. Alléger (n°377) — skill `densite-lecture`

Dans cet ordre : retirer le superflu (anecdote, répétition, phrase d'ambiance) → replier ce qui n'est pas utile à la
première lecture (aide, rappel, approfondissement : `replier_fiches_activite.py`, `replier_captures.py`,
`replier_bonus.py`) → remplacer une description par une image (étape 3) → couper un écran trop long → réécrire
(`texte-clair-et-aere`). Une séance qui annonce plus de 55 minutes ne passe pas sous 1 200 mots en repliant : elle se
découpe (n°23) — sur la carte blanche du 05/12/2026, le découpage est décidé dans la passe et écrit au journal.

## 3. Montrer (n°380) — skill `un-visuel-par-ecran`

Chaque bloc « ⚠ aucun visuel » est jugé : écran de réflexion (rien à faire), schéma du bloc d'avant visible dans le même
écran (rien à faire), ou visuel à poser. Le visuel **remplace** du texte. Mots posés sur l'image ; pastilles numérotées
avec leur légende dans le même écran (n°375).

## 4. Donner la voix (n°379) — skill `voix-consignes`

Un bouton 🔊 par consigne, posé dans l'élément de la consigne :
`<button type="button" class="voix-consigne" data-voix="voix/<id>">🔊 Écouter</button>` ; fichiers `voix/<id>.opus` et
`voix/<id>.mp3` à côté de la page, générés par Piper (`fr_FR-siwis-medium`). Le texte reste affiché ; jamais de lecture
au chargement ; la synthèse du navigateur seulement en secours. Les prises nouvelles sont marquées « à écouter » dans
`voix.json` jusqu'à l'écoute de Pascal.

## 5. Harmoniser (n°381) — skill `identite-visuelle-commune`

Les valeurs de `_outils/jetons/palette.json` ; une page engendrée se corrige dans son générateur (n°283).

## 6. Vérifier (après)

- Les mêmes mesures qu'au § 1 : le tableau avant / après va dans l'entrée du journal et dans la PR.
- Les bancs de la séquence, `controle_squelette.mjs`, `controle_page_ouverte.mjs`, `eleve_qui_ne_lit_pas.py`,
  `controle_mode_mission.py`, `audit_aeration.py --strict` sur la page.
- `revue-ecran-trois-tours` en mode mission à 390 et 1 280 px (captures regardées), puis `verifier-avant-de-dire-fini`.

## 7. Livrer

- Entrée au journal : « ## <date> — <lot> : moins à lire, plus à voir et à entendre (n°378) » avec Vérifié / Non
  exécuté / Touché (n°302).
- `python3 _outils/suivi_cle_378.py --ecrire` : la ligne de la séquence passe à « fait » avec ses chiffres.
- PR par `livraison-depot-cycle4` ; après la fusion, l'accès rapide de l'index (consigne permanente du 21/11/2026).

## Ordre des vagues (décidé le 05/12/2026)

1. Les séances au-delà de 1 200 mots, de la plus lourde à la plus légère (le tableau de suivi les range).
2. Puis les séquences restantes, thème par thème, une séquence par PR.
3. La voix suit l'allègement dans la même PR quand Piper est disponible dans la session ; sinon la séquence reste
   « voix à faire » dans le suivi, et la voix se fait par lot sur le PC de Pascal.

**Avant la PR** (audit du 10/12/2026) : les contrôles du site que toute vague rejoue — tableau « Les contrôles du site qu'une vague ou une page neuve rejoue » du skill `controle-qualite-lot` (`verif_regles_audit.py` pour les n°23 et n°54, `controle_mode_mission.py`, `hors_ligne/poser.py --verifier --tout`, `controle_contraste_liens.mjs`, `controle_code_colore.mjs`, `controle_hierarchie.py`…) ; « règles d'or : vertes » ne s'écrit au journal qu'après `verif_regles_audit.py` (n°299).
