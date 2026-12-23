# Audit d’autonomie des consignes — 23 décembre 2026

Décision de Pascal : une consigne ne doit pas présupposer un binôme ; si les élèves sont plusieurs, ils peuvent s’organiser eux-mêmes. Règle d’or n°396, complément aux clés 4 et 7. Périmètre : trois thèmes, consignes élèves, voix, sources et fiches professeur. L’objectif de collaboration réel reste observable, sans validation fictive en solo.

## Constat et correctifs

581 fichiers sources contrôlés à leur SHA Git (base de travail `180eee58` après les fusions #1531/#1532). 48 fichiers candidats pour ce premier lot, dont 30 HTML, 14 blocs d’organisation générés, 3 guides Packet Tracer et leurs documents associés, 2 voix régénérées (4 fichiers audio), sources de génération et manifeste hors ligne. Les guides sont utilisables seul ou à plusieurs ; les preuves d’observation restent à produire individuellement. Aucun changement de barème, calcul, simulation, question ou réponse attendue.

| Avant | Après | Pourquoi |
|---|---|---|
| « à deux », pilote/copilote, échange imposé à l’étape E | « Suis le guide étape par étape, seul ou à plusieurs. » Lecture, manipulation, observation, vérification et trace ; à plusieurs, répartition libre | L’élève seul sait quoi faire ; la présence d’un pair n’est plus un prérequis artificiel. |
| Tableau de rôles imposés et déroulement par rôle (14 blocs) | Démarche autonome visible, exemples facultatifs dans un volet fermé | Allège la consigne principale, conserve un appui pour les groupes. |
| Relecture du programme par un pair requise | Vérification individuelle ou croisée, avec les mêmes preuves | Activité et correction accessibles à l’élève seul. |
| Débranché : plusieurs élèves incarnent obligatoirement les équipements | En solo, déplacer cartes ou objets et suivre le même trajet ; à plusieurs répartition libre | Le modèle de communication reste manipulable, même sans équipier. |
| Nom de fichier avec numéro de groupe supposé, attribution des tâches à plusieurs | Identifiant fourni si seul, équipe de planification fictive, consigne autonome | Pas de blocage administratif, pas de confusion entre scénario et organisation réelle. |
| Deux voix reprenaient les consignes anciennes | Textes et enregistrements alignés, anciennes voix conservées, formats OGG/MP3 ajoutés au manifeste | Continuité hors ligne et cohérence multimodale ; écoute humaine à confirmer. |

## Contrôles

- 48 fichiers candidats comparés au tree Git de `180eee58` : aucune divergence des versions avant, quatre nouveaux fichiers audio absents comme attendu.
- 14/14 blocs générés : modifications limitées au bloc avant changements locaux complémentaires. Générateur synchronisé avec les pages.
- 30/30 HTML : identifiants, signatures des champs et boutons (hors voix), liens et ressources préservés.
- Contrôle officiel de sonorisation : 16/16, zéro erreur de fichier ou bouton ; modèle SIWIS homologué, deux voix générées, non écoutées par l’auditeur. Durées mesurées 38,8 s et 21,2 s. 75 dossiers du manifeste, 2 817 → 2 821 références, aucune suppression.
- Chrome : les trois guides Packet Tracer affichent la consigne universelle en Mission à partir de leurs ancres ; activation/désactivation du bouton audio 5e constatée. Packet Tracer natif, écoute humaine et conditions réelles de classe non testés.
- Source planification compilée ; régénération intégrale non exécutée faute de dépendances locales. Trois rendus adaptés avec la source.

## Suite distincte, coordination Claude

Une phrase de retour pédagogique affichée à l’élève (« Faire discuter la justification en binôme ») existe dans 37 rendus de transfert T1. Lot indépendant source + 37 HTML préparé sans publication, 152 tests différentiels JS réussis ; repose native 36/37 sans divergence de contenu (un refus de titre ambigu dans l’activité 2FA est préexistant, reproduit avant/après). Ne pas fusionner partiellement ce générateur : plusieurs rendus réservés par Claude, attendre libération explicite et rebaser. Ne pas supprimer les objectifs authentiques de coopération lorsqu’ils sont enseignés ou évalués.

Limite : les variantes dynamiques, voix anciennes non générées, PDF et comportements en classe demandent une vérification complémentaire. Les comptages ne sont pas un certificat d’exhaustivité absolue.
