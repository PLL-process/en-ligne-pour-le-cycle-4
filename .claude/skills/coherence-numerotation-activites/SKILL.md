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

## 3 bis. Le titre dit ce que l'élève trouve (01/01/2027)

Un titre d'écran se juge sur l'écran **affiché**, pas sur l'activité dont il vient ni sur la demande d'un relecteur.

| Ce qui est à l'écran | Titre |
|---|---|
| une question et sa réponse | la question ou la tâche |
| un document, sans question | « Document à lire : … » |
| une phrase et le bouton « Vérifier » | « Valider l'activité : … » |
| un simulateur | l'action à faire |

Le 01/01/2027, « Document à lire » avait été demandé pour un écran sans aucun document. Après une retouche, comparer les
titres de **tous** les écrans avant et après : seuls changent ceux qu'on a décidé de changer.

## 4. Vérifier

Ouvrir la page en mode mission et en page complète, à 390 et 1 280 px : aller au bout, revenir en arrière, recharger,
retrouver ses réponses. Le nombre de questions et de champs est le même qu'avant. Sans navigateur, écrire « lu dans le
code, pas vu à l'écran ».
