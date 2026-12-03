# Fiche pédagogique / inspection — La patère du hall : éprouver un matériau (5e_C8.2)

## Identification

| Champ | Valeur |
|---|---|
| Niveau | 5e (programme 2024, applicable rentrée 2026-2027) |
| Code principal | **5e_C8.2** — *Mettre en œuvre un protocole de test fourni pour valider la tenue mécanique d'un matériau.* |
| Code d'appui | 5e_C3.1 — *Identifier les caractéristiques à prendre en compte dans le choix d'un OST.* |
| Thème | Thème 3 — Création, conception, réalisation, innovations : des objets à concevoir et à réaliser |
| Socle | D1.3 · D4 · D5 |
| Objet-fil | Le hall du collège — suite directe du **mini-projet d'indicateur de rangement** (5e_C7.1) |
| Durée | **2 séances de 55 min** (110 min) · **85 min d'activités en classe** (5 + 15 + 25, puis 20 + 15 + 5), le réinvestissement (environ 15 min) à la maison |
| Versions | 🅰 le vrai laboratoire (application à installer) · 🅱 le banc de cette page · 🅲 sans écran |
| Dépendances | **aucune** — le banc d'essai est dans la page, hors ligne, sans compte |

## Place dans la spirale C8

| | simuler (C8.1) | **éprouver (C8.2)** | comportement (C8.3) |
|---|---|---|---|
| 5e | utiliser une simulation fournie | **mettre en œuvre un protocole fourni ← ce lot** | vérifier en suivant un protocole |
| 4e | paramétrer une simulation | proposer un protocole *(lot 4e_C8.1)* | proposer, sur l'objet entier |
| 3e | mettre en œuvre une simulation | *proposer un protocole de tenue mécanique — **reste à créer*** | *(porté par la station, 3e_C9.2)* |

Ce lot est la **première marche** de la colonne du milieu. La dernière — `3e_C8.2` — est le seul
code C8 encore réellement absent du dépôt.

## Situation, problématique, verbe

- **Situation** : trois patères du hall ont cédé, toujours de la même façon — un sac trempé,
  accroché d'un coup sec. Le gestionnaire veut les remplacer, mais refuse de choisir au feeling :
  « Vous avez un laboratoire. Je veux un chiffre. »
- **Problématique** : *Comment savoir, avant de fabriquer, si un matériau tiendra la charge ?*
- **Le verbe est « mettre en œuvre », pas « inventer ».** Le protocole est fourni et il est juste.
  Ce qui s'évalue, c'est l'exécution fidèle. Proposer le protocole est le travail de 3ᵉ ; analyser
  les écarts, celui de 4ᵉ.

## Déroulé

| # | Activité | Durée | Production | Verrou |
|---|---|---|---|---|
| 0 | FAIRE d'abord : casser deux éprouvettes | 5 min | 2 réponses | **2 ruptures au banc** |
| 1 | Lire le protocole AVANT d'y toucher | 15 min | 4 réponses + 1 phrase | — |
| 2 | Mettre en œuvre : les cinq relevés | 25 min | 5 charges relevées | **5 ruptures au banc** |
| 3 | Décider, et le justifier | 20 min | 3 réponses + recommandation chiffrée | — |
| 4 | Ce que l'essai ne dit pas | 15 min | 5 associations | — |
| — | REFAIRE — l'étagère du CDI, **à la maison** | 15 min | 3 lignes de protocole | — |
| — | Billet de sortie — le fil du pot de fleurs, seul | 5 min | 2 réponses écrites | — |

**Le vérificateur de l'activité 2 compare les cinq relevés aux vraies valeurs du banc** : un
chiffre recopié sur le voisin est refusé, et un chiffre inventé aussi. C'est le cœur du code —
en C8.2 on évalue la mise en œuvre, pas le nombre.

## Le banc d'essai

Original, écrit pour ce lot, en SVG et JavaScript : aucune dépendance, aucun compte, fonctionne
hors ligne. Cinq matériaux, éprouvette identique de 2 × 5 mm, charge par paliers de 10 ou 50 kg,
l'éprouvette s'allonge puis casse.

| Matériau | Charge de rupture | Ce que l'essai ne voit pas |
|---|---|---|
| Bois (pin) | 41 kg | un nœud, et la pièce casse bien plus tôt |
| PLA imprimé en 3D | 51 kg | en travers des couches, moins de la moitié |
| PVC rigide | 53 kg | il flue sous charge permanente |
| Aluminium | 194 kg | il se raye et se plie définitivement |
| Acier doux | 408 kg | en bord de mer, il rouille |

**Valeurs simulées, et la page le dit à l'élève.** Elles viennent des résistances à la traction
usuelles appliquées à une section de 10 mm² : l'ordre de grandeur est juste, les décimales
n'existent pas.

## Les deux moments qui font la séance

1. **Les cinq matériaux passent la barre des 40 kg.** C'est voulu : la traction ne départage pas,
   donc il faut un autre critère. C'est le pivot entre mesurer (C8.2) et choisir (C3.1).
2. **Le bois passe à 41 pour 40 exigés.** Beaucoup valideront — 41 > 40. La reprise tient en une
   phrase : *ton éprouvette était un morceau de bois parfait ; la planche du magasin a un nœud.*
   C'est là que le coefficient de sécurité cesse d'être une formule.

## Différenciation, inclusion, accessibilité

Hypothèse d'entrée non notée, reprise au bilan. Exercices en listes déroulantes (DYS). Corrections
dépliables activité par activité. Version 🅲 entièrement sans écran : le tableau de relevés
s'imprime et les cinq charges sont dans la correction — le travail reste lire, relever, décider.
Le banc est utilisable au clavier et sa figure porte `title` et `desc`.

## Évaluation

Formatif : verrous expérientiels aux activités 0 et 2, vérificateurs chiffrés partout,
auto-positionnement sur quatre niveaux. QCM : `qcm_5e_C8.2_patere-du-hall.html`, **30 questions,
90 réfutations**, codes 5e_C8.2 (20) et 5e_C3.1 (10) — les deux au-dessus du seuil de cinq
questions, donc le bilan par code est lisible (règle n°202).
**Sommative** à construire par l'enseignant. Aucun corrigé sommatif publié.

**Les questions sur document** (25/11/2026, n°345) : six questions du QCM se lisent sur un document dessiné pour le
téléphone — le relevé du banc (questions « Une marge trop mince », « Quand l'essai contredit l'intuition », « La
résistance ne suffit pas »), la fiche d'essai de l'aluminium (« Ce que le nombre ne dit pas », « La sollicitation
change tout ») et « Ce que l'essai de traction ne voit pas » (« Croiser les contraintes »). Les charges sont calculées
par `documents_qcm.py` avec le modèle `../5e_C8.1/patere.py` (n°233) ; le banc du QCM vérifie qu'elles sont à jour.
Deux notions sont renommées : « Le verbe de la compétence » (elle disait « du code de 5e », n°304) et « Croiser les
contraintes » (« deux contraintes » annonçait une liste que la bonne réponse ne suivait pas, n°344).

**Le billet de sortie** (25/11/2026, n°330) : à la fin de la séance 2, avant le Bonus, environ 5 minutes, seul et sans
aide, sur un objet que la séquence n'a pas étudié : le fil qui suspend un pot d'anthuriums sous le préau (6 kg, un
coefficient de 5). Trois fiches d'essai de traction sont données. Deux questions écrites, chacune avec sa version
étayée :
- **5e_C8.2** — dire quelle fiche respecte le protocole, si le fil tient, et ce qui cloche dans les deux autres. On
  regarde : les verrous nommés (éprouvette neuve, paliers, rupture notée au moment exact) et une raison par fiche
  écartée (B : éprouvette déjà tirée ; C : tout d'un coup, et une plage au lieu d'une mesure).
- **5e_C3.1** — à la pluie, écarter un fil pour son matériau. On regarde : un matériau nommé et ce que l'eau lui fait
  (le fer rouille, le coton moisit ; les deux réponses sont justes).

Il ne valide rien : aucun bouton, aucune note (n°333).

## Traces et preuves (honnêteté du lot)

Suite de tests réels : **14/14** sur la séquence, **17/17** sur le QCM, sous Chromium/Playwright,
hors ligne. Zéro erreur JavaScript, zéro boîte modale, aucune requête échouée.

**Ce que le lot ne porte pas :**

1. **Aucun essai physique.** Le banc est une simulation et la page l'écrit noir sur blanc
   (question 18 du QCM porte précisément là-dessus). Un essai réel, même rudimentaire — élastique,
   dynamomètre, éprouvettes de balsa — reste un ajout de valeur que ce lot ne fournit pas.
2. **La version 🅰 renvoie à une application à installer** : le [« laboratoire des matériaux »](https://sti.eduscol.education.fr/technologie-college/ressources_pedagogiques/le-laboratoire-des-materiaux) du
   Réseau National Technologie Collège (éduscol STI), gratuit, sans compte, CC BY-NC-SA 3.0,
   versions PC et Mac. Elle n'est **pas** un prérequis : une séquence qui exige un téléchargement
   de plus est une séquence qui ne se fait pas.
3. **Aucune image.** Le banc *est* la figure, et il est interactif. Le lot n'a donc pas de dossier
   `Images/` rempli — ce qui est un choix, pas un oubli.
4. **Pas de bloc de rôles de groupe** : aucune activité n'est écrite comme un travail à plusieurs,
   et on ne pose pas un dispositif là où il ne sert pas (règle n°186).

## Découpage en séances à onglets (04/11/2026, vague de la règle d'or n°311)

La page était d'un seul tenant ; elle a maintenant deux séances à onglets, sur le modèle du pilote 4e_C8.1.

| Séance | Question directrice | Contenu | Temps annoncé |
|---|---|---|---|
| 1 — Casser, lire, relever | Que mesure le protocole fourni, et que donne-t-il pour les cinq matériaux ? | Ouverture (situation, problématique et hypothèse, trois façons, billet), activités 0, 1 et 2 | ouverture + 5 + 15 + 25 min |
| 2 — Décider, puis refaire | Quel matériau recommander, chiffre à l'appui, et que l'essai n'a-t-il pas vérifié ? | Activités 3 et 4, synthèse, billet de sortie, Bonus (corrigé par défi), bilan ; à la maison : réinvestissement, QCM | 20 + 15 + 5 min + clôture ; 15 min à la maison |

**Séance 1 ramenée à 55 min** (26/11/2026, carte blanche de Pascal) : elle portait l'ouverture et 50 min d'activités,
environ 60 min en tout. L'activité 0 casse maintenant **deux** éprouvettes au lieu de trois (par exemple le bois à 41 kg,
puis l'aluminium à 194 kg) : les deux questions restent les mêmes, et deux matériaux suffisent à voir qu'ils ne cassent
pas au même moment. Elle passe de 10 à 5 min ; la séance 1 fait ouverture (environ 10 min) + 5 + 15 + 25 = 55 min.
Le verrou du banc s'ouvre à deux ruptures (`banc2`) ; une sauvegarde plus ancienne le rouvre d'elle-même, puisque la
page garde la liste des éprouvettes cassées. Les cinq matériaux restent à casser à l'activité 2.

**Le réinvestissement se fait à la maison** (25/11/2026), comme en 5e_C8.1 sur la décision de Pascal : avec le billet,
la séance 2 aurait fait 20 + 15 + 15 + 5 = 55 minutes avant la synthèse et le bilan. Elle tient maintenant en
20 + 15 + 5 minutes, puis la synthèse et le bilan ; l'étagère du CDI (environ 15 minutes) se fait après la séance, ou
en classe s'il reste du temps.

Dès la séance 2, l'ouverture est repliée dans le volet « 📖 Rappel ». Le banc d'essai reste dans l'activité 0 : il ne sert
qu'à la séance 1 (activités 0 et 2). Restent visibles à chaque séance : le titre, la mission (elle remplace le sous-titre
« Thème 3 · 5e — … », comme au pilote) et la barre d'outils (🖨 Imprimer / PDF). Le bilan reçoit « Comment j'ai
travaillé » et « Je me positionne » sur `5e_C3.1`, aux quatre niveaux du livret (le menu existant sur `5e_C8.2` les
portait déjà).


## La reprise espacée (03/12/2026, règles d'or n°369 et n°372, en essai)

- En tête des séances 2 : une reprise de deux questions, résolues de mémoire, sur des acquis des séances
  précédentes (la séance d'avant, et une plus ancienne quand il y en a une). Une réponse fausse dit pourquoi et
  renvoie à l'activité à relire. La reprise ne valide rien.
- La séance 2 garde la place des 3 minutes (le « Refaire » se fait à la maison). Le bilan reçoit un champ « ce qui reste flou ».
- Le bilan demande « ce qui reste flou pour moi, et quand je le reprends ».
