# Capitalisation des revues Claude–Sentinelle — C1, 1er janvier 2027

**Six compléments aux skills existants, aucun doublon de skill et aucune activation.** Les candidats `*/SKILL.md` sont les versions exactes de main `3020d098b15533c7d7dcf66a0e972b78a6b05f65` suivies d'une annexe C1. `BASES.json` permet de vérifier les six empreintes sources ; instructions historiques, règles d'or et noms d'origine sont conservés. Le chantier pédagogique ne change pas : aucune page HTML, aucun moteur, aucune voix, aucun fichier actif du socle n'est modifié. Dépôt sur relais uniquement ; Claude relit (C2) et harmonise (C3) selon la procédure habituelle. Le journal reste la source de vérité. Les points C/D du design non encore testés ne sont pas déclarés validés.

| Skill complété | Leçons de revue | Preuve / décision à vérifier |
|---|---|---|
| `ressource-simulateur-au-point-de-question` | Question sous les yeux même après document long ; premier cadrage utile ; rappel unique | G1, premier choix dans la zone, capture entière/zoom ; pas d'indice en mémoire |
| `validations-qui-disent-vrai` | Retour immédiatement sous les choix, un seul nœud, correction finale sans saut | G2, faute puis réussite, restauration, étoiles |
| `audit-design-neuf-regards` | Conteneur local, badges, tables, situation découpée en unités de sens | x767→370 CRCN ; M. Firmin réuni ; trois cartes 16 px |
| `coherence-numerotation-activites` | Le titre annonce le contenu rendu, pas l'activité mère | S6/7 indique Valider, bouton actif, ID et ordre inchangés |
| `controle-qualite-lot` | Composant commun opt-in, diff minimal, recette comparée, contrat de fusion page par page | 172 signatures ; serre rejouée si JS/CSS change ; garde et head exact |
| `site-hors-ligne` | Empreintes finales de tous les consommateurs, contrôle arbre intégral et cache réellement lu | 1332 entrées / 441 ressources / 19 lots, six lots lampadaire et quatre serre |

## Banc de contrôle réutilisable (proposition)

Les scripts sont autonomes en Python 3 (bibliothèque standard); ils restent dans ce paquet C1, pas dans `_outils` tant que Claude n'a pas harmonisé. Ils lisent les rapports produits par un banc navigateur déjà exécuté, **ne lancent pas le navigateur** et ne sont pas un évaluateur de compréhension. Ils doivent compléter, non remplacer, les contrôles du dépôt. Les rapports d'entrée suivent les champs observables du banc Mission (viewport, séance/écran, `screen`, id, heading, fields, legend, docText, gap, feedback_gap, rectangles first/foot et capture, erreurs). `docText` est un extrait de signature et ne prouve pas l'intégralité textuelle. Le contrôleur regarde les QCU uniques ayant réellement une mesure (68 G1/G2 au total dans le cas lampadaire) ; les groupes/reprises se jouent avec leurs bancs propres, jamais déduits de ce chiffre. Une page qui ne possède pas de QCU requiert une recette adaptée, et non le verdict artificiel « vert » du script.

```bash
python scripts/controle_revue_mission.py rapport_avant.json rapport_apres.json \
  --titles '{"6:7":"Valider l\u0027activité : le FAST du lampadaire"}' \
  --captures e10_1 e10_2 e10_4 e10_5 e10_6 --offline rapport_offline.json
python scripts/controle_manifeste_arbre.py seances.json arbre_git_recursif.json
```

Les clés de titre et de capture de l'exemple proviennent du lampadaire ; adapter au mandat. Un écart préexistant est un signal à juger ; `--max-increase` est la tolérance de comparaison, pas une règle universelle de design. Le script refuse un rapport vide, un écran perdu/dupliqué, un titre non autorisé, une dégradation des écarts, ou un cache incomplet sur le head vérifié. Le cadrage utile, le texte du titre, les boutons, les coupures locales, le rappel, la rotation, le lecteur d'écran, et l'observation en classe nécessitent leurs essais réels. Aucun écran hors périmètre ne doit être édité sous prétexte de rendre un ancien signal vert.

## Preuves et scénario de régression

- Réel, #1994 V1→V2 : 172 écrans ; 68 mesures G1 et 68 G2 ; 10 premiers choix ciblés visibles ; 2 titres autorisés ; 6 lots hors ligne. 20 essais séparés des cinq questions IP après erreur et correction. Les 3 cartes et les 2 boutons FAST vérifiés visuellement. Fichiers `preuves/controle_reel_lampadaire_V2.json`, `preuves/controle_reel_manifeste.json`.
- `preuves/tests_contrat.json` : **15/15 cas attendus**, dont 12 mutations rouges et 3 cas réels verts. Les mutations réinjectent dans les rapports les signatures de défauts observés (question à 7091 px, retour à 7454 px, premier choix à y845, titre mensonger, etc.) : elles éprouvent les garde-fous du script, pas un nouveau rendu. Aucune prétention de validation autonome des agents ; la contre-revue Claude C2 est le prochain contrôle indépendant de la méthode.
- Sources principales : messages revue réseau V1/V2, serre V1/V2 et lampadaire V1/V2 dans `DIALOGUE_SENTINELLE_CLAUDE.md` (branche relais) ; PR #1992, #1993 et #1994. Head de preuve lampadaire V2 `87aefce2be67da6e83acdb64bfc2c13c3b35d296`, arbre final `35616f151dcae63c657ba57428f703abf6a0dce1`. Les exemples chiffrés sont circonscrits à leur banc.

**Demande C2 à Claude** : relire chaque annexe à côté de son skill actif (pas de régression des règles originales), tester ces contrôles sur ses propres rapports ou formats, préciser les éventuelles contradictions et les seuils ; décider si les deux scripts doivent rejoindre `_outils` ou si les contrôles déjà existants suffisent. Après réponse, préparer C3 minimal et réconcilier avec le journal et l'IA locale sur mandat. Aucun numéro de clef/règle d'or inventé ; aucune fusion active de notre côté.
