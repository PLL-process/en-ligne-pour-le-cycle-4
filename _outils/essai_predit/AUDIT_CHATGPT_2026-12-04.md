# Audit ChatGPT des animations — relu point par point (05/12/2026)

Pascal a joint cinq messages de ChatGPT (04/12/2026) : « voici un audit de chatgpt . installe tout et effectue les
modifications ». Relus avec le skill `relire-un-audit-externe` : chaque constat vérifié sur le dépôt (`main` du
04/12/2026, f394c34) avant toute correction ; chaque proposition jugée, et l'existant cherché d'abord (n°208).

Légende : ✅ confirmé · ♻️ déjà là ou déjà corrigé · ❌ non reproduit · 💡 idée retenue et faite · 🔶 laissée à Pascal.

## Les constats

| Remarque de l'audit | Statut | Ce que dit le dépôt |
|---|---|---|
| Freins 5e_C1.2 : la figure numérote la jante 3 et les patins 8, le film les numérote 5 et 4 | ✅ | `_generation/freins_iso/build.mjs` (PIECES : jante n°3, patins n°8) contre `SOURCES_MEDIAS.md` (film : ① levier, ② ce qui transmet, ③ ce qui pousse, ④ ce qui frotte sans tourner, ⑤ ce qui tourne et frotte). Corrigé dans la PR du thème 1 : la figure prend les numéros du film |
| Station 3e_C4.1 : séance 1 = chaîne, séance 2 = batterie et 72 h ; convertisseur 12 V → 5 V ; basculement | ✅ | activités 1 et 2 de la séquence |
| Lampadaire 5e : la séance 3 aborde l'ajout et l'enlèvement | ✅ | `5e_C5.1` séance 3, activité 3 : « AJOUTER de la matière (impression 3D) ou EN ENLEVER (découper, percer, poncer) » |
| Hangzhou 4e : témoignages de Feng et Chen, l'incertitude devant la borne | ✅ | `4e_C2.1` ; la durée de « 8 s » est un choix de l'audit, pas une donnée de la séquence (déverrouiller : 29 s en moyenne) |
| Pont numérique 3e : activité de routage dans Packet Tracer | ✅ ♻️ | `3e_C4.8` a déjà un simulateur « poste-frontière » (aller avec ou sans la route de R-MQ) ; manquait la route du retour |
| Dé 5e : le TP invite à regarder de profil | ✅ | `atelier-cao/tp_5e_de_calottes.html`, étapes 2 et 5 |
| Jardin 4e : seuils 35 et 45 % | ✅ ♻️ | `4e_C9.1` a déjà un chronogramme animé de l'hystérésis (moteur des algorigrammes, lecteur pas à pas) ; manquaient les deux parcours qui arrivent à 40 % |
| mBot2 3e : seuil de 15 cm, simulateur | ✅ | `tp_mbot2_python.html` : `elif d < SEUIL` avec `SEUIL = 15` ; le robot simulé est une console (sans pas à pas) |
| Domotique 4e : 800 lux, 50 km/h, le Bonus demande l'ordre des tests | ✅ | `tp_algorigrammes_domotique.html`, Bonus ① ② ③ |
| Shenzhen 5e : l'objet et l'information qu'il transmet | ✅ | `5e_C2.1` : famille des « données » ; « sans l'identifiant, la borne ne débloque rien » |
| Socle 4e : outil, cible, 0,25 mm, avant l'étape 9 | ✅ | `atelier-cao/tp_4e_socle_assemblage.html`, étape 9 « Creuser l'empreinte » |
| Chengdu 5e : captures de Calc sur le tri, « Étendre la sélection » | ✅ | `5e_C1.1` |
| Entraînement DNB 3e : la station lit le vent une fois par minute | ✅ | exercice 6 (« chaque minute ») ; seuil de la sirène : 90 km/h |

## Les outils

| Outil proposé | Statut | Décision |
|---|---|---|
| Anatomy, Blender, FFmpeg | ♻️ | déjà installés et employés |
| Three.js | ♻️ | déjà dans le dépôt : `_ressources-communes/objet3d/` (three.js 0.187.0, hors ligne, `file://`) |
| `<model-viewer>` | décidé : non | non installé (Pascal, 05/12/2026 : « 2a ») : il ferait doublon avec `objet3d`, et c'est un module ES qui charge son modèle par le réseau (`fetch`), ce qui échoue en `file://` (clé, réseau du collège, n°305). L'intention (faire tourner les pièces Onshape) passe par `objet3d` |
| Teardown (elvarofficial/teardown) | 💡 | audité (MIT, aucun appel réseau, scripts locaux : ffmpeg, Python, Chromium) et proposé comme skill épinglé sur le commit `a91262a`, comme Anatomy |
| ThreeRT, React Three Fiber, Babylon.js, particules | 🔶 | l'audit lui-même les laisse « pour plus tard » : non installés |

## Les manipulations proposées (toutes faites)

| Page | Manipulation | Lot |
|---|---|---|
| `3e_C4.1` | La nuit tombe, le secteur se coupe | thème 2, #1095 |
| `3e_C4.1` | Deux batteries identiques (6 W × 2 h contre 12 W × 1 h) | thème 2, #1095 |
| `5e_C5.1` | D'où vient le trou ? | thème 2, #1095 |
| `3e_C4.8` | La route du retour (extension du poste-frontière) | thème 2, #1095 |
| `4e_C6.2` TP | Deux stores, une rafale | thème 2, #1095 |
| `3e_C6.2` entraînement DNB | La rafale que la station n'a jamais vue | thème 2, #1095 |
| `5e_C1.2` | Freins : mêmes numéros partout, « Arrêt au premier contact » | thème 1, #1099 |
| `5e_C1.1` | Chengdu : trier les valeurs seules ou les lignes entières | thème 1, #1099 |
| `5e_C2.1` | Shenzhen : même téléphone, même vélo, pourquoi verrouillé ? | thème 1, #1099 |
| `4e_C2.1` | Hangzhou : deux bornes, la même durée | thème 1, #1099 |
| `5e_C7.2` (atelier CAO, palier 6) | Les deux dés : voir en coupe, en 2D (TP de prise en main : prévision sans question écrite, n°81) | thème 3, #1098 |
| `4e_C7.2` (atelier CAO, palier 9) | Le socle : quel volume va disparaître ? Coupe 2D, outil/cible inversés, loupe du jeu (n°81, sans question écrite) | thème 3, #1098 |
| `4e_C9.1` | Le jardin : deux parcours qui arrivent à 40 % | thème 3, #1098 |
| `3e_C9.1` | mBot2 : 14, 15 et 16 cm | thème 3, #1098 |

L'idée transversale de l'audit (« garder la prédiction de l'élève visible après l'essai ») est devenue un moteur commun,
`_outils/essai_predit/` : il applique la n°374, il n'ajoute pas de règle.

## Les décisions de Pascal (05/12/2026, « 1b 2a 3a 4a »)

| Question | Décision |
|---|---|
| Le jardin `4e_C9.1` passe à 168 min déclarées pour 3 × 55 (−3 min) avec son essai | rien ne change : l'essai reste, les autres durées aussi |
| `<model-viewer>` | pas installé : doublon d'`objet3d`, échoue en `file://` |
| Les essais des TP de prise en main (atelier CAO) n'ont pas de question écrite (n°81) | gardé : la prévision porte sur ce que fera le logiciel, le geste dans Onshape répond |
| Hangzhou : 8 s par borne au lieu des 29 s du relevé | gardé : l'attente raccourcie est dite dans la consigne |
