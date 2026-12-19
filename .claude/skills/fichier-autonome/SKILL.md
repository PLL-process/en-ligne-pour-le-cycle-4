---
name: fichier-autonome
description: Emballer une séquence du dépôt en-ligne-pour-le-cycle-4 dans UN seul fichier HTML qui s'ouvre sans Internet ni dossier (clé USB, ENT, tablette, courriel) avec `_outils/fichier_autonome/empaqueter.py`, puis le vérifier en l'ouvrant seul, réseau coupé, avec `banc.py`. À utiliser quand Pascal demande « la version hors ligne », « autonome », « portable » ou « un seul fichier » d'une séquence, avant de lui remettre un tel fichier, et après toute correction de la page dont il vient. Pas pour garder le site hors ligne (skill `site-hors-ligne`).
---

# Le fichier autonome — une séquence dans un seul fichier

Né le 19/12/2026. Pascal reçoit `5e_C4.1-C4.8_Lampadaire_Intelligent_ULTRA_PREMIUM_OFFLINE.html` (14 Mo), fabriqué par un
emballage écrit pour cette seule page, et demande : « Qu'en penses-tu ? », puis « Fais-en des skills et étends aux autres
fichiers ». Ouvert seul, réseau coupé : l'image du lampadaire manquait au téléphone, et le fichier Packet Tracer se
téléchargeait sous le nom « download ». L'emballage est devenu un outil commun, avec un banc qui ouvre le fichier comme
l'élève. Mode d'emploi technique en tête de `_outils/fichier_autonome/empaqueter.py`.

## Trois façons de lire sans réseau — ne pas les confondre

| Besoin | Ce qu'on utilise | Ce que reçoit l'élève |
|---|---|---|
| L'élève a ouvert la séquence en classe et la rouvre chez lui | le site se garde (n°384, skill `site-hors-ligne`) | rien : la page gardée par le navigateur |
| Toute la classe travaille sans réseau, sur les postes | le kit : le dossier du site sur une clé ou un partage | le dossier entier |
| **Une** séquence à remettre : ENT, courriel, tablette, clé | **le fichier autonome** (ce skill) | **un** fichier `.html` de 1 à 11 Mo (médiane : 4,5 Mo) |

## Les quatre gestes

1. **Emballer** — la page publiée est la source :
   `python3 _outils/fichier_autonome/empaqueter.py <page.html> [--sortie DOSSIER] [--nom NOM.html] [--avec PAGE.html]`
   (`--tout` : les 60 séquences, 5 s). Sortie 1 = un chemin relatif mène à un fichier absent : c'est la **page** qui
   est à corriger.
2. **Ouvrir seul, réseau coupé** — `python3 _outils/fichier_autonome/banc.py <fichier> --source <page.html>` : dossier
   vide, 390 puis 1 280 px, chaque onglet et chaque volet ouverts, le premier 🔊, le film, la vue 3D, chaque
   téléchargement. **Un fichier emballé n'est pas un fichier vérifié.**
3. **Jouer les bancs du lot sur le fichier** quand ils acceptent une page en argument
   (`python3 tests_smart_city_lab.py <fichier>` pour le lampadaire) : ce qui marche dans la page doit marcher dedans.
4. **Remettre** le fichier à Pascal (il ne se verse pas au dépôt), avec trois lignes : son poids, ce qui demande encore
   Internet, ce qui n'a pas été vérifié (Firefox, Safari, vraie tablette).

Un lot qui a un nom de fichier convenu ou une page à joindre garde un petit script à lui, qui appelle l'outil commun
(modèle : `5e_C4.1/fabriquer_smart_city_hors_ligne.py`, une quinzaine de lignes utiles).

## Ce qui entre dans le fichier, ce qui n'y entre pas

- **Entre** : images (dont `srcset`), schémas, sons, film (MP4 seul), sous-titres, feuilles de style et scripts liés,
  fichiers à télécharger (`.pkt`, `.csv`…), la page d'un cadre, et les sons dont un script construit le nom (voix des
  consignes, voix des animations : une table en tête du fichier, l'adresse `.ogg` mène au MP3).
- **Se télécharge depuis le fichier** (lien marqué ⬇) : le QCM, le lexique, les pages de `--avec`. Un navigateur
  refuse d'ouvrir une page `data:` dans un onglet : elle se télécharge, puis s'ouvre.
- **N'entre pas** : les autres pages du site (adresse du site publié, donc Internet), Vittascience, Pix.
- Le travail de l'élève reste dans le navigateur de l'appareil : pour changer d'appareil, l'export de la page s'il en
  a un.

## Ce qu'on ne fait pas

- **Verser le fichier au dépôt** : `_sortie/` est ignoré par git ; les 60 fichiers pèsent 300 Mo.
- **Corriger le fichier à la main** : on corrige la page, on refabrique, on rejoue le banc.
- **Écrire un emballage par page**, avec des remplacements de texte « à l'identique » dans les scripts de la page : le
  premier s'est tu le jour où la page a changé. L'outil commun passe par les attributs et par une table.
- **Annoncer « marche hors ligne » sur la foi de l'emballage** : seule l'ouverture dans un dossier vide le dit.
- **Promettre le téléphone** : le banc émule 390 px tactile dans Chromium ; aucun appareil réel n'est essayé.

## Pièges mesurés le 19/12/2026

- **`srcset`** : une image par largeur d'écran ne se voit qu'à 390 px. Un banc joué au seul format bureau ne la voit pas.
- **`<a href="x.pkt" download>`** sans nom : une adresse `data:` n'a pas de nom de fichier, le navigateur écrit
  « download ». L'outil pose `download="x.pkt"`.
- **Un script réécrit l'adresse d'un lien** après le chargement (le bouton QCM dont la cible suit le travail fait) : le
  fichier reprend son contenu **au clic**. L'ancre (`#depart=court`) ne suit pas : le QCM s'ouvre à son début.
- **Une phrase dans un attribut `data-…`** (`data-pourquoi="…"`) n'est pas un chemin : la prendre pour tel fait tomber
  l'outil (« File name too long »). Un chemin est court, tient sur une ligne et finit par une extension.
- **Un chemin dans un commentaire HTML** (une photo « à décommenter ») n'est pas chargé : il n'est pas signalé.
- **Un film posé par un script à une étape d'animation** (`film.poster = …`, puis `film.innerHTML = '<source src=…>'`,
  Chengdu `5e_C1.1`) ne passe par aucun attribut de la page : la cale du fichier reprend aussi `poster`, `innerHTML` et
  `insertAdjacentHTML`. Un média qu'un script nomme autrement (un chemin calculé lettre par lettre) resterait dehors :
  le banc le dit (« appel hors du fichier »), il ne le devine pas.
- **Un cadre que le script remplit** (`labo.src = "Images/labo_x.html?pilote"`, les labos SimuLab de `3e_C7.7` et
  `4e_C9.1`) : la page du cadre est emballée elle aussi, et sa requête (`?pilote`) lui est rendue par `window.__FA_Q`.
- **Un onglet qui est un lien** (les quatre stations de `3e_C9.2`) mène à une autre page : le banc ne le clique pas.
- **Le lexique relié sept fois** n'est emballé qu'une fois : les liens passent par une table (`__FAL`), sinon 1 Mo de plus.
- **Banc** : ne jamais poser un état de départ par un script d'initialisation qui lit `localStorage` — pendant un
  rechargement, le stockage local de Chromium se vide une fois sur cinq. On pose l'état dans la page, puis on recharge.

## Vérifier l'outil lui-même

`python3 _outils/fichier_autonome/tests_fichier_autonome.py` : un petit site piégé (14 cas), emballé puis ouvert seul ;
il fabrique aussi un fichier cassé pour prouver que le banc le voit. À rejouer après tout changement de l'outil, et
`empaqueter.py --tout` puis `banc.py --dossier` avant d'annoncer que « toutes les séquences » s'emballent.
