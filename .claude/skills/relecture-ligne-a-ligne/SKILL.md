---
name: relecture-ligne-a-ligne
description: Relire EN ENTIER une séquence, son QCM et ses données (ou tout un thème) pour trouver ce que les contrôles verts ne voient pas — fait ou calcul faux, corrigé qui contredit les données, deux réponses défendables, consigne impossible, image qui souffle la réponse —, en confiant la lecture à plusieurs relecteurs et en gardant la vérification, l'arbitrage et l'intégration. À utiliser quand Pascal demande de « tout corriger », avant une vague sur un thème, ou quand un audit dit « non relu ».
---

# Relire ligne à ligne, à plusieurs, sans se tromper à plusieurs

Né le 21/12/2026. Pascal : « Corrige tout ce qu'il y a jusqu'à la fusion », puis « Dégage un ou des skills de tout cela ».
Le thème 1 avait déjà eu deux audits, et tous ses contrôles étaient verts. La lecture entière (14 séquences, 195 000 mots,
671 questions) a donné 212 constats, dont une vingtaine de graves. Un contrôle mesure la forme ; seul un lecteur
refait le calcul.

Skills voisins : `question-qui-se-lit-seule` (le QCM seul), `audit-double-regard` (une séquence, élève puis inspecteur),
`relire-un-audit-externe` (vérifier un constat venu d'ailleurs — un relecteur délégué EST un auditeur externe).

## 1. Préparer

1. Réserver sur `relais`, partir de `main`, et relancer `qui_touche_quoi.py` **avant chaque étape longue** : pendant la
   lecture du thème 1, une autre session a fusionné cinq lots sur les mêmes pages, malgré la réservation.
2. Extraire le texte : `python3 _outils/extraire_texte_lecture.py <dossier>… --vers <dossier de travail>`. On lit des mots,
   pas 400 Ko de code ; les numéros de ligne restent ceux du source.
3. Mesurer d'abord : `controle_image_qui_souffle.py`, `controle_question_seule.py`, `controle_propositions_jumelles.py`.

## 2. Faire lire

Deux ou trois séquences **avec leur QCM et leurs données** par relecteur, dossiers disjoints, lecture seule. Le relecteur est
un modèle capable : l'exactitude ne se confie pas à un modèle léger (les inventaires et les comptages, si). Une séquence seule
suffit à un seul lecteur ; ne déléguer que si le volume le demande.

La consigne donnée à chacun, dans cet ordre de gravité :
1. **erreur** : refaire TOUS les calculs depuis le fichier de données ; vérifier les faits ;
2. **contradiction** entre séquence, corrigé, figure, données, QCM ;
3. **consigne impossible** : donnée absente, renvoi vers rien, durée intenable ;
4. **indice** : la question, la notion ou la figure dit la réponse ;
5. **doublon** ; 6. **fusion** avec l'atelier (skill `fusion-seance-atelier`).

Exiger, par constat : fichier et ligne, citation exacte, preuve en une phrase, gravité P1 à P3, certitude, **texte de
remplacement**. Demander d'essayer de réfuter avant d'écrire. Dire ce qu'on ne veut pas : les goûts. « Zéro constat » est une
réponse permise. Finir par « lu en entier : oui ou non ».

## 3. Ce que la lecture trouve et que rien ne mesure

| Famille | Exemple réel (thème 1, 21/12/2026) | Le geste |
|---|---|---|
| le corrigé ne vient pas des données | « 24,9 avant, 26,2 après » : aucune des deux valeurs n'est dans le CSV | rouvrir le CSV, recalculer |
| une formule qui prend des lignes en trop | la moyenne « sous la pluie » incluait les essais dans la pente | l'exécuter, comparer au résultat annoncé |
| le calcul juste est refusé | l'élève suit l'aide et trouve 676 ; la page attendait 677, tiré d'un nombre non arrondi | taper la réponse obtenue en suivant la consigne |
| le bouton contredit la règle enseignée | additionner une autonomie et une note, interdit deux pages plus haut | chercher la règle, puis ses entorses |
| une généralité fausse | « l'étape qui pèse le plus est l'utilisation » : faux pour un vélo, un téléphone | chercher le contre-exemple dans la séquence même |
| une moyenne prise pour une personne | « l'habitué met 41 s » : aucun ne met 41 s | relire la colonne, pas le résumé |
| un fait du pays oublié | le cyclone « n'existait pas » à Shenzhen, qui a des typhons | vérifier chaque comparaison de lieux |
| du droit simplifié | domaine public « sans citer l'auteur » : en France, le droit moral ne finit pas | source, ou formule prudente |
| **l'image est le corrigé** | 43 images de corrigé affichées « à lire pour répondre » | un document neutre (n°345) |
| un reste d'une autre page | « il y en a six, et chacune peut tout gâcher », sans rien à compter | lire la phrase hors contexte |
| une production annoncée, jamais demandée | « une liste d'au moins six interacteurs », aucun champ | partir du critère, chercher la consigne |
| une page à moitié vide | trois boutons d'aide sans script, une note sur 20 toujours à 0 | cliquer sur tout |

## 4. Vérifier avant de corriger

- Rejouer soi-même tous les P1 qui se calculent, et chercher une source pour les faits et le droit. Un relecteur a repris son
  propre premier rapport (un chiffre de l'Arcep mal attribué) : la correction aussi se vérifie.
- **Arbitrer avec les règles d'or sous les yeux.** Le relecteur ne les connaît pas toutes : « retire l'image » casse la n°345
  (six questions sur document au moins) ; « déplace l'échauffement en fin de séance 1 » casse la n°297. La seconde erreur a été
  faite ici, par l'orchestrateur, et rattrapée par `controle_gestes_outil.py`.
- « À vérifier » non levé : on ne touche pas, on l'écrit.

## 5. Faire appliquer, puis intégrer

- Chaque relecteur applique **son** lot : il a le contexte. Interdits à écrire noir sur blanc : `git stash`, `checkout`,
  `commit` (l'arbre est partagé), un poseur lancé sur tout le site, un bloc engendré, les voix, le journal.
- Une clé changée l'est partout : `value`, libellé, `att`, `mission_*.json`, aides, tests, `_generation`, synthèses, lexique,
  matrice. Chercher l'ancienne phrase après coup : zéro reste.
- Les textes engendrés se corrigent à la source, par **un seul** relecteur. Si le générateur, relancé sans rien changer, modifie
  déjà des pages, n'appliquer que la différence avant / après correction.
- L'orchestrateur fait ensuite, seul : sources hors dossier, incrustations, fusion de `main` (conflit par conflit, en gardant les
  deux apports), voix, index, journal.
- Comparer les tests **à `main`**, page par page : un rouge déjà là se nomme, un rouge nouveau se corrige. Jouer
  `banc_generique.mjs` sur les séquences touchées, pas seulement les contrôles statiques.

## 6. Dire vrai

Le compte des constats trouvés, appliqués, écartés avec leur raison ; ce qui n'a pas été vérifié ; ses propres erreurs. Les
durées de séance écrites sans classe sont des estimations, et la fiche le dit.
