# Correctif ciblé — chaîne d’information de la station, 3e C4.3–C4.6

## Signalement Pascal, 30 décembre 2026 à 03 h 29
Le dessin agrandi de la boucle 13 comportait des traits obliques. Le cartouche « Signal électrique analogique (tension) » pointait vers la limite inférieure du bloc Acquérir tandis que « Donnée numérique » pointait vers la liaison entre Acquérir et Traiter. Cette disposition induisait une inversion des flux par rapport à la correction de l'activité 2.

## Après
- Entrée : grandeur physique ; Acquérir : capteurs ; sortie des capteurs dans le modèle analogique : signal électrique (tension).
- Traiter : CAN (conversion de la tension en nombre), puis programme (calcul de mesure et comparaison au seuil). Sortie de Traiter : données numériques (ordre et information). Communiquer : interfaces ; sortie : message d’alerte diffusé aux habitants.
- Cas prévu dans l'exercice : capteur analogique. Certains capteurs émettent directement une donnée numérique ; aucune reconversion analogique n'est alors nécessaire.
- Exemple 132 > 118 km/h strictement pédagogique ; pas une procédure officielle de vigilance.
- Deux SVG originaux : horizontal et vertical complet, sans recadrage des blocs, sans traits de connexion obliques. Version verticale testée en rendu à 360 px. Les animations discrètes de flux sont conservées et respectent `prefers-reduced-motion`.
- Le volet de la version verticale reste dans l'approfondissement de correction ; aucun champ, clé de réponse, script, voix, film ou média autre que les 2 SVG n'a été changé. Le texte de la séquence précise le modèle analogique et l'aide, sans changer l'ordre, les identifiants ou les clés.

## Preuves
- 16 lignes SVG orthogonales ; 79 textes mesurés par Inkscape sans collision ni débordement (39 et 40).
- 31 scripts, 387 IDs et 228 champs de saisie d'origine exactement préservés.
- [Documentation Arduino, lecture d'une tension analogique](https://docs.arduino.cc/built-in-examples/basics/ReadAnalogVoltage) : CAN intégré et conversion de tension en nombre. [Documentation I²C](https://docs.arduino.cc/learn/communication/wire) : exemple de capteur avec communication numérique.
- Aucune validation matérielle ou marche hors réseau affirmée.


# Correctif ciblé — Pont numérique 3e C4.7–C4.8 (T2)

**Signalement Pascal 30 décembre, 03 h 32** : titres 1 (« Deux quartiers, deux rues ») et 4 (« Les commutateurs restent ») se touchent avec les numéros dans le carnet avant/après de la boucle 13. Le défaut est présent dans le SVG d'origine, pas seulement dans son recadrage B13.

## Correction
- Deux SVG (vue intégrale 4 cartes horizontales et détail 4 cartes verticales adaptées mobile) redessinés sans traits obliques. Badges et titres ont des zones séparées, titres ancrés à gauche, marge nominale ≥12 unités. Liaisons du mini-schéma en vrais segments orthogonaux : PC-MQ—Switch-MQ—R-MQ, pont entre routeurs, R-NY—Switch-NY—serveur. Aucun texte tronqué.
- Les adresses de réseaux ont été précisées en notation complète : 192.168.10.0/24, 192.168.30.0/24, réseau de transit 10.0.0.0/30 ; passerelles .1 et interfaces 10.0.0.1/10.0.0.2. Ce sont les données déjà présentes dans la séquence, notamment le document `table_routage_donnee_lecture.svg` (alt ligne 3972 de la source) et la configuration des interfaces G0/0 et G0/1 (masque 255.255.255.252), pas de nouvelle adresse. Rappel que le câble croisé appartient à la simulation, qui simplifie la liaison intercontinentale réelle.
- Volet HTML ciblé : « Lire les quatre étapes en vertical », description sans découpe, largeur 100 %, min-width 0, max-width 388 px, centrage et lien vers les deux SVG. La vue intégrale d'origine reste disponible, le cadre local conserve le défilement vertical et son lien. Tous les contrôles natifs, scripts, IDs, médias, voix, clés et réponses sont inchangés.

## Preuves réellement exécutées
- Main lu avant modification 1e93811068c4562c0f8a43e4c8e11915d85f65c1 ; les trois sources ont été vérifiées par SHA Git.
- SVG source original instrumenté dans un fichier de test (IDs seuls ajoutés, géométrie inchangée) : Inkscape `--query-all`, échec RED attendu. Marges badge/titre cartes 1 et 4 : -3,039 et -5,591 unités, deux collisions mesurées. Quatre diagnostics RED (deux écarts de marge et deux collisions correspondantes).
- Candidats finaux : GREEN, huit marges ≥18,021 unités pour seuil 12, 47/49 boîtes de texte mesurées sans collision ni débordement (JSON RED/GREEN). Les cinq segments du chemin local/pont et le lien R-MQ/R-NY sont horizontaux/verticaux. SVG rendus à 1 400 px, vue globale à 1 200 px et détail à 360 px, visuellement inspectés. Le détail mobile à 360 px ne nécessite pas de déplacement horizontal, les textes principaux sont lisibles. Test navigateur réel après déploiement non exécuté dans ce sous-lot.
- HTML : changement de la seule balise `<details>` ciblée, reconstruction à l'octet de la source, 24 scripts, 313 IDs, 222 balises des contrôles natifs à l'identique.

## Proposition non active C1
`proposition/controle-lisibilite-geometrique/` : SKILL.md, script d'audit lecture seule Inkscape et recette de test rouge/vert. L'adoption reste soumise à la boucle de relecture Claude/AERO ; aucun skill actif touché. La vérification comportementale inter-agent reste à faire.
