# Complément Scratch · 4e C2.1 Hangzhou et renvoi palier 1 station

Base vérifiée au main a570c80ea290ffcd0aff58ad583e1492b573bb43 (#1888). Les fichiers HTML Hangzhou et station page 1 ont le même hash Git que la base initiale de l’audit 27cf7a4 : f3a19e7a… et c693554b… .

## Hangzhou 4e C2.1 — une reprise, pas un duplicata de Pékin
[Activité 3 : écrire l’algorithme du parcours](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/4e/4e_C2.1/sequence_4e_C2_hangzhou_borne.html#rp-act3)

Le corrigé de la séquence exige deux tests, une reprise et une fin d’échec : ouverture en moins de 5 s ; sinon recommencer jusqu'à la troisième tentative, puis proposer un autre vélo et signaler l’ancrage au service technique. C’est différent de Pékin (ordre préalable à l’encaissement, pas de boucle).

Nouveau projet élève Scratch initial avec deux défauts volontaires : le seuil inclusif à 5 s, et la fin d’échec manquante après la troisième tentative. La boucle est déjà bornée afin de ne pas créer de boucle indéfinie. L’élève corrige le seuil et la branche finale, observe la reprise puis rejoue les jeux d’essais.
- Trois curseurs représentent les trois durées simulées de 0 à 10 s. Une durée de 5 s est un cas limite, pas une réussite ; les durées sont des données d’entrée, aucun chronométrage réel.
- Trace des commandes, durées et décisions ; compteur de tentatives, résultat, signalement et costume d’ancrage schématique.
- Les quatre séries 4/7/9, 5/4/9, 5/5/4, 5/5/5 s montrent les quatre issues possibles : réussites aux tentatives 1, 2, 3 ou échec annoncé. La série 6/7/8 s met aussi à jour le défaut de sortie de l’état initial.
- Pas de programme matériel, paiement réel, réseau, preuve mécanique, ni compétence C9 évaluée ; le projet est une passerelle pour éprouver l’algorigramme C2.1.

Deux fichiers .sb3, élève et corrigé, avec 5 SVG originaux intégrés dans chaque archive (39 blocs et 44 blocs respectivement). Aucun actif externe ou son.
**2 672 cas exécutés par vrai scratch-vm 5.0.300 et 18 634 assertions réussies** : 11³ combinaisons par version, plus cinq essais ciblés par version. Vérification du compteur, de l’ouverture, du résultat, du signalement, des traces, des costumes et de la conservation des curseurs. Les états du starter sont ceux des deux défauts choisis, le corrigé réussit les cas exacts du cours. Aucun moteur de rendu Scratch Desktop ici : sorties SVG exportées et inspectées en Inkscape, aperçu hangzhou_apercu.jpg, pas de capture de l'éditeur ni test tactile.

Payload indépendent **hangzhou_payload/changes.json** : un HTML + deux SB3 + README crédits, volet facultatif de 12–15 minutes, deux indices progressifs, correction distincte. Le bloc est ajouté après dépôt d'algorigramme avant la vérification, sans altérer aucun script, fieldset ou identifiant antérieur ; insertion inversible exactement.

## Station 3e C9.2 — page 1
[Page besoin et algorithme](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_1_besoin-et-algorithme.html#mini-labo-algorigramme)

Le mini-labo du palier 1 est conservé. Un seul lien de renvoi après la séance pointe vers l'atelier Scratch palier 2 de la page station_2_programmer.html#scratch-station-palier2. L'ancre existe dans le payload précédent ; intégrer le renvoi **seulement avec** le payload palier 2. Aucun nouveau SB3 ni copie d'activité. Fichiers et films Vittascience restent intacts. Payload **station_p1_renvoi_payload/changes.json** : un HTML seulement.

## Hall, confort, jardin — décision conservée
5e C7.1 (indicateur d'occupation), 3e C7.1 (confort et seuil) et 4e C9.1 (jardin, hystérésis) fournissent déjà un éditeur Python, un banc exécutant le programme ou une simulation et des tests contextualisés. Aucun gain non redondant justifié pour un atelier Scratch supplémentaire obligatoire. Utiliser Scratch comme remédiation ciblée pour un élève bloqué sur if/else ou sur la logique conditionnelle, puis revenir à l'outil prévu. Les preuves de compétence et de performances restent dans le vrai parcours.

Aucun push ni fusion effectués. Après ce complément, total 3 ateliers, 6 fichiers .sb3, 209 blocs structurés et 30 actifs SVG, 3 594 cas Scratch VM et 23 164 assertions. Le nombre de séquences distinctes est 3 ; pages scindées et renvoi station ne sont pas un quatrième atelier.
