# Extension C1 : téléchargement fractionné par séance (31 décembre 2026)

Déclencheur : une séquence comporte plusieurs séances, des médias volumineux, des fichiers natifs ou un risque de quota. L'élève doit pouvoir préparer son cours suivant avec une connexion intermittente. Conserver l'option « séquence entière » ; ne jamais supprimer les copies, données élèves ou caches historiques à l'insu de l'utilisateur.

## Les quatre piliers et l'innovation
- Didactique : inventaire par séance, question et ressource réelle (y compris les fichiers à modifier, simulateurs, données, sous-titres).
- Pédagogie : proposer la séance suivante par son intitulé exact, prérequis matériels/logiciels, limites des sites externes, accès au point de question ; ne pas confondre consultation et manipulation.
- Fiabilité : le fichier n'est compté comme acquis que si taille et empreinte attendues correspondent après écriture/relecture. Toute erreur, quota, cache évincé, version différente ou inventaire indisponible est explicitée ; pas de coche verte trompeuse.
- Esthétique : bouton visible près des onglets, choix accessible au clavier, état textuel, contraste, cibles de 44 px, pas de défilement horizontal à 360 px.
- Innovation : réutiliser les ressources exactes déjà disponibles, afficher le poids maximal du lot et le poids ajouté réellement, télécharger un seul lot à la fois, conserver le téléchargement complet en option.

## Recette
1. Cartographier les panneaux, titres et ancres de chaque séance. Isoler ressources communes, ressources propres et dépendances transversales ; suivre les feuilles, scripts, SVG liés, iframes, manifestes, voix dynamiques et médias. Réserver dans le lot les vrais .pkt, .sb3, .py, .csv et autres fichiers nécessaires ; distinguer départ/correction. Un lien vers un service externe ou une autre séquence n'est pas une garantie hors réseau. Proposer le repli local ou signaler son absence.
2. Générer un manifeste versionné par page et séance, avec URL canonique locale, taille et empreinte du blob Git. Le manifeste ne doit pas s'auto-inclure dans ses propres empreintes. Vérifier la fermeture des dépendances sur les parcours obligatoires, en plus de la découverte statique.
3. Sauvegarder la page d'origine et le lot choisi, sans réécrire les réponses ni les films. Réutiliser les octets déjà exacts ; récupérer et vérifier les ressources manquantes/obsolètes. Les ressources d'autres séances ne doivent pas être chargées par la sauvegarde ciblée sauf nécessité commune démontrée.
4. Tenir deux états indépendants : séquence entière et séance. Après sélection, vérifier la présence et les empreintes des fichiers. Les états « non gardée », « en cours », « incomplète », « lot vérifié » ne signifient jamais « toutes les séances prêtes ». L'état complet ne devient pas vert si la sauvegarde finale de l'état échoue.
5. Le point d'accès hors ligne doit répertorier les séances tentées et proposer le lien à l'ancre ; signaler qu'une revérification est nécessaire. Le navigateur peut évincer le cache : ne pas se fier à une ancienne date. Le retour en ligne doit permettre la reprise, sans supprimer les fichiers déjà valides.
6. Tester sur profils isolés : quota atteint, ressource erronée (y compris HTTP 200 avec contenu différent), coupure pendant l'acquisition, reprise, éviction et conservation d'une autre séance. Vérifier que seules les ressources du lot sont récupérées ; refaire la lecture et les manipulations avec le réseau désactivé réellement dans le navigateur, puis la réouverture des téléchargements natifs dans le logiciel installé.
7. Si la vérification navigateur ne peut pas être exécutée, garder le statut ORANGE et annoncer précisément « inventaire et logique vérifiés, parcours navigateur hors réseau à confirmer ». Ne pas fusionner sous le prétexte d'une simulation réussie. Ne jamais couper la connexion personnelle de Pascal.

## Cas de référence rentrée 2027
Le téléchargement complet du lampadaire a rencontré « Quota exceeded. » dans Chrome cloud. La dixième passe cible cinq séquences et 19 séances, sans modifier les exercices et les médias. L'inventaire est comparé aux blobs de main et le worker est testé avec les octets réels en environnement simulé ; un pilote en véritable navigateur reste une porte distincte. Ne pas généraliser à toutes les séquences sans refaire la cartographie et cette recette. 
