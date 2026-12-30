# -*- coding: utf-8 -*-
"""Les 30 questions du QCM 5e_C1.1 à C1.6 — Chengdu, le collège qui mesure son air.

Écrites à la main. Toutes les bonnes réponses sont en position 0 ici : la
répartition sur A/B/C/D est faite ensuite par `_outils/fix_r.js`, de façon
déterministe, à partir d'une graine.

Six codes, six blocs — C1.1 (6) · C1.2 (5) · C1.3 (5) · C1.4 (5) · C1.5 (5) ·
C1.6 (4). C'est cette répartition que le filtre par compétence du gabarit rend
utilisable, et c'est elle que la séquence appelle par `#codes=` (règle n°45).

Règle tenue pour chaque distracteur : la réfutation EXPLIQUE pourquoi la
réponse est fausse — elle ne se contente pas de dire qu'elle l'est.
Règle n°144 (la bonne réponse ne se devine pas à sa longueur) : les propositions
avaient été rééquilibrées dans la page publiée, pas ici. Reportées ici le
28/10/2026 (28 questions, 73 propositions, et une réfutation nuancée) : régénéré depuis ce fichier, le
QCM redonne la banque de questions publiée à l'identique. On corrige ICI, puis on
régénère.
"""

IMG_PRINCIPES = {
    "src": "Images/doc_trois_appareils.svg",
    "alt": "Document : Trois fiches, données simulées. Diffusion optique : une lampe éclaire l'air, un capteur compte les éclats de lumière ; résultat en 5 s, précision ± 10 %, prix 25 € ; à prévoir, un contrôle régulier. Gravimétrie : l'air traverse un filtre, on le pèse avant puis après ; résultat en 24 h, précision ± 2 %, prix 900 € ; à prévoir, changer le filtre. Atténuation bêta : un rayonnement traverse la poussière déposée sur une bande ; résultat en 1 h, précision ± 5 %, prix 6 500 € ; à prévoir, une source radioactive scellée, contrôlée par la loi.",
}
IMG_ARBO = {
    "src": "Images/doc_dossier_du_professeur.svg",
    "alt": "Document : Le dossier Documents contient truc.csv, truc2.csv, graphique.png, graphique(1).png, IMG_4471.jpg, sans titre.odt et capteur mardi PIC ATTENTION.csv. Son sous-dossier Nouveau dossier contient final.csv, finalV2.csv et finalV2 (copie).csv. Son sous-dossier à ranger contient notice.pdf et rapport.odt.",
}
IMG_SI = {
    "src": "Images/doc_chaine_du_capteur.svg",
    "alt": "Document : Quatre étages. La source : le capteur enregistre une valeur par heure ; personne n'y écrit. Le stockage : un fichier est déposé chaque soir sur le serveur ; le professeur et l'administrateur y écrivent, la classe lit. Le traitement : la classe trie, écarte des valeurs et calcule une moyenne, dans une copie. La diffusion : le graphique est publié sur l'ENT ; seul le professeur publie.",
}
IMG_DESIGNE = {
    "src": "Images/doc_trois_publications.svg",
    "alt": "Document : La mesure : à 7 h, environ 68 µg/m³ en moyenne mardi et jeudi, 28 les autres jours. La balayeuse passe à cette heure-là ; ce lien reste une hypothèse à tester. Une seule personne la conduit. Publication A : M. ___, agent d'entretien, conduit la balayeuse à l'heure du pic, avec sa photo. Publication B : La concentration monte les mardis et jeudis à 7 h. Publication C : Le pic coïncide avec le nettoyage mécanique de la cour ; peut-on tester un autre horaire ?",
}

Q = []


def q(c, n, question, options, expl, ex, err, refs, ret, img=None):
    assert len(options) == 4 and len(refs) == 4, n
    assert refs[0] == "", n
    for r in refs[1:]:
        assert len(r) > 20, (n, r)
    o = {"c": c, "n": n, "q": question, "o": options, "r": 0,
         "expl": expl, "ex": ex, "err": err, "d": refs, "ret": ret}
    if img:
        o["img"] = img
    Q.append(o)


# ═══════════ C1.1 — Collecter, trier et analyser des données (6) ═══════════

q("C1.1", "Une donnée n'est pas une information",
  "Le capteur écrit « 26,4 » dans le fichier. Ce nombre est…",
  ["une donnée brute : elle ne dit rien toute seule",
   "une information : elle renseigne sur la qualité de l'air",
   "une connaissance : elle s'ajoute à ce que la classe sait",
   "une mesure fausse tant qu'on ne l'a pas vérifiée"],
  "Une donnée est un fait brut enregistré. Elle devient une information quand on la "
  "compare, qu'on la situe, qu'on la relie : « 26,4 aujourd'hui, contre 66,8 le mardi » "
  "informe ; « 26,4 » tout seul n'informe personne.",
  "Le même nombre, 26,4, ne dit rien d'utile s'il s'agit d'une température en degrés, "
  "d'un prix en euros ou d'une concentration de poussières.",
  "L'erreur classique est de croire qu'une donnée « parle d'elle-même ». Elle ne parle "
  "que quand quelqu'un la met en rapport avec une autre.",
  ["",
   "Le nombre ne renseigne sur rien tant qu'on ne sait ni son unité, ni à quoi le comparer : "
   "c'est précisément ce travail de mise en rapport qui manque encore.",
   "Une connaissance est ce qui reste quand on a compris ; ici, personne n'a encore rien "
   "compris — on n'a qu'un nombre écrit dans un fichier.",
   "Rien ne permet de la dire fausse : le doute sur une valeur est une question différente "
   "de celle de savoir si un nombre brut est déjà une information."],
  "Donnée brute → information (mise en rapport) → connaissance (ce qui reste)."),

q("C1.1", "La valeur impossible",
  "Dans les relevés, mercredi 11 h porte la valeur −4,2 µg/m³ (microgrammes par mètre cube). Que faut-il en conclure ?",
  ["c'est une valeur impossible : défaut de mesure",
   "l'air était exceptionnellement pur ce jour-là",
   "il faut la remplacer par 0, la valeur la plus proche",
   "il faut la garder : on ne modifie jamais une mesure"],
  "Une masse de poussières par mètre cube est une quantité de matière : elle vaut zéro "
  "au minimum. Une valeur négative ne décrit aucun état du monde — elle décrit une panne, "
  "une dérive de l'électronique ou une erreur d'enregistrement.",
  "Un pèse-personne qui afficherait −3 kg ne dirait pas que vous êtes très léger : il "
  "dirait qu'il est déréglé.",
  "L'erreur classique est de discuter la valeur (« est-elle plausible ? ») au lieu de "
  "reconnaître qu'elle est hors du domaine possible de la grandeur mesurée.",
  ["",
   "Un air très pur donnerait une valeur faible mais positive, proche de zéro : la pureté "
   "n'a pas de sens en dessous de zéro, puisqu'il n'y a pas moins que pas de poussière.",
   "Remplacer par 0 revient à inventer une mesure : on écrirait dans le fichier un chiffre "
   "que le capteur n'a jamais produit, et plus rien ne signalerait le défaut.",
   "Ne rien toucher est juste pour le fichier d'origine, mais la valeur doit être écartée "
   "du CALCUL et signalée : garder n'est pas la même chose que compter."],
  "Une valeur hors du domaine physique possible n'est pas une mesure : c'est le signal d'un défaut — appareil, électronique ou enregistrement — à écarter du calcul et à signaler."),

q("C1.1", "Le capteur bloqué",
  "Vendredi, de 9 h à 14 h, le fichier porte six fois exactement 23,7. C'est le signe…",
  ["très probablement d'un capteur figé : une vraie mesure varie",
   "d'un air parfaitement stable, sans un souffle, pendant cinq heures",
   "d'une erreur de recopie faite par un élève",
   "de rien du tout : une valeur peut se répéter"],
  "Une grandeur physique mesurée fluctue toujours, ne serait-ce que du bruit de mesure. "
  "Une suite de valeurs rigoureusement identiques, à la décimale près, est presque "
  "toujours le signe que l'appareil a cessé d'échantillonner et répète sa dernière valeur.",
  "Une montre qui affiche 14 h 03 pendant une heure n'indique pas que le temps s'est "
  "arrêté : elle indique qu'elle est arrêtée.",
  "L'erreur classique est de chercher l'anomalie dans les valeurs extrêmes seulement. "
  "Ici, la valeur est parfaitement plausible : c'est sa RÉPÉTITION qui est très improbable — un soupçon fort, "
  "à vérifier sur l'appareil.",
  ["",
   "Un air stable donnerait des valeurs proches, 23,5 puis 23,9 puis 24,1 — jamais six "
   "fois la même décimale : c'est cette identité parfaite qui est invraisemblable.",
   "Les valeurs sont écrites automatiquement par le capteur, sans intervention humaine : "
   "il n'y a pas eu de recopie à laquelle attribuer l'erreur.",
   "Une valeur peut en effet se répéter deux fois par hasard ; six fois de suite à la "
   "décimale près, la probabilité devient si faible qu'on cherche une cause matérielle."],
  "Six fois la même valeur à la décimale : très probablement un capteur figé — un soupçon fort, à vérifier sur l'appareil."),

q("C1.1", "La donnée manquante",
  "Lundi 14 h, aucune ligne n'a été enregistrée. La bonne conduite est…",
  ["de le signaler et de calculer sans elle",
   "de recopier la valeur de 13 h, la plus proche",
   "d'écrire 0 pour que la colonne soit complète",
   "d'écarter toute la journée du lundi"],
  "Une donnée manquante est une information en soi : elle dit que quelque chose s'est "
  "passé. On la signale, on calcule sur les valeurs réellement obtenues, et on indique "
  "combien il en manquait. Le tableur sait faire : MOYENNE ignore les cellules vides.",
  "Dans un relevé de notes, un élève absent n'a pas 0 : il n'a pas de note. Les deux ne "
  "produisent pas la même moyenne, et ne disent pas la même chose.",
  "L'erreur classique est de vouloir « boucher le trou » pour faire propre. Une case "
  "remplie par une valeur inventée est pire qu'une case vide : elle ne se voit plus.",
  ["",
   "Recopier 13 h revient à affirmer que rien n'a changé en une heure — c'est une "
   "invention, et elle sera comptée comme une vraie mesure dans la moyenne.",
   "Écrire 0 fait entrer dans le calcul une valeur très basse qui n'a jamais été mesurée : "
   "la moyenne s'en trouve tirée vers le bas, faussement.",
   "Écarter les douze autres heures du lundi, toutes valides, ferait perdre bien plus "
   "d'information que le trou lui-même : on jette du vrai pour un manque."],
  "Une case vide se signale et se compte comme manquante. Elle ne se remplit pas."),

q("C1.1", "Ce que coûte une donnée sale",
  "Moyenne calculée sur les 90 relevés : 27,4 µg/m³ (microgrammes par mètre cube). Moyenne après écart des deux "
  "valeurs fausses (−4,2 et 251) : 25,2. Que montre cet écart de 2,2 ?",
  ["que quelques valeurs fausses déplacent un résultat",
   "que la différence est faible, donc le nettoyage inutile",
   "que la moyenne est un mauvais indicateur",
   "que le capteur doit être remplacé sans tarder"],
  "Deux valeurs sur quatre-vingt-dix — à peine 2 % des lignes — déplacent la moyenne "
  "de près de 9 %. C'est l'effet d'une valeur aberrante : 251 au lieu de 25,1 pèse à elle "
  "seule autant que dix relevés normaux.",
  "Une seule note de 200 sur 20 saisie par erreur suffit à faire croire qu'une classe "
  "entière a réussi.",
  "L'erreur classique est de juger l'écart « petit » en valeur absolue. C'est sa cause "
  "qui compte : il ne vient pas des mesures, il vient des erreurs.",
  ["",
   "2,2 µg/m³ sur 25 représente près de 9 % : c'est loin d'être négligeable, et surtout "
   "cet écart n'est dû à aucun phénomène réel, seulement à des défauts.",
   "La moyenne n'est pas en cause : elle a fait exactement ce qu'on lui demandait, sur "
   "des données qu'on ne lui avait pas nettoyées.",
   "Un capteur qui a produit des mesures correctes presque partout fonctionne ; ce sont "
   "les valeurs fausses qu'il faut traiter, pas l'appareil qu'il faut jeter."],
  "On nettoie AVANT de calculer. Sinon on calcule juste sur des données fausses."),

q("C1.1", "Écarter n'est pas effacer",
  "Le fichier porte deux valeurs fausses : −4,2 et 251 µg/m³ (microgrammes par mètre cube). Qu'en fait-on ?",
  ["on les écarte du calcul, en gardant une note",
   "on les efface définitivement pour ne plus les voir",
   "on les corrige en devinant la valeur attendue",
   "on garde le fichier tel quel et on ne calcule rien"],
  "Le fichier d'origine est une trace : il dit ce que le capteur a réellement produit. On travaille sur une copie, on y écarte les valeurs défectueuses, et on note l'écart et sa raison. N'importe qui peut alors refaire le chemin et vérifier. Pour contrôler ton nettoyage, note le nombre de valeurs d’origine et de valeurs conservées, ainsi que le motif de chaque écart. Cela permet à un autre groupe de refaire le calcul.",
  "Un relevé de notes raturé sans explication devient invérifiable ; annoté « copie non "
  "rendue, absence justifiée », il reste vérifiable des années après.",
  "L'erreur classique est de confondre « données propres » et « données jolies ». Des "
  "données propres sont des données dont on peut expliquer chaque écart.",
  ["",
   "Effacer supprime la preuve que le capteur a mal fonctionné : personne ne pourra plus "
   "vérifier le nettoyage, ni s'apercevoir que la panne se répète.",
   "Deviner produit un chiffre que personne n'a mesuré, et qui sera ensuite traité comme "
   "s'il l'avait été : c'est le contraire du travail sur données.",
   "Ne rien calculer laisse la question du départ sans réponse, alors que 82 relevés sur 90 ne posent aucun problème."],
  "On écarte du calcul, on garde dans le fichier, et on écrit pourquoi."),

# ═══════════ C1.2 — Comparer des principes techniques (5) ═══════════

q("C1.2", "Fonction ou principe",
  "« Mesurer la concentration de poussières dans l'air. » Cet énoncé est…",
  ["une fonction technique : le quoi, pas le comment",
   "un principe technique : il décrit un phénomène",
   "une solution technique : il désigne un appareil",
   "un critère de choix entre deux appareils"],
  "Une fonction technique s'énonce par un verbe à l'infinitif et un complément, et elle "
  "n'impose aucun moyen. C'est justement ce qui permet à plusieurs principes différents "
  "de la remplir tous les trois.",
  "« Fermer une ouverture » est une fonction ; le verrou, l'aimant et le loquet sont trois "
  "solutions qui la remplissent.",
  "L'erreur classique est de croire qu'une fonction bien écrite désigne un appareil. Si "
  "elle en désigne un, c'est qu'elle est mal écrite : elle a déjà choisi.",
  ["",
   "Aucun phénomène physique n'est nommé dans cet énoncé : ni lumière, ni pesée, ni "
   "rayonnement — c'est précisément ce qui le distingue d'un principe.",
   "Aucun appareil n'est désigné : ni marque, ni modèle, ni technologie ; l'énoncé "
   "resterait vrai avec n'importe lequel des trois principes du dossier.",
   "Un critère sert à comparer (le prix, le délai, la précision) ; ici rien n'est comparé, "
   "on énonce seulement ce qu'il faut obtenir."],
  "Fonction = ce qu'il faut faire. Principe = par quel phénomène. Solution = avec quoi.",
  IMG_PRINCIPES),

q("C1.2", "Trois principes, une seule fonction",
  "Diffusion optique, gravimétrie, atténuation bêta : trois appareils différents pour la "
  "même fonction. Qu'est-ce que cela montre ?",
  ["qu'une fonction n'impose pas sa solution",
   "que deux des trois principes sont inutiles",
   "que les concepteurs ne se sont pas concertés",
   "que la fonction a été mal définie au départ"],
  "C'est la leçon centrale de la comparaison des principes : entre le besoin et l'objet, "
  "il y a un espace de choix. Comparer les principes, c'est explorer cet espace avant de "
  "s'y engager.",
  "Pour la fonction « éclairer une pièce », l'incandescence, la fluorescence et la diode "
  "électroluminescente sont trois principes tous valides, aux qualités différentes.",
  "L'erreur classique est de chercher « le bon » principe dans l'absolu. Aucun ne l'est : "
  "chacun l'est pour un usage, un budget et une contrainte donnés.",
  ["",
   "Chacun des trois est employé dans le monde réel pour des besoins différents : la "
   "gravimétrie sert de référence réglementaire, l'optique équipe les stations mobiles.",
   "Ils ne visent pas le même usage : ce sont des réponses différentes à des contraintes "
   "différentes, pas des tentatives concurrentes de la même réponse.",
   "C'est le contraire : une fonction bien définie n'impose justement pas de solution, "
   "et laisse donc apparaître plusieurs principes possibles."],
  "Une même fonction, plusieurs principes. C'est cet écart qui rend un choix nécessaire.",
  IMG_PRINCIPES),

q("C1.2", "Le délai comme critère",
  "La gravimétrie donne un seul résultat par 24 h. Pour un collège qui veut décider chaque "
  "matin s'il ouvre les fenêtres, cela signifie…",
  ["qu'aucune alerte n'est possible le matin même",
   "que l'appareil est en panne une journée sur deux",
   "que la mesure obtenue est moins précise",
   "que c'est de toute façon le meilleur choix, puisque le plus précis"],
  "Un critère ne se juge pas dans l'absolu mais par rapport à l'usage. Ici l'usage est "
  "une décision quotidienne prise le matin : un résultat qui arrive avec un jour de retard "
  "ne peut pas la servir, quelle que soit sa qualité.",
  "Une météo parfaitement exacte publiée le lendemain soir ne fait sortir personne avec "
  "un parapluie.",
  "L'erreur classique est de classer les principes par précision seule. La précision est "
  "un critère parmi d'autres — et le délai peut peser plus lourd qu'elle.",
  ["",
   "L'appareil fonctionne parfaitement : c'est son principe même, la pesée d'un filtre "
   "chargé pendant vingt-quatre heures, qui impose ce délai.",
   "C'est l'inverse : la gravimétrie est le plus précis des trois, avec ± 2 % — c'est sa "
   "précision qui coûte du temps, puisqu'il faut accumuler de la matière.",
   "Le meilleur choix dépend de l'usage : pour établir une référence annuelle, oui ; pour "
   "décider d'ouvrir une fenêtre ce matin, non."],
  "Un critère se juge par rapport à l'usage, jamais dans l'absolu."),

q("C1.2", "Une contrainte qui élimine",
  "L'atténuation bêta emploie une source radioactive scellée. Pour un collège, cela…",
  ["l'élimine : un collège ne peut pas assurer ce contrôle",
   "n'a aucune importance, puisque la source est scellée",
   "impose seulement de former un professeur référent",
   "l'empêche de mesurer les particules les plus fines"],
  "Certains critères ne se pondèrent pas : ils éliminent. Un principe hors de portée "
  "réglementaire ou juridique sort de la comparaison, même s'il gagne sur tous les autres "
  "points. On appelle cela une contrainte éliminatoire.",
  "Une voiture parfaite mais non homologuée ne se compare pas aux autres : elle ne peut "
  "pas rouler.",
  "L'erreur classique est de tout mettre dans un tableau de notes et de faire une somme. "
  "Certaines lignes ne s'additionnent pas : elles barrent.",
  ["",
   "Le fait qu'elle soit scellée rend l'appareil sûr à l'usage, mais ne supprime ni le "
   "suivi réglementaire, ni la traçabilité, ni la reprise en fin de vie.",
   "La difficulté n'est pas une question de compétence individuelle : elle est "
   "administrative et juridique, et ne se règle pas par une formation.",
   "L'atténuation bêta mesure très bien les particules fines — c'est même un principe de "
   "référence dans les stations officielles."],
  "Certains critères éliminent au lieu de peser. Il faut les regarder en premier."),

q("C1.2", "Ce qu'on accepte de perdre",
  "La classe retient la diffusion optique. Que perd-elle en la choisissant ?",
  ["de la précision, et une mesure juste sans contrôle",
   "rien : c'est le principe le moins cher et le plus rapide",
   "la possibilité de mesurer les particules fines",
   "la possibilité de comparer d'un jour à l'autre"],
  "Choisir, c'est renoncer. Le rôle d'une comparaison de principes n'est pas de désigner "
  "un gagnant sans défaut : c'est de savoir, en s'engageant, ce que l'on abandonne — et "
  "de vérifier que cela ne gêne pas l'usage visé.",
  "En prenant le vélo plutôt que le bus, on gagne en liberté d'horaire et on perd l'abri "
  "en cas de pluie. Le choix reste bon ; il n'est pas gratuit.",
  "L'erreur classique est de défendre son choix en n'énumérant que ses avantages. Une "
  "défense qui ne nomme aucune perte n'a rien choisi : elle a préféré.",
  ["",
   "Le prix et la rapidité sont ses avantages, et ils sont réels — mais un choix qui ne "
   "coûterait rien ne serait pas un choix, seulement une évidence.",
   "La diffusion optique mesure bien les particules fines : c'est sa précision qui est "
   "moindre, pas sa capacité à les détecter.",
   "Les comparaisons d'un jour à l'autre restent possibles : l'encrassement est lent. Il faut seulement contrôler l'appareil de temps en temps avec une mesure de référence."],
  "Une défense sérieuse dit ce qu'on gagne ET ce qu'on accepte de perdre.",
  IMG_PRINCIPES),

# ═══════════ C1.3 — Le rôle des systèmes d'information (5) ═══════════

q("C1.3", "Ce qu'est un système d'information",
  "Un système d'information, c'est…",
  ["les personnes, les outils et les règles réunis",
   "un ordinateur suffisamment puissant",
   "un logiciel de gestion de base de données partagée",
   "le réseau internet du collège"],
  "Le mot « système » compte autant que le mot « information ». Il y a des machines, mais "
  "aussi des gens, des habitudes et des règles : qui dépose quoi, où, quand, et qui a le "
  "droit de le lire. Retirez les règles, il ne reste qu'un tas d'appareils.",
  "Au collège, la vie scolaire, le logiciel de notes, le cahier de texte et la règle "
  "« les notes se saisissent avant le conseil » forment ensemble un système d'information.",
  "L'erreur classique est de réduire un système d'information à sa partie visible, la "
  "machine. La partie qui tombe en panne le plus souvent est l'autre.",
  ["",
   "La puissance de la machine ne change rien à la circulation de l'information : un "
   "système d'information peut fonctionner sur du papier.",
   "Un logiciel n'est qu'un des outils du système : il ne contient ni les personnes qui "
   "l'alimentent, ni les règles qui disent qui peut y écrire.",
   "Internet n'est qu'un moyen de transport parmi d'autres ; un système d'information "
   "peut exister entièrement à l'intérieur d'un établissement."],
  "Des personnes, des outils, des règles. Les trois, ou ce n'en est pas un.",
  IMG_SI),

q("C1.3", "Où la donnée devient information",
  "Dans la chaîne du capteur à l'ENT, à quel étage la donnée devient-elle une information ?",
  ["au traitement : on y trie, on y écarte, on y calcule",
   "à la source, dès que le capteur mesure",
   "au stockage, quand la valeur est enregistrée",
   "à la diffusion, quand le graphique est publié sur l'ENT"],
  "Le traitement est l'étage où quelqu'un décide : quelles valeurs on garde, ce qu'on "
  "calcule, ce qu'on compare. C'est donc l'étage où l'on peut le plus se tromper, et "
  "celui qu'il faut pouvoir refaire.",
  "Un thermomètre produit des nombres ; c'est la moyenne mensuelle comparée à celle des "
  "dix dernières années qui informe sur un réchauffement.",
  "L'erreur classique est de placer la transformation à la diffusion, parce que c'est là "
  "que ça devient visible. Visible n'est pas la même chose que transformé.",
  ["",
   "Le capteur produit des données brutes et n'en juge aucune : il ne compare rien, il "
   "ne calcule rien, il ne trie rien.",
   "Le stockage conserve sans juger : la valeur qui y entre en ressort identique, "
   "juste ou fausse.",
   "La diffusion rend l'information visible par d'autres, mais elle ne la fabrique pas : "
   "à cet étage, les choix ont déjà été faits."],
  "La donnée devient information là où quelqu'un choisit ce qu'on en garde.",
  IMG_SI),

q("C1.3", "Travailler sur une copie",
  "Pourquoi la classe travaille-t-elle sur une copie du fichier de relevés ?",
  ["pour que l'original reste intact et consultable",
   "pour aller plus vite dans les calculs",
   "pour économiser de la place sur le serveur",
   "parce que l'original est protégé par un mot de passe"],
  "L'original est la trace de ce que le capteur a produit. Tant qu'il existe, toute "
  "erreur de traitement est réparable : on repart de zéro. Le jour où il est écrasé, "
  "plus aucune vérification n'est possible.",
  "On photocopie un document ancien avant de l'annoter, précisément pour pouvoir se "
  "tromper sans conséquence.",
  "L'erreur classique est de considérer la copie comme une précaution facultative « au "
  "cas où ». C'est en réalité ce qui rend le travail vérifiable.",
  ["",
   "Travailler sur une copie ne fait rien gagner en vitesse : c'est même une opération "
   "de plus.",
   "Une copie occupe de la place supplémentaire, pas moins : l'argument est exactement "
   "à l'envers.",
   "Un mot de passe n'est pas ce qui est en jeu : même avec tous les droits, on "
   "travaillerait sur une copie."],
  "L'original ne se modifie pas. C'est lui qui permet de réparer les erreurs."),

q("C1.3", "Une erreur qui remonte tous les étages",
  "Une valeur fausse enregistrée à la source…",
  ["se propage à tous les étages du système",
   "est corrigée automatiquement par le tableur",
   "disparaît au moment du stockage définitif",
   "n'a d'effet qu'au moment de la diffusion"],
  "Aucun étage ne nettoie tout seul. Une valeur fausse est stockée telle quelle, entre "
  "dans les calculs, puis dans le graphique, puis dans la décision. Elle ne s'arrête que "
  "là où quelqu'un a décidé de la chercher.",
  "Une adresse mal saisie à l'inscription se retrouve sur les bulletins, les convocations "
  "et les courriers, jusqu'à ce que quelqu'un la corrige à la source.",
  "L'erreur classique est de supposer qu'un logiciel « vérifie ». Il vérifie ce qu'on lui "
  "a demandé de vérifier, et rien d'autre.",
  ["",
   "Le tableur calcule ce qu'on lui demande sur ce qu'on lui donne : il n'a aucun moyen "
   "de savoir qu'une valeur est physiquement impossible.",
   "Le stockage conserve, il ne juge pas : la valeur fausse y est rangée exactement comme "
   "les autres.",
   "Elle a produit son effet bien avant : dans les moyennes, donc dans le graphique, donc "
   "dans la décision prise à partir du graphique."],
  "Une erreur ne s'arrête qu'où quelqu'un la cherche."),

q("C1.3", "Écrire qui a le droit de faire quoi",
  "À quoi sert d'écrire, pour chaque étage, qui a le droit d'y écrire ?",
  ["à savoir qui peut modifier quoi, et où chercher",
   "à empêcher les élèves de toucher aux données",
   "à respecter une obligation administrative",
   "à accélérer le fonctionnement du système"],
  "Les droits ne servent pas seulement à empêcher : ils servent à comprendre. Quand une "
  "valeur a changé, la liste des personnes autorisées est la première chose qui réduit "
  "la recherche — c'est la question par laquelle commence toute enquête.",
  "Si seuls deux comptes pouvaient écrire dans un fichier, on ne fouille pas trente "
  "hypothèses : on en regarde deux.",
  "L'erreur classique est de voir les droits comme une contrainte imposée d'en haut. Ils "
  "sont d'abord un outil de diagnostic.",
  ["",
   "La classe travaille pleinement — dans une copie : les droits organisent le travail, "
   "ils ne l'interdisent pas.",
   "L'obligation existe, mais elle n'explique pas l'utilité : on écrirait ces droits même "
   "si aucun texte ne l'exigeait.",
   "Les droits n'ont aucun effet sur la vitesse du système : ils portent sur qui fait "
   "quoi, pas sur la performance des machines."],
  "Savoir qui peut écrire, c'est savoir où chercher quand quelque chose a changé.",
  IMG_SI),

# ═══════════ C1.4 — Recenser, classer, stocker, retrouver (5) ═══════════

q("C1.4", "Un nom dit ce que c'est",
  "Le fichier « capteur mardi PIC ATTENTION.csv » est mal nommé parce qu'il…",
  ["dit ce qu'on en pense, pas ce qu'il contient",
   "est beaucoup trop court pour être utile à la classe",
   "ne contient pas le moindre chiffre",
   "est écrit en français et non en anglais"],
  "Un nom de fichier est une adresse, pas un commentaire. « PIC ATTENTION » est une "
  "interprétation, valable un jour et fausse le suivant ; « releves-air-2026-s10 » reste "
  "exact et retrouvable dans deux ans.",
  "Nommer une photo « super soirée » ne permet de la retrouver que si l'on se souvient "
  "l'avoir trouvée super. « 2026-04-02-remise-des-prix » ne demande rien à la mémoire.",
  "L'erreur classique est de nommer au moment où l'on est le plus intéressé par le "
  "contenu — donc de nommer son émotion plutôt que le contenu.",
  ["",
   "Il est au contraire assez long : c'est son contenu qui pose problème, pas sa taille.",
   "Un nom sans chiffre peut être excellent ; ce qui manque ici n'est pas un chiffre "
   "mais une description de ce que le fichier contient.",
   "La langue n'est pas en cause : on peut parfaitement nommer un fichier en français, "
   "à condition de dire ce qu'il contient."],
  "Un nom dit CE QUE C'EST, jamais ce qu'on en pense.",
  IMG_ARBO),

q("C1.4", "La date qui met de l'ordre",
  "Pourquoi écrire les dates sous la forme 2026-04-02 plutôt que 02-04-2026 ?",
  ["pour que le tri par nom suive l'ordre des dates",
   "parce que c'est la façon anglaise de noter les dates",
   "parce que c'est plus court à taper",
   "parce que les ordinateurs refusent l'autre format"],
  "En commençant par l'unité la plus grande, on obtient une propriété précieuse : ranger les noms par ordre alphabétique range les fichiers par ordre de date. Aucun logiciel particulier n'est nécessaire. Pour que le tri par nom fonctionne, le groupe doit employer le même format de date pour tous les fichiers, avec les mois et jours sur deux chiffres.",
  "Trié alphabétiquement, 2025-12-31 vient avant 2026-01-01 ; avec 31-12-2025 et "
  "01-01-2026, le tri place janvier avant décembre.",
  "L'erreur classique est de croire que c'est une convention arbitraire. C'est un choix "
  "qui produit un effet mécanique et vérifiable.",
  ["",
   "Les Anglais écrivent jour-mois-année, et les Américains mois-jour-année : ce n'est pas l'ordre d'ici, et ces deux ordres ne trient pas correctement.",
   "Les deux écritures comptent exactement le même nombre de caractères : la longueur "
   "n'est pas l'argument.",
   "Les ordinateurs acceptent n'importe quel format dans un nom de fichier ; c'est le "
   "résultat du tri qui change, pas l'autorisation."],
  "AAAA-MM-JJ : le tri alphabétique devient un tri chronologique."),

q("C1.4", "Le doublon",
  "« finalV2 (copie).csv » est identique, octet pour octet, à « finalV2.csv ». Que faire ?",
  ["le supprimer : deux fichiers identiques",
   "le garder de côté : on ne sait jamais",
   "le renommer en finalV3 pour s'y retrouver",
   "le déplacer dans un dossier « à ranger »"],
  "Une sauvegarde est une copie rangée AILLEURS, datée, et dont on sait qu'elle en est "
  "une. Un doublon posé à côté de l'original n'est pas une sauvegarde : c'est une source "
  "d'hésitation, et le jour où l'un des deux évolue, plus personne ne sait lequel fait foi.",
  "Deux exemplaires d'un même formulaire sur un bureau font perdre du temps à chaque "
  "fois qu'on cherche « le bon ».",
  "L'erreur classique est de confondre redondance et sécurité. La redondance ne protège "
  "que si l'on sait laquelle des copies est la référence.",
  ["",
   "« On ne sait jamais » est précisément le problème : garder sans savoir pourquoi "
   "produit un dossier où l'on ne sait plus quel fichier fait foi.",
   "Le renommer en finalV3 laisse croire à une version plus récente alors que le contenu "
   "est identique : cela aggrave la confusion au lieu de la lever.",
   "Le déplacer sans le supprimer ne fait que repousser le doute dans un autre dossier, "
   "où il resurgira plus tard, encore plus difficile à trancher."],
  "Une seule version conservée : la bonne. Les sauvegardes vont ailleurs, et sont datées.",
  IMG_ARBO),

q("C1.4", "Ni espaces, ni accents",
  "Pourquoi éviter les espaces, les accents et les majuscules dans un nom de fichier ?",
  ["pour qu'un nom survive au passage d'un système à l'autre",
   "pour taper le nom du fichier plus rapidement",
   "parce que les accents sont formellement interdits dans un nom",
   "pour économiser de la place sur le disque"],
  "Les systèmes ne traitent pas ces caractères de la même façon : un accent peut se "
  "transformer en suite illisible, une majuscule être ignorée ici et distinguée là, un "
  "espace couper une adresse en deux. Un nom sobre traverse tout sans se déformer.",
  "« relevé été.csv » déposé sur un serveur peut revenir en « relev%C3%A9%20%C3%A9t%C3%A9.csv ».",
  "L'erreur classique est de juger d'après son propre ordinateur, où tout fonctionne. Le "
  "problème n'apparaît qu'au moment du transfert — c'est-à-dire trop tard.",
  ["",
   "Le gain de frappe est dérisoire et n'aurait jamais justifié une règle suivie "
   "partout dans le monde professionnel.",
   "Rien ne l'interdit : le système accepte ces caractères, et c'est bien ce qui rend "
   "le piège dangereux.",
   "Un caractère accentué occupe un ou deux octets : à l'échelle d'un fichier, c'est "
   "totalement négligeable."],
  "Un nom doit survivre au voyage. Sobre, il passe partout ; décoré, il peut se casser en changeant de système."),

q("C1.4", "Un dossier qui ne dit rien",
  "Un dossier nommé « Nouveau dossier/ » pose problème parce qu'il…",
  ["ne dit rien de ce qu'il contient",
   "est vide de tout contenu utile",
   "a manifestement été créé par erreur",
   "ne pourra plus jamais être renommé"],
  "Une arborescence sert à retrouver sans ouvrir. Chaque niveau doit réduire la "
  "recherche : « 1-releves », « 2-analyses », « 3-documents ». Un nom qui ne réduit rien "
  "oblige à ouvrir — et l'arborescence ne sert plus à rien.",
  "Dans une bibliothèque, un rayon étiqueté « livres » n'aide personne ; « romans "
  "policiers » aide.",
  "L'erreur classique est de remettre le nommage à plus tard, au moment où l'on crée le "
  "dossier. Plus tard, on ne sait plus ce qu'on y avait mis.",
  ["",
   "Il contient au contraire trois fichiers : c'est bien son NOM, et non son contenu, "
   "qui est en cause.",
   "Il a été créé volontairement, pour y ranger quelque chose ; c'est l'étape du nommage "
   "qui a été sautée, pas la création qui était une erreur.",
   "Renommer un dossier est toujours possible et prend deux secondes — c'est justement "
   "ce qu'il faut faire."],
  "Chaque niveau d'une arborescence doit réduire la recherche. Sinon il l'allonge.",
  IMG_ARBO),

# ═══════════ C1.5 — Sécuriser, et respecter la propriété intellectuelle (5) ═══════════

q("C1.5", "La première question après un incident",
  "Une valeur du fichier partagé a été modifiée, personne ne sait par qui. Par quoi "
  "commence-t-on ?",
  ["par regarder qui avait le droit d'y écrire",
   "par interroger toute la classe, un par un",
   "par supprimer le fichier et recommencer",
   "par changer le mot de passe de l'ENT"],
  "La liste des personnes autorisées transforme une question ouverte en question fermée. "
  "C'est la raison profonde pour laquelle on écrit les droits AVANT l'incident : sans "
  "eux, l'enquête n'a pas de point de départ.",
  "Une salle dont trois personnes seulement ont la clé se cherche autrement qu'une salle "
  "toujours ouverte.",
  "L'erreur classique est de commencer par une action spectaculaire — changer les mots de "
  "passe, tout verrouiller — avant d'avoir compris ce qui s'est passé.",
  ["",
   "Interroger trente personnes sans avoir réduit la liste revient à chercher au hasard, "
   "et met en cause des élèves qui n'avaient même pas accès au fichier.",
   "Supprimer le fichier détruit la trace de la modification : on perd la seule pièce qui "
   "permettait de comprendre.",
   "Changer le mot de passe peut être utile ensuite, mais il ne dit pas qui pouvait écrire dans le fichier, ni ce qui a changé."],
  "Avant de chercher qui, on regarde qui POUVAIT. C'est pour cela qu'on écrit les droits."),

q("C1.5", "Le droit minimal",
  "Un élève a modifié une valeur du fichier partagé, où il n'avait rien à écrire. Quelle règle l'aurait le mieux évité ?",
  ["donner à chacun le droit minimal dont il a besoin",
   "mettre un mot de passe nettement plus long",
   "interdire l'accès à l'ENT à tous les élèves",
   "sauvegarder le fichier beaucoup plus souvent, chaque soir"],
  "C'est le principe du moindre privilège : chacun reçoit exactement ce que sa tâche "
  "exige, pas davantage. Une classe qui doit consulter des relevés a besoin de les lire ; "
  "le droit d'écrire, qu'elle n'utilise pas, ne fait qu'ouvrir une possibilité d'erreur.",
  "On confie la clé de la salle de sport au professeur d'EPS, pas un passe qui ouvre "
  "aussi le secrétariat.",
  "L'erreur classique est d'accorder largement « pour éviter les blocages ». Chaque droit "
  "inutile est une occasion d'accident, y compris involontaire.",
  ["",
   "Un mot de passe plus long protège contre quelqu'un d'extérieur ; il ne change rien "
   "quand la personne était autorisée et n'aurait pas dû l'être.",
   "Interdire l'ENT supprime l'usage plutôt que le risque : la classe ne pourrait plus "
   "travailler du tout.",
   "Sauvegarder aide à réparer après coup, mais n'empêche pas la modification — et il "
   "faut encore s'apercevoir qu'elle a eu lieu."],
  "Le moindre privilège : exactement les droits nécessaires, pas un de plus."),

q("C1.5", "À quoi sert une version datée",
  "Garder une copie datée du fichier chaque soir permet…",
  ["de comparer, donc de revenir en arrière",
   "d'empêcher toute modification ultérieure",
   "d'identifier à coup sûr le coupable",
   "de rendre le fichier illisible pour les autres"],
  "Une suite de versions datées est une mémoire. Elle ne protège de rien par elle-même, "
  "mais elle rend visible : sans point de comparaison, on ne sait même pas qu'une valeur "
  "a changé.",
  "Deux photographies d'une même salle à un mois d'intervalle montrent tout de suite ce "
  "qui a bougé ; une seule photo ne montre rien.",
  "L'erreur classique est d'attendre d'une sauvegarde qu'elle protège. Elle répare et "
  "elle révèle : ce n'est pas la même fonction qu'un droit d'accès.",
  ["",
   "Une copie n'empêche personne de modifier le fichier courant : elle permet seulement "
   "de retrouver l'état d'avant.",
   "La comparaison dit ce qui a changé et quand, pas par qui : c'est la journalisation "
   "des accès qui répond à cette question.",
   "Une copie datée est un fichier ordinaire, lisible comme les autres : rien n'y est "
   "chiffré ni masqué."],
  "Une version datée ne protège pas : elle permet de comparer, donc de réparer."),

q("C1.5", "La notice trouvée sur internet",
  "La notice du capteur, en anglais, vient du site du fabricant. La republier sur l'ENT…",
  ["demande de vérifier la licence et de citer",
   "est libre : elle est déjà sur internet",
   "est interdite en toutes circonstances",
   "ne pose de question que si elle est payante"],
  "Être accessible n'est pas être libre de droits. Un document publié reste protégé par "
  "le droit d'auteur ; le republier suppose une autorisation, ou une licence qui la "
  "donne. Et la source se cite toujours, même quand la republication est permise.",
  "Un article de presse est lisible en ligne ; le recopier entier sur un autre site est "
  "une contrefaçon, même sans en tirer d'argent.",
  "L'erreur classique est de confondre « accessible », « gratuit » et « libre ». Ce sont "
  "trois choses différentes.",
  ["",
   "La mise en ligne ne vaut pas renoncement aux droits : l'auteur conserve les siens, "
   "que l'accès soit gratuit ou non.",
   "Beaucoup de notices sont republiables, sous licence ouverte ou avec l'accord du "
   "fabricant : l'interdiction générale est fausse.",
   "Le prix n'a rien à voir : un document gratuit peut être strictement protégé, un "
   "document payant peut être sous licence ouverte."],
  "Accessible ≠ libre. On vérifie la licence, et on cite la source dans tous les cas."),

q("C1.5", "Le mot de passe partagé",
  "Un mot de passe unique, partagé par toute la classe…",
  ["augmente le risque de diffusion et ne distingue pas les actions des élèves",
   "est acceptable, s'il est assez long",
   "est plus sûr qu'un mot de passe par élève",
   "est obligatoire pour travailler en classe"],
  "Un mot de passe partagé peut encore limiter les accès, mais il risque davantage de circuler. Le compte commun ne distingue pas les élèves ; des comptes individuels et des traces d'accès aident à établir les faits.",
  "Un cahier signé « la classe » ne précise pas quel élève a écrit, même si d'autres indices peuvent le montrer.",
  "Même long, un mot de passe connu de trente personnes peut être transmis ; la longueur ne règle pas ce risque.",
  ["",
   "La longueur protège contre une attaque par essais successifs ; elle ne change rien "
   "au fait que trente personnes le connaissent.",
   "C'est l'inverse : des identifiants distincts permettent de retirer un accès "
   "individuellement et de rattacher chaque action à son auteur.",
   "Rien ne l'impose ; les environnements scolaires fournissent au contraire un compte "
   "personnel à chaque élève, précisément pour cette raison."],
  "Un compte individuel, un mot de passe personnel et des droits adaptés."),

# ═══════════ C1.6 — La responsabilité de chacun (4) ═══════════

q("C1.6", "Exacte et inacceptable",
  "Publier « M. ___, agent d'entretien, conduit la balayeuse à l'heure du pic », avec sa photo. "
  "Cette publication est…",
  ["exacte et inacceptable : elle désigne quelqu'un",
   "fausse, et donc à écarter de la publication",
   "acceptable, puisque c'est la stricte vérité mesurée",
   "acceptable, si l'agent a été prévenu avant"],
  "C'est le cœur de la question : la vérité d'un fait ne suffit pas à autoriser sa "
  "publication. Il faut aussi se demander qui il désigne, devant qui, et avec quel effet "
  "sur cette personne.",
  "Dire publiquement d'un élève, en le nommant, qu'il est arrivé en retard onze fois est "
  "exact — et ne se publie pas sur le site du collège.",
  "L'erreur classique est de traiter « est-ce vrai ? » comme la seule question. C'est la "
  "première ; elle n'est pas la dernière.",
  ["",
   "Le passage de la balayeuse à l'heure du pic est un fait du scénario, mais il ne prouve pas la cause. A désigne inutilement l'agent.",
   "La vérité d'un fait n'a jamais suffi à en autoriser la diffusion sur une personne "
   "identifiable : la question du préjudice reste entière.",
   "Un accord ne rétablit pas l'équilibre quand il est demandé par une institution à un "
   "agent, et il ne protège pas des lecteurs extérieurs au collège."],
  "La question n'est pas seulement « est-ce vrai ? » mais « qui cela désigne, et pour quel effet ? »",
  IMG_DESIGNE),

q("C1.6", "Acceptable mais incomplète",
  "Publier seulement « la concentration monte les mardis et jeudis à 7 h », sans dire "
  "pourquoi. Cette publication est…",
  ["acceptable, mais insuffisante pour choisir une action ciblée",
   "la meilleure des trois : elle ne met personne en cause",
   "malhonnête, puisqu'elle cache la cause du pic",
   "identique à la troisième publication proposée"],
  "L'horaire du pic est utile pour alerter ou observer de nouveau. Pour choisir une action ciblée, préciser le procédé à étudier et proposer un test, sans accuser la personne.",
  "Un couloir glissant à 7 h peut justifier une alerte ; préciser qu'il vient d'être lavé aide à choisir quand le sécher ou signaler le danger.",
  "Une publication peut être utile sans suffire à résoudre un problème. Distingue l'observation de la piste d'action.",
  ["",
   "Elle respecte la personne et donne un horaire, mais C précise le procédé et propose une piste d'amélioration.",
   "Elle ne cache rien de trompeur : elle dit un fait exact, simplement incomplet. La "
   "malhonnêteté supposerait une intention de tromper.",
   "La troisième indique le procédé à étudier et propose un essai ; B ne fait ni l'un ni l'autre."],
  "Préserver la personne, indiquer les faits utiles et proposer un test ciblé sans confondre coïncidence et cause.",
  IMG_DESIGNE),

q("C1.6", "Désigner sans nommer",
  "Écrire « la personne qui passe la balayeuse le mardi », sans donner de nom…",
  ["la désigne quand même sans la nommer",
   "protège suffisamment son identité",
   "rend l'information parfaitement anonyme",
   "ne relève pas des données personnelles"],
  "Une donnée est personnelle dès qu'elle permet d'identifier quelqu'un, directement ou "
  "indirectement. Le croisement de quelques détails — un métier, un jour, un lieu — suffit "
  "souvent : dans un établissement, un seul agent correspond.",
  "« L'élève de 5eB qui joue du tuba » ne comporte aucun nom et désigne pourtant une "
  "personne précise pour tous ceux qui la connaissent.",
  "L'erreur classique est de croire qu'on a anonymisé parce qu'on a retiré le nom. "
  "L'anonymat se juge sur ce que le lecteur peut reconstituer.",
  ["",
   "La protection est illusoire pour les lecteurs du collège, qui sont justement les "
   "premiers concernés et savent qui fait ce travail.",
   "L'anonymat suppose que personne ne puisse remonter à la personne ; ici, tout le "
   "monde le peut sans effort.",
   "C'est bien une donnée personnelle, puisqu'elle permet une identification indirecte — "
   "et le droit le dit explicitement."],
  "Une donnée est personnelle dès qu'elle permet d'identifier, même indirectement.",
  IMG_DESIGNE),

q("C1.6", "Ce qui distingue la bonne publication",
  "Publier « le pic coïncide avec le nettoyage mécanique de la cour ; peut-on tester un autre horaire ? ». Ce qui distingue cette version des deux autres :",
  ["elle désigne une organisation, pas une personne",
   "elle est plus courte que les deux autres publications",
   "elle ne donne aucun chiffre contestable",
   "elle évite de dire toute la vérité"],
  "Elle distingue l'observation de l'hypothèse et propose de tester un autre horaire sans accuser l'agent. Si les détails permettent encore de l'identifier, il faut adapter le texte ou le destinataire.",
  "« Le portail se bloque quand deux cars arrivent en même temps » ouvre une solution ; "
  "« M. ___ ouvre mal le portail » n'en ouvre aucune.",
  "L'erreur classique est de croire qu'il fallait choisir entre dire la vérité et "
  "protéger quelqu'un. La troisième voie existe presque toujours — encore faut-il la chercher.",
  ["",
   "Sa longueur n'a aucune importance : c'est même la plus longue des trois.",
   "Aucune des trois ne cite de chiffre ici : ce n'est donc pas ce qui les distingue.",
   "Elle rapporte le fait observé et propose un test, sans transformer la coïncidence en preuve."],
  "On n'a pas le choix des faits. On a le choix de ce qu'on en publie — et de qui cela désigne.",
  IMG_DESIGNE),
