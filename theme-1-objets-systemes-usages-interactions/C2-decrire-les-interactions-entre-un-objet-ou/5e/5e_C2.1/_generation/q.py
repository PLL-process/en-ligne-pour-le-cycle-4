# -*- coding: utf-8 -*-
"""Les 34 questions du QCM 5e_C2.1 · C2.2 — Shenzhen, la station de vélos.

Écrites à la main. Toutes les bonnes réponses sont en position 0 ici :
la répartition sur A/B/C/D est faite ensuite par `_outils/fix_r.js`,
de façon déterministe, à partir d'une graine.

Règle tenue pour chaque distracteur : la réfutation EXPLIQUE pourquoi la
réponse est fausse. Une réfutation courte (« Aucun rapport. ») est un aveu
que l'auteur n'a pas cherché ce que l'élève avait en tête.

Règle n°144 (la bonne réponse ne se devine pas à sa longueur) : les propositions
avaient été rééquilibrées dans la page publiée, pas ici — régénéré depuis ce
fichier, le QCM revenait à 24 questions sur 30 « détachées ». Reportées ici le
28/10/2026 (24 questions, 68 propositions) : la page régénérée est maintenant
identique à l'octet à la page publiée. On corrige ICI, puis on régénère.

Le 04/11/2026, la séquence passe à quatre séances : la séance 1 travaille la bête à
cornes et la fonction d'usage, préalables du diagramme pieuvre. Trois questions
s'ajoutent EN TÊTE (elles suivent l'ordre des séances), rangées sous 5e_C2.1 — la
bête à cornes y prépare la fonction principale du diagramme pieuvre ; elle n'est pas
un code évalué de la séquence : 30 → 33 questions, 15 → 18 pour 5e_C2.1.

Le 04/11/2026 au soir, les mots de référence de la bête à cornes (« ce sont des références ») : une question de plus,
« Les mots de référence », après « Fonction d'usage ou fonction technique » : 33 → 34 questions, 18 → 19 pour 5e_C2.1.
"""

# 21/12/2026 : la carte des interacteurs et le tableau « lire un choix » donnaient la réponse avant qu'on la cherche
# (les titres des familles, « la pluie »). Deux documents neutres les remplacent, dessinés par `_outils/document_qcm.py`
# à partir de `documents_qcm_5e_C2.1.json` : ils donnent les faits, jamais le verdict (n°345).
IMG_EMPRUNT = {"src": "Images/doc_emprunt_messages_b12.svg",
               "alt": "Quatre fiches : deux essais pour emprunter le vélo n° 12. Essai 1. Le téléphone envoie l'identifiant de l'abonnement : 4F7-208. Le serveur de la ville répond : autorisé. La borne déverrouille le vélo. Essai 2, même téléphone, même vélo. Le téléphone envoie la demande sans identifiant. Le serveur de la ville répond : refusé. Le vélo reste verrouillé."}
IMG_RELEVE = {"src": "Images/doc_releve_devant_la_station_b12.svg",
              "alt": "Quatre fiches, un relevé fait devant la station. L'agent de maintenance ouvre le boîtier et sort un vélo bloqué. La pluie mouille l'écran-lecteur de la borne. Le trottoir porte la station, qui y est vissée. Les vélos ont un cadre bleu ; la borne les verrouille et les libère."}

Q = []


# Trois questions de plus se lisent sur une figure (17/11/2026, audit « double regard » : « des illustrations plus
# nombreuses et réellement utiles ») ; la bête à cornes est muette : la question fait trouver la case (n°331).
IMG_BAC = {"src": "Images/bete_a_cornes_de_la_station.svg",
           "alt": "La bête à cornes de la station de vélos, ses cases encore vides : « À qui le produit rend-il service ? » et « Sur quoi agit-il ? » au-dessus des deux ellipses du haut, la station dans l'ellipse du centre, sous la corne, et « Dans quel but ? » au-dessus du rectangle du bas."}
IMG_CINQ = {"src": "Images/cinq_choix_sur_la_station_b11.svg",
            "alt": "Schéma de la station de vélos simulée, vue de côté, sans vélo, avec cinq détails repérés par un numéro. 1, sur la tête de la borne, inclinée vers le bas. 2, sur le point d'ancrage au bout d'un bras, avec une cote de 90 cm depuis le trottoir. 3, sur un coin arrondi de la tête de la borne. 4, sur le boîtier du poteau, fermé par une seule vis. 5, sur la tête de la borne, dont les pièces sont séparées par des pointillés. Une légende reprend les cinq détails : la borne est inclinée vers le bas plutôt que plate ; le point d'ancrage du vélo est à 90 cm du sol ; les arêtes de la station sont arrondies ; le boîtier se démonte avec une vis unique ; les pièces de la borne se remplacent une par une, au lieu de former un bloc unique. Le schéma ne dit ni l'interacteur ni le domaine de chaque détail."}
IMG_AB = {"src": "Images/station_A_station_B.svg",
          "alt": "Deux stations de vélos simulées côte à côte, vues de côté, à la même échelle et dans les mêmes couleurs. À gauche, la première station : une borne à tête inclinée, un point d'ancrage au bout d'un bras à 90 cm du trottoir, un boîtier fermé par une seule vis ; en dessous, borne inclinée, ancrage à 90 cm, boîtier à vis unique. À droite, la deuxième station : une borne sous un auvent, un toit plat porté par un montant ; un anneau d'ancrage au ras du trottoir ; un boîtier sans vis, entouré d'un cordon de soudure ; en dessous, bornes abritées sous un auvent, ancrage au sol, boîtier soudé. Rien n'indique laquelle est la meilleure, ni à quoi sert chaque choix."}

def q(c, n, question, options, expl, ex, err, refs, ret, img=None):
    """options[0] est toujours la bonne réponse ; refs[0] est vide."""
    assert len(options) == 4 and len(refs) == 4, n
    assert refs[0] == "", n
    for r in refs[1:]:
        assert len(r) > 20, (n, r)
    o = {"c": c, "n": n, "q": question, "o": options, "r": 0,
         "expl": expl, "ex": ex, "err": err, "d": refs, "ret": ret}
    if img:
        o["img"] = img
    Q.append(o)


# ═══════════════════════ C2.1 — recenser les interacteurs (15) ═══════════════════════

# ── Séance 1 : la bête à cornes et la fonction d'usage, préalables du diagramme pieuvre (04/11/2026) ──

q("C2.1", "Les trois questions de la bête à cornes", "La bête à cornes exprime le besoin auquel répond un objet. Quelles sont ses trois questions ?",
  ["à qui rend-il service ? sur quoi agit-il ? dans quel but ?",
   "comment fonctionne-t-il ? de quoi est-il fait ? combien coûte-t-il ?",
   "qui l'a fabriqué ? où le vend-on ? à quoi ressemble-t-il ?",
   "à qui rend-il service ? comment marche-t-il ? que coûte-t-il ?"],
  "La bête à cornes regarde l'objet de l'EXTÉRIEUR : la personne qu'il aide, ce qu'il change, et la raison pour laquelle il existe. Elle ne dit rien de ce qu'il y a dedans. La solution technique peut changer tout en répondant au même besoin : le service ne se confond donc pas avec le mécanisme.",
  "Pour la station : à qui ? l'usager ; sur quoi ? le vélo ; dans quel but ? permettre à l'usager "
  "de prendre un vélo et de le rendre en ville.",
  "Mêler aux trois questions une question sur la matière, le prix ou le fonctionnement de l'objet.",
  ["",
   "Ces trois questions ouvrent l'objet ou le mettent en vente : son fonctionnement, sa matière et son prix ne disent ni qui il aide, ni ce qu'il change.",
   "Le fabricant, le magasin et l'aspect ne disent pas à quoi sert l'objet : une fois fini, le fabricant ne s'en sert pas.",
   "La première question est juste, mais « comment marche-t-il ? » cherche les solutions et le prix sert à acheter : ni l'une ni l'autre n'exprime le besoin."],
  "À qui ? Sur quoi ? Dans quel but ? : les trois questions du besoin.")

q("C2.1", "À qui ou sur quoi", "Dans la bête à cornes de la station de vélos, dans quelle case va le vélo ?",
  ["« Sur quoi agit-il ? » : elle le garde, le verrouille, le libère",
   "« À qui rend-il service ? » : c'est lui que la station accueille chaque jour",
   "« Dans quel but ? » : la station existe pour ranger les vélos",
   "aucune : le vélo est une des pièces de la station"],
  "La case « à qui ? » nomme la personne que l'objet aide : l'usager. La case « sur quoi ? » nomme ce que l'objet déplace, touche ou transforme : pour la station, c'est le vélo. Pour t’autocontrôler, relis les deux questions au-dessus des ellipses : l’une désigne le bénéficiaire du service, l’autre ce qui est concerné par l’action de l’objet.",
  "Pour le vélo-cargo de Léa : à qui ? Léa ; sur quoi ? ses enfants et ses courses, qu'il transporte.",
  "Mettre dans « à qui ? » ce que l'objet accueille ou transporte.",
  ["",
   "La station accueille le vélo, mais elle ne lui rend pas service : elle rend service à l'usager, qui prend et rend ce vélo. Le vélo est ce sur quoi elle agit.",
   "« Ranger les vélos » est une phrase sur ce que fait la station, et le vélo n'est pas un but : la case du bas dit le service rendu à l'usager.",
   "Le vélo n'est pas une pièce de la station : il part avec l'usager. C'est un autre objet, en relation avec elle, et il a bien sa case."],
  "« À qui ? » nomme la personne aidée ; « sur quoi ? », ce que l'objet change.",
  img=IMG_BAC)

q("C2.1", "Fonction d'usage ou fonction technique", "« Permettre à l'usager de prendre un vélo et de le rendre en ville, à toute heure. » Pour la station, cette phrase est…",
  ["sa fonction d'usage : le service qu'elle rend à l'usager",
   "une fonction technique : ce que la station doit faire pour rendre ce service",
   "son principe technique : le moyen qu'elle emploie",
   "une contrainte : une condition qu'elle doit respecter"],
  "La fonction d'usage, c'est ce à quoi sert l'objet, pour la personne qui l'utilise. Elle s'écrit "
  "avec un verbe à l'infinitif et ne nomme aucune solution : c'est la réponse à « Dans quel but ? ».",
  "Fonction technique de la même station : « verrouiller le vélo au point d'ancrage ». Principe "
  "technique : un verrou électrique commandé par la borne.",
  "Écrire comme fonction d'usage ce que l'objet doit faire (« verrouiller le vélo »).",
  ["",
   "Une fonction technique dit ce que la station doit faire pour rendre ce service : verrouiller le vélo, reconnaître un abonné. La phrase dit le service lui-même, pour l'usager.",
   "Le principe technique est le moyen : un verrou électrique, un lecteur de carte. La phrase n'en nomme aucun, et c'est voulu.",
   "Une contrainte, comme résister à la pluie, viendra avec le diagramme pieuvre. La phrase dit pourquoi la station existe, pas ce qu'elle doit supporter."],
  "Le but de la bête à cornes est la fonction d'usage : le service rendu à l'usager.")

q("C2.1", "Les mots de référence", "Dans la bête à cornes de la station de vélos, l'usager est l'utilisateur. Et le vélo, c'est…",
  ["la matière d'œuvre : ce sur quoi la station agit",
   "un second utilisateur : la station l'accueille aussi",
   "le matériau : ce dont la station est faite",
   "la fonction : le service que rend la station"],
  "La bête à cornes a quatre mots de référence, les mêmes pour tous les objets — ils viennent de la méthode APTE "
  "(APplication aux Techniques d'Entreprise) : l'utilisateur (à qui ?), la matière d'œuvre (sur quoi ?), le produit (au "
  "centre) et la fonction (dans quel but ?). La station garde, verrouille et libère le vélo : c'est sa matière d'œuvre.",
  "Pour le vélo-cargo de Léa : utilisatrice, Léa ; matière d'œuvre, ses enfants et ses courses ; fonction, les transporter.",
  "Prendre la matière d'œuvre pour un second utilisateur, ou pour le matériau dont l'objet est fait.",
  ["",
   "La station ne rend pas service au vélo : elle rend service à l'usager, son utilisateur. Le vélo est ce sur quoi elle agit.",
   "Le matériau, c'est ce dont la station est faite (le métal de la borne) : une solution. Le vélo n'en fait pas partie, il part avec l'usager.",
   "La fonction est une phrase avec un verbe : « permettre à l'usager de prendre un vélo ». Le vélo est une chose."],
  "Utilisateur → l'usager ; matière d'œuvre → le vélo ; fonction → la fonction d'usage.")

q("C2.1", "Définition", "Un interacteur d'un objet technique, c'est…",
  ["tout ce qui, à l'extérieur, entre en relation",
   "chacune des pièces qui composent l'objet",
   "la personne qui a conçu l'objet technique",
   "le lieu précis où l'objet est installé"],
  "Le mot le dit : ce qui inter-agit. La condition décisive est d'être EXTÉRIEUR à l'objet — "
  "sinon on décrit l'objet lui-même, pas ses relations.",
  "Pour une station de vélos : l'usager, la pluie, le trottoir, le réseau informatique.",
  "Citer une pièce de l'objet (la borne, l'écran) comme si c'était un interacteur.",
  ["",
   "Une pièce est à l'intérieur de l'objet : elle en fait partie. Un interacteur est extérieur, et c'est ce qui le définit.",
   "Le concepteur est en relation avec le projet, pas avec l'objet en service. Ce sont les utilisateurs, la pluie ou le réseau qui agissent sur lui une fois installé.",
   "Le lieu est un seul interacteur parmi d'autres, et il n'en épuise pas la liste : le réseau ou l'usager ne sont pas des lieux."],
  "Un interacteur est toujours EXTÉRIEUR à l'objet.")

q("C2.1", "Les quatre familles", "Une liste complète d'interacteurs comporte…",
  ["usagers, données, autres objets, environnement",
   "uniquement les personnes qui utilisent l'objet",
   "des objets neufs, usagés et cassés",
   "des interacteurs proches, moyens et lointains"],
  "Ce sont les quatre familles nommées par le programme, et elles sont également légitimes. "
  "Aucune n'est plus « technique » que les autres, et c'est en les passant en revue une par une "
  "qu'on cesse d'oublier la moitié de la liste.",
  "Le cycliste (usager), l'identifiant de l'abonné (donnée), le vélo (autre objet), la pluie "
  "(élément de l'environnement).",
  "S'arrêter à la première famille qui vient — presque toujours les usagers.",
  ["",
   "C'est justement le réflexe qui fait manquer les trois quarts de la liste : la pluie, le réseau ou l'identifiant de l'abonné agissent sur la station sans être des personnes.",
   "L'état d'un objet (neuf, usagé, cassé) ne dit rien de sa relation avec l'objet étudié : un trottoir neuf et un trottoir usé sont tous deux le même interacteur.",
   "La distance n'est pas une famille : le serveur de la ville est lointain et pourtant décisif, la couleur du cadre est toute proche et n'est pas un interacteur."],
  "Usagers, données, autres objets, environnement : les quatre comptent.")

q("C2.1", "La famille invisible", "L'identifiant de ton abonnement, que la borne lit pour te "
  "reconnaître, est…",
  ["un interacteur de la famille « données »",
   "une pièce interne de la borne de retrait",
   "un interacteur de la famille « autres objets »",
   "un détail sans influence sur le fonctionnement"],
  "Un interacteur n'a pas besoin d'être visible ni matériel. Une information venue de l'extérieur "
  "— identifiant, état « disponible » d'un vélo, confirmation de paiement — entre dans la station et y déclenche quelque chose. Elle est extérieure, et en relation avec la station : c'est bien un interacteur.",
  "Sans l'identifiant, la borne affiche « abonnement non reconnu » et le vélo reste verrouillé : "
  "tout le reste peut fonctionner, le service n'est pas rendu.",
  "Ne compter que ce qui se voit et se touche — et manquer la famille des données.",
  ["",
   "L'identifiant n'appartient pas à la borne : il vient de ta carte ou de ton téléphone, donc de l'extérieur. Une pièce interne, elle, fait partie de l'objet.",
   "Une donnée n'est pas un objet : le téléphone est l'objet, l'identifiant qu'il transmet est la donnée. Les deux sont des interacteurs, de familles différentes.",
   "Son influence est décisive et immédiate : c'est elle qui décide si le vélo se déverrouille ou non."],
  "Les données sont des interacteurs. C'est la famille qu'on oublie le plus.",
  img=IMG_EMPRUNT)

q("C2.1", "Ce qui n'en est pas un", "Parmi ces propositions, laquelle n'est PAS un interacteur de la station ?",
  ["la couleur du cadre des vélos",
   "l'agent de maintenance",
   "la pluie",
   "le trottoir sur lequel la station est fixée"],
  "La couleur du cadre est une caractéristique du vélo. L'interacteur, c'est le vélo lui-même : sa couleur ne change rien à sa relation avec la station.",
  "Comparer : la pluie mouille la borne (relation), la couleur du cadre décrit le vélo (pas de relation avec la station).",
  "Confondre une caractéristique avec un interacteur.",
  ["",
   "L'agent de maintenance ouvre le boîtier et sort les vélos bloqués : il agit sur la station, il est donc bien un interacteur.",
   "La pluie mouille les bornes et peut les bloquer — c'est précisément la panne relevée par le service technique. Elle agit sur l'objet.",
   "La station est fixée au trottoir, et la largeur de ce trottoir limite l'espace disponible : le trottoir la porte et la contraint."],
  "Une caractéristique n'est pas un interacteur.",
  img=IMG_RELEVE)

q("C2.1", "Un interacteur non vivant", "La pluie est un interacteur de la station parce que…",
  ["elle agit sur elle : elle mouille et peut bloquer",
   "elle est citée dans le relevé du service technique",
   "tout ce qui vient du ciel compte comme interacteur",
   "elle empêche les usagers de venir jusqu'à la station"],
  "Ce qui fait l'interacteur, c'est l'ACTION exercée sur l'objet ou subie de lui — pas le fait "
  "d'être vivant, ni d'être mentionné quelque part.",
  "L'eau stagne sur le lecteur de carte : la borne cesse de lire les badges.",
  "Croire qu'un interacteur doit être quelqu'un.",
  ["",
   "Être cité dans un document ne crée pas la relation : c'est la relation qui a fait qu'on l'a cité. Sans action sur la station, la pluie n'y figurerait pas.",
   "Le critère n'est pas la provenance mais l'action exercée : le soleil vient du ciel et agit, un satellite aussi vient du ciel et n'agit pas sur cette station.",
   "Ce serait une relation avec les usagers, pas avec la station. Or c'est bien la borne, et non l'usager, qui est bloquée par l'eau."],
  "Un interacteur n'a pas besoin d'être vivant.")

q("C2.1", "Un interacteur invisible", "Le réseau informatique auquel la borne est reliée…",
  ["est un interacteur extérieur : dans ce scénario, la borne en dépend",
   "n'est pas un interacteur, car on ne le voit pas",
   "fait partie intégrante de la station elle-même",
   "ne compte que les jours où la connexion est coupée"],
  "<b>Relation.</b> Le réseau se trouve en dehors de la borne et échange des informations avec elle, via des équipements matériels.<br><b>Limite.</b> Un interacteur n’est pas défini par son caractère indispensable : même la pluie peut entrer en relation avec l’objet.",
  "Dans ce scénario connecté, une coupure empêche la délivrance du vélo.",
  "Ne recenser que ce qu'on peut toucher.",
  ["",
   "La visibilité n'est pas un critère : l'électricité non plus ne se voit pas, et personne ne doute qu'elle soit indispensable à la borne.",
   "Le réseau existe en dehors de la station et sert bien d'autres usages en ville : il n'est pas une pièce de la station, il est ce avec quoi elle dialogue.",
   "Il agit en permanence, y compris quand tout va bien — c'est justement parce qu'il fonctionne que la borne rend son service le reste du temps."],
  "Un interacteur peut être invisible.")

q("C2.1", "Le réflexe coûteux", "Le réflexe qui fait manquer la moitié de la liste, c'est…",
  ["ne citer que ce qu'on voit : personnes et objets",
   "citer beaucoup trop d'objets différents",
   "commencer la liste par la pluie et le vent",
   "faire une liste beaucoup trop longue à relire"],
  "Presque tous les élèves commencent par les humains, puis ajoutent ce qui se touche. Le remède "
  "est mécanique : passer les quatre familles en revue une par une, et se forcer à trouver deux "
  "entrées dans chacune — surtout dans celle des données, qui ne se voit pas.",
  "Une première liste typique : « l'usager, le technicien, le vélo, le smartphone ». Deux usagers, "
  "deux objets, zéro donnée, zéro élément de l'environnement.",
  "Rendre une liste où toutes les entrées sont visibles et matérielles.",
  ["",
   "Il n'y a pas d'excès à craindre de ce côté : les autres objets sont l'une des quatre familles attendues, et ils sont plutôt sous-représentés dans les listes d'élèves.",
   "L'ordre est sans importance : commencer par la pluie est même un bon moyen d'échapper au réflexe des personnes.",
   "Une liste longue n'est pas un défaut si elle est variée ; le défaut serait une liste longue qui répète dix fois la même famille."],
  "Une liste qui ne contient que du visible est une liste à moitié faite.")

q("C2.1", "Ce qui alimente", "Parmi ces interacteurs, lequel apporte de l'énergie à la station ?",
  ["le réseau électrique de la ville",
   "le vandalisme et les dégradations",
   "la largeur du trottoir disponible",
   "le riverain qui passe devant la station"],
  "Trois questions font sortir les interacteurs oubliés : qu'est-ce qui alimente l'objet, "
  "qu'est-ce qui le menace, qu'est-ce qui le contraint ?",
  "Sans courant, ni écran, ni lecteur, ni verrou électrique.",
  "Oublier l'énergie et le réseau, parce qu'ils ne se voient pas.",
  ["",
   "Le vandalisme est une action qui menace la station, pas une source d’énergie. On peut identifier les personnes ou les éléments extérieurs concernés.",
   "La largeur du trottoir contraint l'implantation : elle limite ce qu'on peut installer, sans rien fournir à la station.",
   "Le riverain subit la présence de la station et peut s'en plaindre ; il ne lui fournit ni énergie ni information."],
  "Trois questions à se poser : qu'est-ce qui alimente, menace, contraint ?")

q("C2.1", "Ce qui contraint", "La règle municipale qui impose de laisser 1,40 m de passage sur le trottoir…",
  ["n'est pas un interacteur mais une EXIGENCE",
   "est un interacteur : elle limite l'emprise au sol",
   "concerne la mairie, et non pas la station",
   "ne compte que si un piéton vient se plaindre"],
  "Un interacteur ÉCHANGE quelque chose avec l'objet : de la matière, de l'énergie, de "
  "l'information. La pluie mouille, l'usager appuie, le réseau transmet. Une règle, une norme, un "
  "label n'échangent rien : ils IMPOSENT une condition à respecter. On les appelle des exigences, "
  "et le programme les fait venir des normes, d'un cahier des charges, des labels et des "
  "certifications. Elles sont décisives — mais elles ne sont pas de la même nature.",
  "Trottoir de 2 m, passage obligatoire de 1,40 m : il reste 60 cm pour la station. La règle a "
  "bien changé la station, sans jamais rien lui échanger.",
  "Ranger les règles et les normes parmi les interacteurs parce qu'elles « agissent » au sens "
  "courant du mot. Agir sur le CONCEPTEUR n'est pas interagir avec l'OBJET.",
  ["",
   "Elle a bien un effet — mais par l'intermédiaire du concepteur, qui la lit et en tient compte. Le trottoir, lui, est un interacteur : la station y est fixée et échange avec lui un appui.",
   "La mairie l'écrit, et c'est la station qui en porte la trace : le concepteur a dû dimensionner son mobilier pour la respecter. Elle la concerne donc directement, comme exigence.",
   "Elle s'applique en permanence, plainte ou pas — c'est même son intérêt : elle protège le passage avant qu'un conflit n'apparaisse."],
  "Un interacteur échange. Une exigence impose. Les deux comptent, ce ne sont pas les mêmes.")
q("C2.1", "Extérieur ou intérieur", "La batterie interne qui garde l'heure de la borne est…",
  ["un composant de la station, donc pas un interacteur",
   "un interacteur, car elle fournit de l'énergie",
   "un interacteur, car on peut la changer",
   "ni l'un ni l'autre : elle est trop petite pour compter"],
  "Le critère ne change jamais : dedans ou dehors ? La batterie interne est livrée avec la borne, "
  "elle en fait partie. Le réseau électrique de la ville, lui, est dehors.",
  "Batterie interne : composant. Prise d'alimentation de la ville : interacteur.",
  "Croire que tout ce qui fournit de l'énergie est un interacteur.",
  ["",
   "Fournir de l'énergie ne suffit pas : encore faut-il venir de l'extérieur. Le moteur d'une voiture fournit l'énergie et n'est pas un interacteur de la voiture.",
   "Presque toutes les pièces d'un objet sont remplaçables ; la démontabilité ne fait pas passer un composant à l'extérieur.",
   "La taille n'entre jamais dans le critère : une puce minuscule reliée au réseau serait, elle, en relation avec l'extérieur."],
  "Le seul critère : dedans ou dehors ?")

q("C2.1", "Changer de lieu", "Installer la même station en Martinique plutôt qu'à Shenzhen…",
  ["change la liste : certains vont, d'autres viennent",
   "ne change rien du tout : c'est le même objet",
   "ne change que le nombre d'usagers concernés",
   "supprime les interacteurs de l'environnement"],
  "L'objet est le même, mais l'environnement ne l'est pas — et c'est l'environnement qui fait la "
  "liste. C'est pourquoi un objet bien conçu ici peut échouer ailleurs.",
  "À Sainte-Luce, il faut compter avec l'air salin, les très fortes pluies et le cyclone.",
  "Recopier une liste d'interacteurs d'un lieu à l'autre.",
  ["",
   "L'objet est identique, mais un interacteur n'appartient pas à l'objet : il appartient à la relation, et la relation change avec le lieu.",
   "Ce serait ne voir que la famille des usagers. L'environnement change tout autant : le climat, l'air marin.",
   "C'est l'inverse : au bord de la mer, il faut compter avec l'air salin et le cyclone, que la station n'avait pas prévus."],
  "Changer de lieu, c'est changer d'interacteurs.")

q("C2.1", "Un interacteur martiniquais", "Le cyclone, pour une station installée à Sainte-Luce, est…",
  ["un interacteur à part entière, distinct de la pluie",
   "exactement la même chose qu'une pluie intense",
   "un événement bien trop rare pour être recensé",
   "un interacteur pour les bâtiments seulement"],
  "Un cyclone ajoute le vent violent et les projectiles : ce n'est pas une pluie en plus fort. Il "
  "impose des réponses techniques propres — arrimer, démonter, protéger.",
  "Une borne qui résiste à l'averse peut être arrachée par une rafale.",
  "Traiter le cyclone comme un cas extrême de pluie.",
  ["",
   "L'eau n'est qu'une partie du phénomène : le vent et les objets qu'il transporte causent des dégâts qu'aucune inclinaison de borne ne prévient.",
   "La rareté n'est pas un critère de recensement : un interacteur rare mais destructeur est justement celui qu'il faut prévoir dès la conception.",
   "Tout mobilier urbain est concerné : abribus, panneaux et stations sont précisément ce que le vent emporte en premier."],
  "Le cyclone n'est pas une pluie forte : c'est un interacteur à part.")

q("C2.1", "Le sel marin", "En bord de mer, l'air salin est un interacteur parce qu'il…",
  ["attaque les métaux de la station et accélère la corrosion",
   "rend l'air plus lourd à respirer pour les usagers",
   "modifie la couleur des vélos avec le temps",
   "n'agit que sur les bateaux"],
  "<b>Effet possible.</b> Les sels et l’humidité peuvent accélérer la corrosion de certains métaux.<br><b>À vérifier.</b> Le rythme dépend du matériau, du traitement de surface et de l’exposition.",
  "Comparer l’état de pièces de même matériau, protégées et non protégées, dans des conditions précisées.",
  "Choisir des matériaux sans regarder où l'objet sera installé.",
  ["",
   "L'effet sur les personnes ne concerne pas la relation avec la station : ce qui compte ici, c'est ce que le sel fait au métal de la borne.",
   "Une variation d’aspect peut signaler une dégradation, mais elle ne permet pas à elle seule de juger la tenue mécanique.",
   "Du sel peut être transporté par l’air sur le littoral : les objets exposés peuvent aussi être concernés."],
  "L'air salin transforme l'objet sans que personne n'y touche.")

q("C2.1", "Le geste de recensement", "Pour ne rien oublier en recensant, la bonne méthode est…",
  ["de tourner autour de l'objet, famille par famille",
   "de citer ce qui vient spontanément à l'esprit",
   "de recopier la liste d'un objet voisin",
   "de commencer par ce qui coûte le plus cher"],
  "Le recensement est un balayage méthodique, pas un souvenir. Passer les quatre familles en "
  "revue évite l'angle mort du visible : les usagers et les objets viennent seuls, les données et "
  "l'environnement se cherchent.",
  "Qui s'en sert ? Quelles informations entrent et sortent ? Avec quels autres objets ? Et que "
  "lui fait le lieu où elle est posée ?",
  "Se fier à sa mémoire plutôt qu'à une méthode.",
  ["",
   "Ce qui vient spontanément, ce sont les personnes : c'est exactement la source de l'oubli qu'on cherche à corriger.",
   "Deux objets voisins n'ont pas les mêmes relations : un abribus et une station de vélos partagent le trottoir et la pluie, mais pas le réseau d'identification.",
   "Le coût est un critère d'évaluation, qui vient plus tard ; pendant le recensement, un interacteur gratuit comme la pluie peut être le plus décisif."],
  "Le recensement est un balayage, pas un souvenir.")

q("C2.1", "À quoi ça sert", "Recenser les interacteurs sert d'abord à…",
  ["comprendre sa forme, et ce qui peut le mettre en défaut",
   "compter combien de personnes utilisent l'objet",
   "estimer le prix de fabrication de l'objet",
   "décider quelle marque il faudra acheter"],
  "La panne de la station de Shenzhen n'était dans aucun appareil : elle était dans une relation "
  "mal anticipée avec la pluie. Recenser, c'est prévoir ces défauts-là.",
  "Bornes bloquées par l'eau : rien n'est cassé, un interacteur a été oublié.",
  "Croire qu'un objet ne tombe en panne que si une pièce casse.",
  ["",
   "Le nombre d'usagers est une donnée de fréquentation ; elle n'explique ni la forme de la borne ni la panne observée.",
   "Le coût de fabrication dépend des matériaux et des procédés, qu'on choisit APRÈS avoir compris à quoi l'objet devra faire face.",
   "Choisir une marque suppose qu'on a déjà défini ce que l'objet doit affronter — c'est justement ce que le recensement établit."],
  "Un objet peut tomber en panne sans qu'aucune pièce ne casse.")

# ═══════════════════════ C2.2 — les choix de conception (15) ═══════════════════════

q("C2.2", "Lire un objet", "Repérer un choix de conception, c'est…",
  ["comprendre quelle décision explique une forme",
   "juger si l'objet est beau ou s'il est laid",
   "démonter l'objet pour en voir l'intérieur",
   "mesurer les dimensions exactes de l'objet"],
  "Chaque détail d'un objet a été décidé par quelqu'un, pour une raison. Lire l'objet, c'est "
  "remonter de la forme à la raison.",
  "La borne est inclinée : quelqu'un a décidé qu'elle ne serait pas plate, et on peut dire pourquoi.",
  "Décrire la forme sans jamais l'expliquer.",
  ["",
   "Le jugement esthétique est une opinion personnelle ; le choix de conception est une décision qu'on peut retrouver et justifier, même si l'objet nous déplaît.",
   "Le démontage renseigne sur la structure interne, mais la plupart des choix se lisent sur la forme extérieure, sans rien ouvrir.",
   "Une mesure donne un nombre ; encore faut-il dire pourquoi ce nombre-là plutôt qu'un autre — et c'est cette explication qui est le choix."],
  "Chaque forme est une décision.")

q("C2.2", "La question qui ouvre", "La question qui permet de repérer un choix de conception est…",
  ["pourquoi pas autrement ?",
   "combien ça coûte ?",
   "qui l'a fabriqué ?",
   "depuis quand ça existe ?"],
  "Tant qu'on n'a pas imaginé l'autre solution possible, on ne voit pas qu'il y a eu décision. "
  "La question fait apparaître l'alternative écartée.",
  "Pourquoi inclinée et pas plate ? Parce que plate, l'eau stagnerait.",
  "Regarder un détail sans se demander ce qu'il aurait pu être à la place.",
  ["",
   "Le prix intervient dans l'arbitrage final, mais il ne fait pas voir l'alternative : deux formes différentes peuvent coûter exactement le même prix.",
   "Le nom du fabricant ne dit rien de la raison d'une forme ; deux fabricants différents peuvent avoir pris la même décision pour la même raison.",
   "L'ancienneté renseigne sur l'histoire de l'objet, pas sur la raison d'un détail : une forme récente peut répondre à une contrainte très ancienne."],
  "« Pourquoi pas autrement ? » fait apparaître la décision.")

q("C2.2", "Trois domaines", "Les trois domaines de choix nommés par le programme pour ce code sont…",
  ["l'ergonomie, la sécurité et le développement durable",
   "l'ergonomie, la sécurité et l'esthétique",
   "l'électricité, la mécanique et l'informatique",
   "la fabrication, la vente et le recyclage"],
  "Trois domaines, trois questions différentes : l'objet s'adapte-t-il au corps ? protège-t-il ? "
  "et que pèse-t-il en matière, en énergie et en durée de vie ?",
  "Ancrage à 90 cm : ergonomie. Arêtes arrondies : sécurité. Pièces remplaçables : développement durable.",
  "Ranger tout choix inexpliqué dans « l'esthétique ».",
  ["",
   "L'esthétique est une vraie question de conception — l'apparence et l'intégration dans le lieu comptent — mais elle n'est pas l'un des trois domaines que le programme nomme pour ce code : c'est le développement durable qui y figure.",
   "Ce sont des familles de technologies, c'est-à-dire des MOYENS ; les trois domaines désignent au contraire les raisons pour lesquelles on emploie ces moyens.",
   "Ce sont des étapes du cycle de vie de l'objet, qui décrivent quand les choix produisent leurs effets, non ce sur quoi ils portent."],
  "Ergonomie, sécurité, développement durable.")

q("C2.2", "L'ergonomie", "L'ergonomie concerne…",
  ["l'adaptation de l'objet au corps et aux gestes",
   "la protection contre les accidents d'usage",
   "l'apparence et l'intégration dans le lieu",
   "la durée de vie de l'objet une fois installé"],
  "L'ergonomie part du corps humain : hauteurs, efforts, portées, positions. Un objet ergonomique "
  "se manipule sans se contorsionner ni forcer.",
  "L'ancrage à 90 cm est la hauteur où l'on pousse un vélo sans se baisser.",
  "Confondre ergonomie et confort décoratif.",
  ["",
   "C'est la définition de la sécurité. Les deux se rejoignent parfois — un geste plus naturel est aussi moins risqué — mais protéger d'un accident n'est pas s'adapter au corps.",
   "C'est la définition de l'esthétique. Une poignée peut être très élégante et rester épuisante à manœuvrer.",
   "La durée de vie relève de la solidité des matériaux et de l'entretien ; un objet peut durer trente ans et rester pénible à utiliser."],
  "L'ergonomie part du corps et des gestes.")

q("C2.2", "La sécurité", "Les arêtes arrondies de la station relèvent surtout de…",
  ["la sécurité : on se blesse moins",
   "l'ergonomie du poste de retrait",
   "l'économie de matière à la fabrication",
   "la résistance au vent et aux intempéries"],
  "Le domaine se lit à ce que le choix ÉVITE. Ici, il évite une blessure : c'est la sécurité.",
  "Un enfant qui court et heurte l'angle d'une borne.",
  "Attribuer à l'esthétique un choix qui évite une blessure.",
  ["",
   "L'arrondi est plus agréable en main, mais ce n'est pas ce qui a motivé la décision : on arrondit d'abord parce qu'un angle vif coupe.",
   "Arrondir un angle ne fait pas gagner de matière de façon significative, et cela demande souvent une opération de fabrication supplémentaire.",
   "L'effet aérodynamique d'un arrondi de quelques millimètres est négligeable sur un mobilier fixe de cette taille."],
  "Le domaine se lit à ce que le choix évite.",
  img=IMG_CINQ)

q("C2.2", "Retrouver l'interacteur", "La borne est inclinée vers le bas plutôt que plate. Ce choix répond à…",
  ["la pluie : l'eau s'écoule au lieu de stagner",
   "l'usager, qui voit nettement mieux l'écran",
   "l'agent de maintenance, qui ouvre plus facilement",
   "l'esthétique : la borne est plus jolie ainsi"],
  "Derrière chaque choix, on peut nommer l'interacteur visé. Ici, la pluie, un élément de l'environnement — et c'est précisément l'interacteur qui a été mal anticipé dans le relevé de panne. L’inclinaison est ici un choix destiné à l’écoulement. Pour vérifier son effet réel, il faudrait comparer les deux formes dans les mêmes conditions d’arrosage simulé, sans prétendre certifier la station.",
  "Bornes bloquées par la pluie : l'inclinaison existait, elle était insuffisante.",
  "Chercher un humain derrière chaque choix.",
  ["",
   "La lisibilité est un effet secondaire agréable, mais une inclinaison choisie pour la lecture serait orientée vers le visage, donc vers le haut, pas vers le bas.",
   "L'ouverture du boîtier dépend de la visserie et de l'accès, pas de la pente de la face avant.",
   "L'apparence n'explique pas une pente orientée vers le sol : c'est le sens de l'écoulement de l'eau qui la commande."],
  "Derrière un choix, on peut toujours nommer l'interacteur visé.",
  img=IMG_CINQ)

q("C2.2", "Un choix pour la maintenance", "Le boîtier qui s'ouvre avec une vis unique répond à…",
  ["l'agent de maintenance, qui intervient vite",
   "l'usager, qui peut réparer lui-même la borne",
   "la pluie, qui entre beaucoup moins",
   "l'esthétique générale du boîtier"],
  "L'ergonomie ne concerne pas que l'utilisateur final : celui qui répare a lui aussi un corps, "
  "des gestes et un temps compté.",
  "Vingt minutes pour sortir un vélo : c'était le troisième symptôme du relevé.",
  "Oublier que la maintenance est un usage à part entière.",
  ["",
   "Le boîtier reste verrouillé pour le public : rendre la réparation accessible à tous ouvrirait la porte au vandalisme et aux erreurs de manipulation.",
   "Une vis unique n'améliore pas l'étanchéité : c'est même le contraire, moins de points de serrage rendent le joint moins régulièrement plaqué.",
   "Le nombre de vis se voit à peine, et une façade sans vis apparente serait plus soignée : l'apparence n'a pas dicté ce choix."],
  "Celui qui répare est un utilisateur, lui aussi.")

q("C2.2", "Deux domaines à la fois", "Un même choix peut-il servir deux domaines à la fois ?",
  ["oui : une poignée large se saisit bien et blesse moins",
   "non : chaque choix ne répond qu'à un domaine",
   "oui : un angle arrondi est plus sûr, et plus joli",
   "non, sauf en cas d'erreur de conception"],
  "Les domaines se recoupent souvent. L'exercice consiste alors à dire lequel DOMINE, et pourquoi.",
  "Une vis unique : l'agent répare plus vite (ergonomie) et l'objet dure plus longtemps (développement durable).",
  "Chercher à tout prix une seule étiquette par choix.",
  ["",
   "Rien n'oblige une forme à ne produire qu'un effet : une même poignée peut simultanément faciliter la prise et protéger la main.",
   "Plus joli, c'est l'esthétique : une vraie question de conception, mais pas l'un des trois domaines de ce code.",
   "Servir deux domaines est un signe de bonne conception, pas d'erreur : c'est un choix qui rend deux services pour le prix d'un."],
  "Quand deux domaines se recoupent, dis lequel domine.")

q("C2.2", "Le coût d'un choix", "Un boîtier soudé plutôt que vissé…",
  ["peut mieux résister à certaines dégradations, mais compliquer la maintenance",
   "est un meilleur choix dans absolument tous les cas",
   "ne change rien pour ceux qui l'utilisent",
   "coûte forcément plus cher à fabriquer"],
  "<b>Compromis envisagé.</b> Une fermeture soudée peut rendre un accès plus difficile, mais aussi compliquer une réparation.<br><b>Preuve manquante.</b> La résistance et la réparabilité dépendent de la conception ; elles se comparent avec des critères et des essais adaptés.",
  "Un capot soudé non démontable peut demander une intervention plus lourde qu’un capot accessible.",
  "Évaluer un choix sur un seul critère.",
  ["",
   "Aucun choix n'est meilleur partout : les bénéfices et limites dépendent des conditions et de la conception.",
   "L'agent de maintenance, lui, le sent immédiatement — et l'usager aussi, le jour où la borne reste hors service en attendant une intervention lourde.",
   "Le coût de fabrication dépend des procédés, des matériaux et de la série ; il faut aussi considérer le coût d'entretien."],
  "Un choix technique déplace le problème ailleurs.")

q("C2.2", "Deux réponses au même problème", "Une autre station abrite ses bornes sous un auvent au lieu de les incliner. Cela montre que…",
  ["un même problème admet plusieurs réponses",
   "l'une des deux stations est forcément une erreur",
   "les deux équipes ne se sont pas concertées",
   "le problème de la pluie n'était pas important"],
  "Auvent et inclinaison répondent au même interacteur : la pluie. Ce sont deux solutions "
  "légitimes, qui ne coûtent pas la même chose aux mêmes endroits.",
  "L'auvent protège mieux mais occupe de la place et prend le vent.",
  "Croire qu'un problème technique a une seule bonne réponse.",
  ["",
   "Les deux réponses traitent le même interacteur ; ce qui les sépare, ce sont leurs conséquences — encombrement d'un côté, protection partielle de l'autre.",
   "La concertation n'est pas en cause : deux équipes parfaitement informées peuvent trancher différemment selon la place disponible et le budget d'entretien.",
   "C'est l'inverse : si deux équipes ont dépensé pour s'en protéger, chacune à sa manière, c'est bien que le problème comptait."],
  "Un même problème admet plusieurs réponses techniques.",
  img=IMG_AB)

q("C2.2", "Un gain payé ailleurs", "Ancrer les vélos au sol plutôt qu'à 90 cm…",
  ["gagne de la place, et se paie en ergonomie",
   "est meilleur sur absolument tous les points",
   "est simplement un peu moins sûr à l'usage",
   "ne change rien du tout pour l'usager"],
  "Nommer le gain ET le prix : c'est ce qui distingue une comparaison d'un avis.",
  "Trottoir étroit : on gagne la place, on la paie sur le dos des usagers.",
  "Ne dire que ce que le choix apporte.",
  ["",
   "Aucun choix n'est meilleur partout : celui-ci gagne en encombrement et perd en confort d'usage, ce qui pèse lourd pour les personnes âgées ou chargées.",
   "La sécurité n'est pas ce qui change ici : un ancrage au sol peut être parfaitement sûr, c'est le geste de l'usager qui devient pénible.",
   "Se baisser à chaque prise et à chaque retour est un changement très concret, répété plusieurs fois par jour."],
  "Nomme le gain ET le prix.",
  img=IMG_AB)

q("C2.2", "Justifier, pas décrire", "Laquelle de ces phrases explique vraiment un choix de conception ?",
  ["« La borne est inclinée pour que l'eau s'écoule. »",
   "« La borne est inclinée vers le bas, côté rue. »",
   "« La borne est inclinée, c'est plus moderne. »",
   "« La borne est inclinée d'environ quinze degrés. »"],
  "Expliquer, c'est relier la forme à un interacteur et à un effet recherché. Sans ce lien, on "
  "décrit — même avec précision.",
  "Comparer : « c'est incliné » (constat) et « incliné POUR que l'eau s'écoule » (explication).",
  "Rendre une description en croyant avoir expliqué.",
  ["",
   "C'est un constat exact et complet, mais il s'arrête à la forme : il ne dit ni à qui ni à quoi cette forme répond.",
   "« Moderne » est une impression d'époque, pas une raison technique : elle n'indique aucun interacteur et ne pourrait pas guider une nouvelle conception.",
   "La mesure ajoute de la précision au constat sans ajouter de raison : quinze degrés plutôt que cinq, il faudrait encore dire pourquoi."],
  "Expliquer, c'est relier la forme à un interacteur.")

q("C2.2", "Le développement durable comme domaine", "Les pièces de la borne se remplacent une par une plutôt que de former un bloc soudé. Ce choix relève du développement durable parce que…",
  ["un objet réparable peut durer davantage et éviter de remplacer tout l’objet",
   "les pièces sont faites de matériaux naturels",
   "le recyclage en fin de vie sera plus facile",
   "cela rend la borne plus agréable à regarder"],
  "<b>Intention.</b> Remplacer une seule pièce peut réduire les ressources mobilisées par la réparation.<br><b>Condition.</b> Le bénéfice dépend de la durée réelle, des pièces disponibles et des ressources employées. Un objet réparable n’est pas automatiquement durable.",
  "Si une pièce seule est en panne et remplaçable, on peut réparer plutôt que remplacer toute la borne.",
  "Croire que le développement durable ne concerne que le tri et le recyclage.",
  ["",
   "La nature du matériau n'est pas le critère : une pièce en plastique remplaçable évite plus de gaspillage qu'une pièce en bois soudée à tout le reste.",
   "La possibilité de démontage peut aussi aider au recyclage, mais le mécanisme demandé ici est la prolongation de la durée d’usage.",
   "L'apparence ne change pas selon que les pièces sont vissées ou soudées, et de toute façon l'esthétique n'est pas l'un des trois domaines de ce code."],
  "Développement durable : la matière, l'énergie, la durée de vie — dès la conception.")

q("C2.2", "Transposer", "Pour installer cette station à Sainte-Luce, il faudrait d'abord revoir…",
  ["les matériaux, à cause de l'air salin",
   "la couleur des bornes, à accorder au paysage",
   "le nombre de vélos, plus faible qu'en Chine",
   "rien du tout : l'objet a déjà fait ses preuves"],
  "On repart des interacteurs qui changent, et on remonte aux choix qu'ils remettent en cause. "
  "L'ordre compte : d'abord ce qui détruit l'objet, ensuite ce qui l'améliore.",
  "Une visserie en acier ordinaire ne passe pas deux saisons près du rivage.",
  "Transposer un objet sans réexaminer ses interacteurs.",
  ["",
   "La couleur est un ajustement d'intégration, réel mais secondaire : une borne bien assortie qui rouille en six mois reste une borne hors service.",
   "Le dimensionnement de l'offre est une question de service, pas de conception de la borne : il ne change ni les matériaux ni les formes.",
   "Avoir fait ses preuves à Shenzhen ne prouve rien pour Sainte-Luce, parce que la station n'avait prévu ni l'air salin, ni les très fortes pluies, ni le cyclone."],
  "On transpose en repartant des interacteurs qui changent.")

# 21/11/2026 (décision de Pascal) : « L'an prochain, on apprendra en plus à… » interrogeait le programme ;
# celle-ci fait expliquer un choix de conception sur un objet que la séquence n'a pas étudié.
q("C2.2", "Expliquer sur un autre objet",
  "Sur une poubelle de rue, l'ouverture est à hauteur de main, pas au ras du sol. Quelle phrase explique ce choix ?",
  ["« On jette sans se baisser : c'est de l'ergonomie. »",
   "« L'ouverture est ronde, avec un bord gris. »",
   "« Elle résiste aux coups de pied : c'est de la sécurité. »",
   "« Elle se vide moins souvent : c'est durable. »"],
  "Expliquer un choix, c'est dire à quoi il répond. Une ouverture à hauteur de main s'adapte au corps et au geste de celui qui jette : c'est le domaine de l'ergonomie. Le regard appris sur la station de vélos vaut pour n'importe quel objet.",
  "Même question sur un banc : « pourquoi un dossier incliné ? » — pour que le dos se repose.",
  "Décrire la forme (« elle est ronde »), ou citer un domaine sans le relier à la hauteur de l'ouverture.",
  ["",
   "Cette phrase décrit ce qu'on voit, elle ne dit pas pourquoi l'ouverture est à cette hauteur. Cherche la phrase qui répond à « pourquoi pas autrement ? ».",
   "Résister aux chocs explique peut-être l'épaisseur de la tôle, pas la hauteur de l'ouverture. Relis ce que la question fait expliquer.",
   "Rien ne relie la hauteur de l'ouverture au nombre de vidages. Demande-toi qui se sert de cette ouverture, et avec quel geste."],
  "Expliquer un choix de conception : dire à quoi il répond, et dans quel domaine — sur n'importe quel objet.")

assert len(Q) == 34, len(Q)
assert sum(1 for x in Q if x["c"] == "C2.1") == 19
assert sum(1 for x in Q if "img" in x) == 7   # 5 → 8 le 17/11/2026 ; 8 → 7 le 21/12/2026 (images qui donnaient la réponse)
