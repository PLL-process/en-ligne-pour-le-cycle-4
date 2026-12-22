# Schéma à compléter — l'élève travaille DANS le diagramme, un jumeau le met à l'essai

Clé de voûte n°386 (Pascal, 10/12/2026) : « Le schéma est la question, le jumeau la met à l'essai ». Sur un atelier
d'algorigramme fait avec une autre IA, Pascal a vu l'élève toucher la case en pointillés du dessin, y poser son
étiquette, la voir écrite dans la forme, puis faire tourner **son** algorigramme sur un banc (49, 50, 51 lux), à côté
d'un jumeau numérique de l'objet. « Pour tous les diagrammes FAST, dans cette séquence ainsi que dans les autres,
j'aimerais employer cette méthode. »

Le moteur reprend le geste de la chaîne à compléter (`_outils/chaine_a_completer/`), qui faisait déjà de même pour les
chaînes d'énergie et d'information : pas de fenêtre modale (n°188), une réserve d'étiquettes collée sous le dessin,
toucher ou glisser, le clavier. Les groupes de boutons radio restent dessous : la sauvegarde, la vérification de la
page, le mode mission et l'impression les lisent toujours.

## Ce que voit l'élève

- **Le dessin est la question.** Les cases sont les formes en pointillés du diagramme (un losange de test, un parallélogramme de commande, la case d'une solution technique). L'élève touche une étiquette puis sa case, ou la case puis son
  étiquette, ou glisse l'étiquette ; au clavier, Entrée sur la case, Entrée sur l'étiquette. Le texte s'écrit dans la forme, qui passe en trait plein. Case d'abord : la réserve repliée s'ouvre en fondu discret (200 ms), puis se replie après la pose ; ouverture manuelle possible pour garder le geste inverse. Les libellés complets reviennent à la ligne sur petit écran ; le mouvement réduit est respecté.
- **Après la vérification de la page**, chaque case marque ✓ ou ✗ et le pourquoi d'une erreur s'écrit sous le dessin,
  sans donner la bonne étiquette.
- **Un FAST se lit dans les deux sens** : « 📖 Lire mon FAST » écrit, branche par branche, ce que dit SON diagramme
  (fonction d'usage — comment ? → fonction technique — comment ? → solution).
- **Un algorigramme tourne sur un banc**, à côté d'un **jumeau numérique** d'apparence réaliste (le rendu 3D de
  l'objet, dont la page anime l'état) : un curseur, les cas limites en boutons, « Jouer un tour », « Pas à pas »,
  « Essayer les cas limites ». Le chemin suivi s'allume dans le dessin ; le banc dit ce que fait l'algorigramme de
  l'élève et le compare au cahier des charges, cas par cas. Une case vide arrête l'essai ; une action posée dans un
  losange (ou une question dans une case d'étape) est nommée comme telle. Le banc ne compte pas dans le score.
- **Gain de place** : sur un grand écran, le dessin et le banc sont côte à côte ; au téléphone, l'un sous l'autre, et le
  dessin garde son plus petit texte à 12 px dans un cadre qui défile de côté.
- **Sur le papier** : le dessin avec ce que l'élève a posé, les cases vides en pointillés, la liste des étiquettes.

## Écrire un schéma

```html
<div class="sac" data-sac='{"cases": {"c-test": "q-test", "c-oui": "q-oui"}, "banc": { … }}'>
  <figure><svg viewBox="…"> … des formes à id : <polygon id="c-test" class="case" …/> … </svg></figure>
  <figure id="jumeau-x"> … le rendu de l'objet … </figure>          <!-- facultatif : le jumeau -->
  <div class="sac-questions"> <fieldset class="qcm-groupe" id="q-test"> … </fieldset> … </div>
</div>
```

Le mode d'emploi complet de `data-sac` (cases, `auto: "miroir"` du kit des ateliers, `ecrire`, `reutilisables`,
`lecture`, `banc` : nœuds, traits, sens des étiquettes, entrées et cas limites, mémoire, cahier des charges, jumeau)
est en tête de `schema.js`. Modèle complet : `exemple.html` (le lampadaire, son jumeau, et un FAST).

## Fichiers

| Fichier | Rôle |
|---|---|
| `schema.js`, `schema.css` | la source unique |
| `poser.py` | pose ou met à jour le bloc dans une page (`python3 _outils/schema_a_completer/poser.py <page>`) |
| `exemple.html` | le modèle, et la page du banc |
| `banc_schema.mjs` | le banc au navigateur : gestes, jumeau, 390 px, papier (`node _outils/schema_a_completer/banc_schema.mjs [pages]`) |
| `../controle_schema_a_completer.py` | le bloc est celui de la source ; cases et groupes existent ; un banc d'algorigramme **discrimine** (une façon de remplir le satisfait, une autre non) ; aucune fenêtre modale |

Skill : `.claude/skills/schema-a-completer/`.
