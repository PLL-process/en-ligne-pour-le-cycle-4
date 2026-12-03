# Chaîne en ligne — une chaîne se lit de gauche à droite, sur tous les écrans

Règle d'or n°376 (03/12/2026). Pascal : « adopter une seule convention, la chaîne d'énergie doit être horizontale : si
on leur montre des chaînes horizontales, verticales, etc., à un moment ils ne sauront plus quoi faire ».

Jusqu'au 03/12/2026, une même chaîne changeait de sens selon l'écran : en ligne à l'ordinateur, en colonne au
téléphone (le lecteur pas à pas du lampadaire, les chaînes à compléter, les chaînes écrites en HTML des synthèses), et
deux figures fixes étaient dessinées en colonne (le Book Train, le ventilateur). Désormais une chaîne se lit en ligne
partout, comme au brevet et dans les manuels. La convention de la n°6 reste : l'information en haut, l'énergie en bas,
l'ordre qui descend d'une chaîne à l'autre.

## Ce que voit l'élève au téléphone

- La chaîne garde une taille lisible : son plus petit texte à 12 px.
- Son cadre défile de côté (au doigt, ou aux flèches du clavier quand il a le focus) ; **la page, elle, ne défile pas**
  (n°370).
- Une phrase, sous le cadre, seulement quand la chaîne dépasse : « ⟷ La chaîne est plus large que ton écran : fais-la
  glisser de côté, ou tourne ton téléphone pour la voir en entier. »
- Le bord du côté où la chaîne continue s'estompe.
- Dans le lecteur pas à pas et dans la chaîne à compléter, le bloc ou la case de l'étape est amené au milieu du cadre.
- À l'ordinateur, rien ne défile : le dessin ne défile pas tant que son plus petit texte garde 10 px.
- Sur le papier, le cadre s'efface : la chaîne tient dans la largeur de la page.

## Les pièces

| Fichier | Rôle |
|---|---|
| `cel.css` | le cadre `.cel` qui défile de côté, ses bords estompés, la phrase `.cel-indice`, l'impression |
| `cel.js` | `ChaineEnLigne.suivre(cadre)` (focus, rôle, nom, phrase, bords), `ChaineEnLigne.montrer(cadre, x0, x1)` (amène une plage au milieu, sans animation sous « mouvement réduit »), `ChaineEnLigne.tout()` (tous les `.cel` de la page, au chargement) |
| `poser.py` | pose le bloc (CSS + JS, entre deux marqueurs) avant `</head>` dans chaque page qui en a besoin |
| `../controle_chaines_en_ligne.py` | le contrôle de la règle : aucune chaîne en colonne (SVG fixes, moteurs, déclarations, CSS), le bloc posé et à jour |
| `../tests_controle_chaines_en_ligne.py` | son banc (13 cas, codes 0/1/2) |

Une page a besoin du bloc quand elle porte un cadre `class="… cel …"`, une chaîne à compléter (`data-cac=`) ou une
chaîne pas à pas (`ChainePasAPas(`). Les deux moteurs (`_outils/chaine_a_completer/chaine.js` et le lecteur
`5e/5e_C4.1/_generation/chaine_pas_a_pas/moteur_chaine.js`) appellent `ChaineEnLigne` s'il est là.

## Écrire une chaîne en HTML (synthèse)

`data-cel-nom` donne au cadre le nom que lit un lecteur d'écran ; sans lui, le cadre s'appelle « Le schéma des
chaînes, qui défile de côté ».

```html
<div class="cel fonctions" style="grid-template-columns:…"> … </div>

<p class="ce-rang">Chaîne d'énergie</p>
<div class="cel ce-cadre" data-cel-nom="La chaîne d'énergie, qui défile de côté">
  <div class="ce"> … </div>
</div>
```

Puis :

```bash
python3 _outils/chaine_en_ligne/poser.py --site               # poser ou mettre à jour le bloc partout
python3 _outils/chaine_en_ligne/poser.py --verifier --site    # le bloc est-il là et à jour ? (codes 0/1/2)
python3 _outils/controle_chaines_en_ligne.py                  # aucune chaîne en colonne (codes 0/1/2)
python3 _outils/tests_controle_chaines_en_ligne.py            # le banc du contrôle
```

## Ce qui ne change pas

- La convention de la n°6 (l'information en haut, l'énergie en bas, l'ordre qui descend) et celle de la n°310
  (fonctions dans les blocs, composants dessous, formes d'énergie sur les flèches).
- Une branche reste une branche : la batterie sous son régulateur (STOCKER), plusieurs sources empilées devant un
  même DISTRIBUER. Le contrôle ne les prend pas pour une colonne.
- Une figure fixe trop large pour le téléphone s'ouvre à la loupe, comme avant.

## Ce que le contrôle ne voit pas

Une chaîne dessinée en image matricielle (PNG, JPG) ; un SVG dont les blocs sont placés par des transformations ; une
chaîne écrite en HTML sous une autre forme que `.fonctions` ou `.ce`. La balayeuse du navigateur (skill
`balayage-navigateur`) et la revue d'écran à 390 px restent le filet.
