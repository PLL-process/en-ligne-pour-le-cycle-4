---
name: etalonnage-lightcraft-cycle4
description: Appliquer la clef LightCraft pour le contrôle systématique de la lumière, de la couleur et de la cohérence temporelle des visuels narratifs, BD réalistes, photos et animations pédagogiques du cycle 4. Utiliser avant toute nouvelle illustration ou modernisation visuelle.
---

# Proposition de clef de voûte — LightCraft, lumière juste

**Règle proposée.** Chaque nouveau visuel ou lot narratif passe par un contrôle documenté de la direction photographique. LightCraft est l'outil de référence pour l'étalonnage des images fixes et des références de plans lorsqu'il apporte un gain réel. Le contrôle est systématique ; la retouche ne l'est pas. Toute exception est motivée. Aucun changement de code scientifique, de donnée, d'état lumineux ou de preuve pour embellir.

**Statut C1 : proposition à lire et harmoniser avec Claude, pas une règle active publiée.** Complète `direction-photo-lumiere-camera`, `licences-medias-education`, le socle SI et le contrôle de lisibilité ; ne remplace pas ces règles.

## Décider du traitement avant d'agir

| Visuel | Action |
|---|---|
| BD réaliste narrative / photographie d'illustration | Examiner via LightCraft, définir une référence de plan ; retoucher une copie si le gain est démontrable. |
| Photo documentaire d'un lieu, d'un objet ou d'une expérience | Conserver l'original exact, évaluer la correction optique minimale ; indiquer la retouche et ne pas falsifier la preuve. |
| Capture réelle de logiciel, graphique, schéma codé, image de QCM où la couleur est une donnée | Pas de filtre esthétique. Priorité aux pixels, légendes, unités et couleurs sémantiques ; seulement un recadrage distinct ou un agrandissement honnête si nécessaire. |
| Film ou animation | LightCraft définit le plan de référence et le rendu colorimétrique souhaité. Appliquer ensuite un étalonnage temporel cohérent dans Blender/Natron/Shotcut/EffectCraft ; ne pas traiter indépendamment chaque image vidéo et ne pas prétendre que LightCraft est un éditeur vidéo. |
| Visuel déjà validé, correct ou sans gain | Contrôle concluant, conserver. Éviter la retouche répétitive. |

## Protocole avant/après

1. **Contexte.** Identifier thème, pays et lieu documenté : T1 Chine, T2 Martinique, T3 New York/Brooklyn. Fixer heure, météo, sources lumineuses et objectif didactique. Identité/teint des personnages cohérents, lieux originaux ou reconstitutions signalées.
2. **Lumière physique d'abord.** Le soleil, le ciel, les fenêtres, les sources artificielles et ombres de contact expliquent la scène. Corriger le modèle ou le rendu si source/ombre incohérente. Un éclairage éteint n'émet pas de lumière ; une scène de nuit doit rester crédible, et une scène sous kiosque garde un extérieur et des ombres cohérents.
3. **LightCraft, sur une copie.** Ouvrir la référence, vérifier histogramme, hautes lumières écrêtées, ombres utiles, balance des blancs, microcontraste et saturation. Corriger progressivement exposition et tonalité ; limiter les masques locaux aux zones réellement utiles. Éviter HDR artificiel, halos, peau dénaturée et décors uniformisés. Utiliser des réglages reproductibles et une référence par séquence.
4. **Livraison.** Préserver original, métadonnées et licence ; exporter copie sRGB adaptée au web et au hors-ligne. Pour animation, vérifier continuité entre plans, pas de pompage d'exposition ni scintillement. Ne jamais modifier les voix, séquences ou films réservés/validés sans accord.
5. **Comparer.** Montrer avant/après de même cadrage et résolution, sur petit écran et TNI si disponible. Contrôler quatre piliers : pédagogie, didactique, fiabilité, esthétique ; innovation uniquement si utile. Zéro erreur scientifique majeure. Si aucune amélioration visible/utile, conserver avant.
6. **Journal.** Renseigner : chemin et empreinte de l'original, classification, référence/lieu/heure, version de LightCraft, réglages ou motif de non-retouche, fichier exporté et empreinte, tests réels, droits et décision. Lecture préalable de Pascal obligatoire avant toute fusion.

## Qualification locale vérifiée

LightCraft 0.24.0, moteur portable officiel Storytold, archive SHA-256 `c5e574d2b5740d30c55ae7b29ebeb6f2adaf0d97d76cd411c7b24b4f3256158b`. Essai du 31/12/2026 sur mire originale (480 × 270) :
```text
lightcraft-cli render <mire.png> -o <copie.png> --set light.exposure=0.7
```
Le moteur a détecté la RTX 3070 Laptop (DirectX 12), exporté une image de mêmes dimensions, et la comparaison de pixels a confirmé une modification. C'est un test de fonctionnement, pas une validation esthétique d'une BD ni une mesure générale de performance. Choisir les paramètres selon le plan, jamais appliquer mécaniquement +0,7.

Si LightCraft indisponible : conserver l'original ou effectuer un contrôle avec l'outil validé approprié ; consigner l'exception et ne jamais inventer un test. Le registre de studio local donne le chemin exact du binaire ; aucun MCP global ni téléchargement automatique de modèle tiers.

Sources : [LightCraft officiel](https://github.com/storytold/lightcraft), [release 0.24.0](https://github.com/storytold/lightcraft/releases/tag/v0.24.0), [architecture colorimétrique](https://github.com/storytold/lightcraft/blob/main/docs/architecture.md).

## Cas de recette à soumettre à Claude C2/C3

- Kiosque martiniquais : éclairage local utile, ombre réelle, temps du jour et lisibilité préservés.
- Shanghai illuminée : comparaison avec références documentées, ne pas déplacer la façade ni inventer d'émetteurs.
- Capture Packet Tracer : aucun filtre ; préserver valeurs et interfaces.
- Schéma chaîne d'énergie : préserver codes et contraste, pas d'étalonnage créatif.
- Animation d'un lampadaire : état ON/OFF physiquement juste, étalonnage des plans cohérent, ne pas éclairer un luminaire éteint.
- Photo réellement utilisée comme preuve : original intact, correction minimale déclarée.
- Visuel déjà premium : motivation écrite de non-retouche.

Ces cas sont une grille de recette proposée ; ils ne sont pas déclarés tous exécutés. Validation C2/C3 indépendante avant activation.
