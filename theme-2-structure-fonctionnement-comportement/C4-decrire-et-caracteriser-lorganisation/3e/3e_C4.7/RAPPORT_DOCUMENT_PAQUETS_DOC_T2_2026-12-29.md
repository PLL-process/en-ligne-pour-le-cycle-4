# 3e_C4.7 — Paquets — distinguer repères pédagogiques et protocole IP (29/12/2026)

## Avant / après / pourquoi

Le tableau assimilait n°1/3, n°2/3 et n°3/3 à des champs de l'en-tête IP. Le protocole IPv4 comporte des adresses source/destination et des champs de fragmentation, mais pas un numéro de paquet sur le total de ce type ; TCP utilise des numéros de séquence d'octets. Les repères fictifs sont conservés à l'identique, la colonne s'appelle maintenant « Repère » et le document indique explicitement la convention du modèle. La note de l'activité qualifie aussi le simulateur sans en changer la logique. Aucun message reconstitué, aucune question ni correction nouvellement révélée.

Normes Internet [RFC 791, IPv4](https://www.rfc-editor.org/rfc/rfc791.html), format de l'en-tête et fragmentation ; [RFC 9293, TCP](https://www.rfc-editor.org/rfc/rfc9293.html), en-tête et numéros de séquence.

## Contrôles effectués

- Base main `52e71818a25e693c080213c354521ca714ea0a18`, blobs d'origine HTML `b85a870a2af74b14b5ad3c457abeb62a0ac975d3`, SVG `5101e3dd83642c851a28a8dea98086791e90b837`, sources `4b74ee068c80a27bfbed464bd65184a398bcfb92`. XML bien formé avant et après. L'ancien fichier (également utilisé par QCM) reste intact ; une variante de lecture de la séquence est ajoutée, aucune source de génération commune n'est changée.
- 24 éléments script strictement identiques, 21 scripts JavaScript contrôlés `node --check` sans erreur ; 3 scripts externes ou blocs JSON non concernés. 368 ID, 167 noms, 167 valeurs et 7 attributs `data-check` inchangés. Tous liens et ressources préexistants intacts à l'exception du seul lien image de lecture vers sa variante ; tous fieldsets, textareas, labels et volets de correction identiques.
- SVG d'origine et corrigé exportés par Inkscape à même largeur ; comparatif réel inspecté. Aucun QCM, barème, correction, voix, film, programme, source commune ni prototype modifié. Contrôles Chrome/CI/Pages après intégration à réaliser ; navigateur Chromium local indisponible.
