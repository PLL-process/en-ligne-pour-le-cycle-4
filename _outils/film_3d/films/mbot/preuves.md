# « Le robot voit la boîte » : ce que le film affirme, et ce qui doit rester vrai

Film posé en : 3e_C9.1, TP mBot2.

## Le registre des affirmations

| Ce que dit la voix, ou l'image | Ce qui l'établit | Ce qui est simplifié |
|---|---|---|
| Un son trop aigu pour nos oreilles | ultrasons, au-dessus de 20 000 vibrations par seconde | les anneaux partent du milieu ; en vrai, un œil émet, l'autre reçoit |
| L'écho revient au capteur | réflexion sur la boîte | la mesure du temps n'est pas dite |
| Le programme lit et compare | 15 < 15 faux, 14 < 15 vrai | — |
| La carte mBot2 transmet l'ordre | légende de la page : « interface avec les moteurs » | — |
| Les moteurs changent de sens | sens des roues vérifié ; virage de 135° comme dans le programme | le virage n'est pas dit |

## Ce qui doit rester vrai dans chaque plan

1. Son, puis écho, puis distance, puis comparaison, puis ordre, puis mouvement.
2. À 15 cm : « non » ; à 14 cm : « oui ».
3. Bleu de CyberPi aux moteurs, orange de la batterie aux moteurs.

## La relecture indépendante

| Date | Relecteur | Verdict | Ce qui a changé |
|---|---|---|---|
| 23/12/2026 | un agent qui n'avait pas fait le film | validé (déjà en ligne) | rien d'obligatoire ; pour un prochain calcul : « d = 27 cm » s'affiche un peu avant le retour de l'écho |
