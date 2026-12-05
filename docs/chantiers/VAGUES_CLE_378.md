# Les vagues de la n°378 — comment les lancer

Décision de Pascal (05/12/2026) : la clé de voûte n°378 « Moins à lire, plus à voir et à entendre » se met en œuvre
sur **les 60 séquences des trois thèmes**. Le suivi est `docs/chantiers/SUIVI_CLE_378.md` ; la passe par séquence est
le skill `moins-lire-voir-entendre`.

Une tâche planifiée nocturne (trois séquences par nuit) a été préparée le 05/12/2026 ; sa création depuis la session
a été **refusée par le contrôle d'autorisation** de Claude. Pascal peut la créer lui-même (claude.ai → tâches
planifiées) avec le texte ci-dessous, ou demander à une session de la créer en l'approuvant.

**Horaire proposé** : chaque nuit à 1 h 23 (Martinique). **Texte de la tâche** :

> Tu es Fable, l'agent de production du dépôt PLL-process/en-ligne-pour-le-cycle-4 ; Pascal décide. Mets en œuvre la
> clé de voûte n°378 (règles n°377 et n°380) sur trois séquences, décision de Pascal du 05/12/2026 (« pour tous les
> thèmes et pour toutes les séquences » ; « carte blanche pour toutes les fusions »). Réponds en français.
> 0. Clone le dépôt ; lis `CLAUDE.md` ; lance `python3 _outils/chantiers_en_cours.py` (réservations et lots en cours,
>    clé de voûte n°383) ; prends les trois séquences les plus lourdes « à faire » de `python3 _outils/suivi_cle_378.py`
>    qu'aucune réservation ni aucune PR ouverte ne touche, et réserve-les (`chantiers_en_cours.py --reserver`). Si plus
>    rien n'est « à faire », désactive cette tâche planifiée et dis-le à Pascal.
> 1. Pour chacune : la passe du skill `.claude/skills/moins-lire-voir-entendre/SKILL.md` — mesurer, alléger (une séance
>    de plus de 55 minutes se découpe : tu décides et tu l'écris au journal), montrer, vérifier (bancs du lot, contrôles,
>    revue d'écran en trois tours à 390 et 1 280 px), livrer par une PR de thème `fable/theme-N/cle378-<lot>` ; une page
>    engendrée se corrige dans sa source (n°283) ; `chantiers_en_cours.py --verifier` et `qui_touche_quoi.py` avant de
>    livrer ; fusion quand `perimetre` est vert.
> 2. Clore : l'état « fait <date> (#PR) » dans `docs/chantiers/SUIVI_CLE_378.md` par une PR transversale ; ta ligne
>    de `CHANTIERS_EN_COURS.md` à « fini » ; à Pascal, cinq lignes : les séquences, mots avant → après, blocs muets
>    avant → après, les PR, ce qui reste.
