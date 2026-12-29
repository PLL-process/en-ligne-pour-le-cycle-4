# 3e C4.7 · Internet, Sainte-Luce

Base vérifiée : main `79035f21acdde363ba033f49b8b245e7ebeaffdd`.

Avant : très bonne illustration technique de la station et contexte architectural documenté, mais aucune personne n’incarne le besoin de communication. Après : la BD rapproche la station du besoin d’alerte d’une famille, sans montrer le chemin, le support ni l’état de réception. La photographie de référence du collège n’est pas reproduite. La station doit présenter les mêmes constituants et reste une représentation de contexte, non un plan d’installation.

- [Académie de Martinique, site officiel Sainte-Luce](https://site.ac-martinique.fr/clg-sainteluce/?page_id=57), [photo du 02/07/2015](https://site.ac-martinique.fr/clg-sainteluce/wp-content/uploads/sites/65/2015/08/20150702_080622-1024x768.jpg), SHA256 `117744d39ac6b043c0e3c39de395b69fd12d74fe020832d752705d682acef131` : référence inspectée à nouveau, volumes, persiennes et couleurs, aucun relevé d’intérieur ou de raccordement.

## Contrôles
- Avant SHA256 `4e782ffcc9078eb1ee553de8e0d12455843073efb29358ea89822dc92ab6d08c` ; après JPEG 1536×1024, SHA256 `05ac370e6ca4cf4e34dba66a338783a1ee926301165bac414270b0f75f1067f9`.
- 24 scripts strictement identiques, 21 blocs JS exécutables contrôlés avec `node --check`. Attributs id, name, value, data-check, data-voix identiques.
- Trois fichiers modifiés/ajoutés : séquence (figure uniquement), SOURCES_MEDIAS et nouveau JPEG ; ancien PNG intact. QCM/synthèses et captures véritables, données, voix et films hors périmètre et inchangés.
- Contrôle navigateur après publication nécessaire ; aucune réussite non mesurée n’est revendiquée.
- Contrôle visuel : cadrage 2 cases, station conservée avec pluviomètre distinct, anémomètre à coupelles, girouette, sirène, gyrophare, boîtier, panneau solaire, antenne et conduites fixées. Lumière diffuse de ciel orageux, reflets mouillés cohérents, aucune alerte affichée ni tracé. La personne adulte est à domicile, et non une élève dans l'établissement. Les ombres sont douces et la transition visuelle extérieur/intérieur est plausible.
