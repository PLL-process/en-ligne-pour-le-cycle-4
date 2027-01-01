---
name: coherence-numerotation-activites
description: "Vérifier qu'un élève ne voit pas deux fois la même activité, la même question ou le même titre dans une séquence ou un TP du dépôt en-ligne-pour-le-cycle-4, en page complète et en mode mission, sans perdre une réponse gardée. À utiliser après un ajout ou un découpage d'activité, quand un compteur de mission semble faux, et à chaque révision de séquence. Contrôle : `_outils/controle_numerotation.py`."
---

# Un numéro, une activité

Proposé par la Sentinelle le 31/12/2026, relu et raccourci par Claude. S'appuie sur la clé de voûte n°391 (une question
par écran). Le journal fait foi.

**Un numéro répété n'est pas toujours une erreur.** Un écran de mission n'est pas une activité, un champ n'est pas une
question, et une question peut revenir exprès (reprise espacée, prévision puis essai).

## 1. Mesurer

```bash
python3 _outils/controle_numerotation.py <page.html>            # les signaux, en JSON
python3 _outils/controle_numerotation.py <page.html> --strict   # sortie 1 s'il en reste un
python3 _outils/tests_controle_numerotation.py                  # le banc
```

Le contrôle lit le HTML sans ouvrir la page : il donne des **signaux à juger**, jamais une correction. Seul un
identifiant répété (`ID_DOM_REPETE`) est une erreur certaine. Le 31/12/2026, sur 491 pages : cinq signaux à juger,
aucun identifiant répété.

## 2. Juger

| Ce qu'on voit | Ce qu'on fait |
|---|---|
| Deux activités différentes, même numéro, même séance | Corriger le numéro le moins cité ailleurs |
| 1, 1a, 1.1, 2 bis, ou un numéro qui repart à chaque séance | Rien : c'est une subdivision |
| Le titre de la barre de mission répété juste dessous | Masquer le titre du corps **sur cet écran**, le garder en page complète |
| « 2 sur 5 » pour une activité découpée | Rien, si l'élève comprend ce que le nombre compte |
| Même texte sur deux questions | Garder si l'étape est différente (prévoir, essayer, reprendre) ; sinon dire dans l'énoncé ce qui change |

## 3. Corriger sans rien casser

1. Changer le texte visible, **jamais** un `id`, un `name` ou une ancre : les réponses gardées par l'élève y sont liées.
2. Chercher les renvois (« reprends l'activité 2 ») dans la page, la synthèse, le QCM et l'accès rapide.
3. Une consigne écoutée change d'empreinte dès qu'un mot change : refaire sa voix dans la même PR (`voix-consignes`).
4. Page engendrée : corriger le générateur, puis régénérer.

## 4. Vérifier

Ouvrir la page en mode mission et en page complète, à 390 et 1 280 px : aller au bout, revenir en arrière, recharger,
retrouver ses réponses. Le nombre de questions et de champs est le même qu'avant. Sans navigateur, écrire « lu dans le
code, pas vu à l'écran ».

## Complément C1 proposé — un titre annonce l'action réelle (01/01/2027)

Un titre d'écran Mission s'audite **après le rendu par le moteur**, pas d'après l'activité mère ni une intuition du relecteur. Pour chaque écran, relever séance, rang, ID moteur, type de production, titre visible, contenu effectivement visible et état du bouton.

| Ce que l'élève trouve réellement | Titre qui convient |
|---|---|
| question + champ ou choix | poser/nommer la question ou la tâche |
| document à observer, sans question | « Document à lire — … » |
| seule phrase demandant de vérifier + bouton actif | « Valider l'activité : … » |
| simulateur/atelier manipulable | annoncer l'action, pas une question fictive |

Un titre qui promet un document absent est un défaut même si ordre, nombre, garde et JS sont verts. Exemple #1994, S6 écran7 : le FAST se trouve à l'écran5 ; l'écran7 dit de vérifier l'activité et porte Vérifier. « Document à lire — Le FAST du lampadaire » était faux ; « Valider l'activité : le FAST du lampadaire » correspond. Le correctif ne touche que l'intitulé de ce screen ID dans la configuration, sans nouvelle question/vidéo, sans toucher ni au texte de la consigne ni au moteur.

Recette : comparer avant/après les signatures de **tous** les écrans aux deux largeurs ; toute différence autre que les titres explicitement décidés bloque. Jouer l'écran modifié, vérifier le vrai bouton. Conserver IDs, ordre, champs, étoiles, voix, liens et sauvegardes. Une différence de titre native n'est pas une nouvelle activité. Le titre n'a pas à dévoiler la réponse.
