# 5e C8.1 — Contrôle de la référence géométrique · 29/12/2026

## Avant / après / pourquoi
- Avant : illustration contextuelle Canva (rangée de crochets courbes), scénario du sac trempé ; l'objet représenté ne matérialise pas exactement le bras simplifié du simulateur.
- Après : le contexte reste inchangé. La référence 3D est ajoutée dans la carte du simulateur, immédiatement avant le schéma animé. Le bras rectangulaire est coté par sa légende selon les valeurs du modèle : L=60 mm, largeur 25 mm, épaisseur 12 mm. Le support gris symbolise l'encastrement, sans dimensions de fixation déduites. Bleu = repérage, pas un choix de matériau. Aucun effort, aucune déformation, aucune résistance ni réponse d'exercice ajoutés.

## Contrôles effectués
- Source `patere.py`, SVG de lecture `doc_plie_casse.svg`, HTML et schéma `svgD` consultés. Dimensions, unité et distinction entre illustratif et géométrie confirmées.
- Blender 4.3.2 : rendu Cycles à 96 échantillons, version finale inspectée après amélioration de l'éclairage et repositionnement du sol ; une première tentative de débruitage a échoué faute de support OpenImageDenoise, corrigée sans simulation. Le fichier .blend a été rouvert indépendamment : trois dimensions à 1e-6 m, faces en x=0, paramétrage mm et chemin de rendu relatif concordants.
- JPEG 1440 × 1000 décodé ; original Canva intact ; 19 scripts identiques octet pour octet ; retrait de la seule figure insérée reconstitue exactement le HTML avant. Aucune modification du simulateur, QCM, synthèses, voix ni autres fichiers existants, hors sources et journal.
- L'intégration en ligne et la garde sont à contrôler après PR. Aucun test matériel, calcul de résistance, essai de charge, navigateur mobile réel ou mode hors ligne intégral exécuté.
