# 1. Mouvements de caméra — 86 techniques (`camera-movement`)

Fiche d'origine : `https://melies.co/cinematic-techniques/camera-movement/<slug>`.
Format : **nom français** (*nom anglais*, `slug`) — ce que c'est. **Effet.** **Prompt** (anglais, pour un modèle vidéo).
🎓 = usage repéré pour un film de technologie. ⚠ = à éviter devant des élèves (nausée, flash, peur), sauf intention écrite.

**Règle maîtresse de la famille** : un **zoom** change la focale, l'espace reste plat ; un **travelling** déplace la
caméra, les plans glissent les uns sur les autres (parallaxe). En 2D (SVG, Remotion), un simple `scale` est un zoom ;
un travelling demande des calques qui bougent à des vitesses différentes.

## Zooms

- **Zoom avant lent** (*Slow Zoom In*, `slow-zoom-in`) — la focale resserre doucement, la caméra ne bouge pas. **Effet :** l'attention se concentre, la tension monte sans changer de lieu. **Prompt :** `slow optical zoom in on [subject], camera static, no parallax`. 🎓 Désigner la pièce qu'on va nommer.
- **Zoom arrière lent** (*Slow Zoom Out*, `slow-zoom-out`) — la focale s'ouvre et révèle le contexte. **Effet :** isolement, révélation de ce qui était hors champ. **Prompt :** `slow zoom out from [detail] revealing [context]`. 🎓 Du composant au système entier.
- **Zoom brutal avant** (*Crash Zoom In*, `crash-zoom-in`) — zoom très rapide sur un détail. **Effet :** choc, comique, alerte. **Prompt :** `sudden fast crash zoom in to [detail], slight motion blur`. ⚠ Une fois au plus.
- **Zoom brutal arrière** (*Crash Zoom Out*, `crash-zoom-out`) — décrochage rapide vers le plan large. **Effet :** chute, ridicule, échelle soudaine. **Prompt :** `fast crash zoom out from [subject] to wide`.
- **Zoom rapide avant** (*Rapid Zoom In*, `rapid-zoom-in`) — zoom vif mais contrôlé, plus doux que le crash. **Effet :** ponctuation énergique. **Prompt :** `quick snap zoom in on [subject], eases to a stop`.
- **Zoom rapide arrière** (*Rapid Zoom Out*, `rapid-zoom-out`) — recul vif de la focale. **Effet :** relance, changement d'échelle. **Prompt :** `quick snap zoom out to reveal [scene]`.
- **Zoom yo-yo** (*YoYo Zoom*, `yoyo-zoom`) — avant-arrière répété en rythme. **Effet :** effet clip, pulsation musicale. **Prompt :** `rhythmic zoom in and out on the beat`. ⚠ Fatigant ; hors sujet en classe.
- **Zoom** (*Zoom*, `zoom`) — tout changement de focale pendant le plan. **Effet :** recadrer sans déplacer le point de vue. **Prompt :** `zoom from wide to medium on [subject]`. 🎓 Le plus simple à animer en SVG (`scale`).
- **Zoom de la Terre** (*Earth Zoom*, `earth-zoom`) — de l'espace jusqu'à la rue, d'un seul tenant. **Effet :** situer un lieu dans le monde. **Prompt :** `continuous zoom from orbit view of Earth down to [street], seamless`. 🎓 Situer Fort-de-France, Chengdu, Hangzhou en ouverture de séquence.
- **Zoom bouchée** (*Eating Zoom*, `eating-zoom`) — zoom sec qui finit sur la nourriture qui arrive à la bouche, couvert au premier plan. **Effet :** publicité alimentaire, gourmandise. **Prompt :** `quick snap zoom ending on a forkful reaching the mouth`.

## Travellings (la caméra se déplace)

- **Travelling** (*Dolly*, `dolly`) — la caméra roule sur un rail ou un chariot. **Effet :** mouvement fluide, parallaxe réelle. **Prompt :** `smooth dolly move, camera on track`.
- **Travelling avant** (*Dolly In*, `dolly-in`) — la caméra avance vers le sujet. **Effet :** entrer dans une idée, un lieu, une menace ; l'espace change autour du sujet. **Prompt :** `slow dolly in toward [subject], background parallax`. 🎓 Approcher l'objet avant l'insert.
- **Travelling arrière** (*Dolly Out*, `dolly-out`) — la caméra recule. **Effet :** révéler, conclure, laisser le sujet seul. **Prompt :** `slow dolly out away from [subject] revealing [space]`. 🎓 Retour à l'image complète (n°176).
- **Travelling latéral gauche** (*Dolly Left*, `dolly-left`) — la caméra glisse vers la gauche. **Effet :** balayage, défilé, parallaxe. **Prompt :** `lateral dolly left along [subject]`.
- **Travelling latéral droit** (*Dolly Right*, `dolly-right`) — la caméra glisse vers la droite, sens de lecture. **Effet :** progression, avancée d'une histoire. **Prompt :** `lateral dolly right following [action]`. 🎓 Longer une chaîne d'énergie de gauche à droite (chaînes toujours horizontales).
- **Super travelling avant** (*Super Dolly In*, `super-dolly-in`) — avancée longue et rapide, de loin jusque très près. **Effet :** plongée spectaculaire. **Prompt :** `long fast dolly in from far wide to close-up, continuous`.
- **Super travelling arrière** (*Super Dolly Out*, `super-dolly-out`) — recul long et rapide. **Effet :** révélation d'échelle. **Prompt :** `long fast dolly out from close-up to vast wide`.
- **Poussée** (*Push In*, `push-in`) — avancée lente et motivée vers un visage ou un objet. **Effet :** gravité, prise de conscience. **Prompt :** `gentle push in on [subject] as [moment] happens`.
- **Retrait** (*Pull Out*, `pull-out`) — recul lent qui élargit. **Effet :** conclusion, solitude, contexte. **Prompt :** `gentle pull out from [subject] to wide`.
- **Travelling compensé** (*Dolly Zoom*, `dolly-zoom`) — la caméra avance pendant que la focale recule (ou l'inverse) : le sujet garde sa taille, le décor se déforme. **Effet :** vertige, révélation. **Prompt :** `dolly zoom on [subject]: camera dollies in while lens zooms out, subject size constant, background warps`. ⚠ Une fois, jamais pour une simple approche.
- **Travelling compensé avant** (*Dolly Zoom In*, `dolly-zoom-in`) — avancée + zoom arrière : le fond s'éloigne. **Effet :** malaise, espace qui s'ouvre. **Prompt :** `dolly in with counter zoom out, background stretches away`.
- **Travelling compensé arrière** (*Dolly Zoom Out*, `dolly-zoom-out`) — recul + zoom avant : le fond se rapproche et écrase. **Effet :** oppression. **Prompt :** `dolly out with counter zoom in, background compresses toward subject`.
- **Double travelling** (*Double Dolly*, `double-dolly`) — acteur et caméra sur la même plateforme : le sujet flotte dans le décor. **Effet :** rêve, déconnexion. **Prompt :** `subject and camera on the same moving platform, subject glides without walking`.
- **Travelling sur glissière** (*Slider Shot*, `slider`) — court déplacement sur une glissière de table. **Effet :** vie discrète sur un plan produit. **Prompt :** `short slider move across [object] on a table, subtle parallax`. 🎓 Plan « produit » d'un objet technique posé.
- **Travelling latéral (trucking)** (*Trucking*, `trucking`) — la caméra se translate parallèlement au sujet. **Effet :** accompagner un mouvement. **Prompt :** `trucking shot moving parallel to [subject]`.
- **Parallaxe** (*Parallax*, `parallax`) — plans proches et lointains glissent à des vitesses différentes. **Effet :** profondeur sur une image plate. **Prompt :** `layered parallax move, foreground faster than background`. 🎓 Donner du relief à un schéma en calques (2,5D).

## Panoramiques et bascules (la caméra pivote sur place)

- **Panoramique** (*Pan*, `pan`) — la caméra pivote horizontalement. **Effet :** balayer un lieu, relier deux éléments. **Prompt :** `smooth pan across [scene]`.
- **Panoramique gauche** (*Pan Left*, `pan-left`) — pivot vers la gauche. **Effet :** retour, découverte à contre-sens. **Prompt :** `slow pan left from [A] to [B]`.
- **Panoramique droit** (*Pan Right*, `pan-right`) — pivot vers la droite. **Effet :** découverte dans le sens de lecture. **Prompt :** `slow pan right revealing [B]`. 🎓 Passer de la source (alimentation) à l'action.
- **Panoramique filé** (*Whip Pan*, `whip-pan`) — pivot si rapide que l'image devient floue. **Effet :** transition énergique, simultanéité. **Prompt :** `fast whip pan with motion blur to [new subject]`. ⚠ Flou brusque : rare.
- **Bascule** (*Tilt*, `tilt`) — la caméra pivote verticalement. **Effet :** mesurer une hauteur, une échelle. **Prompt :** `tilt from [top] to [bottom]`.
- **Bascule vers le haut** (*Tilt Up*, `tilt-up`) — du bas vers le haut. **Effet :** grandeur, puissance. **Prompt :** `slow tilt up from base to top of [object]`. 🎓 Du pied au capteur d'un lampadaire, d'une éolienne.
- **Bascule vers le bas** (*Tilt Down*, `tilt-down`) — du haut vers le bas. **Effet :** retour au sol, découverte d'un détail. **Prompt :** `slow tilt down from [top] to [detail at ground]`.
- **Bascule filée** (*Whip Tilt*, `whip-tilt`) — bascule verticale très rapide et floue. **Effet :** transition verticale. **Prompt :** `fast whip tilt up with motion blur`. ⚠ Rare.

## Mouvements verticaux

- **Pied montant** (*Pedestal Up*, `pedestal-up`) — la caméra s'élève à la verticale sans pivoter. **Effet :** révéler par le dessus en gardant l'axe. **Prompt :** `camera rises vertically, pedestal up, no tilt`.
- **Pied descendant** (*Pedestal Down*, `pedestal-down`) — la caméra descend à la verticale. **Effet :** passer au niveau d'un objet bas. **Prompt :** `camera lowers vertically to [object] level, no tilt`. 🎓 Descendre au niveau de la sonde plantée dans le bac.
- **Grue montante** (*Crane Up*, `crane-up`) — la caméra s'élève sur un bras, souvent avec bascule. **Effet :** grandeur, fin, révélation d'échelle. **Prompt :** `crane up rising above [subject] to reveal [place]`. 🎓 Révéler un quartier, un réseau.
- **Grue descendante** (*Crane Down*, `crane-down`) — la caméra descend du ciel vers la scène. **Effet :** entrer dans le récit, atterrir sur un détail. **Prompt :** `crane down from high view to [subject]`.
- **Grue par-dessus** (*Crane Over*, `crane-over`) — passage au-dessus d'un obstacle (mur, toit). **Effet :** franchir, découvrir l'autre côté. **Prompt :** `crane over [wall] revealing what is behind`.
- **Grue par-dessus la tête** (*Crane Over The Head*, `crane-over-the-head`) — la caméra passe au-dessus du personnage et le reprend de l'autre côté. **Effet :** basculement de point de vue. **Prompt :** `camera cranes over the subject's head and descends on the other side`.
- **Bras de grue (jib)** (*Jib Shot*, `jib`) — petit bras qui monte, descend, balaie. **Effet :** souplesse, plan d'ensemble vivant. **Prompt :** `jib arm move sweeping over [scene]`.
- **Jib montant** (*Jib Up*, `jib-up`) — le bras s'élève. **Effet :** élévation douce. **Prompt :** `jib up over [subject]`.
- **Jib descendant** (*Jib Down*, `jib-down`) — le bras descend. **Effet :** arrivée sur la scène. **Prompt :** `jib down onto [subject]`.

## Arcs et rotations autour du sujet

- **Orbite à 360°** (*360-Degree Orbit*, `orbit-360`) — la caméra fait le tour complet du sujet. **Effet :** montrer un objet sous toutes ses faces, héroïser. **Prompt :** `smooth 360-degree orbit around [object], constant distance and height`. 🎓 Présenter un objet technique en entier (vue 3D commune, Blender).
- **Arc** (*Arc*, `arc`) — portion d'orbite autour du sujet. **Effet :** relief, implication. **Prompt :** `slow arc around [subject]`.
- **Arc gauche** (*Arc Left*, `arc-left`) — arc vers la gauche autour du sujet. **Effet :** dévoiler un profil. **Prompt :** `camera arcs left around [subject]`.
- **Arc droit** (*Arc Right*, `arc-right`) — arc vers la droite. **Effet :** dévoiler l'autre face. **Prompt :** `camera arcs right around [subject]`.
- **Plateau tournant** (*Lazy Susan*, `lazy-susan`) — l'objet tourne sur un plateau, caméra fixe (ou orbite au rayon constant). **Effet :** présentation produit. **Prompt :** `[object] rotating on a turntable, camera static, studio light`. 🎓 Le plus lisible pour un objet technique : l'élève garde un repère fixe.
- **Rotation 3D** (*3D Rotation*, `3d-rotation`) — l'objet ou la scène pivote dans l'espace comme un modèle 3D. **Effet :** examen technique. **Prompt :** `[object] rotates in 3D space on a neutral background`. 🎓 Vue éclatée qui tourne.
- **Rouleau caméra** (*Camera Roll*, `camera-roll`) — la caméra tourne autour de son axe optique. **Effet :** désorientation. **Prompt :** `camera rolls 90 degrees around the lens axis`. ⚠ Nausée.
- **Roulis hollandais** (*Dutch Roll*, `dutch-roll`) — l'horizon penche pendant le plan. **Effet :** déséquilibre qui s'installe. **Prompt :** `camera slowly rolls into a dutch tilt`. ⚠

## Suivre un sujet

- **Travelling d'accompagnement** (*Tracking Shot*, `tracking`) — la caméra suit le sujet en mouvement, à côté ou devant. **Effet :** immersion dans l'action. **Prompt :** `tracking shot alongside [subject] moving through [place]`. 🎓 Suivre le vélo-cargo, le colis du Book Train.
- **Plan de poursuite** (*Follow Shot*, `follow`) — la caméra suit derrière le sujet. **Effet :** découvrir avec lui. **Prompt :** `follow shot behind [subject] walking into [place]`.
- **Steadicam** (*Steadicam*, `steadicam`) — caméra stabilisée portée : fluide, flottante. **Effet :** présence douce. **Prompt :** `floating steadicam move following [subject]`.
- **Caméra à l'épaule** (*Handheld*, `handheld`) — caméra tenue à la main, légers tremblements. **Effet :** reportage, urgence, réel. **Prompt :** `handheld camera, subtle natural shake`. ⚠ À doser.
- **Stabilisateur (gimbal)** (*Gimbal Shot*, `gimbal`) — caméra stabilisée électroniquement, glisse au ras des choses. **Effet :** fluidité moderne. **Prompt :** `smooth gimbal move low over [surface]`.
- **Marche et parle** (*Walk and Talk*, `walk-and-talk`) — la caméra recule devant deux personnes qui marchent en parlant. **Effet :** dialogue dynamique. **Prompt :** `walk and talk, camera backing up in front of two people walking`. 🎓 Interview d'un usager (situation déclenchante).
- **Suivi de tête** (*Head Tracking*, `head-tracking`) — le cadre reste accroché à la tête qui bouge. **Effet :** suivre un regard, une attention. **Prompt :** `camera locked on the subject's head as they move`.
- **Caméra harnachée (SnorriCam)** (*SnorriCam*, `snorricam`) — caméra fixée au corps : le visage reste fixe, le monde bouge. **Effet :** vertige, ivresse, panique. **Prompt :** `body-mounted camera facing the subject, world sways behind`. ⚠
- **Verrouillé sur l'objet** (*Locked-On*, `locked-on`) — un objet reste collé au cadre pendant que le monde défile. **Effet :** l'objet devient le repère. **Prompt :** `camera locked on [object], the world streams past`. 🎓 Suivre une goutte d'eau dans la pompe, un paquet de données.
- **Caméra héros** (*Hero Cam*, `hero-cam`) — caméra basse et mobile qui magnifie le sujet en mouvement. **Effet :** iconiser. **Prompt :** `low hero camera move circling [subject], heroic framing`. 🎓 Accroche de situation déclenchante.

## Véhicules, drones, machines

- **Drone FPV** (*FPV Drone*, `fpv-drone`) — drone de course qui plonge, frôle, traverse. **Effet :** vitesse, virtuosité. **Prompt :** `FPV drone flight diving through [place], close passes`. ⚠ Nausée.
- **Recul aérien** (*Aerial Pullback*, `aerial-pullback`) — le drone recule et monte : le sujet rapetisse dans son paysage. **Effet :** échelle, fin. **Prompt :** `aerial pullback rising away from [subject] revealing landscape`. 🎓 Une station de mesure sur le littoral martiniquais.
- **Avancée aérienne** (*Aerial Push In*, `aerial-push`) — le drone avance et descend vers le sujet. **Effet :** ouverture, arrivée. **Prompt :** `aerial push in toward [site] descending`.
- **Plan aérien** (*Aerial*, `aerial`) — prise de vue en hauteur, drone ou hélicoptère. **Effet :** géographie, ampleur. **Prompt :** `aerial view over [landscape]`. 🎓 Plan d'établissement d'un lieu.
- **Hyperlapse** (*Hyperlapse*, `hyperlapse`) — time-lapse dont la caméra se déplace sur une longue distance. **Effet :** voyage accéléré. **Prompt :** `hyperlapse moving through [city], accelerated time`.
- **Poursuite de voiture** (*Car Chasing*, `car-chasing`) — caméra embarquée qui suit un véhicule. **Effet :** vitesse, poursuite. **Prompt :** `camera car chasing [vehicle] on a road`.
- **Caméra arrimée à la voiture** (*Car Grip*, `car-grip`) — caméra fixée sur la carrosserie. **Effet :** le véhicule fixe, la route défile. **Prompt :** `camera rigged on the car body, road streaming past`. 🎓 Montrer un capteur de recul du point de vue du véhicule.
- **Ras de la route** (*Road Rush*, `road-rush`) — caméra très basse qui file au ras du bitume. **Effet :** vitesse brute. **Prompt :** `low camera rushing just above the asphalt`.
- **Ceinture bouclée** (*Buckle Up*, `buckle-up`) — caméra fixée dans l'habitacle avec le passager : l'intérieur reste net, la route file aux vitres. **Effet :** être du voyage. **Prompt :** `camera mounted inside the car with the passenger, cabin sharp, road streaking past the windows`.
- **Caméra-éclair (bolt cam)** (*Bolt Cam*, `bolt-cam`) — caméra ultra-rapide lancée sur rail vers un impact, puis arrêt net. **Effet :** fracas haut de gamme. **Prompt :** `high-speed rail camera rushes toward impact, then freezes`.
- **Bras robot** (*Robo Arm*, `robo-arm`) — bras robotisé (motion control) aux trajectoires rapides et répétables. **Effet :** précision publicitaire. **Prompt :** `robotic arm camera move, fast precise sweep around [product]`. 🎓 Écho direct au thème robotique.
- **Tapis roulant** (*Conveyor*, `conveyor`) — translation latérale constante, le monde comme une chaîne de production. **Effet :** répétition, industrie. **Prompt :** `constant lateral travel past a production line`. 🎓 Une chaîne de fabrication, un tri.
- **Chute** (*Falling*, `falling`) — la caméra tombe avec poids et vent. **Effet :** perte de contrôle. **Prompt :** `camera in free fall through air`. ⚠

## Traversées et transitions en mouvement

- **Traversée** (*Pass Through*, `pass-through`) — la caméra passe à travers un mur, une vitre, un corps. **Effet :** la matière n'arrête plus le regard. **Prompt :** `camera passes through [wall] into [room]`. 🎓 Entrer dans un boîtier, une armoire réseau.
- **Entrée par l'objet** (*Through Object In*, `through-object-in`) — la caméra plonge dans un objet (serrure, écran, trou). **Effet :** passage vers un autre monde. **Prompt :** `camera flies into [object opening] to a new scene`. 🎓 Entrer dans l'écran puis dans la carte électronique.
- **Sortie par l'objet** (*Through Object Out*, `through-object-out`) — la caméra ressort d'un objet. **Effet :** retour, révélation du contenant. **Prompt :** `camera emerges out of [object] revealing [scene]`.
- **Transition caméra volante** (*Flying Cam Transition*, `flying-cam-transition`) — un vol continu relie deux lieux sans coupe. **Effet :** continuité spectaculaire. **Prompt :** `continuous flying camera transition from [place A] to [place B]`.
- **Dans les yeux** (*Eyes In*, `eyes-in`) — poussée jusque dans l'iris. **Effet :** entrer dans une pensée. **Prompt :** `push into the subject's eye until the iris fills frame`.
- **Dans la bouche** (*Mouth In*, `mouth-in`) — poussée vers la bouche qui parle ou mange. **Effet :** grotesque, appétit. **Prompt :** `push into the mouth as they speak`. ⚠ Hors sujet en classe.

## Points de vue fixes ou libres

- **Plan fixe verrouillé** (*Static Locked-Off*, `static`) — caméra sur pied, rien ne bouge. **Effet :** observation, durée, tableau. **Prompt :** `locked-off static camera, no movement`. 🎓 **Le défaut d'un film pédagogique** : l'élève lit l'image.
- **Caméra fixe** (*Fixed Cam*, `fixed-cam`) — position et axe bloqués : tout mouvement vient du monde. **Effet :** témoin neutre. **Prompt :** `fixed camera, all motion comes from the scene`. 🎓 Montrer un mécanisme qui fonctionne.
- **Errance** (*Wandering*, `wandering`) — la caméra dérive près du sujet sans but précis. **Effet :** curiosité, recherche. **Prompt :** `wandering camera drifting curiously around [subject]`.
- **Chorégraphie** (*Choreo*, `choreo`) — caméra et corps bougent sur le même temps, comme une danse. **Effet :** fluidité, virtuosité. **Prompt :** `choreographed camera moving in sync with the dancer`.
- **Omnidirectionnel (360)** (*Omnidirectional*, `omnidirectional`) — prise à 360° : le spectateur regarde où il veut. **Effet :** immersion. **Prompt :** `360-degree spherical capture of [place]`. 🎓 Visite d'un local technique (casque ou glisser).
- **Frétillement** (*Wiggle*, `wiggle`) — petites oscillations rapides du cadre. **Effet :** énergie, effet vidéo. **Prompt :** `subtle camera wiggle`. ⚠
