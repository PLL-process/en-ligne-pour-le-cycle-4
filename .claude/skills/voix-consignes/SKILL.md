---
name: voix-consignes
description: Donner une voix off naturelle aux consignes d'une page élève (règle d'or n°379, en essai, sous la clé de voûte n°378 ; Piper, voix fr_FR-siwis-medium choisie par Pascal) — bouton 🔊 par consigne, audio pré-généré, hors ligne, texte gardé à l'écran ; mesure `_outils/controle_voix_consignes.py`. À utiliser pour les élèves qui lisent mal, en commençant par les écrans du mode mission ; jamais la voix de Pascal.
---

# Voix des consignes — lire pour l'élève qui lit mal

Une consigne qu'on peut écouter devient accessible sans rien retirer à la page. Le 05/12/2026, la voix naturelle
n'existe que dans trois pilotes (5e_C1.1, 5e_C3.1, 5e_C4.1) ; la synthèse du navigateur sert sur dix pages.
Les règles d'or du journal priment toujours sur ce skill.

## La règle (n°379, en essai depuis le 05/12/2026)

> **Une consigne s'écoute.** Chaque consigne d'une page élève porte un bouton 🔊 qui la lit avec la voix naturelle
> choisie par Pascal ; le texte reste affiché ; jamais de lecture au chargement ni de corrigé lu d'office ; la synthèse
> du navigateur n'est qu'un secours.

Mesure : `python3 _outils/controle_voix_consignes.py` (banc `tests_controle_voix_consignes.py`). Départ du 05/12/2026 :
**0 consigne sur 559 s'écoute** ; 9 pages ont une voix naturelle (films et animations) ; 1 page ne parle qu'avec la
synthèse du navigateur (`3e_C1.1`, Tsinghua) — c'est elle qui passe la première à Piper.

## Le bouton attendu (convention du 05/12/2026, celle que lit le contrôle)

```html
<button type="button" class="voix-consigne" data-voix="voix/<id>">🔊 Écouter</button>
```

Posé **dans** l'élément de la consigne (`.consigne`, `.consigne-grille`, `.verif-consigne`…) ; fichiers `voix/<id>.opus`
et `voix/<id>.mp3` à côté de la page ; `<id>` stable (`s2-a3-c1` : séance, activité, consigne). Le contrôle relève
V ✘ un bouton sans fichier, A ✘ un `<audio autoplay>`, N ⚠ une page qui ne parle qu'avec le navigateur.

## Déjà décidé

- Voix : Piper, modèle `fr_FR-siwis-medium`, choisie par Pascal le 21/10/2026. Jamais sa voix enregistrée ; la synthèse
  du navigateur seulement en secours.
- Modèle de script : `theme-1-…/5e/5e_C3.1/_generation/voix_velo_cargo/generer.py` — `phrases.json`, `voix.json`,
  `--verifier`, `--scene N`, Opus mono 32 kb/s + MP3 48 kb/s, volume normalisé à -16 LUFS.
- Piper (GPL-3) et le modèle ne vont jamais dans le dépôt ; attribution CC BY 4.0 dans `SOURCES_MEDIAS.md`.
- Toute nouvelle prise demande une écoute de Pascal avant d'être dite « validée à l'oreille ».

## Où mettre la voix, dans cet ordre

1. Les consignes des écrans du mode mission (une consigne = un fichier).
2. Les questions de QCM et leurs choix, en 5e d'abord.
3. Les mots du lexique.
4. Les synthèses élève.

Jamais : un corrigé lu d'office, une lecture automatique au chargement.

## Le lecteur

- Le texte reste affiché : la voix l'accompagne (les termes techniques se lisent mieux écrits, et l'élève règle le
  rythme — limite connue du principe de modalité).
- Un bouton « 🔊 Écouter » par consigne : lecture, pause, relecture ; vitesse ×1 et ×0,85.
- La phrase lue est surlignée (une piste par phrase : Piper ne donne pas l'horaire des mots).
- Clavier, `aria-label` explicite, état annoncé (`aria-live="polite"`), `prefers-reduced-motion` respecté.
- Hors ligne et en `file://` ; fichier absent → le bouton se cache, la page reste entière.
- Le texte dit est le texte affiché, mot pour mot ; une prononciation corrigée (sigle, mot technique) passe par un
  champ « dit » à part dans `phrases.json`, le texte affiché ne change pas.

## Démarche

1. Pilote sur une séquence qui a déjà une voix (5e_C3.1), avant toute vague.
2. Relever les consignes de la page, avec un identifiant stable par consigne, dans `phrases.json`.
3. Mutualiser : le script de génération (tiré de `generer.py`) dans `_outils/voix/`, le lecteur (JS + CSS) dans
   `_ressources-communes/voix-consignes/`, comme `code-colore`.
4. Générer sur le PC de Pascal, où Piper est installé.
5. Banc autonome (codes 0/1/2, n°299) : chaque bouton a son fichier, chaque fichier existe, l'empreinte du texte dit
   correspond encore à la consigne affichée, budget de poids par page.
6. Écoute par Pascal ; trace des prises validées dans `voix.json`.
7. `revue-ecran-trois-tours`, puis `livraison-depot-cycle4`.

## Pourquoi

- Principe de modalité (Mayer) : la voix plutôt que le texte, d = 1,00 — avec des limites, d'où le texte gardé.
- Wood et coll. (22 études) : la synthèse vocale aide la compréhension des élèves en difficulté de lecture,
  d = 0,35 (0,24 après correction du biais de publication).
- DEPP, septembre 2025 : 38,9 % des élèves entrent en 6e « fragiles » ou « à besoins » en fluence.
