# 5e_C1.2 — « Xiamen : quel frein pour les vélos du collège ? »

**Lot complet** — séquence + QCM 30 questions + 2 synthèses + fiche + matrice + 2 jeux de données +
2 corrigés graphiques CC0 + suite de 50 tests (et un banc de 33 pour l'ouverture repliée). Auteur :
**Fable**, 9 août 2026. **Refonte (v2)** : l'état antérieur est archivé. **v2.1 (24/10/2026)** : une
séance 4 d'exercices.

➡️ **[Ouvrir la séquence](sequence_5e_C1.2_sainte_luce_freinage.html)** ·
[Le QCM](qcm_5e_C1.2_freinage.html) ·
[Synthèse élève](Synthèses/synthese_eleve_5e_C1.2_sainte_luce.html) ·
[Synthèse professeur](Synthèses/synthese_professeur_5e_C1.2_sainte_luce.html) ·
[Fiche pédagogique](fiche_pedagogique_5e_C1.2.md)

## Ce que le lot enseigne

Un collège fictif de Xiamen doit équiper quinze vélos de prêt (cas initial de Sainte-Luce transposé à conditions d’essai identiques). Trois systèmes de freinage — patins,
disque, tambour — remplissent la **même fonction**. Il y a une descente, il pleut souvent, et la mer
est à quelques centaines de mètres.

| Séance | Titre | Durée |
|---|---|---|
| 1 | **Une fonction, trois principes** — avec un vélo dans les mains | 40 min |
| 2 | **Comparer avec des chiffres** — six critères, et ce qu'ils ne disent pas | 40 min + 10 min d’échauffement |
| 3 | **Choisir pour Xiamen** — un principe, deux chiffres, une perte assumée | 40 min |
| 4 | **Conseiller** — le vélo-cargo de Léa : deux principes dans un diagramme FAST (exercice de l'atelier FAST 5e), puis la grande descente, chargée, à conseiller avec des chiffres ; Bonus, bilan et QCM | 15 + 25 + 10 min |

185 min annoncés pour 220 disponibles (4 séances de 55 min), billet d'entrée et bilan compris
(5 + 40 · 50 · 40 · 15 + 25 + 10). La séance 4, faite d'exercices, a été ajoutée le 24/10/2026 à la
demande du professeur ; la clôture y est passée.

**Le piège qui porte tout le lot** : le frein à patins gagne sur **trois critères sur six** — masse,
entretien, réparabilité — et c'est pourtant le mauvais choix ici. Compter les colonnes gagnées revient à
décider en silence que la masse pèse autant que la distance d'arrêt sous la pluie, dans une
descente, au bord de la mer. **Comparer n'est pas compter.**

## 🔧 Une manipulation obligatoire

Première du dépôt à ne pas être un bonus (règle n°58). Un vélo, cinq minutes, aucun achat. Trois
versions — réel, photos, sans matériel — mènent à la même production et sont validées par le **même**
vérificateur.

L'élève voit que la surface qui frotte, sur un frein à patins, est **la roue elle-même** — celle qui
roule dans les flaques. Il en déduit seul la faiblesse sous la pluie **avant** d'ouvrir le tableau.

## 🎥 Les trois freins en 3D, même sans Internet

Depuis le 28/11/2026, l'activité 1 montre la même roue avec ses trois freins, en **films courts** (4,5 s, muets) : la roue
entière, et le frein de près en coupe. L'élève choisit le frein et lance le film ; il s'arrête sur l'image complète, qui
porte ses numéros. Ce sont des **modèles simplifiés** (Blender, par script : `_generation/films_trois_freins/`), placés
après les trois vidéos d'Alain Le Berre : ils servent quand YouTube ne s'ouvre pas. Banc : `tests_trois_freins_3d.py`.

## Deux routes vers le code 5e_C1.2

Le lot **[Chengdu](../5e_C1.1/)** couvre aussi ce code par son activité 1. Les deux coexistent et ne
font pas la même chose :

| | Ce qu'on y compare | L'objet |
|---|---|---|
| **Chengdu** | trois principes **de mesure** des poussières, dans une séquence de six codes sur le parcours d'une donnée | rien à toucher |
| **Xiamen (cas initial Sainte-Luce)** | trois principes **mécaniques**, avec un jeu de mesures à exploiter, en contexte martiniquais | **un vélo** |

Si vous ne faites qu'une seule des deux, **la séquence de freinage est la plus complète sur ce code**. Chengdu
vaut pour la cohérence d'ensemble du C1.

## Données

Deux fichiers, **simulés** et **déterministes** (règle n°48) : la fiche des trois solutions sur six
critères, et les **quinze relevés d'essai, dont les douze faits sur le plat redonnent la fiche en moyenne**. L'élève peut donc
retrouver la fiche à partir des mesures brutes — et découvrir qu'une fiche technique n'est rien
d'autre qu'un résumé de mesures. Voir [`SOURCES_MEDIAS.md`](SOURCES_MEDIAS.md).

## Ce que ce lot ne fait pas (règle n°47)

- **Les mesures sont fournies**, pas relevées par les élèves. Prolongement identifié : refaire deux
  ou trois freinages dans la cour, au décamètre.
- **Le prix d'achat n'apparaît pas**, seulement le coût d'entretien — volontairement : il aurait
  écrasé la discussion.

## L'état antérieur

Douze fichiers occupaient ce dossier. Ils sont archivés — **pas supprimés** — dans
[`_archive-anciennes-versions/C1_C3_Les-objets-et-les-systèmes-techniques/5e_C1.2_avant-Sainte-Luce-2026-08/`](../../../../_archive-anciennes-versions/C1_C3_Les-objets-et-les-systèmes-techniques/5e_C1.2_avant-Sainte-Luce-2026-08/),
avec un README qui dit ce qui en a été repris — la situation de Sainte-Luce, le cas du freinage, le
jeu de données, l'exemple de l'éclairage — et ce qui ne pouvait pas l'être : une page **sans aucun
champ de saisie** qui annonçait trois fois une « production attendue », et une définition de la
fonction technique qui était celle de la fonction d'usage.
