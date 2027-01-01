---
name: ressource-simulateur-au-point-de-question
description: "Mettre au même endroit que la question le document, le fichier de départ et le vrai simulateur dont l'élève a besoin (Scratch, Packet Tracer, Vittascience, tableur, CAO, banc de la page), sans copie du simulateur ni perte du travail. À utiliser quand l'élève doit remonter, changer d'onglet, chercher un fichier ou recommencer son projet pour répondre, et à chaque révision d'une page qui fait manipuler."
---

# La ressource et le vrai outil, là où l'on répond

Demande de Pascal du 29/12/2026. Première version de la Sentinelle (C1), harmonisée par Claude (C2, C3) le 31/12/2026.
Applique ensemble la n°331 et la n°375 (le contexte sous les yeux), la n°385 (l'algorigramme là où la consigne se lit) et
la n°394 (le bon accès au premier geste). Aucun numéro nouveau.

## La règle

Sur l'écran où il répond, l'élève a la consigne, les données et, s'il doit manipuler, **le vrai outil**. Il répond sans
chercher, sans ressaisir, sans perdre son essai. Et rien de ce qu'on rapproche ne donne la réponse (n°341).

| L'élève doit… | Il trouve sur le même écran |
|---|---|
| lire, comparer | le document exact, avec ses unités |
| compléter | la représentation à trous |
| produire de mémoire | les données de départ et une zone vide, sans modèle résolu |
| essayer | le simulateur, ses commandes, son état en cours |
| programmer | le projet de départ `.sb3`, `.py` ou `.pkt`, à ouvrir au premier geste |

## Trois interdits

1. **Pas de faux simulateur.** Une capture, un film ou un bouton qui rejoue toujours la même chose se regarde ; il ne
   remplace pas un essai. L'image de blocs n'est pas Scratch.
2. **Pas de simulateur en double.** Une page garde un seul exemplaire et un seul état. On déplace l'existant dans le bloc
   de la question ; on ne le recopie pas (identifiants doublés, résultats qui divergent, sauvegarde cassée).
3. **Pas d'outil inaccessible présenté comme intégré.** Un logiciel qui ne tourne pas dans la page a son lien exact, son
   fichier de départ et la version sans matériel (🅱 ou 🅲). Rappel de Pascal : jamais Packet Tracer à la maison.

## La méthode

1. `node _outils/controle_contexte_fenetre.mjs <dossier>` : les questions dont le contexte sort de la fenêtre.
2. Pour chacune : de quoi l'élève a-t-il vraiment besoin ? Rien si elle se suffit : on n'ajoute pas de panneau.
3. Rapprocher par le geste le plus léger : le rappel « 📌 Le cas, sous tes yeux », puis le document redit, puis
   l'épinglé, puis le simulateur déplacé (`question-qui-se-lit-seule`, § 4 bis).
4. En mode mission, le document indispensable est ouvert, pas replié.
5. Ordre à l'écran : question, document ou outil, réponse, vérification.

**Près ne veut pas dire collé.** Beege et ses collègues (2019, deux essais avec 98 et 85 étudiants) trouvent la distance
**moyenne** entre texte et image meilleure que le texte plaqué sur l'image. Garder un blanc net autour du document et de
la question. Ce sont des étudiants, pas des collégiens : à regarder en classe. Source : doi.org/10.3389/feduc.2019.00086.

## La preuve, page ouverte

- Régler, répondre, changer d'écran, passer en page complète, revenir, recharger : réglages, réponses et validations sont là.
- Deux réglages opposés donnent deux résultats différents ; un cas limite est juste.
- 390 px sans défilement horizontal, clavier compris ; réseau coupé (`site-hors-ligne`).
- Le fichier de départ s'ouvre dans le vrai logiciel. Sinon, le rapport dit « non ouvert dans le logiciel ».

## La question se voit au moment de répondre (01/01/2027)

Une question placée en haut d'une longue activité n'est pas « au point de réponse ». Le 01/01/2027, une copie de la
question posée en tête et sa légende masquée laissaient l'élève devant quatre réponses sans question, sur 20 écrans.

- **Écart question / première réponse**, mesuré dans le navigateur à 390 × 844 et 1 280 × 900, écran par écran : 8 à 40 px
  visés. Au-delà de la hauteur visible entre les deux barres, c'est bloquant. La légende native ne se masque que si la
  question du haut et toutes les réponses tiennent ensemble à l'écran.
- **Première vue utile.** L'image entière d'abord, avec « Agrandir pour lire ». Trop haute pour se lire : ouvrir le cadre
  sur la partie que la question demande d'observer. Un cadre ouvert sur un autre appareil pousse vers la mauvaise
  réponse ; ouvert sur une zone vide, il ne sert à rien. Ne rien surligner : ce serait un indice.
- Ce qui n'aide pas à répondre (crédit, provenance, lien) passe sous les réponses, jamais hors de l'écran de la question.
- Une donnée nécessaire ne se replie pas. Un seul accès au rappel, mis en évidence après une erreur ; aucun en reprise de
  mémoire.
- Refaire la mesure après avoir masqué et rouvert la ressource, et tourné l'écran. Le retour après « Vérifier » se
  mesure aussi : `validations-qui-disent-vrai` § 3 ter.
