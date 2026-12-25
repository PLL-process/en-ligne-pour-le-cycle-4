# Essai prédit — prévoir, essayer, constater

Né le 05/12/2026 de l'audit ChatGPT des animations du site (cinq messages, relus point par point avec le skill
`relire-un-audit-externe`). Son idée transversale : **garder la prévision de l'élève visible après l'essai**. Pascal :
« installe tout et effectue les modifications ».

Le moteur sert les règles déjà en vigueur, il n'en crée pas : n°374 (on prévoit avant d'essayer ; prévisions justes et
essais se comptent à part), n°175 (rien ne se joue seul), n°176 (l'image finale est complète), n°177 (l'animation
prépare la réponse écrite, elle ne la donne pas), n°119 et n°178 (une phrase dit ce qui change), n°305 (aucun réseau),
n°358 (on imprime ce qu'on vient de faire), n°376 (une chaîne reste en ligne, son cadre `.cel` défile au téléphone).

## Ce que voit l'élève

1. Le réglage de l'essai (« Le soleil se couche. Le secteur reste disponible. »).
2. **Sa prévision** : des boutons de choix. « ⏭ Un pas » et « ▶ Jouer l'essai » restent fermés tant qu'il n'a pas
   choisi ; au premier pas, la prévision se fige.
3. Chaque pas change le dessin **et** écrit sa phrase (zone `aria-live`).
4. Le constat : « Ta prévision : … ✔ / ✘ », « Ce qui s'est passé : … », puis un « 👀 » qui dit où regarder si la
   prévision était fausse.
5. Le journal des essais, et deux comptes séparés : essais faits, prévisions justes.
6. Sous la figure, une **question écrite** (zone de réponse, version étayée n°31, deux aides, correction complète) : c'est elle qui fait
   conclure. L'animation ne donne pas cette réponse.

Sur le papier : le panneau disparaît, la liste des essais (avec ce que l'élève a prévu et vu) s'imprime sous le dessin,
dans l'état `imprimer`. Sans script : le dessin dans son image complète et un paragraphe `.ep-sansjs`.

**Un bouton fermé répond** (10/12/2026). Pascal, sur le TP du socle rouvert dans Edge : « les boutons ne fonctionnent
pas ». La page avait repris ses essais d'une visite d'avant, tous faits : prévisions figées, « Un pas » fermé, et rien
ne le disait. Depuis, un bouton fermé l'est par `aria-disabled` (il reste touchable, le lecteur d'écran le dit
indisponible) et le toucher dit pourquoi, en montrant où aller : la prévision (« Choisis d'abord ta prévision »),
« Essai suivant › », ou « ↺ Tout recommencer ». Une page reprise d'une visite d'avant l'annonce : « Tu reprends où tu
t'étais arrêté·e : 3 essais faits sur 3. Pour tout rejouer… ». Le banc le vérifie (il échoue sur l'ancien moteur).

## Les fichiers

| Fichier | Rôle |
|---|---|
| `essai-predit.js` | le moteur : `EssaiPredit(figure, options)` |
| `essai-predit.css` | l'habit (couleurs de la page, cibles de 44 px, 390 px, impression, mouvement réduit) |
| `poser.py` | pose le moteur (CSS + JS, entre deux marqueurs « essai-predit v1 ») avant `</head>` |
| `inserer.py` | pose ou met à jour le bloc d'un essai (`_generation/essais_predits/<id>.ep`) dans sa page, puis le moteur. Il refuse d'effacer ce qu'un autre outil a posé dans le bloc (voix, reliefs, film, objet 3D) ; `--verifier` compare chaque page à sa source |
| `banc_essai_predit.mjs` | le banc : joue chaque figure comme un élève, à 1 280 et 390 px ; à 390 px, aucune lettre du dessin sous 10 px — SVG, et depuis le 05/12/2026 les `<canvas>`, cadres compris (labos SimuLab) |
| `../controle_essai_predit.py` | le contrôle : moteur à jour, dessin, repli, mémoire, question écrite (aide, correction) |

La source d'un bloc a l'extension `.ep` (un fragment HTML) : les contrôles du site ne la lisent pas comme une page.

## Écrire un essai

```html
<figure class="ep" id="ep-mon-essai">
  <figcaption class="ep-titre">🔬 …</figcaption>
  <div class="ep-scene"> le dessin, dans son image complète (svg, ou html + svg) </div>
  <p class="ep-sansjs">ce qu'on fait sans le script</p>
  <input type="hidden" id="ep-mon-essai-memoire" data-ep-memoire>
  <div class="ep-panneau"></div>
</figure>
<div class="ep-question-ecrite" data-ep="ep-mon-essai">
  … la question (avec son rappel 📌), <textarea id="…-rep">, <details class="etayage">, <details class="aide">×2, <details class="correction"> …
</div><!-- /ep-question-ecrite -->
<script>
EssaiPredit(document.getElementById("ep-mon-essai"), {
  depart: {…},                 // l'état de départ du dessin
  imprimer: {…},               // l'état montré sur le papier
  appliquer: function (s) {…}, // dessine l'état s
  cle: "…",                    // facultatif : page qui ne ramasse pas ses champs (un TP) — préfixe que son « Effacer » efface
  essais: [{titre, reglage, depart, question, choix: […], juste: 1,
            etapes: [{etat: {…}, texte: "…", voir: [x0, x1]}, …],   // ou une fonction du choix
            observe, constat, regarde}]                            // chaînes ou fonctions du choix
});
</script>
```

- Chaque `etat` est un **changement** : il s'ajoute aux précédents (le moteur rejoue l'essai depuis `depart`).
- `voir` (unités du `viewBox`) : au téléphone, le cadre `.cel` d'une chaîne amène cette zone au milieu.
- `juste` : un rang, une fonction du choix, ou `null` (un ressenti, sans bonne réponse).
- La mémoire : un champ caché que la sauvegarde de la page ramasse (`input[id]`). Une page qui ne ramasse que les champs
  texte de `<main>` reçoit `<input type="text" hidden …>` ; une page qui ne ramasse que ses `textarea` reçoit
  `<textarea hidden … aria-hidden="true">` ; une page qui ne ramasse rien (TP) donne `cle`.
- Un essai **en temps réel** (Hangzhou : attendre devant une borne) donne `jouer(ctx, fini)` à la place de `etapes` ;
  l'élève agit dans le dessin par des boutons `[data-ep-action]` (le banc y appuie). Sans `question`, l'essai est un
  ressenti : rien n'est compté juste ou faux.

Dans un **TP de prise en main** (atelier CAO), la règle n°81 interdit toute question de cours : la figure porte
`data-ep-tp="<raison>"`, ses prévisions portent sur ce que fera le logiciel, et il n'y a pas de question écrite — le
geste dans le logiciel, à l'étape suivante, tient lieu de réponse. `verif_guidage.py` de l'atelier le vérifie aussi.

Puis :

```bash
python3 _outils/essai_predit/inserer.py <page.html> _generation/essais_predits/<id>.ep --avant "<repère unique>"
python3 _outils/controle_essai_predit.py
node _outils/essai_predit/banc_essai_predit.mjs <page.html> --captures <dossier>
```

**Corriger le moteur** : modifier `essai-predit.js` ou `.css`, puis `poser.py` sur chaque page qui le porte (le contrôle
les nomme), puis le banc.

## Les essais, au 05/12/2026 (quinze)

| Page | Essai | Ce que l'élève explique |
|---|---|---|
| `3e_C4.1` séance 1 | La nuit tombe, le secteur se coupe | pourquoi la batterie ne se décharge qu'au 2ᵉ essai (DISTRIBUER choisit la source) |
| `3e_C4.1` séance 2 | Deux batteries identiques | puissance (W) et énergie (Wh) : 12 Wh des deux côtés, pas à la même vitesse |
| `5e_C5.1` séance 3 | D'où vient le trou ? | enlever ou ajouter de la matière : la fabrication, pas le trou fini |
| `3e_C4.8` activité 5 | La route du retour | « délai dépassé » ne prouve pas que la demande n'est pas arrivée |
| `4e_C6.2` TP, Bonus | Deux stores, une rafale | choisir l'essai qui peut révéler l'erreur |
| `3e_C6.2` entraînement DNB | La rafale que la station n'a jamais vue | ce qui se passe entre deux mesures |
| `5e_C1.1` avant le tableur | Le tableau est bien trié… mais dit-il encore vrai ? | trier une colonne seule sépare la mesure de son jour |
| `5e_C2.1` | Même téléphone, même vélo… pourquoi reste-t-il verrouillé ? | il manque une donnée (l'identifiant), pas un objet |
| `4e_C2.1` séance 3 | Deux bornes, la même attente (temps réel, `[data-ep-action]`) | le retour d'information réduit l'incertitude, pas la durée |
| `4e_C9.1` séance 3 | À 40 %, la pompe est-elle allumée ou éteinte ? | entre les deux seuils, la pompe garde son état (hystérésis) |
| `3e_C9.1` TP mBot2, séance 2 | D'où vient le nombre `d` ? (dessin SimuLab piloté, `_outils/simulab/`) | le capteur divise l'aller-retour par 2 ; le seuil change la décision, pas la mesure |
| `3e_C7.7` séance 3 | La casquette tiendra-t-elle ? (dessin SimuLab piloté) | au-delà de 45°, le cordon ne repose plus sur la couche du dessous ; l'angle du dessin plutôt que des supports |
| `3e_C9.1` TP mBot2, séance 2 | 14, 15, 16 cm : le robot s'arrête-t-il ? | `<` exclut le seuil, `<=` l'inclut |
| atelier CAO, TP du dé (5e), palier 6 | Même angle, deux points, « Voir en coupe » | TP (`data-ep-tp`) : la coupe prouve ce que la vue de face ne montre pas |
| atelier CAO, TP du socle (4e), palier 9 | Quel volume va disparaître ? | TP (`data-ep-tp`) : la cible perd la matière ; le jeu élargit le creux, pas le dé |

Les deux TP de l'atelier CAO sont engendrés : leur scénario porte `"essai_predit": "<id>"` sur le palier, et
`build_tp.py` pose le bloc et le moteur. Le TP mBot2 rend ses champs gardés à l'évènement `load` : son essai démarre
juste après (`setTimeout` dans `load`), sinon le moteur lisait une mémoire encore vide.

## Non vérifié

La fluidité sur les vieux postes du collège ; un lecteur d'écran réel ; un élève.
