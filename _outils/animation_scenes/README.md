# Animations « par scènes »

**Demande de Pascal, 03/12/2026 :** des animations « comme pour la mesure de l'air de Chengdu » dans les séquences
de réseau, ancrées en Martinique, avec des comparaisons de valeurs d'autres pays.

Chengdu (5e_C1.1) et le lampadaire (5e_C4.1) ont chacun leur moteur écrit à la main. Ici, une animation est une
**fiche** : on écrit ses étapes et son dessin, le moteur fait le reste. Le lecteur pas à pas commun
(`_outils/lecteur_pas_a_pas/`) reste la seule source des étapes, de la voix, de « Regarder », du mouvement réduit,
de l'impression et du lien direct.

## Les quatre animations (04/12/2026)

| Animation | Page | Étapes | Comparaison entre pays |
|---|---|---|---|
| `deux-adresses-pas-a-pas` | 5e_C4.7, séance 3 | 9 | adresses publiques pour 1 000 habitants |
| `aller-retour-pas-a-pas` | 3e_C4.7, séance 1 | 9 | aller-retour d'un message vers Paris, et depuis la Martinique |
| `trois-adresses-pas-a-pas` | 4e_C4.7, séance 3 | 8 | temps de réponse d'un ping |
| `site-voit-pas-a-pas` | 4e_C1.4, séance 3 | 8 | âge pour accepter seul l'usage de ses données |

## Ajouter une animation

1. Dans le `_generation/` du lot, un dossier avec :
   - `animation.json` : `id` (« …-pas-a-pas »), `page`, `intro`, `vue`, `scenes` (`t` titre, `p` phrase lue et dite,
     `d` description pour un lecteur d'écran), et au besoin `prediction`, `trajets`, `textes`, `tache`, `source`,
     `onglet` (l'id de l'onglet de la séance), `voix` (préfixe des fichiers `Audio/…`, une fois les prises faites) ;
   - `dessin.svg` : l'intérieur du dessin. Chaque partie dit de quelle étape à quelle étape elle se montre
     (`data-de`, `data-a`). Cadre de 400 unités de large : texte de 16 unités, petit texte de 13,5.
2. Dans la page, à l'endroit voulu : `<!-- animation-scenes « id » : ici -->`.
3. `python3 _outils/animation_scenes/poser.py <dossier>` : pose le bloc, le moteur et le lecteur commun.
4. `python3 _outils/animation_scenes/poser.py --verifier` : chaque bloc est celui que sa fiche engendre.
5. `python3 _outils/lecteur_pas_a_pas/banc_lecteur.py <dossier du lot>` : l'animation se parcourt, à 1 280 et
   390 px, sous « moins de mouvement », s'imprime et s'ouvre par son lien.
6. Regarder chaque étape à 390 px (une planche par animation est rangée dans son dossier).

**Corriger une animation** : modifier la fiche ou le dessin, relancer `poser.py`. Ne jamais corriger dans la page.
**Corriger le moteur** : `moteur.css`, `moteur.js`, puis `poser.py` sur chaque dossier (`--verifier` les nomme).

## Ce que le moteur ajoute au lecteur

- **Un trajet** : une enveloppe suit une ligne brisée pendant une étape, une seule fois (aucune boucle).
- **Un texte qui change** pendant une étape : l'adresse écrite sur l'enveloppe, un compteur qui monte.
- **Une prédiction** : l'élève choisit avant de voir ; « ▶ Regarder » s'y arrête ; l'étape suivante lui répond.
- **Une tâche finale**, à la dernière étape.
- Sous « moins de mouvement », chaque étape montre son image fixe. À l'impression : le dessin et la liste des étapes.

## La voix

`python3 _outils/animation_scenes/voix.py <dossier>` écrit `Audio/<préfixe>1…N` (`.ogg` et `.mp3`) dans le lot :
voix de synthèse SIWIS (Piper), mêmes réglages et même chaîne audio que le lampadaire (5e_C4.1). Le dossier de
l'animation porte `voix.json` : pour chaque étape, « dit » (la phrase affichée) et, s'il le faut, « envoye » (le
texte donné à la voix). Le script refuse un « dit » qui n'est plus la phrase de la fiche, et un modèle d'une autre
empreinte.

**Une étape trop rapide** (Pascal, 05/12/2026, étape 8 de 3e_C1.5 : « Trop rapide ») : Piper enchaîne les phrases
presque sans souffle. On coupe l'énumération en phrases dans « envoye » et on ajoute `"pause": 450` (millisecondes,
de 100 à 1 500) : un silence entre deux phrases. Les réglages de la voix ne changent pas ; l'étape passe de 137 à 119
mots par minute.

Avant une prise : `voix.py <dossier> --phonemes` montre ce que la voix prononcera. Relevé du 04/12/2026 :

| Écrit | La voix disait | Écrit pour la voix |
|---|---|---|
| `192.168.10.40` | « cent quatre-vingt-douze **mille** cent soixante-huit… » | `192 point 168 point 10 point 40` |
| `millisecondes` | « milli**z**gonde » | `milli-secondes` |
| `2 × 6 900 = 13 800` | le « = » n'était pas dit | `2 fois 6900 égale 13800` |
| `ping`, `box`, `cookie` | voyelles anglaises | `pinng`, `boxe`, `couki` |
| `Reply from`, `Request timed out` | « repli from », phonèmes anglais | `riplaï fromm`, `ricouèste taïmde aoute` |

Après la prise : `python3 _outils/mesurer_voix.py` (débit, étape par étape) et le banc du lecteur (chaque étape a
ses deux fichiers).

## Ce qui n'est pas vérifié

- La voix : les prises du 04/12/2026 ont été écoutées et validées par Pascal le 05/12/2026. Une prise refaite
  (`voix.py --scene N`) redevient « non écoutée » jusqu'à sa propre écoute.
- Les étapes autres que la première ne passent pas par `controle_schemas.mjs` : elles se regardent sur la planche.
- Que l'animation aide l'élève : cela se regarde en classe.
