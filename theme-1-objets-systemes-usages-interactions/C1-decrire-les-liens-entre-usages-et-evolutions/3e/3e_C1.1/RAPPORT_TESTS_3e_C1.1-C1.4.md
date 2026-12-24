# Rapport de tests — lot 3e_C1.1 à C1.4 « Tsinghua »

**Date d'exécution** 9 août 2026 · **Suite** `tests_3e_C1.1-C1.4_tsinghua.py` · **Moteur** Chromium
via Playwright.

**41 contrôles exécutés, 41 verts, aucune erreur JavaScript.**

Ne sont déclarés ici que des tests **réellement exécutés**. Le détail exact figure dans le fichier
de tests, qui est livré avec le lot et rejouable en une commande.

## Séquence — 24 contrôles

| Ce qui est vérifié | Nombre |
|---|---|
| Les six verrous **refusent** une page vide | 6 |
| Les six verrous **s'ouvrent** sur une production complète | 6 |
| Progression : 5 / 5 activités après validation | 1 |
| Cible du bouton d'entraînement aux trois moments (règle n°45) | 2 |
| Sauvegarde locale restaurée après rechargement (texte + progression) | 2 |
| Blocs de la règle n°4 : entraînement, Bonus, **corrigé du Bonus** | 3 |
| Phrase éthique de l'activité 4 **visible et non repliée** (règle n°68) | 1 |
| Carte de référentiel : les quatre formulations | 1 |
| Les trois corrigés graphiques se chargent effectivement | 1 |
| Zéro erreur JavaScript | 1 |

## QCM — 17 contrôles

Titre affiché et sous-titre propres au lot (règle n°51) · aucune trace d'un autre lot ·
30 questions · bonnes réponses réparties sur A/B/C/D · 11 illustrées · chaque distracteur réfuté ·
réfutation vide pour la bonne réponse · explication, exemple, erreur classique et à-retenir sur
chaque question · formulation du référentiel recopiée · ouverture `#depart=court` sur 10 questions ·
bandeau de portée visible · 30 bonnes réponses acceptées · clé de sauvegarde propre au lot ·
les 11 images se chargent · lien de retour vers la séquence · zéro erreur JavaScript.

Vérifié en outre, hors suite : `#codes=C1.1,C1.4` ouvre bien les 15 questions correspondantes
(8 + 7), le filtre propose les quatre codes, et le mode passe à « cible ».

## Vérificateur de règles du dépôt

`python3 _outils/verif_regles_audit.py` sur le dossier du lot : **8 contrôles sur 8**, dont la
règle n°42 — les quatre formulations de la carte sont celles du référentiel — et la n°33, après
correction de deux pavés de plus de 110 mots dans la correction de l'activité 5.

## Ce qui n'a PAS été testé (règle n°47)

- L'exactitude pédagogique des corrigés et des explications : elle relève de la relecture.
- La justesse des chiffres publics cités : elle relève des sources, listées dans
  `SOURCES_DONNEES_IMPACTS_3e.md`. Les tests vérifient que la page les affiche, pas que le
  ministère de l'Intérieur a raison.
- Le rendu à l'impression et l'ergonomie réelle en classe.
- Le comportement sur un navigateur autre que Chromium.

## Défauts trouvés et corrigés pendant les tests

1. **Deux éléments portaient `id="s1"`.** La découpe du gabarit tombait à l'intérieur de la
   structure des séances : le haut se terminait par l'ouverture du panneau `s1`. Le gestionnaire
   d'onglets activait donc le panneau vide, et le vrai restait invisible. Trouvé parce qu'un bouton
   présent dans le DOM refusait d'être cliquable — un contrôle qui porte sur ce qui est **rendu**
   (n°49) voit ce qu'une lecture du source laisse passer.
2. **Deux pavés de 117 et 115 mots** dans la correction de l'activité 5 (n°33). Coupés aux
   frontières de sens, sans être raccourcis : c'est leur longueur qui montre à l'élève ce qu'on
   attend d'un argumentaire.
3. **La séquence annonçait 7 questions illustrées**, la banque en compte 11. Aligné sur le nombre
   calculé depuis la banque (n°54).

## Révision du 15/11/2026 (révision des trois thèmes, 55)

- `python3 tests_3e_C1.1-C1.4_tsinghua.py` : **50 / 50** ; le banc suit les quatre bonnes réponses raccourcies (be_1, a1_1, a1_2, a1_4).
- `node tests_regle_311_3e_C1.1.mjs` : **34 / 34**.
- `node _outils/mode_mission/banc_generique.mjs` : la page jouée écran par écran, aucun refus ; 84 pourquoi sur 84 mauvaises propositions, chacun avec son étape suivante (`enrichir.py --etapes` : 0 sans étape).
- `verif_regles_audit.py` : 0 ✘ ; `audit_aeration.py --strict` : 0 ; `controle_ordre_propositions.py`, `controle_unites.py` : verts.
- `mesurer_charge.mjs` : 1 259 · 756 · 461 · 564 · 1 000 mots visibles (séance 1 au-dessus du repère, écart dit au suivi).
- Non testé : la lecture par un élève en classe ; le rendu sur un autre navigateur que Chromium.

## 21/11/2026 — Une question se lit seule : le QCM relu question par question, et le billet de sortie

- **Question 5, une erreur de fond.** La bonne réponse marquée était « trois niveaux hiérarchiques du même service » — et le pourquoi de la proposition voisine disait « Aucune hiérarchie n'est en jeu ». Une proposition et son pourquoi avaient été inversés : l'élève qui répondait juste (trois savoir-faire différents) était corrigé. La bonne réponse est maintenant « trois savoir-faire bien différents », à la place 4, et chaque pourquoi parle de sa proposition.

- Question 16 : le leurre « sans rapport avec le sujet de la séquence » devient « économique : il fait baisser le coût des secours », avec son pourquoi. Question 23 : « un argumentaire de 3e sur l'incidence d'un OST » devient « … d'un objet technique » (sigle non expliqué). Question 32 : « dans son cahier » devient « sur une feuille » (les élèves n'ont pas de cahier).

- **Billet de sortie** (n°330), à la fin de la dernière séance, juste avant le Bonus : le GPS du téléphone. Deux réponses écrites, chacune sa version étayée ; une correction avec ses deux critères et ses contre-exemples ; aucun bouton. Le banc le vérifie.

Exécuté : Banc 51 / 51 ; n°311 34 / 34. `node _outils/balayer_questions_qcm.mjs --apres` sur les huit QCM de C1 : 247 questions jouées à 390 px, 741 écrans d'aide après une réponse fausse, 0 écart. `controle_question_seule.py --strict` : 0 refus ; le thème 1 n'a plus de chantier D1 ni P1. Mode mission joué (`banc_generique.mjs`) : aucun refus. La dernière séance compte maintenant 1216 mots visibles (repère : 1 200 ; `mesurer_charge.mjs`).

Non fait : les questions n'ont pas été essayées en classe.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_regle_311_3e_C1.1.mjs →  ══ 3e_C1.1 : 34 / 34 tests réussis ══
- tests_3e_C1.1-C1.4_tsinghua.py →  ═══ 51 / 51 contrôles passés ═══
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ | S4:vu,lien ok,l=390,✔ | S5:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 — Mots en relief (n°398, en essai) : la séquence pilote du thème 1

Skill `mots-en-relief`, validé par Pascal le 24/12/2026. Aucun mot du texte n'a changé (empreinte du texte identique
avant et après, vérifiée par `_outils/relief/proposer_relief.py`).

- **Objectifs écrits avant de choisir** — ouverture : un système technique existe pour un besoin ; séance 1 : distinguer
  une amélioration d'une rupture ; séance 2 : dire si deux données se comparent (unité, période, périmètre) ; séance 3 :
  reconnaître un proxy et l'annoncer ; séance 4 : ce qui ne se convertit pas, ce qui décide d'un métier ; séance 5 : les
  deux sens entre un objet et la société.
- **Posé** : 8 notions, chacune avec la définition de `vocabulaire_3e_C1.1.json` (« rupture » s'ouvre sur « Innovation de
  rupture », le mot du lexique) ; 7 vigilances ; 1 lien logique (« parce qu' », dans l'encadré de l'ouverture) ; 8 verbes
  de consigne (les quatre reprises) ; mots cachés dans 5 encadrés « À retenir » ; une légende repliée sous la carte
  « Avant de commencer ». 6 gras sans fonction retirés.
- **Laissé en gras, sans code** : les réponses des corrections, les aides, les libellés du tableur et du fichier de
  données, « unité » et « période » (pas de définition au vocabulaire), les sigles expliqués dans leur phrase.
- **Laissé de côté** : l'encadré « elle ne le décide pas seule » (la vigilance est à cheval sur deux lignes de la
  source : à coder à la main) ; les consignes des activités, qui ne portent pas la classe `consigne` dans cette page.
- `controle_relief.py --strict` : 24 reliefs, 0,3 % du texte, aucun écart ; `poser_relief.py --verifier` : à jour.
- 48 contrôles, poseurs et bancs rejoués **avant et après** sur la page : aucune différence. Dont :
  `tests_3e_C1.1-C1.4_tsinghua.py` 54 / 54, `tests_regle_311_3e_C1.1.mjs` 34 / 34, squelette, page ouverte à 390 px, zoom
  à 200 %, voix des consignes (5 boutons, à jour), mode mission, hors-ligne, trois lignes (à jour).
- Navigateur, 390 px, au doigt : définition et exemple ouverts près du mot, fermés par Échap ; en mode mission,
  au-dessus des barres, fermée par « Suivant » ; mots cachés (« Tous les mots sont retrouvés : 1 sur 1 ») ; aucune erreur
  de script ; 390 px de large.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

### 24/12/2026, suite — « innovation de rupture », mot à retenir (demande de Pascal)

Pascal, 24/12 : « "innovation de rupture" devrait faire l'objet d'un traitement particulier car c'est un mot à retenir ».
C'est le mot du programme (3e_C1.1). Il est maintenant une notion à deux endroits : la capsule « 🎒 Je révise en
3 minutes » (codé ce jour) et l'encadré « À retenir » de l'activité 1 (« rupture », mot caché, qui s'ouvre sur la même
définition). Non fait, à décider : le coder aussi dans l'encadré « Quatre mots », où il est défini (le contrôle refuse
la même notion deux fois dans un écran), et dans la carte « Avant de commencer » (posée par un outil).
`controle_relief.py --strict` : 25 reliefs, aucun écart ; la batterie rejouée donne les mêmes résultats ; banc du lot 54 / 54.

### 24/12/2026, suite — « innovation de rupture », mot-clé de la séquence, définition au survol (demande de Pascal)

Pascal, 24/12, 06 h 54 : « « Innovation de rupture » doit avoir sa définition en survol à la souris ».
- Le mot est une notion à ses quatre endroits : la carte « Avant de commencer » (première lecture), la capsule « Je
  révise en 3 minutes », l'encadré « Quatre mots » où il est défini, l'encadré « À retenir » de l'activité 1.
- Il est déclaré mot-clé de la séquence (`data-relief-cle`) : le contrôle ne lui applique pas « une fois par écran ».
- Dans la carte, posée par `trois_lignes.py`, la notion renvoie à sa définition (`data-relief-renvoi`) ; les données
  `trois_lignes_3e_C1.1.json` portent le relief, et la carte est « à jour ».
- Bloc du relief en version 2 : la définition de toute notion s'ouvre au survol de la souris.
- `controle_relief.py --strict` : 27 reliefs, aucun écart ; poseurs à jour ; `tests_3e_C1.1-C1.4_tsinghua.py` 54 / 54,
  `tests_regle_311_3e_C1.1.mjs` 34 / 34 ; à la souris (1 280 px), sur le mot de la carte : ouverte au survol, gardée en
  passant sur elle, fermée en s'éloignant, gardée après un clic ; au doigt (390 px) et en mode mission : comme avant.
