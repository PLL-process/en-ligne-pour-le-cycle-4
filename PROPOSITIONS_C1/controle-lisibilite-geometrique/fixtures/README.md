# Tests de collision du pont numérique

Depuis la racine du dossier du skill, exécuter `python scripts/audit_svg.py fixtures/pont_avant.svg` : code 1, collision badges 1 et 4. Puis `python scripts/audit_svg.py fixtures/conception_deux_reseaux_recette.svg fixtures/conception_deux_reseaux_recette_details_b13.svg` : code 0, huit écarts mesurés >18 unités. `RED.json` et `GREEN.json` sont les sorties réellement obtenues. Test de contrôle mécanique effectué ; pas de validation comportementale inter-agent ni sur appareil physique.

Autres tests :
- `python scripts/audit_svg.py --schema-sans-cartes --liaisons-orthogonales fixtures/station_avant.svg` : code 1, trois obliques.
- `python scripts/audit_svg.py --schema-sans-cartes --liaisons-orthogonales fixtures/chaine_information_station.svg fixtures/chaine_information_station_details_b13.svg` : code 0, 79 textes + 16 segments H/V.
- `python scripts/audit_svg.py --schema-sans-cartes --liaisons-orthogonales fixtures/schema-polyline-oblique.svg` : code 1.
- `python scripts/audit_svg.py --schema-sans-cartes --liaisons-orthogonales fixtures/schema-path-a-revoir.svg` : code 2, review.
