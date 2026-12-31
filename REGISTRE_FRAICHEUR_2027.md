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
