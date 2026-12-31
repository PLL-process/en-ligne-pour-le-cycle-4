# Registre — Nouvelle fraîcheur 2027

**Ouverture : 31 décembre 2026. Statut : EN ATTENTE DE MAINTENANCE.**
Décision de Pascal : recenser les supports déjà traités et les supports jamais traités ; les deux feront partie du futur chantier. Ne commencer les nouvelles productions qu'après installation et qualification des mises à jour utiles du studio. Les mises à jour incompatibles, bloquées ou requérant un arbitrage sont identifiées explicitement, jamais considérées installées.

## Règles opérationnelles
1. Établir un inventaire exhaustif par thème, niveau, compétence, séquence, séance, ressource et type (image, BD, photo, animation, 3D, outil didactique, simulateur, vidéo). Repérer les doublons par chemin, SHA et références HTML ; conserver les historiques des lots, versions et PR.
2. Deux files : **déjà traité → réaudit avec le studio qualifié** (conserver si aucun gain démontré) ; **jamais traité → audit et priorité de refonte**. Statut inconnu → historique à vérifier, pas « jamais traité » par défaut. Les originaux et preuves restent intacts.
3. Priorité aux cinq séquences de rentrée, puis thème 1 Chine, thème 2 Martinique, thème 3 New York. Décliner les quatre piliers : didactique, pédagogie, rigueur/fiabilité, esthétique ; innovations uniquement utiles.
4. BD réaliste pour les situations narratives, décor documenté et éclairage physiquement cohérent ; photos authentiques pour l'observation ; schémas normalisés et outils interactifs pour comprendre et manipuler. Aucun faux screenshot, géographie inventée ou réponse dévoilée. LightCraft : contrôle étalonnage systématique, retouche seulement si bénéfice. Blender et outils récemment qualifiés selon le besoin, pas d'usage forcé.
5. Conserver les films/voix réservés, résultats, compétences, questions, barèmes, anciennes ressources et fonctionnalités ; respecter les clés de voûte, hors-ligne par séance et accessibilité ; ne pas modifier PRONOTE. Le chantier freins V4 demeure réservé à l'audit de Pascal.
6. Chaque lot comprend carnet avant/après, raisons, sources/licences, versions des outils, tests et traces de non-régression. **Lecture préalable et validation explicite de Pascal avant toute fusion**. Aucun support déclaré livré sans preuve.

## État initial (partiel, à compléter après maintenance)
| Identifiant | Séquence | Ressource | Historique | État 2027 | Priorité |
|---|---|---|---|---|---|
| F27-001 | T2 3e C4.1-C4.2 Énergie station | doc_materiaux_station_lecture.svg (act4) | Historique artistique à vérifier ; six cartes textuelles | Candidat : macros documentées/texture ou coupe fiable ; matières non identifiables par seule image | Haute |
| F27-002 | T2 5e C4.1-C4.8 Lampadaire | sonnette_du_portail.svg (act7) | Zoom B13, original schématique | Candidat : vue produit/coupe ; fonction pile/caméra/bouton/écran conservées ; réseau symbolique | Haute |
| F27-003 | T2 5e C4.7-C4.8 Réseau local | facteur_doublon_adresse.svg (exp-c4-facteur-solo) | Zoom B13, dessin élémentaire | Candidat : BD Martinique et mêmes numéros (10/20/30 et conflit 20/20) | Moyenne |
| F27-004 | T2 4e SOS serre et 3e mBot2 | visuels et captures actuels | Récentes améliorations, captures authentiques | Réaudit, pas de remplacement arbitraire | Selon gain |
| F27-005 | T2 5e Lampadaire | situation_lampadaire_sainte_luce_premium.png ; situation_carbet_ciel_nuit_bd.png ; bd_l21_courrier.jpg | Modernisés / validés précédemment | Réaudit seulement ; préserver sans gain démontré | Selon gain |
| F27-006 | Tous thèmes | Captures réelles, images servant de preuve, films/voix validés | Historique à réconcilier | Préserver les preuves, ne pas refaire les films réservés | Protection |

Ce registre initial n'est ni un bilan exhaustif des assets ni une affirmation de travaux réalisés. Les séquences d'origine sont intactes. L'inventaire doit s'étendre à tous les supports concernés, y compris ceux non encore recensés. Aucune production lancée avant fin de maintenance.

## Champs obligatoires du futur inventaire
ID stable ; thème/pays ; niveau/compétence ; séquence/séance/ancre ; chemin/source ; type ; SHA d'origine ; historique (PR, date, approbation) ; état précédent [jamais traité / déjà traité / indéterminé] ; audit 2027 ; décision [conserver / améliorer / créer / bloqué] ; priorité ; outils/versions ; avant/après ; tests ; droits ; validation Pascal ; publication/version ; statut hors ligne ; note de suivi.

## Candidats animations/outils après maintenance (audit lecture seule, aucun changement)

| ID | Niveau et séquence | Ancre | Constat et amélioration à évaluer |
|---|---|---|---|
| F27-007 | T2 3e énergie station | ep-station-nuit | Chaîne SVG horizontale difficile sur mobile. Vue en coupe des éléments (panneau, régulateur, batterie, carte/coffret) synchronisée au moteur existant secteur/jour/nuit, réserve explicite ; pas de câblage réel. |
| F27-008 | T3 3e mBot2 Python | essai-15cm | Robot schématique. Modèle documenté à deux ouvertures ultrason, roue animée, plan dessus et capteur, synchronisés avec d<15 (14 recule, 15/16 avance) ; préserver film et voix. |
| F27-009 | T2 5e lampadaire | lab-pir | Banc PIR distinct de Maya déjà validée : personnage réaliste, zone lisible et tests distance/obstacle/axe/lux ; seuil simplifié et variation infrarouge correctement expliqués. |
| F27-010 | T2 5e réseau salle techno | miniSimBloc | PRIORITÉ SCIENTIFIQUE : rendre visible la borne Wi-Fi intermédiaire (Ethernet → borne → ondes), éviter l'impression que le commutateur émet lui-même ; liaisons orthogonales et tests IP, fichiers .pkt préservés. |
| F27-011 | T2 4e SOS serre | e4_5 | Clinique réseau, plan macro PC→switch→capteur, distinguer la décision IP de l'hôte du rôle L2 du commutateur ; garder simulation/validation et vraies captures. |

Historique de chacun à réconcilier avant classification définitive : ne pas confondre un outil déjà présent ou un zoom antérieur avec une refonte artistique achevée. Les candidats sont des **propositions de travail**, non une approbation de publication.

## Cahier des besoins exprimés — consolidation du 31/12/2026

Les identifiants B27 sont stables et non des quotas de fabrication. Le chantier couvre toutes les images et animations des séquences, déjà traitées ou non, puis celles des séquences restantes. Les ressources déjà validées sont réauditées avec le nouveau studio et modernisées quand un gain est démontré ; les preuves authentiques, originaux, films et voix réservés restent protégés. Les preuves exactes des anciennes interventions (journaux, carnets et commits) seront rattachées à l'inventaire avant d'attribuer le statut final.

| ID | Besoin exprimé par Pascal | Acquis / garde-fou | Reste à traiter ou vérifier |
|---|---|---|---|
| B27-01 | Moderniser images et animations, puis celles des séquences restantes | Lots antérieurs, passées de rentrée validées ; originaux protégés | Inventaire par ressource et historique, jamais traités et déjà traités séparés ; priorisation par impact |
| B27-02 | BD réaliste moderne, expressive, proche des élèves et du thème | Pilotes et scènes validées : collégien, hall, préau, échecs, serre, kiosque, etc. | Personnages cohérents, expressions, anatomie mains/jambes, gestes, costumes, continuité ; nouvelles scènes seulement si besoin |
| B27-03 | Authentique décor géographique | T1 Chine, T2 Martinique, T3 New York / Brooklyn ; Shanghai à l’aube/nuit documenté | Contrôler chaque scène et ses sources/provenances ; ne pas inventer façade/relief. Photos publiques officielles ou géolocalisées licites, comparaison clairement distinguée |
| B27-04 | Lumière et couleur professionnelles | LightCraft et orchestration studio C1 disponibles, test sur mire | Étalonnage cohérent avec heure/météo, ombres physiques, lisibilité, contraste, rendu mobile ; pas de retouche des preuves techniques ; choix de rendu naturel |
| B27-05 | Qualité des dessins, filtres, brosses, matériaux et textures | Outils et extensions qualifiés sur exemples ; pas équivalent à une production complète validée | Recettes réelles de calques, pinceaux, textures PBR, anti-aliasing, composition, cadres, export ; comparer objectivement avant/après |
| B27-06 | Animation de niveau documentaire / bande dessinée animée | Sept méthodes studio, modèles existants, moteurs divers | Mouvement des pièces, changement de plan motivé, coupe/transparence, cadrage, zoom, continuité, vitesse adaptée, stabilité temporelle ; ne jamais sacrifier la science au spectacle |
| B27-07 | Freins patin, disque et tambour ultra premium | Prototype V4 séparé, audit utilisateur obligatoire | Roue en rotation puis décélération après contact, course morte, câble/pression, pistons, came, ressorts, ralentis et vues intérieures ; aucune publication avant audit propre à ce prototype |
| B27-08 | Interactions physiquement et scientifiquement fiables | Capteur Maya V3 validé, simulations existantes | Tests états initial/intermédiaires/final, cas limites, mesures, reset, pause ; effets liés à la vraie logique, jamais simulation décorative trompeuse |
| B27-09 | Dessins fonctionnels et algorigrammes lisibles | Clés/règles SI, divers correctifs déjà validés | Traits orthogonaux, losanges en questions, flèches lisibles, unités, étiquettes à bon endroit, pas de texte qui se touche ; tests visuels 360/1200 px, zoom |
| B27-10 | Ressource et véritable simulateur au même endroit que la question | Ajouts Scratch 3 et outils intégrés, méthode C1 | Audit systématique des questions qui impliquent manipulation, .sb3 exécutable et modifiable, séparation élève/corrigé ; Packet Tracer, Vittascience, logiciels réels liés au geste ; pas de faux simulateur |
| B27-11 | Téléchargement hors réseau exhaustif, par séance | V2 fractionnée testée pour cinq séquences/19 séances ; sept Packet Tracer récupérés | Généralisation à toutes les séquences ; inventaire transitif .pkt/.pka/.sb3/PDF/média/JS/CSS etc., test réel sans réseau, téléchargement et ouverture compatibles ; expliciter dépendances externes impossibles |
| B27-12 | Pédagogie et didactique, piliers de chaque passe | Différenciation, aides et activités interactives existantes | Objectif élève, prérequis, manipuler/prédire/observer/justifier, feedback formatif, indices progressifs, transfert, travail autonome, mémorisation espacée, synthèse fin de séance et vérification de compréhension |
| B27-13 | Fiabilité des questions et évaluations | Audit numérotation et multiples corrections | Numéros uniques et ordonnés, aucune question doublée, images liées, réponse et correction cohérentes, niveau et compétence exacts, accessibilité et test du barème ; préserver évaluations existantes et séparation corrigés |
| B27-14 | Innovations utiles, pas de surcharge | Nombreuses innovations intégrées par lots | Détecter un apprentissage réellement non couvert ; proposer nouveaux ateliers, vrais outils, modèles et simulations ; éviter la multiplication d'animations décoratives et le quota de remplissage |
| B27-15 | Vidéo scientifique au niveau documentaire, précision sans erreur majeure | Sept skills studio : showrunner, preuves, scénario, réalisation, postproduction, didactique cycle 4, audit indépendant | Appliquer aux nouvelles vidéos (bibliographie, droits, vérification des faits, lisibilité, prototype, sous-titres, version hors-ligne). Films/voix réservés et déjà choisis restent intacts ; pause d'une seconde pour nouvelles narrations si applicable |
| B27-16 | Qualité écran élève, TNI, smartphone et hors ligne | Des tests desktop et mobile ont déjà été réalisés selon les lots | Tests responsive, contraste, taille de police, navigation clavier, lecture à 720p au minimum, fluidité et taille adaptée à la connexion, vrai essai classe lorsque possible ; pas de prétention à un test matériel non réalisé |
| B27-17 | Studio local optimisé, suite équivalente Adobe, plugins et IA locale | Registre installations V2, manifeste, LightCraft/Blender/GIMP/Krita/ArtCraft et méthodes | Fin des mises à jour utiles compatibles, contrôle versions réelles, pilotes non forcés, choix d'outil par fonction, actifs sources éditables, transmission du référentiel sans secrets ni données élèves |
| B27-18 | Harmonisation Claude/Sentinelle/IA locale, clefs de voûte | Propositions, socle, journal et copies locales | Les trois agents travaillent avec mêmes règles, versions/empreintes et journal ; C2/C3 avant consolidation quand nécessaire ; pas de fausse activation ni d'exécution automatique non testée |
| B27-19 | Preuves avant/après, carnet et lecture préalable | Carnets des boucles antérieures | Pour chaque lot : lien original, rendu avant/après comparable, justification scientifique et pédagogique, tests, état de validation, historique ; lecture Pascal avant fusion même si beau rendu |
| B27-20 | Budget maîtrisé et continuité | Outils gratuits/local-first ; proposition Kling budget zéro | Ne pas dépenser de crédit payant sans autorisation ; utiliser outils réels à bon escient, solutions locales ou libres lorsqu'elles satisfont besoin ; vérifier licence et coût réel |

| B27-21 | Compatibilité des captures avec les logiciels réellement installés dans chaque collège | Versions du poste studio vérifiées séparément ; version des postes élèves à établir par preuve | Pour chaque séquence, recenser application/version/OS/menus représentés et vérifier les postes des deux collèges. Si différence utile, captures authentiques adaptées au poste élève, variante par établissement/version ou procédure commune ; ne jamais déduire une version collège de celle du PC studio. |

| B27-22 | Adobe prioritaire pour la fabrication et compléments utiles | Photoshop, Illustrator, Lightroom Classic et Acrobat DC recensés sur le poste studio ; clé C1 et quatre skills spécialisés proposés. | Qualifier les versions réellement installées, leurs licences et les plugins gratuits compatibles ; installer/tester les compléments utiles avant la production. Adobe exclusivement au studio prof/agents, aucun logiciel Adobe ni licence requis pour les élèves ; formats standards et hors ligne. Blender reste référence 3D, choix entre Adobe et ArtCraft selon résultat vérifié. |

### Ordre de reprise
P0 : fin de maintenance, inventaire et qualification des versions, établir bilan des exceptions sans contourner les blocages.
P1 : cinq séquences de rentrée (surtout problèmes scientifiques F27-010/011 et besoins image/animation recensés).
P2 : thème 1 Chine → thème 2 Martinique → thème 3 New York, lots de taille raisonnable avec nouveaux supports et réaudits coordonnés selon le gain réel. 
P3 : suivi transversal accessibilité, continuité hors-ligne, pédagogie, audit indépendant, transmissions et corrections. 
Toute demande antérieure d'un quota (10/20/30) demeure une méthode de lot, jamais obligation de remplir artificiellement : le niveau de qualité prévaut. Les autres travaux pédagogiques privés restent dans leur propre registre/journal, sans données personnelles sur le dépôt public.

### Conditions pour passer de « en attente » à « en production »
- Liste des mises à jour utiles réellement installées et tests réussis, avec exceptions justifiées (outils indisponibles, incompatibles ou risqués), pas d'installation simultanée.
- Cibles identifiées précisément pour l'ensemble des images et animations, références, historique et original préservé.
- Évaluation du besoin et de l'intérêt didactique avant toute refonte.
- Préparation de prototypes hors main ; publication seulement après lecture préalable et accord explicite de Pascal.


## Matrice de compatibilité des captures (B27-21)

Par séquence et étape : établissement ou poste type (élève/prof/TNI), date de l'observation, application, version réellement installée (preuve : À propos/inventaire autorisé, pas une simple version supposée), OS, version montrée par capture originale (ou indéterminée), geste/menus/boîte de dialogue, version actuelle du studio, écart fonctionnel/visuel, criticité pour l'élève, décision [conserver / annotation / nouvelle capture authentique / double variante / test classe / mise à jour par service informatique].

Contrôler en priorité les captures Scratch 3, Filius, Packet Tracer, Arduino IDE, GanttProject, mBlock, Vittascience, draw.io, Onshape/CAO, Calc/Impress et les autres logiciels mentionnés dans les séquences. Les captures de versions web doivent être datées, comparées au véritable service. Ne pas remplacer une capture de version collège valable par une plus récente du studio ; une capture n'est nécessaire que si étape/geste, menu, bouton, icône ou résultat conditionne l'autonomie de l'élève, ou si version de référence a réellement changé. Si les deux établissements diffèrent, distinguer les variantes ou indiquer un chemin commun éprouvé. Aucune mise à jour du parc collège sans mandat du service informatique ; aucune collecte de données élèves, de secrets ni scan du réseau. Les versions collège indéterminées restent explicitement à confirmer.

### Premier contrôle documentaire (31/12, 11 h 25 ; pas un inventaire du parc)

| Séquence de rentrée | Version identifiable dans la page consultée | Version réellement installée au collège | Décision provisoire |
|---|---|---|---|
| 5e C4.1-C4.8 Lampadaire intelligent | Packet Tracer 8.2 | Non vérifiée dans chacun des deux collèges | Comparer les gestes concernés après preuve poste école. |
| 5e C4.7-C4.8 Réseau local | Packet Tracer 8.2 / 8.2.0 | Non vérifiée | Priorité vérification menus/adressage. |
| 4e C4.7-C4.9 SOS serre | Packet Tracer 8.2 / 8.2.0 | Non vérifiée | Priorité vérification menus et objets/captures. |
| 3e C4.1-C4.2 Énergie station | Aucune version explicite identifiée dans le texte lu | Non vérifiée | Établir quelles captures d'outils sont nécessaires à la manipulation. |
| 3e C9.1 TP mBot2 Python | mBlock et Vittascience cités, aucune version chiffrée explicite | Non vérifiée | Vérifier client/installation réellement disponibles ; ressources web datées. |

Ces mentions de version textuelles ne prouvent ni version des captures individuelles ni logiciel installé au collège. Aucune capture n'a été remplacée. À compléter avec un inventaire autorisé, ou des captures « À propos » des postes de technologie, à la rentrée. Les versions studio Filius, Scratch, Arduino IDE, GanttProject et autres ne sont pas assimilées à celles des écoles.


**Complément de vérification 31/12, 11 h 34 :** le poste studio possède réellement Cisco Packet Tracer 8.2.0.0162 (version du binaire), donc la version de référence pour les trois séquences est disponible sans mise à niveau. Les installateurs Cisco signés 8.2.1 et 8.2.2 sont archivés sans installation. La liste TICE révisée au 21/09/2026 mentionne 8.1.1 et 8.2.0 comme installations manuelles, mais ne prouve pas l'état des postes élèves. Ne pas remplacer le 8.2.0 de référence par le dernier produit Cisco (9.2.0 proposé au Resource Hub le 31/12) avant vérification effective du parc et des exercices. Le besoin B27-21 comprend désormais le répertoire d'installateurs vérifiés pour reproduire les interfaces sur un poste de test autorisé.


**Clôture du point installateur 31/12, 11 h 45 :** installateur Windows 64 bits de Packet Tracer 8.2.0.0162 retrouvé et conservé dans la bibliothèque locale `F:\software\Packet Tracer`, 234 196 488 octets, SHA256 `968BDBFE007FCFBC669643510A45E133A19D92BF3A27D8E6267758A633C48885`, signature Authenticode Cisco valide, téléchargé d'une archive historique publique et non exécuté. Les 8.2.1/8.2.2 signés restent archives de compatibilité. 8.1.1 retiré du poste studio après sauvegarde intégrale ; 8.2.0 seul enregistré et binaire inchangé. Cela ne démontre pas la version dans les collèges : la matrice B27-21 doit toujours être complétée par leurs inventaires réels. Aucun changement de séquence ni installation en établissement.


**31/12, 11 h 59 :** Pascal valide le principe de priorité Adobe et demande le téléchargement/installation des compléments utiles avant d'attaquer les séances. Clé `priorite-adobe-cycle4` (proposition C1, relais `7e6a9ac6487744888df26647e93662d310fb0406`) et quatre skills spécialisés Photoshop, Illustrator, Lightroom, Acrobat. Les élèves ne seront pas amenés à utiliser Adobe : export des supports dans des formats standards, lisibles hors ligne. Ne pas confondre Adobe studio avec les logiciels réellement installés dans les collèges (B27-21). Qualifier chaque extension sur version locale, licence, provenance, SHA, fonctionnement réel et bénéfice ; B27-22 est une condition supplémentaire de la reprise 2027, sans achats ni contournement. Pas de nouveau rendu avant la fin de la maintenance et des tests utiles.
