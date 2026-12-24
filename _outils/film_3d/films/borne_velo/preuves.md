# « Voyage dans la borne » : ce que le film affirme, et ce qui doit rester vrai

Film pour la 4e : `4e_C4.1`, `4e_C4.2` (chaîne d'énergie), `4e_C4.4` (chaîne d'information). Le même objet que dans `4e_C2.1`, vu de l'intérieur.

## Le registre des affirmations

| # | Ce que dit la voix, ou l'image | Ce qui l'établit | Ce qui est simplifié |
|---|---|---|---|
| A1 | Une carte sans contact n'a pas de pile ; les ondes du lecteur lui donnent un peu d'énergie | Cours du CNAM, « NFC » (S. Bouzefrane) ; « Communications à grande distance avec un lecteur ISO 14443 » (SSTIC 2024) : la carte tire du champ du lecteur son alimentation électrique ; 13,56 MHz, moins de 10 cm | « les ondes » : c'est un transfert d'énergie par induction, entre deux bobines. Elles sont orange, comme toute l'énergie du film |
| A2 | Sa puce répond par un numéro (voix) ; il s'écrit avec des 0 et des 1 : 27 s'écrit 00011011 (image) | 16 + 8 + 2 + 1 = 27 ; programme 2024, « le bit : élément minimum d'information, symboles 0 et 1 » (`4e_C4.5`) | un vrai numéro est bien plus long, et protégé (chiffré) |
| A3 | La carte de commande cherche ce numéro | fonction TRAITER, « microcontrôleur » (`4e_C4.4`) | la liste est souvent dans un serveur, relié par le réseau |
| A4 | Elle envoie un ordre jusqu'au relais ; la bobine attire la lame | relais électromagnétique : un électroaimant déplace une lame qui ferme un contact ; programme 2024 : fonction du relais (`4e_C4.1`) | l'ordre passe d'abord par un petit transistor ; un seul fil d'ordre est dessiné |
| A5 | L'énergie vient du réseau électrique ; au relais, le passage est coupé ; au contact, l'énergie passe | fonctions ALIMENTER et DISTRIBUER ; dans un circuit ouvert, le courant « ne circule plus du tout » (Éduscol, cycle 2, « Questionner le monde du vivant, de la matière et des objets ») ; « imaginer du courant en amont d'un interrupteur ouvert » est l'idée fausse de la moitié d'élèves de seconde (Missonnier et Closset, 2004) | certaines bornes ont des panneaux solaires ; la carte de commande et le lecteur consomment aussi un peu d'énergie (c'est pour eux qu'elle circule déjà jusqu'à l'alimentation) |
| A6 | Le moteur convertit l'énergie électrique en énergie cinétique | programme 2024 : conversions du moteur électrique, formes d'énergie (`4e_C4.1`, `4e_C4.2`) | une partie devient de la chaleur |
| A7 | Le pignon pousse la crémaillère : le pêne monte | transformation d'une rotation en translation | sens unique dessiné ; un cran, non dessiné, retient le pêne en haut ; sans lui, le ressort le ferait redescendre |
| A8 | L'écran prévient | fonction COMMUNIQUER, « afficheur » (`4e_C4.4`) | — |

**Ce que le film ne dit pas** : que toutes les bornes sont faites ainsi (la page écrit « modèle simplifié ») ; combien de temps cela prend ; ce qui se
passe si le numéro est inconnu ou si le pêne se bloque (questions de `4e_C2.1`).

## Ce qui doit rester vrai dans chaque plan

1. Les causes dans l'ordre : ondes → puce → numéro → recherche → ordre → bobine → lame → contact → énergie → moteur → pêne → vélo libre.
2. Rien n'est vert avant « Trouvé ! » : ni l'anneau du lecteur, ni l'écran.
3. L'information et l'ordre sont bleus, l'énergie est orange — y compris les ondes du lecteur, qui en apportent à la carte.
4. L'ordre contourne l'alimentation et s'arrête à la bobine du relais ; l'énergie passe par la lame et le contact, jamais par la bobine.
5. **Tant que le contact est ouvert, rien n'avance entre l'alimentation et le moteur** : le fil est éclairé, sans perle ni bruit. Au contact, tout part
   ensemble, moteur compris ; quand le pêne est en haut, l'ordre cesse, le contact se rouvre, tout s'arrête.
6. Le câble d'énergie a son fil de retour (noir), jusqu'au moteur.
7. Le pignon tourne dans le sens inverse des aiguilles d'une montre et la crémaillère, à sa droite, monte ; ils avancent ensemble, sans glisser.
8. Le vélo ne bouge que lorsque le pêne est sorti du trou.
9. Du premier mouvement de la lame à la fin de la montée, l'image porte « Au ralenti ».
10. Le bilan (deux lignes de lumière) dessine les chemins, sans rien faire circuler : le contact s'est rouvert, et la ligne d'énergie s'y interrompt.

## La relecture indépendante

| Date | Relecteur | Verdict | Ce qui a changé |
|---|---|---|---|
| 23/12/2026 | un agent qui n'avait pas fait le film | **retour à la réalisation** : une erreur bloquante, quatre défauts majeurs, neuf mineurs | l'énergie n'avance plus dans un circuit ouvert ; « l'ordre d'ouvrir… ferme le relais » devient « l'ordre de libérer… la bobine attire la lame » ; « la carte de commande », pour ne pas la confondre avec la carte de l'élève ; ondes orange ; le fil d'ordre contourne l'alimentation ; antenne en spirale ; rien de vert avant « Trouvé ! » ; fil de retour ; fils d'énergie orange ; sept phrases redites |
| 23/12/2026 | le même, sur la version corrigée | **validé sous réserve** : plus aucune erreur bloquante ni majeure ; cinq remarques mineures | le contact se rouvre quand le pêne est en haut ; « Contact : ça passe » ; l'étiquette dit que 27 s'écrit 00011011 ; la note nomme le fil de retour et le cran |
