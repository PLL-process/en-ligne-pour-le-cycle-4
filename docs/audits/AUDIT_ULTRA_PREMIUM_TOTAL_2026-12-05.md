# Audit « Ultra-premium total » (05/12/2026) — relu remarque par remarque

Audit écrit ailleurs (texte joint par Pascal, copié tel quel dans `AUDIT_ULTRA_PREMIUM_TOTAL_2026-12-05_source.md`).
Demande de Pascal : « Concrétise à cent pour cent cet audit. Pourquoi pas, si cela est impératif, créer un comportement
en ligne et hors ligne pour le site. » Puis : « carte blanche pour les fusions et les décisions ». Relu avec le skill
`relire-un-audit-externe` ; chaque décision ci-dessous est **prise sur la carte blanche du 05/12/2026** (skill
`session-autonome`) et se défait par une PR.

Statuts : ✅ confirmé (vrai aujourd'hui) · ♻️ déjà fait (le dépôt l'a, parfois autrement) · ❌ non reproduit ·
💡 idée jugée — **retenue** (faite, ou en vague avec son suivi) ou **écartée** (avec sa raison).

## Ce que cette session a fait

| Quoi | Où | État |
|---|---|---|
| Le site se garde : service worker, page de secours, manifeste, bandeau du réseau, bouton « garder la séquence » — **règle d'or n°384** | `sw.js`, `hors-ligne.html`, `manifeste.webmanifest`, `_outils/hors_ligne/`, 369 pages | PR `fable/en-ligne-hors-ligne` |
| Le presse-papier « dé sur socle » en 3D, avec la coupe | atelier CAO (4 TP) | PR `fable/theme-3/objet3d-presse-papier` |
| Les objets 3D qui restent, en vague | `docs/chantiers/SUIVI_AUDIT_ULTRA_PREMIUM.md` | suivi |

## Installé le 05/12/2026 au soir (Pascal : « Il faudrait installer ce que préconise l'audit », « Installe tout automatiquement »)

| Outil | Où | État | Ce qu'il en sort pour le site |
|---|---|---|---|
| Blender | PC de Pascal (5.1.1) ; session cloud (`pip install bpy`, 5.3) | déjà là | des modèles glTF et des films, par script |
| three.js | `_ressources-communes/objet3d/` (0.187.0, MIT) | déjà là ; option « coupe » ajoutée | la vue 3D commune |
| GSAP 3.15.1 | `_ressources-communes/gsap/gsap.min.js` (copie locale, licence Webflow à part) | **installé** | une chronologie d'animation, chargée en local (n°305) |
| Figma 126.12.8 | PC de Pascal (winget `Figma.Figma`) | **installé** | maquettes ; le système de design du site reste `palette.json` (n°381) |
| Rive 1.9 | PC de Pascal (MSIX officiel, signé Rive Inc.) | **installé** | à n'entrer dans une page que si son moteur tient en copie locale et en `file://` (à éprouver) ; sinon une vidéo exportée |
| Spline 0.20.52 | PC de Pascal (installeur officiel, SHA-512 conforme au manifeste de Spline ; non signé) | **installé** | des objets exportés en glTF, lus par la vue commune ; jamais une scène hébergée chez Spline |
| DaVinci Resolve | — | **à faire par Pascal** : Blackmagic exige un formulaire d'inscription (nom, courriel) que la session ne remplit pas | des vidéos (mp4) |
| Voix | Piper (`fr_FR-siwis-medium`, n°379) | déjà là | le connecteur « voix » du registre (ElevenLabs) gère des agents téléphoniques, pas une voix off : écarté |

Rive, Spline et Figma demandent un compte : Pascal s'y connecte lui-même. La règle qui tient : **un outil de
fabrication peut tout, une page ne charge rien du réseau** (n°305) — ce qui sort de ces outils entre dans le site
comme un fichier local.

## 1. Le diagnostic

| Remarque | Statut | Preuve |
|---|---|---|
| Visuels « majoritairement statiques ou générés (Canva / IA basique) » | ✅ en partie | Les **schémas** sont des SVG originaux (n°1 ; 108 SVG appelés par les pages), les interfaces des **captures réelles** (règle des captures Vittascience, oct. 2026). Les **photos d'ambiance** des synthèses (38) et des situations déclenchantes (27) sont bien des images IA Canva — **par choix de Pascal** (« Canva autorisé pour des images réalistes ») : gardé. |
| Peu ou pas d'animations, de 3D, de particules | ✅ en partie | 10 films (Blender, Remotion), 10 pages au lecteur pas à pas, 3 labos SimuLab, 2 vues éclatées (`lampadaire_en_pieces`, `station_en_pieces`), des flux animés sur 2 chaînes ; **un seul objet 3D** (le vélo-cargo, 5e_C3.1). La 3D est le vrai manque → vague (§ 4). |
| Pas de micro-interactions premium | ♻️ | Mode mission (barre d'étapes, étoiles, retours gradués n°14, n°339) ; skills `motion-design` et `review-animations` (Emil Kowalski). |
| Pas de modèles 3D photoréalistes | ✅ | Vrai. **Décision** : pas de photoréalisme — un modèle **simplifié aux couleurs du schéma** (n°120, skill `threejs-objet-3d-pedagogique`) : Pascal veut des visuels « simples et vulgarisés, lisibles par un élève de 6e ». Le photoréalisme reste aux photos. |
| Narration audio absente | ❌ | 9 dossiers `Audio/` de voix naturelles (Piper, `fr_FR-siwis-medium`) ; la n°379 câble la voix des consignes pour tout le site (05/12/2026). |

## 2. Adobe

| Remarque | Statut | Décision |
|---|---|---|
| Ne pas payer Adobe | 💡 **retenue** | Aucun abonnement. Le connecteur Adobe du compte n'entre pas dans la fabrique. |

## 3. La pile d'outils proposée

| Outil | Statut | Décision et raison |
|---|---|---|
| Blender | ♻️ | Skill `blender-visualisation-pedagogique` ; Blender tourne aussi **dans la session** (`pip install bpy`, 05/12/2026) : un modèle se fabrique par script, sans le PC de Pascal. |
| Three.js | ♻️ | Vue commune `_ressources-communes/objet3d/` (un script classique, hors ligne, `file://`). Une option **coupe** y est ajoutée (presse-papier). |
| React Three Fiber | 💡 écartée | Une chaîne React ne tient pas dans une page autonome hors ligne (n°305) ; three.js seul suffit. |
| Rive | 💡 écartée | Son moteur (WebAssembly) se charge à l'exécution, ce qu'une page ouverte en `file://` refuse (n°305), et ses animations se font dans un éditeur en ligne propriétaire : le dépôt ne pourrait plus les refaire par script. Les algorigrammes animés passent par le **lecteur pas à pas** (SVG + JavaScript du dépôt). |
| GSAP | 💡 écartée | Décision du 26/11/2026 : le lecteur pas à pas ne l'utilise pas ; CSS et JavaScript du dépôt suffisent, avec les principes de `motion-design` (timing, easing). Aucune bibliothèque de plus par page. |
| Spline | 💡 écartée | Scènes hébergées chez Spline, moteur distant : contraire à n°305. |
| Figma (design system) | ♻️ | Le système de design du site est `_outils/jetons/palette.json` (n°381) et le skill `identite-visuelle-commune`, mesurés sur toutes les pages. Figma resterait une copie à tenir à jour. |
| DaVinci Resolve | 💡 écartée | Les films se fabriquent **par script** (Blender, Remotion, Motion Canvas) : refaits en une commande quand le programme change. Un étalonnage à la main dans DaVinci ne se refait pas. |
| « Voice (connecteur) » | ♻️ | Piper, voix choisie par Pascal le 21/10/2026 ; jamais sa voix (refus d'octobre 2026). |
| Déploiement Vercel | 💡 écartée | GitHub Pages reste : gratuit, public, et la gouvernance du dépôt y est câblée (garde, fusion auto). |

## 4. Par familles de séquences

| Famille | Remarque | Statut | Décision |
|---|---|---|---|
| A. Jardin connecté | algorigramme animé | ♻️ | Lecteur pas à pas et algorigramme de `4e_C9.1` (quatre séances depuis #1122). |
| | banc d'essai 3D (humidité, pompe, hystérésis) | ♻️ / 💡 écartée | Le banc d'essai **2D** du jardin montre déjà l'hystérésis ; la 3D n'apprend rien de plus sur un seuil. |
| | vue 3D du jardin manipulable | 💡 retenue | **Vague** : objet 3D n°2 du suivi. |
| | bonus pince (simulation physique) | ♻️ | Labo SimuLab « La pince qui écrase » (05/12/2026). |
| B. mBot2 / Python | modèle 3D du mBot2 | 💡 retenue | **Vague** : objet 3D n°3. |
| | ultrason visualisé | ♻️ | Labo SimuLab du sonar (3e_C9.1). |
| | variables « boîtes qui se remplissent » | ♻️ | La « boîte étiquetée » de 5e_C9.1. |
| | exécution pas à pas du code | 💡 retenue | **Vague** transversale : un mode pas à pas dans l'éditeur Python commun (`_ressources-communes/editeur-python/`), la variable montrée à chaque ligne. |
| C. CAO / dé Onshape | vidéos premium des étapes | ♻️ | Captures réelles et guidage pas à pas des quatre TP (`atelier-cao/GUIDAGE_PAS_A_PAS.md`). |
| | modèle 3D interactif avec coupe | ✅ → **fait** | Le presse-papier « dé sur socle » en 3D, avec la coupe, en tête des TP (cette session). |
| | animation des proportions (nombre d'or) | ♻️ | `spirale_fibonacci.py` et les fiches maths / arts du TP 4e. |
| D. Algorigrammes | versions interactives | ♻️ | Lecteur pas à pas commun (`_outils/lecteur_pas_a_pas/`, décision du 25/10/2026) ; entraînement DNB interactif (3e_C6.2). |
| | chronomètre de l'entraînement DNB | 💡 écartée | L'élève qui lit mal (n°378) n'a pas besoin d'un compte à rebours pour s'entraîner ; le temps se travaille au brevet blanc. |
| E. Stations, lampadaires, bornes | un modèle 3D par objet central | 💡 retenue | **Vague** : lampadaire (session « Objets 3D » en cours), station, bornes de Hangzhou et de Pékin. |
| | chaînes avec particules | ♻️ | Flux animés (`animer_flux.py`, `controle_flux_animes.py`) ; à étendre dans la vague n°380. |
| | animations de pannes | ♻️ | Séquences C5 (pannes simulées, `_outils/panne.py`). |
| F. QCM | transitions entre questions | 💡 écartée | Principe de cohérence (Mayer) : un mouvement qui n'explique rien coûte de l'attention ; n°175 (rien ne bouge seul). |
| | retour visuel / **sonore** différencié | ♻️ / 💡 écartée | Le retour gradué existe (n°14, n°339). Le son : écarté — 25 postes dans une salle ; la seule voix est celle qu'on demande (n°379). |
| | mini-animation de l'objet à la bonne réponse | 💡 écartée | Même raison (cohérence) ; 72 QCM × 30 questions pour un gain d'apprentissage nul. |
| | mode mission renforcé (barre, badges) | ♻️ | Barre d'étapes, étoiles, compteurs (audits du 16/11 et du 05/12/2026). |

## 5. Le comportement en ligne / hors ligne

Pas dans l'audit : ajouté par Pascal (« si cela est impératif »). **Décision : oui.** Ce que le dépôt avait : des
pages qui ne chargent rien du réseau (n°305), et un « kit hors ligne » (une clé USB) dont la seconde étape n'avait
jamais été faite. Ce qui manquait : l'élève qui a ouvert sa séquence en classe ne la rouvrait pas chez lui sans
réseau. C'est la **règle d'or n°384** (voir le journal du 05/12/2026) : `sw.js`, `hors-ligne.html`, le bloc posé dans
les pages, le banc `_outils/hors_ligne/banc_hors_ligne.py` (32 cas).

## 6. Le plan de l'audit (§ 5 et § 8)

Remplacé par les vagues du dépôt : une séquence (ou un objet) par PR, dans l'ordre du suivi
`docs/chantiers/SUIVI_AUDIT_ULTRA_PREMIUM.md`, comme la n°378 (`SUIVI_CLE_378.md`).
