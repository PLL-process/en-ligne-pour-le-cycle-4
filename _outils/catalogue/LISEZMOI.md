# `_outils/catalogue/` — le catalogue des ressources et ce qu'on en tire

Né le 11/12/2026. Pascal a joint l'audit de Copilot « Audit approfondi et backlog technique — Cycle 4 » (quatre
chantiers : recherche, cartographie des compétences, tableau de bord qualité, parcours personnalisés) et a tranché :
« tout devra être fait ». Copilot n'avait pas accès au dépôt ; chaque point a été vérifié dans le dépôt avant d'être
construit (skill `relire-un-audit-externe`).

## Ce qui existe déjà, et ce qui manquait

| Point du backlog | Dans le dépôt le 11/12/2026 | Ce qui est fait ici |
|---|---|---|
| Recherche transversale | **absente** : 1 404 liens dans l'index, aucun champ | EPIC-01 : champ de recherche en tête de l'index |
| Métadonnées unifiées (`index.json`) | dispersées : chemins, `<title>`, description, matrices, vocabulaires | `catalogue_ressources.json`, engendré par `make_index.py` |
| Navigation par compétences | présente (l'index est rangé thème → compétence → niveau → repère) | EPIC-02 : la carte des compétences (vue d'ensemble) |
| Tableau de couverture | présent (`audit_couverture.csv`, 114 repères) | EPIC-02 et 03 le montrent |
| Personnalisation des parcours | absente (le site est public et sans comptes, choix du 08/11/2026) | EPIC-04 : parcours de révision, gardé dans le navigateur |

## EPIC-01 — la recherche de l'index

- **Données** (engendrées, jamais écrites à la main) : `construire.py`, appelé par `_outils/make_index.py` à la fin de
  sa génération, avec la liste des liens de ressources qu'il vient de poser. Le catalogue est donc l'index.
  - `catalogue_ressources.json` (racine) : une ressource par ligne — titre, type, niveau, thème, compétences, codes,
    adresse, description, intertitres, mots du lexique. C'est l'« index.json » du backlog, lisible par d'autres outils.
  - `_ressources-communes/recherche/catalogue.js` : le même, compact, chargé par l'index (`<script src>`).
  - `_ressources-communes/recherche/plein_texte.js` : mot (minuscules, sans accents) → ressources qui le contiennent ;
    chargé à la première frappe (≈ 520 Ko bruts, ≈ 160 Ko compressés par GitHub Pages).
  - `_ressources-communes/recherche/lexique.js` : les définitions des `vocabulaire_<lot>.json`.
- **Moteur et interface** (écrits à la main) : `_ressources-communes/recherche/recherche.js` et `.css`.
- **Ce que l'élève peut taper** : un mot ou son début (« photo » → photorésistance), sans se soucier des accents ; un
  code (« 4e_C6.2 », « C6.2 », « C6 ») ; un niveau (« 5e ») ; un type (« QCM », « synthèse », « TP ») ; plusieurs mots
  (chacun doit se trouver dans la ressource). Un mot de lexique donne sa définition en tête. Les filtres (niveau,
  compétence, type) s'ajoutent ; l'adresse garde la recherche (`index.html?q=pieuvre&niveau=5e`).
- **Ce que la recherche lit** : titres, intertitres propres à la page (pas ceux du gabarit), description, codes et
  formulations du programme, mots du lexique, texte visible et énoncés des QCM.
- **Choix** (décisions sur la carte blanche, journal du 11/12/2026) : pas de bibliothèque extérieure (Lunr, Fuse,
  Pagefind) — aucune ne lit en `file://` sans serveur et la plus légère pèse plus que notre moteur ; pas de `fetch`
  (règle n°384) ; un mot court accentué (« dé ») se cherche tel quel, sinon il deviendrait « de » ; tout est
  déterministe, pour que deux sessions ne se disputent pas les fichiers engendrés.

## EPIC-02 et EPIC-03 — la carte des compétences et le tableau de bord qualité

- **Module** : `pages.py`, appelé par `_outils/make_index.py` juste après le catalogue. Deux pages engendrées, à la
  racine, liées depuis l'index sous la recherche (« Autres façons de trouver ») :
  - `competences.html` — la couverture du programme par niveau, un filtre de niveau, puis les 114 repères en tuiles
    (thème → compétence → niveau ; le nombre = les ressources qui travaillent le repère). Une tuile ouvre la fiche du
    repère : formulation, compétence, socle, ressources élève, ressources enseignant repliées. Adresse d'une fiche :
    `competences.html#fiche-4e_C4.1`.
  - `tableau-de-bord-qualite.html` — pour l'enseignant : chiffres clés, ressources par compétence et par niveau,
    repères les moins outillés, pages orphelines (n°272), ressources à mettre à jour (héritées, preuves manquantes,
    séquences sans lexique, pages sans licence ou sans bloc hors ligne), pages de démonstration des composants.
- **Règles du module** : tout est compté dans le dépôt, rien n'est saisi ; aucune date, ordre fixe ; une page
  orpheline est nommée, jamais liée (sinon le contrôle n°272 ne la verrait plus) ; l'atteignabilité se compte sans
  passer par l'ancien tableau.
- **Banc** : `python3 _outils/catalogue/banc_pages.py` (`--sans-navigateur` pour sauter Chromium).

## Régénérer, vérifier

```bash
python3 _outils/make_index.py                         # l'index ET le catalogue (et le reste, voir plus bas)
python3 _outils/catalogue/banc_catalogue.py           # le banc : cohérence, moteur dans node, navigateur (390/1 280 px)
python3 _outils/catalogue/banc_catalogue.py --sans-navigateur
python3 _outils/catalogue/banc_pages.py               # la carte et le tableau de bord
```

Après une fusion qui bute sur ces fichiers : `python3 _outils/resoudre_conflits_communs.py` (ils sont dans sa liste
des fichiers engendrés : il prend ceux de `main` et relance `make_index.py`).
