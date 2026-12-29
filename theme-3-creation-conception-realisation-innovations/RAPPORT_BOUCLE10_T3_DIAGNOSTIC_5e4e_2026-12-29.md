# Boucle 10 — Thème 3 · 5e et 4e · diagnostic natif et précision des mesures

Base : `80ac0b991c369514ed54fb0a7d0103f1f61bb1bd`, arbre `4371762c91484b18f68730ef05305cfe93462222`. Les 20 blobs antérieurs correspondent exactement à cet arbre.

## Audit et choix

Les séquences/TP déjà optimisés en B6–B9 comportent beaucoup de preuves, ressources au point de question et restitutions. Deux séquences ont un validateur numérique qui accepte les unités erronées et les suites arbitraires. Les TP générés par build_tp.py restent intacts. Les 18 QCM HTML déjà existants ont un mode qui oublie les erreurs du premier essai dès qu’elles ont été corrigées, alors que le premier essai est mémorisé. Le travail de consolidation porte donc sur ce mécanisme natif, sans créer de question ou de tableau supplémentaire. Aucune intervention sur PRONOTE.

## Résultat

- QCM : compteur et parcours « Mes erreurs du premier essai », distinguant les choix faux des non-réponses et conservant les erreurs déjà corrigées. Les notions prioritaires sont extraites des véritables questions échouées ; aucune note ou réponse ne change simplement en activant ce mode. Le bouton Réessayer d’origine garde son fonctionnement et permet de refaire le choix. Les deux notes existantes et la banque sont intactes.
- Deux séquences : la saisie numérique est entièrement analysée ; nombre seul ou unité explicitement attendue, point ou virgule. Le retour formatif indique si le format, l’unité ou la valeur sont à reprendre, directement à côté du champ. Les tolérances, chiffres et outils du banc natif sont conservés. Le relevé n’atteste pas à lui seul la manipulation.
- États et données existants préservés, pas de nouveau stockage durable. Contrastes, cibles tactiles 44 px, focus clavier, résultat annoncé, impression sans nouvelles commandes. Les deux séquences conservent leurs ressources et consignes. Les mêmes champs et la validation globale existante servent toujours ; le contrôle local est un accès au même validateur.

## Inventaire vérifiable · 20 supports

### 1. [Thème 3 · New York — 4e · QCM — Jardin connecté : concevoir et réaliser (4e_C7.1 · C7.2 · C7.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.1/qcm_4e_C7_jardin-conception.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Jardin connecté : concevoir et réaliser (4e_C7.1 · C7.2 · C7.3) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.1/qcm_4e_C7_jardin-conception.html`

### 2. [Thème 3 · 4e · QCM — Le bac du jardin (4e_C7.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.3/qcm_4e_C7.3_bac-du-jardin.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le bac du jardin (4e_C7.3) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.3/qcm_4e_C7.3_bac-du-jardin.html`

### 3. [Thème 3 · 4e · QCM — De quoi vit le jardin connecté (4e_C7.4)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.4/qcm_4e_C7.4_energie-du-jardin.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de De quoi vit le jardin connecté (4e_C7.4) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.4/qcm_4e_C7.4_energie-du-jardin.html`

### 4. [Thème 3 · 4e · QCM — Le jardin qui n'arrose pas encore (4e_C7.5)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.5/qcm_4e_C7.5_jardin-incomplet.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le jardin qui n'arrose pas encore (4e_C7.5) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.5/qcm_4e_C7.5_jardin-incomplet.html`

### 5. [Thème 3 · 4e · QCM — Le dé sur sa pointe (4e_C7.6)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.6/qcm_4e_C7.6_le-socle.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le dé sur sa pointe (4e_C7.6) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.6/qcm_4e_C7.6_le-socle.html`

### 6. [Thème 3 · 4e · QCM — Le support du capteur (4e_C7.7)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.7/qcm_4e_C7.7_support-du-capteur.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le support du capteur (4e_C7.7) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.7/qcm_4e_C7.7_support-du-capteur.html`

### 7. [Thème 3 · 4e · QCM — Le jardin publie sa mesure (4e_C7.8)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.8/qcm_4e_C7.8_le-jardin-publie.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le jardin publie sa mesure (4e_C7.8) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.8/qcm_4e_C7.8_le-jardin-publie.html`

### 8. [Thème 3 · New York — 5e · QCM — Mini-projet : l'indicateur de rangement (5e_C7.1 · C8.3 · C9.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.1/qcm_5e_C7_mini-projet.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Mini-projet : l'indicateur de rangement (5e_C7.1 · C8.3 · C9.3) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.1/qcm_5e_C7_mini-projet.html`

### 9. [Thème 3 · 5e · QCM — Le dé, en mieux (5e_C7.2)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.2/qcm_5e_C7.2_le-de-ameliore.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le dé, en mieux (5e_C7.2) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.2/qcm_5e_C7.2_le-de-ameliore.html`

### 10. [Thème 3 · 5e · QCM — Le banc de la cour (5e_C7.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.3/qcm_5e_C7.3_banc-de-la-cour.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le banc de la cour (5e_C7.3) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.3/qcm_5e_C7.3_banc-de-la-cour.html`

### 11. [Thème 3 · 5e · QCM — L'indicateur du hall : de quoi va-t-il vivre (5e_C7.4)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.4/qcm_5e_C7.4_indicateur-du-hall.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de L'indicateur du hall : de quoi va-t-il vivre (5e_C7.4) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.4/qcm_5e_C7.4_indicateur-du-hall.html`

### 12. [Thème 3 · 5e · QCM — L'éclairage du préau (5e_C7.5)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.5/qcm_5e_C7.5_eclairage-du-preau.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de L'éclairage du préau (5e_C7.5) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.5/qcm_5e_C7.5_eclairage-du-preau.html`

### 13. [Thème 3 · 5e · QCM — Le dé (5e_C7.6)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.6/qcm_5e_C7.6_le-de.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le dé (5e_C7.6) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.6/qcm_5e_C7.6_le-de.html`

### 14. [Thème 3 · New York — 4e · QCM — Jardin connecté : valider par des tests (4e_C8.1 · C8.2 · C8.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/4e/4e_C8.1/qcm_4e_C8_jardin-validation.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Jardin connecté : valider par des tests (4e_C8.1 · C8.2 · C8.3) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/4e/4e_C8.1/qcm_4e_C8_jardin-validation.html`

### 15. [Thème 3 · 5e · QCM — La patère du hall (5e_C8.1)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/5e/5e_C8.1/qcm_5e_C8.1_patere-du-hall.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de La patère du hall (5e_C8.1) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/5e/5e_C8.1/qcm_5e_C8.1_patere-du-hall.html`

### 16. [Thème 3 · 5e · QCM — La patère du hall : éprouver un matériau (5e_C8.2)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/5e/5e_C8.2/qcm_5e_C8.2_patere-du-hall.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de La patère du hall : éprouver un matériau (5e_C8.2) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C8-valider-les-solutions-techniques-par-des/5e/5e_C8.2/qcm_5e_C8.2_patere-du-hall.html`

### 17. [Thème 3 — 4e : QCM — Le jardin connecté se programme (4e_C9.1 · 4e_C9.2 · 4e_C9.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1/qcm_4e_C9_jardin-programme.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de Le jardin connecté se programme (4e_C9.1 · 4e_C9.2 · 4e_C9.3) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1/qcm_4e_C9_jardin-programme.html`

### 18. [Thème 3 · New York — 5e · Atelier : QCM — La boîte étiquetée (5e_C9.1 → C9.3)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/5e/5e_C9.1/qcm_5e_C9.1-C9.3_boite_etiquetee.html)
- Avant : Le mode « Uniquement mes erreurs » filtre les erreurs actuelles : une première erreur corrigée disparaît, malgré le premier essai sauvegardé.
- Modernisation : Parcours natif à libellé/compteur visible, état actif annoncé et accès direct depuis le bilan ; même mise en page, focus clavier et 44 px.
- Innovation : Reconsolider les notions initialement confondues de La boîte étiquetée (5e_C9.1 → C9.3) : filtre les choix erronés au premier essai, les distingue des non-réponses et conserve les progrès ; reprend le bouton de reprise natif.
- Fichier : `theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/5e/5e_C9.1/qcm_5e_C9.1-C9.3_boite_etiquetee.html`

### 19. [Thème 3 · 5e — L'indicateur du hall — de quoi va-t-il vivre? (5e_C7.4)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.4/sequence_5e_C7.4_indicateur-du-hall.html)
- Avant : Le vérificateur parseFloat validait la partie numérique même suivie d’une mauvaise unité ou de texte arbitraire ; aucune correction locale pour la saisie.
- Modernisation : Unité visible au niveau du champ et retour local annoncé, cibles tactiles et focus clavier, même question et même validation globale ; virgule ou point.
- Innovation : Distinguer énergie disponible (Wh) et énergie quotidienne (Wh/jour) dans quatre relevés du même banc, avec diagnostic de format, unité et valeur.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/5e/5e_C7.4/sequence_5e_C7.4_indicateur-du-hall.html`

### 20. [Thème 3 · 4e — Le jardin qui n'arrose pas encore (4e_C7.5)](https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.5/sequence_4e_C7.5_jardin-incomplet.html)
- Avant : Le vérificateur parseFloat validait la partie numérique même suivie d’une mauvaise unité ou de texte arbitraire ; aucune correction locale pour la saisie.
- Modernisation : Unité visible au niveau du champ et retour local annoncé, cibles tactiles et focus clavier, même question et même validation globale ; virgule ou point.
- Innovation : Distinguer une intensité en mA d’une tension ou puissance : diagnostic immédiat de la saisie du total de consommation réellement demandé, puis recompter les courants sans quitter la question.
- Fichier : `theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/4e/4e_C7.5/sequence_4e_C7.5_jardin-incomplet.html`

## Contrôles et périmètre
- 618 assertions GREEN, 30 RED : les éléments étaient effectivement absents dans les versions sources.
- 540 questions, leur correction et leur logique de note intactes ; 155 autres scripts historiques et 1083 contrôles préservés ; médias et liens inchangés.
- Exécution des véritables fonctions de mode et de sauvegarde initiale sur état de test ; contrôle de sélection, distinction omission, retour au parcours complet, conservation stricte des réponses et premières tentatives, et tester la validation numérique locale et globale sur les véritables documents via Node VM + Linkedom. Pas de test Chrome réel.
- Note maintenance : les 18 moteurs QCM locaux ont été modifiés sans toucher les fichiers communs ; si le générateur impose une synchronisation, intégrer ce mécanisme dans le référentiel commun avant régénération. Le chantier n’a pas touché au générateur, ni aux lexiques générés.
- Aucun push. Films, voix, notes et évaluations existantes inchangés.