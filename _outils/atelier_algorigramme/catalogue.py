"""Situations du site : les libellés, les branchements et les essais gouvernent le dessin et l'exécution."""
from dataclasses import dataclass, field  # Rassembler les éléments d'une activité.

@dataclass
class Atelier:
    titre: str  # Objet ou situation de la séance.
    mission: str  # Besoin observable.
    noeuds: dict = field(default_factory=dict)  # Une forme par étape.
    etiquettes: dict = field(default_factory=dict)  # Texte et opération de chaque étiquette.
    essais: list = field(default_factory=list)  # Entrées et sorties attendues pour chaque cas.
    boucle: str = ""  # Lecture à retrouver pour terminer un tour de surveillance.
    def etiquette(self, cle, texte, operation=None):  # Définir la sémantique indépendamment de la couleur.
        self.etiquettes[cle] = [texte, operation]  # Enregistrer l'instruction.
    def bloc(self, cle, forme, texte, suite=None, choix=None):  # Le choix initial reste vide.
        self.noeuds[cle] = dict(forme=forme, texte=texte, suite=suite, choix=choix or [])  # Décrire le graphe orienté.
    def cas(self, titre, entree, *sorties):  # Chaque essai contient une trace attendue écrite séparément du graphe.
        self.essais.append(dict(titre=titre, entree=entree, sorties=list(sorties)))  # Conserver les cas limites.

CAT = {}  # Catalogue des supports réellement travaillés.
def nouveau(cle, titre, mission):  # Commencer une situation.
    a = CAT[cle] = Atelier(titre, mission)  # Une configuration par fonctionnement.
    return a  # Renvoyer le document.
def commande(a, cle, texte):  # Une commande observable est ajoutée au journal de l'actionneur.
    a.etiquette(cle, texte, ["sortie", cle])  # Le moteur suit l'étiquette posée.
def depart(a, suivant):  # Le départ est un terminal.
    a.bloc("start", "oval", "Début", suivant)  # Une seule sortie.
def decision(a, cle, libelle, oui, non, choix=()):  # Distinguer effectivement les deux sorties.
    a.bloc(cle, "diamond", libelle, [oui, non], list(choix))  # Oui et Non sont portés par les arcs.
def action(a, cle, libelle, suivant, choix=()):  # Placer une commande dans un rectangle.
    a.bloc(cle, "box", libelle, suivant, list(choix))  # Le lien suivant peut être un retour de boucle.
def fin(a):  # Une procédure ponctuelle a un point d'arrêt.
    a.bloc("fin", "oval", "Fin")  # Aucun arc sortant.
def surveillance(cle,titre,mission,lecture,tests,resultats,chemins,cas,attente=None):  # Construire une cascade et son retour.
    a=nouveau(cle,titre,mission)  # Déclarer le problème.
    depart(a,"lire")  # Entrer une fois par le début.
    a.boucle="lire"  # La nouvelle lecture clôt le tour d'essai.
    a.bloc("lire","parallelogram",lecture,"t0")  # Acquisition.
    for k,label in resultats.items(): commande(a,k,label)  # Définir les effets observables.
    for i,(defs,oui,non) in enumerate(tests):  # Une ou plusieurs questions successives.
        for k,(label,op) in defs.items(): a.etiquette(k,label,op)  # Choix réel du comparateur.
        decision(a,"t"+str(i),next(iter(defs)),oui,non,defs.keys() if len(defs)>1 else [])  # Les tests donnés sont lisibles.
    for id_,k in chemins.items(): action(a,id_,k,"pause" if attente else "lire",resultats.keys())  # Placer les commandes dans leur branche.
    if attente: action(a,"pause",attente,"lire")  # Temporiser avant la lecture suivante.
    for nom,entree,k in cas:a.cas(nom,entree,k)  # Essais indépendants des choix effectués.
    return a  # Fournir le graphe à l'outil de pose.

a=nouveau("couloir","La minuterie du couloir","La lampe s’allume, reste allumée dix secondes, puis s’éteint.")  # Phase 1 ponctuelle.
seq={"on":"Allumer la lampe","att":"Attendre 10 s","off":"Éteindre la lampe"}  # Trois gestes que l'on peut inverser.
for k,v in seq.items():commande(a,k,v)  # Leur ordre est observable.
depart(a,"a"); action(a,"a","on","b",seq); action(a,"b","att","c",seq); action(a,"c","off","fin",seq); fin(a)  # Séquence sans losange.
a.cas("Déclencher la minuterie",{},"on","att","off")  # La temporisation simulée figure dans la trace.
lampe={"on":"Allumer la lampe","off":"Éteindre la lampe"}  # Commandes communes à la domotique.
nuit={"nuit":("Moins de 50 lux ?",["<","lux",50]),"inclus":("Au plus 50 lux ?",["<=","lux",50]),"jour":("Plus de 50 lux ?",[">","lux",50])}  # Trois tests réellement différents.
surveillance("lumiere","La lampe du hall","La lampe s’allume strictement en dessous de 50 lux. À 50 lux et au-dessus, elle s’éteint. La mesure reprend chaque seconde.","Lire la luminosité",[(nuit,"oui","non")],lampe,{"oui":"on","non":"off"},[(f"{x} lux",{"lux":x},"on" if x<50 else "off") for x in [49,50,51]],"Attendre 1 s")  # Phase 2 de référence.
presence={"pres":("Présence détectée ?",["val","p"]),"abs":("Hall vide ?",["non",["val","p"]])}  # Deux prédicats possibles.
surveillance("presence","Le hall avec détecteur","Sous 50 lux, la lampe s’allume si une personne est présente. Dans les autres cas, elle s’éteint.","Lire lumière et présence",[(nuit,"t1","non"),(presence,"oui","non")],lampe,{"oui":"on","non":"off"},[(f"{x} lux · "+("présence" if p else "hall vide"),{"lux":x,"p":p},"on" if x<50 and p else "off") for x in [49,50,51] for p in [False,True]],"Attendre 1 s")  # Phase 3 avec deux losanges.
surveillance("casier","L’indicateur de rangement","Un sac occupe la place : le voyant devient rouge. Une place libre est signalée en vert.","Lire le capteur du casier",[({"oc":("Place occupée ?",["val","p"]),"vide":("Place libre ?",["non",["val","p"]])},"oui","non")],{"r":"Allumer en rouge","v":"Allumer en vert"},{"oui":"r","non":"v"},[("Sac posé",{"p":True},"r"),("Place libre",{"p":False},"v")])  # 5e C7.
surveillance("confort","La salle de classe","Le voyant de surchauffe s’allume seulement si la température dépasse 28 °C.","Mesurer la température",[({"chaud":("T > 28 °C ?",[">","T",28]),"lim":("T ≥ 28 °C ?",[">=","T",28])},"oui","non")],{"on":"Allumer le voyant","off":"Éteindre le voyant"},{"oui":"on","non":"off"},[(f"{x} °C",{"T":x},"on" if x>28 else "off") for x in [27,28,29]])  # 3e C7.
surveillance("lampadaire","Le lampadaire","À partir de 30 lux, éteindre. Sous 30 lux, éclairer à pleine puissance pendant 5 s au passage d’une personne, sinon rester en veille à 30 %.","Lire lumière et passage",[({"nuit":("Moins de 30 lux ?",["<","lux",30]),"lim":("Au plus 30 lux ?",["<=","lux",30])},"t1","jour"),(presence,"pass","vide")],{"off":"Éteindre","fort":"Pleine puissance 5 s","veille":"Veille à 30 %"},{"pass":"fort","vide":"veille","jour":"off"},[(f"{x} lux · "+("passage" if p else "personne"),{"p":p,"lux":x},"off" if x>=30 else "fort" if p else "veille") for x in [29,30,31] for p in [False,True]])  # 5e C6.
pompe={"on":"Démarrer la pompe","off":"Arrêter la pompe"}  # Actionneurs du jardin.
horaire=["et",[">=","h",6],["<=","h",10]]  # Fenêtre du programme, 6 h comprise et 10 h incluse.
surveillance("arrosage","Le jardin connecté","Arroser si l’humidité est inférieure à 40 % et si l’heure est comprise entre 6 h incluse et 10 h incluse. Sinon arrêter la pompe.","Lire humidité et heure",[({"et":("Sec ET bon horaire ?",["et",["<","H",40],horaire]),"ou":("Sec OU bon horaire ?",["ou",["<","H",40],horaire])},"oui","non")],pompe,{"oui":"on","non":"off"},[(f"{x} % · {h} h",{"H":x,"h":h},"on" if x<40 and 6<=h<=10 else "off") for x,h in [(39,5),(39,6),(40,7),(41,7),(39,9),(39,10),(39,11)]])  # 4e C9.
horaire2=["ou",["<","h",8],[">","h",17]]  # Plages du jardin à deux seuils.
surveillance("hysteresis","La pompe à deux seuils","Sous 35 %, démarrer avant 8 h ou après 17 h. Au-dessus de 45 %, arrêter. Dans les autres cas, conserver l’état précédent.","Lire humidité et heure",[({"bas":("Sec ET bon horaire ?",["et",["<","H",35],horaire2]),"seul":("Humidité < 35 % ?",["<","H",35])},"dem","t1"),({"haut":("Humidité > 45 % ?",[">","H",45]),"lim":("Humidité ≥ 45 % ?",[">=","H",45])},"arr","garde")],dict(**pompe,garde="Garder l’état"),{"dem":"on","arr":"off","garde":"garde"},[(f"{x} % · {h} h · pompe en marche",{"H":x,"h":h},"on" if x<35 and (h<8 or h>17) else "off" if x>45 else "garde") for x,h in [(34,7),(34,8),(34,17),(34,18),(35,7),(36,7),(44,7),(45,7),(46,7)]])  # 4e C6.
seuils=[178,118,63]  # Seuils du modèle pédagogique de la station en km/h.
niveaux={"maj":"Ouragan majeur","our":"Ouragan","temp":"Tempête tropicale","veille":"Veille"}  # États de l'afficheur du modèle.
tests=[({f"ge{x}":(f"Vent ≥ {x} km/h ?",[">=","v",x]),f"gt{x}":(f"Vent > {x} km/h ?",[">","v",x])},cible,suivant) for x,cible,suivant in zip(seuils,["majeur","ouragan","tempete"],["t1","t2","bas"])]  # Cascade exclusive.
surveillance("vent","Le modèle de station","Classer la mesure du vent. Dans ce modèle, les niveaux commencent à 63, 118 et 178 km/h. Un seul niveau est affiché par tour.","Lire le vent",tests,niveaux,dict(majeur="maj",ouragan="our",tempete="temp",bas="veille"),[(f"{v} km/h",{"v":v},"maj" if v>=178 else "our" if v>=118 else "temp" if v>=63 else "veille") for t in reversed(seuils) for v in (t-1,t,t+1)])  # Cas limites du document.
a=nouveau("velo","Déverrouiller un vélo à Hangzhou","La borne essaie d’ouvrir l’ancrage en moins de 5 s. Si trois tentatives échouent, elle propose un autre vélo et signale l’ancrage.")  # Compteur de tentatives réel.
depart(a,"ouvrir"); a.etiquette("ouvrir","Commander l’ouverture",["inc","n"]); action(a,"ouvrir","ouvrir","temps")  # Chaque nouvel essai augmente le compteur.
a.etiquette("rapide","Ouvert avant 5 s ?",["serieLt","delais","n",5]); a.etiquette("large","Ouvert en 5 s ou moins ?",["serieLe","delais","n",5])  # Comparer la mesure de la tentative courante.
decision(a,"temps","rapide","libre","message",["rapide","large"]); action(a,"message","Afficher le blocage","dernier")  # Rendre la reprise visible.
a.etiquette("trois","Troisième essai ? ",[">=","n",3]);a.etiquette("deux","Deuxième essai ?",[">=","n",2]);decision(a,"dernier","trois","alerte","ouvrir",["deux","trois"])  # Deux chemins vers la sortie ou la reprise.
commande(a,"ok","Retirer le vélo");commande(a,"ko","Signaler l’ancrage");action(a,"libre","ok","fin",["ok","ko"]);action(a,"alerte","ko","fin",["ok","ko"]);fin(a)  # Deux issues du service.
for nom,vals,k in [("Ouverture en 4 s",[4],"ok"),("5 s, puis 4 s",[5,4],"ok"),("6 s à chaque essai",[6,6,6],"ko"),("5 s à chaque essai",[5,5,5],"ko"),("6 s, 6 s, puis 4 s",[6,6,4],"ok")]:a.cas(nom,{"delais":vals},k)  # Inclure un succès au troisième essai.
a=nouveau("ticket","Acheter un titre à Pékin","Vérifier qu’il reste plus de 8 % de papier avant d’encaisser. Si le paiement échoue, rendre la somme et revenir au choix du titre.")  # Parcours de la borne.
depart(a,"choix");action(a,"choix","Choisir un titre","papier")  # Retour de reprise au choix.
a.etiquette("papier","Papier > 8 % ?",[">","papier",8]);a.etiquette("lim","Papier ≥ 8 % ?",[">=","papier",8]);decision(a,"papier","papier","payer","indispo",["papier","lim"])  # Seuil de la correction du site.
for k,v in dict(debit="Encaisser",ind="Alerter la maintenance",remb="Restituer la somme",imp="Imprimer le titre").items():commande(a,k,v)  # Quatre effets observables.
action(a,"payer","debit","paiement",["remb","debit"]);a.etiquette("paie","Paiement accepté ?",["lireSerie","paie"]);decision(a,"paiement","paie","imprimer","rendre")  # Le second paiement peut réussir.
action(a,"rendre","remb","choix",["remb","debit"]);action(a,"imprimer","imp","fin",["imp","ind"]);action(a,"indispo","ind","fin",["imp","ind"]);fin(a)  # Parcours d'achat et de refus.
for x in [7,8,9]:a.cas(f"{x} % · paiement accepté",{"papier":x,"paie":[True]},*(["ind"] if x<=8 else ["debit","imp"]))  # Cas limites du papier.
a.cas("20 % · paiement refusé puis accepté",{"papier":20,"paie":[False,True]},"debit","remb","debit","imp")  # Reprise complète.
a=nouveau("autotest","L’auto-test des quatre organes","À 7 h, tester une fois chaque organe et compter les défauts. Après le dernier organe, envoyer un bilan unique.")  # Problème de boucle bornée.
depart(a,"zero");a.etiquette("zero","Défauts ← 0",["set","d",0]);action(a,"zero","zero","organe");a.etiquette("suiv","Organe suivant",["inc","n"]);action(a,"organe","suiv","repond")  # Initialisation hors boucle.
a.etiquette("ok","Organe répond ?",["index","organes","n"]);a.etiquette("panne","Organe en panne ?",["non",["index","organes","n"]]);decision(a,"repond","ok","reste","compter",["ok","panne"])  # Lecture de l'organe courant.
a.etiquette("ajout","Ajouter un défaut",["inc","d"]);a.etiquette("efface","Effacer le compteur",["set","d",0]);action(a,"compter","ajout","reste",["ajout","efface"])  # Une erreur reste exécutable.
a.etiquette("reste","Autre organe ?",["<","n",4]);decision(a,"reste","reste","organe","bilan");a.etiquette("defaut","Défauts > 0 ?",[">","d",0]);decision(a,"bilan","defaut","alarme","normal")  # Envoi après la boucle.
commande(a,"alarme","Signaler les défauts");commande(a,"normal","Envoyer « tout va bien »");action(a,"alarme","alarme","fin",["normal","alarme"]);action(a,"normal","normal","fin",["normal","alarme"]);fin(a)  # Un seul message final.
for idx,(nom,org) in enumerate([("Quatre réponses",[1,1,1,1]),("Premier organe en panne",[0,1,1,1]),("Deux pannes",[0,1,0,1])]):a.cas(nom,{"organes":org},"alarme" if 0 in org else "normal")  # Le compteur final est aussi vérifié par le moteur.
a=nouveau("train","Le Book Train","Attendre un wagonnet libre, y déposer le livre, rouler jusqu’au 3ᵉ étage, remettre le livre puis renvoyer le wagonnet vide.")  # Transfert avant la construction dans draw.io.
depart(a,"commande");action(a,"commande","Commander le livre","chercher");action(a,"chercher","Chercher le livre","vacant")  # Préparation du trajet.
a.etiquette("libre","Wagonnet libre ?",["lireSerie","libre"]);decision(a,"vacant","libre","deposer","vacant");action(a,"deposer","Charger et programmer","rouler");action(a,"rouler","Rouler","arrive")  # Attente puis transport.
a.etiquette("arrive","Au 3ᵉ étage ?",["lireSerie","arrive"]);decision(a,"arrive","arrive","livrer","rouler")  # La branche Non reprend le déplacement.
commande(a,"livre","Remettre le livre");commande(a,"retour","Renvoyer à vide");action(a,"livrer","livre","retour",["livre","retour"]);action(a,"retour","retour","fin",["livre","retour"]);fin(a)  # Fin réelle du trajet.
a.cas("Wagon libre · arrivée directe",{"libre":[True],"arrive":[True]},"livre","retour");a.cas("Wagon occupé · un étage à parcourir",{"libre":[False,True],"arrive":[False,True]},"livre","retour")  # Deux retours sur le graphe.
surveillance("tri","Le convoyeur de tri","Envoyer le métal, le plastique et le verre vers leur bac. Écarter tout autre objet vers le bac de refus.","Identifier l’objet",[( {k:(f"{label} ?",["eq","m",k])},k,suiv) for k,label,suiv in [("metal","Métal","t1"),("plast","Plastique","t2"),("verre","Verre","autre")]],{"m":"Bac métal","p":"Bac plastique","v":"Bac verre","r":"Bac refus"},{"metal":"m","plast":"p","verre":"v","autre":"r"},[(label,{"m":k},res) for k,label,res in [("metal","Acier","m"),("plast","Plastique","p"),("verre","Verre","v"),("autre","Bois","r")]])  # Entraînement DNB de la manche 4.
def terminer(a):  # Transformer un traitement ponctuel en trajet du début à la fin.
    a.boucle=""  # Le système ne relit pas une nouvelle donnée.
    for n in a.noeuds.values():  # Parcourir les branches qui revenaient au capteur.
        if n["suite"]=="lire" and n["forme"]!="oval":n["suite"]="fin"  # Terminer après la commande.
    fin(a)  # Ajouter le terminal commun.
terminer(CAT["tri"])  # Le tri de la question 26 porte sur un objet.
a=surveillance("ventilateur","Le ventilateur","Au-dessus de 30 °C, allumer le ventilateur. Sinon l’éteindre. Cet extrait commande une fois le ventilateur.","Lire la température",[({"gt":("T > 30 °C ?",[">","T",30]),"ge":("T ≥ 30 °C ?",[">=","T",30])},"a","b")],{"on":"Allumer le ventilateur","off":"Éteindre le ventilateur"},{"a":"on","b":"off"},[(f"{x} °C",{"T":x},"on" if x>30 else "off") for x in [29,30,31]])  # Question 2.
terminer(a)  # Respecter la fin de l’extrait d’annale.
surveillance("serre","Le chauffage de la serre","Sous 18 °C, allumer le chauffage. Au-dessus de 22 °C, l’éteindre. Entre ces seuils, conserver l’état précédent.","Lire la température",[({"bas":("T < 18 °C ?",["<","T",18]),"blim":("T ≤ 18 °C ?",["<=","T",18])},"dem","t1"),({"haut":("T > 22 °C ?",[">","T",22]),"hlim":("T ≥ 22 °C ?",[">=","T",22])},"arr","garde")],{"on":"Allumer le chauffage","off":"Éteindre le chauffage","g":"Garder l’état"},{"dem":"on","arr":"off","garde":"g"},[(f"{x} °C · chauffage allumé",{"T":x},"on" if x<18 else "off" if x>22 else "g") for x in [17,18,19,21,22,23]])  # Question 23.
def et_presence(code,titre,mission,resultats,seuil=None):  # Les variantes de l’éclairage ont une mesure et une présence.
    condition=["val","nuit"] if seuil is None else ["<","L",seuil]  # Seuil seulement si le sujet le donne.
    cas=[]  # Énoncer explicitement chaque situation.
    for x in ([False,True] if seuil is None else [seuil-1,seuil,seuil+1]):  # En-dessous, à la borne et au-dessus.
        for p in (False,True):  # Présence et absence.
            nom=("Nuit" if x else "Jour") if seuil is None else f"{x} lux"  # Nommer la mesure.
            sombre=x if seuil is None else x<seuil  # État attendu selon le besoin.
            cas.append((nom+" · "+("présence" if p else "absence"),{"nuit":sombre,"L":x,"p":p},"on" if sombre and p else "off"))  # Table d’oracle.
    test={"et":("Nuit ET présence ?",["et",condition,["val","p"]]),"ou":("Nuit OU présence ?",["ou",condition,["val","p"]])}  # Distinction ET / OU.
    surveillance(code,titre,mission,"Lire les capteurs",[(test,"oui","non")],resultats,{"oui":"on","non":"off"},cas)  # Boucle de surveillance.
et_presence("nuit","Le lampadaire et la présence","Allumer uniquement de nuit lorsqu’une personne est présente. Relire les capteurs à chaque tour.",lampe)  # Question 24.
et_presence("abri","L’abri à vélos","Allumer sous 80 lux si une personne est présente. Éteindre dans les autres cas et relire le capteur.",lampe,80)  # Transfert écrit, après la production.
et_presence("led","L’éclairage temporisé","La nuit, au passage d’une personne, commander l’éclairage pendant 10 minutes. Sinon garder la lampe éteinte.",{"on":"Éclairer 10 min","off":"Éteindre la lampe"})  # Document du QCM de 4e.
surveillance("porte","La porte automatique","Ouvrir si une personne se trouve dans le passage, fermer si le passage est libre. Relire la présence à chaque tour.","Lire la présence",[(presence,"oui","non")],{"on":"Ouvrir la porte","off":"Fermer la porte"},{"oui":"on","non":"off"},[("Passage occupé",{"p":True},"on"),("Passage libre",{"p":False},"off")])  # Question 28.
a=nouveau("climatiseur","La minuterie du climatiseur","Tant que le temps réglé ne s’est pas écoulé, rafraîchir. Arrêter lorsque la durée est écoulée.")  # Minuterie.
depart(a,"regler");action(a,"regler","Régler la durée","test");a.etiquette("ecoule","Durée écoulée ?",["lireSerie","fini"]);decision(a,"test","ecoule","arr","tour")  # Réévaluer le temps après un tour.
commande(a,"froid","Rafraîchir");commande(a,"stop","Arrêter le climatiseur");action(a,"tour","froid","test",["stop","froid"]);action(a,"arr","stop","fin",["stop","froid"]);fin(a)  # Sortie et retour.
a.cas("Durée déjà écoulée",{"fini":[True]},"stop");a.cas("Deux contrôles avant l’arrêt",{"fini":[False,False,True]},"froid","froid","stop")  # Vérifier le nombre de lectures.
tests=[({f"gt{x}":(f"Vent > {x} km/h ?",[">","v",x]),f"ge{x}":(f"Vent ≥ {x} km/h ?",[">=","v",x])},cible,suivant) for x,cible,suivant in [(118,"violet","t1"),(90,"rouge","t2"),(60,"orange","vert")]]  # Seuils stricts du modèle C6.1.
surveillance("graduee","Programmer l’alerte graduée","Dans la version 2 du programme de classe, les seuils sont stricts. Au-dessus de 118 km/h, commander sirène et gyrophare. Au-dessus de 90, la sirène seule. Au-dessus de 60, le gyrophare seul. Sinon arrêter les deux.","Lire le vent",tests,{"sirgyro":"Sirène et gyrophare","sir":"Sirène seule","gyro":"Gyrophare seul","stop":"Arrêter les deux"},{"violet":"sirgyro","rouge":"sir","orange":"gyro","vert":"stop"},[(f"{v} km/h",{"v":v},"sirgyro" if v>118 else "sir" if v>90 else "gyro" if v>60 else "stop") for t in (60,90,118) for v in (t-1,t,t+1)])  # Distinguer cette version de la classification de C9.2.

# Deux documents du DNB permettent de comparer une boucle testée après ou avant son corps.
a = nouveau("compter", "Le compteur qui monte à trois", "Le compteur part de zéro. Il augmente de un à chaque passage. À trois, le programme affiche sa valeur et s’arrête.")  # Question 8.
depart(a, "init")  # Entrer une seule fois dans l'initialisation.
a.etiquette("zero", "c ← 0", ["set", "c", 0])  # Mettre le compteur à zéro.
action(a, "init", "zero", "inc")  # Entrer dans le corps avant de tester.
a.etiquette("plus", "c ← c + 1", ["inc", "c"])  # Un nouveau passage augmente c.
action(a, "inc", "plus", "test", ["zero", "plus"])  # Une remise à zéro erronée devient observable.
a.etiquette("moins", "c < 3 ?", ["<", "c", 3])  # Sortir dès que c atteint trois.
a.etiquette("inclus", "c ≤ 3 ?", ["<=", "c", 3])  # Une égalité mal traitée change l'affichage.
decision(a, "test", "moins", "inc", "ecran", ["moins", "inclus"])  # Oui remonte dans le corps.
a.etiquette("aff", "Afficher c", ["afficher", "c"])  # Sortie de la donnée calculée.
a.bloc("ecran", "parallelogram", "aff", "fin")  # Afficher après la boucle.
fin(a)  # Terminer après l'affichage.
a.cas("Départ à zéro", {}, "Écran · 3")  # La valeur attendue est indépendante du parcours de l'élève.
a = nouveau("avant", "La boucle peut-elle être sautée ?", "Pars de la valeur proposée. Tant que i est strictement inférieur à 5, affiche i puis ajoute 1. Observe les valeurs affichées pour chaque départ.")  # Question 14 et transfert au seuil.
depart(a, "init")  # Entrer par la lecture de la valeur de départ.
a.bloc("init", "parallelogram", "Lire la valeur de départ de i", "test")  # Le sujet part de 10.
a.etiquette("moins", "i < 5 ?", ["<", "i", 5])  # L'égalité fait sortir.
a.etiquette("inclus", "i ≤ 5 ?", ["<=", "i", 5])  # L'élève peut essayer une autre condition.
decision(a, "test", "moins", "ecran", "fin", ["moins", "inclus"])  # Un premier test faux saute tout le corps.
a.etiquette("aff", "Afficher i", ["afficher", "i"])  # Sortie observable.
a.bloc("ecran", "parallelogram", "aff", "inc")  # Afficher avant d’incrémenter.
a.etiquette("plus", "i ← i + 1", ["inc", "i"])  # Préparer le tour suivant.
a.etiquette("zero", "i ← 0", ["set", "i", 0])  # Une remise à zéro peut empêcher la fin.
action(a, "inc", "plus", "test", ["zero", "plus"])  # Retour au test.
fin(a)  # Fin même si le corps est sauté.
for valeur in (10, 4, 5, 6):  # Comparer le sujet, le seuil et ses deux voisins.
    a.cas(f"Départ à {valeur}", {"i": valeur}, *(f"Écran · {n}" for n in range(valeur, 5)))  # Valeurs réellement visibles.
