---
name: schema-a-completer
description: Faire travailler l'élève DANS un diagramme FAST, un algorigramme ou un schéma de réseau, puis mettre sa production à l'essai sur un jumeau numérique réaliste (clé de voûte n°386, Pascal, 10/12/2026) — moteur `_outils/schema_a_completer/`, gain de place, une question qui retrouve sa correction par son numéro, un réseau montré comme Packet Tracer le dessine. À utiliser pour tout exercice qui fait compléter ou lire un FAST ou un algorigramme, à chaque audit d'une telle page, et en écrivant une séquence neuve.
---

# Le schéma est la question, le jumeau la met à l'essai (n°386)

Décision de Pascal du 10/12/2026, sur un atelier d'algorigramme fait avec une autre IA : l'élève touchait la case en
pointillés du dessin, choisissait son étiquette, la voyait écrite dans la forme, puis faisait tourner **son**
algorigramme sur un banc (49, 50, 51 lux) à côté d'un lampadaire qui s'allumait. « Pour tous les diagrammes FAST,
dans cette séquence ainsi que dans les autres, j'aimerais employer cette méthode. » Puis : « un gain que je trouve aussi
est d'incruster un jumeau numérique, de préférence d'apparence réaliste, et un gain d'espace sur la page » ; « des
questions ne trouvent pas immédiatement leur correction » ; « les schémas qui devraient être réalisés avec Packet
Tracer ». Les règles d'or du journal priment sur ce skill ; il précise la clé 9 (n°385) et la clé 6 (n°333).

## Les cinq points

1. **On complète dans le schéma.** Les cases sont les formes du dessin (losange de test, parallélogramme d'entrée ou de sortie, rectangle de calcul, case d'une
   solution technique, bloc d'une chaîne). Étiquettes dans une réserve collée sous le dessin ; toucher l'étiquette puis
   la case, ou la case puis l'étiquette, ou glisser ; au clavier, Entrée puis Entrée. **Jamais de fenêtre modale**
   (`<dialog>` ouvert par `showModal`, n°188) : la palette de l'atelier d'origine en était une. Les boutons radio
   restent dessous, comme données (sauvegarde, vérification, mode mission, papier) — jamais de `<select>` (n°300).
2. **Un jumeau met la production de l'élève à l'essai.** Algorigramme : le banc exécute le dessin de l'élève sur les
   cas limites du cahier des charges (49 / 50 / 51 lux ; 35 / 45 % avec l'état d'avant), allume le chemin suivi, dit ce
   que fait l'objet et le compare au cahier des charges, cas par cas, **sans jamais donner l'étiquette attendue** ; il
   ne compte pas dans le score (la vérification de la page le fait, n°340). Le jumeau a l'apparence de l'objet réel :
   le rendu 3D du dépôt quand il existe (`Images/*_3d*.jpg`), dont la page anime l'état (la lampe s'allume, le ciel
   suit la luminosité). FAST : « Lire mon FAST » écrit ce que dit SON diagramme dans les deux sens.
3. **On gagne de la place.** Dessin et banc côte à côte sur grand écran, l'un sous l'autre au téléphone ; le dessin
   garde 12 px de texte et défile de côté (comme la chaîne, n°376) ; ce qui sert moins se replie (n°377).
4. **Une question retrouve sa correction tout de suite.** Chaque question d'une activité porte un numéro ; sa
   correction porte le même, dans la même activité, juste après la vérification.
5. **Un réseau se montre tel que l'élève le construit** : une capture de Packet Tracer (n°308 : un bloc ne se dessine
   pas, il se capture), avec le fichier `.pkt` quand l'activité le fait construire. Devenu le 11/12/2026 la clé de
   voûte n°389 : la session pilote elle-même Packet Tracer sur le PC de Pascal, construit, capture et pose — skill
   `reseau-packet-tracer`, contrôle `controle_reseau_packet_tracer.py`.

## Écrire un schéma à compléter

```html
<div class="sac" data-sac='{"cases": {"c-test": "q-test", "c-oui": "q-oui"}, "banc": { … }}'>
  <figure><svg viewBox="…"> <polygon id="c-test" class="case" …/> … </svg></figure>
  <figure id="jumeau-lampadaire" class="jumeau-…"> <img src="Images/lampadaire_3d_sans_numeros.jpg" alt="…"> … </figure>
  <div class="sac-questions"> <fieldset class="qcm-groupe" id="q-test"> … </fieldset> … </div>
</div>
```

- Le mode d'emploi complet (`cases`, `auto: "miroir"`, `ecrire`, `reutilisables`, `lecture`, `banc` : `debut`,
  `noeuds`, `traits`, `sens`, `entrees` et `cas`, `etat`, `memoire`, `attendu`, `jumeau`) est en tête de
  `_outils/schema_a_completer/schema.js` ; le modèle complet est `_outils/schema_a_completer/exemple.html`.
- Les étiquettes : les mêmes propositions dans chaque groupe, une ou deux de trop, plausibles (n°341) — pour un
  algorigramme, un test au seuil faux (≤ au lieu de <), une action contraire.
- Le cahier des charges du banc (`attendu`) : les cas limites de la consigne, écrits dans la consigne avec les mêmes
  nombres (clé 7). Le contrôle exige qu'il **discrimine** : une façon de remplir le satisfait, une autre non.
- Le FAST des ateliers du thème 1 : le générateur pose `data-sac='{"auto": "miroir", "lecture": …}'` autour de tout
  exercice FAST à cases ; une page engendrée se corrige dans son générateur (n°283).
- Poser le moteur : `python3 _outils/schema_a_completer/poser.py <page>`.

## Vérifier

```bash
python3 _outils/controle_schema_a_completer.py              # tout le site : bloc à jour, cases, banc qui discrimine, pas de modale
node _outils/schema_a_completer/banc_schema.mjs [pages]     # gestes, jumeau, 390 px, papier
```

Puis les contrôles habituels de la page (squelette, page ouverte, élève qui ne lit pas, mode mission, aération) et une
revue d'écran à 390 et 1 280 px (skill `revue-ecran-trois-tours`). Le registre de l'audit :
`docs/chantiers/AUDIT_SCHEMA_A_COMPLETER.md` (une ligne par exercice : fait, à faire, tenu par une autre session).
