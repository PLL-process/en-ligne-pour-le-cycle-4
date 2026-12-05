# Pour une session Claude qui travaille dans ce dépôt

Ce fichier est lu par chaque session Claude qui ouvre le dépôt. Il ne remplace rien : **le journal fait foi**
(`JOURNAL_DES_DECISIONS.md`, règle d'or n°10), la méthode est dans `_outils/METHODE.md`, les gestes dans
`.claude/skills/`. Réponses à Pascal : en français.

**Mandat permanent de Pascal (05/12/2026) — skill `session-autonome`** : lire `CHANTIERS_EN_COURS.md` (branche `relais`)
avant de commencer, et réserver ; carte blanche pour les décisions (écrites au journal) et pour les fusions ; terminer
tout ce qui a été décidé ; ne toucher un fichier réservé qu'après la fin de la session qui le tient. Il n'a pas à le
redire.

## Plusieurs sessions travaillent en même temps (règle d'or n°383, clé de voûte de la fabrique)

Pascal, le 05/12/2026 : « Il y a d'autres sessions actives en parallèle. Attention aux conflits. Ce serait bien si
chacune sache ce qui se passe afin d'être efficace. » Les sessions ne se voient pas entre elles : ce que fait une autre
session n'est visible que sur GitHub, par ses **PR ouvertes** et ses **branches poussées**.

0. **À l'ouverture — automatique** (crochet `SessionStart` de `.claude/settings.json`) : `python3 _outils/chantiers_en_cours.py`
   affiche les **réservations** de `CHANTIERS_EN_COURS.md` (branche `relais`) puis la vue GitHub. Si rien ne s'est
   affiché, le lancer à la main. **Réserver** avant de toucher quoi que ce soit (fichiers, séquences, numéro de règle) :
   `python3 _outils/chantiers_en_cours.py --reserver "Session|Chantier|Branche(s)|Réserve|État"` ; en fin de chantier,
   repasser sa ligne à « fini (#PR) ».
1. **Avant de commencer** : partir de `main` à jour, lire les entrées du jour dans le journal, puis
   `python3 _outils/qui_touche_quoi.py`. L'outil liste les lots en cours (PR ouvertes, branches poussées depuis 24 h)
   et leurs dossiers. Une séquence déjà dans un lot en cours : prendre autre chose, ou attendre sa fusion.
2. **Dès le premier commit, pousser sa branche**, même sans PR : c'est ainsi que les autres sessions te voient. Une
   branche de thème (`fable/theme-N/…`) ne se fusionne pas seule tant qu'elle n'a pas de PR.
3. **Avant de prendre un numéro de règle d'or** : `qui_touche_quoi.py` donne le prochain libre, en comptant ceux que des
   lots en cours ont déjà pris. L'inscrire au registre en tête du journal, et pousser.
4. **Avant de livrer** : relancer `qui_touche_quoi.py` (sortie 1 = un fichier ou un numéro pris ailleurs) et
   `chantiers_en_cours.py --verifier` (sortie 1 = un fichier réservé par une autre session), fusionner
   `main` dans sa branche ; les fichiers communs (journal, nouveautés, audit, index, accès rapide, registre) se résolvent
   par `python3 _outils/resoudre_conflits_communs.py`. Les fichiers engendrés se régénèrent (`build_audit.py`,
   `make_index.py`), jamais à la main.
5. **Un chantier long** (une vague sur plusieurs séquences) : une séquence par PR, poussée dès qu'elle est commencée,
   pour que la suivante ne soit prise par personne d'autre.

## Livrer

Une branche = un lot, depuis `main` à jour (skill `livraison-depot-cycle4`). Une PR de thème se fusionne seule quand la
garde `perimetre` est verte ; une PR transversale (`fable/<slug>`) attend la fusion de Pascal, ou celle d'une session à
qui il l'a confiée. Après une fusion : l'accès rapide de l'index (`_outils/index_complements.json`) dit ce qui a changé.
