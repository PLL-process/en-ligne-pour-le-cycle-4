---
name: continuite-hors-ligne-cycle4
description: Use when auditing or creating a Cycle 4 technology sequence, TP, simulator, animation, QCM or linked resource, especially when preparing a lesson without reliable Internet, changing a file extension, or validating “Garder cette séquence pour la lire sans réseau”. Applies to all three themes, Claude, Sentinelle and local AI.
---

# Continuité documentaire et pédagogique hors ligne — C1, proposition non active

## Mission et porte qualité

Un élève doit disposer, même après une coupure, de chaque ressource nécessaire à la question au moment où il en a besoin. Garder la page seule ne suffit pas. Le périmètre couvre **toutes les séquences et TP des trois thèmes**, leurs QCM et synthèses, et leurs dépendances réellement nécessaires. S'appuie sur la règle d'or 384 et la clé ressource au niveau de la question. Lire JOURNAL_DES_DECISIONS.md, le socle, le registre d'errata et les règles de périmètre. Le journal est prioritaire.

**Ne jamais annoncer « prêt hors ligne » à partir d'un HTTP 200, d'une extension reconnue ou d'un bouton de sauvegarde.** Il faut vérifier le contenu et l'usage sans réseau dans un environnement dédié. Si un logiciel, une connexion, une licence ou un matériel externe est indispensable, l'indiquer et proposer le parcours autonome sans prétendre qu'il est équivalent.

## Inventaire de bout en bout

1. Figer SHA de main et liste des pages officielles depuis le référentiel/index ; inclure les ancres et pages mutualisées. Distinguer séquences, TP, satellites, QCM et synthèses.
2. Suivre récursivement les ressources locales explicitement nécessaires : liens, images, srcset, styles CSS et imports, modules JS et chargements dynamiques, iframes, SVG liés, audio, vidéo, poster, pistes VTT, polices, JSON/CSV, PDF, animations, simulations et modèles 3D. Ne pas s'arrêter au seul dossier.
3. Recenser les fichiers natifs à ouvrir/modifier : .pkt/.pka, .sb3, .py, .ino, .mblock, .filius, .drawio, .odt/.ods/.odp, .xlsx, exports CAO et **toute autre extension effectivement rencontrée**, liens sans extension et téléchargements déclenchés par JavaScript. Un aperçu ne remplace jamais le vrai fichier exécutable. Ne pas ajouter de corrigé privé ou montage terminé non destiné aux élèves.
4. Normaliser chemins, encodage, fragments, paramètres et casse. Vérifier type MIME, taille, empreinte SHA-256 ou Git blob, droits, version et emplacement. Bloquer les traversées hors dépôt, les fichiers absents ou les redirections vers HTML à la place du fichier natif. Dédupliquer sans perdre les associations aux questions.
5. Cartographier séparément les services externes (Vittascience, Scratch en ligne, Onshape, licences/comptes) : réseau requis, installation préalable, fichier local exportable, simulateur local, parcours papier. Ne jamais copier un service, contourner sa licence ou inclure des données élèves, des résultats PRONOTE ou des secrets.
6. Comparer les dépendances réelles avec les extensions du service worker, son manifeste généré, les pages effectivement sélectionnées et les chargements dynamiques observés pendant les manipulations. Fichier présent mais pas découvert = risque. Fichier découvert mais non acquis = échec. Un lien inter-dossier n'est pas garanti par la sauvegarde du dossier courant.

## Contrat de preuve — une ligne par ressource requise

| Champ | Exigence |
|---|---|
| Séquence | Thème, niveau, code compétence, page, activité, question exacte |
| Dépendance | URL/chemin exact, type, rôle, obligatoire ou facultatif |
| Source | SHA de référence, taille, MIME attendu, droits |
| Préparation | Acquisition en ligne, découverte, cache/kit et prérequis |
| Vérification | Hash des octets récupérés, date, essai en ligne et sans réseau, ouverture du vrai fichier |
| Exception | Externe/non libre/manquant, secours local et limites |
| Verdict | VERT, ORANGE ou ROUGE |

Formats natifs : conserver le vrai fichier de départ distinct du corrigé ; vérifier dans un logiciel installé et autorisé. Une copie navigateur n'installe pas le logiciel. L'élève doit savoir télécharger dans son dossier personnel.

## Test avant/après obligatoire

- RED : sur l'ancien code, démontrer l'omission, l'impossibilité d'ouvrir ou le faux succès. Exemple reproductible : les 7 liens Packet Tracer des cinq séquences de rentrée étaient découverts à 0/7.
- GREEN : modifier le mécanisme minimal, sans ajouter indistinctement tous les fichiers du dépôt ; préserver les types déjà reconnus, le cache et les travaux existants. Une modification commune exige périmètre explicite et accord avant fusion.
- Tester la découverte sur les vraies pages et des cas adverses : extensions majuscules, encodage, paramètres/ancres, CSS imbriqué, iframes, JSON construit en JS, 404, contenu HTML à la place du fichier, taille limite et fichier externe.
- Dans un navigateur de test isolé et connecté, utiliser le bouton de sauvegarde, contrôler le résultat COMPLET et les octets. Vérifier réouverture des ressources après désactivation réseau dans le navigateur ou un environnement de test, jamais en coupant la connexion personnelle de Pascal.
- Sous réseau désactivé : ouvrir la séquence gardée, chaque activité obligatoire (y compris les images cachées jusqu'à la question), QCM et synthèse utiles, lecture/ralenti, outils interactifs, fichiers natifs. Vérifier clavier, écran étroit, sauvegarde/restauration sans altérer des résultats existants. Pour chaque obligatoire obtenir une preuve réelle ou noter ORANGE/ROUGE.
- Simuler une coupure en cours d'acquisition, l'échec d'une seule ressource. Vérifier qu'une copie antérieure complète n'est pas détruite. La date ou l'indicateur « gardée » ne doit jamais masquer une copie incomplète. Faire afficher les ressources manquantes avec leur nom et un remède simple.
- Vérifier le retour en ligne : actualisation versionnée, données élève intactes, pas de cache périmé trompeur. Ne pas forcer une suppression globale.

## Verdicts et publication

- VERT : inventaire exhaustif et fermeture des dépendances du parcours obligatoire, sources exactes, 100 % des ressources requises acquises, test réel en mode hors connexion sur profil isolé, preuve d'ouverture/usage. Le test d'un simulateur navigateur ne garantit pas la manipulation physique.
- ORANGE : inventaire statique ou cache simulé seulement, logiciel externe non installé ou besoin réseau explicitement maintenu, test physique ou Android non exécuté. Expliquer le secours ; ne jamais présenter comme VERT.
- ROUGE : obligation inaccessible, fichier absent/incorrect, acquisition partielle ou illusion de réussite, droit non établi, corrigé privé exposé, écrasement des données. Bloque la qualification « hors ligne » ; corriger ou proposer un parcours honnête.
- Documenter volume, temps, contraintes des postes de collège, exceptions et préparation avant séance. Un kit USB autorisé peut servir de solution complémentaire et porte ses hashes.
- Avant publication : carnet avant/après chiffré, lecture de Pascal, accord explicite, garde verte, journal et test après Pages. Ne jamais modifier voix, films, banques notées, documents professeur privés ou PRONOTE sans mandat. Harmonisation en trois boucles avec Claude : C1 proposition, C2 contre-audit, C3 stabilisation par Claude puis transmission IA locale ; aucune activation silencieuse.

## Outil de pré-audit (lecture seule)

    python scripts/audit_dependances.py --repo /chemin/depot --sw /chemin/depot/sw.js --manifest /chemin/depot/_ressources-communes/hors-ligne/fichiers.json --out inventaire.json

Le script compare les références directes déclarées dans les pages nominales de séquences/TP, le manifeste et les extensions du worker. Il accepte un instantané partiel via --tree. Il ne prétend pas faire la fermeture JS/CSS, un contrôle HTTP ou un essai navigateur réel. Reprendre tous les cas à revoir avec la grille de preuve et les tests ci-dessus. Voir references/protocole-tests.md.
