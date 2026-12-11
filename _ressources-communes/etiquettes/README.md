# Composant « étiquettes à placer » — mode d'emploi, tests, limites

Fichiers :

| Fichier | Rôle |
|---|---|
| `etiquettes.css` | styles du composant (écran **et** impression) |
| `etiquettes.js` | toute la mécanique, JavaScript natif, zéro dépendance |
| `demo-etiquettes.html` | page autonome de démonstration, deux exercices |
| `etiquettes-tests.js` | le script Playwright qui a servi à valider (voir §3) |

Aucun CDN, aucune police externe, aucun appel réseau : vérifié par test
(`aucune requête réseau`). La page fonctionne en `file://` comme en ligne.

---

## 1. La convention HTML (le seul mode d'emploi à retenir)

Tu écris du HTML, **jamais de JavaScript**. Le composant se branche tout seul
sur chaque élément porteur de `data-etq-exercice`.

```html
<!-- 1. On charge le composant une fois par page -->
<link rel="stylesheet" href="premium/etiquettes.css">
<!-- … et, juste avant </body> : -->
<script src="premium/etiquettes.js"></script>

<!-- 2. Un exercice = un conteneur avec un id -->
<div class="etq-exercice" data-etq-exercice id="velo-cargo-chaine"
     data-etq-regle="un bloc se nomme par ce qu'il FAIT : un verbe à l'infinitif."
     data-etq-piege="écrire « moteur » dans le bloc C.">

  <!-- 3. La réserve : toutes les étiquettes y sont au départ -->
  <div class="etq-reserve" data-etq-reserve>
    <button class="etq-etiquette" data-etq-id="alimenter">ALIMENTER</button>
    <button class="etq-etiquette" data-etq-id="convertir">CONVERTIR</button>
    <!-- une intruse : elle n'est la réponse d'aucun creux -->
    <button class="etq-etiquette" data-etq-id="dynamo"
            data-etq-pourquoi-pas="il n'y a pas de dynamo sur ce vélo.">dynamo</button>
  </div>

  <!-- 4. Les creux, un par ligne -->
  <ul class="etq-lignes">
    <li class="etq-ligne">
      <span class="etq-ligne-nom">Bloc A — batterie</span>
      <div class="etq-creux"
           data-etq-creux="A"
           data-etq-reponse="alimenter"
           data-etq-contexte="Bloc A, batterie"
           data-etq-justification="la batterie fournit l'énergie de départ…"
           data-etq-exclus="convertir: sa place est le bloc C. | dynamo: pas de dynamo ici."></div>
    </li>
  </ul>
</div>
```

Le composant fabrique lui-même, à l'intérieur du conteneur :
le petit mode d'emploi des trois gestes, la liste d'étiquettes réservée à
l'impression, les boutons **« Voir la correction »** et **« Tout effacer »**,
le bloc de correction, et la région `aria-live` (une seule par page).

### Tous les attributs

| Attribut | Où | Obligatoire | Effet |
|---|---|---|---|
| `data-etq-exercice` | conteneur | oui | marque l'exercice. **Donne-lui un `id`** : c'est la clé de la sauvegarde. |
| `data-etq-reserve` | un enfant | oui | le bac de départ des étiquettes. |
| `data-etq-id` | étiquette | oui | identifiant court (sans espace ni accent). |
| `data-etq-creux` | creux | oui | identifiant court du creux (`A`, `1`, `fleche2`…). |
| `data-etq-reponse` | creux | oui | le `data-etq-id` attendu. |
| `data-etq-contexte` | creux | conseillé | ce que lit le lecteur d'écran : « Bloc C, moteur ». À défaut, le texte de `.etq-ligne-nom`. |
| `data-etq-justification` | creux | conseillé | **pourquoi celle-là**, affiché dans la correction. |
| `data-etq-exclus` | creux | non | **pourquoi pas les autres**, format `id: raison \| id: raison`. |
| `data-etq-pourquoi-pas` | étiquette | pour les intruses | pourquoi cette étiquette ne va nulle part. |
| `data-etq-regle` | conteneur | non | la règle générale, en tête de correction. |
| `data-etq-piege` | conteneur | non | le piège fréquent, encadré en fin de correction. |
| `data-etq-aide="non"` | conteneur | non | masque le rappel des trois gestes. |
| `data-etq-memoire="non"` | conteneur | non | désactive la sauvegarde localStorage. |
| `data-etq-actions` | un enfant | non | impose l'endroit où les deux boutons sont posés. |
| `<div data-etq-note>…</div>` | un enfant | non | HTML libre déplacé en tête de correction (schéma corrigé, tableau…). |

### La correction est exhaustive par construction

Pour **chaque** creux, la correction affiche :

1. la bonne étiquette ;
2. **Pourquoi celle-là** → `data-etq-justification` ;
3. **Pourquoi pas les autres** → la liste de **toutes** les autres étiquettes
   de l'exercice, chacune avec sa raison.

Si tu n'écris pas `data-etq-exclus`, le composant **déduit** ces raisons tout
seul : « *DISTRIBUER* : sa place est Bloc B, variateur. » pour une étiquette qui
a son propre creux, et le texte de `data-etq-pourquoi-pas` pour une intruse.
Tu n'as donc jamais une correction incomplète, même en écrivant le minimum ;
et dès que tu veux une raison sur mesure, `data-etq-exclus` la remplace.

### Les trois gestes

Un **seul** point de passage dans le code : `placer(étiquette, creux)`.
Glisser, toucher-puis-toucher et clavier appellent cette fonction et rien
d'autre — aucun comportement ne peut diverger entre les trois.

- **Glisser** (Pointer Events : doigt, souris, stylet), seuil de 6 px pour ne
  pas confondre un tap et un glisser.
- **Toucher l'étiquette, puis toucher le creux.** Ce n'est pas un mode de
  secours : c'est l'alternative à pointeur unique exigée par **WCAG 2.2,
  critère 2.5.7 « Mouvements de glissement » (niveau AA)**, et elle est
  annoncée comme un choix normal dans le mode d'emploi affiché à l'élève.
- **Clavier** : `Tab` circule entre les étiquettes de la réserve et les creux,
  `Entrée`/`Espace` prend puis pose, `Échap` libère. Un clic ou un toucher dans
  le vide libère aussi : l'élève n'est jamais piégé.

**Reprise** : toucher (ou activer au clavier) un creux déjà rempli remet son
étiquette en main ; le creux suivant qu'on touche la reçoit. Poser une étiquette
dans un creux occupé renvoie l'ancienne dans la réserve.

### Accessibilité

- `aria-label` du creux recalculé à chaque mouvement :
  `« Bloc C, moteur. Contient : CONVERTIR. »`, puis après correction
  `« … Réponse juste. »` / `« … Réponse fausse. »`.
- Région `aria-live="polite"` unique (`#etq-annonce`) pour chaque placement,
  chaque libération, le score et la remise à zéro.
- Une étiquette **posée** passe en `tabindex="-1"` + `aria-hidden="true"` : pas
  de bouton imbriqué dans un élément `role="button"`, et le creux reste le seul
  arrêt du clavier. Le texte posé est porté par l'`aria-label` du creux.
- Cibles de 44 px minimum (`--etq-cible`), vérifié par test en 1200 px et 390 px.
- `prefers-reduced-motion` respecté : transitions et décalages supprimés.

### Sauvegarde

Clé `etq:<nom-du-fichier>:<id de l'exercice>` dans `localStorage`, écrite à
chaque mouvement, relue au chargement. Le bouton **« Tout effacer »** vide
l'exercice **et** la clé. Tous les accès sont dans un `try/catch` : en
navigation privée ou si le stockage est bloqué, l'exercice marche quand même,
simplement sans mémoire.

---

## 2. Impression

Le bloc `@media print` de `etiquettes.css` ne traite **que** ce composant :

- la réserve interactive disparaît, remplacée par une **liste d'étiquettes à
  recopier** (toutes les étiquettes de l'exercice, avec une case `□`) ;
- chaque creux redevient une **ligne à remplir** ; si l'élève a déjà répondu à
  l'écran, sa réponse reste imprimée en clair sur la ligne ;
- les boutons, le rappel des gestes, les ✔/✘ et la région `aria-live`
  disparaissent (`display:none`, donc aucun blanc résiduel) ;
- la **correction est dépliée** : CSS (`.etq-corps` forcé en `block`) **et**
  JavaScript (`beforeprint` ouvre les `<details>` et restaure l'état après) ;
- `break-inside:avoid` sur chaque ligne et sur la correction, `break-after:avoid`
  sur les `<summary>` et les `<dt>`, `orphans/widows:3` sur les paragraphes.

**Ce que j'attends de la feuille d'impression globale du site** (l'autre agent) :

1. `@page { margin: 12mm 14mm }` et une taille de corps autour de `10.5pt` ;
2. remettre tous les écrans masqués en `display:block !important` (y compris
   `[hidden]`) : le composant ne touche pas à la navigation par écrans ;
3. ne pas remettre d'ombres, d'arrondis ni de fonds gris sur
   `.etq-*` — le bloc print du composant les a retirés exprès ;
4. ne pas poser de `break-inside:avoid` sur un conteneur qui engloberait tout
   un exercice **avec** sa correction : la correction est longue, elle doit
   pouvoir commencer sur la page suivante ;
5. ne pas ajouter de `display:none` sur `details:not([open])` : la correction
   doit s'imprimer même repliée à l'écran ;
6. si la feuille globale force `*{color:#000}`, c'est compatible.

---

## 3. Tests réellement exécutés

Script : `etiquettes-tests.js` (Playwright + Chromium, préinstallés).
Lancement : `node etiquettes-tests.js` depuis n'importe quel dossier.
Il sert `premium/` en HTTP local (le `localStorage` a besoin d'une vraie
origine), puis teste **desktop 1200 px**, **mobile 390 px avec tactile émulé**
(`hasTouch`, `isMobile`, UA iPhone 13) et une ouverture en `file://`.

**Dernière exécution : 52 tests, 52 réussis, 0 échec.**

| # | Test | Résultat |
|---|---|---|
| 1 | `aria-label` initial du creux C | PASS |
| 2 | le glisser (souris) place CONVERTIR dans le creux C | PASS |
| 3 | `aria-label` mis à jour après le glisser | PASS |
| 4 | annonce `aria-live` après le glisser | PASS |
| 5 | la région d'annonce est bien `aria-live="polite"` | PASS |
| 6 | étiquette posée : `tabindex="-1"` et `aria-hidden` | PASS |
| 7 | clavier : l'étiquette est en main | PASS |
| 8 | clavier : les creux sont signalés comme cibles | PASS |
| 9 | clavier : ALIMENTER est posé dans le creux A | PASS |
| 10 | clavier : le focus suit dans le creux | PASS |
| 11 | Échap libère l'étiquette | PASS |
| 12 | Échap : aucun creux ne reste en cible | PASS |
| 13 | Échap : rien n'a été placé | PASS |
| 14 | Échap : annonce de libération | PASS |
| 15 | reprise : l'étiquette revient en main, le creux se vide | PASS |
| 16 | reprise : l'étiquette est déplacée dans un autre creux | PASS |
| 17 | glisser depuis un creux vers un autre creux | PASS |
| 18 | échange : l'occupant précédent retourne dans la réserve | PASS |
| 19 | la correction s'ouvre | PASS |
| 20 | la correction donne la justification (« pourquoi celle-là ») | PASS |
| 21 | la correction donne les exclusions (« pourquoi pas les autres ») | PASS |
| 22 | la correction rappelle la règle et le piège | PASS |
| 23 | les 4 creux justes sont marqués justes | PASS |
| 24 | verdict repris dans l'`aria-label` après correction | PASS |
| 25 | annonce du score (« 4 réponses justes sur 4 ») | PASS |
| 26 | réponse fausse signalée en rouge et annoncée | PASS |
| 27 | exclusion écrite à la main reprise dans la correction | PASS |
| 28 | persistance : les 4 étiquettes sont retrouvées après rechargement | PASS |
| 29 | persistance : la correction n'est pas rouverte d'office | PASS |
| 30 | persistance : aucun verdict affiché au rechargement | PASS |
| 31 | effacer : tous les creux sont vides | PASS |
| 32 | effacer : les étiquettes sont revenues dans la réserve | PASS |
| 33 | effacer : la clé `localStorage` est supprimée | PASS |
| 34 | effacer : rien ne revient après rechargement | PASS |
| 35 | cibles ≥ 44 px (desktop 1200 px) | PASS |
| 36 | tactile : l'étiquette touchée passe en main | PASS |
| 37 | tactile : toucher-puis-toucher place l'étiquette | PASS |
| 38 | tactile : annonce de placement | PASS |
| 39 | tactile : le glisser au doigt place l'étiquette | PASS |
| 40 | seuil 6 px : un tap ne déplace pas l'étiquette | PASS |
| 41 | un toucher dans le vide relâche | PASS |
| 42 | aucun défilement horizontal à 390 px | PASS |
| 43 | cibles ≥ 44 × 44 px (mobile 390 px) | PASS |
| 44 | impression : la réserve interactive est masquée | PASS |
| 45 | impression : la liste d'étiquettes à recopier apparaît | PASS |
| 46 | impression : les boutons disparaissent | PASS |
| 47 | impression : le rappel des gestes disparaît | PASS |
| 48 | impression : la correction est visible même repliée | PASS |
| 49 | impression : un creux devient une ligne à remplir | PASS |
| 50 | hors ligne (`file://`) : le composant fonctionne | PASS |
| 51 | aucune requête réseau | PASS |
| 52 | zéro erreur dans la console (desktop, mobile, `file://`) | PASS |

Trois captures ont été prises **et regardées** : desktop 1200 px, mobile 390 px,
et le rendu `@media print` en 390 px. Le rendu est conforme : chaîne d'énergie
horizontale de gauche à droite, étiquettes lisibles, creux visibles, correction
dépliée à l'impression avec ses justifications.

Deux défauts trouvés par les tests et corrigés :

1. **Le clic fantôme après un glisser.** Un vrai glisser produit aussi un
   `click` : le creux venait de recevoir l'étiquette et la reprenait aussitôt.
   Corrigé par un drapeau `clicIgnore` armé 350 ms à la fin d'un glisser.
2. **Le seuil de 6 px de la maquette était faux** : il comparait la position du
   pointeur au rectangle de l'élément *en train de bouger*, donc le seuil ne
   voulait rien dire. Le composant mémorise maintenant le point de départ réel
   (`x0`, `y0`).

---

## 4. Limites connues (ce qui reste fragile)

1. **`file://` et la mémoire.** En ouvrant la page par double-clic depuis le
   disque, Chrome refuse parfois `localStorage` (origine opaque). L'exercice
   marche, mais les réponses ne survivent pas au rechargement. Sur GitHub Pages
   (https), la persistance est testée et fonctionne. L'accès est protégé par
   `try/catch` : aucune erreur de console dans ce cas (test 50 et 52).
2. **La clé de sauvegarde** est `nom-du-fichier + id de l'exercice`. Deux
   séquences différentes qui porteraient le même nom de fichier **et** le même
   id d'exercice partageraient leurs réponses. Donne un `id` explicite et
   parlant à chaque exercice.
3. **Les réponses sont par navigateur**, pas par élève : sur un poste partagé,
   l'élève suivant retrouve les réponses du précédent tant qu'il ne clique pas
   sur « Tout effacer ».
4. **Pas de glisser multi-touch** : si deux doigts partent en même temps, seul
   le premier pointeur est suivi. Je ne l'ai pas testé (Playwright n'émule pas
   deux pointeurs simultanés de façon fiable).
5. **Pas testé sur matériel réel** : tout est en Chromium émulé. Safari iPad et
   le stylet d'un TBI restent à vérifier en classe. Les Pointer Events sont le
   bon choix pour ça, mais Safari a parfois un comportement différent sur
   `setPointerCapture` (il est déjà protégé par un `try/catch`).
6. **Un creux = une étiquette.** Pas de creux à plusieurs étiquettes, pas de
   réordonnancement dans une liste. Ce n'était pas demandé.
7. **La correction est présente dans le HTML de la page** (repliée) : un élève
   curieux peut la lire dans le code source. C'est le prix d'une page statique
   sans serveur.
8. **Avec JavaScript désactivé**, l'exercice ne fonctionne pas et la liste
   d'impression n'est pas construite ; la page reste lisible (étiquettes et
   creux visibles) mais l'impression perd la correction. Tous les navigateurs
   de collège ont JavaScript actif.

---

## Lancer les tests

```
node _outils/tests_etiquettes.js
```

Prérequis : `npm i -D playwright` à la racine du dépôt (le composant lui-même
n'a **aucune** dépendance ; Playwright ne sert qu'aux tests).

Les 52 tests ont été exécutés et sont au vert : glisser à la souris, au doigt
et au stylet, toucher-puis-toucher, clavier (Entrée, Espace, Échap), reprise
d'une étiquette déjà placée, persistance et effacement, correction exhaustive,
cibles d'au moins 44 px, absence de défilement horizontal à 390 px,
fonctionnement en `file://` sans réseau, zéro erreur de console.
