# Audit expert – Passage du site en « Ultra-premium total »

**Site audité** : [https://pll-process.github.io/en-ligne-pour-le-cycle-4/index.html](https://pll-process.github.io/en-ligne-pour-le-cycle-4/index.html)  
**Date** : 5 décembre 2026  
**Objectif** : Faire passer le site de Technologie Cycle 4 (programme 2024) au niveau « Ultra-premium total » (rendu visuel, animations, interactivité 3D, polish pédagogique).

---

## 1. Diagnostic global

### Points forts actuels (déjà très solides)
- Architecture claire et normative : Thème → Compétence → Niveau → Repère (BO n°9 du 29 février 2024).
- Interactivité native de qualité : sauvegarde locale, mode essentiel, parcours Simulation / Sans matériel, bancs d’essai, QCMs avec correction, auto-évaluation.
- Contenu pédagogique dense, aligné socle + CRCN + progressivité 5e → 4e → 3e.
- Déploiement GitHub Pages propre et maintenable.
- Présence déjà de simulations (bancs d’essai, Packet Tracer, Vittascience, etc.).

### Écarts vers l’Ultra-premium
- Visuels majoritairement statiques ou générés (Canva / IA basique).
- Peu ou pas d’animations cinématiques, de modèles 3D manipulables, de particules (flux de données, électrons, eau, lumière).
- Absence de micro-interactions premium (transitions fluides, états animés, feedback visuel/sonore haut de gamme).
- Pas de modèles 3D photoréalistes des objets techniques centraux (jardin connecté, mBot2, dé Onshape, lampadaire, station cyclonique…).
- Narration audio absente.

---

## 2. Recommandation sur Adobe

**Ne pas payer Adobe.**

| Besoin | Adobe | Alternative recommandée |
|--------|-------|-------------------------|
| Modélisation 3D + rendu photoréaliste | Substance 3D | **Blender** (supérieur et gratuit) |
| Animations interactives web | Animate / After Effects → Lottie | **Rive** ou **GSAP** + SVG |
| Scènes 3D interactives navigateur | Quasi inexistant | **Three.js** / React Three Fiber |
| Montage et polish vidéo | Premiere / After Effects | **DaVinci Resolve** (gratuit) |
| Design d’interface | XD / Photoshop / Illustrator | **Figma** (déjà disponible) |

**After Effects seul** peut avoir un intérêt limité pour des vidéos d’explication très soignées, mais ce n’est pas indispensable.  
**Creative Cloud complète** : non recommandé (coût élevé, faible adéquation avec le web interactif pédagogique).

Le stack libre recommandé ci-dessous donne un résultat **plus moderne, plus interactif et mieux adapté au web** pour un coût proche de zéro.

---

## 3. Stack recommandé pour l’Ultra-premium total

| Priorité | Outil | Rôle | Prix | Commentaire |
|----------|------|------|------|-------------|
| 1 | **Blender** | Modélisation 3D photoréaliste + animation + rendu | Gratuit | Cœur de la pipeline |
| 2 | **Three.js** / React Three Fiber | Scènes 3D interactives dans le navigateur | Gratuit | L’élève manipule, coupe, zoome |
| 3 | **Rive** | Animations vectorielles interactives à états | Gratuit (usage éducatif large) | Algorigrammes, micro-interactions |
| 4 | **GSAP** | Animations JS haute performance | Gratuit | Complément pour les pages existantes |
| 5 | **Spline** | 3D web rapide (alternative no-code) | Gratuit / Pro | Objets moins techniques |
| 6 | **Figma** | Design system, overlays, prototypes | Gratuit | Cohérence visuelle globale |
| 7 | **DaVinci Resolve** | Compositing et color grading | Gratuit | Polish cinématique des vidéos |
| 8 | **Voice** (connecteur) | Narration audio premium | — | Voix off des séquences |

**Pipeline type**  
Blender (modèle + animation) → export glTF → Three.js (interaction) + Rive/GSAP (UI et 2D) → déploiement Vercel ou GitHub Pages.

---

## 4. Préconisations par grandes familles de séquences

### A. Séquences « Jardin connecté » (4e_C9.1 / C9.2 / C9.3 et associées)
- **Séance 1** (règle → algorigramme) : algorigramme animé Rive (apparition progressive + flux de données).
- **Séance 2** (code) : banc d’essai Three.js (humidité animée, pompe avec particules d’eau, hystérésis visualisée).
- **Questions / activités** : feedback animé premium + vue 3D du jardin (sonde, pompe, relais) manipulable.
- **Bonus pince** : simulation physique légère (force capteur) en Three.js + Rapier.

### B. Séquences mBot2 / Python (3e_C9)
- Modèle 3D du mBot2 (Blender → Three.js) avec visualisation du capteur ultrason (ondes) et des variables.
- Animation des variables (boîtes qui se remplissent).
- Exécution visuelle pas-à-pas du code.

### C. Séquences CAO / Dé Onshape (5e et 4e)
- Vidéos courtes premium des étapes (Blender ou captures Onshape + polish DaVinci).
- Modèle 3D interactif avec coupe animée pour « Voir en coupe » et socle nombre d’or.
- Animations des proportions pour les EPI maths/arts.

### D. Algorigrammes (tous niveaux)
- Remplacer les images statiques par des algorigrammes Rive ou SVG+GSAP interactifs.
- Entraînement DNB : version interactive avec feedback immédiat animé.

### E. Stations, lampadaires, bornes, capteurs (Thèmes 1-2-3)
- Un modèle 3D glTF ultra-réaliste par objet technique principal.
- Chaînes d’énergie et d’information avec particules animées.
- Animations de dysfonctionnements (clignotement, surchauffe, rupture).

### F. QCMs et questions en général
- Transitions premium entre questions (GSAP).
- Feedback visuel/sonore différencié.
- Renforcement du mode « mission » (barre de progression animée, badges).

---

## 5. Plan de déploiement progressif

1. **Quick wins (1-2 semaines)**  
   GSAP + Rive sur 2-3 séquences phares (jardin connecté + algorigrammes).

2. **Objets 3D (1 mois)**  
   Modéliser le jardin connecté et le mBot2 dans Blender, intégrer via Three.js.

3. **Système global**  
   Design system Figma + narration Voice + polish DaVinci sur les vidéos.

4. **Montée en charge**  
   Appliquer le même template aux séquences prioritaires (statut « à actualiser » ou « partiel » en premier).

---

## 6. Conclusion

Le site est déjà d’un très bon niveau pédagogique et technique.  
Le passage en « Ultra-premium total » est réaliste et rentable en restant sur le stack libre recommandé (Blender + Three.js + Rive + GSAP + Figma + DaVinci Resolve).  

**Adobe n’est pas nécessaire** et n’apporterait pas de gain significatif par rapport à ce stack, tout en générant un coût récurrent.

---

## 7. Traitement chronologique des trois thèmes

Les trois thèmes du programme 2024 sont traités dans l’ordre officiel. Pour chaque thème, les préconisations ultra-premium sont prioritaires sur les séquences les plus visibles et les objets techniques centraux.

### Thème 1 — Les objets et les systèmes techniques : leurs usages et leurs interactions à découvrir et à analyser

**Compétences principales** : C1 (usages et évolutions), C2 (interactions objet/environnement/utilisateurs), C3 (caractériser et choisir).

**Priorités ultra-premium** :
- **Séquences lampadaire intelligent / SOS panne** (5e) : modèle 3D du lampadaire (Blender → Three.js) avec chaîne d’information animée (capteur → traitement → actionneur). Particules pour le flux de données. Animation de panne (clignotement, absence de réponse).
- **Bornes Hangzhou / Pékin** (4e / 3e) : vue 3D interactive de la borne avec algorithme de parcours animé (Rive ou Three.js). Visualisation des interactions utilisateur / système.
- **Air / freinage / données** (5e) : simulations enrichies avec graphiques animés GSAP et particules pour les flux.
- **Questions et QCMs** : feedback visuel premium + mini-animation de l’objet technique concerné quand la réponse est validée.

**Livrables prioritaires Thème 1** :
1. Modèle 3D lampadaire + chaîne d’information.
2. Algorigrammes interactifs Rive pour les séquences de programmation associées.
3. Vidéos courtes (DaVinci) des interactions objet/utilisateur.

### Thème 2 — Structure, fonctionnement, comportement : des objets et des systèmes techniques à comprendre

**Compétences principales** : C4 (organisation interne et échanges), C5 (dysfonctionnements), C6 (comprendre et modifier un programme).

**Priorités ultra-premium** :
- **Organisation interne** (C4) : coupes 3D animées des objets (résistance, LED, capteurs, cartes) — exactement dans l’esprit de la demande initiale. Blender pour les modèles photoréalistes, Three.js pour l’interactivité (coupe, zoom, éclaté).
- **Algorigrammes** (C6) : remplacement systématique des schémas statiques par des versions Rive interactives (flux animé, conditions qui s’allument, boucles visibles).
- **Dysfonctionnements** (C5) : animations de panne (surchauffe, rupture de chaîne, valeur aberrante de capteur) avec diagnostic guidé.
- **Entraînement DNB algorigrammes** : version interactive premium avec chronomètre et feedback immédiat.

**Livrables prioritaires Thème 2** :
1. Bibliothèque de coupes 3D (composants électroniques + systèmes).
2. Pack d’algorigrammes Rive réutilisables.
3. Simulateurs de dysfonctionnement animés.

### Thème 3 — Création, conception, réalisation, innovations : des objets à concevoir et à réaliser

**Compétences principales** : C7 (imaginer, concevoir, réaliser), C8 (valider par simulation ou test), C9 (concevoir, écrire, tester, mettre au point un programme).

**Priorités ultra-premium** :
- **Jardin connecté** (4e_C9) : priorité absolue. Banc d’essai 3D Three.js (sonde, pompe, particules d’eau, hystérésis). Algorigramme Rive. Modèle 3D du jardin manipulable.
- **mBot2 / Python** (3e_C9) : modèle 3D du robot avec visualisation ultrason et variables animées.
- **Dé Onshape / CAO** (5e-4e) : modèle 3D interactif avec coupe animée et visualisation du nombre d’or.
- **Stations cycloniques / capteurs de confort** : modèles 3D + chaînes d’information animées + validation par simulation premium.
- **Questions et activités** : feedback animé + lien direct vers la scène 3D correspondante.

**Livrables prioritaires Thème 3** :
1. Scène 3D complète du jardin connecté (banc d’essai interactif).
2. Modèle mBot2 interactif.
3. Pack CAO (dé + socle) en 3D.

---

## 8. Ordre de réalisation recommandé (chronologique)

1. **Thème 1** — Lampadaire + bornes (modèles 3D + chaînes animées).
2. **Thème 2** — Bibliothèque de coupes 3D + algorigrammes Rive.
3. **Thème 3** — Jardin connecté (scène 3D complète) puis mBot2 et CAO.

Chaque thème peut être livré progressivement (quick wins d’abord, puis modèles 3D).

---

*Audit mis à jour — traitement chronologique des trois thèmes intégré.*
