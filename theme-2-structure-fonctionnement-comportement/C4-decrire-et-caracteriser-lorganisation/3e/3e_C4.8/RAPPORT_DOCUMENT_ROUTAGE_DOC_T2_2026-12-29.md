# 3e_C4.8 — Routage — préfixe et masque plutôt que raccourci des trois nombres (29/12/2026)

## Avant / après / pourquoi

La procédure visuelle donnait « lire les trois premiers nombres » comme règle générale alors que la table présente en même temps 10.0.0.0/30. En réalité le préfixe et son masque déterminent la correspondance, et la route compatible la plus précise est choisie. Le cas sans route comprend aussi l'absence de route par défaut, ce qui correspond bien à la maquette. Le tableau, adresses, masques, interfaces, commandes, expériences et choix corrigés restent rigoureusement identiques. Les routeurs virtuels sont explicitement nommés simulation.

[RFC 4632, CIDR, §5.1](https://www.rfc-editor.org/rfc/rfc4632.html#section-5.1), préfixe et route compatible la plus précise ; [RFC 1812, Requirements for IP Version 4 Routers](https://www.rfc-editor.org/rfc/rfc1812.html), traitement en l'absence de route y compris par défaut.

## Contrôles effectués

- Base main `52e71818a25e693c080213c354521ca714ea0a18`, blobs d'origine HTML `fb6c99c93b793490143e940ae5cb055641504adf`, SVG `c839b371f94820bfeea9ed7fda7e3c6af6fbc6a9`, sources `f2aefa4a5e5a1cb263d3614c7050069c9a164937`. XML bien formé avant et après. L'ancien fichier (également utilisé par QCM) reste intact ; une variante de lecture de la séquence est ajoutée, aucune source de génération commune n'est changée.
- 21 éléments script strictement identiques, 19 scripts JavaScript contrôlés `node --check` sans erreur ; 2 scripts externes ou blocs JSON non concernés. 296 ID, 141 noms, 140 valeurs et 6 attributs `data-check` inchangés. Tous liens et ressources préexistants intacts à l'exception du seul lien image de lecture vers sa variante ; tous fieldsets, textareas, labels et volets de correction identiques.
- SVG d'origine et corrigé exportés par Inkscape à même largeur ; comparatif réel inspecté. Aucun QCM, barème, correction, voix, film, programme, source commune ni prototype modifié. Contrôles Chrome/CI/Pages après intégration à réaliser ; navigateur Chromium local indisponible.
