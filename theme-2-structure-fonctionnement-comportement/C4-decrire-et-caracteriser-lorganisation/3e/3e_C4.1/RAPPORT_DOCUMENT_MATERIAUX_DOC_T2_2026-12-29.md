# 3e_C4.1 — Station — propriétés des matériaux et milieu salin/UV (29/12/2026)

## Avant / après / pourquoi

Le document de lecture assimilait absence de rouille de l'aluminium à absence de corrosion (risque en milieu salin) et déclarait que le PVC casse au soleil sans précision de formulation ou de protection. Les aciers bénéficient de la protection du zinc, sans immunité absolue. Nouvelle formulation : corrosion saline possible de l'aluminium, vieillissement UV possible du PVC non protégé, protection UV adaptée de l'ABS ; performances selon nuance et traitement. Les matériaux et leur rôle restent les mêmes, aucun choix n'est ajouté ni révélé. Les trois cartes révisées sont plus hautes pour conserver une taille de texte lisible sans réduction de police.

[Hydro, rapport technique Langenuen, §3.9 corrosion et entretien](https://www.hydro.com/contentassets/14e9b5069c2e471186197a3d5de01033/langenuen-suspension-bridge-aluminium-girder-alternative.pdf) : protection par oxyde et corrosion par piqûres en présence de sels ; [worldsteel, Steel Story](https://worldsteel.org/about-steel/steel-story/) : protection de l'acier par galvanisation ; [Vinyl Institute, production](https://www.vinylinfo.org/production/) : formulations et additifs dont modificateurs UV selon usage.

## Contrôles effectués

- Base main `52e71818a25e693c080213c354521ca714ea0a18`, blobs d'origine HTML `4e0da45d879312f7decbb709e580d4e7984fdf5a`, SVG `859756b994c238841e7b0105cdfad09aaed2b263`, sources `d9ad0f9d289680f9a202b6ad9eabf525b4f108fc`. XML bien formé avant et après. L'ancien fichier (également utilisé par QCM) reste intact ; une variante de lecture de la séquence est ajoutée, aucune source de génération commune n'est changée.
- 23 éléments script strictement identiques, 21 scripts JavaScript contrôlés `node --check` sans erreur ; 2 scripts externes ou blocs JSON non concernés. 392 ID, 209 noms, 210 valeurs et 6 attributs `data-check` inchangés. Tous liens et ressources préexistants intacts à l'exception du seul lien image de lecture vers sa variante ; tous fieldsets, textareas, labels et volets de correction identiques.
- SVG d'origine et corrigé exportés par Inkscape à même largeur ; comparatif réel inspecté. Aucun QCM, barème, correction, voix, film, programme, source commune ni prototype modifié. Contrôles Chrome/CI/Pages après intégration à réaliser ; navigateur Chromium local indisponible.
