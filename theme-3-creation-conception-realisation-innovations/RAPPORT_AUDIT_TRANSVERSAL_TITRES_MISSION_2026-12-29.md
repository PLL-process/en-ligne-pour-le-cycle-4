# Audit transversal — numérotation des sous-activités et titres miroirs Mission

Base d’inventaire : arbre 4371762c91484b18f68730ef05305cfe93462222. 70 supports `sequence_*.html` et `tp_*.html` présents dans les trois thèmes, tous récupérés avec vérification SHA de blob.

| Thème | Supports | Écrans construits |
|---|---:|---:|
| theme 1 | 12 | 565 |
| theme 2 | 17 | 824 |
| theme 3 | 41 | 1295 |

Total : **70 supports, 2 684 écrans construits, 0 échec de construction.** Il s’agit du plan produit par le vrai moteur Mission (JSDOM), pas d’un comptage visuel navigateur.

## Règle de détection reproductible

1. Examiner chaque séquence/TP, sans fusionner les activités de séances différentes. Comparer les en-têtes numérotés de source, titres de barre Mission et identifiants de champ.
2. Distinguer une répétition vraie de question (même identifiant dans des écrans d’interrogation distincts de la même activité ou même question en même contexte) et une redondance d’interface (même titre de sous-partie déjà repris dans la barre). Les compteurs « 1 sur 5 » etc. ne sont pas des doublons.
3. Les ressources et grilles d’autocontrôle peuvent être légitimement reprises, ainsi que des questions dont le contexte change. Exclure les corrections/indices de la détection des questions actives ; relire les cas ambigus.
4. Ne jamais effacer d’interrogation, renuméroter naturellement les choix ou modifier les identifiants à cause d’un titre répété dans la barre. Correction locale minimale et tests de plan avant/après.

## Constat

Aucun ID de champ dupliqué, aucune réinterrogation d’un même champ sur deux écrans de la même activité, aucun doublon de titre de sous-partie source au périmètre examiné. Deux légitimes répétitions textuelles :
- T1, 3e C1.1 Tsinghua, activité 5, « Je relis ma production » : deux grilles d’autocontrôle de deux productions écrites distinctes. À conserver.
- T3, 3e C7.5 station à équiper, reprise S2 « Que t’impose-t-elle ? » : deux exigences différentes, vitesse du vent et alerte de jour/nuit ; champs et réponses différents. À conserver.

## Quatre séquences T3 affectées par le titre miroir

### [sequence_3e_C7_capteur-confort-ny.html](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/3e/3e_C7.1/sequence_3e_C7_capteur-confort-ny.html)
- s2 · rp-act2 : 3a — Construis un algorigramme et vérifie ses repères — 5 écran(s) ; identifiants a3o3, a3o1, a3o5, a3o2, a3o4.
- s2 · rp-act2 : 3b — Écris le pseudo-code, puis fais-le vivre en Python — 1 écran(s) ; identifiants écrit/protocole.

### [sequence_4e_C7_jardin-conception.html](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.1/sequence_4e_C7_jardin-conception.html)
- s1 · act1 : 1a — Remets la démarche en ordre (représentation schématique) — 5 écran(s) ; identifiants a1o4, a1o1, a1o5, a1o3, a1o2.
- s1 · act1 : 1b — Ton planning (CRCN 3.1 Développer des documents textuels) — 1 écran(s) ; identifiants écrit/protocole.

### [sequence_5e_C7_mini-projet-objet.html](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.1/sequence_5e_C7_mini-projet-objet.html)
- s1 · act1 : 1a — Suivre le planning du projet — 3 écran(s) ; identifiants a1p1, a1p2, a1p3.
- s1 · act1 : 1b — Tes deux solutions et ton choix — 1 écran(s) ; identifiants écrit/protocole.
- s2 · act3 : 3a — Complète et lis l’algorigramme — 5 écran(s) ; identifiants a3o3, a3o1, a3o5, a3o2, a3o4.
- s2 · act3 : 3b — Écris la règle, puis fais-la vivre en Python — 1 écran(s) ; identifiants écrit/protocole.

### [sequence_4e_C8_jardin-validation.html](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/4e/4e_C8.1/sequence_4e_C8_jardin-validation.html)
- s1 · rp-act1 : 1a — Remets le raisonnement de validation en ordre (représentation schématique) — 5 écran(s) ; identifiants a1o3, a1o5, a1o1, a1o4, a1o2.
- s1 · rp-act1 : 1b — Ton protocole (CRCN 1.3 Traiter des données) — 1 écran(s) ; identifiants écrit/protocole.

Correction C8 4e préparée dans le lot séparé de la page signalée (2 sous-titres). Ce lot transversal corrige les trois autres séquences et 8 sous-titres. Le titre reste dans la source, la page complète et l’impression ; la barre Mission l’annonce une fois. Les écrans, identifiants, réponses, ancrages, aides, corrections et films/voix sont conservés. Aucun changement de code d’évaluation ni moteur partagé.

## Non-régression
- 50 assertions GREEN, 3 RED sur les trois voisins ; 105 écrans Mission, 647 contrôles et 79 scripts inchangés.
- 3e C7.1 : base candidat B10 7006a938dbb1fde672c03ca2b0af70dc9eaccea5 ; 4e et 5e C7.1 : fichiers B9, non modifiés par B10. Le nouveau contrôle du simulateur de confort est intégré et préservé.
- Confirmation après ouverture navigateur souhaitable ; pas de Chromium local (binaire absent). Aucun push par cet agent.
