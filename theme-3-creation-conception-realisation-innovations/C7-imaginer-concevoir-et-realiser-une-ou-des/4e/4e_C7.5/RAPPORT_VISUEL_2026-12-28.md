# 4e C7.5 — Les trois kits du jardin : modernisation visuelle

28 décembre 2026 · Situation déclenchante uniquement · Sentinelle du Continuum

## Avant / après / pourquoi

- Avant : trois cartons, cartes génériques ne correspondant pas à l'Arduino UNO + Base Shield V2 de la fiche pédagogique ; verres d'eau ouverts près des composants ; absence d'ambiance du projet Brooklyn. L'original `Images/situation_trois_kits.png` est conservé sans modification.
- Après : trois kits à examiner au sec, trois cartes de type UNO avec shields Grove, trois écrans éteints, trois petites pompes semblables, trois tuyaux et trois pochettes opaques. Aucun câblage électrique n'est montré comme valide et aucune réponse n'est déduite des seules pièces visibles. L'enseignant et les élèves observent les kits dans un atelier fictif avec un jardin de Brooklyn en arrière-plan.
- Pourquoi : continuité avec la fiche pédagogique et l'établi de cette séquence (UNO, Base Shield V2, Grove, pompe 5 V et LCD) ; distinguer la livraison avant essais des résultats distincts des trois cas. Les pochettes masquent nécessairement des constituants afin de ne pas révéler le relais, l'alimentation ou le capteur manquant. L'image n'est ni inventaire exhaustif, ni photo du montage réel, ni plan de câblage ni preuve de dysfonctionnement.
- Retouche avant validation : modèle de pompe noire du carton central remplacé par le même modèle blanc que ses voisins et pochettes ajoutées. Relecture à la résolution de 1536 × 1024 et à 640 pixels de large. Il ne faut pas utiliser la position des connecteurs de l'illustration comme référence de brochage : utiliser l'établi et la documentation.

## Références réellement consultées

- [Seeed Studio, Base Shield V2](https://wiki.seeedstudio.com/Base_Shield_V2/) : documentation et visuel du fabricant, 16 connecteurs Grove. Utilisé comme référence d'apparence, non republié.
- [Seeed Studio, Grove Moisture Sensor](https://wiki.seeedstudio.com/Grove-Moisture_Sensor/) : la sonde doit être identifiée pendant l'exercice et non révélée ici.
- [CastIronSeasoner, Sunshine Community Garden, Bushwick, Brooklyn](https://commons.wikimedia.org/wiki/File:Sunshine_Community_Garden,_Bushwick,_Brooklyn,_June_2026.jpg), 28 juin 2026, CC BY 4.0, référence visuelle de jardin urbain consultée, non republiée. L'atelier et l'école sont fictifs, aucune façade réelle de collège n'est revendiquée.
- La fiche, la situation et les données `CONST`, `CAS`, `BUDGET` de la page ont été comparées ; elles restent inchangées.

## Contrôles effectués avant PR

- PNG généré original 1536 × 1024, décodé intégralement ; contrôle visuel des deux versions et taille 640.
- Substitution unique de la figure, inverse exacte au HTML initial ; les 27 blocs script sont identiques, aucun exercice/film/voix/capture/synthèse/ressource commune modifié.
- PNG initial SHA256 `25dac250e2333e509f7d97ff9674807a3c797e1402029b098d34e21637d4fd74`.
- Image finale SHA256 `60b131b15aea4d9188073a17c23fb6eafc3387c47a7f97fbcaecd4a79e993710`.
- HTML candidat SHA256 `48fe14653b7f6e872c7961b9bd35fda510ec77f3631952854287047a2ba16358`.
- Les tests matériels et le comportement des pompes physiques ne sont pas validés par cette image. La vérification du déploiement est distincte.

