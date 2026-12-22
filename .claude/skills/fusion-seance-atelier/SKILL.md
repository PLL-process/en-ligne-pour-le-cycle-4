---
name: fusion-seance-atelier
description: Relier une séance et un atelier (ou un TP) pour en faire un seul parcours — l'atelier répond à la question de la séance, parle les mêmes mots, et son résultat ressert — sans fabriquer un document unique ni ajouter un atelier inutile. À utiliser quand Pascal demande de « fusionner » séquences et TP, quand une séquence ne lie aucun atelier, ou quand un atelier incrusté n'est jamais réutilisé.
---

# Fusionner une séance et un atelier

Né le 21/12/2026 : Pascal demande de fusionner les séquences et les TP du thème 1. Mesure faite, le lien existait presque
partout ; ce qui manquait était **la phrase qui le rend utile**. Décision (carte blanche) : les pages restent, l'atelier est une
étape de la séance. Ni document unique, ni page recopiée.

## 1. Cinq questions, par couple séance / atelier

1. **Où** est-il proposé : avant la question, au moment où elle se pose, ou en fin de page ?
2. **Répond-il à la question de la séance**, ou travaille-t-il un autre code ? (Un autre objet est permis ; un autre objectif se dit.)
3. **Mêmes mots ?** Une notion a une seule définition sur la page. Vu : « une donnée est une information » dans l'atelier, le
   contraire dans la séquence.
4. **Son résultat ressert-il ?** C'est le défaut le plus fréquent : l'élève fait une bête à cornes, puis plus rien n'en parle.
5. **Combien de temps ?** La durée dite dans la page est celle de la fiche (« un quart d'heure » pour 19 minutes).

## 2. Le geste, du plus léger au plus lourd

| Constat | Geste |
|---|---|
| tout va, mais rien ne le relie | **une phrase de liaison** au début de l'activité suivante : « Rappelle-toi la bête à cornes. Le but ne suffit pas pour choisir : il faut des exigences chiffrées. » |
| les mots diffèrent | nommer les deux une fois : « Ici, les familles sont : passive, active, organisationnelle. » |
| l'atelier prolonge sans être nécessaire | un **lien facultatif**, une phrase, vers l'atelier commun (pas vers la page d'accueil du code) |
| l'atelier est nécessaire et tient dans la séance | incrustation engendrée (`ateliers-representations/_generation/incrustations_table.py`) |
| rien n'est utile | **ne rien ajouter**, et l'écrire. La cybersécurité (4e_C1.4) et la mesure de l'air (5e_C1.1) n'ont besoin d'aucun atelier |

Une phrase de liaison ne donne pas la réponse de la question qui suit (vu : « FC, résister à la pluie », juste avant la question).

## 3. Pièges

- **Une correction d'atelier qui vide la séance** : elle citait « climatiseur, ventilation, store… » avant que l'élève cherche
  sa liste de solutions.
- **Deux textes voisins qui se contredisent**, l'un écrit dans la page, l'autre engendré : « le besoin n'a pas bougé », « le besoin
  avait changé ». Corriger la source engendrée, puis relire les deux à la suite.
- **Une numérotation de l'atelier citée dans la séance** : citer le titre de l'exercice et viser son ancre ; le numéro affiché
  change selon le niveau.
- **Des marqueurs `:debut` / `:fin` mal placés** : `incrustations.py` remplace tout ce qui est entre eux. Vérifier que le marqueur
  de début touche sa section avant de relancer.
- `incrustations.py` nu réécrit des pages même sans correction (24 le 21/12/2026) : n'appliquer que la différence.

## 4. Vérifier

`banc_generique.mjs` sur la séquence (l'incrustation se joue en mission), le vérificateur de l'activité (l'atelier exigé ou non
pour valider, comme la page l'annonce), les liens, puis la fiche pédagogique : code, durée, place de l'atelier.
