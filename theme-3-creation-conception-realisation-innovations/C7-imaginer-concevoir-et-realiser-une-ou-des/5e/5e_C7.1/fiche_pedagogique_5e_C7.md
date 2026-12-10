# Fiche pédagogique — 5e mini-projet objet scolaire

**Codes** : 5e_C7 (principal) · 5e_C8 · 5e_C9 (mutualisés)  
**Ancrage** : New York — indicateur de place (hall)  
**Durée** : 6 × 55 min  
**Socle** : D2 · D3 · D4 · D5

## Intention
Chaîne C7→C8→C9 accessible en 5e.

## Versions B/C
B simulation · C papier.

La version 🅰 (maquette TBT) a été **retirée le 05/10/2026** : l'éditeur Python ne pilote aucune carte. Elle pourra revenir avec la future version carte réelle, en interface Arduino (voir `JOURNAL_DES_DECISIONS.md`).

## Sécurité
Très basse tension uniquement.

## Harmonisation du 26 août 2026

Dispositifs communs du dépôt installés — billet d'entrée hors progression, mode essentiel,
tableau de bord des six activités, versions étayées, durées à la convention, sélecteur de
parcours 🅱/🅲 réellement agissant, barre de progression reliée aux validations.
Contrôle mécanisé : **quatre manquements → zéro**. Suite committée : **37 tests, tous verts**
(`node tests_5e_C7.mjs .`).

**Le QCM avait ses 24 bonnes réponses toutes en position B** : cliquer la deuxième
proposition à chaque question donnait 24/24 sans rien savoir. Elles sont redistribuées sur
les quatre positions (outil `repartir_qcm.mjs`, dans `4e/4e_C7.1/`). Le QCM reste de la
génération ancienne — 24 questions, sans réfutation par distracteur : la mise à niveau au
standard des lots C9 n'est pas faite, et c'est dit plutôt que sous-entendu.

## Découpage en séances à onglets (04/11/2026, vague n°311, sur le modèle du pilote 4e_C8.1)

La page était d'un seul tenant. Elle a maintenant trois séances à onglets ; les blocs ont été déplacés, pas réécrits.

| Séance | Question directrice | Contenu | Temps |
|---|---|---|---|
| 1 — Faire, puis imaginer | Comment un voyant peut-il savoir qu'une case est occupée, et quelles solutions imaginer pour le construire ? | Ouverture (situation, problématique, idée de départ, billet, contrat, deux façons), activité 0 (simulateur de place), activité 1 (suivre le planning fourni A–G : tâche du jour, retard qui décale, marge ; deux solutions, choix) | ouverture + 10 + 30 min |
| 2 — Valider, puis programmer | Le voyant fait-il ce qu'on attend, et comment écrire la règle qui le commande ? | Activité 2 (grille de validation), les quatre gestes de Vittascience, activité 3 (algorigramme, puis programme) | 25 + 30 min |
| 3 — Refaire, conclure | La même règle SI marche-t-elle sur un autre objet ? | Réinvestissement (casier de bibliothèque), synthèse, Bonus (un corrigé replié par défi), bilan (retour à l'idée de départ, « Comment j'ai travaillé », « Je me positionne » sur 5e_C7.1, C8.3 et C9.3 aux quatre niveaux du livret), TP « Le dé », atelier de planification, renvoi au QCM | 15 min + clôture |

Dès la séance 2, l'ouverture est repliée dans le volet « 📖 Rappel » (règle d'or n°311). Restent dehors, parce qu'ils servent à
chaque séance : la mission, l'identité, la barre d'outils, le sélecteur de parcours et ses deux notes, la progression et
« 🗺 Où j'en suis ». Le simulateur de place sert aux séances 1 et 2 (activités 0 et 2) : un seul exemplaire, que la page range
dans la séance ouverte, sous son en-tête. Sans JavaScript, les trois séances s'affichent à la suite.

## Le billet de sortie et les questions sur document (27/11/2026, n°330 et n°345)

**Le billet de sortie** ferme la séance 3, juste avant le Bonus : environ 5 minutes, seul et sans aide, sur un objet
que la séquence n'a pas étudié — le range-vélos du collège, dix places, qu'on voudrait voir libres de loin. Deux
réponses écrites, chacune avec sa version étayée ; aucun bouton. Ce qu'on y regarde :
- **question 1 (5e_C7.1)** : deux solutions qui détectent autrement (pas deux couleurs de la même), et un choix
  justifié par un critère nommé — solidité, prix, simplicité, entretien — et non par un goût ;
- **question 2 (5e_C9.3 et 5e_C8.3)** : une condition et ses deux chemins (ALORS, SINON), puis un test dont l'attendu
  est écrit avant d'essayer (dix places occupées → rouge ; une place libérée → vert).

**Le QCM se lit sur des documents** : sept questions sur trente s'appuient sur une image. Deux documents neufs, dessinés
pour le téléphone et LUS dans la séquence par `documents_qcm.py` — le relevé de M. Alvarez (q2) et le planning de
l'équipe (q7, qui fait lire ce qu'un retard décale). Ce planning est celui de l'activité 1a et de l'atelier de
planification, lu dans `atelier-planification/_corrige_calcule.json` (audit du 10/12/2026 : la séquence en avait un
autre, de quatre tâches en minutes) ; la chaîne et l'algorigramme servent aussi aux q18 et q24.


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 et 3 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- Séance 2 : l'activité 2 (valider) passe de 25 à 22 minutes ; la séance 3 garde la place des 3 minutes. Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
