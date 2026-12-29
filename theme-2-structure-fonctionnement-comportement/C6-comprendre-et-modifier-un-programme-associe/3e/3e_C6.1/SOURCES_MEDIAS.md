# Sources des médias — Lot 3e_C6.1 + C6.3 « Programmer l'alerte »

Tous les médias sont des **créations originales** (règle images v2 : image-objet).
Aucune image de manuel, de Google Images ou de site tiers ; aucun hotlinking.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/programme_entrees_sorties.svg` | SVG original (Fable) | image-objet : entrées/sorties à identifier (act. 1, QCM) — mots corrigés le 22/11/2026 (audit) : mesure, paramètre, état, décision ; le message est « Vigilance violette » comme dans le programme (il disait « ALERTE… ») ; `True` (il disait « vrai ») ; l'extrait de code en Python | CC0 | ~7 Ko |
| `Images/programme_entrees_sorties_muet.svg` | SVG original (Fable) | image-objet : entrées/sorties à identifier (act. 1, QCM) | CC0 | version **muette** de `programme_entrees_sorties.svg` (les six données en « ? »), affichée avec les questions de l'activité 1 — règle d'or n°331, 15/11/2026 ; la version complète est dans la correction |
| `Images/algorigramme_alerte_graduee.svg` | SVG original (Fable) | image-objet : LA spécification de la **version 2** à implémenter (act. 4, QCM) — FIN a son ovale, et l'image dit ce que porte chaque forme (n°393, 22/12/2026) ; redessinée le 22/11/2026 (audit) : seuil orange **60** (il testait encore 50), états exacts du programme (« verte », plus « verte/jaune »), lecture et envoi en parallélogrammes (n°348), textes à 12 px au moins ; le 22/12/2026, chaque niveau rejoint l'envoi par une ligne commune (« violette » entrait dans « rouge », puis dans « orange ») | CC0 | ~9 Ko |
| `Images/plan_de_tests_jeux_essai.svg` | SVG original (Fable) | image-objet : plan de tests expliqué (correction de l'act. 5 seulement depuis le 22/12/2026) — refait le 22/11/2026 (audit) : un plan **authentique de la version 1 d'origine** (seuils 50 · 90 · 118, aucun gyrophare), six essais 49/50/51/117/118/119, essayé sur une copie fautive nommée « copie B » (`>=` à 118). Avant, il annonçait « orange + gyrophare » à 51 pour une v1 qui n'a pas de gyrophare | CC0 | ~9 Ko |
| `Images/plan_de_tests_jeux_essai_muet.svg` | SVG original (Fable) | image-objet : plan de tests à analyser (act. 5, QCM) | CC0 | version **muette** de `plan_de_tests_jeux_essai.svg` (l'encart ne dit plus pourquoi ces valeurs ni la cause du bug : il pose les deux questions), affichée avec les questions de l'activité 5 ; la version complète est dans sa correction (règle d'or n°331, 15/11/2026) ; refaite avec elle le 22/11/2026 · ~9 Ko |

Le code source affiché (programme v1/v2, programme de la bouée) est une création
originale du lot, en Python réel, avec fonctions fictives explicites
(lire_capteur, envoyer, activer_*). Alt/desc dans chaque SVG ; symboles
d'algorigramme conformes à ceux de
`_ressources-communes/Images/Ressources transversales/algorigramme-symbole-*.svg`.

## Image reprise d'un lot voisin pour la situation déclenchante (05/11/2026)

Copie, octet pour octet, de `theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.3/Images/synthese_station_alerte.png` (même provenance, mêmes droits) : elle montre le même objet, sans donner la réponse de la séquence. Demande de Pascal du 05/11/2026 : « il manque aussi des images réalistes ».

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_station_alerte.png` | La station d'alerte cyclonique sur le toit d'un collège : mât, anémomètre, girouette, panneau solaire, sirène, gyrophare, boîtier ; la mer au loin. PNG 1 536 × 1 024, 2.0 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a small autonomous cyclone warning station on a galvanized steel mast on the flat roof of a school in Martinique: cup anemometer and wind vane at the top, a small solar panel on a side arm, a white weatherproof electronics box, a horn siren and a small orange beacon light mounted on the mast, a short radio antenna, the sea in the distance, cloudy sky, no people, no text, no logos, the whole mast visible » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Séquence, situation déclenchante (05/11/2026) |

## Poids de l'image de la situation (audit du 21/11/2026 ; décision du 22/11/2026)

L'audit proposait une variante légère de `synthese_station_alerte.png` (2 022 508 octets).

**Décision du 22/11/2026** (carte blanche de Pascal) : **on garde le fichier d'origine, non modifié.**
- Les conditions Canva AI rappelées ci-dessus interdisent d'en retirer les métadonnées de provenance (C2PA, XMP), et
  un redimensionnement fait hors de Canva les retire. La seule version légère permise est un nouvel export depuis
  Canva. Il a été fait le 22/11/2026 (création `DAHaEhWWmSY`, JPG, 1 536 px de large, qualité 82), mais le serveur
  d'export de Canva est hors de la liste des sites que l'atelier de Claude peut joindre : le fichier n'a pas pu entrer
  dans le dépôt.
- Le dépôt garde ce poids une seule fois : les huit copies de l'image (3e_C4.3, 3e_C4.7, 3e_C5.1, 3e_C6.1, 3e_C6.2,
  3e_C7.4, 3e_C7.5, 3e_C7.8) sont identiques octet pour octet, et git ne stocke qu'un seul objet pour un même contenu.
- Dans les six séquences, l'image est chargée en différé (`loading="lazy"`) ; les cinq synthèses, faites pour
  l'impression, la chargent tout de suite, pour qu'elle soit sur la feuille. Sa légende dit « Image générée par IA (Canva) : ce n'est pas
  une photographie ».
- À reprendre si une page met trop longtemps à s'ouvrir en classe : exporter la création depuis Canva en JPG
  (1 536 px, qualité 80), puis remplacer les huit copies et leurs liens dans le même commit.


## 27/12/2026 — Programmer l'alerte, scène documentée de rentrée

Mandat visuels autonome donné par Pascal à 20 h 40 (Martinique). `Images/situation_station_alerte_premium.png`, PNG 1536 × 1024, SHA256 7db59dc153ab304d85cbf5da40be0a87327b10636d94d9da34038ebf889a8623. La scène fictive assure la continuité avec la station 3e C4.1-C4.2 (#1848) et 3e C7.4 (#1832). L'ancien visuel ne montrait pas clairement de gyrophare alors que le texte l'évoque ; la nouvelle image le montre éteint, avec sirène, antenne et capteurs, sans dévoiler de code, seuil ou solution. Le bateau de la première proposition a été retiré avant publication. Ancien PNG `Images/synthese_station_alerte.png` conservé (blob 91065992638cd8880a317033fb352a3162fbc344), notamment les autres usages et synthèses restent intacts.

Référence de contexte consultée, décodée et inspectée : Christelle EL JAMALI, [Sainte-Luce, Martinique](https://commons.wikimedia.org/wiki/File:Sainte-Luce,_Martinique.jpg), 30 juin 2019, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), SHA256 56948efe92023460e118338fab8f258159e035b54f7d7e8eeffe5846c874a76c, relief et maisons uniquement, aucune personne ou photographie recopiée. L'illustration n'est pas une photographie de la météo actuelle, une preuve de fonctionnement ni une représentation de la vigilance officielle. La distinction simulation scolaire/Météo-France déjà présente est préservée.

## Modernisation de la situation — 29 décembre 2026

- `Images/situation_programmer_alerte_bd.webp` : illustration originale de style BD contemporaine réaliste générée par IA pour le dépôt ; scène fictive explicitement indiquée, licence CC BY-SA 4.0.
- Collège de Sainte-Luce, page académique https://site.ac-martinique.fr/clg-sainteluce/?page_id=57 (photo du 2 juillet 2015 : https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), consultée comme référence d’architecture, pas de photographie intégrée. Continuité du matériel avec l’ancienne illustration premium, documentée à partir de la photo de Christelle EL JAMALI (2019, CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Sainte-Luce,_Martinique.jpg.
- L’ancien visuel `Images/situation_station_alerte_premium.png` reste intact et accessible dans un accordéon de comparaison.


### Boucle 11 — Documents techniques en lecture étroite (29/12/2026)

Les versions `_lecture_b11.svg` sont des redessins vectoriels originaux CC0 par Sentinelle du Continuum à partir des documents CC0 du dépôt. Les descriptions accessibles, données et statuts « muet/corrigé » sont conservés ; l’illustration n’est pas une preuve expérimentale. La page conserve les mêmes questions et les anciens SVG restent disponibles.

| Original | Lecture modernisée | Raison |
|---|---|---|
| `programme_entrees_sorties_muet.svg` | `Images/programme_entrees_sorties_muet_lecture_b11.svg` | Lire dans l’ordre logique sur écran étroit ; les six cases restent muettes, aucune réponse ajoutée. |
| `programme_entrees_sorties.svg` | `Images/programme_entrees_sorties_lecture_b11.svg` | Lire dans l’ordre logique sur écran étroit ; la correction conserve les six données exactes et le code. |
| `plan_de_tests_jeux_essai_muet.svg` | `Images/plan_de_tests_jeux_essai_muet_lecture_b11.svg` | Comparer l’écart au seuil sans confondre les colonnes ; questions de justification restent ouvertes. |
| `plan_de_tests_jeux_essai.svg` | `Images/plan_de_tests_jeux_essai_lecture_b11.svg` | Comparer l’écart au seuil sans confondre les colonnes ; explication corrective identique. |
