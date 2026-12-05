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
| Audit premium (05/12 15 h 39) | n°378 mise en œuvre : replier les 3 Bonus restants ; puis les vagues | `fable/cle378-replis-sequences` ; avant : #1116, #1117, #1120, #1123 ✔ | `sequence_5e_C2_shenzhen_station_velos.html`, `sequence_3e_C7.3_boitier-de-la-station.html`, `sequence_3e_C7.4_energie-de-la-station.html` ; n°378 à 381 | en cours (05/12 16 h 40) |
| Leçons du 05/12 (autre session) | n°382 (outil Windows), conflits des fichiers communs, skill `labo-simulab` | `fable/lecons-du-5-12` (#1115 ✔ fusionnée) | n°382 | fini (#1115) |
| Coordination des sessions (autre session, 05/12 ≈ 16 h) | Règle d'or n°383, `qui_touche_quoi.py`, `CLAUDE.md` | `fable/coordination-sessions` | n°383 | fini (#1121 ✔ ; automatisée par #1123) |
| Objets 3D (05/12 16 h 25) | n°378 sur la famille du lampadaire (5e) : C4.1, C5.1, C6.1, une séquence par PR | fable/theme-2/cle378-lampadaire-c41, -c51, -c61 | sequence_5e_C4.1-C4.8_lampadaire_intelligent.html, sequence_5e_C5.1-C5.3_depanner_lampadaire.html, sequence_5e_C6.1-C6.3_programmer_lampadaire.html (et leurs dossiers) | en cours (05/12 16 h 30) |
| Jardin 4 séances (05/12 15 h ; claude-79) | n°378 sur le jardin programmé : chaque séance vers 1 200 mots visibles (replier, montrer, couper), sans rien retirer ; après le découpage en 4 séances (#1122 ✔) | `fable/theme-3/cle378-jardin-programme` | dossier `4e/4e_C9.1/` (`sequence_4e_C9_jardin-programme.html`, son banc, lexique) ; aucun numéro | en cours (05/12 16 h 25) |
| Labos SimuLab (05/12 ≈ 16 h 30) | Clore la vague « animations » : SimuLab versé dans la vague n°380 (skills), pas de labo qui double un banc | fable/simulab-vague-n380 | .claude/skills/un-visuel-par-ecran/SKILL.md, .claude/skills/labo-simulab/SKILL.md ; aucune séquence | en cours (05/12 16 h 35) |
