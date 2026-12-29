# Chengdu P2 · gravimétrie — imprimer un vrai support complet

Base 52e71818a25e693c080213c354521ca714ea0a18. Avant : le dessin imprimable représente la collecte (air/filtre/pompe) mais omet la balance et les deux pesées qui définissent le principe ; le film d’origine illustre précisément ces opérations. Après : même rendu mécanique original, complété en dessous par deux vraies images du film Blender de la séquence à 8,30 s et 34,00 s, écran 100 000 µg puis 100 020 µg. Aucun chiffre n'a été reconstitué ; le recadrage laisse le filtre et l'écran visibles. La différence et le volume d'air étaient expliqués dans le texte et la vidéo, aucune réponse nouvelle n’est ajoutée à un QCM.

Sources exactes du dépôt (SHA Git comparés) : film `df2df5fb10e83ae0a3d261af97841b3948564525`, VTT `3f45fd0e28a689f19bb08c1febbfd8076ac4c085`, générateur `900a2b067580c6ed213a8aefa6777e50cd600e8e`, image initiale `e63bfd57b13070c31f81e92e156419e1ff6fd16d`. FFprobe : 1200×844, 25 i/s, durée 45,44 s ; FFmpeg extraction `-ss 8.3/34 -frames:v 1`. Le film montre un exemple simulé de la méthode et non une mesure réelle.

- Nouveau JPEG 1440×1014, SHA256 `e85e2abd2f3120270ab32e80ca70383650a815e7430df09b943d0a3fedc4856f` ; original préservé. 3 fichiers uniquement : image nouvelle, figure/alt/légende de la séquence, crédits.
- 28 scripts identiques, 21 blocs JS `node --check`; tous id/name/value/data-check/data-voix identiques.
- Dimensions de proportions quasi identiques à l’ancien rendu, grille 3 colonnes préservée, test PDF papier réel/Chromium encore nécessaire.
- Aucune vidéo, voix, donnée, question ou capture modifiée.
- Inspection visuelle du premier montage : numéro 4 chevauchait légèrement la légende APRÈS. Corrigé en réservant une gouttière centrale au numéro 4 et en séparant les deux cartouches ; réinspection finale de la planche : aucun chevauchement, chiffres et unités visibles, pas d’invention de matériel. Les valeurs sont répétées dans la légende HTML pour la lisibilité à petite taille et l’accessibilité. Les repères 1/2/3 originalement numérotés restent lisibles. Test physique d’impression non effectué.
