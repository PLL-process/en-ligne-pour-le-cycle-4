# Chantiers en cours — qui touche quoi, maintenant

Demande de Pascal (05/12/2026, 16 h 08) : « Il y a d'autres sessions actives en parallèle. Attention aux conflits. Ce
serait bien si chacune sache ce qui se passe afin d'être efficace. »

## La règle du fichier

1. **Avant de commencer**, lire ce tableau (`git fetch origin relais && git show origin/relais:CHANTIERS_EN_COURS.md`)
   et les PR ouvertes. Ne pas prendre un fichier, une séquence ou un numéro de règle qu'une autre ligne réserve.
2. **Réserver** : ajouter sa ligne (ou la mettre à jour), commit, `git push origin HEAD:relais`. Si le push est refusé
   (une autre session a écrit entre-temps) : `git pull --rebase origin relais`, garder les deux lignes, repousser.
3. **Un numéro de règle d'or** se prend sur `main` à jour (`python3 _outils/registre_regles.py --prochain`) et s'écrit ici
   tout de suite, avant la PR : deux sessions ont voulu le n°378 le 05/12/2026.
4. **En fin de chantier** : passer la ligne à « fini » avec la PR ; la retirer le lendemain.
5. Le journal (`main`) fait foi ; ce fichier dit seulement qui travaille où.

## Tableau

| Session (début) | Chantier | Branche(s) | Réserve (fichiers, séquences, numéros) | État (mise à jour) |
|---|---|---|---|---|
| Audit premium (05/12 15 h 39) | Clé de voûte n°378 et règles n°379-381 (socle et mise en œuvre) ; automatiser la lecture de ce tableau à l'ouverture de session (demande de Pascal, 16 h 14), PAR-DESSUS #1121 (le n°383 est à la session « coordination des sessions ») | `fable/audit-premium-cle-de-voute-378` (#1116 ✔), `fable/n381-palette-commune` (#1117 ✔), `fable/n379-voix-consignes-cablage` (#1120 ✔), `fable/cle-383-chantiers-en-cours` | **n°378 à 381** ; `.claude/settings.json` (nouveau ; `CLAUDE.md` après la fusion de #1121), `_outils/chantiers_en_cours.py`, `_outils/voix_consignes/`, `_outils/controle_voix_consignes.py`, `_outils/controle_jetons_couleurs.py`, `_outils/jetons/`, `_outils/suivi_cle_378.py`, `docs/chantiers/` ; skills `moins-lire-voir-entendre`, `un-visuel-par-ecran`, `identite-visuelle-commune`, `cadrage-cles-de-voute` | en cours — n°383 (05/12 16 h 20) ; ensuite l'allègement, séquence par séquence (chaque séquence sera réservée ici avant d'être touchée) |
| Leçons du 05/12 (autre session) | n°382 (outil Windows), conflits des fichiers communs, skill `labo-simulab` | `fable/lecons-du-5-12` (#1115 ✔ fusionnée) | n°382 | fini (#1115) |
| Coordination des sessions (autre session, 05/12 ≈ 16 h) | Règle d'or n°383, `qui_touche_quoi.py`, `CLAUDE.md` | `fable/coordination-sessions` (#1121, ouverte) | **n°383** ; `CLAUDE.md`, `_outils/qui_touche_quoi.py` | PR ouverte |
