---
name: controle-qualite-lot
description: Contrôle qualité complet (pédagogique, technique, évaluation, droits) d'un lot AVANT sa livraison — contrôles de _outils/, bancs du lot, balayage navigateur, et liste de ce qui n'a pas été exécuté. À utiliser systématiquement en fin de lot, jamais sauté ; la livraison suit par le skill livraison-depot-cycle4.
---

# Contrôle qualité de fin de lot

Mis à jour le 23/10/2026 (inventaire des skills) : aligné sur le journal jusqu'à la règle d'or n°311.

## Mission (unique)

Vérifier un lot terminé, puis écrire son rapport de tests et son manifeste. Si un contrôle bloquant échoue, le lot n'est pas livré :
on le corrige d'abord. Une fois le lot vert, on le livre avec le skill `livraison-depot-cycle4`.

## Les contrôles du site qu'une vague ou une page neuve rejoue avant sa PR (audit du 10/12/2026, chantier 1)

Trois audits hebdomadaires de suite (22/11, 03/12, 10/12) ont trouvé la même chose : **les ✘ du dimanche sont les ajouts de
la semaine**, livrés avec leurs bancs verts mais sans rejouer les contrôles **transversaux** — ceux qui lisent tout le site
et que le banc d'un lot ne joue pas. Le 10/12, neuf rouges sur onze venaient de là (une page neuve sans mode mission,
une carte « Prêt·e » qui annonce un nombre d'illustrées dépassé, un lien nu sur fond sombre, un listing gris, un bloc
« réseau » absent). Donc, **avant toute PR qui ajoute une page, un document au QCM, un billet, un listing, un bloc 3D ou
une légende**, ces contrôles tournent sur le dépôt entier (ils sont rapides, sauf les `.mjs`), et l'entrée du journal
dit lesquels ont tourné (n°299) — « règles d'or : vertes » ne s'écrit qu'après `verif_regles_audit.py` :

| Contrôle | Ce qu'il attrape sur un ajout |
|---|---|
| `python3 _outils/verif_regles_audit.py` | n°23 (une séance qui déborde : un billet coûte 5 min, la séance se recompte avec ses 10 min de service), n°54 (un nombre annoncé ailleurs — les illustrées de la carte « Prêt·e à t'entraîner » quand le QCM reçoit des images), n°300 (un `<select>` qui pose une question) |
| `python3 _outils/controle_mode_mission.py` | une page élève neuve sans le mode mission (`mode_mission/poser.py`) |
| `python3 _outils/hors_ligne/poser.py --verifier --tout` | une page sans le bloc « réseau » de la n°384, ou au bloc périmé (après une régénération : `poser.py --tout`) |
| `python3 _outils/controle_tactile.py` | un champ neuf sans la règle des 16 px au toucher (iOS zoome) |
| `python3 _outils/controle_sauvegarde_locale.py` | une page qui garde une réponse sans bouton d'effacement ni note « poste partagé » (un essai prédit garde la prévision : la page a besoin des deux) |
| `python3 _outils/controle_hierarchie.py` | une légende ①②③ sur une ligne, une correction de 120 mots sans repère en tête |
| `python3 _outils/controle_unites.py` | « 12 V » sans « volts » dans un volet neuf |
| `python3 _outils/controle_jetons_couleurs.py` | une couleur hors de la palette commune (n°381) |
| `node _outils/controle_contraste_liens.mjs` | un lien nu dans une carte sombre (n°303) |
| `node _outils/controle_code_colore.mjs` | un listing posé sans ses couleurs (n°13) |
| `node _outils/controle_schemas.mjs <dossier>` | deux cadres qui se touchent, un trait sur un texte dans un SVG neuf (n°315) |
| `node _outils/controle_schemas.mjs <dossier>`, ligne « numéro collé » | un numéro dans son rond qui touche ou recouvre le titre voisin (31/12/2026 ; moins de 4 unités = ⚠, 12 conseillées). Regarder aussi le schéma à 360 px de large : s'il ne se lit pas, en faire une version en colonne |
| `python3 _outils/controle_numerotation.py <page>` | deux activités au même numéro, un identifiant répété, une question posée deux fois (skill `coherence-numerotation-activites`) |
| `node _outils/controle_verrous.mjs` | un bloc commun neuf qui pose un témoin `window.__…` au chargement : **l'inscrire le jour même dans `PAS_DES_OBSERVATIONS`** de `controle_verrous.mjs`, avec sa raison (sinon toutes les pages qui portent le bloc sortent en rouge : `__horsLigne384` le 05/12, `__infobulleComp` le 11/12) |
| **un bloc commun posé dans toutes les pages par un poseur** (`mode_mission`, `hors_ligne`, `voix_consignes`, `infobulle_competences`, `_transfert`…) | la même PR qui le pose partout, le jour même (audit du 20/12/2026 : le bloc des voix de #1373 a fait 28 fichiers de dérive, 2 TP « sans effacement » et un générateur qui prenait un commentaire pour le titre) : **(1) chaque générateur de pages l'appelle** avant d'écrire (`build.py` du thème 1, `build_tp.py`, `build_atelier.py`, `generer_les_quatre_pages.py` de 3e_C9.2 — comme ils appellent le mode mission et la n°384), ou le poseur entre dans `POSEURS_APRES` de `rapport_audit.py` ; **(2) s'il écrit dans `localStorage`**, `controle_sauvegarde_locale.py` le retire avant la mesure (`sans_mission`) avec un cas au banc ; **(3) s'il pose un témoin `window.__…`**, la ligne ci-dessus ; **(4) `python3 _outils/rapport_audit.py --generateurs`** (ou `verif_chaine.py` du lot) rejoué avant de livrer : zéro fichier changé. Un texte du bloc qui contient une balise (« `<h1>` » dans un commentaire de `mission.js`) peut tromper un générateur qui cherche la page par repères : les repères se cherchent en début de ligne |
| `node _outils/controle_axe.mjs` et `python3 _outils/controle_licence.py` | une page hors séquence (maquette, démo, tableau de bord) livrée sans `lang`, sans licence ou sans `main` : **toute page `.html` du dépôt est lue**, même hors du site ; une page de fabrique se déclare (`TOLEREES` d'`controle_atteignabilite.py`, exemptions de `controle_regles_visibles.py`) ou reçoit les gabarits communs |
| `python3 _outils/controle_labos.py` (et `--navigateur` sur la page touchée) | un labo ou un complément facultatif posé au-dessus du titre d'une séance, sans « facultatif » ni durée dans son titre, ou dont le bouton « Vérifier » écrit dans un élément masqué (audit du 19/12/2026, skill `labo-a-hauteur-d-eleve`) |

Les skills qui posent une vague (`question-qui-se-lit-seule`, `moins-lire-voir-entendre`, `cadrage-cles-de-voute`,
`un-visuel-par-ecran`, `voix-consignes`, `threejs-objet-3d-pedagogique`, `labo-a-hauteur-d-eleve`) renvoient à ce tableau.

## Contrôles bloquants

**Pédagogie** :
- conformité au programme 2024 (BO n°9 du 29/02/2024, prioritaire sur tout cahier) ;
- compétence réellement travaillée par l'activité, pas de points « décoration » ;
- progressivité 5e → 4e → 3e et cohérence problématique ↔ activités ↔ évaluation ;
- durée réaliste, matériel confirmé ou versions 🅱/🅲 présentes ;
- exercices originaux, corrections de qualité, niveau de langue collège ;
- sigles en capitales, FAST et non « fast » (n°313, 25/10/2026) : `python3 _outils/controle_sigles.py` ;
- chaque compétence du CRCN en toutes lettres, à l'écran et au survol (n°314, 26/10/2026) :
  `python3 _outils/controle_competences.py` ; chaque étiquette de code du programme dit son intitulé au survol
  (17/11/2026) : `python3 _outils/intituler_codes.py --etat --strict` ; l'outil `python3 _outils/nommer_competences.py <page>` écrit les intitulés et
  les deux premiers étages de la bulle (intitulé et niveau, le cadre) ; le « Ici : » s'écrit à la main ;
- en mode essentiel, aucune carte réduite à son titre (n°29, contrôle du 26/10/2026) : `python3 _outils/controle_mode_essentiel.py` ;
- tout schéma est premium (n°315, 28/10/2026) : aucune entité n'en touche une autre, aucun texte ne sort de son cadre,
  aucune flèche ne traverse un cadre ou un texte, un repère vit à part sans flèche, les tailles écrites sont celles qu'on voit —
  `node _outils/controle_schemas.mjs <dossier du lot> --planche <dossier>` ; puis chaque schéma regardé sur la planche :
  simple et vulgarisé (lisible par un élève de 6e), pédagogique, beau ; refait avec le meilleur outil disponible ;
- le schéma apparaît à CHAQUE question (n°331, précisée le 23/12/2026) : une série de sept questions montre sept fois
  son schéma, un écran de mission après l'autre. `node _outils/controle_schema_chaque_question.mjs <page>` : 0 refus.
  Un document trop long pour être redit en entier : `data-schema-pour="q1 q2"` sur la partie utile ;
- l'élève répond le schéma sous les yeux (n°331, clé de voûte, 15/11/2026) : toute question qui porte sur un schéma
  l'affiche **dans le même bloc** (`figure.schema-sous-les-yeux`, épinglée sur téléphone, à gauche des questions sur grand
  écran), jamais « ci-dessus » ; répété à chaque activité qui le lit ; **muet** sur ce que la question fait produire
  (étiquettes, types, formats, énergies à trouver), la version complète dans la correction — sauf une compétence de
  LECTURE, qui se vérifie sur le document complet. `python3 _outils/controle_schema_sous_les_yeux.py` : 0 ✘ ; chaque ⚠
  (schéma nommé sans figure, schéma replié) se juge à l'œil : corrigé dans la page, ou, s'il est juste (question de
  connaissance, production de l'élève, chemin de menu…), nommé dans `JUGES` avec sa raison (`--juges` les relit). Une
  chaîne à compléter (`div.cac[data-cac]`) compte comme le schéma du bloc ;
- toute synthèse élève se lit par un élève de 6e et tient sur deux pages A4 (n°316, révisée le 29/10/2026) : carte
  « Ce que je dois retenir », puis chaque partie de l'exemple vers la règle (titre-question, exemple de la séquence en
  deux lignes, encadré « À retenir », le piège en une ligne), un seul lexique à la fin — voir le skill
  `synthese-vulgarisee` ; `python3 _outils/mesurer_impression.py <page>` : deux pages ; ancres `#partie-N` intactes ;
- squelette respecté : n°306 (22/09/2026) et n°311 (22/10/2026), voir le skill `sequence-pedagogique-engageante` ;
- chaque unité savante nommée en toutes lettres dans son activité, son tableau, sa question, son schéma : n°312
  (25/10/2026), `python3 _outils/controle_unites.py` ; un schéma reçoit sa ligne « Unités : … » par
  `python3 _outils/legende_unites.py`.

**Technique** :
- HTML valide, aucun lien local cassé, aucune erreur console ;
- calcul des notes exact, sauvegarde et reprise, exports, impression ;
- mobile, clavier seul, contrastes, `alt` des images ;
- page lisible sans Internet ;
- poids des médias : moins de 300 Ko par image, sauf justification.

**Évaluation** : bonnes et mauvaises réponses, question non répondue, pondération et /20, remise à zéro, cas limites, champs vides.

**Droits & sécurité** :
- `SOURCES_MEDIAS.md` complet et attributions affichées ;
- aucune donnée envoyée, aucun secret ;
- aucune correction sommative publiée ;
- aucune dépendance suspecte, aucune suppression non documentée.

## Lire un code de sortie (règles d'or n°47, 08/08/2026, et n°299, 19/09/2026)

- `0` : le contrôle a tourné et n'a rien à refuser. `1` : il a tourné et refuse. `2` : il n'a **rien pu vérifier**, il est en panne.
- Un vert ne compte que s'il annonce ce qu'il a lu (« 340 page(s) lues »). Un « 0 écart » sur 0 page est une panne, pas une réussite.
- Une trace Python ou `ERR_MODULE_NOT_FOUND` est une panne, même si la sortie vaut 1. On la note « non exécuté », jamais « refus ».
- Douze outils ne suivent pas encore la n°299 : sur une racine vide, ils sortent à 0 (mesuré le 23/10/2026, liste ci-dessous).
  Pour eux, lire le compte des entrées imprimé avant de conclure.
- Devant un rouge, vérifier d'abord que l'outil sait lire la page (n°50, 08/08/2026 ; n°270, 31/08/2026).

## Les contrôles de `_outils/`, par bloc

Lancer depuis la racine du dépôt. Python : `python3 _outils/<outil>.py`. Node : `node _outils/<outil>.mjs`.
« ⚠ 0 » signale un outil qui sort à 0 sur une racine vide.

**Pédagogie et forme de la page**

| Outil | Vérifie |
|---|---|
| `controle_squelette.mjs [--json] [chemin]` | n°306 et n°311 dans Chromium, onglet par onglet : ouverture, clôture Bonus → Bilan → QCM à la dernière séance, rien hors des panneaux, volet « Rappel » (D1 à D6). Les « à rédiger » (Bonus sans corrigé…) ne sortent qu'en `--json` |
| `verif_regles_audit.py [chemin]` | les règles mécanisables : n°23, 26, 29, 30, 31, 33, 34, 42, 51, 53, 54, 67, 298, 300, 301, 302, 304. **Sortie 0 même avec des ✘ : compter les ✘** |
| `controle_regle4.py` ⚠ 0 | « Prêt·e à t'entraîner » et Bonus présents, un seul bouton QCM, en fin de page. L'ordre est jugé par `controle_squelette` (son message de réussite dit encore l'ancien ordre) |
| `controle_navigation_seances.py` | chaque séance mène à la suivante (n°101, 21/08/2026) |
| `controle_hierarchie.py [chemin]` | n°307 (27/09/2026) : la hiérarchie se voit (listes en ligne, pavés) |
| `controle_gestes_outil.py` | l'encart « les N gestes » nomme l'outil de sa page et se place à sa porte |
| `controle_formulations.py` | « Ce que dit le programme » cite le programme mot pour mot |
| `controle_regles_visibles.py` | n°309 (21/10/2026) : aucune trace de la fabrique dans ce que lit l'élève ; depuis le 21/11/2026, ni note d'auteur (« Précision pédagogique », « Phrase élève à retenir », « Pour un débutant ») |
| `controle_page_ouverte.mjs [chemin…] [--axe] [--strict]` | **n°361, clé de voûte (21/11/2026)** : la page OUVERTE à 390 px — détails dépliés, corrections et aides affichées, `window.__toutOuvrir()` appelé si la page fabrique ses corrections par script. L listing qui défile (n°364 ; `pre`, `.programme`, `.code-box` et, depuis le 22/11/2026, tout bloc en chasse fixe qui garde ses lignes : `div.codebox`, `.prog`, `.terminal`…) · D la page qui défile de côté à 390 px (une formule ou un tableau qui ne se coupe pas ; un cadre qui défile lui-même n'est pas compté) · B bloc de programmation dessiné dans un SVG (n°308) · C même phrase dans 3 corrections ou plus (n°96) · A axe-core page ouverte (mêmes règles WCAG que `controle_axe.mjs`) · S, avec `--axe`, les cinq défauts de structure que `controle_axe.mjs` refuse au chargement (zone principale, ordre des titres, titre de niveau 1, en-tête de tableau, texte hors repère), ici page ouverte : un titre rangé dans une correction fermée ne se lit qu'ici. **L et B refusent (sortie 1) depuis le 22/11/2026, A depuis le 25/11/2026, S et D depuis le 26/11/2026** : à 0 sur les 342 pages, référence vide (n°273). C mesure ; `--strict` le fait refuser aussi. Un intitulé tout en gras ou un titre repris dans chaque correction n'est pas compté en C. Banc `tests_controle_page_ouverte.mjs` (27 points ; sans axe-core, il sort à 2) |
| `controle_zoom_espacement.mjs [chemin…] [--strict]` | **n°370 en essai (22/11/2026)** : la page à 200 % (fenêtre de 640 px) et avec l'espacement du texte WCAG 1.4.12 injecté — Z1 défilement de côté, E1 texte coupé ; cibles sous 24 × 24 px comptées. Mesure (sortie 0) ; `--strict` refuse. Banc `tests_controle_zoom_espacement.mjs` |
| `controle_reprise_espacee.py [chemin…]` · `mesurer_entrelacement.py` | **n°369 (clé de voûte) et n°372 en vigueur depuis le 03/12/2026, n°371 en essai** : une « 🔁 Reprise » `data-reprise` en tête de chaque séance ≥ 2, avant le rappel ; un champ `data-flou` au bilan (le contrôle sort à 1 au moindre manque ; `--mesure` pour compter seulement) ; un mode `data-mode="melange"` dans le QCM (mesure). Skill `reprise-espacee` |
| `controle_porte_sequence.py` | n°366 (21/11/2026) : chaque atelier, TP ou activité rangé dans le dossier d'une séquence est relié par une page `sequence*.html` du dossier ; référence vide depuis le 22/11/2026 (n°273) : toute page sans porte sort à 1 |
| `audit_aeration.py [--strict] [--phrases] [page…]` | 08/11/2026 (skill `texte-clair-et-aere`) : chaque légende et chaque correction est aérée — une partie par ligne, pas de bloc de plus de 35 mots sous une image ni de 45 mots dans une correction, pas d'idées cousues de « ; » ou de « → ». Mesure sur le site (sortie 0) ; `--strict` sur les pages du lot (sortie 1 s'il reste un écart). Une légende « collée » se règle par `aerer_legendes.py --ecrire`, une correction d'un seul tenant par `aerer_corrections.py --ecrire`. `--phrases` (15/11/2026, mesure hors `--strict`) : paragraphes de plus de 4 phrases, consignes de plus de 20 mots, explications de plus de 25 |
| `controle_consignes_a_la_ligne.py [--strict] [page…] [--json <f>]` | n°342 (18/11/2026) : chaque consigne donne une action par ligne — N1 deux étapes numérotées sur une ligne, N2 deux actions enchaînées (« ; », « puis », deux phrases à l'impératif), N3 deux actions jointes par « et » (à juger, hors `--strict`). Lit les éléments dont une classe nomme la consigne et les paragraphes qui commencent par « Consigne ». Mesure sur le site (sortie 0) ; `--strict` sur les pages du lot (sortie 1 sur N1 ou N2) ; banc `tests_controle_consignes_a_la_ligne.py` |
| `replier_captures.py`, `replier_bonus.py` `<page> [--ecrire]` | 08/11/2026 (skill `revision-sequence`) : les captures d'un geste, le Bonus se déplient à la demande ; rien n'est retiré. Pas des contrôles : des outils de la passe |
| `replier_fiches_activite.py [page…] [--ecrire] [--etat]` | 15/11/2026 (décision de Pascal) : la fiche de chaque activité (objectif, compétence, production attendue, ressources) se replie sous un résumé qui nomme ses rubriques ; rejouable, rien n'est retiré. Sans `--ecrire`, il dit ce qui reste à replier |
| `audit_densite_lecture.py [page…] [--blocs N] [--strict]` · `controle_voix_consignes.py [page…] [--strict]` · `controle_jetons_couleurs.py [page…] [--strict]` | **Clé de voûte n°378 (en essai, 05/12/2026)** : mots visibles par séance et par écran, minutes de lecture pure, blocs de 60 mots et plus sans visuel (n°377, n°380) ; consignes qui s'écoutent, boutons sans fichier, voix du navigateur seule (n°379) ; écarts à la palette `_outils/jetons/palette.json` (n°381). Mesures (sortie 0) ; `--strict` sur les pages du lot. Bancs `banc_densite_lecture.py`, `tests_controle_voix_consignes.py`, `tests_controle_jetons_couleurs.py`. Suivi des 60 séquences : `suivi_cle_378.py --ecrire` ; passe : skill `moins-lire-voir-entendre` |
| `mesurer_charge.mjs [page…] [--longs 30] [--json <f>]` | 08/11/2026 (skill `revision-sequence`) : au navigateur, à 390 px, les mots que l'élève voit à l'ouverture de chaque séance, mode essentiel compris ; `--longs` cite les blocs d'un seul tenant. Repère : 1 200 mots (10 min de lecture seule). Mesure, sortie 0 ; sortie 2 si aucune page lue |
| `controle_blocs_dessines.py` | n°308 (18/10/2026) : aucun bloc dessiné ; captures `bloc_vitta_*.png` déclarées, 300 Ko au plus — il lit le HTML : un bloc dessiné par script lui échappe, `controle_page_ouverte.mjs` (B) le voit |
| `controle_date_locale.py [chemins…]` | n°365 (21/11/2026) : la date du jour se construit avec l'heure du poste — jamais `toISOString().slice(0, 10)` (le lendemain après 20 h en Martinique) |
| `verifier_chaines_energie.py` | n°310 (21/10/2026) : les figures générées des chaînes d'énergie, dans Chromium (Playwright Python) |
| `controle_couverture.py` ⚠ 0 | le lot nomme le code qu'il prétend couvrir. Diagnostic, sortie toujours 0 (`controle_statut.py` est son module, sans point d'entrée) |
| `audit_cloture_sequence.mjs`, `audit_personne_eleve.mjs` | inventaires de la clôture (n°301) et de la personne (n°302). Mesure, pas verdict (0 / 2) ; `--csv` écrit dans `_outils/` |

**Technique**

| Outil | Vérifie |
|---|---|
| `controle_liens.py [--tout]` | liens et images locaux cités dans le source, ancres |
| `controle_atteignabilite.py` ⚠ 0 | chaque page est atteignable depuis `index.html` |
| `controle_fichiers_telechargeables.py` | chaque fichier nommé dans une page se télécharge d'un clic |
| `trois_lignes.py --etat [--strict]` | n°337 (17/11/2026) : chaque séquence s'ouvre sur « 🎯 Avant de commencer : trois choses à lire » (apprendre, savoir faire, réussir ; 1 à 3 lignes et 40 mots au plus par rubrique), avant la barre d'onglets. Mesure (⚠) pendant la généralisation ; `--poser` la pose |
| `corriger_billet.py [--ecrire]` | n°336 (17/11/2026) : le billet d'entrée a sa correction complète (la bonne réponse, le pourquoi de chaque leurre, tirés des `data-pourquoi` et confrontés au vérificateur). Sortie 1 tant qu'un billet en manque ; « refus » = le pourquoi des leurres reste à écrire |
| `controle_correction_illustree.py [--strict] [--juges] [chemin]` ⚠ 0 | n°336 (16/11/2026) : la correction se voit ; quand la réponse se dessine (schéma, chaîne, algorigramme, carte mentale…), elle montre le dessin. D1 ✘ (un schéma muet jamais montré complet) ; D2/D3 ⚠ (le dessin attendu absent de la correction, ou pas de correction) ; `JUGES` pour les blocs justes ; banc `tests_controle_correction_illustree.py`. En mode mission, la correction s'ouvre une fois l'activité vérifiée : `banc_generique.mjs` le refuse autrement |
| `controle_correction_complete.py [--strict] [chemin]` ⚠ 0 | n°332 (15/11/2026) : une activité qui fait produire avec un outil a une correction (K1), qui montre la production entière (K2), et donne son fichier (K3). ⚠ par défaut (sortie 0) ; `--strict` fait sortir à 1 sur K1 et K2, pour la vague ; banc `tests_controle_correction_complete.py` |
| `controle_boutons_vivants.py` ⚠ 0 | chaque bouton appelle une fonction qui existe dans sa page |
| `controle_verrous.mjs` | n°226 (31/08/2026) : aucun verrou expérientiel ouvert au chargement |
| `banc_effacement.mjs [--muet] [page ou dossier…]` | n°322, point 4 (20/11/2026), au navigateur : « effacer, c'est tout effacer ». Sur chaque page à bouton d'effacement, écrit un témoin dans chaque champ (exercices incrustés compris) et dans la mémoire du mode mission, efface, recharge ; refuse la page si quelque chose reste (clé du navigateur, champ, case, menu). Trois à quatre minutes sur tout le site ; sortie 2 si rien n'a été joué ; banc `tests_banc_effacement.mjs` |
| `banc_tout_effacer.mjs [--muet] [page ou dossier…]` | n°322, point 5 (Pascal, 23/12/2026) : « 🗑 Tout effacer », ce nom-là, à portée sur chaque séquence et chaque TP — page complète, puis mission aux écrans 1 et 3, ordinateur et téléphone. Le nom et la note se lisent aussi dans le source (`controle_sauvegarde_locale.py`). Un bouton qui n'efface qu'un morceau porte un autre nom (« 🗑 Effacer le dessin », « Effacer cet exercice »). |
| `controle_hors_ligne.mjs [--source]` | n°305 (21/09/2026) : aucune ressource chargée depuis Internet |
| `controle_impression.mjs` | rendu `media: print` : aucun texte sombre sur fond sombre ; sur une page qui porte la fiche papier, aucun texte sous 4,5 : 1 (25/10/2026) |
| `controle_contraste_liens.mjs [chemin]` | n°303 (21/09/2026) : chaque lien se lit (contraste) |
| `controle_axe.mjs [--muet] [chemin] [--json <f>] [--reference]` | 11/11/2026, au navigateur : axe-core (WCAG 2.0, 2.1 et 2.2 A/AA, bonnes pratiques) sur chaque page à 1 280 px. Refuse qu'une page porte PLUS de défauts graves (critical, serious) que `_outils/axe_reference.json` — **vide depuis le 25/11/2026** (0 nœud grave sur 410 pages) : tout défaut grave refuse. Depuis le 25/11/2026, quatre défauts de structure tombés à zéro refusent aussi : `landmark-one-main` (zone principale), `heading-order` (un titre ne saute pas de niveau), `page-has-heading-one`, `empty-table-header` ; depuis le 26/11/2026, `region` (texte hors repère) aussi. Le 26/11/2026, plus aucun défaut axe-core sur les 410 pages ; les autres défauts de structure (un titre vide…) restent mesurés, jamais refusés. `--reference` réécrit la référence, sur tout le dépôt, en fin de lot et après lecture de ce qui a changé. Demande le paquet `axe-core`, non versionné ; banc `tests_controle_axe.mjs` |
| `controle_debordement.py` | n°135 (second passage du 27/09/2026) : un tableau large défile au lieu de casser la page sur mobile |
| `controle_tactile.py` | 06/11/2026 : sur iPhone et iPad, chaque champ passe à 16 px au toucher (sinon la page zoome) ; « Aller au contenu » est le premier lien de la page ; les gabarits qui fabriquent des pages portent la règle |
| `onglets_clavier.py --etat --strict` | n°326 (17/11/2026, audit de `3e_C4.1`) : les onglets des séances se manient au clavier — ← → Début Fin, un seul onglet dans l'ordre de tabulation, chaque onglet relié à son panneau. Sans `--etat`, `--ecrire` pose le bloc sur les pages qui ne gèrent pas les flèches ; banc `tests_onglets_clavier.py` |
| `controle_code_colore.mjs [--muet] [dossier]` | n°13 (05/11/2026), au navigateur : chaque listing de programme ou d'algorithme, et chaque éditeur de code, est en couleurs comme dans un IDE |
| `controle_marqueurs.py` | pointes de flèche SVG mesurées en pixels |
| `controle_loupe.py` | n°92 : l'agrandisseur de chaque page est le v2, une seule fois (25/10/2026) |
| `banc_loupe.py [racine] [--captures <dossier>]` | n°92 au navigateur : un schéma SVG agrandi garde ses couleurs (écart mesuré), la légende ne recouvre pas l'image, à 1280, 390, 1920 px et 1280 px zoomé 150 % |
| `controle_lecteur_pas_a_pas.py` | décision 4b (25/10/2026) : chaque animation pas à pas utilise le lecteur commun (`_outils/lecteur_pas_a_pas/`), posé une fois, à jour |
| `animation_scenes/poser.py --verifier` | 04/12/2026 : chaque animation « par scènes » (`_outils/animation_scenes/`) est celle que sa fiche engendre (`animation.json`, `dessin.svg`), et le moteur est posé une fois, à jour |
| `lecteur_pas_a_pas/banc_lecteur.py [racine]` | chaque animation pas à pas, au navigateur : étapes, 390 px, mouvement réduit, voix sur le disque, impression, lien direct |
| `controle_competences.py` | n°314 (26/10/2026) : chaque code CRCN montré à l'élève porte son intitulé officiel ; la bulle d'une étiquette CRCN donne, pour chaque compétence, l'intitulé, la description du cadre et « Ici : » ; celle du socle, chaque domaine en toutes lettres |
| `intituler_codes.py [--ecrire] [--etat [--strict]]` | 17/11/2026 (demande de Pascal) : chaque étiquette de code du programme (« 3e_C4.1 », « 4e_C7.1 · C7.2 », « 5e_C9.1 → C9.3 ») dit sa compétence au survol — « Programme 2024 — code : intitulé », une ligne par code, intitulés de `data_competences.py`, OST en toutes lettres. `--ecrire` pose les bulles ; les générateurs de pages qui écrivent des étiquettes l'appellent avant d'écrire. Banc `tests_intituler_codes.py` |
| `controle_mode_essentiel.py [racine]` | n°29, au navigateur (26/10/2026) : le mode essentiel ne laisse aucune carte réduite à son titre |
| `controle_schemas.mjs [dossier…] [--planche <dossier>] [--json <fichier>] [--charge [n]]` | n°315 (28/10/2026), au navigateur : chaque schéma (fichier SVG ou SVG d'une page) — cadres qui se touchent, texte qui déborde, textes superposés, flèche qui traverse un cadre ou un texte, taille de police écrasée, étiquette de flèche collée à son trait (⚠ à moins de 6 unités, 15/11/2026), cadres alignés presque de même taille (⚠ écart de 2 à 10 %) et flèche réduite à sa pointe (⚠ moins de 12 unités ; 18/12/2026) ; classe du pire au meilleur, fabrique la planche de captures pour la revue à l'œil ; `--charge` (11/11/2026) liste les schémas les plus chargés — entités (cadres hors cellules de tableau et pastilles), flèches, mots — au-dessus du repère de 9 entités ou 12 flèches : une mesure, hors score et hors sortie ; banc `tests_controle_schemas.mjs` |
| `mesurer_voix.py [racine] [--muet] [--json <f>]` | 11/11/2026 : le débit de chaque voix d'animation pas à pas, étape par étape (mots prononcés ÷ durée du fichier `.ogg`, par ffprobe) ; nomme les étapes au-dessus de 170 mots/min. Mesure, sortie 0 ; sortie 2 si ffprobe manque ou si une étape n'a pas son fichier ; banc `tests_mesurer_voix.py` |
| `controle_impression_papier.py` | décision 1a (25/10/2026) : chaque séquence porte la fiche papier (`_outils/impression_papier/`), posée une fois, à jour |
| `impression_papier/banc_papier.py [racine] [--pdf <dossier>] [--filtre <texte>]` | chaque séquence imprimée en PDF A4, séance par séance : pages comptées, en-tête, une seule séance, aucun champ d'écran, aucun texte pâle, zéro erreur JavaScript |

**Évaluation (QCM)**

| Outil | Vérifie |
|---|---|
| `qcm_aides/poser.py --etat [--strict]` | n°337 et n°339 (17/11/2026) : chaque QCM a sa carte « Avant de commencer », les aides progressives (indice, règle, correction) et ses pièges. Généralisation achevée le 17/11/2026 (72 QCM sur 72) : en fin de lot, `--strict` (sortie 1 si un QCM n'a pas les trois) ; banc `tests_audit_double_regard.py` |
| `controle_memes_nombres.py [--strict]` | n°338 (17/11/2026) : N1 le QCM annoncé par la séquence ou le README a ce nombre de questions et d'illustrées ; N2 « au moins N » garde son N dans un bloc ; N3 le message du bilan n'est pas recopié d'un autre lot. Mesure (sortie 0) ; `--strict` sort à 1 |
| `controle_banque_qcm.py` ⚠ 0 | la ligne « Banque : … » dit ce que le QCM contient |
| `controle_effectifs_qcm.py` ⚠ 0 | le QCM dit vrai sur sa taille (manifeste, lexique) |
| `controle_entete_qcm.py` ⚠ 0 | titre, menu « Compétence à réviser » et pied de page sont ceux du lot |
| `controle_echantillonnage.py [chemin]` ⚠ 0 | n°202 (28/08/2026) : au moins 5 questions par code évalué. Ne prend pas `--muet` : il le lit comme un chemin |
| `controle_longueurs.py [chemin]` ⚠ 0 | la bonne réponse ne se devine pas à sa longueur. Même piège avec `--muet`. Place par longueur (15/11/2026, mesure) : la bonne réponse strictement la plus longue / la plus courte / au milieu, cible 15 / 15 / 70, ⚠ au-delà de 40 % de « la plus longue » ; même mesure dans les séquences avec `controle_ordre_propositions.py --longueur` |
| `controle_validations.py [--detail] [chemin]` | n°340 (18/11/2026) ; 17/11/2026 (skill `validations-qui-disent-vrai`, audit de `3e_C4.1`) : V1 ✘ un seuil codé (`valide: ok>=5`) qui contredit le critère annoncé (« 6 / 6 ») — sortie 1 ; ⚠ une tolérance non annoncée, une réponse changée qui garde la validation (V3), une réponse écrite validée sans relecture annoncée (V4), un simulateur qui ne dit pas qu'il est simplifié (V5) ; banc `tests_controle_validations.py` |
| `controle_verification_execute.py [--detail] [--strict] [chemin]` | n°333, mesurée le 22/11/2026 (skill `banc-essai-programme`, audits de `3e_C6.1`) : dans une page à éditeur de code (`#clTa`, `.editeur-py`), ✘ T une vérification qui juge le programme par des motifs dans son texte sans l'exécuter, ⚠ M qui exécute ET cherche des motifs (à relire : le motif décide-t-il ?), ✔ X qui exécute, ○ N sans vérification du code. Mesure (sortie 0) ; `--strict` refuse un ✘ T ; 2 si aucune page à éditeur lue. Banc `tests_controle_verification_execute.py` 12 / 12. Départ : 3 X, 0 M, 0 T, 4 N sur 7 pages |
| `banc_python/poser.py --verifier-tout` | 22/11/2026 : chaque page qui porte le petit Python des bancs d'essai (`<!-- banc-python v1 -->`) porte la version de la source `_outils/banc_python/banc_python.js` ; banc `node _outils/banc_python/tests_banc_python.mjs` (24 / 24) |
| `controle_propositions_indices.py [--detail] [chemin]` | n°341 (18/11/2026) ; 17/11/2026 (skill `propositions-sans-indice`) : dans les séquences, I1 ⚠ la bonne réponse seule à porter sa justification, I3 ⚠ le résultat attendu d'un calcul lisible dans une étiquette, I4 ✘ une échelle d'auto-positionnement dans le désordre (⚠ sans description) ; même banc |
| `controle_indices_qcm.mjs [--muet] [--strict] [chemin] [--json <f>]` | 11/11/2026 : la bonne réponse ne se devine pas à ses mots. Refuse une banque où un mot absolu (« toujours », « jamais »…) ne vit que dans les mauvaises réponses (95 % sur 12 au moins) ou dont plus d'une bonne réponse sur quatre est seule à reprendre un mot de l'énoncé ; liste les propositions fourre-tout (« les deux », « aucune des réponses ») sans les refuser. Ne voit ni l'indice grammatical ni les questions des séquences ; banc `tests_controle_indices_qcm.mjs` |
| `qcm_aides/indices_creux.mjs [--detail] [--strict] [chemin]` | 17/11/2026 (skill `propositions-sans-indice`, § 4) : dans chaque QCM, le pourquoi (`d`) de chaque mauvaise proposition, qui sert d'indice (n°339) — « ! » (un intrus-plaisanterie), vide, ou creux (moins de 25 caractères, « Rien à voir. »). `--strict` sort à 1 sur un « ! » ou un vide ; `--liste <qcm>` numérote les questions pour écrire les pièges |
| `verif_qcm_coherence.mjs <qcm.html…>` ⚠ 0 | réfutations alignées sur les propositions. Sans argument, il ne lit rien et sort à 0 |
| `audit_lisibilite_qcm.mjs` | n°300 (20/09/2026) : inventaire des propositions qui masquent la question (0 / 2) |
| `controle_cle_reponses.py [--detail] [--strict] [chemin]` | mesure en essai (veille du 09/12/2026) : la suite des bonnes réponses d'un QCM (`r`) ou d'une séquence (`const att`) ne dessine pas de motif — M1 série de 4, M2 escalier de 4, M3 alternance de 5, M4 bloc de 3 répété, M5 lettre majoritaire — contre le repère du hasard recalculé ; ⚠ au-delà de 95 % des clés au sort ; un escalier inhérent à l'exercice (étapes à ordonner) se lit avant d'être corrigé. 2 si rien n'est lu. Banc `tests_controle_cle_reponses.py` |
| `controle_definition_circulaire.py [--muet] [--strict] [dossier ou .json]` | mesure en essai (veille du 10/12/2026, skill `lexique-sequence`) : dans les `vocabulaire_<lot>.json` et le vocabulaire commun, la **première phrase** de chaque définition — D1 le mot défini (ou une de ses formes) dans sa définition, D2 ⚠ un mot de même racine, D3 ⚠ deux définitions qui s'appuient l'une sur l'autre, D4 ⚠ une définition qui ne dit que ce que ce n'est pas ; l'exemple après le deux-points et le sujet « Une innovation est… » ne comptent pas. `--strict` refuse dès un D1. 2 si rien n'est lu. Banc `tests_controle_definition_circulaire.py` |
| `controle_focus_visible.py [--muet] [--strict] [page ou dossier]` | mesure en essai (veille du 10/12/2026, WCAG 2.4.7) : dans les `<style>`, feuilles locales et `style=""` de chaque page, un `outline:none` / `0` que rien ne remplace — ni `box-shadow`, `border`, `background`, `text-decoration`, `filter`, `stroke` dans le bloc, ni une règle `:focus-visible` / `:focus` visible du même sélecteur (F1) ; `style="outline:none"` en ligne (F2) ; `onfocus="…blur()"` (F3). Le motif « `:focus{outline:none}` puis `:focus-visible{outline:…}` » est juste. 2 si rien n'est lu. Banc `tests_controle_focus_visible.py` |
| `controle_lisibilite_dys.mjs [chemin…] [--strict] [--muet] [--json f]` | mesure en essai (veille du 18/12/2026 ; British Dyslexia Association Style Guide, Inclusion Europe) : sur les styles calculés de chaque page élève — I1 une phrase (8 mots ou plus) en italique (hors `pre`/`code`), M1 une phrase (6 mots) en capitales (`text-transform` ou écrite ainsi), J1 un paragraphe justifié, L1 un paragraphe à l'interligne sous 1,3 (la médiane est donnée ; repère 1,5), S1 un texte souligné qui n'est ni un lien ni un bouton. `--strict` refuse I1, M1, J1. 2 si rien n'est lu. Banc `tests_controle_lisibilite_dys.mjs` |
| `controle_labos.py [--navigateur] [--detail] [page…]` | audit du 19/12/2026 (skill `labo-a-hauteur-d-eleve`) : sur chaque page de séquence — L1 dans un panneau de séance, rien d'interactif (volet, champ, bouton) avant le premier titre de la séance ; L2 un volet nommé « Labo… » / « Laboratoire… » (ou de classe `sc-lab`, `labo`) annonce « facultatif » et une durée en minutes ; avec `--navigateur` (Chromium, 390 px, volets ouverts, quelques minutes) L3 un bouton « Vérifier / Valider / Tester » d'un volet replié n'écrit pas sa réponse dans un élément masqué. **Ne voit pas** le niveau du labo, la justesse de son modèle, la durée réelle ; le contraste des volets ouverts reste à `controle_page_ouverte.mjs --axe`. Sorties 0/1/2 ; banc `tests_controle_labos.py` |
| `controle_propositions_jumelles.py [--muet] [--detail] [--strict] [chemin…]` | mesure en essai (veille du 20/12/2026 ; l'« effondrement des distracteurs » du cadre ReQUESTA) : dans chaque banque `const QUESTIONS` — J1 deux propositions d'une même question identiques une fois normalisées (casse, accents, balises, élisions, ponctuation finale ; les symboles d'un code comptent), J2 ⚠ deux propositions de quatre mots ou plus qui ne diffèrent que par un mot (sauf un couple contraire ou une valeur : « 20 Ah / 40 Ah » est un vrai choix), J3 ⚠ deux questions au même énoncé. `--strict` refuse dès un J1. 2 si rien n'est lu. Banc `tests_controle_propositions_jumelles.py` |
| `controle_image_qui_souffle.py [chemin…] [--strict]` | mesure en essai (relecture du thème 1, 21/12/2026) : dans chaque banque `const QUESTIONS`, I1 ⚠ la bonne réponse se lit dans l'image affichée avant la réponse, I2 ⚠ l'image est un corrigé, I3 ⚠ un mot en capitales dans la seule bonne réponse — une lecture de document légitime sort en I1 : à relire, pas à refuser ; banc `tests_controle_image_qui_souffle.py` ; skill `relecture-ligne-a-ligne` |
| `controle_symboles_algorigramme.py [fichier ou dossier…] [--texte]` | règle d'or n°393 (22/12/2026) : un algorigramme suit la norme ISO 5807 — D1 ✘ une entrée ou une sortie (lire, allumer, afficher) dans un rectangle, D2 ✘ un traitement (calculer, attendre) dans un parallélogramme, T1 ✘ une phrase « rectangle = action ». Ne voit pas les dessins faits par un script |
| `controle_correction_demontree.py [--liste] [--ecrire] [page…]` | 🔑 règle d'or n°394 (22/12/2026) : la correction démontre, le logiciel est guidé — D1 ✘ page pas à jour avec `demonstrations_*.json`, D2 correction sans raison, D3 « pourquoi » qui répète, D4 logiciel manipulé sans méthode, D5 ✘ majuscule perdue. D2 à D4 : le nombre par page (`demonstration/etat.json`) ne peut que baisser. Ne dit pas si la raison est la bonne ; banc `tests_controle_correction_demontree.py` ; skill `correction-demontree` |
| `demonstration/banc_questions.mjs [--liste] [--ecrire] [page…]` | n°394 : la correction donne la réponse de chaque question à choix, et celle que la page attend (Q1), dans la bonne correction (Q2) ; le nombre d'absentes ne peut que baisser (Q3) |
| `audit_design.mjs [pages…] [--strict] [--muet] [--json f] [--detail]` | mesure en essai (21/12/2026, skill `audit-design-neuf-regards` : Refactoring UI, typographie web, Krug/Nielsen, Norman, HIG, microinteractions) : à 390 et 1280 px, sur les styles calculés — T1 corps sous 16 px, T2 lignes de plus de 90 caractères au poste, T3 interligne sous 1,4, T4 plus de 8 tailles, T5 plus de 2 familles, H1 `h1` ≠ 1, H2 niveau inversé, C1 cibles sous 44 px (hors liens dans une phrase, cases dans leur étiquette), M1 commande sans nom, L1 lien invisible, S1 « Vérifier » sans `role=status`, D1 commandes au premier écran (repère 10), E1 espacements hors échelle de 4 px. `--strict` refuse T1, H1, M1. 2 si rien n'est lu. Banc `tests_audit_design.mjs` (17 cas). Un composant commun neuf : viser 44 px au toucher et l'échelle des tailles et des espaces |
| `voix_consignes/relire_dit.py [--proposer] [--strict] [chemin]` | n°379 en essai (veille du 09/12/2026) : avant la prise Piper, ce que la voix lirait mal dans le « dit » de chaque consigne — P1 pictogramme, P2 unité ou symbole (« °C », « % »), P3 sigle, P4 abréviation, P5 parenthèse à juger ; `--proposer` écrit un « dit » en toutes lettres pour les consignes à produire, sans toucher une prise faite. Banc `voix_consignes/tests_relire_dit.py` |
| `controle_question_seule.py [--strict] [--chantiers] [chemin]` | n°343, n°344, n°345 (21/11/2026, skill `question-qui-se-lit-seule`) : dans chaque QCM, S1 un code sans son nom (« S2 »), S2 un renvoi sans document (« du tableau »), S3 une autre année (n°304), S4 une notion affichée qui souffle la réponse, E1 une liste annoncée et tronquée — refus avec `--strict` ; D1 moins de six questions sur document, P1 une séquence sans billet de sortie (n°330) — chantiers, comptés ; N1 question négative, N2 double négation (09/12/2026) — mesure, comptés. 2 si rien n'est lu. Banc `tests_controle_question_seule.py`. Zéro refus ne dit pas que le QCM est bon : la suite se lit, question par question |
| `controle_annee_precedente.py [--muet] [chemin]` | n°304 sur toute la page (26/11/2026) : dans chaque page d'élève (séquence, QCM et sa banque, synthèse élève, atelier, cahier, TP), une phrase qui nomme une année antérieure au niveau de la page et A s'adresse à l'élève au passé (« tu as vu », « souviens-toi »), B en fait un souvenir commun (« comme en 5e », « Rappel de 5e », « l'an dernier tu… »), ou C donne un objet de cette année comme connu (« le lampadaire de 5e »). Permis : la forme prudente (« peut-être… sinon »), la progression du programme au présent, un lien de rattrapage, l'histoire d'un objet. Une séquence découpée en pages engendrées porte son billet de sortie sur la dernière page (P1 de `controle_question_seule.py` le sait). Sortie 1 au premier défaut, 2 si rien n'est lu. Banc `tests_controle_annee_precedente.py` |
| `balayer_questions_qcm.mjs [--muet] [--apres] [chemin]` | n°343, n°345 (21/11/2026), au navigateur : chaque question de chaque QCM jouée à 390 px — B1 la page plus large que l'écran, B2 une figure non décodée, B3 sans description, B4 un document de QCM sous 300 px, B5 une erreur ; `--apres` joue une réponse fausse et mesure les trois écrans de l'aide. Sortie 1 si une question est en écart, 2 si aucun QCM n'est lu. Banc `tests_balayer_questions_qcm.py` |

**Droits & sécurité**

| Outil | Vérifie |
|---|---|
| `controle_medias.py` | provenance de chaque image (`SOURCES_MEDIAS.md`), images inemployées. **Ne juge pas le poids** |
| `controle_cadres.py` | aucun `<iframe>` vers fr.vittascience.com (le site refuse d'être encadré) |
| `controle_rapports_tests.py` ⚠ 0 | un rapport de tests qui cite un script le livre |

`audit_conformite.py` (règles RC-1 à RC-6 du lot 0) lit le répertoire courant et sort à 0 sur une racine vide. Ce n'est pas un contrôle de fin de lot.

**Dans le navigateur, ce que la lecture du HTML ne voit pas** : skill `balayage-navigateur` (claude.ai). Il repère les images non décodées,
les 404 (y compris les adresses fabriquées par script), la casse des noms de fichiers et les erreurs JS et console. Le lancer après
`controle_liens.py` et `controle_atteignabilite.py`. Il ne voit pas ce qui n'apparaît qu'après un clic : ça relève des bancs du lot.

**Prérequis.** Les `.mjs` en navigateur et `verifier_chaines_energie.py` demandent Playwright et Chromium. Sans le paquet `playwright`
pour Node, les `.mjs` tombent en `ERR_MODULE_NOT_FOUND` (constaté le 23/10/2026 en session cloud) : c'est une panne, à noter « non exécuté ».
`controle_axe.mjs` demande en plus le paquet `axe-core` (licence MPL-2.0, non versionné dans le dépôt) : `npm install axe-core` dans le dossier
parent du dépôt, ou `AXE_CORE=/chemin/vers/axe.min.js`. Sans lui il sort à 2 (en panne), jamais à 0.

**Le mouvement** (veille du 16/11/2026) : `python3 _outils/controle_mouvement.py <dossier du lot>` — ⚠ M1, une animation
sans repli « moins de mouvement » ; ⚠ M2, une boucle sans fin qu'aucun bouton n'arrête. Sortie toujours 0 : c'est une
mesure, à citer dans le rapport ; banc `tests_controle_mouvement.py`.

## Hors outils : bancs du lot et vérifications à la main

- Bancs du lot (`tests_<lot>.mjs` ou `.py`), lancés comme on les lance vraiment, en sous-processus (n°299, second corollaire).
  Ils couvrent la sauvegarde et la reprise, les exports, les verrous, le sélecteur de parcours (n°122, 21/08/2026), le clavier
  et 390 px. Ils testent la page telle que le navigateur la rend (n°49, 08/08/2026).
- Scénarios de notes : trois jeux de réponses connus par évaluation, avec le score attendu calculé à la main dans le rapport et rejoué
  par le banc (par exemple 32/32 → 20,0/20, 16+16 → 10,0/20, 8+8+16 non répondues → 5,0/20).
- **Les bancs des sous-dossiers de `_outils/`**, qui ne s'appellent pas `controle_*` et qu'une boucle sur
  `_outils/controle_*.py` ne lance donc pas (22/11/2026 : deux refus vus seulement après la fusion de #886) :
  `node _outils/qcm_aides/banc_aides.mjs <qcm.html>` · `python3 _outils/impression_papier/banc_papier.py <dossier>` ·
  `node _outils/mode_mission/banc_generique.mjs <page>` (et `banc_editeur`, `banc_barre`, `banc_defaut`, `banc_ancre`, `banc_rail_long`) ·
  `node _outils/banc_effacement.mjs <pages>` · `python3 _outils/banc_loupe.py <dossier>` · `python3 _outils/tests_ecrit_brevet.py <page>`
  · `python3 _outils/eleve_qui_ne_lit_pas.py <page>` · `node _outils/banc_python/tests_banc_python.mjs` si la page porte le banc-python.
  Pour n'en oublier aucun : `find _outils -name 'banc*' -o -name 'tests_*' | grep -v node_modules`.
- Poids des images, à la main : `find <dossier du lot> -type f \( -name '*.png' -o -name '*.jpg' -o -name '*.jpeg' \) -size +300k`.
- Aucun outil du dépôt ne valide le HTML, ne vérifie le parcours au clavier seul ni ne cherche les secrets : les faire à la main, ou les lister comme restants.

### La revue d'écran en trois tours (décision de Pascal, 07/11/2026)

Un contrôle mesure ce qu'on lui a appris à mesurer ; une capture montre ce à quoi personne n'avait pensé (pilier 2, point 6
de `_outils/METHODE.md`). La méthode capturait déjà ; elle ne bouclait pas. Idée reprise de l'inspection du skill externe
« Taste Skill » du 07/11/2026 (refusé, voir `SKILLS_AUDIT.md`) et réécrite de zéro pour le dépôt — aucun code tiers.

1. **Capturer** chaque page élève du lot, telle que le navigateur la rend, à **390 px** et à **1 280 px**, au premier écran
   et sur chaque bloc dont la forme a changé (les captures vont dans `_outils/captures_<sujet>_<date>/`, comme les vagues
   précédentes).
2. **Regarder** les captures — vraiment, avec l'outil de lecture d'image — et nommer **les trois pires défauts**, dans
   l'ordre : ce qui empêche de lire ou de répondre, puis ce qui gêne, puis ce qui est laid. Un défaut nommé dit la page,
   la largeur, l'endroit, et ce qu'on voit (« à 390 px, la `<legend>` passe à la ligne et coupe le bord du `<fieldset>` »).
3. **Corriger** ces trois-là, pas davantage, puis **recapturer** à la même position de défilement.
4. **Trois tours au plus.** Au troisième, ce qui reste est écrit dans le rapport du lot comme restant, avec sa capture ;
   on ne prolonge pas la boucle, on livre.
5. Les captures du premier et du dernier tour vont dans la description de la PR (deux images de la même question, même
   position de défilement), et le rapport de tests dit combien de tours ont été faits et ce que chacun a corrigé.

Ce que la boucle ne remplace pas : les contrôles de `_outils/` (ils passent avant), les bancs du lot, et le regard de Pascal.
Ce qu'elle n'est pas : une « direction artistique » — la forme des pages est fixée par les règles d'or (n°306, n°311, n°315),
la boucle corrige des défauts, elle ne choisit pas un style.

## Sortie obligatoire

- `rapport_tests_<lot>.md` dans le dossier du lot :
  - chaque contrôle exécuté, avec son code de sortie et son périmètre (pages lues) ;
  - les scénarios de notes ;
  - ce que la suite ne couvre pas ;
  - les contrôles **non exécutés**, chacun avec sa raison.
  - Il ne cite que des scripts livrés (`controle_rapports_tests.py`).
- Le manifeste du lot (`manifest_lot_*.json`) et l'entrée au journal : voir `_outils/METHODE.md`, « Le lot est un ensemble INDIVISIBLE ».
- Puis la livraison, par le skill `livraison-depot-cycle4` : régénération, branche, PR sous garde-périmètre. Depuis la règle d'or n°5
  amendée (30/07/2026), Fable pousse sa branche et ouvre sa PR ; le colis (bundle → Downloads) est le plan B.
  Depuis le 21/11/2026 (n°5 amendée), **une PR de thème (`theme-1/2/3` dans la branche) se fusionne seule dès que
  `perimetre` est vert** : tout ce qui doit partir (accès rapide, index, audit, journal) est dans la PR AVANT de l'ouvrir ;
  un choix pédagogique que Pascal doit lire d'abord part avec l'étiquette `attendre-Pascal`. Les PR transversales
  (`fable/<slug>`) restent à sa fusion.

## Critères de réussite

- Aucun contrôle bloquant en échec non corrigé.
- Aucun contrôle en panne (sortie 2, trace, module manquant) compté comme vert.
- Tout contrôle non exécuté est listé explicitement comme « restant à faire », jamais passé sous silence (n°47).

## Complément C1 proposé — contrat de recette du composant commun Mission (01/01/2027)

Quand Pascal impose une validation page pilote puis contrôle indépendant, cette décision prime sur l'autofusion habituelle. Réserver la page ET les fichiers communs/manifeste/journal sur relais, figer le head et la base, travailler sur une copie isolée, **une page par PR brouillon**. Une nouvelle page commence seulement après le contrôle indépendant du head exact et l'accord de Pascal ; une garde verte seule ne vaut pas fusion. Ne pas retoucher les bonnes parties hors périmètre, même si l'on trouve un défaut hérité. Si la base/head bouge, réconcilier avant nouveau contrôle.

- Configuration opt-in par page, source commune unique : réutiliser le composant par options/attributs ciblés au lieu de copier son JS/CSS. Préserver le moteur, les champs, les ancres, les ressources et le travail. Ne migrer aucune page déjà validée sans mandat. Si le composant change, inventorier **tous ses consommateurs**, reprendre le même banc sur chacune des pages déjà validées et re-hacher les dépendances communes ; pas d'élargissement de la retouche HTML. Si le composant est à l'octet identique, la recette indépendante antérieure reste pertinente pour ces pages.
- Tester la surface rendue en conditions isolées : 390×844 et 1280×900, écran par écran (ID moteur, ordre, titre, question, données, champs, boutons actifs). Ne compter ni écran sans test comme vert ni une chaîne HTML comme un bouton joué. Mesurer G1 question/choix, G2 dernier choix/message selon les deux skills partenaires ; vérifier le premier rendu des captures, le tableau masqué localement, le titre sémantique, l'accueil, erreur et correction, retour page complète, rotation, reprise d'une réponse + étoiles.
- Produire le rouge puis le vert sur l'anomalie ciblée ; préserver les résultats verts existants ; nommer les défauts déjà présents qui n'ont pas bougé. Table de recette : pour chaque largeur et screen ID, mesures avant/après, captures ciblées sur le premier affichage puis feedback après erreur/juste, N/A explicite quand pas de QCU. Pour un groupe, identifier les sous-questions et le retour réellement associé ; pas de fausse mesure sur un nœud masqué.
- Recalculer le manifeste depuis les octets finaux et contrôler intégralement contre l'arbre final (`site-hors-ligne`). Vérifier le diff exact par chemin et SHA, la garde sur le head final, le signal relais et la remise des preuves. Un nouveau contrôle sur un head différent est nécessaire. Distinguer une recette locale, l'avis indépendant et l'autorisation de fusion.
- Non testé = nommé : téléphone physique, TNI/postes collège, impression, lecteur d'écran, écoute audio effective, ouverture dans le logiciel natif. Aucun résultat de classe inventé.

**Cas réel à retenir** : #1993 serre : 61 écrans, 122 signatures ; #1994 lampadaire : 86 écrans par taille (172), composant étendu puis serre rejouée avec mêmes écarts et 4 lots offline. V2 lampadaire : composants inchangés, trois blobs seulement d'écart avec V1, 172 signatures sauf titres explicitement corrigés, six lots offline, 1332 empreintes exactes. La proposition de ce contrat est C1 en essai : ne pas inventer un nouveau numéro de règle d'or ni modifier le socle actif avant harmonisation.
