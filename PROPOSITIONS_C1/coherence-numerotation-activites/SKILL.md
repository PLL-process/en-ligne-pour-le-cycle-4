---
name: coherence-numerotation-activites
description: Use when auditing or editing Cycle 4 technology sequences and TPs that show repeated activity or question numbers, duplicate Mission screens, lost steps, misleading progress counts, or duplicated titles between the Mission bar and page content. Prévenir ces défauts avant fusion sans supprimer les reprises pédagogiques ni rompre les identifiants, les notes et les sauvegardes.
---

# Cohérence des activités, questions et écrans

**Principe : une unité pédagogique réelle, une identité stable, un libellé de navigation clair.** Une répétition visuelle n'est pas nécessairement un doublon de contenu. Un écran Mission n'est pas une nouvelle activité, une ligne n'est pas forcément une question, et une question peut mobiliser plusieurs champs.

Ce skill est une **proposition non active** pour le dépôt de technologie Cycle 4. Ne pas modifier le socle, le moteur commun ou un skill actif sur cette seule proposition. Le processus d'harmonisation avec Claude comporte trois boucles avant consolidation et transmission de la version validée à l'IA hors connexion.

## Recette obligatoire avant une fusion

1. **Figer l'avant.** URL et ancre, commit/blob exact, HTML source, inventaire des activités/sous-activités, questions et contrôles évalués. Lire les clefs de voûte, règles d'or et journal pertinents. Distinguer activité, subdivision, écran de parcours, question, champ et trace.
2. **Localiser le défaut.** Comparer Page complète, plan construit par le vrai moteur Mission et écran réellement rendu. Relever les identifiants canoniques, titres visibles, ordre et progression. Un constructeur DOM ne démontre pas à lui seul la visibilité CSS.
3. **Qualifier le signal avant tout changement.**

   | Observation | Décision |
   |---|---|
   | Même numéro au même niveau et même périmètre, deux activités distinctes | Vérifier le contrat de progression et corriger le libellé minimal si collision confirmée. |
   | 1, 1a, 1b, 2 bis, 2 ter, ou numéro réinitialisé à chaque séance | Subdivisions ou convention locale possibles. Vérifier le périmètre ; ne jamais renuméroter en lot par simple recherche textuelle. |
   | Même titre de barre Mission et H4 visible dans le corps | Titre miroir : traiter la présentation du seul écran concerné, pas le contenu pédagogique. |
   | Plusieurs écrans d'une même activité, rangs n sur N, champs distincts | Découpage légitime. Conserver les étapes et expliquer ce que le nombre compte. |
   | Même texte sur deux questions | Sonde de doublon ; une reprise différée, un contexte ou un objectif différent peuvent la justifier. |
   | Même identifiant/phase ou même écran canonique répété dans les données rendues | Bloquant jusqu'à vérification ; ne supprimer aucune production sans comparer les entrées, champs, contrôles et objectifs. |
   | Titre d'ancre, sommaire, onglet, référence, aide, correction, reprise de mémoire | Ne pas traiter comme une activité/question autonome uniquement parce que son texte est répété. |

4. **Corriger la plus petite cause.** Quand seule l'affichage est en cause, toucher uniquement le titre miroir ou la formulation de progression. Garder les titres sémantiques de la Page complète, les repères/accessibilité, l'ordre, les questions, les contrôles, clés de réponse, barèmes, films/voix, ancres de navigation et état sauvegardé. Si la source générée doit changer, corriger la véritable source de vérité et rendre la pose reproductible ; jamais un fichier engendré seul. Un véritable changement pédagogique nécessite sa propre justification.
5. **Prouver l'avant/après.** Rejouer le même constructeur Mission, puis le parcours réellement rendu en Page complète et Mission, écran par écran (ordinateur et écran étroit). Vérifier que les unités, champs et réponses ont exactement le même contrat hors correction autorisée. Tester retour, passage à la séance suivante, restauration après rechargement, correction/étoiles, impression et accès clavier. Capturer les écrans dans leur contexte. Si le navigateur est indisponible, noter la limite : test statique ou DOM seul **ne vaut pas validation visuelle**.
6. **Journaliser et fusionner sous les portes qualité.** Avant/après exacts, raison, URL/ancre, compte réel d'activités/questions/champs, tests RED/GREEN et non-régression, limites. Les signaux non résolus et les écarts de progression bloquent la fusion ; les répétitions légitimes documentées ne la bloquent pas.

## Audit reproductible

Dans un dossier de travail isolé, sans toucher les fichiers source :

    python scripts/audit.py chemin/sequence.html
    python scripts/audit.py chemin/sequence.html --mission-json releve_mission.json
    python -m unittest discover -s scripts -p 'test_audit.py' -v

Le script est en lecture seule, sans dépendance externe. Il émet des signaux à instruire, jamais une renumérotation ni une suppression. Le JSON Mission doit être relevé sur le vrai parcours ; l'absence de signal statique ne démontre pas l'absence de doublon visuel. Lire [references/recette-audit.md](references/recette-audit.md) pour le schéma, les gates et le cas Jardin C8.

## Critère de sortie

Le même élève peut parcourir, répondre et retrouver son travail ; il distingue sans ambiguïté l'activité, sa sous-partie et son rang d'écran. Aucun gain cosmétique ne doit faire perdre une question, une réponse ou un état de progression.
