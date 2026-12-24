---
name: sequence-pedagogique-engageante
description: Construire une séquence de technologie cycle 4 sur le squelette unique du dépôt (règle d'or n°306, vérifié par _outils/controle_squelette.mjs). À utiliser pour toute création ou refonte de séquence, avant d'écrire la moindre ligne de HTML.
---

# Séquence pédagogique engageante (squelette du dépôt)

Mis à jour le 23/10/2026 (inventaire des skills) : aligné sur le journal jusqu'à la règle d'or n°311 ; le 04/11/2026,
la fin des vagues « onglets + volet » et D6 obligatoire.

Le journal fait foi (règle d'or n°10). Pour le texte complet d'une règle, chercher « Règle d'or n°NNN » dans
`JOURNAL_DES_DECISIONS.md`. Ce skill fixe la forme. Le fond pédagogique reste la décision de Pascal.

## Avant d'écrire : les sept clés de voûte (21/11/2026)

Cadrer la séquence en une ligne par clé, puis la valider avec la checklist et la grille sur 100 du skill
`cadrage-cles-de-voute` : squelette (n°306) · rappel avant d'exiger (n°87, n°311) · trois lignes (n°337) · une
question se lit seule (n°343) · choisir n'est pas expliquer (n°346, tâche finale : skill `tache-finale-redigee`) · un
score dit quoi reprendre (n°347) · le document parle la langue du cours (n°348). Avant livraison, une page à boutons
radio passe `_outils/eleve_qui_ne_lit_pas.py` (n°360, skill `eleve-qui-ne-lit-pas`).

## Référence

- **Squelette** : règle d'or n°306 (22/09/2026), amendée par la n°311 (22/10/2026). On le vérifie à l'écran avec
  `node _outils/controle_squelette.mjs [chemin]` (Chromium, onglet par onglet, défauts D1 à D6).
- Séquence modèle : 5e_C3.1 (décision de Pascal du 23/10/2026) — pilote de la n°311 ; le squelette n°306 et controle_squelette.mjs restent la référence vérifiable.
  Fichier : `theme-1-objets-systemes-usages-interactions/C3-caracteriser-et-choisir-un-objet-ou-un/5e/5e_C3.1/sequence_5e_C3.1-C3.4_shanghai.html`
  (banc `tests_regle_311_5e_C3.1.mjs`).
- Ne pas recopier du modèle ce qu'il ne respecte pas encore (relevé du 23/10/2026) :
  - la carte « 📚 Le référentiel de la séquence — en toutes lettres » **à découvert** (depuis le 07/11/2026 elle
    revient sur la page, mais repliée : `details.referentiel-replie` fermé, n°298 amendée) ;
  - un Bonus sans corrigé, annoncé « sans vérificateur » (contraire aux n°86 et n°301) ;
  - l'absence de bloc « 🔄 Avant de commencer » ;
  - des étiquettes sans `title` ni `aria-label` (n°44) ;
  - un `<summary>` au vouvoiement (n°302).
  Le modèle ne montre ni sélecteur de parcours ni lexique par séance : les exemples sont plus bas.
- Le Jardin connecté `4e_C6.2` n'est plus une référence. `verif_regles_audit.py` y relève neuf manquements
  (n°26, 29, 30, 31, 34, 298, 300, 301, 304).

## Ouverture : visible à la séance 1, repliée à partir de la séance 2

Dans l'ordre :

1. Titre `<h1>` et mission en une phrase (n°4, 24/07/2026).
2. Barre d'outils : imprimer, « 🗑 Tout effacer » (ce nom-là, sur toutes les pages : n°322, point 5), mode essentiel (n°29, 08/08/2026).
3. Ligne d'étiquettes sous le titre (niveau, codes, socle et CRCN, durée). Chaque étiquette a un `title` et un `aria-label`
   (n°44, 08/08/2026, maintenus par la n°298). Sur la page élève, le référentiel à découvert se limite à cette ligne ; juste
   dessous, un dépliant `details.referentiel-replie` **fermé** porte la copie de la carte de la synthèse professeur
   (n°298 amendée le 07/11/2026 : au doigt, une infobulle ne se survole pas ; outil `_outils/replier_referentiel.py`). Une compétence du
   CRCN s'y lit **en toutes lettres** — « 🎯 CRCN 1.3 Traiter des données — Niv. 2 », jamais « CRCN 1.3 » ni « CRCN » seul —
   et sa bulle (`title`) a trois étages par compétence : « CRCN 1.3 Traiter des données — niveau 2. », « Le cadre : « … » »
   (la description officielle, mot pour mot), « Ici : » ce que l'élève en fait dans CETTE séquence, à la deuxième personne,
   écrit à la main d'après les activités. Une compétence sans activité qui la travaille n'a pas de « Ici » : elle ne va pas
   sur l'étiquette (n°7). Une étiquette du socle garde ses codes, sa bulle donne chaque domaine en toutes lettres ; la durée
   est une étiquette « ⏱ 3 séances de 55 min » ; Nom, Prénom, Classe viennent juste sous les étiquettes — pas de carte
   « En-tête pédagogique » (n°314, 26/10/2026 : `python3 _outils/nommer_competences.py <page>` écrit les deux premiers
   étages, puis `python3 _outils/controle_competences.py`).
   Même règle pour un code CRCN dans un titre d'activité ou une consigne. Les cartouches complets (n°7) vont dans la
   synthèse professeur.
3 bis. « 🎯 Avant de commencer : trois choses à lire » (n°337, 17/11/2026, demande de Pascal) : la première carte du volet
   `#ouverture`, juste après les étiquettes — 📚 ce que tu vas apprendre, 🛠 ce que tu dois savoir faire, ✅ comment
   réussir, dans la langue de l'élève, de une à trois lignes chacune. Skill `avant-de-commencer-trois-lignes` ; outil
   `python3 _outils/trois_lignes.py --poser <page> trois_lignes_<lot>.json`.
4. « 🔄 Avant de commencer : ce que je vérifie » (n°304, 21/09/2026, titre choisi par Pascal) : les compétences qui
   devraient être en place, avec leurs codes. Chacune a un moyen de la rattraper : lexique, capsule « Je révise » ou fiche.
   Jamais « tu as fait », que ce soit l'année précédente ou plus tôt dans l'année. Une séquence de la même année se cite au conditionnel.
5. Situation déclenchante : concrète, crédible, sans solution donnée, illustrée (SVG original de préférence).
6. Problématique ouverte, plus un problème intermédiaire par séance.
7. Hypothèse de départ : champ enregistré, avec sa version étayée (n°31, 08/08/2026).
8. « Je serai capable de… » (n°302, 20/09/2026 ; n°306) : voir l'avertissement ci-dessous.
9. Billet d'entrée sans note (n°26, 08/08/2026).

À partir de la séance 2 (n°311) : titre sur une ligne, mission en une phrase, barre d'outils. Vient ensuite
`<details class="rappel-ouverture">` « 📖 Rappel : la situation et ton hypothèse », qui contient les étiquettes et tous les blocs
d'ouverture, puis la séance. À la séance 1, le volet est ouvert et n'a pas de bouton. Ensuite, il est replié derrière un
`<summary>` visible. Sans JavaScript et à l'impression, tout s'affiche. L'ouverture est repliée, jamais supprimée.

**Toute séquence est à onglets** (vagues du 31/10 au 04/11/2026, sur le pilote 4e_C8.1) : `controle_squelette` refuse (D6)
une page sans onglets, sauf si elle le déclare et dit pourquoi — `<meta name="sequence-sans-onglets" content="la raison">`,
aujourd'hui seulement les quatre pages de la station 3e_C9.2, engendrées depuis la page tout-en-un. Ce que les vagues ont fixé :
- les blocs sont **déplacés, jamais réécrits** ; le découpage suit les durées écrites sur les activités ;
- **hors du volet**, ce qui sert à chaque séance : mission, identité, barre d'outils (au moins « 🖨 Imprimer / PDF » : le
  banc n°311 l'exige), sélecteur de parcours, progression ;
- **« 🗺 Où j'en suis »** est un `<details>` ouvert à la séance 1, replié dès la séance 2 derrière une ligne qui garde le
  compte (« 2 / 6 activités validées ») ;
- **un outil commun à plusieurs séances** (simulateur, banc, établi) reste un seul nœud : dans l'activité qui le présente,
  puis après l'en-tête des autres séances qui s'en servent, absent de celles qui ne s'en servent pas ; jamais au-dessus des
  onglets ni entre les onglets et les panneaux (D5) ;
- **la sécurité reste visible** : l'encadré est dans le volet, et l'en-tête des séances où l'on manipule la redit en une
  ligne, avec un lien qui ouvre le volet ;
- **sans JavaScript**, une classe `js-onglets` absente : toutes les séances s'affichent à la suite.

⚠ **Référentiel : tension entre la n°298 et la n°306, relevée le 23/10/2026.**
- La n°298 (15/09/2026) retire de la page élève le référentiel « en toutes lettres » : codes, formulations du BO, socle, CRCN.
  `verif_regles_audit.py` refuse la classe `referentiel-card` et les cartes titrées « Référentiel… »,
  « Ce que dit le programme… » ou « Compétences & connaissances… ».
- Le référentiel complet va dans la synthèse professeur, recopié sans réécriture, dans un `<div class="bloc referentiel-eleve">`
  placé en tête. Il est accompagné de la phrase qui distingue le BO n°9 du 29/02/2024 de la codification interne du dépôt.
- La n°306 garde pourtant un bloc « Je serai capable de… » dans l'ouverture. Au 23/10/2026, aucune page ne porte ce bloc
  sans la carte que la n°298 refuse.
- **Tranché le 07/11/2026 (n°298 amendée)** : la carte revient sur toutes les pages qui l'avaient perdue, **repliée** dans
  un `<details class="referentiel-replie">` fermé par défaut, juste sous la ligne d'étiquettes, copie du bloc
  `referentiel-eleve` de la synthèse professeur (qui reste la référence). L'élève ne la lit pas sans le vouloir, le
  professeur l'ouvre d'un tap. Masquée en mode essentiel et à l'impression. `verif_regles_audit.py` accepte le dépliant
  fermé et refuse un dépliant livré `open`. Outil rejouable : `python3 _outils/replier_referentiel.py` (`--etat` pour voir).
  Une page neuve naît avec ce dépliant ; les pages engendrées (ateliers) l'attendent de leur générateur.

## Séances

- Onglets `.seance-tab`, panneaux `.seance-panel`, barre `role="tablist"`. Après la barre d'onglets, tout élément visible est
  dans un panneau (défaut D5). Seuls font exception le tableau de bord des tâches (n°30), `.seance-avis`, le pied de page et le volet de la n°311.
- Pour chaque séance : question directrice, durée, objectif, organisation, matériel, consignes et activités alternées
  (observation → investigation → manipulation ou simulation → conception → test → argumentation). Ajouter les productions
  intermédiaires, les aides de niveau 1 et 2 (`details.aide1`, `details.aide2`) et les critères de réussite.
- La fiche de chaque activité (objectif, compétence, production attendue, ressources) se range dans un
  `<details class="fiche-activite">` fermé, sous le titre de l'activité, avec un résumé qui nomme ses rubriques
  (décision de Pascal du 15/11/2026 : la consigne dit déjà quoi faire). Outil rejouable :
  `python3 _outils/replier_fiches_activite.py <page> --ecrire` ; un exercice d'atelier incrusté reçoit la même chose de
  son générateur (`incrustations.py`). Elle ne s'imprime pas (un dépliant fermé ne sort pas sur la fiche papier).
- Durée : la somme des activités plus la marge de service tient dans le temps disponible (n°23).
- Chaque production demandée a son champ (n°67) et, si elle est écrite, sa version étayée (n°31). Son corrigé complet
  est replié et vient après l'activité (n°43).
- Une production faite avec un outil (draw.io, Impress, tableur, Vittascience, éditeur Python…) : son corrigé **montre la
  production entière, telle que l'outil la rend** (export, capture, ou dessin de même géométrie que le fichier fourni),
  et **donne le fichier corrigé** à télécharger. L'élève qui découvre l'outil n'a aucune autre référence (n°332,
  15/11/2026 ; `python3 _outils/controle_correction_complete.py`).
- Question à choix : `<fieldset class="qcm-groupe">`, énoncé dans la `<legend>`, un `input type="radio"` par proposition avec
  son `<label for>`, le même `name` pour tout le groupe, et le texte de la proposition comme `value`. Jamais de `<select>`
  (n°300, 20/09/2026 ; le gabarit est au journal).
- En tête de panneau, le lien « 📖 Les mots de cette séance » quand le lot a son lexique par séance (voir plus bas).
- La séance se termine par un bouton vers la suivante, nommé par sa destination (n°101, 21/08/2026).

## Clôture : à la dernière séance seulement, dans son panneau

Règles d'or n°301 (20/09/2026) et n°306. Dans cet ordre, et aucun travail demandé après le bilan :

1. « 🎁 Bonus (facultatif — hors parcours obligatoire) » : des champs de réponse et un corrigé replié (n°86, 10/08/2026).
   Un Bonus qu'on peut seulement lire n'est pas un Bonus.
2. Bilan :
   - retour à l'hypothèse de départ ;
   - métacognition, sous forme d'une question sur la démarche (ce qui m'a surpris, où j'ai hésité, ce que je dois revoir).
     Le titre « Comment j'ai travaillé » est permis, pas obligatoire ;
   - « Je me positionne » sur les codes réellement travaillés. On ne se positionne pas avant d'avoir travaillé.
3. « 🧠 Prêt·e à t'entraîner ? » : nombre de questions, nombre de questions illustrées, un seul bouton vers le QCM du lot (n°4).
   C'est un renvoi, pas un travail.

La synthèse « à retenir » se place avant le Bonus (pratique de `3e_C5.1` et `3e_C7.4`).

## Trois façons de vivre la séquence (règles d'or n°3 et n°122)

- Elle s'applique, quand c'est possible, à toute séquence avec matériel, logiciel ou manipulation (n°3, fondatrice, 23/07/2026) :
  - 🅰 matériel réel, en très basse tension uniquement ; un lot réseau ne branche rien sur le réseau pédagogique (extension du 08/08/2026) ;
  - 🅱 simulation ou logiciel, gratuit et sans compte de préférence ;
  - 🅲 sans matériel : tout est dans la page. Les trois voies visent les mêmes objectifs, et 🅲 est un chemin complet.
- Ce sont trois parcours, pas trois paragraphes (n°122, 21/08/2026). Mettre un sélecteur en tête de page : boutons `.parcours-btn`
  (`data-choix="a|b|c|tous"`, `aria-pressed`). Les éléments d'une voie portent `data-parcours="a|b|c"`. Le choix masque les
  autres voies, il est mémorisé et réversible. Chaque voie s'imprime seule (n°102).
- Exemple qui fonctionne : `3e_C9.1` (`sequence_3e_C9.1_variables_types_systemes.html`), éprouvé par `tests_3e_C9.1.mjs`.
  Un sélecteur sans aucun `data-parcours` dans la page ne masque rien (n°136) : vérifier son effet à l'écran.
- Le sélecteur et le volet de la n°311 cohabitent depuis le 31/10/2026 (3e_C9.1, 4e_C9.1, 5e_C9.1, 3e_C9.2, puis le pilote
  4e_C8.1 et les vagues C7) : le sélecteur reste **hors** du volet, visible à chaque séance, et tient sur deux lignes de
  boutons à 390 px. Le banc n°311 de ces pages en fait foi.
- L'encadré « Choix de l'outil » se place avant les voies, et les voies avant les séances. Si la séquence est débranchée par nature,
  omettre les voies et le justifier dans la fiche pédagogique.

## Matériel

- `inventaire_materiel.csv` donne le statut de chaque matériel. Une ligne y est périmée : l'imprimante 3D, encore
  « MATÉRIEL À CONFIRMER », est confirmée depuis le 02/09/2026 (règle d'or n°281) :
  - modèle FlashForge Adventurer 5M Pro, volume utile 220 × 220 × 220 mm ;
  - PETG en classe ; ASA seulement hors présence d'élèves.
- L'imprimante papier est une HP Color LaserJet Pro MFP 3302sdw. Les multimètres restent à confirmer.
- Marquer tout matériel non confirmé « MATÉRIEL À CONFIRMER — prévoir une alternative par simulation » et prévoir une voie 🅱 ou 🅲.

## Lexique par séance

- Consigne de Pascal du 24/09/2026, au journal (ce n'est pas une règle numérotée) : tout terme technique ou un peu compliqué va au lexique.
- Écrire `vocabulaire_<lot>.json` à côté de la séquence, une entrée par mot : `{mot, formes[], definition, seance: "sN" ou "ouverture", source}`.
  Pour les mots de base (objet technique, OST…), renvoyer à `_outils/vocabulaire_commun.json` avec `"commun": true` et un `"exemple"`.
- Générer le lexique : `python3 _outils/generer_lexique.py <dossier du lot>`. Il refuse un mot absent de sa zone, une entrée sans source
  et une définition qui contredit le « à retenir » d'un QCM (entrée du 23/09/2026).
- En tête de chaque panneau, mettre le lien « 📖 Les mots de cette séance » vers `lexique_<code>.html#seance-sN`. C'est déjà fait dans
  3e_C1.1, 4e_C1.1, 4e_C9.1 et 5e_C9.1.

## Programmes en blocs, chaînes d'énergie

- Un programme en blocs montré à l'élève est une capture réelle du logiciel, avec le programme construit et exécuté
  (n°308, 18/10/2026 ; n°94). Ce qui ne peut pas être capturé devient un algorigramme, du pseudo-code ou un tableau, jamais
  des blocs dessinés.
- Contrôle : `python3 _outils/controle_blocs_dessines.py`. Il vérifie les captures `bloc_vitta_*.png` de classe `bloc-capture` :
  300 Ko au plus, `alt` d'au moins 20 caractères, déclarées « Capture d'écran réelle » dans `SOURCES_MEDIAS.md`.
- Pour une chaîne d'énergie, appliquer le skill `chaine-energie-fonctionnelle` (n°310, 21/10/2026). Il conserve la convention n°6 :
  l'information en haut, l'énergie en bas, l'ordre qui descend.

## Différenciation, synthèse, contextes

- Prévoir les aides de niveau 1 et 2, la version étayée (n°31), le mode essentiel (n°29), la version sans matériel, la simulation
  et les adaptations EBEP. Les aides guident, elles ne font pas à la place de l'élève.
- Synthèse élève du lot : notions, vocabulaire FR + EN (capteur—sensor, actionneur—actuator, réseau—network, donnée—data, boucle—loop…),
  schéma, exemple, erreurs fréquentes.
- Démarche de projet en 12 étapes (du besoin au bilan réflexif), selon le thème. Interdisciplinarité facultative (type EPI).
- Contextes à privilégier quand ils sont pertinents, jamais plaqués : le collège, Sainte-Luce, Fort-de-France, la Martinique,
  cyclones, solaire, eau, agriculture, objets connectés, cybersécurité, robotique, réparation, mobilités, réseaux.

## Lot, langue, page

- Le lot est indivisible : voir `_outils/METHODE.md`, partie « Le lot est un ensemble INDIVISIBLE ». Il comprend la séquence,
  le QCM, les synthèses élève et professeur, la fiche pédagogique, la matrice, `SOURCES_MEDIAS.md`, le rapport de tests et le manifeste.
- Unités (n°312, 25/10/2026) : à sa première apparition dans chaque activité et chaque tableau, une unité que l'élève ne
  connaît pas depuis l'école est suivie de son nom en toutes lettres, au pluriel, entre parenthèses : « 1,2 W (watts) »,
  « 12 V (volts) », « 432 Wh (wattheures) ». Dans un tableau dont toute la colonne (ou la ligne) porte la même unité, le nom
  va dans l'intitulé : « Courant (en milliampères) ». Dans une liste à choix ou un groupe de boutons où une seule option
  porte l'unité, elle s'y écrit en toutes lettres (« la pile 9 volts ») et la `value` garde le texte que le vérificateur
  compare. Un schéma (SVG intégré ou fichier) est une zone à lui seul : ses unités sont nommées par la ligne
  « Unités : V (volts) » sous le dessin, posée par `python3 _outils/legende_unites.py <fichier.svg|page.html>` (le texte
  de `<title>`/`<desc>` ne compte pas : l'œil ne le voit pas). Pas besoin pour m, cm, mm, km, g, kg, L, s, min, h, °C, €, %, km/h.
- Texte aéré (08/11/2026, skill `texte-clair-et-aere`) : une consigne est à l'impératif, 20 mots au plus, une action par
  ligne, la condition d'abord ; une légende d'image se lit en lignes (« Ce que tu dois voir : », « Si tu vois ceci : »,
  « Puis : », la note en italique à la fin) ; une correction donne la réponse, puis le pourquoi, puis chaque réponse refusée
  avec sa raison, une par ligne. Vérifier avec `python3 _outils/audit_aeration.py --strict <page>`.
- Personnes (n°302) : la page élève dit « tu » quand elle guide, « je » pour ce que l'élève saura faire et pour son positionnement.
  La troisième personne est réservée aux pages destinées à un collègue (synthèse professeur, fiche pédagogique).
- Prévoir la sauvegarde locale et la reprise, les exports, une impression propre (n°102), une navigation complète au clavier
  et un étiquetage visible des voies 🅰/🅱/🅲. Garder séparées les pages élève, professeur et inspection.
- L'impression d'une séquence est la **fiche papier** commune (décision 1a de Pascal, 25/10/2026) : la poser avec
  `python3 _outils/impression_papier/poser.py <page>` (en-tête Nom / Prénom / Classe / Date, encre foncée, menus et champs
  changés en cases et en lignes, la séance affichée seule). Ne pas écrire d'`@media print` qui la contredise ; un bloc qui
  ne sert qu'à l'écran prend la classe `pp-ecran`. Vérifier avec `_outils/controle_impression_papier.py` et
  `_outils/impression_papier/banc_papier.py --filtre <dossier du lot> --pdf <dossier>`, et regarder les PDF.
- Note /20 : la version précédente de ce skill exigeait dans la séquence une note /20 à pondération paramétrable. Aucune règle
  d'or ne la porte, et aucune des 60 séquences n'en a (relevé du 23/10/2026) : la note /20 est celle du QCM du lot.

## Le mouvement (veille du 16/11/2026)

Référence : la skill `motion-design` de Pascal (LottieFiles, licence MIT, commit audité `f9a8a04`), dont **l'adaptation
pour les pages élèves prime** ; ce qui suit en est le résumé pour une séquence. Le mouvement sert à comprendre, jamais à
décorer.
- **Une animation dit une seule chose** : le sens d'un flux, un changement d'état, une réussite, une erreur. Rien ne
  passe par le mouvement seul : le dessin ou le texte le dit aussi (n°119).
- **Pas de couche décorative** : ni fond qui bouge, ni pulsation pour attirer l'œil, ni particules, éclat, flou ou glitch.
- **Un seul mouvement principal par étape** (celui que l'élève doit regarder), au plus un secondaire discret.
- **Durées** : le retour d'un geste (touche, bouton, QCM) 100 à 150 ms ; l'apparition d'un bloc 200 à 350 ms ; une
  secousse d'erreur 300 à 450 ms, deux ou trois allers-retours, sans rebond. **Une étape de schéma animé : 600 à
  1 200 ms, puis une pause** ; l'étape suivante part au clic de l'élève (ou à la fin de la phrase de voix off), jamais
  toute seule en rafale.
- **Courbes** : calmes par défaut (« Corporate », sans rebond ; le rebond pour une réussite seulement) ; ce qui entre
  ralentit en arrivant (`ease-out`), ce qui sort accélère (`ease-in`). **Linéaire seulement pour un mouvement
  continu** : un flux d'énergie, une rotation, une barre qui avance.
- **« Moins de mouvement »** (`@media (prefers-reduced-motion: reduce)`) : chaque animation a son repli — l'état final
  de l'étape, tout de suite, sans déplacement ni boucle.
- **Une boucle sans fin à côté d'un texte à lire** (plus de cinq secondes) s'arrête d'un bouton (WCAG 2.2.2).
- **Impression** : ce qui s'anime garde son schéma fixe sur le papier.
- Mesure : `_outils/controle_mouvement.py` (⚠ seulement) — M1, une animation sans repli ; M2, une boucle sans bouton.

## Interdits

- Recopier un contenu, un exercice ou une illustration de Nathan ou d'un autre éditeur.
- Un contexte local artificiel, des questions piège, l'humiliation en cas d'erreur, les stéréotypes, du matériel non confirmé
  présenté comme disponible.
- Affirmer ce que l'élève a déjà fait (n°304).
- Écrire un sigle en minuscules : FAST, QCM, DNB, CRCN, SysML gardent leur forme partout où l'élève les lit (n°313,
  25/10/2026). Les noms de fichiers et les identifiants de code (`atelier_diagramme_fast.html`) ne changent pas.
- Laisser une trace de la fabrique dans ce que lit l'élève : numéro de règle, « convention du dépôt », nom d'agent ou de lot
  (n°309, 21/10/2026).
- Charger quoi que ce soit depuis Internet (n°305). Encadrer fr.vittascience.com dans un `<iframe>` (le site refuse).
- Publier une correction sommative dans une page publique.

## Contrôles avant de rendre

- Les règles de l'audit de `3e_C9.1` (n°324 à n°330, n°333 et n°334, 14/11/2026 ; résumé dans le skill `revision-sequence`, étape 5 bis) :
  une réussite affichée prouve la production réelle ; une règle enseignée est juste dans toute sa portée ; un banc de tests
  couvre les frontières ; une figure se lit à 390 px (aucun texte sous 14 px) ; une commande se comprend sans pictogramme ;
  contraste ≥ 4,5:1 ; la page dit vrai sur elle-même ; deux surfaces au plus ; une conception se prouve seul.

- `node _outils/controle_squelette.mjs <dossier>` : aucun défaut D1 à D6 (D6 obligatoire depuis le 04/11/2026, page sans onglets comprise). Relancer avec `--json` pour lire les « à rédiger »
  (Bonus sans champ ou sans corrigé, bilan sans métacognition…) : le rapport texte ne les imprime pas.
- `python3 _outils/verif_regles_audit.py <dossier>` : compter les ✘, car la sortie vaut 0 même quand il y en a.
- `python3 _outils/controle_hierarchie.py <dossier>` (n°307) ; sur tout le dépôt : `controle_navigation_seances.py`,
  `controle_blocs_dessines.py`, `controle_regles_visibles.py`, `controle_unites.py` (n°312).
- Ensuite, la revue complète du skill `controle-qualite-lot`.

## Critères de réussite

- `controle_squelette.mjs` ne refuse pas la séquence. `verif_regles_audit.py` n'imprime aucun ✘ pour les n°298, 300, 301, 302 et 304.
- Chaque rubrique est réellement remplie : aucune section vide.
- La séquence est faisable dans un collège : durée réaliste (n°23), matériel confirmé ou voies 🅱/🅲.
- La cohérence problématique ↔ activités ↔ bilan ↔ QCM se vérifie en relisant seulement ces quatre parties.
