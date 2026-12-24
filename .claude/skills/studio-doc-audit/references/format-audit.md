# Format JSON du verrou G4/G5

Le vrai rapport reprend les constats factuels, leurs références et les contrôles effectivement exécutés. Exemple de forme (les preuves ci-dessous sont **fictives** ; ne pas les réutiliser comme justificatifs).

    {
      "scores": {"science": 34, "pedagogie": 19, "recit": 14, "image": 14, "son_accessibilite": 9, "ethique_droits": 5},
      "issues": [
        {"id": "Q01", "domain": "science", "severity": "MAJEUR", "status": "CORRIGE", "evidence": "Lien/rapport réel avant-après et cas de test, TC 00:43"}
      ],
      "checks": {
        "preuves": {"status": "PASS", "evidence": "Dossier et journal réellement vérifiés"},
        "alignement": {"status": "PASS", "evidence": "Objectif et question de transfert relus"},
        "prototype": {"status": "PASS", "evidence": "Prototype réellement lu et validé"},
        "image": {"status": "PASS", "evidence": "Plans ouverts, contrôle des états"},
        "audio": {"status": "PASS", "evidence": "Piste décodée et écoute"},
        "sous_titres": {"status": "PASS", "evidence": "VTT/SRT relu et synchronisation"},
        "droits": {"status": "PASS", "evidence": "Registre d'autorisation par asset"},
        "accessibilite": {"status": "PASS", "evidence": "Contrôles réels"},
        "integration": {"status": "PASS", "evidence": "Navigateur et liens"},
        "regression": {"status": "PASS", "evidence": "Banc ciblé exécuté"}
      },
      "review": {"independent": true, "evidence": "Rapport du relecteur indépendant"},
      "voice": {"changed": false, "approval": false, "credits_spent": 0, "credits_approved": 0},
      "scope": {"reserved_touched": false, "media_approved": true}
    }

- Gravité : BLOQUANT, MAJEUR, MINEUR ; statut OUVERT, CORRIGE, NON_PERTINENT. Une correction inclut preuve de retest ; NON_PERTINENT ne dispense d'aucun bloquant/majeur : si l'auditeur établit qu'un constat a été classé à tort, il le requalifie avec preuve et historique, jamais par simple statut de dispense.
- checks.status : PASS, FAIL, NON_EXECUTE, NON_APPLICABLE. NON_APPLICABLE uniquement pour contrôle réellement hors périmètre (ex. film muet sans sous-titres de voix), avec justification ; le verrou refuse ces statuts sur les contrôles fondamentaux preuves, alignement, prototype, image, droits et accessibilité.
- review.independent : vrai uniquement après une autre relecture effectivement réalisée.
- voice.changed : vrai si voix/narration remplacée ; aval explicite requis. Crédits : uniquement la dépense autorisée de ce lot, pas le quota global de l'utilisateur.
- scope.reserved_touched : jamais vrai pour publication ; aucun fichier réservé modifié. media_approved : droits et périmètre des médias établis, y compris l'aval requis.
