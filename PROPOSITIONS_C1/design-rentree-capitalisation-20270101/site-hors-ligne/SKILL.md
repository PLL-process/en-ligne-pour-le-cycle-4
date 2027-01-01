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

## Garder une séance, pas tout (31/12/2026)

Une séquence lourde peut dépasser la place que le navigateur accorde. Cinq séquences de la rentrée se gardent donc
**séance par séance** (`_ressources-communes/hors-ligne/seances-v2.js`, `seances.json`). Pour une séquence neuve :

1. **Lister ce que la séance demande vraiment**, question par question : images, sons, sous-titres, simulateurs, et les
   fichiers à ouvrir (`.pkt`, `.sb3`, `.csv`, `.ods`, `.py`, `.ino`, `.fls`). Un corrigé n'entre pas dans le lot élève.
2. **Compter juste** : un fichier n'est « gardé » que si sa taille et son empreinte sont relues. S'il en manque un,
   l'écran le nomme. Une coupure ne détruit pas la copie d'avant.
3. **Cliquer le lien du fichier**, réseau coupé : le lien direct d'un `.pkt` gardé était annulé par Edge alors que ses
   octets étaient bien là. Il se sert depuis la copie, sous son vrai nom.
4. **Essayer dans un profil de navigateur à part**, serveur arrêté, jamais en coupant la connexion de Pascal.

| Verdict | Condition |
|---|---|
| 🟢 prêt | tout le parcours obligatoire joué sans réseau, fichiers ouverts |
| 🟠 à confirmer | liste faite, mais logiciel absent, site extérieur nécessaire ou essai non joué ; dire le secours |
| 🔴 non | une étape obligatoire inaccessible, ou une coche verte fausse |

**La copie peut disparaître.** D'après MDN (lu le 31/12/2026), le navigateur efface d'abord les sites les moins
récemment visités quand la place manque, et Safari peut effacer les données d'un site sans visite pendant sept jours
d'utilisation. Donc : garder la veille ou l'avant-veille, rouvrir pour vérifier, prévoir le fichier sur clé USB
(`fichier-autonome`). Source : developer.mozilla.org, « Storage quotas and eviction criteria ».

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

## Complément C1 proposé — calculer les empreintes à partir du candidat final (01/01/2027)

Avant le chantier design, si le contrôle D1 indique que les générateurs/manifestes et HTML divergent, isoler la cause, corriger la source autorisée contre un arbre exact ; **ne jamais lancer le poseur global en écriture pour faire disparaître un D1**. Le contrôle `poser.py --verifier` et le manifeste fractionné sont des preuves différentes.

Pour chaque PR : ① relever base/head et arbre récursif non tronqué ; ② lister chemins touchés et dépendances par séance ; ③ calculer taille en octets et empreinte Git blob depuis les fichiers finaux, après tous les ajustements ; ④ remplacer toutes les occurrences de ces fichiers dans `seances.json` et ajouter les dépendances obligatoires (CSS/JS communs, .pkt/.sb3, voix existantes) ; ⑤ comparer **toutes les entrées** à l'arbre final (path, taille, SHA) et le diff au périmètre autorisé. Une empreinte du fichier avant la dernière retouche du titre est déjà fausse.

Si un composant commun change, rechercher ses consommateurs même lorsqu'aucun HTML n'a changé ; les empreintes de ces séances changent nécessairement et leurs bancs sont rejoués. Si le composant est identique, aucune requalification fictive. Tester chaque lot concerné dans un profil de navigateur isolé : télécharger réellement, attendre le verdict, arrêter le serveur, désactiver réseau du contexte, fermer/rouvrir la page, relire chaque ressource, comparer taille et empreinte, y compris voix. Tester l'ouverture du fichier de départ dans le logiciel natif si disponible ; sinon ne pas dire qu'il s'ouvre. On ne coupe jamais la connexion de Pascal.

**Preuves réelles** : réseau #1992 70/73/78 ressources, serre #1993 47/56/48/54, lampadaire #1994 112/70/77/68/72/114. Lors de l'introduction du composant au lampadaire 12 références nouvelles, 8 références serre ré-hachées sur 4 lots ; au petit correctif V2 (titre/table), seuls les 6 SHA de la page lampadaire sont recalculés. Total 1332 entrées, 441 distinctes, 19 lots, aucun écart à l'arbre final. Le nombre de voix retrouvées n'est pas une preuve d'écoute ni d'ouverture de Packet Tracer.

Rapport : inventaire modifié, ajoutées/supprimées, compte global, zéro écart vérifié, lots hors connexion et limites. Pas de changement du worker/cache sans mandat. Ne pas confondre une requête qui passe en ligne avec la vraie lecture hors réseau.
