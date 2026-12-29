# Contrôle modernisation T1 — Nommage de fichier

Avant : AAAA-MM-JJ_type_contenu_version.ext

Après : Exemple original séparé du paquet évalué : date/type/contenu/version/extension. Renommer ne convertit pas. Les quatre segments se révèlent à la demande.

Preuves : Convention de nommage de la séquence. Aucun fichier réel modifié, les six ressources et réponses restent inchangées.

- 24 blocs scripts préexistants identiques, contrôles input, textarea, select, images, audio et vidéo identiques.
- Test pré-édition rouge : absence du document ciblé ; test post-édition vert : identifiant unique, contenus attendus, expressions contrôlées.
- HTML analysé avec lxml ; contrôles structurels uniquement, éléments natifs details/summary sans nouveau script ni dépendance. Pas de test navigateur local (Chromium système absent), ni manipulation physique. Contrôle Pages à effectuer.
- Voix, films, TP évalué, barèmes, synthèses et fichiers d’origine de ressources préservés.
