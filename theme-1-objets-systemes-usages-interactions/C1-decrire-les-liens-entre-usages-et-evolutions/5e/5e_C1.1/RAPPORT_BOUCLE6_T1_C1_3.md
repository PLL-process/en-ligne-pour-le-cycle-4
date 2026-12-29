# 5e C1.1–C1.6 — Données air Chengdu

Avant : Le tableau des principes et l’extrait guidé sont placés avant des activités et des modes opératoires longs.

Après : 2 volets auprès des deux productions, tableau d’origine intact et lien direct CSV. Les moyennes du chemin guidé restent 27,4/25,2 ; 251 est suspecte dans ce jeu, pas nécessairement fausse ; zéro non automatiquement faux ; filtre propre au fichier.

Contrôles :
- 2 volets natifs details/summary initialement fermés, proximité contrôlée à l'aide du DOM lxml (à l’intérieur du fieldset, ou entre l’énoncé et sa réponse).
- Identifiants, scripts préexistants (28), contrôles input, select, textarea, vidéos, audios, object, iframe conservés.
- Les tables reproduisent exactement les cellules d'origine ; les images sont les mêmes fichiers et conservent leurs descriptions textuelles.
- Pas de script ajouté, pas de téléchargement nouvellement imposé. Aucune prétention de test navigateur en situation ou matériel.
- Fichier CSV public relu : 90 valeurs, moyennes 27,363333 et 25,180682 après retrait des deux valeurs signalées, arrondis cohérents.
