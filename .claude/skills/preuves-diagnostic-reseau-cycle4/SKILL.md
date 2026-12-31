---
name: preuves-diagnostic-reseau-cycle4
description: "Vérifier la justesse scientifique de tout ce qu'une page réseau du dépôt en-ligne-pour-le-cycle-4 affirme (câble vert, ping, commutateur, routeur, borne Wi-Fi, adresse et masque, analogie de la rue et du facteur), et faire diagnostiquer une panne par des essais qui prouvent quelque chose. À utiliser à chaque révision d'une séquence, d'un TP, d'un QCM ou d'une synthèse sur les réseaux, avec `reseau-packet-tracer` pour les captures."
---

# Diagnostic réseau : chaque preuve a sa portée

Première version de la Sentinelle (C1), relue et harmonisée par Claude (C2, C3) le 31/12/2026. `reseau-packet-tracer`
(n°389) dit comment **montrer** un réseau. Ce skill dit ce qu'on a le **droit d'en conclure**.

## Ce que prouve chaque observation

| J'observe | Je peux conclure | Je ne peux pas conclure |
|---|---|---|
| Le lien est vert | les deux appareils sont reliés et allumés | que les adresses sont bonnes, que le ping passera |
| Le ping répond | un message fait l'aller et le retour entre ces deux appareils, maintenant | que l'impression, le site ou l'application marche |
| Le ping ne répond pas | la communication testée n'aboutit pas | la cause, tant qu'un autre essai ne l'a pas isolée |
| Le service marche (page affichée, feuille imprimée) | ce service-là marche, dans ce montage | que tout le réseau marche |

## Les phrases à chasser

| À corriger | Pourquoi | Écrire plutôt |
|---|---|---|
| « L'appareil ne reçoit rien », « il a disparu » | on n'a testé qu'un ping | « Le ping de PC-Prof n'obtient pas de réponse. » |
| « Le ping prouve que tout fonctionne » | il ne teste pas le service | « Le ping prouve que les deux appareils communiquent. » |
| « Le commutateur bloque l'autre rue » | il ne regarde pas les adresses IP | « Le commutateur relie les appareils. Pour passer d'une rue à l'autre, il faut un routeur. » |
| « Le commutateur envoie le Wi-Fi » | c'est la borne | « Un câble va du commutateur à la borne ; la borne envoie le Wi-Fi. » |
| « Même rue = trois premiers nombres identiques » (sans réserve) | vrai seulement avec le masque 255.255.255.0 | ajouter « avec le masque 255.255.255.0 » au moins une fois par page |
| « .1 est la passerelle, donc il y a un routeur » | une adresse réservée n'est pas un appareil | « L'adresse .1 est réservée au routeur. Ici, il n'y en a pas. » |

Une box d'opérateur réunit routeur, commutateur et borne : la page le dit si elle en montre une.

**L'analogie du facteur** aide à comprendre qu'une adresse doit être unique. Elle ne décrit pas le vrai fonctionnement :
la page le dit une fois, en une ligne. Deux appareils avec la même adresse : la panne est réelle, mais son effet varie ;
ne pas promettre lequel des deux répondra.

**Le niveau.** Ces mots servent au rédacteur. Pour l'élève de 5e : relier, adresse, message, réponse. Adresse MAC,
trame, ICMP et ARP ne lui sont écrits que si la compétence du lot les demande, avec leur définition (n°312).

## Faire diagnostiquer

1. **Observe** le montage et le symptôme.
2. **Prévois** le résultat de l'essai (n°374).
3. **Teste une seule chose** : le lien, puis l'adresse et le masque, puis le chemin, puis le service.
4. **Compare** avec ta prévision.
5. **Corrige** le seul réglage mis en cause.
6. **Refais le même essai**, et dis ce qu'il prouve.

Le retour de la page nomme l'écart, pas la réponse. Un essai se fait dans le simulateur ou sur le réseau de la salle prévu
pour cela ; jamais de panne provoquée ni de recherche d'appareils sur le réseau du collège.

## Deux cas du dépôt, à traiter

- `4e` SOS serre, activité 4 (`#e4_5`) : PC-Prof en 192.168.20.x, capteur en 192.168.21.50, masque 255.255.255.0, pas de
  routeur. « Ne reçoit RIEN » est à remplacer par « le ping n'obtient pas de réponse, malgré le lien vert ». La bonne
  réponse ne change pas.
- `5e` salle techno : la borne se voit entre le commutateur et les appareils sans fil ; un ping juste ne prouve pas que
  l'imprimante imprime.

## Avant de livrer

- La même phrase fausse est cherchée partout : séquence, correction, attribut `data-pourquoi`, QCM, synthèse, texte
  alternatif, film.
- La bonne réponse, les valeurs et le barème n'ont pas bougé. Si la correction change le sens d'une question notée : à Pascal.
- Une consigne ou une phrase dite par la voix a changé : la voix est à refaire (voir `texte-clair-et-aere`).
- `python3 _outils/controle_reseau_packet_tracer.py` passe sur les pages touchées.
- L'essai a été rejoué dans le `.pkt` de la page, ou le rapport dit « non rejoué ».

## Sources

RFC 1122 § 3.3.1.1 (destination locale ou distante selon le masque), RFC 792 (ping), RFC 826 (ARP), sur
datatracker.ietf.org. Pour le rédacteur, pas pour l'élève.
