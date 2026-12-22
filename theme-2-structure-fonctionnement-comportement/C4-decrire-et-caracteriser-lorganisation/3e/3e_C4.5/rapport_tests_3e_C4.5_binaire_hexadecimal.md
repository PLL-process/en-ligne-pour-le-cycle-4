# Rapport de tests — Entraînement « Bit par bit — binaire et hexadécimal » (3e_C4.5)

**Date** 04/12/2026 · **Agent** Fable (Thème 2) · page ajoutée à la demande de Pascal (fichier d'origine :
`module-binaire-hexadecimal-3e.html`, écrit hors du dépôt le 03/12/2026).

Ce rapport ne déclare **que des tests réellement exécutés**. Le banc se rejoue depuis ce dossier :

```
python3 tests_3e_C4.5_binaire_hexadecimal.py     # Playwright + Chromium ; sortie 2 si Playwright manque (n°299)
```

## Mise à jour du 05/12/2026 — « Vérifier », 5 situations, lien depuis la station

Choix de Pascal du 05/12/2026 (« 1a 2a 3abc 4a »).

- **Un bouton « Vérifier » par exercice.** Juste : « ✔ Juste » et la méthode. Faux une fois : « ✘ Pas encore » et
  l'indice s'ouvre. Faux deux fois : la correction s'ouvre. Une réponse changée perd son verdict (n°340). Entrée dans
  un champ vérifie cet exercice seul.
- **La note reste honnête.** Une bonne réponse vaut 1 point, sauf si l'élève a vu sa correction avant de la trouver.
  Les 25 points sont ramenés sur 20, au dixième (22 points → 17,6 / 20). Le bilan dit aussi combien d'exercices ont été
  trouvés du premier coup.
- **5 exercices en situation**, le contexte au-dessus de la question : la couleur d'un site (#1E90FF), l'adresse d'une
  box (192.168.1.254), une lettre de la table ASCII (« K »), une LED d'Arduino (11000000₂), la vitesse du vent envoyée par la
  station (52₁₆).
- **L'activité 4 de la station** (`3e_C4.3`, séance 3) renvoie à la page, sous son critère de réussite.

**Banc : 57 / 57 avec le moteur corrigé de la PR #1107 ; 55 / 57 sur `main` tant qu'elle n'est pas fusionnée** — les
deux points restants sont « le bilan n'écrit pas « Ta mission : 0 étoile sur 0 » », à 390 et à 1 280 px.

| Contrôle (05/12/2026) | Sortie | Périmètre |
|---|---|---|
| les 57 `controle_*.py` | 51 à 0 ; 6 à 1, les mêmes que sur `main` (`bonus_corrige`, `hierarchie`, `marqueurs`, `sauvegarde_locale` — l'atelier CAO —, `sigles_expliques`, `unites` — « 12 V » de la station, déjà là) | tout le dépôt |
| `controle_axe.mjs` · `controle_page_ouverte.mjs --axe` (page et station) | 0 · 0 | |
| `controle_contraste_liens.mjs` · `controle_impression.mjs` · `controle_hors_ligne.mjs` · `controle_verrous.mjs` | 0 | le dossier |
| `controle_squelette.mjs` sur la station | 0 | |
| `mode_mission/banc_generique.mjs` (page et station) · `banc_effacement.mjs` | 0 · 0 | |
| `audit_aeration.py --strict` · `controle_consignes_a_la_ligne.py --strict` · `controle_sigles_expliques.py` | 0 | la page |
| banc de l'index | 31 / 31 | |
| `mesurer_impression.py` | 8 pages vierge (7 avant), 9 avec les corrections ; plus grand blanc 6 % ; aucun titre seul | |

Un défaut trouvé en route et corrigé : deux gabarits de texte imbriqués (`` ` `` dans `` ` ``) faisaient planter le
lecteur de JavaScript des contrôles (`sans_modale.py`, « expression régulière non fermée ») ; écrits autrement.

## Résultat du banc du 04/12/2026 : 47 / 47 points justes

| Ce que le banc vérifie | Résultat |
|---|---|
| 20 exercices (10 en binaire, 10 en hexadécimal), chacun avec son indice et sa correction rédigée | ✅ |
| **les 20 réponses attendues, recalculées par le banc** sans lire celles de la page | ✅ |
| barème : tout juste 20 / 20 · rien 0 / 20 · les dix premiers 10 / 20 | ✅ |
| une réponse juste en minuscules, avec des espaces ou **des zéros devant** (`00001001` pour 9) compte ; un zéro seul ou un champ vide, non | ✅ |
| niveaux de maîtrise : 0-4, 5-9, 10-14, 15-20 | ✅ |
| « À quoi ça sert ? » : couleur (255, 165, 0 → #FFA500, ses 3 octets, le défi), prénom (« é » = 233 = 11101001 = E9 ; un emoji annoncé « plus d'un octet » ; une balise tapée reste du texte), téléchargement (80 mégabits par seconde et 40 gigaoctets → environ 1 h 07 min ; virgule française lue ; saisie fausse dite) | ✅ |
| laboratoire 8 bits et convertisseur 0 à 255 | ✅ |
| partie complète : compteur, 20 / 20, puis une erreur et un blanc → 18 / 20 avec la réponse attendue | ✅ |
| sauvegarde facultative : rien avant de l'activer, reprise au rechargement ; « Recommencer à zéro » efface tout | ✅ |
| compétences en toutes lettres (3e_C4.5, 3e_C4.6, domaine 1.3 du socle, CRCN 1.3 Traiter des données) ; le lien vers la séquence mène à un fichier qui existe | ✅ |
| aucun défilement de côté à 1 280, 390 et 320 px ; aucune erreur JavaScript, aucune requête échouée | ✅ |
| impression : la page vierge tient sur 8 pages A4 au plus | ✅ |
| **mode mission, à 390 et 1 280 px** : 9 écrans, un à la fois ; un lien de la page mène à l'écran de sa partie ; « Corriger » n'est pas recouvert par la barre du mode ; après la correction, l'écran du bilan s'ouvre avec la note ; « Page complète » rend toute la page | ✅ |

## Scénarios de notes (calculés à la main, rejoués par le banc)

| Réponses | Note attendue | Niveau |
|---|---|---|
| les 20 justes | 20 / 20 | Très bonne maîtrise |
| les 20 justes, puis `160` à l'exercice 6 (165 attendu) et l'exercice 17 laissé vide | 18 / 20 | Très bonne maîtrise |
| les 10 de binaire justes, rien en hexadécimal | 10 / 20 | Maîtrise satisfaisante |
| aucune réponse | 0 / 20 | Maîtrise insuffisante |

## Contrôles du dépôt, exécutés sur la page ou sur son dossier

| Contrôle | Sortie | Périmètre |
|---|---|---|
| les 56 `controle_*.py` de `_outils/` | 51 à 0 ; 5 à 1 (`bonus_corrige`, `hierarchie`, `marqueurs`, `sigles_expliques`, `unites`), les mêmes que sur `main`, aucun sur ce dossier | tout le dépôt |
| `controle_axe.mjs` · `controle_page_ouverte.mjs --axe` | 0 · 0 | la page, à 1 280 px puis ouverte à 390 px |
| `controle_contraste_liens.mjs` · `controle_impression.mjs` · `controle_hors_ligne.mjs` | 0 · 0 · 0 | le dossier |
| `controle_code_colore.mjs` · `controle_verrous.mjs` | 0 · 0 | le dossier (aucun listing, aucun verrou) |
| `mode_mission/banc_generique.mjs` | 0 | 9 écrans joués, aucun refus |
| `banc_effacement.mjs` | 0 | « 0 qui garde quelque chose », mode mission éprouvé |
| `audit_aeration.py --strict` · `controle_consignes_a_la_ligne.py --strict` · `controle_sigles_expliques.py` | 0 · 0 · 0 | la page |
| le banc de l'index, dans `_outils/` | 0 (31 / 31) | l'index, dont le nouveau groupe de l'accès rapide |
| `mesurer_impression.py` | 0 | 7 pages vierge, 8 avec les 20 corrections ; plus grand blanc 6 % ; aucun titre seul en bas de page |
| `controle_zoom_espacement.mjs` (mesure, n°370 en essai) | 0 | un texte coupé relevé : le décor « 0101 1010 0011 » de l'accueil, coupé exprès |

**Défauts trouvés par ces contrôles, et corrigés** : 25 textes sous 4,5 : 1 de contraste (étiquettes bleues, violettes,
corail ; les grands numéros de section, qui sont un décor) ; le nom accessible des 8 boutons de bits ; un tableau sans
filet mobile ; la règle des 16 px au toucher ; la note « ordinateur partagé » et l'identifiant du bouton d'effacement ;
le sigle DNB jamais expliqué ; la table des 16 symboles lue « 9 A » (9 ampères) par `controle_unites.py`, devenue une
liste ; le voile de la barre du haut, que `controle_contraste_liens.mjs` ne savait pas lire en `color-mix`.

## Revue d'écran

Deux tours, à 390 et 1 280 px, thème clair et thème sombre, page complète et mode mission.
Tour 1 : le tableau du prénom débordait de 48 px à 390 px ; une ligne vide sous le défi de la couleur.
Tour 2 : en mode mission, « Corriger » passait sous la barre du mode, la note restait sur un autre écran après la
correction, et un lien de la page ouvrait l'écran sous la barre, titre caché, au téléphone. Corrigés tous les trois.

## Ce que le banc et les contrôles ne couvrent pas

- **Aucun essai en classe** ni sur un vrai téléphone : Chromium seul, pas Safari ni Firefox.
- **Aucune impression sur papier** : la mesure est faite sur le PDF de Chromium.
- Le lien Édubase cité par la page d'origine (fiche 24077) **n'a pas pu être ouvert** depuis la session (le site refuse
  les robots) : il est conservé tel quel, non vérifié.
- Le parcours au clavier seul et la lecture par un lecteur d'écran ne sont pas joués.
- En mode mission, l'encart du bilan écrit « Ta mission : 0 étoile sur 0 » : le moteur ne sait pas vérifier des réponses
  tapées. Il le fait déjà sur d'autres pages (`tp_mbot2_python.html`, `tp_algorigrammes_domotique.html`) ; le moteur
  n'est pas modifié dans ce lot.

## Contrôles non exécutés, ou sans objet

- `eleve_qui_ne_lit_pas.py` : sortie 2, « rien lu » — la page n'a ni table CHECKS ni bouton `[data-check]` ; ses 20
  exercices sont des réponses tapées, et son seul choix (1101₂ : 11, 12, 13, 14) a quatre propositions de même longueur.
- `controle_schemas.mjs` et `verif_regles_audit.py` : sortie 2, rien à lire (aucun schéma, aucune séquence dans le dossier).
- `controle_squelette.mjs`, `banc_papier.py`, `trois_lignes.py`, lexique : outils des séquences ; cette page est un
  entraînement autonome, qui garde la présentation de son fichier d'origine (décision de Pascal du 04/12/2026).
