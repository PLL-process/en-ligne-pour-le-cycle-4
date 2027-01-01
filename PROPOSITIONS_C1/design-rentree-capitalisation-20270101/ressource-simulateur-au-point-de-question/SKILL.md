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

## Complément C1 proposé — vérification de la contiguïté réelle (01/01/2027)

Une question n'est pas « au point de réponse » parce que le titre existe plus haut dans le DOM. **Jouer chaque écran dans le navigateur, au téléphone et à l'ordinateur.** La question est lisible immédiatement au-dessus des choix quand l'élève arrive sur eux, même si une ressource longue s'intercale. Garder la légende native dès que la copie du haut et les réponses ne tiennent pas ensemble dans la zone utile entre les barres. Ne pas supprimer l'association sémantique du fieldset et de sa légende. Une copie éventuelle ne crée pas une deuxième question ni une annonce redondante au lecteur d'écran ; distinguer la preuve visuelle du test d'accessibilité.

- Mesurer sur le rendu : `G1 = top(première option) - bottom(question réellement visible au voisinage des choix)`. Utiliser les rectangles après mise en page, pas les positions HTML. Mesurer aussi la hauteur utile (pied haut moins barre haute). Un écart hors écran est bloquant ; un écart dégradé par rapport à la source se justifie ou se corrige. Viser un blanc de 8–40 px selon le gabarit, **pas une norme absolue**. Les données utiles passent avant la réduction de hauteur. Pour une question à capture rapprochée, viser au moins le premier choix entièrement visible, sans réduire la capture au point de la rendre illisible.
- **Première vue utile** : commencer par l'image entière avec crédit conservé, puis « Agrandir pour lire » et « Vue entière ». Si le document est trop haut/petit, régler par question la position initiale sur la partie nécessaire à l'observation (pas sur une zone vide, ni un autre appareil). Vérifier que le cadrage ne donne pas la réponse par surlignage/annotation ; toute l'image reste accessible, défilement/zoom contrôlés, commandes nommées. Une capture authentique n'est pas refaite ni retouchée pour l'effet.
- Ressources obligatoires ouvertes ou présentes ; replier seulement le rappel non indispensable. Après erreur un seul accès explicite au rappel ; en reprise de mémoire, aucune aide nouvelle. Crédit, provenance et lien d'origine restent accessibles, même déplacés sous les choix. Une image strictement identique peut être masquée en double, sans perdre sa légende ni le fichier.
- Après ouverture, fermeture, pan, changement d'écran, rotation et retour page complète : remettre les nœuds à leur emplacement natif, recalculer la visibilité. Le vrai outil, ses identifiants, ses commandes et son état restent uniques.

**Régression réelle à retenir** (réseau #1992) : légende masquée, copie trop haute, G1 764–7091 px sur 20 écrans à 390 ; premier choix des captures à 845 px, pied 771. V2 : G1 8–41/13–51 px (390/1280), premiers choix ciblés sous le pied, 57/57 écrans. Serre #1993 : le coin gauche du ping serveur incitait à la mauvaise lecture pour le capteur ; première vue utile puis image entière rétablies. Ce ne sont pas des seuils universels ni une mesure en classe.

Avant livraison : tableau G1 et G2 (voir `validations-qui-disent-vrai`), captures du premier affichage des questions à document aux deux tailles, essai erreur/correction, reprise, rotation. Un zéro débordement global ne prouve pas qu'un élève voit le contexte.
