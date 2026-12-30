# Sources — Atelier CAO (Onshape)

## Les documents qui ont servi de source, et qui ne sont PAS redistribués ici

**Le TP « Dé » de Pascal Gouacide** (SolidWorks, usage en classe). Il a servi de **modèle de
forme** : c'est de lui que sont tirées les règles d'or n°72 à n°82. Aucune de ses phrases n'est
reprise. Il reste sa propriété.

**« Cours de modélisation 3D sur www.Onshape.com »**, Gaëtan Bussy et Hélène Carrel,
FabLab-Neuch et FabLab Ici Autour, septembre 2017, 28 pages. Consulté pour **vérifier des faits**
sur l'interface — les modes de l'outil rectangle et de l'outil cercle, le raccourci clavier qui
oriente le plan face à l'écran, la sortie d'un outil de dessin. Ce document **n'est pas
redistribué** dans le dépôt et aucune de ses images n'est reprise : ses captures datent de 2017 et
sont **en anglais**, alors que l'interface du collège est en français (règle d'or n°70).

C'est un bon manuel de **référence** — un outil par page — là où notre TP est un **parcours guidé**.
Les deux ne se remplacent pas. L'enseignant qui veut la liste complète des fonctions le trouvera
auprès du FabLab-Neuch ; l'élève qui veut construire son dé suit notre TP.

## Ce qui a été vérifié dans ce document, et repris comme fait

- l'outil **rectangle** propose bien « par sommet » et « à partir du centre » ;
- l'outil **cercle** propose « à partir du centre », « par 3 points » et « ellipse » ;
- la touche **N** oriente le plan d'esquisse face à l'écran ;
- **Échap** quitte un outil de dessin resté actif ;
- une **face d'un volume** peut servir de plan d'esquisse.

Ces cinq faits sont désormais dans le TP de 5e, écrits avec nos mots et les libellés français de
l'interface actuelle.

## Les images du dossier

`Images/presse_papier_vues.png` — rendu de notre propre modèle, produit par
`_modele/presse_papier.py`. Original, CC0.

Les seize captures du TP de 5e restent **à produire** : voir `RELEVE_DES_CAPTURES_5e.md`. Elles
devront être prises sur l'interface **française** du poste du collège (règle n°70).

## Images de résultat du TP 5e « Le dé » (10 août 2026)

`Images/tp5e_R2_cube.png` · `tp5e_R3_face1.png` · `tp5e_R4_face6.png` ·
`tp5e_R5_de_complet.png` · `tp5e_R6_conges.png` · `tp5e_R7_de_colore.png`

**Origine** : rendus ombrés produits par l'**API Onshape** (`/shadedviews`) à partir d'un
modèle construit pour ce dépôt — cube de 50 mm, 21 creux Ø 10 profondeur 5, congés 3 mm.
Ce ne sont **pas** des captures d'écran du logiciel : aucune interface, aucun élément
d'habillage Onshape n'y figure. 1600×1200, fond aplati sur blanc.
*Le `tp5e_R7_de_colore.png` décrit ici a été retiré le 12/08/2026 : le fichier qui porte ce nom
aujourd'hui est une autre image, décrite à la section « Le dé coloré du TP 5e — 18/08/2026 ».*
*Il en va de même pour `tp5e_R5_de_complet.png` et `tp5e_R6_conges.png`, retirés avec lui : les fichiers
qui portent ces noms aujourd'hui sont des **captures de Pascal**, entrées le 18/08/2026 (confirmé par
Pascal le 30/10/2026). Voir leur ligne dans l'inventaire nom par nom, sous « Tranché le 24/10/2026 par
Pascal : voie 1 ».*

**Licence** : géométrie et rendus créés pour ce dépôt, réutilisables sous la licence du
dépôt. Le modèle de référence reste ouvert dans le compte Onshape Éducateur de l'auteur.

**Contrôle exécuté** : comptage des cylindres de rayon 5 mm par face relevé sur la pièce
(1 · 6 · 2 · 5 · 3 · 4, paires opposées à 7), recoupé à l'œil sur les six vues
orthogonales ; encombrement 50 × 50 × 50 mm ; volume avant congés 116 753,3 mm³, soit
exactement 125 000 − 21 × π × 5² × 5.

**Non produites par l'API, et non simulées** : `tp5e_R1_carre.png` (esquisse sans matière)
et les neuf captures d'interface `tp5e_01` à `tp5e_09` — elles doivent montrer les panneaux
d'Onshape **en français** (règle d'or n°70).

## Les seize rendus produits le 11 août 2026 (les TP de 5e, 4e et 3e d'alors)

`Images/tp5e_R6_conges.png` · `tp5e_R7_de_colore.png` · `tp4e_R1_profil.png` →
`tp4e_R7_presse_papier.png` · `tp3e_R1_bloc.png` → `tp3e_R7_boitier_fini.png`

**Origine** : rendus ombrés produits par l'**API Onshape** (`/shadedviews`) à partir de modèles
construits pour ce dépôt. Ce ne sont **pas** des captures d'écran du logiciel : aucune interface,
aucun élément d'habillage Onshape n'y figure. Fond aplati sur blanc. *(Le `tp5e_R7_de_colore.png` de
ce jour-là a été retiré le 12/08/2026 : voir la section du 18/08/2026. Le `tp5e_R6_conges.png` de ce
jour-là aussi : le fichier qui porte ce nom aujourd'hui est une **capture de Pascal**, voir sa ligne dans
l'inventaire nom par nom, sous « Tranché le 24/10/2026 par Pascal : voie 1 ».)*

**Licence** : géométrie et rendus créés pour ce dépôt, réutilisables sous sa licence.

**Contrôles exécutés, relevés sur la pièce et non sur l'intention.**
Le dé : 21 creux répartis 1 · 6 · 2 · 5 · 3 · 4, paires opposées à 7, comptés depuis les arêtes
puis recoupés par les 21 tores du congé de 1 mm et par les 21 fonds plans d'aire 78,5398 mm² =
π·5². Volume final 115 482,72 mm³ — le chiffre de 116 753 mm³ noté précédemment était le volume
**avant** congés.
Le socle : Ø 140 × 35, volume 538 783,1401 mm³ = π·70²·35 exactement, avant congés.
Le centrage du dé : écart entre l'axe du socle et le centre du dé = **0,00 mm**, débord 45,00 mm
sur les quatre côtés, base du dé à z = 35,00 = dessus du socle. Le dé est tenu par une contrainte
d'assemblage résolue, pas par des coordonnées saisies.
La coque : 27 552,000000000004 mm³ contre 80·60·35 − 76·56·33 = 27 552 attendus.
La gorge : son fond est **une seule face** de 136,00 mm², exactement l'aire de l'anneau complet —
c'est la preuve qu'elle fait le tour **sans interruption**. Le sommet de nervure est lui aussi une
face unique de 136,00 mm².
Le jeu du joint : fond de gorge z = 33,50, sommet de nervure z = 34,00 → **0,50 mm**.

**Trois limites déclarées.**
`tp3e_R6_assemblage_coupe.png` **n'est pas une coupe des pièces de production** : l'API publique
d'Onshape ne sait pas produire de vue en coupe, et l'on ne peut pas booléiser dans un assemblage.
Les deux pièces ont donc été reconstruites dans un Part Studio dédié, puis un demi-espace
soustrait. L'équivalence est prouvée au volume (boîtier 27 113,413844746257 contre
27 113,41384474628 pour la pièce réelle ; couvercle 14 536,0 des deux côtés), mais c'est une
reconstruction.
`tp4e_R1_profil.png` n'est pas un rendu Onshape : `/shadedviews` ne montre pas les esquisses.
L'image est tracée à partir de l'esquisse réelle lue par l'API — les cotes 70 et 35 et la ligne de
construction y sont — mais son habillage est celui du traceur, pas de l'interface.
`tp3e_R5_couvercle.png` est honnête et peu démonstratif : la nervure de 1 mm est continue et
traçable sur les quatre côtés, mais à l'échelle du couvercle entier elle reste un mince liseré.

**Non produites par l'API, et non simulées** : `tp5e_R1_carre.png` (une esquisse sans matière ne
se rend pas ombrée) et les neuf captures d'interface `tp5e_01` à `tp5e_09`, qui doivent montrer
les panneaux d'Onshape **en français** (règle d'or n°70).

## Le dé coloré du TP 5e — 18/08/2026

`Images/tp5e_R7_de_colore.png` — image de résultat du palier « 🎁 Ton dé, et pas celui du voisin ».

**Ce qu'est le fichier, mesuré le 30/10/2026** : PNG de **1 095 × 957 pixels**, opaque, sur un **fond gris
sombre uni** (#333333). Il montre le dé seul, en perspective : corps vert-gris sombre, points dorés, arêtes et
bords des points adoucis. Aucun élément d'interface, aucune donnée personnelle.

**Ce que ce n'est pas** : ni le rendu de l'API du 10 août, ni celui du 11 août (tous deux 1 600 × 1 200 sur fond
blanc, vérifié dans l'historique). Ils ont été retirés le 12/08/2026, quand les points sont passés de 5 mm à
1,5 mm de profondeur.

**Origine connue** : le fichier est entré le 18/08/2026, avec ce message de livraison : « le dé doré de Pascal
devient l'image finale (R7) », et une mesure relevée sur poste réel (aire du fond d'un point, 50,265 mm²).
**Origine confirmée par Pascal le 30/10/2026** : c'est **sa capture** de la vue 3D d'Onshape, recadrée sur
la pièce — pas un rendu de l'API. Elle relève donc de la voie 1 tranchée le 24/10/2026 : sa ligne est dans
l'inventaire nom par nom, plus bas.


## Le dessin de coupe du TP « Le dé, en mieux » (30 août 2026)

`Images/coupe_calotte_5e.svg`

**Origine** : dessin vectoriel **engendré** par `../5e/5e_C7.2/calotte.py`, fonction
`dessin_coupe()`. Ce n'est ni une capture d'écran ni un rendu : c'est un tracé calculé, où
chaque cote provient du modèle géométrique et non d'un report à la main. Relancer le script
redessine le fichier à l'identique.

**Ce qu'il montre** : la face du 1 en coupe, l'ancien creux (cylindre Ø10 à fond plat, arête
vive) à gauche, la calotte à droite, la bille de Ø20 en pointillés et la hauteur de son centre.

**Contrôles, relevés sur le modèle et non sur l'intention.** Bille Ø20, profondeur 1,5 mm →
centre à 10 − 1,5 = **8,5 mm** au-dessus de la face ; largeur de la calotte
2·√(10² − 8,5²) = **Ø10,54**, soit 0,54 mm de plus que le cylindre qu'elle remplace. Volume
retiré : 67,2 mm³ contre 117,8 mm³ pour le cylindre, **43 % de moins**. Le cylindre ne devient
plus large que la calotte qu'à partir de 0,16 mm de profondeur.

**Licence** : tracé créé pour ce dépôt, réutilisable sous sa licence.

**Limite déclarée** (30/08/2026) : ce dessin était le **seul** média du quatrième TP, et il
servait à trois paliers sur huit. *Levée le 03/12/2026* : les cinq captures manquantes sont prises
(section « Captures Onshape des TP 3e et 5e bis — 03/12/2026 », plus bas) ; le dessin garde les
paliers 2 et 4, où il explique une géométrie mieux qu'une capture.

## Les 74 captures des quatre TP — famille documentée le 31/08/2026

`_outils/controle_medias.py`, livré le 31/08/2026, relevait que ce dossier portait
**74 fichiers** — 31 Mo — que ce document ne nommait pas un par un. Les voici comme
**famille**, ce qui est la seule façon honnête de parler d'eux : les nommer un par un
donnerait soixante-quatorze lignes identiques, et cacherait la seule question qui compte.

| Préfixe | Nombre | Ce que ce sont |
|---|---|---|
| `p4_…` à `p9_…` | 36 | les captures de gestes, palier par palier, du TP 5e « Le dé » |
| `tp3_…`, `tp4_…`, `tp5e_…` | 36 | les captures des TP 3e, 4e et de la reprise 5e |
| `r2_…` | 2 | deux rendus de résultat |

**Origine** : ce sont des **captures de l'interface d'Onshape**, prises en déroulant les TP sur
un poste dont l'interface est en **français** (règle d'or n°70), et recadrées sur la zone utile.
Elles ne sont ni téléchargées, ni tirées d'un manuel, ni reprises du document FabLab-Neuch cité
plus haut — dont ce fichier explique justement pourquoi il n'est **pas** redistribué.

**La question qui reste, et qu'on ne tranche pas à la place de Pascal.** Une capture d'écran
montre l'interface d'un logiciel tiers. Le geste de l'élève, le modèle, le cadrage et la
légende sont à nous ; les icônes et la disposition d'Onshape sont à Onshape. Publier ces
captures sur un dépôt ouvert relève de l'usage pédagogique, mais **ce n'est pas à un contrôle
automatique d'en décider** — pas plus qu'à l'agent qui écrit cette ligne.

Deux voies, à trancher :

1. **on assume l'usage pédagogique** — c'est la position implicite depuis août 2026, et il
   suffit alors de l'écrire ici noir sur blanc pour que la question soit close ;
2. **on demande à Onshape** — la plupart des éditeurs autorisent explicitement les captures
   à des fins d'enseignement, et une ligne de leur part vaut mieux qu'une présomption.

En attendant, les fichiers restent, leur origine est écrite, et personne ne pourra dire qu'on
ne savait pas.

**Tranché le 24/10/2026 par Pascal : voie 1.** Les captures d'interface d'Onshape restent publiées
au titre de l'usage pédagogique : prises sur un poste réel, non retouchées dans leur contenu,
chacune avec sa ligne ci-dessous (logiciel, version, langue, écran, fichier ouvert). La question est close ;
elle se rouvrirait si Onshape le demandait.

### L'inventaire, nom par nom
Écrit en toutes lettres pour deux raisons : un contrôle qui vérifie la présence d'un nom ne
peut rien faire d'un préfixe, et une capture ajoutée demain sans sa ligne doit réveiller ce
contrôle. Toutes ont la même origine et la même réserve que ci-dessus.

**TP 5e « Le dé », palier par palier (préfixes p4 à p9)** — 36 fichiers, 24819 Ko :
- `Images/p4_01_esquisse_face.png`
- `Images/p4_01b_face_a_plat.png`
- `Images/p4_01c_vue_normale_touche_N.png`
- `Images/p4_02_outil_cercle.png`
- `Images/p4_02b_cercle_trace.png`
- `Images/p4_03_cote_gauche.png`
- `Images/p4_04_cote_haut.png`
- `Images/p4_05_cote_diametre.png`
- `Images/p4_06_extrudeur.png`
- `Images/p4_07_zone_choisie.png`
- `Images/p4_08_retraite_1mm5.png`
- `Images/p4_08a_erreur_virgule.png`
- `Images/p4_M_mesures_controle.png`
- `Images/p4_R_face1.png`
- `Images/p5_01_face_opposee.png`
- `Images/p5_02_six_cercles.png`
- `Images/p5_03_cotes_posees.png`
- `Images/p5_03a_esquisse_non_resolue.png`
- `Images/p5_04_retraite.png`
- `Images/p5_M_mesures_controle.png`
- `Images/p5_Q2_repetition_lineaire.png`
- `Images/p5_R_face6.png`
- `Images/p6_01_face2_esquisse.png`
- `Images/p6_02_face2_cotes.png`
- `Images/p6_04_face5_cotes.png`
- `Images/p6_R_face2.png`
- `Images/p6_R_face3.png`
- `Images/p6_R_face5.png`
- `Images/p7_01_conge3_selection.png`
- `Images/p7_02_conge3_appercu.png`
- `Images/p7_04_conge1_21aretes.png`
- `Images/p8_01_exportateur_menu.png`
- `Images/p8_03_unites_mm.png`
- `Images/p9_01_modifier_apparence.png`
- `Images/p9_05_masse_bronze.png`
- `Images/p9_06_masse_abs.png`

**Rendus de résultat (préfixe r2)** — 2 fichiers, 1938 Ko :
- `Images/r2_mesure_fond_face1.png`
- `Images/r2_mesure_fond_face3.png`

**TP 3e « Boîtier étanche » (préfixe tp3)** — 3 fichiers, 408 Ko :
- `Images/tp3e_R2_coque.png`
- `Images/tp3e_R3_rainure.png`
- `Images/tp3e_R4_passage_cable.png`

**TP 4e « Socle d'assemblage » (préfixe tp4)** — 5 fichiers, 993 Ko :
- `Images/tp4e_R2_socle_brut.png`
- `Images/tp4e_R3_socle_moulure.png`
- `Images/tp4e_R4_deux_pieces.png`
- `Images/tp4e_R5_assemblage_libre.png`
- `Images/tp4e_R6_de_centre.png`

**TP 5e, reprise (préfixe tp5e)** — 28 fichiers, 2852 Ko :
- `Images/tp5e_01_creer_document.png`
- `Images/tp5e_01b_onglets.png`
- `Images/tp5e_01c_nom_saisi.png`
- `Images/tp5e_02_esquisse_plan.png`
- `Images/tp5e_02b_document_vide.png`
- `Images/tp5e_03_rectangle_centre.png`
- `Images/tp5e_03a_plan_haut.png`
- `Images/tp5e_03b_vue_normale.png`
- `Images/tp5e_03c_rectangle_trace.png`
- `Images/tp5e_04_cotation.png`
- `Images/tp5e_04a_double_clic.png`
- `Images/tp5e_04b_clic_simple.png`
- `Images/tp5e_04c_coche_verte.png`
- `Images/tp5e_05_carre_50.png`
- `Images/tp5e_05a_infobulle_extrudeur.png`
- `Images/tp5e_06_extruder.png`
- `Images/tp5e_06a_panneau_vide.png`
- `Images/tp5e_06b_zone_choisie.png`
- `Images/tp5e_06c_piece_creee.png`
- `Images/tp5e_06d_menu_isometrique.png`
- `Images/tp5e_07_cercle_cote.png`
- `Images/tp5e_08_enlevement.png`
- `Images/tp5e_09_conge.png`
- `Images/tp5e_10_exportateur.png`
- `Images/tp5e_11_formats.png`
- `Images/tp5e_12_export_stl.png`
- `Images/tp5e_13_retrouver.png`
- `Images/tp5e_15_bibliotheque_materiaux.png`

**TP 5e « Le dé », images de résultat des paliers 6, 7 et 9 (préfixe tp5e_R)** — 3 fichiers, 1284 Ko.
Captures de Pascal, entrées le 18/08/2026 ; longtemps décrites comme des rendus de l'API (sections du 10/08
et du 11/08) ou d'origine inconnue (R7), elles sont confirmées comme ses captures le 30/10/2026. Elles ne
font pas partie des 74 comptées le 31/08/2026.
- `Images/tp5e_R5_de_complet.png` — logiciel : Onshape ; version : celle en ligne en août 2026 (Onshape,
  logiciel en ligne, n'affiche pas de numéro) ; langue : français ; écran : fenêtre complète d'Onshape,
  thème sombre, 3 864 × 1 655 px ; fichier ouvert : document « de-5e-PRENOM-NOM », Part Studio 1, liste
  des fonctions (19), dé de 50 mm percé de ses points, vue isométrique. Le nom de compte et l'avatar, en
  haut à droite, sont masqués d'un aplat le 30/10/2026, à la demande de Pascal ; rien d'autre n'est retouché.
- `Images/tp5e_R6_conges.png` — logiciel : Onshape ; version : la même ; langue : sans objet, aucun texte
  d'interface ; écran : vue 3D seule, recadrée sur la pièce, fond gris #333333, 1 660 × 1 480 px ; fichier
  ouvert : une copie de l'espace de travail du dé de Pascal (message de livraison du 18/08/2026) — le dé
  gris, arêtes et points adoucis par les congés. Non retouchée.
- `Images/tp5e_R7_de_colore.png` — logiciel : Onshape ; version : la même ; langue : sans objet, aucun
  texte d'interface ; écran : vue 3D seule, recadrée sur la pièce, fond gris #333333, 1 095 × 957 px ;
  fichier ouvert : le dé de Pascal, coloré — corps vert-gris sombre, points dorés (section « Le dé coloré du
  TP 5e — 18/08/2026 »). Non retouchée.

## Le TP 4e « Le dé sur son socle » déroulé dans Onshape — 26/09/2026

**Origine** : captures d'écran d'**Onshape** (interface en français, thème sombre), prises en déroulant
le TP geste par geste dans un document de travail « Socle romain — Camille » ; « Camille » est un prénom
d'exemple, annoncé comme tel dans le TP (n°75). Capture de la seule zone de la page, en pixels
physiques, sans barre d'adresse ni élément du poste. Aucune donnée personnelle n'y figure, hormis
l'identifiant d'établissement « GJEP » affiché par Onshape dans le coin supérieur droit de certaines vues.

**Licence** : l'interface appartient à PTC (Onshape) ; captures reproduites à des fins d'enseignement,
pour montrer où cliquer — même régime que les captures du TP 5e. Les pièces modélisées sont celles du dépôt.

**Remplacent** les sept rendus `tp4e_R1_profil.png` → `tp4e_R7_presse_papier.png` produits par l'API le
11/08/2026 (section plus haut) : ce sont désormais de vraies vues du logiciel, et `tp4e_R1_profil.png`
montre l'esquisse réelle au lieu d'un tracé. Deux images de résultat s'ajoutent : `tp4e_R0_…` et `tp4e_R8_…`.

**Relevé en chemin, et reporté dans le TP** : l'outil s'appelle **Pivoter** ; les plans gardent leurs noms
anglais (Front, Top, Right) ; un profil entièrement contraint devient **blanc** sur le thème sombre ;
Onshape ne fixe pas la première pièce d'un assemblage ; l'export s'appelle **Exporter…** ; les unités
de l'espace de travail sont en livres par défaut. Volumes lus : socle brut 538 783,14 mm³ (= π·70²·35),
socle mouluré 534 608,921 mm³, dé importé 123 196,654 mm³ ; masses : socle en Bronze (8-14 % Sn)
4 357,063 g, dé en ABS 129,603 g.

Images de résultat :

- `Images/tp4e_R0_document_range.png`
- `Images/tp4e_R1_profil.png`
- `Images/tp4e_R2_socle_brut.png`
- `Images/tp4e_R3_socle_moulure.png`
- `Images/tp4e_R4_deux_pieces.png`
- `Images/tp4e_R5_assemblage_libre.png`
- `Images/tp4e_R6_de_centre.png`
- `Images/tp4e_R7_presse_papier.png`
- `Images/tp4e_R8_export_stl.png`

Captures de gestes :

- `Images/tp4e_01_menu_creer.png`
- `Images/tp4e_02_nouveau_document.png`
- `Images/tp4e_04_onglet_menu.png`
- `Images/tp4e_05_esquisse_plan.png`
- `Images/tp4e_06_plan_front.png`
- `Images/tp4e_07_axe_trace.png`
- `Images/tp4e_08_bouton_construction.png`
- `Images/tp4e_09_axe_construction.png`
- `Images/tp4e_10_rectangle_par_sommet.png`
- `Images/tp4e_11_profil_trace.png`
- `Images/tp4e_12_cote_hauteur_saisie.png`
- `Images/tp4e_13_profil_defini.png`
- `Images/tp4e_14_bouton_pivoter.png`
- `Images/tp4e_15_panneau_pivoter.png`
- `Images/tp4e_16_pivoter_apercu.png`
- `Images/tp4e_17_volume_socle_brut.png`
- `Images/tp4e_18_bouton_conge.png`
- `Images/tp4e_19_menu_conge_chanfrein.png`
- `Images/tp4e_20_conge_haut_6.png`
- `Images/tp4e_21_conge_bas_3.png`
- `Images/tp4e_22_menu_plus.png`
- `Images/tp4e_23_importer_dialogue.png`
- `Images/tp4e_24_onglets_apres_import.png`
- `Images/tp4e_25_panneau_inserer.png`
- `Images/tp4e_26_menu_piece.png`
- `Images/tp4e_27_fixer_socle.png`
- `Images/tp4e_28_bouton_liaison_fixe.png`
- `Images/tp4e_29_connecteurs_proposes.png`
- `Images/tp4e_30_liaison_apercu.png`
- `Images/tp4e_31_bouton_inverser.png`
- `Images/tp4e_32_menu_exporter.png`
- `Images/tp4e_34_liste_formats.png`
- `Images/tp4e_35_options_export.png`
- `Images/tp4e_36_materiau_bronze.png`
- `Images/tp4e_38_unites_gramme.png`
- `Images/tp4e_39_masse_socle_bronze.png`
- `Images/tp4e_42_apparence_de.png`

## Le dé fourni du TP 4e « Le dé sur sa pointe » — 27/09/2026

`de_55_calottes.step` · **Origine** : engendré par `_generation/de_55_calottes.py` avec le noyau
OpenCascade (OCP), à partir des seules formules du modèle de référence du professeur (Variable Studio
« Variables phi » du document Onshape « de-4e-GJEP-dore ») : arête C = 89/φ ≈ 55,005 mm, arêtes
arrondies Rde = C/φ⁴, 21 calottes sphériques (ouverture C/φ⁴, profondeur C/φ⁷, rayon
R = (d²/4 + h²)/2h), faces opposées sommant à 7, dé centré sur l'origine.

**Contrôle** : volume 156 909,20 mm³, contre 156 909,11 mm³ pour le dé du modèle de référence lu dans
Onshape (écart relatif 6 × 10⁻⁷) ; solide valide ; 21 calottes.

**Licence** : géométrie créée pour ce dépôt, réutilisable sous sa licence.

## Captures Onshape du TP 4e « Le dé sur sa pointe » — 27-28/09/2026

**Origine** : captures d'écran d'Onshape (interface française, thème sombre), prises en déroulant le TP
geste par geste dans un document neuf « Dé sur sa pointe — Camille » ; « Camille » est un prénom
d'exemple, annoncé comme tel dans le TP (n°75). Capture de la seule zone de la page, sans barre
d'adresse ni élément du poste. Aucune donnée personnelle, hormis l'identifiant d'établissement « GJEP »
affiché par Onshape en haut à droite de certaines vues. Trois gestes au tracé trop fin pour la souris
sur une connexion lente (profil de la moulure, congé des huit arêtes, esquisse des deux axes) ont été
posés par l'API REST d'Onshape dans le même document, puis ouverts dans l'interface pour la capture :
l'écran montré est celui que l'élève obtient.

**Licence** : l'interface appartient à PTC (Onshape) ; captures reproduites à des fins d'enseignement,
pour montrer où cliquer — même régime que les captures du TP 5e.

**Relevé à l'écran, et reporté dans le TP** : l'outil est **Polygone inscrit** (« défini sur un cercle
inscrit »), et non circonscrit ; le nombre de côtés se change en double-cliquant sur l'étiquette posée
près du polygone ; l'arc est **Arc à partir du centre** ; l'outil **Dérivé** est dans la liste de l'outil
**Plan** ; **Transformer** est dans la liste de l'outil **Booléen**, et la rotation y s'appelle **Pivoter** ;
le Booléen dit **Conserver les outils**, et son décalage demande **Décaler tout** ; φ exige le type
**Nombre** dans le Variable Studio ; renommer l'onglet du Variable Studio renomme aussi son tableau.
Valeurs lues : dé dérivé 156 909,23 mm³ ; étendue verticale du dé dressé ± 41,761 mm ; translation
55,801 mm ; socle 145 053,47 mm³ avant l'empreinte, 144 417,53 mm³ après ; masses : socle en
Bronze (8-14 % Sn) 1 177,003 g, dé en ABS 165,069 g.

**Reprises** sur le nouveau modèle, sous le même nom : `tp4e_36_materiau_bronze.png`,
`tp4e_38_unites_gramme.png`, `tp4e_39_masse_socle_bronze.png`, `tp4e_42_apparence_de.png`.

**Retirées du dépôt** le 28/09/2026, n'étant plus citées par aucune page : les 30 captures de l'ancien
TP « Le dé sur son socle » qui n'ont pas d'équivalent dans le nouveau (`tp4e_02`, `07`, `09` à `13`,
`15` à `17`, `19` à `21`, `23` à `31`, `tp4e_R0` à `tp4e_R7`). Les listes plus haut les gardent pour
l'historique.

Images de résultat :

- `Images/dsp_R0_nombre_or.png`
- `Images/dsp_R1_plinthe.png`
- `Images/dsp_R2_profil.png`
- `Images/dsp_R3_socle.png`
- `Images/dsp_R4_de_centre.png`
- `Images/dsp_R5_de_pointe.png`
- `Images/dsp_R6_de_pose.png`
- `Images/dsp_R7_empreinte.png`
- `Images/dsp_R9_presse_papier.png`

Captures de gestes :

- `Images/dsp_01_document_neuf.png`
- `Images/dsp_02_variable_studio_vide.png`
- `Images/dsp_03_variable_phi.png`
- `Images/dsp_03a_type_nombre.png`
- `Images/dsp_04_variables_toutes.png`
- `Images/dsp_05_octogone_trace.png`
- `Images/dsp_05a_polygone_inscrit.png`
- `Images/dsp_06_octogone_cote.png`
- `Images/dsp_06a_cote_variable.png`
- `Images/dsp_07_extruder_plinthe.png`
- `Images/dsp_08_profil_moulure.png`
- `Images/dsp_08a_arc_centre.png`
- `Images/dsp_09_pivoter_moulure.png`
- `Images/dsp_10_conge_plinthe.png`
- `Images/dsp_11_deriver_de.png`
- `Images/dsp_11a_importer.png`
- `Images/dsp_11b_outil_derive.png`
- `Images/dsp_11c_choisir_de.png`
- `Images/dsp_12_esquisse_axes.png`
- `Images/dsp_13_rotation_45.png`
- `Images/dsp_13a_menu_booleen.png`
- `Images/dsp_13b_type_pivoter.png`
- `Images/dsp_14_rotation_35.png`
- `Images/dsp_15_translation.png`
- `Images/dsp_16_booleen_empreinte.png`
- `Images/dsp_17_empreinte_vue.png`
- `Images/dsp_18_apparence_socle.png`

## Réemploi dans les synthèses élève (n°316) — 29/10/2026

Quatre images déjà documentées plus haut montrent l'objet dans la carte « Ce que je dois retenir »
des synthèses élève. Aucune n'est copiée ni retouchée : chaque page pointe vers ce dossier.

- `Images/tp5e_R7_de_colore.png` — le dé coloré : `5e/5e_C7.6/Synthèses/synthese_eleve_5e_C7.6.html` et
  `5e/5e_C7.2/Synthèses/synthese_eleve_5e_C7.2.html` (la même image pour le même dé).
- `Images/coupe_calotte_5e.svg` — en vignette, partie 4 de `5e/5e_C7.2/Synthèses/synthese_eleve_5e_C7.2.html`.
- `Images/dsp_R9_presse_papier.png` — le dé sur son socle : `4e/4e_C7.6/Synthèses/synthese_eleve_4e_C7.6.html` et
  `atelier-cao/Synthèses/synthese_eleve_CAO.html`.
- `Images/tp3e_R7_boitier_fini.png` — le boîtier, couvercle soulevé : `3e/3e_C7.6/Synthèses/synthese_eleve_3e_C7.6.html`.

Les légendes disent « Capture d'écran » pour `dsp_R9` (capture d'interface, 27-28/09/2026) et « Image
Onshape » pour `tp5e_R7` (capture de Pascal, confirmée le 30/10/2026 ; section du 18/08/2026) et `tp3e_R7` (rendu de l'API,
11/08/2026). « Image Onshape » reste juste dans les deux cas.

**Vérifié le 30/10/2026** : le fichier `tp5e_R7_de_colore.png` mesure bien 1 095 × 957 pixels, sur fond gris
sombre. Il avait été remplacé le 18/08/2026 sans que sa ligne suive ; elle est désormais écrite (section
« Le dé coloré du TP 5e — 18/08/2026 »). La question « capture ou rendu » est tranchée le 30/10/2026 : capture
de Pascal.

## La spirale de la fiche arts plastiques — 06/11/2026

Figure « La spirale, construite sur les cotes de l'objet » de `fiche_arts_tp_4e_socle.html`.

**Origine** : dessin vectoriel **engendré** par `_generation/spirale_fibonacci.py`, incrusté dans la
page (SVG en ligne, aucun fichier image, aucune ressource distante — règle n°40). Relancer le script
redonne le même SVG, octet pour octet. Ce n'est ni une capture ni un rendu : un tracé calculé, où
chaque carré et chaque quart de cercle viennent des deux cotes de l'objet, 89 mm (le socle sur plats)
et 55 mm (l'arête du dé), 1 unité = 1 mm.

**Contrôles, dans le script** : les dix carrés (55, 34, 21, 13, 8, 5, 3, 2, 1, 1) pavent exactement le
rectangle (somme des aires = 4 895 = 89 × 55) ; chaque arc commence là où le précédent finit.

**Licence** : original, CC0.

**Réemploi** : `Images/dsp_R9_presse_papier.png` (capture Onshape documentée plus haut) paraît aussi
dans cette fiche, avec la même légende d'origine que dans les synthèses élève.

## Captures Onshape des TP 3e et 5e bis — 03/12/2026

**Origine** : captures d'écran d'Onshape (version 1.224.94820, interface en **français**, thème sombre),
prises par l'agent dans le navigateur Chrome de Pascal, sur le compte de l'établissement, en déroulant les
paliers concernés. Capture de la seule zone de la page, sans barre d'adresse ni élément du poste ;
aucune retouche du contenu. Seule donnée d'identification : l'identifiant d'établissement « GJEP »,
affiché par Onshape en haut à droite de deux vues, et dans le nom de deux documents de la page
Documents (`de-5e-GJEP`, `de-4e-GJEP-monobloc`). Les noms écrits dans les captures sont des **exemples**,
annoncés comme tels dans les TP (n°75) : `Boitier capteur - CD` (CD, des initiales d'exemple) et
`de-5e-PRENOM-NOM`.

**Les documents de travail**, laissés dans le compte : `Boitier capteur - CD`, document neuf, où l'onglet
« Boitier » a été renommé au palier 1, puis où le Part Studio du boîtier du document « TP 3e — Boitier
capteur » (modèle du 10/08/2026) a été collé et choisi comme vignette du document — c'est cette vignette
que montre `tp3e_R8` ; et `de-5e-PRENOM-NOM`, copie de l'espace de travail du dé de Pascal (`de-5e-GJEP`),
où le TP 5e bis a été déroulé geste par geste : onglet dupliqué et renommé « Dé v2 », `Extruder 2`
exclu, plan décalé de 8,5 mm, point coté à 25 / 25, demi-disque de Ø20 qui pivote en mode Retirer,
mesure, apparence bleue.

**Licence** : l'interface appartient à PTC (Onshape) ; captures reproduites à des fins d'enseignement,
au titre de la voie 1 tranchée par Pascal le 24/10/2026 (section des 74 captures, plus haut).

**Ce que la séance a constaté, et qui a changé les TP** : dans l'interface française, la mise de côté
d'une fonction s'appelle **Exclure** (« Supprimer », dans le même menu, efface) ; Onshape n'a **pas
d'outil Sphère** (ni dans la barre, ni dans la recherche d'outils) : la calotte se creuse avec
**Pivoter** ; une distance se tape avec un **point** (`8,5` rend la case rouge) ; l'onglet dupliqué
s'appelle « … Copy » ; le diamètre mesuré du creux est **10.536 mm**, celui que donne `calotte.py`.

**L'inventaire, nom par nom** — 7 fichiers :
- `Images/tp3e_R0_onglet_boitier.png` — TP 3e, palier 1 : **montage** de deux bandes de la même capture,
  le haut de l'écran (le nom du document) et le bas (l'onglet « Boitier »), l'une sous l'autre, chacune
  annoncée par une ligne de texte ; l'écran entier, réduit à la largeur d'une page, rendait les deux
  illisibles.
- `Images/tp3e_R8_retrouve.png` — TP 3e, palier 8 : la page Documents, recadrée sur la bande « Ouvert en
  dernier par moi » : le boîtier en tête avec sa vignette.
- `Images/tp5eb_R1_deux_onglets.png` — TP 5e bis, palier 1 : la bande des onglets, « Part Studio 1 »
  et « Dé v2 », ce dernier ouvert.
- `Images/tp5eb_R2_creux_exclu.png` — TP 5e bis, palier 3 : l'arbre, `Extruder 2` grisé et barré ; le
  dé, la face du 1 lisse. La bande vide entre l'arbre et le dé est retirée (un trait sombre marque la
  coupe).
- `Images/tp5eb_R3_calotte.png` — TP 5e bis, palier 5 : la calotte de près, à côté d'un ancien creux à
  fond plat.
- `Images/tp5eb_R4_mesure_1054.png` — TP 5e bis, palier 6 : le bord du creux surligné, « Diamètre :
  10.536 mm » en bas à droite.
- `Images/tp5eb_R5_v1_v2.png` — TP 5e bis, palier 8 : **montage** de deux captures prises sous le même
  angle (vue isométrique, « zoomer pour ajuster »), l'onglet d'origine et l'onglet « Dé v2 », posées
  côte à côte et ramenées à la même échelle (la seconde agrandie de 8 %), avec une légende sous
  chacune. Onshape ne montre pas deux Part Studios ensemble : le montage le dit dans son texte
  alternatif.

## Réemploi en tête des TP et sur leurs pages d'orientation — 03/12/2026

Demande de Pascal (« je ne vois pas l'image complète du dé avec le socle complet ») : l'objet fini
se montre avant le premier geste. Quatre images déjà documentées plus haut ; aucune n'est copiée
ni retouchée, chaque page pointe vers ce dossier.

- `Images/tp5e_R7_de_colore.png` — en tête de `tp_5e_de_onshape.html` (champ `objet_fini` du scénario)
  et sur `5e/5e_C7.6/tp_5e_de_onshape.html`. Légende : « Image Onshape ».
- `Images/tp5eb_R5_v1_v2.png` — en tête de `tp_5e_de_calottes.html` et sur
  `5e/5e_C7.2/tp_5e_de_calottes.html`. Légende : « Montage de deux captures d'écran d'Onshape ».
- `Images/dsp_R9_presse_papier.png` — en tête de `tp_4e_socle_assemblage.html` et sur
  `4e/4e_C7.2/tp_4e_socle_assemblage.html` et `4e/4e_C7.6/tp_4e_socle_assemblage.html`.
  Légende : « Capture d'écran d'Onshape ».
- `Images/tp3e_R7_boitier_fini.png` — en tête de `tp_3e_boitier_etanche.html` et sur
  `3e/3e_C7.2/tp_3e_boitier_etanche.html` et `3e/3e_C7.6/tp_3e_boitier_etanche.html`.
  Légende : « Image Onshape ».

**Constat sur `dsp_R9_presse_papier.png`** (vérifié en agrandissant l'image) : les huit congés de la
plinthe y sont, au rayon `#Rsocle` ≈ 4,96 mm du palier 5. Ils se voient à peine, et c'est la
géométrie : sur un angle d'octogone (135°), ce rayon ne rogne le coin que de 0,4 mm, contre 2 mm
sur un angle droit. L'étape du palier 5 le dit désormais à l'élève.

## Noms d'exemple sur les captures, et un recadrage — 04/12/2026

**Décision de Pascal (03/12/2026)** : dans les quatre TP, l'élève nomme son document avec **ses
initiales**, plus avec son nom. Les textes des TP le disent désormais partout. **Les captures, elles,
n'ont pas été reprises** : elles montrent toujours le nom du document qui a servi à les prendre, et
chaque TP l'annonce comme un **nom d'exemple** à l'étape où l'élève nomme son document (n°75).

| TP | Nom lu sur les captures | Captures qui le montrent |
|---|---|---|
| 5e « Construire un dé » | `de-5e-PRENOM-NOM` | 49 : le champ de `tp5e_01c_nom_saisi.png` ; la page Documents de `tp5e_01_creer_document.png` et `tp5e_13_retrouver.png` ; la barre du haut de 46 vues de travail (`p4_*` à `p9_01`, `tp5e_02b` à `tp5e_06c`, `tp5e_R1`, `R2`, `R5`) |
| 5e, export | `Dé - GJEP` (nom du fichier) | 1 : `tp5e_12_export_stl.png` |
| 4e « Le dé sur sa pointe » | `Dé sur sa pointe — Camille` | 2 : `dsp_01_document_neuf.png`, `dsp_11c_choisir_de.png` |
| 3e « Le boîtier étanche » | `Boitier capteur - CD` (déjà des initiales) | 2 : `tp3e_R0_onglet_boitier.png`, `tp3e_R8_retrouve.png` |

Le compte a été fait par lecture optique des 138 images du dossier (tesseract) ; les vues qui portent
le nom ailleurs que dans la barre du haut ont été relues à l'œil. **Pour que les captures montrent des initiales**, il faut renommer le document
d'exemple dans Onshape (`de-5e-CD`, `Dé sur sa pointe - CD`) et reprendre ces vues en déroulant les
TP : c'est une séance de captures, pas une retouche — un nom réécrit dans une image serait une
retouche du contenu, que ce registre interdit.

**Recadrage de `Images/p4_04_cote_haut.png`** (TP 5e, palier 4) : la capture portait en tête le
bandeau du navigateur « Claude a démarré le débogage de ce navigateur », qui n'appartient pas à
Onshape. Les 193 lignes du haut sont retirées (3 864 × 1 664 px → 3 864 × 1 471 px) ; le reste de
l'image est identique au pixel près, vérifié par comparaison. C'est un recadrage, comme les
captures du 03/12/2026 (« sans barre d'adresse ni élément du poste »), pas une retouche. Les 137
autres images du dossier ont été passées au même filtre (couleur de la première bande) : aucune
autre ne porte ce bandeau.

## Quatre gestes constatés sur Onshape, et la fenêtre Exporter reprise — 04/12/2026

**Demande de Pascal** (03/12/2026, choix « 2a ») : vérifier sur Onshape, dans son Chrome, les gestes que la
relecture de l'audit du 03/12 avait corrigés sans les rejouer. Fait le 04/12/2026 par l'agent (extension Claude in
Chrome), compte de l'établissement, interface en français, sur les documents d'exemple `de-5e-PRENOM-NOM` et
« Dé sur sa pointe — Camille ».

**Une image reprise** : `Images/tp4e_R8_export_stl.png` (TP 4e, palier 10). La fenêtre **Exporter** de l'onglet
« Presse-papier », réglée comme le palier le demande désormais : STL, Binaire, Millimeter, Fin, « Télécharger et
stocker le fichier dans un nouvel onglet », case « Exporter des pièces uniques dans des fichiers individuels »
**cochée** (l'ancienne vue, du 27-28/09/2026, la montrait décochée, avec l'option « Télécharger »). 1 012 × 1 176 px.
La fenêtre a été réduite à 72 % le temps de la prise, pour tenir en entier dans le navigateur (elle défile, sinon) :
c'est un changement d'échelle, pas une retouche. Rien n'a été exporté pour cette vue (bouton Annuler).
**Licence** : interface de PTC (Onshape), voie 1 du 24/10/2026, comme les autres captures.

**Ce que la séance a constaté** (détail au journal, entrée du 04/12/2026) :
- un **axe de construction ferme** un profil d'esquisse : l'intérieur reste teinté, et la révolution se recalcule
  sans erreur (essai sur `Esquisse 2`, puis annulé) ;
- dans l'outil **Congé**, cliquer le **fond** d'un creux est accepté (« Face de Extruder 4 ») et arrondit son bord,
  le cercle du bas ; cliquer une **face du dé** prend ses bords et ses cercles d'entrée (« Face de Extruder 1 ») ;
- l'export d'un Part Studio à **deux pièces**, case décochée, donne **un seul** STL (136 356 triangles, la somme
  des deux pièces) ; case cochée, un `.zip` qui contient `Presse-papier - Socle.stl` et `Presse-papier - Dé.stl` ;
- un fichier stocké devient un **onglet** du document, au nom du fichier (`Presse-papier.stl`, `Presse-papier.zip`).

**Le texte alternatif de `dsp_08_profil_moulure.png`** disait « coté : 35, 19, 5 et 3 » ; l'image ne montre aucune
cote. Il décrit maintenant ce qu'on voit : le profil fermé et teinté, contre l'axe en trait mixte.

**Laissé dans le compte** : l'onglet `Presse-papier.zip` du document « Dé sur sa pointe — Camille », créé le
04/12/2026 à 5 h 37 (il n'est pas de cette séance : il était là à l'ouverture). L'onglet d'essai `Presse-papier.stl`
de cette séance est supprimé ; les deux documents sont dans l'état où ils ont été trouvés.

## Quatre captures reprises avec des initiales — 05/12/2026

**Décision de Pascal** (« 4a » du 03/12, puis carte blanche le 05/12/2026) : faire montrer aux captures des
initiales là où le nom est le sujet de l'étape. Reprises le 05/12/2026 par l'agent (extension Claude in Chrome),
compte de l'établissement, interface en français, thème sombre. **Licence** : interface de PTC (Onshape), voie 1
du 24/10/2026, comme les autres captures. Aucune retouche : la fenêtre a été réduite (zoom de la page) quand elle
ne tenait pas dans le navigateur, ce qui change l'échelle, pas le contenu.

| Image | Ce qu'elle montre | Comment |
|---|---|---|
| `tp5e_01c_nom_saisi.png` (700 × 636) | « Nouveau document », nom tapé `de-5e-CD` | fenêtre fermée par **Annuler** : aucun document créé |
| `tp5e_12_export_stl.png` (537 × 522) | « Exporter » : `de-5e-CD`, STL, Binaire, Millimeter, Fin, « Télécharger et stocker… » | **Annuler** : rien exporté |
| `dsp_01_document_neuf.png` (1 568 × 556) | un document neuf, vide, « Dé sur sa pointe - CD » | document créé pour la vue, puis envoyé à la **Corbeille** d'Onshape (récupérable 30 jours) |
| `dsp_11c_choisir_de.png` (642 × 470) | « Sélectionner Part Studio », document actif « Dé sur sa pointe - CD » | fonction Dérivé ouverte puis **annulée** |

**Changé dans le compte** : le document d'exemple « Dé sur sa pointe — Camille » s'appelle désormais
**« Dé sur sa pointe - CD »** ; dans son `Esquisse 2`, l'axe de révolution est passé en **ligne de construction**
(touche `q`), comme le TP le demande : le profil reste fermé et teinté, la révolution se recalcule sans erreur.
`de-5e-PRENOM-NOM` n'est pas renommé : ses 47 autres vues le montrent en haut de l'écran, et le TP l'annonce
comme un ancien nom d'exemple.

## Essais prédits (05/12/2026)

Dessins originaux, écrits en code dans la page (aucun fichier image), par l'écosystème Pascal/Claude (Fable), sur l'audit ChatGPT du 04/12/2026 relu point par point. Licence du dépôt, **CC BY-NC-SA 4.0** (règle d'or n°321) ; moteur commun `_outils/essai_predit/`, posé par `_generation/build_tp.py`.

| Bloc | Ce que montre le dessin | Source |
|---|---|---|
| `#ep-de-coupe` (`tp_5e_de_calottes.html`, palier 6) | l'ancien point (Ø10, fond plat) et la calotte (Ø10,54, fond rond), de face puis en coupe, à la même échelle ; cotes reprises de `coupe_calotte_5e.svg` et de `_generation/de_55_calottes.py` | `_generation/essais_predits/ep-de-coupe.ep` |
| `#ep-socle-volume` (`tp_4e_socle_assemblage.html`, palier 9) | la pointe du dé (arrondi Rde = C/φ⁴ ≈ 8 mm) enfoncée de 5 mm dans le socle, en coupe simplifiée par le plan de symétrie ; la zone commune ; la loupe du jeu de 0,25 mm. Volumes (559 et 636 mm³) repris du « Côté maths » du palier | `_generation/essais_predits/ep-socle-volume.ep` |

## Le presse-papier en 3D, avec la coupe — 05/12/2026

Audit « Ultra-premium total » (§ C : « modèle 3D interactif avec coupe animée pour Voir en coupe, et socle nombre
d'or »), mis en œuvre sur la carte blanche de Pascal du 05/12/2026.

| Fichier | Ce que c'est | Provenance | Licence |
|---|---|---|---|
| `Films/presse_papier_fonctionnement.webm` · `.mp4` · `.fr.vtt` ; `Images/presse_papier_fonctionnement.jpg` (affiche = dernière image, n°176) ; `Images/presse_papier_fonctionnement_bande.jpg` (la bande d'images) | Le film « Comment ça marche ? » : un coup de vent emporte des feuilles ; un presse-papier se construit : un octogone extrudé, un profil qui tourne autour d'un axe, un dé tourné deux fois puis posé sur sa pointe ; les feuilles restent là. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/presse_papier/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; photographiés, CC0 (Poly Haven, ambientCG) : lieu « Lebombo », bois « Wood 027 » (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « Victoria » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |

Aucun modèle tiers, aucune capture d'Onshape (la page le dit : « ce n'est pas une capture d'Onshape »). Le moteur 3D
(three.js 0.187.0, licence MIT) est commun au site : `_ressources-communes/objet3d/`.

## Ajout du 10/12/2026 — schéma de la casquette (TP de 3e, palier 8)

| Fichier | Nature | Auteur | Licence | Où |
|---|---|---|---|---|
| `Images/tp3e_casquette_coupe.svg` | Schéma en coupe, dessiné à la main en SVG pour la correction du palier « À toi — la casquette anti-pluie » : débord de 5 mm, retour de 2 mm, nervure dans la gorge. Ce n'est pas une capture d'Onshape. | Pascal Gouacide (dessin produit avec Claude) | CC BY-NC-SA 4.0, comme le site | `tp_3e_boitier_etanche.html`, correction du palier 8 |

## L'objet 3D à tourner, refait en rendu réaliste (24/12/2026)

Demande de Pascal du 24/12/2026 : « les modèles 3D devraient être réalistes et ultra premium […] c'est valable pour les autres animations en 3D ». Le modèle
Blender d'avant et ses deux images (`.png`) ont quitté le site ; ils restent dans l'historique git.

| Fichier | Ce que c'est | Provenance | Licence |
|---|---|---|---|
| `Images/presse_papier_3d_modele.js` (le modèle, 1,1 Mo, chargé au clic seulement) ; `Images/presse_papier_3d_affiche.webp` · `presse_papier_3d_affiche_etroite.webp` (l'image fixe, large et étroite) | Presse-papier du TP 4e, tel qu'il sort de l'imprimante 3D : plinthe, moulure, dé, aux cotes du Variable Studio (M = 89 mm, φ), relues dans le modèle par `tests_objet3d_presse_papier.py` | Création originale de ce dépôt : pièces dessinées en code (`_outils/objet3d/objets/presse_papier/objet.js`), d'après le film `_outils/film_3d/films/presse_papier/` ; sans marque ni logo ; lumière calculée d'avance (`_outils/objet3d/realiste/`) ; vue three.js 0.187.0 (licence MIT, `_ressources-communes/objet3d/`) | CC0, comme les images du dépôt |


## Boucle 14 — planches de lecture de captures existantes (30 décembre 2026)

Les fichiers ci-dessous **gardent leur chemin de consultation** afin que les pages engendrées et les TP ne divergent pas. Ils présentent maintenant la capture historique en contexte, accompagnée d’un détail agrandi du geste. Ce sont des planches documentaires, et non de nouvelles captures ni des interfaces regénérées. Les pixels de l’interface de départ ne sont pas retouchés ; seuls le cadrage, l’agrandissement et les repères extérieurs sont ajoutés. Les légendes et droits historiques ci-dessus restent applicables à la capture. Aucun résultat de test, cote, bloc ni donnée logicielle n’a été inventé.

Les originaux ci-dessous sont accessibles sans perte : chaque archive est **octet pour octet identique** au blob Git du fichier avant cette boucle. Les pages, alt, scénarios, générateurs, programmes, films et voix sont inchangés. Les captures ayant des zones ou zooms HTML positionnés ont été explicitement exclues.

| Planche en usage | Capture source exacte (archive) | Amélioration de lecture |
|---|---|---|
| [p4_03_cote_gauche.png](Images/p4_03_cote_gauche.png) | [p4_03_cote_gauche_original_b14.png](Images/p4_03_cote_gauche_original_b14.png) | Le nombre et la ligne de cote se perdent dans la vue 3D complète ; le détail isole le bord gauche et le centre du cercle. Agrandissement mesuré : ×1.62 à largeur égale. |
| [p4_04_cote_haut.png](Images/p4_04_cote_haut.png) | [p4_04_cote_haut_original_b14.png](Images/p4_04_cote_haut_original_b14.png) | Le trait vertical et son 25 doivent rester associés à la face ; le détail rend les deux repères lisibles. Agrandissement mesuré : ×2.21 à largeur égale. |
| [p4_05_cote_diametre.png](Images/p4_05_cote_diametre.png) | [p4_05_cote_diametre_original_b14.png](Images/p4_05_cote_diametre_original_b14.png) | Le Ø10 et son trait de cote voisinent avec deux autres cotes ; zoom de la même face, sans changer les mesures. Agrandissement mesuré : ×2.18 à largeur égale. |
| [p4_06_extrudeur.png](Images/p4_06_extrudeur.png) | [p4_06_extrudeur_original_b14.png](Images/p4_06_extrudeur_original_b14.png) | L'infobulle réelle de l'outil est petite ; le détail isole son nom et son texte sans remplacer la capture. Agrandissement mesuré : ×2.02 à largeur égale. |
| [p4_08_retraite_1mm5.png](Images/p4_08_retraite_1mm5.png) | [p4_08_retraite_1mm5_original_b14.png](Images/p4_08_retraite_1mm5_original_b14.png) | Le panneau de paramétrage occupe moins d'un quart de la capture : agrandir les onglets et la profondeur réellement présents. Agrandissement mesuré : ×1.52 à largeur égale. |
| [p4_M_mesures_controle.png](Images/p4_M_mesures_controle.png) | [p4_M_mesures_controle_original_b14.png](Images/p4_M_mesures_controle_original_b14.png) | La fenêtre Mesure est à droite et les valeurs étaient minuscules ; le détail montre le panneau réel, avec la sélection dans la vue générale. Agrandissement mesuré : ×2.0 à largeur égale. |
| [p5_03_cotes_posees.png](Images/p5_03_cotes_posees.png) | [p5_03_cotes_posees_original_b14.png](Images/p5_03_cotes_posees_original_b14.png) | Les valeurs 11, 39 et Ø10 de la face seront lisibles à l'agrandissement sans changer les cotes ni le positionnement. Agrandissement mesuré : ×1.29 à largeur égale. |
| [p5_04_retraite.png](Images/p5_04_retraite.png) | [p5_04_retraite_original_b14.png](Images/p5_04_retraite_original_b14.png) | Le panneau Extrudeur et la profondeur sont isolés du décor ; la sélection des six zones reste visible dans la vue générale. Agrandissement mesuré : ×1.46 à largeur égale. |
| [p7_04_conge1_21aretes.png](Images/p7_04_conge1_21aretes.png) | [p7_04_conge1_21aretes_original_b14.png](Images/p7_04_conge1_21aretes_original_b14.png) | Deux détails complémentaires : liste de sélection et bord du creux, tous deux extraits de la même capture, aucune arête redessinée. Agrandissement mesuré : ×2.05, ×1.69 à largeur égale. |
| [p8_03_unites_mm.png](Images/p8_03_unites_mm.png) | [p8_03_unites_mm_original_b14.png](Images/p8_03_unites_mm_original_b14.png) | Les menus d'export sont centraux mais réduits à l'écran de l'élève ; agrandissement du champ Unités et de la valeur existante. Agrandissement mesuré : ×1.73 à largeur égale. |
| [dsp_02_variable_studio_vide.png](Images/dsp_02_variable_studio_vide.png) | [dsp_02_variable_studio_vide_original_b14.png](Images/dsp_02_variable_studio_vide_original_b14.png) | Le tableau de variables et son onglet sont très éloignés dans le grand espace vide ; deux zooms fidèles sur les deux zones. Agrandissement mesuré : ×1.43, ×1.79 à largeur égale. |
| [tp4e_06_plan_front.png](Images/tp4e_06_plan_front.png) | [tp4e_06_plan_front_original_b14.png](Images/tp4e_06_plan_front_original_b14.png) | Le plan et le panneau d'esquisse se lisent mal dans la vue de tous les plans ; focus sur l'arbre et le champ effectivement ouverts. Agrandissement mesuré : ×1.82 à largeur égale. |
| [dsp_07_extruder_plinthe.png](Images/dsp_07_extruder_plinthe.png) | [dsp_07_extruder_plinthe_original_b14.png](Images/dsp_07_extruder_plinthe_original_b14.png) | La profondeur et Direction opposée sont affichées très petit sur le panneau ; le modèle complet reste en repère visuel. Agrandissement mesuré : ×1.7 à largeur égale. |
| [dsp_09_pivoter_moulure.png](Images/dsp_09_pivoter_moulure.png) | [dsp_09_pivoter_moulure_original_b14.png](Images/dsp_09_pivoter_moulure_original_b14.png) | Les champs Ajouter, axe et Pivot complet sont regroupés et grossis ; aucune modification de leur valeur réelle. Agrandissement mesuré : ×1.72 à largeur égale. |
| [dsp_10_conge_plinthe.png](Images/dsp_10_conge_plinthe.png) | [dsp_10_conge_plinthe_original_b14.png](Images/dsp_10_conge_plinthe_original_b14.png) | La liste Arête et le champ Rayon sont agrandis, tandis que les arêtes réellement sélectionnées restent dans le contexte. Agrandissement mesuré : ×1.76 à largeur égale. |
| [dsp_13_rotation_45.png](Images/dsp_13_rotation_45.png) | [dsp_13_rotation_45_original_b14.png](Images/dsp_13_rotation_45_original_b14.png) | Le type Pivoter, l'axe et le champ angle sont petits par rapport au modèle ; le zoom conserve leur état exact. Agrandissement mesuré : ×1.79 à largeur égale. |
| [dsp_14_rotation_35.png](Images/dsp_14_rotation_35.png) | [dsp_14_rotation_35_original_b14.png](Images/dsp_14_rotation_35_original_b14.png) | Le second Transformer et sa valeur d'angle diffèrent du premier ; agrandir la même zone permet de contrôler le geste distinct. Agrandissement mesuré : ×1.79 à largeur égale. |
| [dsp_15_translation.png](Images/dsp_15_translation.png) | [dsp_15_translation_original_b14.png](Images/dsp_15_translation_original_b14.png) | L'expression et les trois champs sont sur un panneau très étroit ; détail horizontal du vrai paramétrage, sans reformuler la formule. Agrandissement mesuré : ×1.35 à largeur égale. |
| [dsp_16_booleen_empreinte.png](Images/dsp_16_booleen_empreinte.png) | [dsp_16_booleen_empreinte_original_b14.png](Images/dsp_16_booleen_empreinte_original_b14.png) | Agrandissement du panneau Soustraire, outils, cibles et décalage. La prévisualisation reste exacte dans la vue générale. Agrandissement mesuré : ×1.39 à largeur égale. |
| [dsp_18_apparence_socle.png](Images/dsp_18_apparence_socle.png) | [dsp_18_apparence_socle_original_b14.png](Images/dsp_18_apparence_socle_original_b14.png) | La palette de couleurs est très dense ; le détail montre les choix existants et le modèle dans le contexte, sans retoucher les teintes. Agrandissement mesuré : ×1.59 à largeur égale. |
