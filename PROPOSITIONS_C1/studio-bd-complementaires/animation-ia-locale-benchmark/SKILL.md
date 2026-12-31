---
name: animation-ia-locale-benchmark
description: Évaluer les modèles image-vers-vidéo et les workflows IA visuels pour un poste local ou des services à crédits gratuits, sans installation ou coût non autorisés ; utiliser avec ComfyUI, LTX ou Kling AI pour des prototypes narratifs.
---

# IA visuelle locale : benchmark mesuré — C1

## Contraintes
0 € de service, aucun compte multiple ni contournement de quotas. Ne pas supposer que le modèle gratuit accepte l'usage public ; vérifier la licence de la version des POIDS, pas seulement la licence du logiciel. Pas de visages identifiants d'élèves, données PRONOTE, voix validées, imitation d'un artiste ou personnage protégé. Sortie silencieuse pour la BD ; aucune musique protégée ni réutilisation ambiguë.

## Avant installation
Inventorier VRAM, RAM, stockage, contraintes réseau et versions Python/GPU. Isoler l'installation portable sur un disque disposant réellement de place; pas d'installation volumineuse sur une partition système saturée. Pas de modèle de plusieurs dizaines de Go ou d'entraînement LoRA avant essai d'un modèle léger. Le modèle local et son environnement doivent pouvoir fonctionner sans appel cloud ; vérifier la désactivation des nœuds partenaires et le mode hors ligne documenté de ComfyUI.

## Banc comparatif
Même image validée, prompt et intention narrative, 3–5 s si disponible, résolution modeste (p. ex. 512–768 px dimension longue selon modèle), 2 essais maximum par outil et arrêt mémoire si nécessaire :
A. animation déterministe Blender 2,5D (référence contrôle),
B. Kling AI dans le quota gratuit exact vérifié (skill budget zéro),
C. ComfyUI + variante légère LTX-Video 2B distilled/quantifiée si la fiche et licence le permettent ; Wan 1.3B et modèles I2V lourds seulement si un banc matériel prouve la faisabilité.
Ne pas promettre la vitesse ni la résolution d'un matériel différent. Mesurer VRAM crête, RAM, taille poids/cache, temps réel, échecs, coût en crédits, cohérence temporelle, anatomie, décor, geste, lumière, caméra, lisibilité et droit d'usage. Conserver la graine/configuration et le résultat exact. Aucun modèle génératif n'est une preuve physique.

## Porte
Un gagnant seulement si gain visuel ET pédagogique, pas de régression scientifique, coût exact zéro, export portable, compatibilité licence établie. Si résultat instable ou VRAM insuffisante, simplifier et revenir à Blender/Krita/Shotcut. Documenter les limites sans prétendre avoir testé les modèles.

## Références
- https://docs.comfy.org/
- https://docs.comfy.org/installation/system_requirements
- https://docs.comfy.org/tutorials/partner-nodes/overview
- https://github.com/Lightricks/LTX-Video
- https://github.com/Wan-Video/Wan2.1
- https://ir.kuaishou.com/news-releases/news-release-details/kling-ai-officially-launches-next-generation-kling-40-raising/

**Statut : proposition C1 à harmoniser avec Claude ; aucune activation ni installation automatique.**
