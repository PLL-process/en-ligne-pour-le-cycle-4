# Audit de la clé de voûte n°387 — une animation parle, et la voix suit chaque geste

Fichier engendré par `python3 _outils/audit_animations_son.py --ecrire` : ne pas éditer à la main.

Demande de Pascal (10/12/2026) : toutes les animations doivent avoir une bande sonore explicative qui se déclenche immédiatement ; mieux, une vidéo premium, réaliste, avec bande sonore. Le navigateur interdit tout son avant un geste de l'élève : la règle dit donc « dès le premier geste, sans second clic ».

## Mesure

| Mesure | Valeur |
|---|---|
| Pages lues (hors archives) | 432 |
| Pages qui portent une animation pas à pas | 12 |
| Animations pas à pas | 20 |
| … sur une page dont la voix est complète | 20 |
| Pages muettes (aucune voix) | 0 |
| Pages à voix partielle | 0 |
| Films dans `Films/` | 20 |
| … sans piste son, à voiser | 5 |
| … sans piste son, muets voulus (raison au tableau) | 13 |
| La voix suit le geste (source du lecteur) | oui |
| Pages qui parlent mais pas au geste | 0 |

## Pages avec animation

| Page | Animations | Voix | État | Au geste |
|---|---|---|---|---|
| `sequence_3e_C1.1-C1.4_tsinghua_feux.html` | 1 | herschel_etape (7) | parle | oui |
| `sequence-numerique-societe-economie-environnement-sante.html` | 1 | video_coute_etape (9) | parle | oui |
| `sequence-cybersecurite-protection-donnees.html` | 1 | site_voit_etape (8) | parle | oui |
| `sequence_5e_C1.1-C1.6_chengdu_air.html` | 1 | trois-principes_scene (11) | parle | oui |
| `sequence_5e_C2_shenzhen_station_velos.html` | 9 | shenzhen_angle_etape (6), shenzhen_besoin_etape (6), shenzhen_bete_etape (7), shenzhen_frontiere_etape (5), shenzhen_interacteurs_etape (7), shenzhen_liaisons_etape (8), shenzhen_pluie_etape (6), shenzhen_reparer_etape (6), shenzhen_sainte_luce_etape (6) | parle | oui |
| `sequence_5e_C3.1-C3.4_shanghai.html` | 1 | velo-cargo_scene (6) | parle | oui |
| `sequence_3e_C4.7-C4.8_internet_sainte_luce.html` | 1 | aller_retour_etape (9) | parle | oui |
| `sequence_4e_C4.7-C4.9_sos_serre_packet_tracer.html` | 1 | trois_adresses_etape (8) | parle | oui |
| `sequence_5e_C4.1-C4.8_lampadaire_intelligent.html` | 1 | chaines_lampadaire_etape (9) | parle | oui |
| `sequence_5e_C4.7-C4.8_reseau_local_packet_tracer.html` | 1 | deux_adresses_etape (9) | parle | oui |
| `sequence_4e_C8_jardin-validation.html` | 1 | situation_scene (7) | parle | oui |
| `sequence_4e_C9_jardin-programme.html` | 1 | pompe_etape (9) | parle | oui |

## Films

| Film | Piste son |
|---|---|
| `trois-principes_p1_lumiere.mp4` | muet voulu : joue sous une étape déjà parlée de l'animation : la voix de l'étape porte le propos, une seconde voix la couvrirait |
| `trois-principes_p1_lumiere.webm` | muet voulu : joue sous une étape déjà parlée de l'animation : la voix de l'étape porte le propos, une seconde voix la couvrirait |
| `trois-principes_p2_pesee.mp4` | muet voulu : joue sous une étape déjà parlée de l'animation : la voix de l'étape porte le propos, une seconde voix la couvrirait |
| `trois-principes_p2_pesee.webm` | muet voulu : joue sous une étape déjà parlée de l'animation : la voix de l'étape porte le propos, une seconde voix la couvrirait |
| `trois-principes_p3_rayonnement.mp4` | muet voulu : joue sous une étape déjà parlée de l'animation : la voix de l'étape porte le propos, une seconde voix la couvrirait |
| `trois-principes_p3_rayonnement.webm` | muet voulu : joue sous une étape déjà parlée de l'animation : la voix de l'étape porte le propos, une seconde voix la couvrirait |
| `trois-freins_disque.mp4` | muet voulu : document d'observation : l'élève regarde dans le rond puis répond ; une voix dirait la réponse (n°177) |
| `trois-freins_disque.webm` | muet voulu : document d'observation : l'élève regarde dans le rond puis répond ; une voix dirait la réponse (n°177) |
| `trois-freins_patins.mp4` | muet voulu : document d'observation : l'élève regarde dans le rond puis répond ; une voix dirait la réponse (n°177) |
| `trois-freins_patins.webm` | muet voulu : document d'observation : l'élève regarde dans le rond puis répond ; une voix dirait la réponse (n°177) |
| `trois-freins_tambour.mp4` | muet voulu : document d'observation : l'élève regarde dans le rond puis répond ; une voix dirait la réponse (n°177) |
| `trois-freins_tambour.webm` | muet voulu : document d'observation : l'élève regarde dans le rond puis répond ; une voix dirait la réponse (n°177) |
| `station-alerte_3d.mp4` | **aucune** |
| `station-alerte_3d.webm` | **aucune** |
| `jardin_3d.mp4` | **aucune** |
| `jardin_3d.webm` | **aucune** |
| `lampadaire_3d.mp4` | muet voulu : film source du générateur et de son banc, plus montré : la page montre `lampadaire_3d_narre` |
| `lampadaire_3d_narre.mp4` | oui |
| `lampadaire_3d_narre.webm` | oui |
| `lampadaire_3d_sans_numeros.mp4` | **aucune** |

## À compléter ou à remplacer

1. **P0, animation muette** : les pages ci-dessus classées « muette » : écrire la voix (`voix.py`, Piper, PC de Pascal), poser `voix` dans l'appel du lecteur, écoute de Pascal.
2. **P1, film sans piste son** : un film de `Films/` est une boucle de quelques secondes ; une vidéo qui explique porte une voix, des sous-titres et un bouton « Lancer avec le son » (pas d'autolecture : le navigateur la refuse).
3. **P2, voix partielle** : fichiers manquants, à régénérer.

