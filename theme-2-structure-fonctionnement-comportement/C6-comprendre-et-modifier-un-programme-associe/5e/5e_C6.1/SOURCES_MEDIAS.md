# Sources des médias — Lot 5e_C6.1 → C6.3 « Programmer le lampadaire »

Tous les médias sont des **créations originales** (règle images v2 : image-objet).
Aucune image de manuel, de Google Images ou de site tiers ; aucun hotlinking.

| Fichier | Type | Usage pédagogique (règle v2) | Licence | Poids |
|---|---|---|---|---|
| `Images/programme_blocs_lampadaire.svg` | SVG original (Fable) | image-objet : LE programme à lire et classer, sans les listes de données depuis le 22/12/2026 : elles donnaient les réponses (act. 1-2, QCM ; plus dans la synthèse élève, règle d'or n°308 : elle écrit l'algorithme en cases) | CC0 | ~6 Ko |
| `Images/parametres_et_effets.svg` | SVG original (Fable) | image-objet : effets des paramètres à prédire (act. 3, QCM ; la synthèse élève les dit en cases) | CC0 | ~5 Ko |
| `Images/algorigramme_lampadaire_corrige.svg` | SVG original (Fable) | image-objet : l'algorigramme du lampadaire, dans la correction de « L'algorithme en langage naturel » (règle d'or n°336, 16/11/2026) | CC0 | ~6 Ko |

Le programme par blocs est une création originale du lot (style visuel inspiré
des environnements par blocs, dessiné en SVG — aucune capture d'écran de
logiciel tiers). Alt/desc complets (title + desc, role="img") ; palette charte.
- `Images/lampadaire_seuil_jour_nuit.svg` — schéma original (LOT 12) : jauge de luminosité de 0 lux (nuit noire) à 100 lux (début de journée) et SEUIL_NUIT = 30 lux. Auteur : Claude/Fable. Licence : CC0. 25/07/2026.

## Image générée par IA (Canva) pour la synthèse élève

Demande de Pascal du 29/10/2026 : « une capture d'écran ou une illustration permet d'avoir une vision plus synthétique
de l'objet » ; Canva autorisé « pour des images réalistes et autres ». Règles : skill `synthese-vulgarisee`, §4.

| Fichier | Ce qu'elle montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/synthese_lampadaire_solaire.png` | Un lampadaire solaire de parking au crépuscule : panneau solaire en haut du mât, tête à LED allumée, boîtier gris. PNG 1 536 × 1 024, 2.3 Mo. | **Image générée par IA** avec Canva (génération d'image), compte de Pascal, 29/10/2026. Demande : « Realistic photo of a solar-powered LED street lamp in a small school car park in Martinique at dusk, seen from a few meters away so the lamp head and its solar panel are large and clearly visible in the frame: a small solar panel mounted on top of the pole, an LED lamp head glowing softly, a small light sensor and a small motion detector on the lamp head, a grey technical box on the pole, tropical vegetation behind, no people, no text, no logos » | Conditions Canva AI Product Terms : l'image appartient à Pascal, sans attribution exigée ; interdit de la présenter comme faite par un humain (légende « Image générée par IA (Canva) ») et d'en retirer les métadonnées de provenance (manifeste C2PA et XMP Canva gardés : **fichier non modifié**, d'où son poids). | Synthèse élève, carte « Ce que je dois retenir » ; et la situation déclenchante de la séquence (05/11/2026) |

## Document du QCM (28/11/2026, n°345)

| Fichier | Ce qu'il montre | Provenance | Droits | Où |
|---|---|---|---|---|
| `Images/doc_algorithme_lampadaire.svg` | Les six étapes de l'algorithme du lampadaire, dans l'ordre, sans verdict. | SVG original, dessiné par `_outils/document_qcm.py` depuis `documents_qcm_5e_C6.1.json`, lui-même LU dans la séquence (correction de l'activité 2, « L'ordre des étapes ») par `documents_qcm.py`. | CC0, comme les images du dépôt | QCM, q5, q6, q14, q15 |

## Le lampadaire que commande le programme, pris dans `5e_C4.1` (04/12/2026, Blender)

Décision de Pascal du 04/12/2026 (« 1 et 2 OUI » : le film du lampadaire dans les séquences de 5e qui en font leur
objet). Activité 3, avant le document « paramètres et effets » : « Le lampadaire que commande le programme », le vrai lampadaire avec ses réglages d'origine : le film de `5e_C4.1`, **sans copie** dans ce dossier, dans sa version **sans numéros** — la séquence parle du programme, de ses entrées et de ses sorties, pas des pièces numérotées de la figure (n°348).

| Fichier | Ce qu'il montre | Provenance | Droits |
|---|---|---|---|
| `../../../C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/Films/lampadaire_sans_fonctionnement.webm` · `.mp4` · `.fr.vtt` | Le film réaliste « Comment ça marche ? » du lampadaire, avec la voix de Victoria : le soleil sur le panneau, l'énergie qui descend dans le mât jusqu'à la batterie, la nuit, puis un passant. Les noms des pièces à la fin, sans numéros. | Création originale de ce dépôt, `_outils/film_3d/films/lampadaire_sans/` ; la ligne complète (emprunts CC0, voix) est dans `5e_C4.1/SOURCES_MEDIAS.md` | Images et bruits : CC0 ; voix : fabriquée avec le compte vidIQ de Pascal |
| `../../../C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/Images/lampadaire_sans_fonctionnement.jpg` · `lampadaire_sans_fonctionnement_bande.jpg` | La dernière image du film (son affiche, et ce qui reste sous « mouvement réduit ») ; la bande de ses six moments. | Même film | CC0 |

À l'impression, le bloc est caché (la séquence garde ses 3 pages). Captures de comparaison de la PR, à 390 px :
`_generation/captures_film_lampadaire/avant-390.png` (l'activité telle que `main` l'affichait) et `apres-390.png` (la
même zone, avec le film). Captures du navigateur de ce lot (Chromium), 04/12/2026, 256 couleurs, CC0. Aucune page élève
ne les affiche.

## La voix des consignes (règle d'or n°379) — 19/12/2026

Les 7 boutons « 🔊 Écouter » de la séquence lisent 5 fichiers (les trois reprises partagent la même consigne) :
`voix/<id>.ogg` (Opus mono) et `voix/<id>.mp3` (MP3 mono, secours). L'identifiant est l'empreinte du texte affiché :
une consigne réécrite ne rejoue jamais une voix ancienne. Texte affiché, texte dit (les majuscules d'insistance, le
pictogramme ✔, « trompé·e », « SEUIL_NUIT » et les symboles mis en toutes lettres) et état de chaque prise :
`voix/consignes.json`. Produites le 19/12/2026 par Claude en session cloud, par `_outils/voix_consignes/generer.py`.
- **Moteur** : Piper (GPL-3, outil seulement : ni Piper ni le modèle ne sont dans le dépôt).
- **Modèle** : `fr_FR-siwis-medium` (empreinte `b015076c…`, vérifiée par le script), redistribué par k2-fsa/sherpa-onnx.
- **Attribution exigée** : « Voix de synthèse Piper « fr_FR-siwis-medium », entraînée sur la base SIWIS (Université
  d'Édimbourg), CC BY 4.0. »
- **État** : les cinq prises ont été écoutées et validées par Pascal le 19/12/2026 (« Validé »).


## 27/12/2026 — Programmer le lampadaire : situation documentée de rentrée

Mandat visuels autonome donné par Pascal à 20 h 40 (Martinique). `Images/situation_programmer_lampadaire_premium.png`, PNG 1536 × 1024, SHA256 039452215111dd240cea3ce5d4e99f51ef4bef83f78bd3b1457a79c1a739e27b. Illustration IA originale et fictive : mêmes équipements et architecture que la séquence 5e C4.1-C4.8 (#1849), mais ciel couvert et luminaires non allumés malgré la présence de parents fictifs, pour illustrer le problème du récit sans en donner le paramétrage. L'ancien visuel avec LED allumée montrait mal ce problème ; `Images/synthese_lampadaire_solaire.png` reste intact (blob 08a85035124a07ffacd3b2e06581267c037c544e).

Référence architecturale de contexte : [site officiel du collège de Sainte-Luce](https://site.ac-martinique.fr/clg-sainteluce/?page_id=57), [photo officielle de juillet 2015](https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), SHA256 117744d39ac6b043c0e3c39de395b69fd12d74fe020832d752705d682acef131, consultée et inspectée ; droits de republication non établis, donc non republiée ni copiée. Inspiration des volumes, couleurs et persiennes uniquement. Parking, personnes et lampadaires fictifs, pas de photographie de l'établissement actuel. Aucune personne identifiable.


## 27/12/2026 — Retouche nocturne demandée par Pascal

Pascal a demandé d'accentuer l'obscurité pour que le retard d'allumage soit perceptible. À 20 h 59 il a confirmé le choix : ciel assombri, luminaires éteints. `Images/situation_programmer_lampadaire_nuit_premium.png`, PNG 1536 × 1024, SHA256 11b4329952a7ce816f4e073aefbce3d84aca22b4e9825e29edb74a94300f385c. Retouche générative conservant le cadrage, le matériel, les deux adultes fictifs et l'architecture de référence. Crépuscule plus sombre, aucun flux lumineux émis par les lampadaires. Les éclairages intérieurs restent discrets. L'image n'est pas une mesure d'éclairement ni une preuve de seuil. Les deux précédents PNG restent intacts (original 08a85035124a07ffacd3b2e06581267c037c544e, V1 433d3f3734b58acf29f44902e059b7449f56e442). Provenance documentaire inchangée.
