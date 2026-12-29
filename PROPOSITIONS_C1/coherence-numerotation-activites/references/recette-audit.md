# Recette d'audit — numérotation et doublons

## 1. Manifestes de preuve

Relever séparément :

- **Source** : chemin + SHA, niveau, thème, numéro de séance, activités et subdivisions, question_id, noms/IDs des contrôles, rôle (lecture, entraînement, reprise, évaluation), réponse attendue/système de correction et ancre.
- **Plan Mission construit** : écran stable (ID natif ou clé séance + index), titre de barre, type (partie, question, ressource, etc.), contrôles associés, progression. Un titre commun sur plusieurs écrans est normal lorsque chaque rang possède ses propres champs.
- **Rendu réel** : titre de barre affiché, titres du corps dont la visibilité effective est constatée, questions/contrôles effectivement visibles, capture de l'écran. Ne pas assimiler nœud présent dans le plan à nœud visible.

Les comptes sont séparés : activités, sous-activités, écrans, questions, champs, lignes de protocole. Une ligne avec deux champs ne devient pas automatiquement deux questions. Une question avec cinq étiquettes ne devient pas cinq activités.

## 2. Schéma du relevé Mission

Le script accepte une liste JSON d'écrans réellement parcourus. Exemple **synthétique** (les valeurs ne sont pas un relevé de navigateur) :

    [
      {
        "screen_index": 7,
        "screen_key": "s1:rp-act1#0.0",
        "activity": "s1:1a",
        "toolbar_title": "1a — Ordonne les cinq étapes · 1 sur 5",
        "body_headings": [
          {"text": "1a — Ordonne les cinq étapes", "visible": true, "role": "heading"}
        ],
        "questions": [
          {"canonical_id": "a1o3", "phase": "restitution", "text": "Rang A", "kind": "champ"}
        ]
      }
    ]

- screen_key désigne la clé de l'écran, pas le numéro de l'activité. activity porte le périmètre séance + activité/sous-partie.
- canonical_id identifie une unité stable ; si seul l'ID d'un **champ** est disponible, le déclarer comme tel dans le relevé et dans le rapport. Ne pas inventer d'ID de question, ni qualifier une phase inconnue par défaut.
- phase ne différencie que de vraies étapes pédagogiques (prévision, manipulation, constat, comparaison, restitution) ; ne jamais inventer des phases pour faire disparaître un doublon.
- visible:true est admis uniquement après mesure du rendu (CSS calculée, hidden, ancêtres, géométrie ou capture réelle) ; sinon ignorer cette valeur ou mettre null. Un plan JSDOM comportant un H4 ne prouve pas sa visibilité.
- Une question sciemment travaillée dans plusieurs phases est un parcours légitime ; le même ID et la même phase répétés restent un signal à instruire.

Le vrai constructeur Mission du dépôt est prioritaire. Toute adaptation du plan vers ce JSON doit préserver ses IDs et champs ; aucun générateur de faux écrans. Ne pas remplacer un test navigateur par une liste calculée manuellement.

## 3. Interprétation et gates

| Code du script | Ce qu'il indique | Action |
|---|---|---|
| ID_DOM_REPETE | Collision statique d'identifiant hors templates/scripts | Bloquant ; vérifier toutes les références et le rôle du nœud. |
| ACTIVITE_NUMERO_REPETE, SOUS_ACTIVITE_REPETEE | Même numéro au même périmètre | Retrouver la progression et les tâches distinctes. |
| ACTIVITE_TITRE_MIROIR, MISSION_TITRE_MIROIR | Titres répétés possiblement sans duplication de question | Corriger l'affichage seulement, après preuve de visibilité. |
| ACTIVITE_REPRISE_INTER_SEANCES | Même numéro entre séances | Contrôler si la numérotation est globale ou locale. |
| QUESTION_NUMERO_REPETE, QUESTION_TEXTE_REPETE, MISSION_TEXTE_REPETE | Candidat dans un périmètre exercice/phase | Comparer contexte, objectif, clé, trace et reprise volontaire. |
| MISSION_ECRAN_REPETE, MISSION_QUESTION_REPETEE | Clé d'écran ou identité/phase répétée dans le relevé | Bloquer si confirmé ; phase incertaine = à vérifier, pas une preuve. |

Le script ne modifie aucun fichier. --strict renvoie un code 1 dès qu'un signal subsiste, même si ce signal peut être légitime. Dans un garde-fou CI, instruire les signaux et journaliser les exceptions précises plutôt que considérer la totalité des pages comme erronées. Ne pas supprimer un signal par une règle générale de masquage si la cause réelle est inconnue.

**RED** : le défaut doit réapparaître sur la version initiale (test de rendu ou constructeur si pertinent). **GREEN** : même identité de parcours, seuls libellés/affichage ciblés changés. **Non-régression** : même nombre de champs, clés, corrections et IDs de sauvegarde (hors changement autorisé), retour à la ressource et impression valides. Une capture avant/après du même écran rend les différences vérifiables.

## 4. Cas réel : 4e C8 — validation du jardin

Page : https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/4e/4e_C8.1/sequence_4e_C8_jardin-validation.html

Diagnostic partagé par l'agent chargé du correctif : sur le HTML source contrôlé, 1a est une sous-partie unique avec cinq rangs A–E et cinq champs distincts ; 1b est une sous-partie unique avec quatre lignes et huit champs. Le constructeur Mission réel produit 48 écrans dans les deux versions. Les cinq écrans 1a ont des clés distinctes : rp-act1#0.0 à rp-act1#0.4 et les champs a1o3, a1o5, a1o1, a1o4, a1o2. 1b reste rp-act1#1.0. Les éléments du plan comprennent le même titre H4 que la barre et sa progression « n sur 5 » : une redondance d'affichage à contrôler, pas une activité ou une question en double.

Correction proposée par l'agent : masquer uniquement le H4 miroir dans Mission avec une portée CSS locale, clarifier « cinq étapes » et « quatre lignes », préserver les clés Mission, étoiles, champs et numéros. Le plan du constructeur continue naturellement à comporter le H4 dans sa structure ; seul un contrôle de visibilité du rendu démontre le masquage. Le script statique sur l'original exact de cet incident rapporte zéro signal après prise en compte de 2 bis / 2 ter — résultat cohérent avec une anomalie spécifique au mode Mission. Ne pas renuméroter ni effacer une question à partir de ce constat.

## 5. Contre-exemples réels et couverture

Audit transversal indépendant (arbre 4371762c91484b18f68730ef05305cfe93462222) : 70 séquences/TP, 2 684 écrans construits par le vrai moteur Mission (12 supports / 565 écrans T1, 17 / 824 T2, 41 / 1295 T3). Zéro ID de champ dupliqué, aucune réinterrogation d'un même champ sur deux écrans de la même activité, aucun doublon de titre de sous-partie source constaté sur ce périmètre. Ce résultat porte sur les plans DOM, non sur la visibilité de 2 684 écrans dans un navigateur. Deux répétitions légitimes observées :

- T1, 3e Tsinghua, activité 5 : deux intitulés « Je relis ma production » pour deux productions écrites distinctes.
- T3, station à équiper 3e C7.5, reprise S2 : « Que t'impose-t-elle ? » pour deux exigences différentes, avec champs et réponses distincts.

Quatre séquences T3 ont un potentiel de titre miroir (C8 4e, C7.1 3e/4e/5e), dix sous-titres concernés ; les corrections du lot associé préservent les contrôles et les identifiants. Le rapport d'audit séparé donne les URL et résultats. Ne pas transformer ces constats en couverture de tous les QCM ou de tous les anciens fichiers du dépôt.

## 6. Harmonisation de la proposition

1. Première boucle : Claude relit le diagnostic, les fixtures et les collisions possibles.
2. Deuxième boucle : contre-audit indépendant de plusieurs niveaux et modes, notamment une séquence à numérotation locale, un TP sans évaluation et un parcours en phases.
3. Troisième boucle : Claude consolide la version, les tests et la règle transversale ; consigner la décision dans le journal. Seulement après accord sur cette version, la rendre disponible à l'IA hors connexion AERO. Ne pas activer ce brouillon directement.
