# « Le jardin arrose le bon bac » : ce que le film affirme, et ce qui doit rester vrai

Film posé en : 4e_C4.1 (activité 1, consigne « suis l'eau, du réservoir jusqu'aux bacs »).

## Le registre des affirmations

| Ce que dit la voix, ou l'image | Ce qui l'établit | Ce qui est simplifié |
|---|---|---|
| Trois bacs, une seule pompe, une électrovanne par bac | la situation de la page (« une électrovanne, un robinet électrique, par bac ») | les trois électrovannes sont groupées sur un tableau, comme sur une nourrice d'arrosage ; le boîtier est grossi |
| Un capteur par bac ; A 58 %, B 54 %, C 31 % | légende de la page (« un par bac ») ; les valeurs sont inventées, du même ordre que celles de la table de la page (38 % : arrosage) | un seul capteur par bac, une seule mesure |
| La carte envoie les mesures par Wi-Fi, et les compare au seuil 40 % | le seuil et la règle « plus petit que 40 » sont ceux de la page (`38 < seuil 40`) | la tablette et le réseau ne sont pas montrés ; l'heure est absente |
| Carte → petit signal → bobine du relais → lame → contact | même relais que `films/jardin/` et `relais-anime` | un transistor commande la bobine ; le module porte quatre relais, deux seulement travaillent |
| L'électrovanne s'ouvre : la bobine soulève le noyau et son clapet ; elle se referme : le ressort les repousse | électrovanne directe, normalement fermée : ressort de rappel, noyau d'acier attiré quand la bobine reçoit du courant ; l'eau arrive au-dessus du clapet, elle aide à le tenir fermé | dessinée coupée en deux, au ralenti ; pas de membrane |
| La pompe pousse l'eau ; un seul chemin est ouvert | l'eau ne passe pas une électrovanne fermée ; les trois branches partent du même tuyau | les tuyaux sont vides au départ (premier arrosage) ; l'air qu'ils contenaient n'est pas montré |
| Assez humide : la pompe s'arrête, l'électrovanne se referme | la mesure est repassée au-dessus du seuil ; l'ordre « pompe, puis vanne » évite de pousser l'eau contre une vanne fermée | l'arrêt à 55 %, nettement au-dessus de 40 %, est un écart voulu : sinon, l'arrosage s'arrêterait et repartirait sans cesse (la note le dit) ; temps très raccourci |
| Les plants de C s'affaissent, puis se redressent | une plante qui manque d'eau perd sa tenue ; elle la retrouve quand elle boit, mais une feuille jaunie ne reverdit pas : les feuilles restent presque vertes | quelques heures passent en deux secondes |
| Le courant part par le fil orange, revient par le fil noir, et il en revient autant | même intensité dans toute la boucle : autant de perles à l'aller qu'au retour, à la même vitesse | celles du retour sont plus petites et plus pâles, pour distinguer les deux sens |
| Aucune prise de courant : le soleil charge la batterie, qui fait tout marcher | chaîne de la page : panneau → régulateur → batterie, puis relais et carte | en plein soleil, une part de l'énergie peut aller droit du régulateur aux relais ; l'alimentation de la carte est directe |

## Ce qui doit rester vrai dans chaque plan

1. Au repos, les trois clapets sont en bas (ressort). Celui de C ne monte que si sa bobine reçoit du courant ; ceux de A et de B ne bougent jamais.
2. À l'ouverture : l'électrovanne d'abord, la pompe ensuite. À l'arrêt : la pompe d'abord, l'électrovanne ensuite.
3. Contact ouvert : le fil est terne, aucune perle orange. Au contact, tout part ensemble, et revient par le fil noir (perles plus petites et plus pâles, mais aussi nombreuses).
4. L'ordre cyan s'arrête à la bobine du relais ; l'énergie orange passe par la lame, jamais par cette bobine. Une perle suit toujours un fil ou une lame de métal qu'on voit : jamais de vide, sauf le contact, une fois fermé.
5. L'eau n'est jamais orange, l'énergie jamais bleue. Les bulles n'avancent que dans le chemin de C ; devant A et devant B, l'eau est là, immobile ; après leurs clapets, le tuyau est vide.
6. À l'image de la question (`fin` : 0,2 s avant la phrase 5) : pompe à l'arrêt, tuyaux vides, C ouverte, A et B fermées.
7. Le niveau du réservoir reste sous le tuyau d'arrivée et sous les rampes : pompe arrêtée, rien ne coule tout seul. Il baisse très peu.
8. La carte est alimentée par la batterie dès qu'on ouvre le boîtier, pas seulement à la fin.
9. Aucun des mots que l'activité 1 demande n'est écrit : ni les verbes des blocs, ni les formes d'énergie, ni le « pont ».

## La relecture indépendante

| Date | Relecteur | Verdict | Ce qui a changé |
|---|---|---|---|
| 24/12/2026 | un agent qui n'avait pas fait le film | validé sous réserve : deux défauts majeurs, trois mineurs | des perles traversaient du vide dans le relais : deux lames de laiton relient la borne au pivot, et le plot à la borne du bas (et un fil, le connecteur à la bobine) ; l'ouverture de l'électrovanne n'était posée que 0,6 s : elle l'est 1,2 s ; perles de la pompe dans le boîtier, carte alimentée dès l'ouverture du boîtier ; feuilles qui s'affaissent sans jaunir ; note réécrite |
| 24/12/2026 | la session qui a commandé le film | un trajet de caméra illisible, vers 36 s | coupe nette entre deux images ; même remède aux deux autres trajets flous partout (relais → électrovanne, 20 s ; pompe → électrovanne, 34 s) |
