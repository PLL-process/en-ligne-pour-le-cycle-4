# Audit Scratch 3 — thèmes 1 (Chine) et 3 (New York)

Base GitHub vérifiée : main 27cf7a49975881eab2cc6e92dfb31b648f58749f (#1886 inclus). **109 fichiers HTML** consultés et contrôlés à leur hash Git : 55 T1, 54 T3 (séquences, TP, ateliers/alias et activités complémentaires). Toutes les 109 ressources sont listées dans inventaire.csv (URL, indices de texte visibles, routage motivé). Recherche sur arbre complet : aucun fichier .sb3/.sb2 et aucun lien Scratch dans les 109 pages. Ne pas confondre le JavaScript des simulations avec un programme d’élève. Les QCM, synthèses et lexiques restent hors périmètre.

## Décisions exhaustives (109 entrées)
- 101 non adaptées au développement Scratch, parce que les objectifs sont analyse technique/fonctionnelle, énergie, matériaux, mesures, protocole, CAO, vie privée, données, réseau authentique, robot ou langage Python déjà travaillé. Un programme machine ne remplace ni protocole scientifique ni commande réelle. Les diagrammes FAST, pieuvre, besoin, SysML, planification, croquis et cahiers sont à conserver.
- 3 pages prioritaires P1 représentant **2 ateliers** : Pékin C2.1, et la station C9.2 dans deux présentations (page scindée et page complète, mêmes projets SB3).
- 5 passerelles P2 : Hangzhou C2.1 algorithme de déverrouillage, 5e C7.1 indicateur de hall, 3e C7.1 capteur de confort, 4e C9.1 jardin, 3e C9.2 page besoin et algorigramme (renvoi au même palier 2). Réserve : pour hall/confort/jardin, le Python intégré ou Vittascience et leurs bancs qui exécutent vraiment le programme de l'élève présentent déjà un gain substantiel. Scratch seulement en remédiation ciblée : ne pas doubler une activité obligatoire. Pour les variables/types Python, les conversions implicites de Scratch modifieraient la notion évaluée, donc aucun atelier de remplacement.

## P1 · Deux véritables projets à modifier

**3e C2.1 Pékin** — [activité 3, incident du paiement](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/3e/3e_C2.1/sequence_3e_C2_pekin_borne.html#act3).
Le mini-banc HTML actuel illustre la solution, mais ne lit pas le dessin de l'élève. Le fichier Scratch initial reproduit le bug ordre : encaissement avant le test du papier. L'élève réorganise le vrai programme en blocs, rejoue les six cas 7/8/9 % × paiement 0/1 et compare les traces à son algorigramme. Ce n'est pas une nouvelle compétence C9 évaluée ; le résultat reste au service de la représentation C2.1.
Deux projets : pekin_a_corriger.sb3 et pekin_corrige.sb3. Interface originale, 2 curseurs, 3 indicateurs, liste Trace, 4 costumes de borne. Aucun paiement réel.

**3e C9.2 station** — [palier 2, séance 3](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_2_programmer.html#rp-act3) ; [version complète](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2/sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html#rp-act3).
Le programme initial reproduit l'erreur également explicitée au palier 2 (seuil inférieur testé en premier). L'élève réordonne les tests inclusifs aux seuils 63, 118, 178 ; essaie les six frontières + 200, justifie sa trace. Prototype logiciel à Brooklyn, station destinée à la Martinique, pas une station opérationnelle, pas un bulletin de vigilance réel. Projet corrigé séparé, seuils et messages conformes au code actuel. La conversion analogique, les capteurs, le programme matériel en blocs Vittascience, la boucle, les actionneurs, l'acquittement et la recette restent ceux du TP. Scratch ne les remplace pas et n'atteste aucune mesure réelle.

## Preuves techniques
- 4 fichiers .sb3 normaux, non simulacres, ZIP valides (126 blocs, 20 actifs SVG ; aucun son ni extension ; tous les actifs sont inclus). MD5 des actifs, XML des SVG, parents/enfants/next des blocs, références variables et listes, moniteurs vérifiés. 5 SVG originaux par projet ; même famille d'actifs dans version élève/corrigé.
- Exécution par **Scratch VM 5.0.300 réellement installé et utilisé**, moteur Scratch en Node, stockage local ZIP : **922 cas et 4 530 assertions réussis**. 404 cas Pékin (0 à 100 % × 0/1 × 2 versions), plus reproductions ciblées ; 502 cas station (0 à 250 km/h × 2 versions), plus tests des limites ciblés. Vérification des états numériques, trace, costume, conservation des curseurs ; preuve que les projets élèves sont volontairement erronés et que les corrigés répondent aux scénarios. Le moteur graphique Scratch n'est pas présent ; aucune validation de l'interface visuelle Scratch Desktop ou tactile revendiquée.
- SVG exportés via Inkscape et examinés ; aperçu_actifs_scratch.jpg = composition des actifs graphiques, **pas capture de l'éditeur**. Les moniteurs Scratch (curseurs, variables, liste) ne sont pas représentés dans cet aperçu.
- Téléchargement officiel Scratch Desktop : https://scratch.mit.edu/download , HTTP 200 vérifié. Au quotidien : aucun compte ni réseau requis pour ouvrir les .sb3 avec Scratch Desktop déjà installé ; pas d'installation sur le PC de Pascal durant cet audit.
- Les deux versions peuvent être exploitées en autonomie. Le corrigé reste dans un fichier distinct et dans un volet facultatif de retour, jamais intégré dans le .sb3 élève.

## Intégration préparée, non publiée
Deux lots indépendants :
- pekin_payload/changes.json (HTML Pékin déjà à la base #1886 + 2 SB3 + README crédits).
- station_payload/changes.json (HTML station 2 + HTML complet + mêmes 2 SB3 + README crédits).
Insertion d'un volet facultatif, deux indices progressifs et correction séparée après les activités existantes, instructions pour ouvrir fichier dans Scratch et URL officielle. Inversion exacte des ajouts vers base, scripts, questions et identifiants anciens inchangés. Aucun score automatisé nouveau, aucune voix/film/exercice/TP supprimé ou remplacé.
Les ZIP et scripts de test peuvent être remis séparément au professeur. Avant fusion, contrôle d'import et d'affichage dans Scratch Desktop réel sur PC et lien Pages conseillé. Aucun push ni fusion depuis cette intervention.

## Complément adopté après le premier audit

Voir rapport_complement_hangzhou.md : Hangzhou 4e C2.1 devient le troisième atelier P1 (reprise bornée, seuil strict et sortie d'échec), plus un renvoi unique vers le même atelier station palier 2 depuis la page besoin/algorithme. L'inventaire CSV a été actualisé : 101 non, 4 P2, 4 pages P1 (3 ateliers). Au total : six projets .sb3, 3 594 cas Scratch VM, 23 164 assertions. Les autres remédiations Scratch ne sont pas prioritaires, car les bancs Python/Vittascience sont déjà authentiques.
