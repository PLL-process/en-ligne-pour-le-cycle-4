# Proposition coordonnée, non active — alignement capteur de confort 3e

Les fichiers candidats ne sont pas publiés. Base 770aa6fb ; le manifeste exige le blob initial exact avant copie. Aucune modification du référentiel lui-même, des clés de sauvegarde, des réponses ni des voix/films.

## Recette
1. Créer un worktree de revue frais et vérifier l'absence de conflit : `python appliquer_candidats.py <worktree>`. Si un fichier a changé, ne rien écraser : rebaser le changement localement, comparer et retester.
2. Sur worktree uniquement, `python appliquer_candidats.py <worktree> --appliquer`.
3. Exécuter les tests du dossier 3e_C7.1, le vérificateur de lexique et le contrôleur de couverture. Vérifier la révision ciblée historique/nouvelle, Q12, infobulles, bilan dans un vrai navigateur. Les tests Node de reprise ne sont pas un test Chrome.
4. Sur le checkout complet final, régénérer `python _outils/build_audit.py` puis `python _outils/make_index.py` comme prescrit par le journal. Les deux fichiers dans preuves/ sont le résultat contrôlé sur l'inventaire exact de la base, et non des fichiers à copier dans la branche active. Vérifier l'impact global, aucune autre modification sémantique inattendue.
5. Le lot Thème 3 et le générateur Thème 2 sont interdépendants. Soumettre selon la garde-périmètre et le circuit de fusion transversale ; ne pas fusionner de moitié. Inscrire ensuite au journal l'alignement, la conservation de 30 choix/clés, la correction Q17/Q19 et les vrais contrôles de publication. Pas de modification PRONOTE.

Les questions historiques restent aux mêmes indices ; la nouvelle attribution exprime les notions travaillées, non une attestation officielle de maîtrise.
