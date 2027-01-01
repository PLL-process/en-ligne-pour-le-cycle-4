# Le site se garde — règle d'or n°384

Demande de Pascal (05/12/2026) : « créer un comportement en ligne et hors ligne pour le site ». Les pages ne
chargeaient déjà rien du réseau (n°305) ; ce qui manquait, c'est que l'élève qui a ouvert sa séquence en classe la
rouvre chez lui, sans réseau.

## Ce que voit l'élève

| Situation | Ce qui se passe |
|---|---|
| en ligne | rien de visible, sauf, en bas de la page, **📥 Garder cette séquence pour la lire sans réseau** |
| il appuie sur le bouton | « ⏳ 12 fichiers sur 39… », puis « ✅ Gardée sur cet appareil le 05/12 à 17 h 52 : 39 fichiers, 5,3 Mo » |
| il rouvre la page sans réseau | la page s'ouvre ; en haut : « 📴 Pas de réseau. Tu lis la copie gardée sur cet appareil le … Tes réponses s'enregistrent quand même. » |
| une activité demande un outil en ligne | sa mention 🌐 (n°305) porte en tête « 📴 Pas de réseau en ce moment » |
| il ouvre une page jamais vue, sans réseau | la page de secours (`hors-ligne.html`) : ce qui est gardé, ce qui a été ouvert, comment garder une séquence |
| le réseau revient | « 📶 Le réseau est revenu » et **🔄 Charger la dernière version** |
| le réseau est trop lent (8 s) | la copie, et « 🐢 Le réseau ne répond pas assez vite… » avec le même bouton |
| la page vient du kit (clé USB, `file://`) | rien de tout cela : la page est déjà sans réseau ; seules les activités en ligne sont marquées quand le réseau manque |

Une page ouverte une fois en ligne est gardée d'office (avec ce qu'elle a affiché) ; le bouton garde **toute la
séquence** : la page, les pages de son dossier qu'elle relie (lexique, QCM, synthèse), et les fichiers de ces dossiers
(`fichiers.json`), y compris les voix dont la page construit le nom en JavaScript.

## Les fichiers

| Fichier | Rôle |
|---|---|
| `sw.js` (racine du site) | le service worker : réseau d'abord pour les pages (copie au bout de 8 s), copie d'abord pour les fichiers (mise à jour en arrière-plan), sons lus par morceaux (`Range`) découpés dans la copie ; le cache `cycle4-pages` ne change jamais de nom |
| `hors-ligne.html` (racine) | la page de secours — écrite par `page_secours.py`, sans aucun chemin relatif (elle vit à n'importe quelle adresse) |
| `controle_manifeste.py` (ici) | compare `seances.json` au dépôt (empreinte, taille) ; `--ecrire` le recalcule ; banc `tests_controle_manifeste.py` |
| `manifeste.webmanifest` (racine) | le site s'installe comme une application (icônes : `_ressources-communes/hors-ligne/`) ; posé par `make_index.py` sur l'accueil |
| `reseau.css`, `reseau.js` | le bloc posé dans chaque page (bandeau, marque des activités en ligne, bouton « garder ») |
| `poser.py` | pose ou met à jour le bloc ; `--verifier --tout` le contrôle ; écrit `_ressources-communes/hors-ligne/fichiers.json` |
| `en_attente.txt` | les pages qu'une autre session tenait à la pose (n°383) : posées après la fin de leur session, avec `--avec-attente` |
| `banc_hors_ligne.py` | 32 cas joués dans Chromium, servi comme GitHub Pages ; « couper le réseau » = hors ligne ET serveur arrêté |

## Les gestes

```bash
python3 _outils/hors_ligne/poser.py --tout              # après toute régénération de pages
python3 _outils/hors_ligne/poser.py --verifier --tout   # sortie 1 : une page sans bloc ou au bloc périmé
python3 _outils/hors_ligne/page_secours.py              # après un changement de la page de secours
python3 _outils/hors_ligne/banc_hors_ligne.py --captures
```

Un générateur qui réécrit une page entière doit reposer le bloc : `make_index.py` et `build_tp.py` (atelier CAO)
l'importent ; pour les autres, `poser.py --tout` (l'audit hebdomadaire le contrôle).

## Ce qu'il ne fait pas

- Il ne garde pas **tout le site** d'un geste (≈ 250 Mo de fichiers) : une séquence à la fois.
- Il ne rend pas utilisable une activité qui **exige** un outil en ligne (Vittascience, Onshape) : il le dit.
- Safari (iPhone, iPad) n'est pas testé ; il vide les copies d'un site non visité depuis plusieurs semaines.
- Le navigateur peut vider les copies si l'appareil manque de place : le bouton demande la conservation
  (`navigator.storage.persist()`), le navigateur peut refuser.
- Navigation privée : pas de copie (le service worker y est refusé ou effacé à la fermeture) ; la page marche comme avant.
