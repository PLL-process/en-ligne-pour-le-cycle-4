# Les réseaux des séances, capturés dans Packet Tracer (clé de voûte n°389)

Décision de Pascal du 11/12/2026 : « Et partout ailleurs où on est dans le même cas. Faire skills et clefs de voûte pour
imposer ce choix pour les séances. » Règle et gestes : skill `reseau-packet-tracer`. Mesure :
`python3 _outils/controle_reseau_packet_tracer.py` (le registre `EN_ATTENTE` du contrôle est la vérité ; ce tableau en
donne le détail et la décision par dessin).

## Où on en est

| Vague | Séquence | Fichier `.pkt` déjà dans le dépôt | Pages | Dessins à remplacer | État |
|---|---|---|---|---|---|
| 0 | `5e_C4.1` lampadaire, séance 5 | construit le 11/12 : `5e_reseau_local_college_lampadaire.pkt` | séquence, QCM | 2 (`reseau_local_college_5e.svg`) | ✅ fait (pilote, PR de la n°389) |
| 1 | `4e_C4.1` jardin connecté | `4e_jardin_TECHNO-C4.pkt` | séquence, QCM | 2 (`reseau_jardin_ip.svg`) | ✅ fait le 11/12 |
| 2 | `5e_C4.7` réseau de la salle techno | `5e_reseau_local_TECHNO-C4.pkt` | séquence, QCM, synthèse élève | 12 | ✅ fait le 11/12 (9 captures, plan de la salle en fond) |
| 3 | `3e_C4.8` pont numérique | `3e_routage_MQ_NY_TECHNO-C4.pkt` | séquence, QCM, synthèse élève | 11 | ✅ fait le 11/12 (9 captures, plan Martinique · océan · New York en fond) |
| 4 | `4e_C4.7` SOS serre | `4e_serre_TECHNO-C4.pkt`, `_DEPART`, `_PANNE_A/B/C` | séquence, QCM SOS serre, QCM XXL, synthèse élève | 18 | ✅ fait le 11/12 (14 captures, plan salle · local technique · serre en fond ; 2 dessins du QCM XXL gardés comme concepts) |
| 5 | `3e_C4.7` Internet jusqu'à Sainte-Luce (Filius) | aucun | séquence | 1 (`reseau_college_vers_internet.svg`) | à faire : capture Filius si Filius est sur le poste, sinon Packet Tracer |

Total au 11/12/2026, après le pilote : **44 dessins dans 13 pages** ; après la vague 1 : 42 dans 11, tous du thème 2 (C4) ; après la vague 2 : 30 dans 8 ; après la vague 3 : 19 dans 5 ; après la vague 4 : 1 dans 1.

## Le détail, dessin par dessin

Légende : **C** = remplacé par une capture de la vue logique (le réseau) ; **G** = remplacé par la capture du geste dans
le logiciel ; **D** = reste un dessin (écrit dans `GARDES` du contrôle, avec sa raison).

| Séquence | Dessin | Ce qu'il montre | Décision |
|---|---|---|---|
| `5e_C4.1` | `reseau_local_college_5e.svg` | le réseau local du collège | C — fait, archivé |
| `4e_C4.1` | `reseau_jardin_ip.svg` | le réseau du jardin, ses adresses | C — fait, archivé |
| `5e_C4.7` | `reseau_salle_techno_topologie.svg` | la topologie de la salle | C — fait, archivé |
| `5e_C4.7` | `pt_interface_annotee.svg` | l'interface de Packet Tracer, annotée | G (légendes numérotées à côté de l'image, rien dessiné dessus) — fait, archivé |
| `5e_C4.7` | `pt_cablage_menus.svg` | le menu des prises au câblage | G — fait, archivé |
| `5e_C4.7` | `pt_wifi_ssid_module.svg` | le SSID et le module Wi-Fi | G — fait, archivé |
| `5e_C4.7` | `pt_ip_configuration.svg` | la fenêtre IP Configuration | G — fait, archivé |
| `5e_C4.7` | `pt_ping_simulation.svg` | le ping et le mode Simulation | G — fait, archivé |
| `3e_C4.8` | `schema_deux_reseaux_mq_ny.svg` | les deux réseaux et les deux routeurs | C — fait, archivé |
| `3e_C4.8` | `pt_config_interface_routeur.svg` | l'interface d'un routeur | G — fait, archivé |
| `3e_C4.8` | `pt_route_statique.svg` | la fenêtre Static Routes | G — fait, archivé |
| `3e_C4.8` | `pt_ping_tracert_mq_ny.svg` | ping et tracert | G — fait, archivé |
| `3e_C4.8` | `pt_simulation_2routeurs.svg` | l'enveloppe qui passe les deux routeurs | G — fait, archivé |
| `3e_C4.8` | `conception_deux_reseaux_recette.svg` | la conception de l'élève au cahier | D (n°22) |
| `4e_C4.7` | `serre_topologie_etoile.svg` | la topologie en étoile de la serre | C — fait, archivé |
| `4e_C4.7` | `pt_palette_choisir_materiel.svg` | la palette des appareils | G — fait, archivé |
| `4e_C4.7` | `pt_choisir_cable_fa0.svg` | le choix du câble et de la prise | G — fait, archivé |
| `4e_C4.7` | `pt_renommer_enregistrer.svg` | renommer, enregistrer | G — fait, archivé |
| `4e_C4.7` | `pt_ip_configuration_passerelle.svg` | l'IP et la passerelle | G — fait, archivé |
| `4e_C4.7` | `pt_ping_capteur_50.svg`, `pt_ping_reussi_serre.svg` | deux pings | G — fait, archivé |
| `4e_C4.7` | `pt_panne_mauvaise_rue.svg`, `pt_panne_liaison_coupee.svg` | deux pannes (fichiers `_PANNE_*`) | G — fait, archivé |
| `4e_C4.7` | `pt_realtime_simulation_pdu.svg`, `pt_simulation_enveloppe.svg` | Realtime / Simulation, l'enveloppe | G — fait, archivé |
| `4e_C4.7` | `reseau_local_schema.svg`, `reseau_routeur_lan_internet.svg` (QCM XXL) | un réseau local, un routeur vers Internet | C (le réseau de la serre, ou un réseau construit pour la question) → gardé (GARDES, 11/12 : concepts génériques, pas le réseau de la classe) |
| `4e_C4.7` | `reseau_zigbee_maillage.svg`, `reseau_nfc_paiement.svg`, `reseau_rfid_portique.svg`, `reseau_bluetooth_paire.svg`, `reseau_filaire_vs_sansfil.svg` | des technologies sans fil | D (concepts, pas un réseau de la classe) |
| `4e_C4.7` | `reseau_rj45_cable.svg`, `reseau_switch_ports.svg` | une prise, une face avant | D (objets vus de près) |
| `3e_C4.7` | `reseau_college_vers_internet.svg` | le réseau du collège jusqu'à Internet | C (Filius ou Packet Tracer) |
| `3e_C4.7` | `table_routage_jeu.svg`, `doc_table_routage_r2.svg`, `decoupage_en_paquets.svg`, `trajet_message_martinique_monde.svg` | tables, paquets, carte | hors contrôle (pas un réseau à construire) |
| `4e_C4.7` | `plan_adressage_serre.svg`, `doc_plan_adressage_serre.svg` | le plan d'adressage (une table) | hors contrôle |

## Comment une vague se fait

Une séquence par PR, branche transversale `fable/packet-tracer-<code>` (la liste des fichiers hors ligne, n°384, est
hors du périmètre d'un thème) : ouvrir le `.pkt` du dépôt sur le poste de Pascal, construire ou ranger, capturer, poser,
archiver les SVG remplacés, baisser la ligne d'`EN_ATTENTE`, cocher la ligne ci-dessus. Skill `reseau-packet-tracer`.

## Ce qui reste (11/12/2026, fin de la session des vagues 1 à 4)

- **Vague 5, `3e_C4.7`** : `reseau_college_vers_internet.svg` (le réseau local du collège, puis Internet en maillage de
  sept routeurs) reste au registre EN_ATTENTE. À construire dans Packet Tracer (ou Filius, l'outil de la séquence) :
  deux PC, la station d'alerte, le commutateur, le routeur du collège, puis quelques routeurs vers la maison, la mairie
  et le réseau mobile, posés sur un plan des lieux (collège de Sainte-Luce, câble sous-marin, Paris).
- **Fichiers `4e_serre_DEPART.pkt` et `4e_serre_PANNE_A/B/C.pkt`** : sans plan des lieux. Y poser le même arrière-plan
  (`4e_C4.7/_generation/reseau_packet_tracer/fond_serre_4e.jpg`, en PNG 720 px) et les mêmes places que le fichier maître.
- **Animation « trois adresses » (`4e_C4.7`)** : elle dit « de 0 à 12 millisecondes » (mesure du 06/08), la page dit
  « 0 à 17 ms » (mesure du 11/12). Changer le nombre demande une nouvelle prise de voix (Piper) et l'écoute de Pascal.
