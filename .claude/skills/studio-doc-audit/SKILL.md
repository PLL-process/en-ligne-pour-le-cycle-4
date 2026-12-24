---
name: studio-doc-audit
description: "À utiliser pour un contrôle qualité indépendant avant mise en ligne ou pour auditer un documentaire pédagogique déjà réalisé, avec décision explicite de blocage ou validation."
---

# Audit indépendant du studio documentaire

Entrées : les livrables G0→G4, fichiers réellement exportés, preuves des tests, page réelle. Sorties : 08-audit.md et 08-audit.json. L'auditeur ne doit pas être le seul auteur du film : utiliser un autre agent/relecteur si disponible et autorisé. S'il n'existe pas, faire une passe adversariale mais ne pas l'annoncer indépendante ; décrire le blocage de G4. Sur sujets sensibles ou protection réelle, demander une relecture qualifiée. L'objectif est de trouver l'erreur, pas de justifier la publication.

## Méthode

- Science L3 : ouvrir les sources, relire chaque affirmation importante et valeur, vérifier unités, conditions, causalité, limites, seuils et analogies, correspondance texte/voix/état visible au timecode. Une simulation n'est pas une mesure et une animation réaliste n'est pas une observation réelle.
- Image : vérifier le mécanisme, connexions, géométrie, échelles et formes du référentiel ; chaque plan est utile, marqueurs lisibles, légendes au point d'usage. Prédiction sans fuite. Comparer captures début/contact/fin.
- Élève/inspecteur : objectif officiel et test de compréhension, prérequis, aides et retours, transfert, différenciation, lisibilité et handicap, scénario crédible. Tester sur élève si possible et autorisé ; sinon NON EXECUTE (ce n'est pas un test terrain réussi).
- Technique/son : lire réellement export et piste de sous-titres, vérifier chiffres prononcés, temps de pause, synchronisation, écran petit format et tactile simulé, équivalence hors JS si annoncé, exécution hors ligne si annoncée, absence de régression. Distinguer test logiciel, matériel et usage en classe. Respecter les fichiers et voix réservés, licences/attributions et consentements requis ; ne pas déclarer un test réussi sans preuve.
- Rapporter ID | TC ou fichier | gravité | domaine | anomalie | preuve | correction | responsable | statut. Pour chaque correction, rejouer le test et joindre preuve avant/après. Une non-pertinence doit être justifiée par périmètre et preuve, jamais par convenance ; aucune dispense pour un défaut bloquant ou majeur, le contrôle exige correction prouvée. Un classement initial réellement erroné peut être requalifié par l'auditeur, en conservant la trace.

## Barème et verrou

| Critère | Maximum |
|---|---:|
| Science et fidélité aux sources | 35 |
| Pédagogie et clarté | 20 |
| Récit | 15 |
| Image | 15 |
| Son et accessibilité | 10 |
| Éthique, transparence, droits | 5 |

BLOQUANT : erreur centrale, conseil dangereux, source inventée, image synthétique utilisée comme preuve, droit inconnu, média réservé touché. MAJEUR : erreur scientifique non centrale, nuance essentielle omise, graphique trompeur, contradiction synchronisation, interface qui empêche une tâche. MINEUR : défaut sans incidence scientifique/pédagogique majeure. Un problème scientifique majeur **bloque même à 100/100**. Aucun BLOQUANT/MAJEUR ouvert ; score science ≥30/35, total ≥85/100, preuves de vérification et indépendance. Les réserves mineures sont documentées. Un résultat inconnu ne reçoit pas des points de complaisance.

Créer le rapport JSON selon [schéma et exemple](references/format-audit.md), puis lancer depuis ce dossier :

    python3 scripts/gate_check.py chemin/08-audit.json

Le script ne publie rien ; il vérifie mécaniquement les champs/seuils et ne prouve pas la véracité des sources ni l'exécution des tests. La conclusion indépendante reste la référence. Codes : 0 = seuils et preuves déclarées conformes, 1 = blocage, 2 = fichier illisible. Tester le verrou : cd scripts && python3 -m unittest -v test_gate.py. Le jeu de données est fictif, pas un audit de vrais films.

Verdict : VALIDÉ, VALIDÉ SOUS RÉSERVE MINEURE, RETOUR À LA RECHERCHE / AU SCÉNARIO / À LA RÉALISATION / AU MONTAGE, PUBLICATION BLOQUÉE. Après résolution, vérifier réellement déploiement, reprise hors ligne si prévue, sources et journal. Ni ce skill ni un PASS ne constituent une permission de publier, modifier un média de Claude ou dépenser des crédits.
