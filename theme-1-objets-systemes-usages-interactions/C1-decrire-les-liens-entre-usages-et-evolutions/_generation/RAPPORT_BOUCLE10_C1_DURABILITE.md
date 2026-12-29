# Durabilité du plan de relecture C1 — Boucle 10

- Une source locale unique C1 _generation/poser_plan_relecture.py, six seuls noms de lots autorisés, clé native vérifiée, refus des fragments partiels/étrangers.
- Les deux générateurs existants 5e C1.1 et 5e C1.2 appellent ce module juste avant l’écriture et après les couches d’intitulés, d’aides et de lisibilité ; leurs banques q.py, graines, moteur et commun restent exactement inchangés.
- Les quatre autres QCM n’ont pas de générateur local build_qcm.py identifié dans l’arbre. En cas de reconstruction, exécuter explicitement : python chemin/vers/C1/_generation/poser_plan_relecture.py chemin/vers/qcm.html ; option --verifier en lecture seule. La commande refuse de toucher les lots non autorisés.
- Preuve : sur chacun des six blobs originaux, le module produit octet pour octet le QCM B10 préparé ; une deuxième application ne change aucun octet ; retrait des trois fragments donne exactement la source initiale ; fragments partiels et lot non autorisé refusés. Les deux générateurs modifiés compilent. Aucun test de reconstruction complète depuis le gabarit et les outils communs n’a été réalisé. Les modules B10 sont complémentaires : ils lisent seulement les questions, familles et états au bilan.
- Ce travail ne compte ni comme support ni comme innovation supplémentaire.
