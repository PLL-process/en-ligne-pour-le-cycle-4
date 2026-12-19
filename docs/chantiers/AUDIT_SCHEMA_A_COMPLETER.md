# Audit d'application de la clé de voûte 10 — Le schéma est la question, le jumeau la met à l'essai

**Décision de Pascal, 10 décembre 2026 · règle d'or n°386.** Outil : `_outils/schema_a_completer/` ; contrôle :
`_outils/controle_schema_a_completer.py` ; banc : `_outils/schema_a_completer/banc_schema.mjs` ; skill
`schema-a-completer`. Ce registre suit le précédent (`AUDIT_ALGORIGRAMMES_AU_PIED_DE_LA_CONSIGNE.md`, n°385), qui
fixait **où** est le schéma ; celui-ci suit **comment** l'élève y travaille.

## Méthode de l'inventaire (10/12/2026, `main` à `96062479`)

- Toutes les pages HTML du site hors archives, outils et documents : 96 pages nomment un algorigramme ou un FAST dans
  ce que lit l'élève (scripts et styles retirés). Les synthèses, lexiques, index et repères ne font pas travailler
  l'élève dans un schéma : écartés. Restent **44 pages d'activités** et **8 QCM**.
- Pour chaque page : un exercice qui fait **compléter** un FAST ou un algorigramme (cases à remplir), ou qui le fait
  seulement **lire** (document) ; sa forme actuelle (boutons sous le dessin, cases « miroir » du kit, `<select>` dans
  les cases, fenêtre modale) ; qui la tient sur `relais` (`CHANTIERS_EN_COURS.md`).
- Trois pages font déjà travailler dans le dessin avec un essai, comme l'atelier montré par Pascal, mais par une
  **fenêtre modale** (`<dialog>` ouvert par `showModal`, contraire à la n°188) : elles passent au moteur commun.

## Les vagues

| Vague | Pages | Ce qui change | État |
|---|---|---|---|
| 0 | `_outils/schema_a_completer/` | le moteur, son exemple (le lampadaire et son jumeau 3D), son banc, son contrôle ; la règle n°386 ; le skill | fait (#1210) |
| 1 — FAST | thème 1 : `ateliers-representations/fast/atelier_5e_fast.html` (ex. 2), `atelier_4e_fast.html` (ex. 5), `cahiers/cahier_5e_representations.html`, `cahier_4e_representations.html` ; thème 2 : `5e_C4.1` (séance 6, l'exercice incrusté) | le générateur du thème 1 (`moteur.py`, `figures.py`) pose `data-sac` « miroir » autour de tout exercice FAST à cases, avec « Lire mon FAST » ; l'incrustation s'allège (introduction qui redisait la consigne, note de l'atelier rangée dans le cours) | fait (vague 1) ; thème 3 après sa fin |
| 2 — modales | thème 2 : `4e_C6.1` (jardin, activité 2a), `4e_C6.2/tp_algorigrammes_domotique.html`, `3e_C6.2/atelier_toulouse_algorigrammes.html` | la palette modale devient la réserve du moteur ; l'essai devient le banc commun, à côté d'un jumeau | fait : `4e_C6.1` passé au moteur commun ; `4e_C6.2` TP domotique et `3e_C6.2` atelier de Toulouse gardent leur banc (plus riche : prévision exigée, temporisation réelle, score du TP), leur palette devient non modale, sous le dessin (décision du 10/12, journal) |
| 3 — algorigrammes à cases | thème 2 : `4e_C4.1` Book Train (3.2), `3e_C6.2` entraînement DNB et auto-test (3), `3e_C6.1` alerte, `3e_C5.1` SOS station ; thème 1 : `3e_C2.1` Pékin (3) | les cases du dessin deviennent les cases du moteur ; banc et jumeau quand l'activité a un cahier des charges chiffré | examiné le 10/12 : **aucun exercice à cases** — voir « Vague 3, exercice par exercice » ci-dessous |
| fait | `5e_C6.1` activité 2d (algorigramme du lampadaire) | les formes à trouver posées dans le dessin (4 cases, étiquettes propres à chaque case), sans banc : l'exercice porte sur les formes, pas sur la logique | fait le 19/12/2026 (reprise de « Lampadaire Pascal (08/12) », jamais livré) |
| tenu | thème 3 : `5e_C7.1`, `3e_C7.1` (FAST incrusté), `4e_C7.1` (FAST incrusté, ex. 5), `4e_C9.1`, `3e_C9.2` (stations 1, 2, 4 et intégrale), `4e_C8.1`, `3e_C9.1` | — | **tenu par « Correcteur du thème 3 (10/12) »** : posé après sa fin (le générateur du thème 1 les rattrapera en les régénérant) |

**Vague 3, exercice par exercice (10/12/2026).** Aucun des six ne fait compléter les cases d'un algorigramme dessiné :
- `4e_C4.1` Book Train, activité 3.2 : l'élève **construit** l'algorigramme dans draw.io (n°332) et remet des blocs en
  ordre ; les trois dessins de la page sont la correction et ses variantes. Hors champ : un squelette donnerait l'ordre.
- `3e_C6.2` entraînement DNB : chaque exercice fait **lire** un algorigramme et répondre par une lettre, au format de
  l'épreuve écrite (exercices 17 et 26 compris : « où placer le compteur », « la branche oubliée »). Hors champ : le
  format du brevet est le but de la page.
- `3e_C6.2` auto-test, activité 3 : « tu conçois d'abord, la référence vient après » — conception libre sur une
  feuille, questions de choix de conception (n°346). Hors champ.
- `3e_C6.1` alerte (activités 4 et 6) et `3e_C5.1` SOS station (activité 2, un arbre de diagnostic) : le mot
  « algorigramme » y est cité, aucun dessin n'est à compléter. Hors champ.
- `3e_C2.1` Pékin, « Ton algorigramme » : l'élève **écrit** l'algorigramme corrigé ; tout l'exercice est de trouver
  que le test du papier passe **avant** l'encaissement. Un squelette dans le dessin donnerait cet ordre : hors champ.

**Hors champ, avec leur raison.** Les exercices qui font **lire** un FAST (atelier 5e ex. 1 et 3, 4e ex. 4, 3e ex. 6
et 7 ; `5e_C1.2` séance 4 ; `5e_C4.1` séance 1) : le schéma y est un document, déjà au pied de la question (n°385) ;
aucune case à remplir. Les huit QCM : des documents de lecture, déjà alignés par la vague n°385. La construction
autonome (`4e_C2.1` Hangzhou, défi du DNB) : l'élève part de rien, aucun squelette ne doit lui être donné.

## Les deux autres points de la clé

- **Point 4 — une question retrouve sa correction par son numéro.** Mesure : `_outils/controle_correction_numerotee.py`
  (10/12/2026). Départ : **160 activités sur 163** du site posent plusieurs questions à choix et une correction sans
  numéros qui les relient ; 18 sur 18 dans la famille du lampadaire. Fait le 10/12 : toute la famille du lampadaire écrite à la main — `5e_C4.1`
  activités 1, 2, 4, 5, 6 et 7, `5e_C5.1` activités 1 à 4 (la correction redit la question, son numéro en tête). Restent :
  les deux exercices incrustés de `5e_C4.1` (le kit des ateliers, à numéroter dans son générateur), `5e_C6.1` après la fin
  de « Lampadaire Pascal (08/12) ». Les cases d'un schéma (`.cac`, `.sac`) ne comptent pas : leur place les désigne. Le reste se fait par vagues, séquence par séquence : la légende se numérote
  mécaniquement, mais la correction demande une relecture (ses lignes ne suivent pas toujours l'ordre des questions).
- **Point 5 — un réseau se montre comme Packet Tracer le dessine.** `5e_C4.1` séance 5 d'abord (activités 5 et 6 :
  les habitants du réseau local, le jeu du courrier). Topologie à capturer : deux ordinateurs de la vie scolaire et le
  serveur reliés par câble à un commutateur (Switch 2960), une borne Wi-Fi (AccessPoint-PT) reliée au commutateur, le
  lampadaire et la sonnette en sans-fil ; noms uniques (PC-VS-1, PC-VS-2, SERVEUR, LAMPADAIRE-3, SONNETTE-PORTAIL) et
  adresses 192.168.1.x affichées. Packet Tracer ne tourne pas dans une session cloud : la capture (vue logique, 1 280
  px) et le fichier `.pkt` se font sur le PC de Pascal, puis entrent dans `Images/` avec leur légende. État : préparé,
  capture à faire sur le PC.

## À vérifier sur chaque exercice passé au moteur

1. `python3 _outils/controle_schema_a_completer.py <page>` : bloc à jour, cases et groupes trouvés, banc qui
   discrimine, aucune fenêtre modale.
2. `node _outils/schema_a_completer/banc_schema.mjs <page>` : les quatre gestes, le jumeau sur un cas limite, 390 px
   (rien ne déborde, 11 px au moins), le papier.
3. Les bancs de la séquence, le mode mission, `eleve_qui_ne_lit_pas.py`, une revue d'écran à 390 et 1 280 px.
