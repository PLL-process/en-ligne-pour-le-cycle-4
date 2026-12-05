# SimuLab — des labos dessinés en code, pilotés par un essai prédit

Versé dans le dépôt le 05/12/2026, sur la demande de Pascal (« sers-toi de SimuLab et des autres pour innover et/ou
améliorer les séquences en ajoutant, en améliorant les ou des animations »). Source : le skill **SimuLab** de
@0xKapri (dépôt `ecapri-dev/simulab-skill`, publié le 16/11/2026, **licence MIT**, `LICENSE` ci-contre ; polices sous
SIL Open Font License, `kit/fonts/`). Seuls le moteur 2D (`kit/`), les objets (`assets/`) et l'outil de construction
sont versés ; le mode affiche 3D (`kit3d/`, three.js), la vidéo et le son ne le sont pas.

## Pourquoi un moteur de plus

Le dépôt a déjà le lecteur pas à pas (`_outils/animation_scenes/`), les objets 3D (`_ressources-communes/objet3d/`) et
le moteur des essais prédits (`_outils/essai_predit/`). SimuLab apporte ce qu'ils n'ont pas : un **dessin isométrique
riche** (objets en vrais centimètres, ombres, matières) où **une seule fonction du modèle** fixe tout ce qui se voit,
et une **note du modèle** qui sépare les données sourcées des suppositions.

Mais SimuLab dessine pour un grand écran : ses étiquettes font 11 px sur une scène de 1 600 px, soit moins de 3 px
au téléphone. D'où le montage retenu :

- le dessin SimuLab est une **page à part** (`Images/labo_<nom>.html`), ouverte dans un cadre `?pilote` ;
- l'**essai prédit** de la page (prévoir, essayer, constater, n°374) le **pilote** : à chaque pas, il envoie l'état à
  dessiner ; tout le texte utile (phrases, mesures, code) reste en **HTML lisible** sous le dessin ;
- sous 560 px de large, le dessin **n'écrit rien** (`drawNotes` s'arrête) : ses lettres tomberaient sous 10 px, et la page
  écrit déjà tout sous le dessin ;
- une **image fixe** du dessin complet (`Images/labo_<nom>_complet.jpg`) sert au papier et à la page sans script.

## Ce qui a été changé dans le moteur (licence MIT : modifications permises, notice gardée)

| Fichier | Changement |
|---|---|
| `kit/main.js` | mode `?pilote` : sans barre, l'état arrive par `postMessage({type: 'simulab:etat', etat})` dans `window.EXT`, la page reçoit `{type: 'simulab:pret'}` ; `?etat=<JSON>` pour une image fixe ; `MOINS_DE_MOUVEMENT` (préférence « moins de mouvement ») |
| `kit/ui.js` | plaque, pastille, puces et signature facultatives (une page pilotée s'en passe) |
| `kit/index.html` | `lang="fr"`, `<main>` et `<h1>`, le dessin `role="img"`, la règle des 16 px au toucher (`controle_tactile.py`, 06/11/2026), la mention de licence du dépôt (n°321) et le crédit du moteur, la note lisible (contraste) ; à l'impression, page blanche et texte sombre (`controle_impression.mjs`, 05/12/2026) |
| `tools/build.mjs` | réécrit : chemins Windows (`fileURLToPath`), page de sortie au choix, mode affiche retiré |
| `tools/image_fixe.mjs` | nouveau : l'image fixe d'un labo, dans un état donné |
| `assets/cafe.js` | retiré (la machine à expresso de l'exemple d'origine) |

## Faire un labo

Le geste complet, avec les pièges déjà rencontrés : skill du dépôt `labo-simulab` (`.claude/skills/labo-simulab/`).

1. **Une question, une pièce qui bouge, un nombre** (méthode SimuLab, étape 1) — et la question écrite de l'essai qui
   la fera conclure (n°177).
2. **Les nombres avant le dessin** : `model.js`, des fonctions pures, chaque valeur avec sa source ; ce qui n'en a pas
   est une supposition, dite dans `demo.json` (`note`).
3. **Le dessin** : `demo.js` définit `DEMO` (`timeline`, `state`, `drawScene`, `drawNotes`…) et lit l'état piloté par
   `window.EXT` ; `age()` fait voyager ce qui bouge, sauf sous « moins de mouvement ». Exemple : le sonar du mBot2.
4. Construire, puis l'image fixe :

```bash
node _outils/simulab/tools/build.mjs <lot>/_generation/simulab/<nom> <lot>/Images/labo_<nom>.html
node _outils/simulab/tools/image_fixe.mjs <lot>/Images/labo_<nom>.html <lot>/Images/labo_<nom>_complet.jpg '<état JSON>'
```

5. **L'essai prédit** (`_generation/essais_predits/<id>.ep`) : l'image fixe dans `.ep-scene`, un cadre `<iframe>` créé
   par le script (`?pilote`, `tabindex="-1"`, un `title`), et `appliquer(s)` qui envoie l'état au cadre et écrit les
   phrases en HTML. Poser avec `_outils/essai_predit/inserer.py`, jouer avec `banc_essai_predit.mjs`.
6. **Revoir sur captures** (méthode SimuLab, étape 7) : rien ne se chevauche, les nombres du dessin sont ceux du modèle.

`controle_mode_mission.py` laisse de côté les pages `labo_*` : un dessin piloté n'a ni écran ni exercice à lui.

## Les labos

| Lot | Essai | Labo | Ce que l'élève conclut |
|---|---|---|---|
| `3e_C9.1`, TP mBot2, séance 2 | `#ep-mbot-echo` | `Images/labo_sonar_mbot2.html` | le capteur divise l'aller-retour par 2 ; changer le seuil change la décision, pas la mesure |
| `3e_C7.7`, séance 3, avant l'activité 3 | `#ep-casquette` | `Images/labo_casquette_impression.html` | au-delà de 45°, le cordon ne repose plus sur la couche du dessous ; redessiner l'angle vaut mieux qu'ajouter des supports |
| `4e_C9.1`, Bonus, défi 4 | `#ep-pince` | `Images/labo_pince_oeuf.html` | un capteur ne mesure que dans sa plage (0,2 à 20 N) : un seuil qu'il ne peut pas lire n'est jamais atteint ; la garde vérifie la mesure avant de décider |

## Non vérifié

Un vrai téléphone, Safari ; les vieux postes du collège (le dessin se redessine à chaque image) ; un élève.
