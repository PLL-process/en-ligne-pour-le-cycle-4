# Rapport de tests — Jardin connecté v2 (4e_C6.2, densification du 30/07/2026)

> **Ce document est un relevé historique, daté du 30/07/2026.** Il annonçait « 27/27 PASS »
> sans citer de script et sans coche : une dette honnête, mais non rejouable. La suite qui
> la paie est `tests_4e_C6.2.mjs`, livrée le 31/08/2026 dans ce dossier, et le rapport à
> jour est `rapport_tests_4e_C6.2_qcm.md` — il couvre la séquence ET le QCM, **réseau
> coupé**. Ce qui suit est conservé pour mémoire.

Suite Playwright réelle (Chromium, mobile 390×844) : **27/27 PASS**.

Couverture : titre charte, navigation ⌂, 3 barres 🧪, image des chaînes,
parcours complet des 8 activités (encoches ✔/✘, messages gradués), verrous
expérientiels (act. 3 et 5 : éditeur 🧪 exigé ; act. 6 : banc 3/3), pseudo-code
en direct (act. 4), simulateur de pompe, banc T1/T2/T3 avec frontière,
coloration règle n°13 des corrections, panneau professeur fermé par défaut,
sauvegarde/restauration localStorage, zéro erreur JS.

Non testé (hors périmètre local) : le contenu de l'iframe Vittascience
(cross-origin, connexion requise) — seul le suivi d'ouverture est vérifié.


## 03/12/2026 — Reprise espacée (n°369, n°372, en essai)

- ✅ chaque séance n°2 et suivante s'ouvre sur une reprise, et chaque bilan dit ce qui reste flou
- tests_4e_C6.2.mjs →  70 / 70
- tests_regle_311_4e_C6.2.mjs →  ══ 4e_C6.2 : 34 / 34 tests réussis ══
- tests_tp_algorigrammes_4e_C6.2.mjs →  35 / 35
- ══ mode mission : 1 page(s) jouées écran par écran, aucun refus ══
- ✅ chaque légende et chaque correction des pages demandées est aérée
- navigateur 390 px : S2:vu,lien ok,l=390,✔ | S3:vu,lien ok,l=390,✔ console vide

Non exécuté : un vrai téléphone, Firefox, Safari ; l'essai en classe.

## 24/12/2026 (soir) — Activité 1 : la grille se rejoue en étiquettes

- En mode mission, l'épinglé (n°375) s'était glissé entre les réponses et la grille, et la grille perdait ses étiquettes.
  Corrigé dans `_outils/mode_mission/mission.js`, pour toutes les pages. Relevé : 36 grilles sur 36 (35 avant).
- Le style du critère de réussite est sorti du moteur des ateliers, que son générateur réécrit ; l'affichage est le même.
- `tests_4e_C6.2.mjs` 77 / 77, TP des algorigrammes 37 / 37, n°311 34 / 34.

Non exécuté : un vrai téléphone, Safari, un lecteur d'écran.
