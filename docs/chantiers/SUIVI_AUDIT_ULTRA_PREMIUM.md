# Suivi — ce qui reste de l'audit « Ultra-premium total » (05/12/2026)

Relecture complète : `docs/audits/AUDIT_ULTRA_PREMIUM_TOTAL_2026-12-05.md`. Ce suivi ne garde que les remarques
**retenues et pas encore faites**. Une ligne = une PR (une séquence ou un objet), prise après lecture de
`CHANTIERS_EN_COURS.md` (n°383) et réservée ; la ligne passe à « fait <date> (#PR) ».

Pour un objet 3D : skill `threejs-objet-3d-pedagogique` (vue commune `_ressources-communes/objet3d/`, modèle glTF
fabriqué par script dans Blender — `pip install bpy` suffit dans une session cloud), modèle **simplifié aux couleurs
du schéma**, jamais photoréaliste ; la 3D s'ajoute au schéma, elle ne le remplace pas ; pastilles = mots du schéma.
Modèle à suivre : le presse-papier de l'atelier CAO (`atelier-cao/_generation/objet_3d_presse_papier/`).

| # | Quoi | Où | Pourquoi tourner l'objet apprend quelque chose | État |
|---|---|---|---|---|
| 1 | Presse-papier « dé sur socle », avec la coupe | atelier CAO, quatre TP | voir le dé enfoncé dans le socle, les points creusés, le profil du socle : ce que « Voir en coupe » montre dans Onshape | fait 05/12/2026 (PR `fable/theme-3/objet3d-presse-papier`) |
| 2 | Jardin connecté : bac, sonde, pompe, relais, carte, réservoir | 4e_C9.1 (puis 4e_C4.1, 4e_C5.1 par lien) | où est la sonde dans la terre, où passe l'eau, ce que le relais commande | à faire |
| 3 | Lampadaire solaire | 5e_C4.1, 5e_C5.1, 5e_C6.1 | la batterie cachée dans le mât, le capteur sous la tête | à faire (la session « Objets 3D » a traité la n°378 sur ces trois séquences, #1130-#1136, sans objet 3D) |
| 4 | mBot2 : capteur ultrason, cartes, moteurs | 3e_C9.1 (TP mBot2 Python) | situer le capteur et ses deux « yeux » (émetteur, récepteur) | à faire |
| 5 | Station d'alerte cyclonique | 3e_C4.3 (avec `station_en_pieces`) | le mât, l'anémomètre, la girouette, le boîtier | à faire |
| 6 | Bornes de Hangzhou et de Pékin | 4e et 3e, thème 1 | ce que l'usager voit et ce que la borne cache | à faire |
| 7 | Coupes de composants : DEL, résistance, capteur, carte | thème 2, C4 | l'intérieur d'un composant ne se voit qu'en coupe | à faire (skill `anatomy` pour la vue éclatée) |
| 8 | Exécution pas à pas dans l'éditeur Python commun : la ligne en cours, la valeur des variables | `_ressources-communes/editeur-python/` (transversal), puis 3e_C9.1 et 4e_C9.1 | voir la variable changer à chaque ligne (la « boîte » de 5e_C9.1) | à faire |
| 9 | Règle n°384 : poser le bloc dans les pages tenues par d'autres sessions le 05/12/2026 | `_outils/hors_ligne/en_attente.txt` (23 synthèses élève des thèmes 1 et 3 ; 25 posées à 19 h) | — | après la fin de « Synthèses sur deux pages » : `poser.py --tout --avec-attente` |
