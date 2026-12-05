---
name: site-hors-ligne
description: Règle d'or n°384 du dépôt en-ligne-pour-le-cycle-4 — le site se garde hors ligne (service worker sw.js, page de secours, bloc « réseau » posé dans chaque page, bouton « garder la séquence »). À utiliser après toute régénération de pages, avant une PR qui touche sw.js, le bloc ou un générateur, et quand une page « ne s'ouvre pas sans réseau ».
---

# Le site se garde (n°384)

Né le 05/12/2026 (Pascal : « créer un comportement en ligne et hors ligne pour le site »). Mode d'emploi complet :
`_outils/hors_ligne/LISEZMOI.md`. Règles voisines : n°305 (une page ne charge rien du réseau), n°383 (fichiers
réservés), n°378 (pas un mot de plus que nécessaire).

## Les quatre gestes

1. **Après une régénération** (un générateur qui réécrit une page entière efface le bloc) :
   `python3 _outils/hors_ligne/poser.py --tout`. `make_index.py` et `build_tp.py` le reposent d'eux-mêmes.
2. **Avant une PR** : `python3 _outils/hors_ligne/poser.py --verifier --tout` (sortie 1 = une page sans bloc ou au bloc
   périmé, ou `fichiers.json` périmé).
3. **Après un changement de `sw.js`, du bloc ou de la page de secours** : `python3 _outils/hors_ligne/banc_hors_ligne.py
   --captures` (32 cas), puis regarder les captures (revue en trois tours).
4. **Pages tenues par une autre session** (`en_attente.txt`) : quand sa ligne de `CHANTIERS_EN_COURS.md` est « fini »,
   `poser.py --tout --avec-attente`, et retirer ses lignes du fichier.

## Ce qu'on ne fait pas

- **Changer le nom du cache `cycle4-pages`** : les séquences gardées par les élèves seraient perdues. On change
  `VERSION` dans `sw.js` (le navigateur prend le nouveau service worker), jamais le nom du cache.
- **Servir une page depuis la copie quand le réseau répond** : en ligne, l'élève lit la dernière version ; la copie ne
  sert qu'au-delà de 8 s ou sans réseau.
- **Écrire un chemin relatif dans `hors-ligne.html`** : elle est servie à la place de n'importe quelle page.
- **Ajouter du texte au bloc** : la mention 🌐 d'une activité dit déjà son repli ; le bloc ne pose que l'état du moment.
- **Poser le bloc à la main** : il se pose par `poser.py`, comme le mode mission.

## Pièges mesurés le 05/12/2026

- `goto` sans réseau peut être servi par le **cache HTTP** du navigateur (le service worker y passe) : la page est
  « fraîche », pas une copie ; le bandeau dit seulement « Pas de réseau ». `reload` revalide, et tombe sur la copie.
- Un **son** se demande par morceaux (`Range`) : une réponse 206 ne se met pas en cache ; on garde le fichier entier et
  on découpe le morceau dans la copie.
- Les voix dont la page **construit le nom** (`"Audio/pompe_etape" + n + ".mp3"`) ne se lisent pas dans le HTML : d'où
  `fichiers.json`, la liste des fichiers de chaque dossier.
- Un bandeau **collant** prenait un quart d'un écran de téléphone : il est en tête de page, pas collant.
