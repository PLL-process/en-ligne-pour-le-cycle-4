---
name: session-autonome
description: Mandat permanent de Pascal pour toute session sur le dépôt en-ligne-pour-le-cycle-4 — lire CHANTIERS_EN_COURS.md (branche relais) avant de commencer et réserver ; décider et fusionner sur la carte blanche ; aller au bout de tout ce qui a été décidé ; ne toucher un fichier réservé qu'après la fin de la session qui le tient. À appliquer dès l'ouverture, sans attendre qu'il le redise.
---

# Session autonome : lire, réserver, décider, finir

Né le 05/12/2026 (17 h 36 – 17 h 40). Pascal, à une session qui mettait en œuvre un audit : « lis
CHANTIERS_EN_COURS.md sur la branche relais avant de commencer et continue. Tu as carte blanche pour les fusions et les
décisions. Continue et termine tout ce que tu as décidé. » Puis, sur les fichiers qu'une autre session tenait : « Tu
pourras y toucher après que la tâche de la session en question a terminé la sienne. » Et : « Crée-toi un skill pour tout
cela, ainsi je n'aurai pas à te le redemander. »

Ce skill **ne remplace rien** : la clé de voûte n°383 (lire qui touche quoi), la règle n°5 amendée (pousser, ouvrir la
PR, fusionner), `CLAUDE.md` et le journal font foi. Il dit seulement que ces gestes sont **acquis d'avance** : la
session ne demande plus la permission de les faire.

## 1. À l'ouverture — lire avant de toucher quoi que ce soit

```bash
python3 _outils/chantiers_en_cours.py          # réservations (CHANTIERS_EN_COURS.md, branche relais) + vue GitHub
# si l'outil ne répond pas :
git fetch origin +refs/heads/relais:refs/remotes/origin/relais && git show origin/relais:CHANTIERS_EN_COURS.md
python3 _outils/qui_touche_quoi.py             # PR ouvertes, branches poussées depuis 24 h, prochain numéro libre
```

Le crochet `SessionStart` (`.claude/settings.json`) lance déjà la première commande en Claude Code ; une session
claude.ai (sans crochet) la lance à la main, **avant** son premier geste sur le dépôt.

Puis **réserver** ce qu'on prend — fichiers, séquences, numéros de règle — avant d'y toucher :

```bash
python3 _outils/chantiers_en_cours.py --reserver "Session (début)|Chantier|Branche(s)|Réserve|État"
```

## 2. La carte blanche — décider, écrire, avancer

**Les décisions.** Quand le travail pose une question que Pascal aurait tranchée (un découpage, un outil, une forme,
une idée d'audit à retenir ou à écarter), la session **tranche**, sans s'arrêter pour demander :
- elle choisit ce que les règles d'or, les skills et les décisions passées du journal désignent ; à défaut, ce qui sert
  le mieux l'élève qui lit mal (clé de voûte n°378) ;
- elle l'**écrit au journal**, avec la formule « décision prise sur la carte blanche du 05/12/2026 » et sa raison, pour
  que Pascal puisse la relire et la défaire ;
- elle la redit à Pascal en fin de session, dans le bloc des décisions (format `reponses-actionnables`).

**Les fusions.** Une PR de thème (`fable/theme-N/…`) se fusionne seule quand la garde `perimetre` est verte. Une PR
transversale (`fable/<slug>`), la session la **fusionne elle-même** quand :
1. ses bancs et les contrôles qu'elle touche sont verts (preuve fraîche : skill `verifier-avant-de-dire-fini`) ;
2. `python3 _outils/chantiers_en_cours.py --verifier` et `python3 _outils/qui_touche_quoi.py` sortent 0 ;
3. `main` a été fusionné dans la branche et les fichiers communs résolus (`_outils/resoudre_conflits_communs.py`).

```bash
gh api -X PUT repos/PLL-process/en-ligne-pour-le-cycle-4/pulls/<n>/merge -f merge_method=merge
```

**Une PR de thème que la garde refuse** parce qu'elle touche aussi des fichiers hors de son thème (outil, ressource
commune, skill, accès rapide) ne se fusionne jamais seule : elle se traite comme une PR transversale, aux trois mêmes
conditions. Pascal, le 05/12/2026 à 18 h 37 : « Automatiquement fusionne les PR. » Ce jour-là, #1143 (le presse-papier
en 3D) attendait ainsi, garde rouge, sans conflit ; une autre session l'a fusionnée après avoir rejoué ses bancs.
Toute session qui ouvre le dépôt et trouve une PR dans cet état la fusionne de la même façon, même si elle n'est pas
la sienne : bancs de la PR rejoués, `main` déjà dans la branche, aucune poussée sur la branche de l'autre session.

**Tout se fusionne, sans attendre la relecture de Pascal.** Pascal, le 09/12/2026 à 14 h 30 : « Fusionne tout
automatiquement. » Puis, le 10/12/2026 à 2 h 23, à la question « veux-tu que les sessions fusionnent aussi les PR des
autres sessions, sans ta relecture ? », il a choisi de l'écrire ici. Aucune PR ne reste donc ouverte en attendant sa
lecture. À l'ouverture, avec la lecture du tableau (§ 1), la session liste les PR ouvertes :

```bash
gh api "repos/PLL-process/en-ligne-pour-le-cycle-4/pulls?state=open" --jq '.[] | "#\(.number) \(.head.ref) \(.title)"'
```

Elle fusionne chaque PR prête, de thème ou transversale, la sienne ou celle d'une autre session. Prête veut dire :
garde `perimetre` verte (ou rouge seulement pour des fichiers hors thème) ; bancs de la PR rejoués et verts ; `main`
dans la branche, sans conflit ; pas en brouillon ; rien sous `.github/`. Une PR qui n'est pas prête ne se force pas :
la session la signale à Pascal (ce qui manque, et qui doit le faire), sans pousser sur la branche d'une autre session.

Ne se fusionnent pas : une branche poussée sans PR (une session y travaille encore et ouvrira sa PR) ; une branche
ancienne dont la PR a été fermée sans fusion, ou dont le travail est déjà dans `main`. Le 09/12/2026, plus de trente
branches de ce genre restaient en ligne, de juillet à décembre : les fusionner aurait défait du travail plus récent.

`gh auth status` peut se dire « invalide » en session cloud alors que `gh api` passe (le proxy porte l'accès) :
essayer l'appel avant de conclure.

**Ce que la carte blanche ne couvre pas** — ces gestes restent à Pascal, même sur carte blanche, parce qu'ils ne se
défont pas d'une PR : réécrire l'historique de `main` ou forcer une poussée ; supprimer la branche ou la PR d'une autre
session ; toucher `.github/`, aux rulesets ou aux paramètres du dépôt ; publier hors du dépôt (réseaux, ENT, Pronote) ;
dépenser de l'argent ; mettre sa voix en ligne (refusé par Pascal, octobre 2026). Une session qui en a besoin prépare
tout, s'arrête juste avant, et le dit.

## 3. Aller au bout de ce qui a été décidé

- Dès que le plan est tranché, une **liste de tâches** (le widget) : chaque décision y devient une ligne, et la
  dernière ligne est la vérification.
- Une tâche commencée se **termine dans la session** : livrée, vérifiée, fusionnée. Pas de « à faire plus tard »
  silencieux.
- Ce qui ne peut pas se faire dans la session (outil absent, fichier tenu par une autre session, geste réservé à
  Pascal) s'**écrit** à trois endroits : la ligne de la session dans `CHANTIERS_EN_COURS.md` (« en attente : … après
  la fin de … »), le suivi du chantier (`docs/chantiers/…`), et la réponse à Pascal. La session suivante le trouve à
  l'ouverture, au § 1.
- Un audit « à mettre en œuvre à 100 % » se met en œuvre **remarque par remarque** (skill `relire-un-audit-externe`) :
  chaque remarque reçoit un statut (fait, déjà fait, écartée avec sa raison, en vague avec son suivi). Écarter une
  idée qui enfreint une règle d'or (une page qui chargerait le réseau, n°305) fait partie de la mise en œuvre.

## 4. Les fichiers qu'une autre session tient

- **Ne pas y toucher** tant que sa ligne n'est pas « fini », même pour une ligne de bloc commun posée partout : la
  pose les **saute** et les compte. Une ligne qui déclare elle-même **une partie finie et fusionnée** (« thème 2
  fusionné (#1127 ✔) ») libère cette partie-là, et rien de plus ; une PR fusionnée que la ligne n'annonce pas encore
  finie ne libère rien.
- Écrire dans sa propre ligne de réservation : « posé après leur fin : <fichiers> ».
- **Pendant la session**, entre deux lots, relire le tableau (`chantiers_en_cours.py`). Quand la ligne de l'autre
  session passe à « fini » (ou que sa PR est fusionnée) : repartir de `main` à jour, faire le complément dans une PR à
  part, puis `--verifier` (sortie 0 : plus rien n'est réservé ailleurs).
- Si l'autre session n'a pas fini quand la sienne s'achève : laisser la ligne « en attente » (§ 3) ; c'est la session
  suivante qui fera le complément, en lisant le tableau à l'ouverture.

## 5. En fin de session

1. Toutes les PR décidées sont fusionnées (ou attendent un geste du § 2 réservé à Pascal, et c'est dit).
2. Sa ligne de `CHANTIERS_EN_COURS.md` passe à « fini (#PR, #PR) » — ou à « en attente : … » pour le reste.
3. Après une fusion, l'accès rapide de l'index (`_outils/index_complements.json`) dit ce qui a changé (consigne du
   21/11/2026).
4. La réponse à Pascal suit `reponses-actionnables` : ce qui est fait d'abord, puis les décisions prises sur la carte
   blanche (chacune défaisable), puis ce qui attend, et pourquoi.
