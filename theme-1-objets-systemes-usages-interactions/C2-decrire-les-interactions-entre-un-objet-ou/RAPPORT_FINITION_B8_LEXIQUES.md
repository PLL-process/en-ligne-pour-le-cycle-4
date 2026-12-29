# Finition B8 — préserver les neuf contrastes sans altérer un produit généré
Non comptée dans la boucle 9. Base main eb5a9647107ec347760dd68b4546c0cde68cc85a. Restauration exacte des trois lexiques à leurs blobs pré-B8 (main 489b7fb9919ac930fb7497c49dbec742027b6bb6), aucun changement de générateur commun ni de skill actif.

## Défaut reproduit
Le contrôle _outils/controle_lexique_a_jour.py appelle le générateur en mode --verifier, octet à octet ; _outils/generer_lexique.py contient EXCLUS={} (ligne 350). La fonction garde_ecrasement (ligne 570) protège les identifiants ajoutés manuellement. Exécutée telle quelle depuis son AST source sur les trois vrais lexiques B8 (et le pré-B8 pour cible) : RED, chacun refuse les six identifiants c2-mot-1 à c2-mot-6. Après restauration exacte : GREEN pour cette garde sur les trois. Ce test n'est pas le --verifier intégral ; aucune dépendance n'a été remplacée pour simuler un générateur complet. La restauration pré-B8 est vérifiée par blob Git crypographique exact, et les définitions de base n'ont pas changé entre B8 et pré-B8.

## Migration conservatoire
Les trois fiches de mémoire ont été transférées à la fin de leur synthèse élève correspondante, avant le lexique final, sous une ancre propre, accessible depuis un lien en haut de la synthèse. Une seule fiche par niveau ; pas de nouvelle page à inscrire au générateur, ni de duplication dans le lexique.
- 3e : constat / hypothèse ; algorithme / algorigramme ; moyenne / taux d'abandon.
- 4e : ressenti / verbatim ; critère / niveau ; besoin / choix de conception.
- 5e : fonction d'usage / fonction technique ; interacteur / utilisateur ; exigence / solution.

Les neuf situations B8, leurs neuf réponses repliées et leurs 18 liens internes sont conservés mot pour mot (hors titre), et les 18 définitions d'origine avec leurs sources sont reproduites sur ces fiches pour que les liens restent directement exploitables. Chaque fiche renvoie aussi au lexique complet restauré. Aucune question/clé/score/voix/film/contrôle n'a été supprimé ou modifié ; dans les trois synthèses, les modifications B9 et les scripts sont intacts.

## Intégration
Deux manifests séparés :
- changes_restore.json : 3 lexiques. Pour rétablir les actifs engendrés à la base pré-B8. before_sha = B8 publié, after_sha = pré-B8 exact.
- changes_fiches_apres_B9.json : 3 synthèses. **Appliquer seulement après B9** car before_sha correspond aux candidats B9 ; inclut les apports B9, puis ajoute exactement la mini-fiche B8 avec le lien de navigation. Si B9 n'est pas publié, fusionner par rebase plutôt qu'écraser la base. Les deux parties doivent être déployées dans la même fenêtre afin de ne pas perdre l'activité.
- Contrôler ensuite sur clone complet : python3 _outils/generer_lexique.py --verifier <dossiers des trois lots> et, si nécessaire, python3 _outils/controle_lexique_a_jour.py. Sur miroir partiel, on ne prétend pas avoir régénéré toutes les pages. Ne lancer aucune régénération globale sans vérifier les réservations et périmètre.

Tests test.py et test_results.txt : 90 contrôles GREEN, trois défauts de protection RED reproduits sur le B8 publié. 3 blobs exacts, 9 contrastes, 18 ancres/définitions exactes, liens valides, scripts et champs B9 conservés, pas de nouveaux IDs dupliqués. Navigateur réel/lecture Mission/390 px et impression restent à contrôler. Aucun push.
