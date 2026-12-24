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

**Au 20/12/2026 : 576 consignes sur 576 s'écoutent**, toutes validées par Pascal (« Les voix sont bonnes », 21/12, 6 h 06).
Le « dit » de chaque prise nouvelle s'écrit avec `_outils/voix_consignes/dire.py` (LED dit « lède » ; Packet Tracer dit
tel quel ; unités en toutes lettres ; sigles épelés).
**Une seconde de silence après chaque phrase** (Pascal, 23/12/2026, 17 h 42 : « en une seconde ce serait la référence ») :
`generer.py` la pose seul, du dernier son au premier son ; ni après une virgule, ni après le point d'une abréviation ou d'un
nombre. Les prises d'avant se refont quand leur consigne change. L'ordre : `extraire.py`, `dire.py`, relire le « dit », `generer.py`.

**Toute voix est une voix Piper (Pascal, 21/12/2026 : « Oui pour les prochains également »).** Un lecteur neuf — un
bouton « Écouter » d'exercice, un widget, un film — lit des fichiers produits par Piper ; `speechSynthesis` ne sert plus
qu'en secours, derrière un fichier. Une page qui ne parle qu'avec la synthèse du navigateur est un **refus N** du
contrôle (`--strict` sort 1).

## Le bouton attendu (convention du 05/12/2026, celle que lit le contrôle)

```html
<button type="button" class="voix-consigne" data-voix="voix/<id>">🔊 Écouter</button>
```

Posé **dans** l'élément de la consigne (`.consigne`, `.consigne-grille`, `.verif-consigne`…), juste **avant** elle quand
c'est une liste ou un tableau ; fichiers `voix/<id>.ogg` (Opus) et `voix/<id>.mp3` à côté de la page ; `<id>` = « c » +
10 caractères du SHA-1 du texte lu : une consigne qui change de texte change d'identifiant, sa voix ancienne ne peut
plus être jouée par erreur. Outillage : `_outils/voix_consignes/` (`extraire.py`, `generer.py`, `poser.py`). Le contrôle relève
V ✘ un bouton sans fichier, A ✘ un `<audio autoplay>`, N ✘ une page qui ne parle qu'avec le navigateur.

## En une commande, sur le poste de Pascal (05/12/2026)

```bash
python3 _outils/voix_consignes/generer.py --liste   # ce qui manque (sans Piper)
python3 _outils/voix_consignes/generer.py           # relève, produit ce qui manque, pose les boutons — tout le site
python3 _outils/voix_consignes/tests_voix_consignes.py
```

`extraire.py` tient `voix/consignes.json` à côté de chaque page (texte lu, « dit » prononcé, état de la prise) ;
`generer.py` fait dire par Piper chaque consigne sans fichier (modèle vérifié par son empreinte, réglages et chaîne
audio des animations) ; `poser.py` pose les boutons des seules consignes qui ont leur fichier, et le lecteur
(`lecteur.js`, `lecteur.css`) avant `</head>`. Une session cloud produit aussi la voix depuis le 10/12/2026 (5e_C4.1
et 5e_C5.1) : `pip install piper-tts`, puis le même modèle SIWIS medium redistribué par k2-fsa/sherpa-onnx sur GitHub
(`releases/download/tts-models/vits-piper-fr_FR-siwis-medium.tar.bz2`, empreinte b015076c… acceptée par
`voix.py`) — huggingface.co reste fermé. Essai du 05/12/2026 avec l'ancien modèle « fr-siwis-medium » publié sur GitHub (rhasspy/piper v0.0.2) :
la chaîne tourne de bout en bout, mais ce modèle n'a pas le tilde des voyelles nasales (« Missing phoneme ̃ ») — il
prononcerait mal « an », « on », « in » : **jamais pour une voix publiée**.

**Relire le « dit » avant la prise** (veille du 09/12/2026, idée du skill `accessibilite-dys` de
`brissonjo-sudo/Skills-accessibilite`, MIT, réécrite dans `relire_dit.py`) : une voix saute les pictogrammes (« coche ✔ »
devient « coche »), épelle « °C » ou « % », lit un sigle comme un mot (« LED »). `python3 _outils/voix_consignes/relire_dit.py
<pages>` relève P1 pictogramme, P2 unité ou symbole, P3 sigle, P4 abréviation, P5 parenthèse à juger ; `--proposer`
écrit un « dit » en toutes lettres pour les consignes encore à produire (jamais une prise faite, jamais un « dit »
déjà corrigé à la main) ; un sigle se décide à la main (« la DEL », ou « L E D »). Banc : `tests_relire_dit.py`.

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
4. Générer sur le PC de Pascal, ou en session cloud avec le modèle redistribué (voir plus haut).
5. Banc autonome (codes 0/1/2, n°299) : chaque bouton a son fichier, chaque fichier existe, l'empreinte du texte dit
   correspond encore à la consigne affichée, budget de poids par page.
6. Écoute par Pascal ; trace des prises validées dans `voix.json`.
7. `revue-ecran-trois-tours`, puis `livraison-depot-cycle4`.

## Pourquoi

- Principe de modalité (Mayer) : la voix plutôt que le texte, d = 1,00 — avec des limites, d'où le texte gardé.
- Wood et coll. (22 études) : la synthèse vocale aide la compréhension des élèves en difficulté de lecture,
  d = 0,35 (0,24 après correction du biais de publication).
- DEPP, septembre 2025 : 38,9 % des élèves entrent en 6e « fragiles » ou « à besoins » en fluence.

**Avant la PR** (audit du 10/12/2026) : les contrôles du site que toute vague rejoue — tableau « Les contrôles du site qu'une vague ou une page neuve rejoue » du skill `controle-qualite-lot` (`verif_regles_audit.py` pour les n°23 et n°54, `controle_mode_mission.py`, `hors_ligne/poser.py --verifier --tout`, `controle_contraste_liens.mjs`, `controle_code_colore.mjs`, `controle_hierarchie.py`…) ; « règles d'or : vertes » ne s'écrit au journal qu'après `verif_regles_audit.py` (n°299).
