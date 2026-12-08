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
| Audit premium (05/12 15 h 39) | n°378 à 381 : socle, palette, voix câblée, replis mécaniques ; n°383 automatisée | #1116, #1117, #1120, #1123, #1124 ✔ | plus rien (les 60 séquences sont libres pour les vagues : `docs/chantiers/VAGUES_CLE_378.md`) | fini (05/12 16 h 50) |
| Leçons du 05/12 (autre session) | n°382 (outil Windows), conflits des fichiers communs, skill `labo-simulab` | `fable/lecons-du-5-12` (#1115 ✔ fusionnée) | n°382 | fini (#1115) |
| Coordination des sessions (autre session, 05/12 ≈ 16 h) | Règle d'or n°383, `qui_touche_quoi.py`, `CLAUDE.md` | `fable/coordination-sessions` | n°383 | fini (#1121 ✔ ; automatisée par #1123) |
| Objets 3D (05/12 16 h 25) | n°378 sur la famille du lampadaire (5e) : C4.1, C5.1, C6.1, une séquence par PR | #1130, #1132, #1134, #1136 ✔ | plus rien ; à prendre par qui veut : alléger les ateliers FAST incrustés dans leur générateur (thème 1, lot transversal) ; la voix des trois pages (PC de Pascal) | fini (05/12 ≈ 19 h) |
| Jardin 4 séances (05/12 15 h ; claude-79) | jardin programmé (4e_C9.1) terminé ; #1143 fusionnée à la demande de Pascal ; mandat : PR de thème bloquée par la garde = transversale | — | rien — tout est libéré | fini (#1122 … #1141, #1143, #1144 ✔ ; 05/12 18 h 55) |
| Labos SimuLab (05/12 ≈ 16 h 30) | Clore la vague « animations » : SimuLab versé dans la vague n°380 (skills), pas de labo qui double un banc | fable/simulab-vague-n380 | .claude/skills/un-visuel-par-ecran/SKILL.md, .claude/skills/labo-simulab/SKILL.md ; aucune séquence | fini (#1125 ✔, 05/12 17 h) |
| Synthèses sur deux pages (05/12 16 h 30 ; session des chaînes n°376, #1087 ✔) | Ramener à deux pages A4 les 26 synthèses élève qui en impriment trois ou plus (n°316 ; mesure `mesurer_impression.py`, police du conteneur et Liberation Sans) : raccourcir, jamais réduire la police | `fable/theme-2/syntheses-deux-pages`, puis `fable/theme-1/…` et `fable/theme-3/…` (une PR par thème) | **les fichiers `synthese_eleve_*.html` seulement** de : 4e_C1.1, 5e_C1.1, 5e_C1.2, 5e_C1.3, 5e_C1.5, 5e_C2.1, ateliers bête à cornes, exigences SysML, pieuvre ; 3e_C5.1, 4e_C6.1, 4e_C6.2 ; 3e_C7.1, 3e_C7.3, 3e_C7.5, 3e_C7.6, 3e_C7.8, 4e_C7.3, 4e_C7.5, 5e_C7.2, 5e_C7.3, 5e_C7.6, atelier planification, 3e_C8.1, 3e_C8.2, 3e_C9.1 — aucune séquence, aucun numéro de règle | fini (#1127 ✔, #1137 ✔, #1145 ✔) — les 26 synthèses tiennent en deux pages ; reste à passer 5e_C1.3 et 5e_C1.5 au modèle du skill (tenues en deux pages par un bloc d'impression) |
| Animations réseau (05/12 17 h 35 ; session des quatre animations Martinique, #1092 ✔ #1118 ✔) | Animation « Ce que coûte une vidéo regardée à Fort-de-France » (3e_C1.5, séance 3) | `fable/theme-1/animation-impact-numerique-3e` | dossier `3e/3e_C1.5/` (libéré) | fini (#1131 ✔, fusionnée 05/12 17 h 51) ; étape 8 de la voix à réécouter |
| Audit ultra-premium total (05/12 17 h 40) | Audit « Ultra-premium total » relu ; skill session-autonome ; n°384 (le site se garde hors ligne, 417 pages sur 417) ; presse-papier 3D avec coupe ; outils de l'audit installés | #1129 ✔, #1142 ✔, #1143 ✔, #1146 ✔, #1147 ✔ | plus rien ; à prendre par qui veut : les vagues de docs/chantiers/SUIVI_AUDIT_ULTRA_PREMIUM.md (objets 3D : jardin, lampadaire, mBot2, station, bornes, coupes ; pas à pas de l'éditeur Python) | fini (05/12 ≈ 19 h 15) ; en attente de Pascal : DaVinci Resolve (inscription Blackmagic) |
| Animations réseau (05/12 17 h 35 ; #1092 ✔ #1118 ✔ #1131 ✔) | Voix de l'étape 8 de « Ce que coûte une vidéo » (3e_C1.5) : pauses entre les gestes ; `voix.py` apprend « pause » | `fable/voix-pauses-etape8` | (libéré) | fini (#1135 ✔, 05/12 18 h 25) ; en attente : l'écoute de l'étape 8 par Pascal |
| Animations réseau (05/12 17 h 35 ; #1092 ✔ #1118 ✔ #1131 ✔ #1135 ✔) | Voix de « Ce que coûte une vidéo » (3e_C1.5) : étape 8 validée par Pascal (18 h 22), à inscrire | `fable/theme-1/voix-validee-3e-c15` | 3e_C1.5 : `voix.json` de l'animation, `SOURCES_MEDIAS.md` — pas la page | en cours (05/12 18 h 25) |
| Animations réseau (05/12 17 h 35 ; #1092 ✔ #1118 ✔ #1131 ✔ #1135 ✔ #1139 ✔) | Animation « Ce que coûte une vidéo regardée à Fort-de-France » (3e_C1.5) et sa voix, validée en entier | — | (libéré) | fini (#1131, #1135, #1139 ✔ ; 05/12 18 h 24) |
| Synthèses 5e_C1.3 et 5e_C1.5 au modèle (05/12 19 h 45 ; suite de « Synthèses sur deux pages », #1145 ✔) | Réécrire au modèle du skill synthese-vulgarisee les synthèses élève de 5e_C1.3 et 5e_C1.5, sur deux pages A4 (n°316) | `fable/theme-1/syntheses-modele-5e-c13-c15` | les deux `synthese_eleve_*.html` de 5e_C1.3 et 5e_C1.5 seulement — aucune séquence, aucun numéro de règle | en cours (05/12 19 h 45) |
| Objets 3D de l'audit, vague 2 à 8 (05/12 19 h 45) | Jardin, lampadaire, mBot2, station, bornes, coupes de composants en 3D ; pas à pas de l'éditeur Python (SUIVI_AUDIT_ULTRA_PREMIUM n°2 à 8) | fable/objet3d-commun ; fable/theme-3/objet3d-jardin ; fable/theme-2/objet3d-lampadaire ; fable/theme-3/objet3d-mbot2 ; fable/theme-2/objet3d-station ; fable/theme-1/objet3d-bornes ; fable/theme-2/objet3d-composants ; fable/editeur-python-pas-a-pas | _outils/objet3d/ ; _ressources-communes/editeur-python/ ; dans 4e_C9.1, 5e_C4.1, 3e_C9.1, 3e_C4.3, 4e_C2.1, 3e_C2.1 : _generation/objet_3d_*, Images/*_3d_*, tests_objet3d_*, et le volet 3D de la séquence | en cours |
| Bible cinéma + veille @0xCarrera (05/12 20 h 15) | Skill bible-cinema (424 techniques Melies, réécrites en français pour les films et animations pédagogiques) ; skills tiers installés sur le PC de Pascal (hors dépôt) ; registre SKILLS_AUDIT | fable/bible-cinema | .claude/skills/bible-cinema/ (nouveau) ; une ligne « Voir aussi » dans remotion-film-pedagogique, motion-canvas-film-pedagogique, blender-visualisation-pedagogique ; docs/SKILLS_AUDIT.md — aucune séquence, aucun numéro de règle | en cours (05/12 20 h 15) |
| Algorigrammes Pascal (08/12) | Minuterie et tracés du TP de domotique | fable/theme-2/minuterie-traces | Réservation libérée | fini (#1151 fusionnée) |
| mBot2 Pascal (08/12) | Algorigramme A7 et lecture chronométrée du TP Python | fable/theme-3/mbot2-algorigramme | Réservation libérée | fini (#1152 fusionnée) |
| Lampadaire Pascal (08/12) | Rétablissement mBot2 et algorigramme existant en 5e C6.1 | fable/theme-2/atelier-lampadaire-5e | Activité de la séance 2, hors 3D | en cours |
| Sentinelle du Continuum (08/12) | Entraînement DNB de 3e : tracés et auto-test interactif | `dot/theme-2/algorigrammes-dnb` | `entrainement_dnb_algorigrammes.html`, `_outils/dnb_build.py`, `_outils/dnb_schemas.py` | fini (#1154 fusionnée) |
| Sentinelle du Continuum (08/12) | Rangement 5e : algorigramme et voyant | `dot/theme-3/atelier-rangement` | `sequence_5e_C7_mini-projet-objet.html`, activité 3a | en cours |
| Sentinelle du Continuum (08/12) | Capteur de confort 3e : algorigramme et voyant | `dot/theme-3/atelier-capteur-confort` | `sequence_3e_C7_capteur-confort-ny.html`, activité 3a | en cours |
| Sentinelle du Continuum (08/12) | Book Train 4e : entraînement avant la production draw.io | `dot/theme-2/atelier-book-train` | `sequence_4e_C4.1-C4.2-C4.4_book-train.html`, séance 3 | en cours |
| Sentinelle du Continuum (08/12) | Jardin 4e C6.1 : tracés et essais à deux seuils | `dot/theme-2/atelier-jardin-ajuster` | `sequence_4e_C6.1-C6.3_ajuster_programme_jardin.html`, séance 1 | en cours |
