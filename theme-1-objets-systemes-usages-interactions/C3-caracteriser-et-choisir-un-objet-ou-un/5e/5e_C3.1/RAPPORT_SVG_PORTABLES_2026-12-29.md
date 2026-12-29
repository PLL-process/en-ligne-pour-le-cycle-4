# T1 · Documents secondaires SVG portables (interopérabilité, deux séquences)

Base vérifiée au commit 877dd57e049c9e83f172f694ba4a1795278eb12d, fichiers ciblés identiques au relevé 52e71818a25e693c080213c354521ca714ea0a18.

Défaut reproduit dans Inkscape en export autonome : CSS text:not([fill]) non interprété, textes noirs sur fond sombre. Il ne faut pas en déduire une défaillance Chromium. La correction conserve strictement la présentation prévue en navigateur avec attributs SVG explicites ; aucun changement pédagogique de contenu ni image IA. Les versions historiques restent sous leur chemin d’origine.

- **Shanghai · 5e · Les trois solutions** : 49 textes contrôlés, 48 couleurs et 47 tailles explicitées ; 0 rayons explicites. Rendu 900×501, 34,540 pixels diffèrent entre anciens et nouveaux exports. Données, textes, ordre, positions, flèches, formes et libellés accessibles identiques (comparaison XML).
- **Shanghai · 5e · Protocole freinage** : 9 textes contrôlés, 5 couleurs et 5 tailles explicitées ; 0 rayons explicites. Rendu 880×320, 12,602 pixels diffèrent entre anciens et nouveaux exports. Données, textes, ordre, positions, flèches, formes et libellés accessibles identiques (comparaison XML).
- **Pékin · 3e · Six représentations** : 44 textes contrôlés, 36 couleurs et 35 tailles explicitées ; 0 rayons explicites. Rendu 900×520, 34,600 pixels diffèrent entre anciens et nouveaux exports. Données, textes, ordre, positions, flèches, formes et libellés accessibles identiques (comparaison XML).

Les sorties PNG avant/après sont issues du véritable Inkscape, examinées et comparées à dimensions identiques. Les HTML de séquence sont strictement réversibles par substitution unique de trois src ; scripts, exercices, films et voix inchangés. La liste de substitutions et ajouts aux crédits est fournie séparément pour fusion disjointe avec les changements Shanghai en cours. Aucun changement GitHub par cet audit ; contrôle Chromium et publication à faire.
