---
name: labo-a-hauteur-d-eleve
description: Poser, relire ou corriger un labo ou un complément facultatif ajouté à une séquence du dépôt en-ligne-pour-le-cycle-4 (simulateur, banc, maquette 3D, tableau de bord) pour qu'un élève de 5e s'en serve seul — après les activités de la séance, annoncé « facultatif » avec sa durée, peu de réglages, questions en boutons radio, unités en toutes lettres, les mots du cours, titres et dessins lisibles au téléphone, un bouton qui répond à l'écran. Contrôle `_outils/controle_labos.py`. À utiliser dès qu'une session ajoute un « labo », quand Pascal reçoit une page enrichie ailleurs et demande ce qu'on en pense, et à chaque audit d'une page qui en porte.
---

# Un labo à hauteur d'élève

Né le 19/12/2026, de l'audit du « Martinique Smart City Lab » posé sur le lampadaire (`5e_C4.1`) : huit labos justes
sur le fond, dont le banc du lot disait 71/71, et qu'un élève de 5e n'aurait pas pu utiliser. Ils étaient au-dessus du
titre de chaque séance ; trois règles d'or vertes la veille étaient passées au rouge (n°300, n°312, n°44) ; cinq volets
avaient un titre sombre sur fond sombre ; le bouton « Vérifier le diagnostic » écrivait sa réponse dans un élément
masqué ; on y lisait « P = U × I », « 240 Wh correspondent à 20 Ah », « masque 255.255.255.0 ».
**Un labo se juge en l'ouvrant comme l'élève, volets dépliés, au téléphone — pas à son banc.**

Avant d'en poser un : la page a-t-elle déjà un banc, un simulateur, un film ou un objet 3D qui montre la même chose ?
Alors on améliore celui qui existe (n°208, skill `labo-simulab`). Un labo qui double un outil de la page se signale à
Pascal au lieu de se multiplier.

## Douze questions, chacune avec sa réponse constatée

1. **Où est-il ?** Après les activités de la séance, dans un bloc « 🔬 Pour aller plus loin », replié. Jamais au-dessus
   du titre ni de la « 🔁 Reprise » (n°306, n°369). En dernière séance : dans la carte Bonus — le billet de sortie
   reste juste avant le Bonus. → `controle_labos.py`, L1.
2. **Dit-il qu'il est facultatif, et combien de temps il prend ?** Dans le titre du volet : « facultatif · environ
   10 min ». Sa durée ne s'ajoute pas aux 55 min (n°23). Une durée non mesurée en classe est une estimation : l'écrire
   au journal. → L2.
3. **Le « Mode essentiel » le masque-t-il ?** Le bloc porte la classe `approfondissement`. Un seul sens au mot
   « essentiel » : un parcours interne au labo s'appelle autrement (« Guidé »).
4. **Combien de réglages à l'ouverture ?** Quatre au plus ; le reste sous « Réglages avancés ». Avec les réglages
   visibles, la consigne doit pouvoir être menée au bout (au lampadaire, sans « batterie à minuit », aucun essai ne
   faisait manquer d'énergie).
5. **La consigne est-elle une suite de gestes ?** « 1. Règle… 2. Prévois… 3. Clique… 4. Change un seul réglage. » Une
   ligne par geste, la prévision avant l'essai (n°374).
6. **Les questions sont-elles des boutons radio ?** Une question à choix n'est jamais une liste déroulante (n°300) ;
   le gabarit `.choix-radios` se lit comme un menu par les scripts (`value`, `change`). Un réglage de simulateur reste
   une liste, marquée `data-interface="reglage"`. La bonne réponse n'est pas toujours la première (n°360).
7. **Les unités sont-elles écrites ?** « en watts (W) », « en wattheures (Wh) », « en lux (lx) », dans le libellé et
   dans le résultat (n°312). Aucun sigle sans son nom (n°44) : un sigle qu'il faudrait expliquer pour une seule phrase
   se retire avec la phrase.
8. **Sont-ce les mots du cours ?** Compter dans la page avant d'écrire : le lampadaire dit « LED » 83 fois, le labo
   disait « DEL ». Pas de mot d'atelier (« injecter une cause », « source de référence », « rendement », « homologation »).
9. **À qui parlent les mises en garde ?** « Ces nombres sont inventés pour comparer : ce ne sont pas de vraies
   mesures. » suffit. Les limites du modèle vont au journal et à la fiche du professeur, pas sous les yeux de l'élève.
10. **Se lit-il, déplié, au téléphone ?** Contraste d'au moins 4,5 pour tout texte d'un volet ; textes des dessins d'au
    moins 13 px à 390 px (compter les marges emboîtées : une carte, un volet, un volet dans le volet laissent 270 px) ;
    un tableau défile dans son cadre. → `node _outils/controle_page_ouverte.mjs <page> --axe` (n°361 : il ouvre les
    volets ; il existait, il n'avait pas été lancé), et le banc du lot pour les dessins.
11. **Le bouton répond-il à l'écran ?** Cliquer, et regarder. La classe `.feedback` des séquences est masquée tant
    qu'elle n'a pas `.show` : un message écrit dedans par `textContent` ne s'affiche jamais.
    → `controle_labos.py --navigateur`, L3.
12. **Montre-t-il ce dont il parle ?** Un banc fait de sept champs et d'une phrase ne montre rien (n°380) : un petit
    dessin qui suit les réglages. Une chaîne d'énergie ne se réécrit pas en ligne de texte fléchée (n°310) : le labo
    renvoie au schéma de l'activité.

## La recette d'une reprise

1. `python3 _outils/controle_labos.py <page> --navigateur`, `node _outils/controle_page_ouverte.mjs <page> --axe`, puis
   `verif_regles_audit.py`, `controle_unites.py`, `controle_sigles_expliques.py` : noter ce qui était vert avant le labo
   (`git worktree` sur le commit d'avant) — ce que le labo a fait passer au rouge est à lui, le reste est au gabarit.
2. Ouvrir la page à 390 px, déplier chaque volet, cliquer chaque bouton : capturer, **regarder** les captures.
3. Déplacer les blocs, puis réécrire les textes ; garder les identifiants que lisent les scripts.
4. Remplacer les couleurs écrites en dur par les variables de la page (`--panel`, `--text`, `--ok`, `--warn`…) et les
   boutons nus par `class="btn small"` (n°381) : le contraste suit le thème.
5. Écrire le banc du lot **qui joue les labos** (modèle : `5e_C4.1/tests_smart_city_lab.py`, 35 cas, la page ou le
   fichier autonome en argument). Il dit ce qu'il ne voit pas.
6. Rejouer le banc d'origine du lot : il garde ses exigences (au lampadaire : « billet de sortie · juste avant le Bonus »).
7. Journal : ce qui a changé, ce qui reste à décider par Pascal (labos qui doublent un outil), ce qui n'est pas vérifié.

## Ce qu'on ne fait pas

- **Croire le banc du lot** : il vérifie ce qu'on lui a demandé. 71/71 n'ouvrait aucun volet.
- **Ajouter un deuxième système** à côté de ceux de la page : un autre « mode », une autre sauvegarde, une autre vue 3D.
- **Simplifier le modèle pour simplifier le texte** : on change les mots, les libellés, le nombre de réglages visibles ;
  les calculs, eux, ne bougent pas sans leur propre vérification.
- **Mesurer un volet fermé** : un contrôle qui lit la page telle qu'elle s'ouvre ne voit pas un volet. On ouvre.

## Pièges mesurés le 19/12/2026

| Piège | Remède |
|---|---|
| `.sc-lab{overflow-wrap:anywhere}` coupe les mots d'un tableau lettre par lettre à 390 px | `table{overflow-wrap:normal;white-space:nowrap}` dans un cadre `overflow:auto` |
| Un `<summary>` fait 25 px de haut | `min-height:44px` : c'est une commande |
| Un champ sans `type` (ou `type="search"`) reste blanc sur le thème sombre | lui donner le style des champs de la page |
| L'épinglé du contexte (n°375) recopie la consigne et son dessin, en plus petit | mesurer le dessin du labo, pas sa copie (`.epingle`, `[inert]`) |
| Le banc pose un état de départ par un script d'initialisation qui lit `localStorage` | le poser dans la page, puis recharger : sinon le stockage se vide une fois sur cinq dans Chromium |
| Une source citée ne dit pas ce que la phrase affirme | relire la source ; écrire ce qu'elle dit, à la page citée |
