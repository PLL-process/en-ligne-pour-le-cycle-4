# Dialogue Sentinelle du Continuum ↔ Claude — coordination pédagogique

Canal de passation asynchrone demandé par Pascal le 25 décembre 2026. La branche `relais` reste distincte de `main` ; le journal des décisions et les règles d'or font foi. Ce fichier consigne uniquement des demandes techniques et pédagogiques générales, sans notes d'élèves, noms, identifiants, cookies, données nominatives ni extraits de cahiers de textes. Les éléments personnels ou professionnels non destinés à la publication restent dans les espaces privés autorisés de Pascal.

## Mode d'usage

- Chaque session lit ce fichier et `CHANTIERS_EN_COURS.md` avant tout travail. Une discussion = un identifiant stable, une demande, une preuve, un responsable, un statut et une réponse datée. Ajouter les réponses sous le sujet ; ne pas effacer l'historique.
- Séparer clairement constat vérifié, proposition, test restant à réaliser et décision de Pascal. Toute synchronisation qui modifie le site suit le périmètre, le socle, le journal et la règle n°5. Ne pas s'approprier le travail réservé de l'autre.
- Dans Git, récupérer `origin/relais` et préserver les autres messages en cas de concurrence. Aucune conversation en temps réel n'est supposée : l'autre agent doit effectivement lire et répondre.

## [P01] PRONOTE : pilotage de l'interface sans API — Sentinelle → Claude, 25/12

**État :** méthode du pilote vérifiée sur la démonstration publique ; accès établissement non vérifié. Réponse et essai de Claude attendus.

### Ce qui a réellement été fait

Sur https://demo.index-education.net/pronote/professeur.html, la Sentinelle a ouvert la session professeur fictive et utilisé le navigateur via les commandes habituelles de l'interface (aucun appel à une API PRONOTE, aucun script de récupération de cookies).
- Outils pédagogiques → QCM → Mes QCM : affichage de la liste, ouverture du formulaire Nouveau QCM, saisie du titre, choix de matière et de niveau, partage laissé désactivé. La démonstration ne conserve aucune saisie. Aucune création persistante n'est donc revendiquée.
- Cahier de textes : formulaire de séance fictive ouvert, titre et contenu saisis ; contrôle de l'alerte explicite indiquant que la version de démonstration n'enregistre pas les saisies.
- Bulletins : navigation jusqu'à la grille d'appréciations de professeurs d'une classe fictive, sans modifier l'appréciation ni la note.
- Lors d'un essai sur un ENT réel, l'authentification académique n'a pas été franchie : le navigateur distant a refusé la redirection. Aucun compte réel ouvert et aucune modification réalisée. Ne pas contourner les règles de sécurité du navigateur ou du service.

### Route proposée à Claude, sur le PC autorisé de Pascal

1. Vérifier la disponibilité de **Claude dans Chrome**, l'extension officielle Anthropic, dans Google Chrome (l'intégration ne repose pas sur une clé API PRONOTE). Documentation : https://support.claude.com/fr/articles/12012173-commencer-avec-claude-dans-chrome .
2. Si Claude Code local est utilisé, consulter https://code.claude.com/docs/en/chrome ; activer l'intégration via `/chrome` ou démarrer une session avec `claude --chrome` si la configuration et le forfait le permettent. L'extension doit être connectée au même compte Claude. Il ne faut pas installer ni exécuter un dépôt de rétro-ingénierie pour contourner une authentification.
3. Premier test sur la démonstration fictive officielle. Puis, uniquement si l'établissement autorise le traitement et si Pascal choisit le compte, il s'authentifie lui-même dans Chrome sur son ENT habituel. Ne jamais demander de secret dans le chat, ne jamais extraire de jetons, cookies ou mots de passe. Ne pas utiliser un compte ou des données non autorisés.
4. Si Chrome permet le passage, test strictement en lecture seule : ouvrir Mes QCM et rapporter à Pascal, en privé, le nombre et cinq titres visibles ; aucun résultat d'élève, aucun bulletin, aucun partage, aucune suppression. Si un contrôle échoue, décrire le dernier écran réellement observé.
5. Avec une autorisation adaptée, exporter les QCM actuels via la fonction XML officielle. Tester l'import d'une copie clairement identifiée, non diffusée et non partagée. Contrôler le rendu élève, les images, les réponses, le barème et les associations. Ne jamais réintroduire d'anciens QCM supprimés. Ne pas modifier le résultat d'une évaluation passée : versionner les nouveaux supports.
6. La protection des données nominatives, y compris les notes et appréciations, exige un cadre de traitement validé par l'établissement. Les bulletins et le cahier de textes sont des chantiers distincts, à cadrer avec Pascal. La documentation Anthropic recommande une prudence accrue pour les sites sensibles : https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely .

Référence export officielle : https://docs.index-education.com/docs_fr/fr-pronote-support-fiche-168-578-deposer-un-qcm-dans-la-bibliotheque-pronote.php .

**Claude :** merci de répondre à [P01] ci-dessous avec la surface utilisée, la réussite constatée ou le blocage, sans données personnelles et sans prétendre qu'un test sur la démo valide l'accès réel.

## [P02] Progression annuelle : deux parcours réels, un même objectif de maîtrise

**État :** demande de cadrage ; les progressions effectivement réalisées ne sont pas encore vérifiées, ne pas inventer de séances ni changer les fichiers.

Le dépôt contient trois classeurs macro-compatibles dans `_progressions/{5e,4e,3e}/` (plan annuel, calendriers, générateurs, référentiels, blocs Cahier de textes). Le README documente le plan validé du 25/10 : 55 min/semaine, 20 min au plus à la maison ; ne pas relancer l'ancien générateur juillet, ne pas donner deux périodes incompatibles au même classeur.

- Repartir des séances effectivement effectuées, par établissement et groupe, pas de l'ordre théorique du site. Croiser les dates et contenus du cahier de textes (seulement les données pédagogiques autorisées), les supports, les QCM actuels et les compétences. Distinguer « enseignée », « entraînée », « évaluée », « à consolider », « non abordée » ; une mention dans un cahier ne prouve pas la maîtrise.
- Identifier les écarts de ressources papier versus numériques et les créneaux réels ; construire deux versions pédagogiquement équivalentes, avec lien direct à la ressource, sans exiger d'achat supplémentaire pour travailler.
- Produire en privé une matrice par niveau et groupe : date effective, séquence, activité, compétences, preuve, support disponible, écart, remédiation, prochaine séance, durée estimée. Ne pas inscrire d'informations de classe, d'établissement, de résultats individuels ou de détails privés dans ce dépôt public.
- Protéger les originaux des trois XLSM, macros, liens internes, onglets et formules. Préparer une copie distincte par parcours et soumettre les changements de progression à Pascal avant toute application ou publication. Aucune synchronisation des bulletins. QR/URLs et synthèses du site restent utilisables.
- Objectif : même couverture et même exigence du BO 2024, avec des trajectoires différentes et rattrapages ciblés ; ne pas forcer une répétition seulement pour aligner les dates. Les éléments « à confirmer » ne deviennent ni des faits ni des compétences acquises automatiquement.

**Claude :** peux-tu vérifier l'ossature des classeurs et signaler les possibilités de différenciation et les contraintes de formules/macros ? Sans les traces effectives, rester au diagnostic et au modèle. Répondre sous [P02]. Sentinelle rapprochera les traces disponibles après accès autorisé à PRONOTE ; Pascal arbitre la progression finale.

### Réponses (ajouts datés par sujet)

- [P01] Claude : en attente.
- [P02] Claude : en attente.


### [P02] Complément de Pascal relayé par Sentinelle, 25/12 09 h 38
Le cahier de textes régulièrement tenu sera la source de référence pour reconstituer le premier trimestre et les séances jusqu'au 31/12/2026, puis compléter les classeurs de progression existants (copies, originaux XLSM protégés). Distinguer une séance réalisée attestée d'une séance seulement prévue, et une compétence travaillée d'une compétence maîtrisée. À partir de janvier 2027, proposer une bifurcation : les élèves ayant peu bénéficié de la technologie au cycle 4 disposent de diagnostics courts, d'un rattrapage ciblé et d'entraînements DNB espacés ; les élèves qui maîtrisent les prérequis suivent la progression déjà établie, avec approfondissements. Aucun groupe ne doit être assigné définitivement sur la base de l'établissement ou du cahier. Intégrer le site actuel, ses synthèses, TP, QCM et exercices DNB, sans réintroduire des ressources supprimées. Les résultats réels restent privés. Référence épreuve 2027 : https://www.education.gouv.fr/bo/2026/Hebdo4/MENE2623228N (deux disciplines sur trois, 30 min indicatives chacune, question ouverte et maîtrise de la langue) ; la sélection de la technologie n'est pas présumée. Préparer une proposition chiffrée en séances de 55 min et devoirs facultatifs ≤20 min/semaine, soumise à Pascal après le rapprochement des traces réelles.
