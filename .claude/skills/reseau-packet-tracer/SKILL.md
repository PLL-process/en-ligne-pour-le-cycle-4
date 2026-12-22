---
name: reseau-packet-tracer
description: Montrer un réseau dans une séance du dépôt en-ligne-pour-le-cycle-4 par une vraie capture de Cisco Packet Tracer (clé de voûte n°389, Pascal, 11/12/2026) — construire le réseau dans le logiciel sur le poste de Pascal, le rendre lisible au téléphone, le capturer par la fenêtre, recadrer, poser l'image, le crédit et le fichier .pkt dans la page, archiver le dessin remplacé. À utiliser pour tout schéma de réseau, tout écran de Packet Tracer montré à l'élève, à chaque audit d'une page réseau, et en écrivant une séquence neuve sur les réseaux.
---

# Un réseau se montre tel que Packet Tracer le dessine (n°389)

Né le 11/12/2026. Pascal, le 10/12, sur la séquence du lampadaire : les schémas de réseau « devraient être réalisés avec
Packet Tracer » ; le 11/12 : « fais la capture Packet Tracer ou autres toi-même sur mon PC. Tu peux prendre la main sur
l'écran », puis « Et partout ailleurs où on est dans le même cas. Faire skills et clefs de voûte pour imposer ce choix
pour les séances ». Pilote : `5e_C4.1`, activités 5 et 6 (PR de la clé de voûte). Le journal fait foi (n°10) ; ce skill
dit les gestes. Contrôle : `python3 _outils/controle_reseau_packet_tracer.py` ; suivi :
`docs/chantiers/AUDIT_RESEAUX_PACKET_TRACER.md`.

## La règle, en sept points

1. **Un réseau montré à l'élève est une capture réelle** du logiciel de la classe — Packet Tracer par défaut, Filius
   quand l'activité se fait dans Filius (logiciel libre) — jamais un dessin qui l'imite. Le réseau est construit dans le
   logiciel avec les noms, les appareils et les adresses de la séance.
2. **Un geste se montre dans le logiciel** : palette, câble, configuration IP, ping, mode Simulation. La capture du
   geste remplace l'écran reconstitué (`pt_*.svg`) ; le triptyque de la n°32 (où cliquer, quoi faire, ce que j'observe)
   se dit dans la page, à côté de l'image.
3. **Lisible au téléphone** : étiquettes agrandies, réseau ramassé (deux étiquettes par rangée au plus), adresse sous
   chaque appareil, recadrage serré ; « 🔍 Ouvrir le schéma en grand ».
4. **Le fichier suit l'image** : le `.pkt` de la capture est dans le dossier de la séquence, et la page de séquence le
   propose au téléchargement (version 🅰/🅱). Un QCM ou une synthèse n'a pas à le proposer.
5. **Ce qui reste un dessin** (écrit dans `GARDES` du contrôle, avec sa raison) : la conception de l'élève au cahier
   (n°22), un concept qui n'est pas un réseau à construire (maillage Zigbee, paiement NFC, découpage en paquets, carte
   du monde), une table (plan d'adressage, table de routage du jeu), un objet vu de près (prise RJ45).
6. **Le droit et le crédit** : l'interface et les icônes appartiennent à Cisco. La capture est reproduite telle quelle
   — recadrage et réduction seulement ; aucun numéro, trait ou flèche posé dessus : les légendes vont à côté, dans la
   page (le cadre jaune des méthodes de la n°394 est posé par la page, en CSS : le fichier reste intact) —, avec le crédit « Capture : Cisco Packet Tracer 8.2 · © Cisco Systems, Inc. » visible sur la page, et une
   ligne « **Capture d'écran réelle** … © Cisco Systems, Inc. » dans `SOURCES_MEDIAS.md`. La n°389 amende la règle n°1
   (« jamais de capture propriétaire ») pour les réseaux, comme la capture de Sécurité Windows l'a fait le 21/11/2026.

   **Guider le geste** (adresse, ping, ipconfig, Simulation) : une méthode illustrée, skill `correction-demontree` (n°394).

7. **La situation se voit** (Pascal, 11/12/2026, 10 h 15 : « Il est impératif pour des raisons cognitives et
   pédagogiques que dans ces captures d'écran avec Packet Tracer il y ait un arrière-plan ultra premium avec Canva ou
   mieux afin de matérialiser, représenter la situation ») : derrière le réseau, une illustration premium des lieux de la
   séance (salle de techno, CDI, local serveur, cour, jardin…), générée par Canva (ou mieux), **éclaircie** pour que
   noms et adresses restent lisibles, nommée zone par zone en français, et **posée dans Packet Tracer** (*Set Background
   Image*, bouton à image de l'espace logique, *Use Original Image*) : chaque appareil est glissé dans son lieu, et la
   capture reste une capture du logiciel. Le `.pkt` **embarque** l'image (il passe de 60 à 200-330 Ko) : l'élève qui
   l'ouvre retrouve le plan. L'image de fond se garde dans `_generation/reseau_packet_tracer/` de la séquence, avec sa
   ligne de `SOURCES_MEDIAS.md` (générée avec Canva, licence de contenu Canva) ; la ligne de chaque capture dit son
   « arrière-plan » (contrôle R4) et le crédit de la page ajoute « plan du collège : illustration générée avec Canva ».
   Une **fenêtre de réglage** (point 2 : menu de prises, SSID, IP Configuration, terminal du ping) ne montre pas le
   réseau : pas de plan derrière elle ; sa ligne de `SOURCES_MEDIAS.md` dit « sans arrière-plan : fenêtre de réglage
   du logiciel, pas le réseau dessiné » (décision du 11/12/2026, vague 5e_C4.7). Elle se recadre **serré** sur ce que
   l'élève lit (le texte du terminal, les champs remplis), pour rester lisible au téléphone, et les valeurs qu'elle
   porte se redisent à côté, en HTML (`.pt-reperes`).

## Fabriquer l'arrière-plan

1. **Générer** (Canva, `generate-image`) : une illustration isométrique en coupe, lumineuse, pastel, style vectoriel
   propre, **sans texte, sans personne, sans ordinateur ni appareil** (les icônes de Packet Tracer s'y posent), une zone
   par lieu de la séance, du vide dans chaque zone. Carré (1:1) : le réseau ramassé l'est presque.
2. **Récupérer en pleine définition** : l'aperçu rendu par Canva fait 200 px ; poser l'image seule dans une page carrée
   (`create-design` avec l'image en référence), puis `export-design` en PNG 2 048 px, téléchargé sur le poste de Pascal.
3. **Éclaircir et nommer** : `python3 _outils/reseau_packet_tracer/fond.py <image> <sortie> --largeur 720 --voile 0.4
   --taille 18 --zone "SALLE DE TECHNO@0.33,0.06" --zone "CDI@0.13,0.45" …` (voile blanc, noms des lieux en capitales
   sombres sur un cartouche clair, posés là où aucun appareil n'ira) — un fond qui crie fatigue la lecture.
4. **Poser** : Packet Tracer › *Set Background Image* (bouton à l'image, à droite de la barre de l'espace logique) ›
   *Browse* › *Use Original Image* › *Apply*. Le fond s'ancre en haut à gauche de l'espace. **Un cran de zoom arrière**
   (loupe « − ») : le fond de 720 px tient alors dans l'espace visible (≈ 410 × 410 px d'écran) et les étiquettes en
   17-18 pt gardent la bonne taille par rapport à lui. Glisser chaque appareil (lasso : l'icône, son nom, sa note) dans
   son lieu ; enregistrer ; capturer à ce zoom.
5. **Recadrer sur le fond** : `recadrer.py … --boite 8,459,1090,1536 --couleurs 256` (le fond occupe, sur une capture de
   3 864 × 2 100, x 0-1 094 et y 455-1 549 ; on rogne les bords de la fenêtre) : 1 082 × 1 077 px, 250 à 280 Ko.

## Sur le poste de Pascal (Packet Tracer ne tourne pas dans la session cloud)

Outils : pilotage de l'écran (`mcp__remote-devices__computer_*`, accès accordé à « Cisco Packet Tracer 8.2.0 ») et
Desktop Commander (`start_process` en PowerShell). Dossier de travail : `C:\Users\PhaseLockedLoop\blender-essais\packet-tracer\`
(on n'écrit nulle part ailleurs). Les `.pkt` du dépôt y arrivent par `device_commit_files` ; les captures en reviennent
par `device_stage_files`. Jamais de mot de passe tapé : si Packet Tracer demande la connexion Cisco, c'est à Pascal.

1. **Préférences, avant** (Options › Preferences) : onglet *Interface*, cocher *Show Device Name Labels* ; onglet *Font*,
   *Application* à **17 pt**, *Apply*. On note l'état d'avant pour le remettre (le 11/12 : étiquettes décochées, 8 pt).
2. **Construire ou ouvrir** : appareils de la séance, renommés (onglet *Config* : *Display Name* et *Hostname*) ; câbles
   automatiques ; adresses fixes (*Desktop › IP Configuration*, ou *Config › FastEthernet0 / Wireless0*) ; une **note**
   par appareil sous son nom, avec son adresse (outil *Place Note*).
3. **Ramasser** : sélection au lasso (un glisser dans le vide) puis glisser l'icône, pour emmener l'appareil, son nom et
   sa note ensemble. Deux étiquettes par rangée au plus ; le commutateur au centre ; viser un réseau d'environ
   1 100 × 900 px sur la capture plein écran (3 864 px de large).
4. **Enregistrer** (Ctrl+S) avant toute capture et avant le mode Simulation.
5. **Capturer la fenêtre** : `powershell -ExecutionPolicy Bypass -File capture_fenetre.ps1 -Sortie <png>` (copie de
   `_outils/reseau_packet_tracer/capture_fenetre.ps1`). PrintWindow dessine la fenêtre seule : les fenêtres masquées par
   le pilotage (rectangles noirs sur les captures d'écran) n'y sont pas.
6. **Mode Simulation** (un message qui circule) : *Event List Filters › Show All/None* puis *Edit Filters › ICMP* seul ;
   *Add Simple PDU* (l'enveloppe fermée), clic sur l'émetteur puis le destinataire ; avancer d'un pas avec le bouton
   *Capture/Forward* de la **barre du bas** (« PLAY CONTROLS ») — celui du panneau de droite n'a pas répondu le 11/12 ;
   une capture par pas utile. Puis *Reset Simulation*, retour en *Realtime*, suppression du PDU, **sans réenregistrer**.
7. **Préférences, après** : remettre la police et les étiquettes comme Pascal les avait.

Pièges vécus le 11/12/2026 :
- le cadre des coordonnées de l'écran principal est 1 456 × 819 (capture réduite) : multiplier ce qu'on lit sur une
  capture à l'échelle 0,6 par 1/0,6 avant de cliquer ;
- un widget toujours au premier plan (Reverso) peut prendre les clics : `open_application` sur Packet Tracer d'abord ;
- Packet Tracer déplacé vers un écran secondaire disparaît des captures : le garder maximisé sur l'écran principal ;
- `Get-Process … .MainWindowHandle` peut rendre un tableau : filtrer `Where-Object { $_.MainWindowHandle -ne 0 }` ;
- un clic sur le titre de la fenêtre redonne la main après une commande PowerShell ;
- si le pont dit « device not connected », le PC dort : demander à Pascal de le réveiller, et continuer ce qui se fait
  dans la session.

## Dans la session : recadrer, poser, déclarer

```bash
python3 _outils/reseau_packet_tracer/recadrer.py capture.png Images/<nom>.png --zone 20,460,2700,1560 --marge 55
# même cadre pour les pas d'une simulation : --boite x0,y0,x1,y1 (celle qu'a imprimée la première)
```

Nommer `Images/<réseau>_packet_tracer.png` (la vue logique) et `Images/<réseau>_simulation_<n>_<où>.png` (les pas).
Dans la page :

```html
<figure class="schema-sous-les-yeux" data-regle="schema-sous-les-yeux">
  <img class="figure capture-pt" src="Images/<réseau>_packet_tracer.png" width="1100" height="922"
       alt="Le réseau … dans Packet Tracer : <appareils>, <liaisons : câble = trait plein, Wi-Fi = zigzag>, <noms et adresses>.">
  <figcaption>Le réseau …, construit dans Packet Tracer : lis-le pour répondre.</figcaption>
  <p class="agrandir"><a href="Images/<réseau>_packet_tracer.png" target="_blank" rel="noopener">🔍 Ouvrir le schéma en grand</a>
     · <a href="<fichier>.pkt" download>📦 Le fichier Packet Tracer</a></p>
  <p class="capture-pt-credit">Capture : Cisco Packet Tracer 8.2 · © Cisco Systems, Inc.</p>
</figure>
```

Le style (`img.figure` dans `.schema-sous-les-yeux` : `width:auto;height:auto`, `max-height` 30 vh / 26 vh au
téléphone ; `.capture-pt-credit` ; `.captures-pt-duo` pour deux pas côte à côte) est celui de `5e_C4.1` : le recopier.
Un QCM au gabarit maison accepte `img:{src, alt, credit}` : le crédit s'ajoute à la légende « 📷 Document à lire ».

Puis, dans le même commit :
- `SOURCES_MEDIAS.md` : une ligne « **Capture d'écran réelle**, Cisco Packet Tracer 8.2, … » par image (date, poste,
  ce qui a été construit, recadrage), licence « interface © Cisco Systems, Inc., reproduite telle quelle à des fins
  d'illustration pédagogique » ; une ligne pour le `.pkt` (CC0, le logiciel reste à Cisco) ;
- le SVG remplacé part dans `_archive-anciennes-versions/<C…>/<code>/Images/`, avec un `README.md` (repris, neuf,
  perdu — n°12, n°66) ; le manifeste du lot nomme les nouvelles images ;
- `EN_ATTENTE` du contrôle : la ligne de la page baisse de ce qui a été remplacé (retirée à 0) ;
- `python3 _outils/hors_ligne/poser.py --tout` (la liste `fichiers.json` des fichiers à garder hors ligne, n°384) — elle
  est hors du périmètre d'un thème : le lot passe par une branche transversale `fable/<slug>` ;
- journal : ce qui a été construit, capturé, remplacé ; les préférences remises.

## Vérifier

```bash
python3 _outils/controle_reseau_packet_tracer.py        # R1 dessins hors registre, R2 capture mal déclarée, R3 .pkt
python3 _outils/tests_controle_reseau_packet_tracer.py  # le banc du contrôle
python3 _outils/controle_medias.py && python3 _outils/hors_ligne/poser.py --verifier --tout
```

Puis les bancs de la séquence, `controle_squelette.mjs`, `controle_page_ouverte.mjs`, et la revue d'écran à 390 et
1 280 px (la capture épinglée au-dessus des questions au téléphone, à gauche des questions sur grand écran).
