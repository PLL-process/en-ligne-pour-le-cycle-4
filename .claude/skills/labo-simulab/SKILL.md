---
name: "labo-simulab"
description: "Poser dans une page du dépôt un labo SimuLab : un objet dessiné en code, en perspective, piloté pas à pas par un essai prédit (prévoir, essayer, constater). À utiliser quand un mécanisme se comprend en le regardant bouger et qu'un nombre change ; pas pour une chaîne, un schéma du programme ni un film."
---

# Labo SimuLab — un dessin piloté par un essai prédit

Né le 05/12/2026 (Pascal : « sers-toi de SimuLab et des autres pour innover et/ou améliorer les séquences »). Trois labos
au dépôt : le sonar du mBot2 (`3e_C9.1`, PR #1109), la casquette imprimée (`3e_C7.7`, PR #1110) et la pince qui écrase
(`4e_C9.1`, Bonus, PR #1119). Moteur : `_outils/simulab/` (MIT, @0xKapri) ; mode d'emploi technique :
`_outils/simulab/README.md`. Ce skill dit **quand** et **comment** poser un labo, avec les leçons de ces trois-là.

Un labo est l'un des visuels de la règle n°380 (« l'écran montre ce dont il parle », skill `un-visuel-par-ecran`) :
il se pose **dans** une révision n°378, sur la séquence que la révision a réservée (n°383), jamais en vague à part.

## Quand

- Un objet **bouge** et un **nombre** change avec lui (une distance, un décalage, une force), et la séquence parle déjà
  ce nombre (n°348). Le labo se pose **là où la séquence dit déjà la chose**, pas là où l'idée de départ le plaçait :
  l'imprimante 3D proposée « en 5e » est allée en `3e_C7.7`, qui disait déjà 0,2 mm, 45° et la casquette « velue ».
- **Pas** pour une chaîne d'énergie ou d'information (`chaine-energie-fonctionnelle`, n°376), un algorigramme, un film
  à projeter (`remotion-film-pedagogique`), un objet à faire tourner (`threejs-objet-3d-pedagogique`).
- Un essai prédit existe déjà au même endroit ? Le labo le **prolonge** sans le refaire (n°208) : au mBot2, l'un fait
  varier le mur (14, 15, 16 cm), l'autre le seuil.
- La page a déjà un **banc**, un **établi**, un **film** ou un **objet 3D** qui montre ce mécanisme ? **Pas de labo** :
  on améliore celui qui existe (n°208). Relevé du 05/12/2026, sur les six séquences qui semblaient l'appeler : la
  patère (`5e_C8.2`) et le mât (`3e_C8.2`) ont leur banc d'essai, l'indicateur du hall (`5e_C7.4`) son banc d'énergie,
  l'éclairage du préau (`5e_C7.5`) son établi, le freinage (`5e_C1.2`) ses films, dont les trois freins filmés en 3D, la station
  cyclonique (`3e_C4.3`) son film et son simulateur de conversion. Aucune n'a reçu de labo.

## La recette (dans cet ordre)

1. **Une question, une pièce qui bouge, un nombre**, et la question écrite qui fera conclure (n°177).
2. **Les nombres avant le dessin** : `_generation/simulab/<nom>/model.js`, des fonctions pures. Chaque valeur a sa
   source (de préférence le module du lot : `moyens.py` pour la casquette) ; ce qui n'en a pas est **supposé et dit**
   dans `demo.json` (`note`) et `SOURCES_MEDIAS.md`. **Aucun chiffre sans source vérifiée** : si la page qui le porte
   ne se lit pas, on s'arrête et on demande (la pince du 05/12 a attendu de lire la force de rupture d'un œuf dans
   une étude publiée, 120 œufs mesurés, avant d'avoir son modèle).
3. **Les mêmes nombres et les mêmes mots que la séquence** (n°338) : ni « 48° » à côté d'un « 45° exactement ».
4. **Le dessin** : `demo.js` lit l'état piloté (`window.EXT`) ; ce qui voyage (le son, le fil) se règle sur `age()`,
   qui rend l'image finale sous « moins de mouvement ». Copier `3e_C9.1/_generation/simulab/sonar/` ou
   `3e_C7.7/_generation/simulab/casquette/` ou `4e_C9.1/_generation/simulab/pince/` (deux jauges, sans voyage).
5. **Construire**, puis l'**image fixe** (papier, page sans script, n°176) :
   `node _outils/simulab/tools/build.mjs <lot>/_generation/simulab/<nom> <lot>/Images/labo_<nom>.html`
   `node _outils/simulab/tools/image_fixe.mjs <lot>/Images/labo_<nom>.html <lot>/Images/labo_<nom>_complet.jpg '<état>'`
6. **L'essai** `_generation/essais_predits/<id>.ep` : l'image fixe dans `.ep-scene`, le cadre `<iframe>` créé par le
   script (`?pilote`, `tabIndex = -1`, un `title`), `appliquer(s)` qui envoie l'état et **écrit en HTML** tout ce qui
   compte (mesure, angle, ligne de code surlignée, unités nommées, n°312). Poser avec `_outils/essai_predit/inserer.py`.
7. **Le temps** : l'essai prend sa place dans la séance (≈ 10 min), annoncée dans le bandeau ; le banc du lot qui
   compte les minutes (`reponses_*.json`) se met à jour avec lui.

## Les pièges déjà rencontrés

| Piège | Remède |
|---|---|
| Les étiquettes du canvas tombent sous 3 à 5 px au téléphone | sous 560 px, `drawNotes` ne dessine rien et le décor n'écrit rien (`ETROIT()`) ; la page écrit tout ; `banc_essai_predit.mjs` mesure désormais les lettres des canvas, cadres compris |
| Deux étiquettes se chevauchent, ou une étiquette couvre la pièce | tout le texte du dessin en colonne, dans un coin vide ; revoir sur une planche de captures (quatre états, `image_fixe.mjs`) |
| La page du labo ouverte seule échoue aux contrôles (pas de `<h1>`, licence, 16 px au toucher) | le gabarit `kit/index.html` les porte ; ne pas l'alléger |
| Le crédit du moteur parle du « dépôt » | n°309 : en mots d'élève (`controle_regles_visibles.py`) |
| Le banc du lot prend le blanc « ________ » du moteur des essais pour un marqueur de gabarit | motif `__[A-Z0-9][A-Z_0-9]*__` (corrigé dans 17 bancs le 05/12/2026) |
| L'outil plante sous Windows (`C:\C:\…`) | `fileURLToPath`, jamais `.pathname` (n°382, `controle_chemins_windows.py`) |
| La page du labo s'imprime noir sur noir (le lien de licence disparaît) | le gabarit `kit/index.html` passe la page en blanc à l'impression (05/12/2026) ; un labo se vérifie aussi par `controle_impression.mjs` |
| Le contrôle du Bonus compte un défi de trop | une consigne d'essai posée dans le Bonus ne commence pas par « 1. » : `controle_bonus_corrige.py` y lit un défi |

## Vérifier avant de livrer

`controle_essai_predit.py` · `banc_essai_predit.mjs <page>` (1 280 et 390 px, moins de mouvement, rechargement,
impression, lettres des canvas) · le banc du lot · `controle_page_ouverte.mjs --axe` et `controle_axe.mjs` sur la page
**et** sur `Images/labo_<nom>.html` · `controle_hors_ligne.mjs` · `controle_mode_mission.py` (les `labo_*` en sont
exemptés) · `controle_impression.mjs` (il lit tout le site, labos compris) · `controle_bonus_corrige.py` si l'essai
va dans un Bonus · puis la revue des captures à 390 px.
