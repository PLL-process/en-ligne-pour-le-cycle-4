# Maquettes d'animations de réseau (10/12/2026)

Quatre animations pas à pas, nées d'une idée de Pascal (10/12/2026, d'après le « protocol explorer » en ligne) : montrer un échange réseau étape par étape, **à vitesse réduite**, avec la phrase de l'étape et ce que contiennent les messages.

| Fichier | Ce qu'il montre | Séance qui pourrait l'accueillir |
|---|---|---|
| `trajet_d_une_page_web.html` | le trajet d'une page web : navigateur, box, DNS, serveur | 4e_C4.7 (trois adresses) |
| `dns_en_detail.html` | la résolution d'un nom, en détail (« 4e étape » de la séance Internet) | 3e_C4.7 / 3e_C4.8 |
| `ping.html` | un ping : demande et réponse d'écho, une perte | 4e_C4.7 |
| `dhcp.html` | DHCP : les quatre messages qui donnent une adresse | 4e_C4.7 / 5e_C4.7 |

Chaque fichier est autonome (aucun réseau, aucune bibliothèque), se lit sans Internet (n°305) et porte le bloc « réseau » de la n°384.

## Pourquoi ce sont des maquettes, et pas des pages de séance

La clé de voûte n°389 (11/12/2026) dit qu'un réseau montré à l'élève est une **vraie capture de Packet Tracer**, jamais un dessin qui l'imite. Ces animations dessinent leurs appareils : elles ne sont donc câblées dans aucune séquence. Elles servent de **scénarios** : pour chacune, la suite est de rejouer l'échange dans le **mode Simulation** de Packet Tracer (filtre sur le protocole, vitesse réglée au plus lent), de capturer chaque pas par la fenêtre (skill `reseau-packet-tracer`) et de poser les captures dans le lecteur pas à pas commun, avec la voix (n°387).

Les captures se font sur le poste de Pascal : elles appartiennent aux vagues de la session « Captures Packet Tracer » (5e_C4.7, 3e_C4.8, 4e_C4.7, 3e_C4.7). Une maquette ne se câble pas dans une page sans cette étape, ou sans une ligne dans `GARDES` du contrôle qui dise pourquoi un dessin reste un dessin.
