# Thème 1 · De l’observation à la preuve

**21 décembre 2026 · Technologie cycle 4.** Suite de [l’audit du 20 décembre](audit_theme_1_2026-12-20.md) et du contrôle hebdomadaire. Autorisation de Pascal le 21 décembre. Départ : `main` après #1389. Les codes C1 à C3 sont les codes de classement du site, en appui du [BO n°9 du 29 février 2024](https://www.education.gouv.fr/sites/default/files/ensel802_annexe.pdf).

## Les sept supports modifiés

| Niveau et support | Changement contrôlable | Preuve recherchée chez l’élève |
|---|---|---|
| 5e C1.1 · Chengdu, activité 2 | Distinguer une valeur impossible d’un pic plausible ; la faute de virgule est une convention **du fichier simulé**. | Conserve la ligne. Note un indice et une vérification qui manque, sans inventer une correction. |
| 5e C1.2 · TP tableur de freinage | Corrige le champ tactile (16 px). Extrait des trois lignes du CSV, dans un volet replié disponible sans tableur. | La valeur 4/5 passe le filtre. Choisit ensuite avec un second critère et son unité. Le papier contrôle le raisonnement, ne valide pas les gestes du CRCN. |
| 4e C2.1 · borne de Hangzhou, activité 2 | Une consigne pour deux barres par étape. Corrigé texte et SVG : données simulées, distinction entre association et cause. 9 essais avec reprise (53 s en moyenne) contre 21 sans (19 s) ; les plages se recouvrent. | Cite une donnée et une limite, puis propose une mesure qui distingue lecture et mouvement jusqu’à l’appui. |
| 4e C2.1 · TP croquis | Critère de relecture reproduit depuis la source de l’atelier ; pas de modèle dévoilé avant le dessin. | Un camarade qui n’a pas lu le témoignage identifie le bouton, le réglage visé et la gêne. |
| 5e C3.3 · Shanghai, activité 4 | Aide au filtre : distinguer une égalité acceptée d’un seuil manqué. | Note, par solution écartée, la valeur et le seuil qui entraînent le rejet. |
| 4e C3.2 · flotte de Hangzhou, activité 2 | Écrit la conversion kg → g dans la démarche, avant la division ; données et classement inchangés. | Compare des g équivalent CO₂ par km à service comparable, pas le seul total de fabrication. |
| 3e C3.4 · refroidissement à Shenzhen, activité 3 | Test de reproductibilité par un autre groupe sans donner la conclusion. | Précise le départ, les relevés et les conditions constantes dans les cinq étapes existantes. |

Les aides restent au pied de la consigne ou dans son corrigé, sans onglet ni recherche supplémentaire. Elles servent la production existante et ne rallongent pas les durées annoncées. Aucun nouveau questionnaire, score, moteur partagé ou séquence hors thème 1. Les 37 défis de transfert, leurs fichiers Piper et leurs sauvegardes ne sont pas modifiés. Le billet de sortie, les QCM et les exercices pratiques restent disponibles.

## Vérifié

- **14 ouvertures locales** sous Chromium, fichier chargé sans réseau : sept supports à 390 et 1280 px, 390 px en profil tactile émulé. Aucune exception JavaScript ni requête HTTP(S). Le tableau du TP s’ouvre avec Entrée et les champs passent à 16 px au toucher. Aucun identifiant en double sur ces pages.
- Comparaison avant/après des sept pages : options, scripts de notation, clés, voix, défis et liens identiques ; seule une phrase de rétroaction à Chengdu change dans le code. Calculs des quatre flottes et des deux groupes de la borne rejoués à partir des CSV. Le critère de croquis est rendu par le générateur.
- Contrôles sur le checkout du thème 1 : tactile **0 écart** (65 pages à champs, trois gabarits) ; mission **91/91** ; lecture des compétences **0 refus** ; voix en mode strict **219/219** et **0 page** avec seule voix du navigateur. Les prises audio que Fable a préparées relèvent de sa campagne d’écoute, pas de ce lot.

## Limites et suite utile

Un score maximal ne se déduit pas d’un contrôle technique. Avant de conclure sur l’usage en classe : faire le TP de freinage sur un vrai poste élève et faire essayer le croquis entre deux élèves. Observer si chacun trouve seul la bonne preuve et peut expliquer sa limite. Les autres séquences et ateliers n’avaient pas de défaut établi dans ce lot ; pas de refonte à l’aveugle. Le contrôle intégral des liens du site n’est pas revendiqué : le checkout de test ne contenait que le thème 1 et les ressources communes ; les liens des sept documents ont été comparés à la base sans ajout ou suppression. L'accès rapide relève de l'autre chantier de l'audit initial.
