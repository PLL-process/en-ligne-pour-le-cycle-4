# Shenzhen 5e C2.1 — Ergonomie : une hauteur commune existe-t-elle ?

Base exacte main `52e71818a25e693c080213c354521ca714ea0a18` ; blobs de la séquence et du générateur contrôlés.

## Anomalie observée et gain

URL : https://pll-process.github.io/en-ligne-pour-le-cycle-4/theme-1-objets-systemes-usages-interactions/C2-decrire-les-interactions-entre-un-objet-ou/5e/5e_C2.1/sequence_5e_C2_shenzhen_station_velos.html#ergonomie-ecran

Le bloc initial (lignes 6700–6758) demande : « Trouve une hauteur où les trois personnes lisent bien ». Les zones de l'essai inventé sont adulte 1,20–1,50 m, enfant 0,80–1,10 m, personne en fauteuil 0,90–1,20 m. À aucun des 27 pas du curseur (de 50 à 180 cm par pas de 5) la condition n'est satisfaite : max = 2/3 avant et après. Il n'y avait aucun mécanisme de clôture explicative ; la branche « les trois ! » ne pouvait jamais s'afficher avec ces valeurs. L'élève pouvait s'acharner à chercher une réponse impossible.

Après : consigne vocale et texte original maintenus ; ajout d'une phrase : tester plusieurs hauteurs et, si aucune ne convient, vérifier cette hypothèse. Bouton « Vérifier mon hypothèse » uniquement sur demande, avec conclusion calculée par la simulation, jamais affichée d'avance. Explique les bornes incompatibles et le maximum 2/3, propose d'envisager un écran réglable sans assimiler les valeurs à des normes. Bouton à nouveau cliquable pour masquer la conclusion. Le texte de statut n'utilise plus un accord grammatical erroné après 0 ou 1.

## Périmètre et reproductibilité

Deux fichiers, même dossier `5e/5e_C2.1` : HTML (strictement entre marqueurs widget-ergonomie) et générateur local `_generation/anim_ergonomie/construire.py` (règle d'or 283). Le générateur conserve le bouton de voix déjà greffé au HTML ; son audio, ses attributs, ses identifiants d'exercices et toute sauvegarde existante restent identiques. Deux nouveaux IDs uniques seulement : `erg-verifier`, `erg-conclusion`. Aucun changement de films, visuels, questions, réponses, données, autre animation ni ressources communes.

## Tests effectués

- Générateur exécuté sur copie exacte de la page, `--verifier` : bloc à jour, PASS.
- `node --check` sur le JavaScript nouveau : PASS.
- Harness DOM Node : 27/27 pas avant et après, résultat attendu et maximum 2 ; bouton absent avant, caché après avant interaction ; ouverture/fermeture + aria-expanded ; trois raccourcis réglage corrects (135, 95, 105 cm). Aucun accès au stockage local dans les deux widgets ; sauvegarde de la page hors bloc restée octet pour octet identique. PASS.
- Contrôle diff : HTML hors marqueurs byte identique ; attributs name/value/data-check/data-voix et IDs existants identiques. Les plages et données sont inchangées.
- Test réel navigateur et tactile/persistance page complète : à effectuer après déploiement. Aucun résultat de test navigateur non effectué n'est revendiqué.
