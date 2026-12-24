# Ce que la recherche dit du signalement visuel — et ce que le skill en tire

Vérifié le 23/12/2026. Lu : les résumés et notices des études citées ; l'article de Désiron et coll. (2026) presque
en entier. Les tailles d'effet sont celles des résumés. Deux sources ne sont pas relues ce jour-là et sont marquées
« non relu ».

Niveau de preuve : **A** plusieurs méta-analyses · **B** quelques études expérimentales · **C** recommandation de
praticiens, ou extrapolation.

## Sommaire

1. Signaler aide, modérément
2. Le relief posé par l'enseignant aide ; le surlignage par l'élève, non
3. Peu de relief, sinon aucun effet
4. Un relief déplace l'attention : il se choisit depuis l'objectif
5. Novices et experts : résultat discuté
6. La forme d'abord, la couleur en appui
7. Les quatre fonctions, une à une
8. Lisibilité pour les élèves qui lisent mal
9. La définition près du mot, et les mots cachés
10. Ce qui n'est pas prouvé
11. Sources

## 1. Signaler aide, modérément — A

- Schneider et coll. (2018), 103 études, 12 201 participants : mettre en évidence l'essentiel améliore la
  rétention (g+ = 0,53) et, moins, le transfert (g+ = 0,33).
- Alpizar et coll. (2020), 29 études : d = 0,38. Xie et coll. (2017) : charge cognitive un peu réduite
  (d = −0,11), rétention 0,27, transfert 0,34.
- Noetel et coll. (2022), méta-méta-analyse : effet groupé plus petit (g < 0,2, tel que le rapportent Désiron et
  coll. 2026).

**Ce que le skill en tire.** Le relief vaut la peine, sans miracle : effet petit à moyen. Il ne remplace ni un
texte court (`densite-lecture`), ni un visuel (`un-visuel-par-ecran`), ni la voix (`voix-consignes`).

## 2. Le relief posé par l'enseignant aide ; le surlignage par l'élève, non — A

- Ponce, Mayer et Méndez (2022), 36 articles, 85 tailles d'effet. Texte **déjà surligné par l'enseignant** :
  mémoire et compréhension progressent (0,44 chacune), y compris chez les élèves d'âge scolaire (0,48).
  **Surlignage par l'élève** : la mémoire progresse (0,36), pas la compréhension (0,20) ; et pas d'effet chez
  les élèves d'âge scolaire (0,24).
- Dunlosky et coll. (2013, non relu) : surligner soi-même est classé « faible utilité » ; s'entraîner à
  retrouver l'information de mémoire, « haute utilité ».

**Ce que le skill en tire.** C'est la page qui choisit les mots, pas l'élève. Et le relief seul ne fait pas
apprendre : les **mots cachés** (`data-relief-cache`) changent un mot marqué en mot à retrouver.

## 3. Peu de relief, sinon aucun effet — B

- Lorch, Lorch et Klusewitz (1995) : phrases cibles soulignées → meilleur rappel ; cibles **et la moitié du
  reste** soulignées → pas mieux qu'un texte sans rien.
- Dyson et Gregory (2002), lecture à l'écran : marquer le groupe de mots précis aide ; marquer la phrase
  entière peut gêner le rappel.
- Lehmann et Seufert (2020, communication de congrès, rapportée par Désiron et coll. 2026 avec une réserve de
  méthode) : un signalement faible à moyen fait mieux qu'aucun, et mieux qu'un signalement fort.
- Limite : Désiron, Endres et Schneider (2026), tutoriel vidéo d'un logiciel : plus de signaux, meilleurs
  résultats — quand chaque signal désigne un élément utile de l'écran, au moment où la voix en parle.

**Ce que le skill en tire.** Un relief tient en quatre mots au plus, jamais une phrase ; plafonds par ligne, par
écran, par séance. **Les nombres (4 mots, 3 par ligne, 10 % d'un écran, 7 notions par séance) sont des repères de
travail** : la recherche donne le sens (rare), pas la valeur. Ils se règlent dans `controle_relief.py`.

## 4. Un relief déplace l'attention : il se choisit depuis l'objectif — B

- Lorch et coll. (1995), expérience 2 : les phrases marquées sont lues plus lentement et mieux retenues. L'effet
  passe par l'attention. Déduction, non mesurée dans cette étude : le temps passé sur un mot marqué n'est pas
  passé sur le reste.
- Désiron et Schneider (2024, cité par Désiron et coll. 2026) : l'effet d'une mise en couleur dépend de la
  pertinence de ce qu'elle désigne.

**Ce que le skill en tire.** Un relief sur un mot secondaire coûte deux fois : il attire, et il détourne. D'où
la règle de choix : indispensable à l'objectif, et nouveau ou réutilisé ensuite.

## 5. Novices et experts : résultat discuté

- Richter, Scheiter et Eitel (2016), 27 études, 2 464 participants : effet r = 0,17, plus net chez les élèves
  qui en savent peu ; question reprise par Richter et coll. (2018).
- Schneider et coll. (2018) concluent plutôt l'inverse sur ce modérateur (rapporté par Beege et coll. 2020).

**Ce que le skill en tire.** Pas de règle automatique d'estompage par niveau. Le relief s'allège ou s'éteint
par zone (`data-relief-zone="allege"`, `"aucun"`) : en évaluation, dans un sujet blanc, sur décision de Pascal.

## 6. La forme d'abord, la couleur en appui — A pour la norme, B pour le reste

- WCAG 2.2, critère 1.4.1 : une information ne passe jamais par la couleur seule (norme, pas une étude).
  Les pages s'impriment aussi en noir et blanc.
- Ozcelik et coll. (2009), suivi du regard : une même couleur sur un mot et sur la partie du schéma qu'il nomme
  aide à faire le lien.

**Ce que le skill en tire.** Quatre formes distinctes (trait plein, pointillé, encadré, étiquette pleine). La
couleur du relief vient de la palette gelée, dans son rôle (`--hl` mise en avant, `--warn` attention). La
couleur d'une **notion** reste libre de reprendre celle de son schéma (`synthese-vulgarisee`, « un code couleur
par notion ») : la forme dit la fonction, la couleur dit de quoi on parle.

## 7. Les quatre fonctions, une à une

| Code | Appui | Niveau |
|---|---|---|
| **n** notion | Sections 1 à 4 : c'est le cas étudié par les méta-analyses (un mot ou un groupe de mots essentiel, marqué par l'enseignant). | A |
| **l** lien logique | Degand et Sanders (2002), en néerlandais et en français : un texte qui **écrit** ses marqueurs de cause est mieux compris. L'étude porte sur la présence du connecteur, pas sur son soulignement : le pointillé est une extrapolation. Écrire le connecteur d'abord ; le marquer seulement là où le raisonnement est l'objectif. | B pour le mot, C pour la marque |
| **v** vigilance | Haladyna, Downing et Rodriguez (2002), revue de recommandations sur les QCM : éviter les négations ; s'il en faut une, la faire ressortir (capitales et gras). Ici par un encadré plutôt que par des capitales (section 8). | C |
| **c** consigne | Aucune étude trouvée sur le marquage du verbe d'une consigne. Appui : le principe général (désigner ce qui est essentiel à la tâche) et l'usage professionnel. À éprouver en classe. | C |

## 8. Lisibilité pour les élèves qui lisent mal — C

Guide de style « dyslexia friendly » (copie diffusée par le conseil de Wigan, qui renvoie à la British Dyslexia
Association) : éviter le soulignement et l'italique, qui font « se coller » le texte ; préférer le gras ; utiliser
encadrés et bordures pour mettre en valeur ; pas de texte tout en capitales ; éviter le vert et le rouge ou rose.

**Ce que le skill en tire.**
- L'encadré de la vigilance suit le guide. Aucun relief en italique ni en capitales ; le contrôle compte les
  italiques (J4).
- **Tension assumée** : la notion et le lien logique sont soulignés (demande de Pascal, et un mot qui se touche
  doit se voir). Atténuations : trait décalé sous la ligne (`text-underline-offset`), qui saute les jambages ;
  jamais plus de quatre mots ; jamais une ligne entière. Le guide est une recommandation, pas une mesure : à
  vérifier en classe. La feuille est une source unique : si le trait gêne, une seule règle à changer.

## 9. La définition près du mot, et les mots cachés

- Contiguïté spatiale (Mayer, non relu ; déjà retenue par `densite-lecture`) : une explication posée près de ce
  qu'elle explique vaut mieux qu'un renvoi. La définition s'ouvre à côté du mot, sans quitter l'écran ; elle
  vient du vocabulaire du lot, mot pour mot (une seule vérité par mot, comme l'exige `generer_lexique.py`).
- Mots cachés : section 2. Sept mots au plus par zone (repère de travail, celui des révisions de Pascal).

## 10. Ce qui n'est pas prouvé

- La plupart des études portent sur des étudiants, des textes courts, un test immédiat. Peu portent sur des
  élèves de 11 à 14 ans qui lisent sur un téléphone.
- Le code à quatre formes n'a jamais été testé comme un tout : c'est une construction à partir de principes.
- Désiron et coll. (2026) : les élèves ne perçoivent pas eux-mêmes le bénéfice d'un signalement. Leur avis ne
  suffit donc pas pour juger ; il faut une mesure.
- Aucun banc d'essai des sites de référence n'a été fait pour ce skill.

**Essai en classe proposé** (même esprit que l'essai de la police Luciole) : un même écran en deux versions,
avec et sans relief, deux moitiés de classe ; mesurer le nombre de « je n'ai pas compris la consigne » et le
résultat à trois questions du QCM, sur feuille de brouillon.

## 11. Sources

- Schneider, S., Beege, M., Nebel, S., Rey, G. D. (2018). A meta-analysis of how signaling affects learning with
  media. *Educational Research Review*, 23, 1–24. https://doi.org/10.1016/j.edurev.2017.11.001 — résumé :
  https://inspire.acu.edu.au/articles/signalling
- Alpizar, D., Adesope, O. O., Wong, R. M. (2020). A meta-analysis of signaling principle in multimedia learning
  environments. *Educational Technology Research and Development*, 68, 2095–2119.
  https://doi.org/10.1007/s11423-020-09748-7
- Xie, H. et coll. (2017). The more total cognitive load is reduced by cues, the better retention and transfer
  of multimedia learning. Cité d'après https://inspire.acu.edu.au/articles/signalling
- Noetel, M. et coll. (2022). Multimedia design for learning: an overview of reviews with meta-meta-analysis.
  *Review of Educational Research*, 92, 413–454. https://doi.org/10.3102/00346543211052329
- Ponce, H. R., Mayer, R. E., Méndez, E. E. (2022). Effects of learner-generated highlighting and
  instructor-provided highlighting on learning from text: a meta-analysis. *Educational Psychology Review*, 34,
  989–1024. https://doi.org/10.1007/s10648-021-09654-1
- Dunlosky, J. et coll. (2013). Improving students' learning with effective learning techniques. *Psychological
  Science in the Public Interest*, 14(1), 4–58.
  https://www.psychologicalscience.org/news/releases/which-study-strategies-make-the-grade.html
- Lorch, R. F., Lorch, E. P., Klusewitz, M. A. (1995). Effects of typographical cues on reading and recall of
  text. https://scholars.uky.edu/en/publications/effects-of-typographical-cues-on-reading-and-recall-of-text/
- Dyson, M. C., Gregory, J. (2002). Typographic cueing on screen. *Visible Language*.
  https://journals.uc.edu/index.php/vl/article/view/5733
- Lehmann, J. A. M., Seufert, T. (2020). The impact of different levels of signaling on learning outcomes and
  cognitive load. EARLI SIG2, Prague, p. 103–107. Cité d'après Désiron et coll. (2026).
- Désiron, J. C., Endres, T., Schneider, S. (2026). Is it not too redundant? When signaling overlap reduces
  extraneous load and enhances retention in a software video tutorial. *Frontiers in Psychology*, 17, 1795142.
  https://doi.org/10.3389/fpsyg.2026.1795142
- Richter, J., Scheiter, K., Eitel, A. (2016). Signaling text-picture relations in multimedia learning: a
  comprehensive meta-analysis. *Educational Research Review*, 17, 19–36.
  https://doi.org/10.1016/j.edurev.2015.12.003 — données : https://psycharchives.org/handle/20.500.12034/2019
- Richter, J., Scheiter, K., Eitel, A. (2018). *Journal of Educational Psychology*, 110(4), 544–560.
  https://doi.org/10.1037/edu0000220
- Beege, M., Nebel, S., Schneider, S., Rey, G. D. (2020). The effect of signaling in dependence on the
  extraneous cognitive load in learning environments. *Cognitive Processing*, 22, 209–225.
  https://doi.org/10.1007/s10339-020-01002-5
- Ozcelik, E. et coll. (2009). An eye-tracking study of how color coding affects multimedia learning. *Computers
  & Education*, 53, 445–453. https://doi.org/10.1016/j.compedu.2009.03.002
- Degand, L., Sanders, T. (2002). The impact of relational markers on expository text comprehension in L1 and
  L2. *Reading and Writing*, 15(7-8), 739–757.
  https://research-portal.uu.nl/en/publications/the-impact-of-relational-markers-on-expository-text-comprehension/
- Haladyna, T. M., Downing, S. M., Rodriguez, M. C. (2002). A review of multiple-choice item-writing guidelines
  for classroom assessment. *Applied Measurement in Education*, 15(3), 309–333.
  https://bookdown.org/stefanmosjos/manualesitems/_book/haladyna-2002.html
- Dyslexia style guide (copie du conseil de Wigan).
  https://www.wigan.gov.uk/Docs/PDF/Business/Professionals/SEN/HEFA/Dyslexia-Style-Guide.pdf
