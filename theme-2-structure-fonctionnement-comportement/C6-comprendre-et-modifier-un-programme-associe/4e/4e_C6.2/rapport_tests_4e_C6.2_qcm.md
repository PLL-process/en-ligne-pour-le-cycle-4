# Rapport de tests — Lot 4e_C6.2 « Le jardin connecté : arrosage automatique »

> **Mise à jour du 22/12/2026 — relecture ligne à ligne.** Activité 6 : menu « Ma prédiction », l'attendu ne se montre qu'après ▶ (contrôles 14 bis et 14 ter) ; activité 8 : un seuil choisi et justifié (3 / 3). Suite rejouée : 77 / 77 ; `tests_regle_311` : 34 / 34 ; mode mission : aucun refus.

> **Mise à jour du 25/11/2026 — le programme de l'activité 5 et le défi nuit jugés en les exécutant (règle d'or n°333, `_outils/banc_eleve/`).** Avant : ouvrir le lien Vittascience, ou une exécution qui affichait une ligne « [pompe] », ouvrait le verrou, même avec `>` au lieu de `<`. Après chaque ▶ (puis ⏹), la page rejoue les trois trous sur six mesures (45, 31, 30 pile, 29, 12 %, puis 12 → 45 %) et le défi nuit de jour et de nuit ; le Bonus a maintenant le corrigé de ses trois défis (n°301). L'activité 3, où le programme est DONNÉ, garde son verrou. Suite du lot : `node tests_4e_C6.2.mjs` → **67 / 67** (56 avant ; 11 et 12 réécrits, réseau toujours coupé ; cinq programmes de l'activité 5, trois du défi nuit, le corrigé du Bonus) ; banc n°311 : **34 / 34**. Non testé : un vrai téléphone, Safari, Firefox.

**Suite** : `tests_4e_C6.2.mjs`, livrée dans ce dossier · **Outil** : Playwright
(Chromium headless), viewport mobile 390 × 844 · **Rejouée le 31/08/2026, puis le 04/10/2026**
(trois contrôles ajoutés, n°36 à 38, bureau 1280 × 900), puis le 31/10/2026 (sept contrôles
ajoutés pour l'activité 7) · **Verdict : 45 / 45 ✅**

```
cd theme-2-.../C6-.../4e/4e_C6.2 && node tests_4e_C6.2.mjs
```

> **Mise à jour du 05/11/2026 — l'éditeur Python intégré.** L'onglet Vittascience est remplacé par l'**éditeur Python intégré** (`_ressources-communes/editeur-python/`, moteur Skulpt chargé au premier ▶ Exécuter, hors ligne) ; Vittascience reste un lien facultatif sous chaque éditeur. L'encart des gestes devient « les quatre gestes de l'éditeur Python » (écrire et exécuter, nommer, sortir, retrouver — « Documents › ta classe » écrit aux gestes 3 et 4), avec cinq captures réelles de la page (`captures_gestes.mjs`) et les captures de l'Explorateur reprises. Trois éditeurs (activités 3, 5, Bonus). **La carte est simulée par la page** : `lire_capteur(A0)`, `lire_capteur_pourcent(A0)`, `demarrer_pompe()`, `arreter_pompe()`, `attendre(s)` (le capteur lit 55, 40, 25, 12, 28, 45 %), nommées dans l'encadré 🔌 de l'activité 3 ; le préambule à copier reste, replié, pour qui choisit Vittascience. Les verrous jugent ce que l'exécution AFFICHE (« Humidité du sol », « [pompe] »). Dix contrôles ajoutés ; les contrôles 7, 22 et 38 lisent les éditeurs intégrés au lieu des barres 🧪.
> Suite du lot : `node tests_4e_C6.2.mjs` → **55 / 55** (45 avant ; les 45 passent) ; banc n°311 : **34 / 34**, comme avant. Banc du composant : `node _ressources-communes/editeur-python/banc_editeur_python.mjs` → **54 / 54**. Non testé : un vrai téléphone, Safari, Firefox, une impression réelle, la fenêtre « Ouvrir » de Windows.

> **Mise à jour du 31/10/2026 — l'activité 7 passe à la règle d'or n°317.** Le tableau « fonction | critère | ton
> verdict » se complète dans ses cases, par des menus nommés (« Ligne 1, détecter un sol sec — ton verdict et sa
> preuve ») ; chaque menu offre quatre verdicts de même forme et de même longueur, mélangés, dont trois pièges
> (une solution technique, un niveau, une impression, la moitié d'une preuve, un test qui ne vise pas la frontière,
> le secteur 230 volts) ; après « Vérifier », un retour écrit sous chaque case fausse ou vide. Contrôles ajoutés :
> **18 a** quatre menus dans le tableau, nommés et reliés à leur case de retour ; **18 b** la bonne réponse change de
> rang et les longueurs restent proches ; **18 c** à vide, « ○ Sans réponse » sous chaque case ; **18 d** les douze
> options fausses, une à une, ont chacune leur retour (✘ et pourquoi), toutes différentes ; **18 e** le choix s'écrit
> en entier dans la case, sans défilement à 390 px ; **18 f** tout juste, plus aucun retour ; **23 bis** à
> l'impression, le choix en texte, une ligne pour une case vide, ni options ni retours. Banc n°311 : 34 / 34.

> **Ce que ce rapport disait avant le 31/08/2026.** Il portait 16 coches et les attribuait
> à `tests.mjs`, jamais commité ; le rapport voisin `rapport_tests_jardin_v2.md` annonçait
> « 27/27 » sans coche ni script. Deux dettes, payées ensemble ici (règles n°259 et n°266).
> C'était le **dernier lot** de la file publiée par `_outils/controle_rapports_tests.py`.

## Ce que cette suite éprouve en propre : la coupure réseau

Cette séquence est la seule du thème 2 qui charge des ressources distantes — **trois
éditeurs Vittascience en `<iframe>`** — et deux de ses huit activités ont un verrou qui exige
d'ouvrir un de ces éditeurs.

La question n'est donc pas « la page cite-t-elle un domaine distant » : elle le fait, et son
pied de page l'assume. La question est **« que reste-t-il quand le collège n'a pas de
réseau ? »**. La suite y répond en fermant vraiment le robinet : toute requête `http(s)` est
**abandonnée avant de partir**, pour toute la session, et les huit activités sont jouées dans
cet état.

**Résultat mesuré** : les verrous `vs1` et `vs2` s'ouvrent sur le **geste** d'ouvrir le
dépliant, pas sur le chargement de l'iframe. Hors réseau, l'élève perd l'éditeur — il ne perd
ni la séquence, ni la possibilité de valider les huit activités. **La version 🅲 « sans
matériel » annoncée par la page est tenue**, et on le sait désormais par mesure et non par
confiance.

## Ce que la suite ne recopie pas, et comment elle s'y prend ici

Les six lots précédents laissaient lire leurs `CHECKS` depuis la console : leur script est
classique, ses `const` sont des variables globales. **Celui-ci enferme tout dans une fonction
anonyme** — `(function(){ "use strict"; … })()` — et rien n'en sort. Un pilote qui compte sur
les globales échoue net, et c'est ce qui est arrivé au premier jet.

La suite lit donc le **fichier source**, qui est la page elle-même. C'est plus robuste que
d'interroger la fenêtre : cela marche que le script soit enfermé ou non. La convention de ce
lot est une **sixième** : l'appel d'aide `sv("id", "valeur")`. Le banc de tests — T1, T2, T3
et leurs attendus — est lu dans la table `BENCH` du même source. Même chose pour la liste des
activités validées, enfermée elle aussi : la suite lit ce que la page **montre**, la classe du
bandeau de retour.

## Séquence, réseau coupé — 25 contrôles

| # | Contrôle | Résultat |
|---|---|---|
| 1 | Chargement **réseau coupé** : la page s'affiche, code 4e_C6.2 présent | ✅ |
| 2 | 3 onglets de séance, bascule S3 puis retour S1 | ✅ |
| 3 | **Aucun verrou ouvert au chargement** — les trois casiers sont vides (n°226) | ✅ |
| 4 | 25 valeurs et 1 rédaction extraites des `CHECKS`, sur 8 activités | ✅ |
| 5 | Activité 1 validée **3 / 3** (capteur, carte, écran) — sans réseau | ✅ |
| 6 | Activité 2 validée **4 / 4** (de la mesure brute au pourcentage) | ✅ |
| 7 | **Activité 3 REFUSÉE** malgré les 5 étapes en ordre — l'éditeur n'a pas servi | ✅ |
| 8 | Ouvrir le dépliant pose `vs1` : **le geste suffit**, l'iframe n'est pas exigée | ✅ |
| 9 | Activité 3 validée **5 / 5**, réseau toujours coupé | ✅ |
| 10 | Activité 4 validée **3 / 3**, et le pseudo-code s'écrit en direct (`<`, MARCHE) | ✅ |
| 11 | **Activité 5 REFUSÉE** à son tour : le second éditeur n'est pas ouvert | ✅ |
| 12 | Activité 5 validée **4 / 4** (le trou de la condition et les deux appels) | ✅ |
| 13 | Simulateur : 10 sous le seuil 30 → pompe en marche ; 50 au-dessus → arrêt | ✅ |
| 14 | **Activité 6 REFUSÉE** : le banc de tests n'a pas été exécuté | ✅ |
| 15 | Les 3 tests du banc rendent l'attendu déclaré : T1 MARCHE · T2 arrêt · T3 arrêt | ✅ |
| 16 | Le badge s'affiche et `__exp.tests` s'ouvre — cas frontière compris | ✅ |
| 17 | Activité 6 validée une fois le banc au vert | ✅ |
| 18 | Activité 7 validée **4 / 4** (chaque exigence du besoin et SA preuve) | ✅ |
| 19 | Activité 8 validée **2 / 2** (le bénéfice, et la phrase de l'élève) | ✅ |
| 20 | **Progression 8 / 8, réseau coupé d'un bout à l'autre** | ✅ |
| 21 | 2 requêtes distantes refusées, vers un seul hôte : `fr.vittascience.com` | ✅ |
| 22 | Les 3 éditeurs sont dans un dépliant **refermé par défaut** : rien ne part avant un geste | ✅ |
| 23 | Rechargement : réponses, progression 8 / 8 et les trois verrous restaurés | ✅ |
| 24 | Les 3 liens internes existent | ✅ |
| 25 | Aucune modale, aucune erreur JS malgré les iframes refusées | ✅ |

## QCM — 10 contrôles

Les 16 lignes du rapport d'origine sont reprises, y compris **le test n°12, le plus utile de
la série** (voir plus bas), et regroupées ici :

| # | Contrôle | Résultat |
|---|---|---|
| 26 | Chargement, titre à la charte portant le code 4e_C6.2 | ✅ |
| 27 | **30 questions, 30 notions toutes distinctes** | ✅ |
| 28 | **90 réfutations** — une par distracteur — aucune posée sur la bonne réponse | ✅ |
| 29 | Bonnes réponses A/B/C/D = **8 / 7 / 7 / 8** (écart max 1) | ✅ |
| 30 | 5 codes du programme, aucun inventé : C6.2×16 · C4.4×5 · C4.5×4 · C4.1×3 · C1.4×2 | ✅ |
| 31 | Gabarit complet partout (`c n q o r expl ex err d ret`), aucune option dupliquée | ✅ |
| 32 | **Aucune bonne réponse détachée de plus de 8 caractères** ; écart moyen −1,6 | ✅ |
| 33 | Aucune réponse exposée dans le HTML rendu (plus de `value="v0"`) | ✅ |
| 34 | Le lien de retour vers la séquence pointe sur un fichier réel | ✅ |
| 35 | Aucune erreur JS sur le QCM | ✅ |

## Éditeur en mode code : préambule et bouton « Copier » — 3 contrôles

Ajoutés le 04/10/2026 avec le lot correctif de 4e_C6.2. Ils éprouvent ce que **la page** promet ; ce qui se passe dans
Vittascience (le préambule collé, l'exécution, le bouton « Arrêter ») a été mesuré à la main, avec le texte exact, et n'est pas
rejoué ici : c'est un service externe.

| # | Contrôle | Verdict |
|---|---|---|
| 36 | Les trois boutons « Copier le préambule » (activité 3, activité 5, Bonus) copient chacun **les huit lignes exactes**, sans espace insécable | ✅ |
| 37 | Les trois liens-boutons ouvrent l'éditeur en `?mode=code`, plus en mode mixte | ✅ |
| 38 | Plus de « blocs capteurs » ni de « blocs à gauche, Python à droite » ; chaque barre 🧪 nomme « Arrêter » | ✅ |

Le test 36 remplace `navigator.clipboard` par un espion : il vérifie le texte **envoyé** au presse-papiers, pas le presse-papiers
du système (qui, sous Windows, réécrit les fins de ligne en CRLF).

## Le test n°32 (n°12 d'origine) a d'abord échoué, et c'est le plus utile de la série

Conservé tel quel, parce qu'il raconte une correction qui vaut d'être connue.

Première exécution : **24 questions sur 30** avaient la bonne réponse la plus longue, avec
**12,5 caractères d'avance** en moyenne. Un élève qui coche systématiquement la plus longue
obtenait un score honorable sans rien savoir.

| État | bonne = la plus longue | bonne = la plus courte | écart moyen |
|---|---|---|---|
| version initiale | 24 / 30 | 3 / 30 | **+12,5** car. |
| après 1ʳᵉ passe | 3 / 30 | 24 / 30 | **−6,7** car. |
| après 2ᵉ passe | 6 / 30 | 15 / 30 | **−1,6** car. |

La première passe avait **échangé le biais contre son miroir** : « coche la plus courte »
marchait aussi bien. Le rang seul n'est donc pas un bon critère — ce qui compte est l'écart
**visible**. La correction a consisté à **allonger les distracteurs**, pas à tronquer les
bonnes réponses : un distracteur détaillé et plausible est un meilleur piège, et il
correspond à une vraie erreur d'élève. La suite rejoue cette mesure à chaque exécution.

## Ce que ce rapport ne prouve pas

Que les 30 questions sont pédagogiquement justes pour des élèves de 4ᵉ. Aucun test
automatique ne le dira : cela se voit en classe. Le rapport prouve que la banque est conforme
au gabarit, que la page fonctionne, que la bonne réponse ne se devine pas sans lire la
question — et, pour la séquence, qu'elle tient sans réseau.

Il ne dit rien non plus du **contenu** des éditeurs Vittascience : ce qui se passe dans une
iframe d'un autre domaine est hors d'atteinte d'une suite locale, et le restera.

## Reprise du 28/11/2026 — douze questions sur document, et un billet de sortie (n°345, n°330)

- `node tests_4e_C6.2.mjs` : **70 / 70** (six tests neufs : le billet existe à la séance 3, juste avant le Bonus ;
  deux zones gardées, deux versions étayées, deux critères, des contre-exemples, aucun bouton ; la réponse survit au
  rechargement ; aux deux QCM, au moins six questions sur document, chaque document décrit, `documents_qcm.py
  --verifier` à jour). `node tests_regle_311_4e_C6.2.mjs` : **34 / 34**.
- `controle_question_seule.py --strict --chantiers` : tout à 0 (D1 était à 2, P1 à 1). `balayer_questions_qcm.mjs
  --apres` : 90 questions jouées, 18 illustrées, 0 écart (`qcm_algorigrammes_domotique.html`, autre gabarit, non lu,
  comme sur `main`). Aides : `poser.py --verifier` à jour pour les deux QCM (celui de l'éclairage était « à reposer »
  sur `main` : ses sigles sont passés dans `qcm_aides_4e_C6.2_eclairage.json`, puis reposés). Contrôles des QCM, des
  schémas (0 ✘ ; un ⚠ ancien sur `schema_eclairage_automatique.svg`), de l'aération, des règles d'or, du squelette, du
  mode mission, des liens et des statuts : verts.

Non exécuté : un vrai téléphone, Firefox, Safari, une impression réelle.


## 24/12/2026 — Mots en relief (n°398, en essai) : la vague

Demande de Pascal du 24/12/2026 (« maintenant »). Geste `vague` de `_outils/relief/proposer_relief.py` : il pose seulement ce
qui est sûr, ne retire aucun gras, ne change aucun mot du texte (vérifié par l'outil).

- **Posé** : 0 notion(s) ; 0 vigilance(s) ; 0 lien(s) logique(s) ; 14 verbe(s) de consigne ; 0 encadré(s) « À retenir » à mots cachés ; une légende repliée sous la carte « Avant de commencer ».
- **Pas de notion** : le lot n'a pas de vocabulaire (`vocabulaire_<lot>.json`). À écrire avec `lexique-sequence`, puis à coder.
- **Reste à juger à la main** : 25 gras d'insistance dans le fil du texte ; les vigilances hors des « À retenir ».
- **Vérifié** : `controle_relief.py --strict` sans écart nouveau ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes à jour ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (définition, mode mission, 0 erreur de script).

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

## 24/12/2026 — Le vocabulaire de la séquence, et ses notions en relief (n°398, en essai)

Demande de Pascal du 24/12/2026 (« commence par les vocabulaires du thème 2 »). Skills `lexique-sequence` et `mots-en-relief`.

- **Vocabulaire** (`vocabulaire_4e_C6.2.json`) : 40 mots — ouverture : 17, séance 1 : 14, séance 2 : 1, séance 3 : 8. 0 renvoient au vocabulaire commun, 24 reprennent mot pour mot la définition
  d'une autre séquence du site (avec sa source), 16 sont définis ici d'après la séquence (encadré ou séance cités).
- **Lexique** régénéré par `generer_lexique.py` (sortie 0, aucun refus) ; `controle_definition_circulaire.py --strict` : aucune
  définition qui se définit par elle-même.
- **Notions en relief** : geste `vague --completer` — 7 posée(s) (analogique, cahier des charges, entrée analogique, fonction principale, instruction conditionnelle, nombre brut, variable). Chacune relue dans sa phrase, avec la définition
  qui s'ouvre. Les autres reliefs, la légende et le texte n'ont pas bougé.
- **Vérifié** : `controle_relief.py --strict` sans écart ; bloc à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ;
  squelette ; page ouverte à 390 px ; bancs du lot ; essai au doigt (la définition s'ouvre sous le mot, à 390 px).

Non fait : les mots de consigne sans définition sur le site (comparer, identifier, décrire, relever) ; l'accord mot pour mot
des synthèses avec ce vocabulaire. Non exécuté : un vrai téléphone, Safari, un lecteur d'écran ; l'essai en classe.

### 24/12/2026 — correctif : la définition qui s'ouvre sous « analogique »

Après la relecture dans la phrase, la définition d'« analogique » a été réécrite d'après le Document 1 (« il produit une tension
continue »). Le vocabulaire et le lexique ont suivi ; la page, non : `poser_relief.py --definitions` ne remplit que les définitions
manquantes. Corrigé ici. Contrôle fait sur tout le site : 335 définitions lues dans les pages, aucun autre écart avec les vocabulaires.

## 24/12/2026 — Le tri des gras du fil du texte (n°398, en essai)

Demande de Pascal du 24/12/2026 (« puis le tri des gras » ; carte blanche sur les règles du tri à 12 h 33). Skill `mots-en-relief`,
« Reprendre une séquence existante » : chaque gras du fil du texte reçoit une seule destination. Aucun mot ne change.

- **142 gras dans le fil du texte.** 129 gardés, dont 40 sont la réponse d'une correction ou sont dans une question (un relief
  soufflerait) ; les autres gardés sont des libellés, des noms de logiciel ou de machine, ou une série parallèle laissée entière.
- **11 retirés** (le mot reste, la balise part) : « toi-même », « tester dans l'éditeur Python de la page », « très basse tension uniquement — jamais de… », « Elles ne sont pas notées et ne… », « reconstruis et exécute », « Complète cette ligne du cahier des charges… », « colonne par colonne », « directement dans le tableau », « exactement », « le même », « Reviens à la situation de départ. ».
- **7 relief(s) codé(s)**, à leur place ou à la place d'une phrase en gras : 1 notion (« verbe à l'infinitif ») ; 2 vigilances (« et », « jamais de secteur ») ; 4 verbes de consigne (« reconstruis », « exécute », « Complète », « Reviens »).
- **Vocabulaire** : « verbe à l'infinitif ». Lexique régénéré.
- **Vérifié** : texte inchangé (comparé à la page d'avant, balises retirées) ; `controle_relief.py --strict` sans écart ; bloc et
  définitions à jour ; voix, hors-ligne, mode mission, épingle, lisibilité, trois lignes ; squelette ; page ouverte à 390 px ;
  bancs du lot ; essai au doigt.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.

## 25/12/2026 — Les mots de consigne entrent au lexique

Décision prise sur la carte blanche (Pascal, 24/12/2026, 12 h 33 : « Pour les trois points tu as carte blanche »), troisième point :
les mots de consigne entrent au lexique. Skill `lexique-sequence`, « mots de niveau 2 » : ce sont eux qui bloquent un élève fragile.
Quatre verbes — comparer, identifier, décrire, relever — sont définis **une fois**, dans `_outils/vocabulaire_commun.json`
(source : TLFi, CNRTL) ; chaque lot y renvoie pour ceux que sa page emploie, à la zone de leur première rencontre.

- **Ce lot** : comparer (ouverture, 6 lignes). Lexique régénéré ; la page de séquence ne change pas.
- **Vérifié** : `generer_lexique.py` sans refus ; `controle_definition_circulaire.py --strict` ; contrôles de la page et bancs du lot.

## 25/12/2026 — Une définition qui s'appuyait sur un mot non défini

Réponse de Pascal du 25/12/2026 à 11 h 53 (« Ce qui reste ouvert, prends-le en charge ; À toi : tu as carte blanche »). Les avertissements « même racine » du contrôle des définitions (`controle_definition_circulaire.py`, D2 : un mot de la même famille dans la définition) ont été jugés un par un, sur les trois thèmes. Presque tous sont de bonnes définitions (« mesurable : qu'on peut mesurer, avec un nombre et une unité »). Celui de ce lot tournait vraiment court.

- **« algorigramme » redéfini** : la définition s'appuyait sur « algorithme », que cette séquence n'écrit pas et que son lexique ne définit donc pas. Avant : « Un dessin qui montre, avec des formes et des flèches, l'ordre des opérations d'un algorithme. » ; maintenant : « Un dessin qui montre, avec des formes et des flèches, l'ordre des opérations d'un algorithme (une suite de règles à suivre, dans l'ordre, pour résoudre un problème). »

La page de la séquence n'est pas modifiée.

- **Vérifié** : `generer_lexique.py` sans refus (chaque mot est dans sa zone) ; `controle_definition_circulaire.py --strict` : 0 ; `controle_relief.py --strict` sans écart.
- **Non vérifié** : la lecture par des élèves.
