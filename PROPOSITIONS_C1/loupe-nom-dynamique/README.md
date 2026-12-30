# Proposition non active — nom accessible de la loupe dynamique

Base : main 0277d68dc66f3738d1212adcf096b70aceb36471. Constat Chrome : QCM Tsinghua 3e C1.1 Q6, alt du réseau correct mais aria-label encore celui de Q1. 78 HTML QCM recensés et vérifiés à leur SHA ; 74 associent l'initialisation figée de la loupe à une réaffectation dynamique de qImg.alt (22 T1, 21 T2, 31 T3), 64 ont au moins deux descriptions littérales distinctes. Les autres 10 cas nécessitent un contrôle navigateur individuel (possible alt initial vide). L'inventaire n'affirme pas que 74 bugs ont tous été reproduits dans Chrome.

La variante loupe.py n'est pas le fichier actif. Elle conserve le comportement de la loupe, met à jour le nom accessible avec l'alt actuel, ne surveille que l'attribut alt des images armées et exclut le dialogue, l'opt-out et les images non armées. Pas de nouvelle bibliothèque ou requête.

Test Node `node test_loupe.js` : 9 contrôles sur DOM simulé, y compris Q1 → Q6 → alt vide → retour Q1, plusieurs images, opt-out, dialogue, filtre de mutation. Avant correction, l'attribut initial restait celui de Q1. Aucune prétention de test lecteur d'écran/Chrome du candidat.

Étapes avant activation : relecture C2 Claude, vérifier les scripts de génération et les variantes v2, tester --rafraichir sur copie complète avec sources et repères exacts ; aucune réécriture indiscriminée. Tester Chrome (Q1→Q6→retour, clavier, focus, ouverture et fermeture, alt vide, page sans image, changements par B12). Confirmer la compatibilité avec lecteur d'écran et actualiser les tests de prévention ; fusion selon garde transversale et accord du circuit de coordination. AERO doit recevoir la version convenue, pas cette proposition installée.
