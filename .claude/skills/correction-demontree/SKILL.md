---
name: correction-demontree
description: "Clé de voûte n°394 (Pascal, 22/12/2026) du dépôt en-ligne-pour-le-cycle-4 : une correction démontre sa réponse comme un exercice de maths bien corrigé, toute manipulation d'un logiciel ou d'un site (Packet Tracer, Vittascience, tableur, Onshape, mBlock, draw.io…) est guidée geste par geste avec captures, le bon accès (URL ou fichier) est donné au premier geste, et le tout est vulgarisé. À utiliser pour écrire ou relire toute correction, tout pas-à-pas de logiciel, et à chaque audit de page."
---

# La correction démontre, le logiciel est guidé, tout le monde comprend (n°394)

Pascal, 22/12/2026 : « les corrections doivent justifier la réponse car bien souvent on a la correction sans savoir la
raison […] démontrer un résultat comme pour un exercice de maths bien corrigé » ; « on demande d'entrer des IP, sans
donner la méthode avec captures d'écrans à l'appui ou courte vidéo didactique » ; « c'est valable pour n'importe quel
logiciel ou site comme Vittascience » ; « une vulgarisation scientifique afin d'être compris par tous facilement ».

## Les trois points

1. **La correction démontre.** Un élève qui n'a rien trouvé doit pouvoir refaire le chemin.
   - Question à raisonnement (calcul, déduction, lecture d'un document) : une **démonstration** en trois temps, demande de
     Pascal du 22/12/2026 — **Hypothèses** (ce qu'on sait déjà : `sait`), **Démonstration** (les étapes, le calcul écrit,
     le « Pourquoi ? » : `etapes`), **Conclusion** (le résultat, encadré et **déporté à droite** : `resultat`). Une ligne
     « On cherche » ouvre, une ligne « On vérifie » ferme, sous le cadre. Le poseur écrit les titres : ne pas les répéter.
   - Le résultat tient seul : court, avec son unité. L'explication va dans les étapes, pas dans le cadre.
   - « Hypothèses » a ici le sens des mathématiques : les données de départ. Dans un diagnostic (C5), une hypothèse est une
     idée à tester ; le sous-titre « ce qu'on sait déjà » évite la confusion.
   - Question simple (choix, association) : une ligne « Pourquoi : … » par réponse suffit. Elle dit la cause ou montre
     l'endroit du document. Et, quand une erreur est fréquente, pourquoi l'autre réponse ne va pas.
   - « Pourquoi : c'est la bonne définition » n'est pas une raison. Répéter la réponse non plus.
2. **Le logiciel est guidé.** Chaque étape : ce que tu **fais** (un geste, le nom exact du bouton, sa traduction s'il
   est en anglais), ce que tu **dois voir**, **pourquoi** on le fait, l'**image** avec un cadre jaune sur l'endroit.
   **Dès le premier geste (complément de Pascal, 23/12/2026)** : l'accès à l'environnement de travail est exact, explicite et immédiatement disponible. Pour un outil web, placer le lien officiel profond (interface, mode ou carte si connus), avec l'URL lisible et un nouvel onglet pour conserver l'exercice ; ne pas renvoyer à une recherche ou une page d'accueil générique. Pour un logiciel installé, donner le nom exact et le moyen de l'ouvrir ; si un fichier de départ est requis, proposer son téléchargement dans le geste même, sans révéler le corrigé. Si la classe a un domaine dédié ou un compte, suivre l'adresse/compte fourni par le professeur, ne rien inventer. Préserver une alternative hors ligne honnête et le geste déjà accompli ; ne pas obliger à rouvrir le logiciel à chaque opération. Vérifier le lien et sa lisibilité à 390 px, en Mission.
   À la fin, « Si ça bloque » : les deux ou trois erreurs que font vraiment les élèves. Un film court peut s'y ajouter.
   Guider le geste ne donne pas la réponse : l'élève fait toujours sa prédiction avant l'essai.
3. **Tout le monde comprend.** Des phrases courtes, une idée par phrase, un mot technique expliqué la première fois, une
   image de la vie courante quand elle est **juste** (l'adresse et la rue, la passerelle et la porte de sortie). On garde
   la même image dans toute la page. Une image fausse est pire que pas d'image.

## Écrire

Une donnée `demonstrations_<lot>.json` à côté de la page, posée par `python3 _outils/demonstration/poser.py <donnée>`.
Le bloc est écrit entre deux repères : on ne le retouche jamais dans la page.

```json
{"page": "sequence_….html",
 "demonstrations": [{"id": "demo-…", "correction": "7", "titre": "…", "cherche": "…", "sait": ["…"],
   "etapes": [{"fait": "…", "calcul": "20 ≠ 30", "pourquoi": "…", "image": {"src": "…", "alt": "…", "vise": [x, y, l, h]}}],
   "resultat": "…", "verifie": "…"}],
 "methodes": [{"id": "methode-…", "logiciel": "Packet Tracer", "titre": "…", "place": {"apres": "extrait unique de la page"},
   "etapes": [{"fais": "…", "vois": "…", "pourquoi": "…", "image": {…}}], "bloque": ["…"], "credit": "…"}]}
```

- `correction` : la valeur de `data-check` de l'activité (le bloc se range dans sa correction). Sinon `place`.
- `vise` et `zoom` : en pour cent de l'image entière. Les lire sur l'image quadrillée, puis **regarder le rendu** : un
  cadre jaune décalé est pire que rien. La capture n'est jamais retouchée : c'est la page qui pose le cadre.
- `logiciel` : le nom exact de la liste `OUTILS` du contrôle.
- Une capture prise ailleurs (autre réseau, autre programme) le dit dans sa légende : « Exemple d'un autre appareil ».
- Chaque image : une ligne dans `SOURCES_MEDIAS.md`, le crédit visible sous la méthode.

## Les réponses, une par une

Chaque question à choix a sa réponse et sa raison en tête de la correction de son activité. Donnée :
`_outils/demonstration/raisons/<nom de la page>.json` (`id`, `question`, `reponse`, `pourquoi`), pose :
`python3 _outils/demonstration/questions.py`, preuve : `node _outils/demonstration/banc_questions.mjs --liste <page>`
(la bonne réponse est lue dans la page). Billet d'entrée : `raisons_billets.json` et `corriger_billet.py --raisons --ecrire`.
Une bonne raison remplace les nombres (« 60 > 90 ? C'est faux »), montre l'endroit du document ou donne une image juste.

## D'où viennent les captures

Une capture réelle, jamais un écran redessiné (n°32, n°308, n°389). Packet Tracer, Vittascience, mBlock, draw.io : le
poste de Pascal (skill `reseau-packet-tracer` pour la façon de faire). Tableur : LibreOffice dans la session. Filius (`apt-get install filius`,
Xvfb + xdotool) et draw.io (`pip download ipydrawio`, dossier `dio`, `?lang=fr&offline=1`, Playwright) tournent aussi dans la
session, en français : vrai logiciel, vraies captures (23/12/2026). Rien
n'est déclaré « vu » sans avoir été fait (n°299) ; sans capture, l'étape s'écrit quand même, sans image.

## Vérifier

```bash
python3 _outils/demonstration/poser.py --verifier-tout
python3 _outils/controle_correction_demontree.py --liste <page>   # D1 à D5 ; sans page : tout le site
python3 _outils/tests_controle_correction_demontree.py
python3 _outils/controle_acces_logiciels.py              # méthodes web connues + scénarios Onshape
python3 _outils/tests_controle_acces_logiciels.py
```

Le registre `_outils/demonstration/etat.json` garde le nombre de corrections sans raison et de logiciels non guidés par
page : il ne peut que baisser (`--ecrire` après correction). Il cherche des mots : une
correction qui explique autrement est signalée à tort. La lire **en entier** ; si elle suffit, la noter dans
`_outils/demonstration/relues.json` avec son motif (81 le 22/12/2026). Le contrôle ne juge pas si la raison est **la bonne** :
relire la page comme un élève, réponse cachée, et se demander « est-ce que je saurais le refaire ? ».
Capture d'écran à 1 280 et 390 px, impression comprise. Modèles : `5e_C4.7`, `4e_C4.7`, `3e_C4.8`.
