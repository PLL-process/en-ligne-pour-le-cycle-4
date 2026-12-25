---
name: identite-visuelle-commune
description: Tenir une identité visuelle commune sur les pages élèves du dépôt en-ligne-pour-le-cycle-4 — une couleur dit la même chose partout (règle d'or n°381, en essai, sous la clé de voûte n°378), palette gelée dans `_outils/jetons/palette.json`, mesurée par `_outils/controle_jetons_couleurs.py` — tenir l'échelle des tailles et des espaces d'une page neuve (cinq tailles, six espaces, 44 px au doigt ; mesure `_outils/audit_design.mjs`) — et conduire le test de la police Luciole en classe. À utiliser quand une page invente une couleur ou une taille, quand on écrit une page ou un gabarit neuf, quand un générateur pose sa propre palette, dans l'audit hebdomadaire, et avant tout changement de police.
---

# Identité visuelle commune — une convention se lit sans se réapprendre

Pascal l'a dit des chaînes (03/12/2026, n°376) : « si on leur montre des chaînes horizontales, verticales… ils ne
sauront plus quoi faire ». C'est vrai des couleurs : si l'énergie est orange ici et rouge là, si un champ de réponse
change de teinte d'une page à l'autre, l'élève réapprend la page avant d'apprendre la technologie.
Les règles d'or du journal priment toujours sur ce skill.

## La règle (n°381, en essai)

> **Une couleur dit la même chose sur toutes les pages.** Les rôles (fond, carte, texte, titre, réussite, attention,
> erreur, énergie, fonctions des chaînes, champ de réponse, bouton) ont un nom et une valeur, ceux de
> `_outils/jetons/palette.json`. Une page qui définit l'un de ces noms lui donne cette valeur ; un rôle nouveau se
> demande dans la palette, jamais dans une page. Une synthèse pensée pour le papier peut porter la variante claire.

## Ce qui est décidé (05/12/2026, carte blanche de Pascal sur les décisions de l'audit premium)

1. **La palette est celle du site, gelée**, pas une nouvelle : le 05/12/2026, 326 pages sur 336 portaient déjà les
   mêmes valeurs pour `--bg`, `--panel`, `--text`, `--title`, `--border`, `--sub`, `--head`, `--hl`. Changer de palette
   aurait coûté 400 pages pour un gain non prouvé ; la geler ne coûte rien.
2. **Les deux couleurs des champs de réponse** suivent la majorité (`--input-bg #173666`, `--input-bd #2e5d9f`, 102 pages).
   Les 42 pages qui portent `#0b1b39` / `#2f5695` viennent de générateurs (ateliers des représentations, atelier CAO,
   séquences du thème 1) : on corrige **le générateur**, puis on régénère (n°283), jamais la page à la main.
3. **Pas de feuille de style externe** : une page se lit seule et sans Internet (n°305). La palette se pose comme le
   mode mission et l'épinglé — une source unique, un bloc posé entre deux marqueurs, rejoué par un script. Ce script
   (`_outils/jetons/poser.py`) s'écrit avec la première vague, pas avant.
4. **La police ne change pas** tant que Luciole n'a pas été essayée en classe (§ 4).

## 1. Mesurer

```bash
python3 _outils/controle_jetons_couleurs.py                 # le site : J1 page par page, puis les totaux
python3 _outils/controle_jetons_couleurs.py --detail        # et les pages sans palette (J2)
python3 _outils/controle_jetons_couleurs.py <page>… --strict  # sortie 1 s'il reste un J1 (pages du lot)
python3 _outils/tests_controle_jetons_couleurs.py           # le banc
```

Départ du 05/12/2026 (412 pages) : **J1 107 écarts dans 48 pages** — dont 42 pages qui n'ont que la variante des champs
de réponse, et 6 pages qui ont leur propre palette (`3e_C1.5`, `5e_C1.3`, les deux pages de `4e_C1.4`, la carte des
représentations, le TP des algorigrammes de `4e_C6.2`) ; **76 pages sans palette** (J2) ; **568 couleurs écrites en dur**
(hors `:root` et hors impression), dont **367 isolées** (deux pages au plus).

**Fait le 05/12/2026 (mise en œuvre décidée par Pascal)** : les quatre sources (`kit.css` des ateliers des
représentations, `gabarit_style.css` des ateliers de planification et de CAO, `_outils/dnb_gabarit.html`) et les pages
qu'elles engendrent passent aux couleurs de la palette pour les champs de réponse ; les six palettes propres sont
alignées ; générateurs relancés sans aucune autre différence ; **J1 : 107 → 0**. Restent : les 76 pages sans palette
(à juger) et les 367 couleurs isolées.

## 2. Corriger, dans cet ordre

1. **Les générateurs** qui posent une variante (les 42 pages des champs) : une correction, une régénération, un banc.
2. **Les six palettes propres** : remplacer leurs valeurs par celles de la palette ; regarder la page à 390 px (une
   teinte de fond change le contraste de tout le reste : `controle_texte_visible.mjs` lit chaque texte,
   volets et séances fermés compris ; `controle_axe.mjs` ne voit que la page telle qu'elle s'ouvre ;
   `controle_contraste_liens.mjs`, les liens cliqués et le papier).
3. **Les couleurs isolées** les plus visibles (titres, encadrés, flèches) : `var(--nom)` au lieu de la valeur.
   Les couleurs d'un schéma SVG peuvent rester écrites (le SVG doit s'imprimer seul) **si** ce sont les valeurs de la
   palette.
4. Les pages sans palette (J2) : à juger — une page de renvoi, un document enseignant, une page générée sans style
   n'ont pas à la porter.

## 3. Les couleurs qui enseignent — ne jamais les détourner

| Rôle | Nom | Valeur |
|---|---|---|
| énergie (flèches des chaînes, n°6, n°310) | `--energie` (`--nrj` dans les synthèses) | `#ffb454` |
| ALIMENTER · DISTRIBUER · CONVERTIR · TRANSMETTRE | `--ali` · `--dis` · `--conv` · `--tra` | voir la palette |
| ACQUÉRIR · TRAITER · COMMUNIQUER | `--acq` · `--trt` · `--com` | voir la palette |
| code : variables, mots-clés, chaînes, nombres, opérateurs (n°13) | `--hl`, `--head`, `--ok`, `--energie`, `--warn` | voir la palette |
| réussite · attention · erreur | `--ok` · `--warn` · `--err` | voir la palette |

Une couleur ne porte jamais seule un sens : un texte ou une forme le dit aussi (WCAG 1.4.1 ; `better-colors`).

## 4. La police Luciole : un essai en classe avant toute décision

Luciole est conçue pour les lecteurs malvoyants (licence Creative Commons Attribution 4.0). Elle n'est sur aucun
registre de paquets : Pascal télécharge l'archive sur le site de ses auteurs et la dépose dans
`_ressources-communes/polices/luciole/` avec sa licence.

Protocole (une séance, deux classes du même niveau, ou deux moitiés de classe) :
1. Une page pilote porte un bouton « Aa » qui bascule entre la police du système et Luciole (choix gardé dans le
   navigateur, `try/catch` ; la page reste entière sans la police).
2. La police est **embarquée** dans la page pilote (base64), pour qu'elle se lise hors ligne (n°305) ; le poids est
   compté dans le rapport.
3. Mesure : temps pour lire la consigne d'un même écran, nombre de « je n'ai pas compris la consigne », préférence des
   élèves (« laquelle se lit le mieux ? »), sur feuille de brouillon.
4. Décision de Pascal après l'essai : garder (vague sur le site), laisser en option, ou abandonner.

## 5. L'échelle des tailles et des espaces — pour toute page neuve (audit design du 21/12/2026, chantier D3)

Une couleur dit la même chose partout ; une **taille** aussi. Mesure du 21/12/2026 (`audit_design.mjs`, 69 séquences et
TP) : 57 pages portent plus de 8 tailles de police (médiane 11, jusqu'à 15) ; 63 pages ont des espaces de carte hors
d'une échelle de 4 px — presque toujours les mêmes trois valeurs du gabarit, 6, 10 et 14 px. L'élève ne voit pas « 11
tailles » : il voit une page où rien ne dit ce qui compte.

**Cinq tailles, pas une de plus** (en `rem` ou en `em` du corps ; le corps fait 16 px au moins, T1) :

| Rôle | Taille | Pour |
|---|---|---|
| petit | `0.85rem` | une mention, une légende, une unité — **jamais une consigne**, et `1rem` sous 480 px (bloc `lisibilite-ecran`) |
| corps | `1rem` | tout ce qui se lit : consigne, question, proposition, aide |
| appui | `1.15rem` | `h3`, un chiffre à retenir, le libellé d'un bouton principal |
| titre | `1.35rem` | `h2` |
| page | `1.6rem` | `h1` (au téléphone : jamais plus petit que le `h2` — vu le 21/12 sur Book Train et le TP algorigrammes) |

L'ordre se tient à toutes les largeurs : `h1` ≥ `h2` ≥ `h3` ≥ corps (H2 de l'outil). Deux familles au plus : celle de la
page et une à chasse fixe, la même partout (`ui-monospace, Consolas, Menlo, monospace`) ; un bouton, un champ, une liste
**héritent** (`font-family: inherit`), sinon le navigateur leur donne Arial (T5).

**Six espaces** : `4 · 8 · 12 · 16 · 24 · 32 px`. 4 entre une icône et son mot ; 8 entre deux éléments d'un même groupe ;
12 à 16 dans une carte ; 24 entre deux cartes ; 32 entre deux parties. Ce qui va ensemble est plus proche que ce qui est
séparé — c'est l'espace, pas un filet, qui dit le groupe. Une ligne de texte courant tient en 75 caractères au poste
(`max-width: 75ch` sur le conteneur de lecture, pied de page compris, T2).

**44 px pour ce qui se touche** (`pointer: coarse`) : le bloc `lisibilite-ecran` le pose pour les commandes communes ;
un composant dessiné petit (repère d'un film, case d'une chaîne) garde son dessin et reçoit une zone transparente
(`::after`), jamais un redessin.

**À qui cela s'applique.** À toute page **neuve** et à tout gabarit ou générateur **quand un lot le reprend**. Les pages
existantes ne bougent pas pour cela seul : passer 63 pages de 14 à 16 px d'espace coûterait 63 relectures d'écran pour un
gain que personne n'a mesuré en classe. Une page reprise pour une autre raison rentre dans l'échelle au passage.

```bash
node _outils/audit_design.mjs <page>… --detail   # T4 tailles (≤ 8 toléré, 5 visé), T5 familles, H2 ordre des titres, E1 espaces, T2 longueur de ligne
```

Ce que la mesure ne voit pas : si la taille choisie dit le bon rôle (un « petit » sur une consigne passe le compte et
rate l'élève) — c'est la lecture à l'œil du skill `audit-design-neuf-regards`.

## 6. Livrer

- Le relevé avant / après de `controle_jetons_couleurs.py` (pages du lot en `--strict`).
- Pour une page neuve : le relevé `audit_design.mjs --detail` (T4, T5, H2, E1 de la page).
- Captures à 390 px avant / après de chaque page dont la palette change (n°5 : la forme d'un bloc lu par l'élève).
- `revue-ecran-trois-tours`, puis `verifier-avant-de-dire-fini`.
