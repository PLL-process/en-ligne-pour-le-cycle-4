"""Engendrer les ateliers embarqués. Usage : python3 _outils/atelier_algorigramme/poser.py [--verifier] [pages HTML]."""
import argparse, html, json, pathlib, random, re, subprocess, textwrap  # Outils standard et Graphviz local.
from dataclasses import asdict  # Sérialiser la configuration testée.
from xml.etree import ElementTree as ET  # Transformer uniquement le SVG engendré.
from catalogue import CAT  # Situations du site.
ICI=pathlib.Path(__file__).resolve().parent  # Dossier source.
RACINE=ICI.parents[1]  # Racine du dépôt.
DEBUT="<!-- atelier-algorigramme : moteur -->"  # Début de l’incrustation commune.
FIN="<!-- /atelier-algorigramme : moteur -->"  # Fin du moteur.
MOTEUR=re.compile(re.escape(DEBUT)+r".*?"+re.escape(FIN),re.S)  # Repérer la version précédente.
ZONE=re.compile(r'<!-- atelier-algorigramme : ((?!moteur\b)[a-z0-9_-]+) -->(.*?)<!-- /atelier-algorigramme -->',re.S)  # Espaces réservés dans les séances.
LIBRE=re.compile(r'<!-- atelier-algorigramme : ((?!moteur\b)[a-z0-9_-]+) -->\s*<!-- /atelier-algorigramme -->')  # Emplacement avant la première pose.
def j(v):return json.dumps(v,ensure_ascii=False)  # Citer les chaînes DOT et JSON.
def lignes(texte):return textwrap.wrap(texte,width=17,break_long_words=False) or [""]  # Étiquettes lisibles sur deux ou trois lignes.
def graphe(cfg):  # Produire la géométrie à la fabrication, sans réseau ni calcul de placement dans la classe.
    nodes=cfg["noeuds"]; labels=cfg["etiquettes"]; dots=['digraph atelier {','graph [rankdir=TB, nodesep=.23, ranksep=.21, margin=0, pad=.07, bgcolor="transparent", outputorder=edgesfirst];','node [fontname="Arial",fontsize=13,margin=".12,.06"];','edge [fontname="Arial",fontsize=12,arrowsize=.72];']  # Définir les conventions du tracé.
    for id_,n in nodes.items():  # Dimensionner chaque forme d'après ses étiquettes possibles.
        textes=[labels.get(k,[k])[0] for k in n["choix"]] or [labels.get(n["texte"],[n["texte"]])[0]]  # Intitulés alternatifs.
        if n["choix"]:textes.append("A · Compléter")  # Réserver aussi la largeur de la case vide.
        hauteur=max(len(lignes(s)) for s in textes);largeur=max(len(l) for s in textes for l in lignes(s))  # Taille neutre conservée lors d'un choix.
        facteur=1.85 if n["forme"]=="diamond" else 1.22 if n["forme"]=="parallelogram" else 1  # Marge aux bords obliques.
        w=max(.95,(largeur*7.7+24)*facteur/72);h=max(.42,(hauteur*15+13)*(1.86 if n["forme"]=="diamond" else 1)/72)  # Dimensions en pouces de Graphviz.
        dots.append(f'{j(id_)} [shape={n["forme"]},id="n-{id_}",fixedsize=true,width={w:.3f},height={h:.3f},label="·"];')  # Éviter de livrer des réponses dans les métadonnées SVG.
    for id_,n in nodes.items():  # Liaisons dérivées de celles que l'exécuteur suit.
        for cible,d in zip(n["suite"] if isinstance(n["suite"],list) else [n["suite"]],["oui","non"] if isinstance(n["suite"],list) else ["suite"]):  # Chaque décision possède deux sorties.
            if cible:dots.append(f'{j(id_)} -> {j(cible)} [id="e-{id_}-{d}",label={j(d.capitalize() if d!="suite" else "")}];')  # Même arc dans le dessin et l'exécution.
    svg=ET.fromstring(subprocess.run(["dot","-Tsvg"],input="\n".join(dots+["}"]),text=True,check=True,capture_output=True).stdout)  # Calculer les chemins.
    for e in svg.iter():e.tag=e.tag.split("}")[-1]  # SVG inline sans préfixes XML.
    svg.attrib={"class":"ag-dessin","role":"group","aria-label":cfg["titre"]+" · suivre les flèches","data-loupe":"non","viewBox":svg.get("viewBox")}  # Préserver la vue et le geste tactile des formes.
    places=0  # Numéroter les zones ouvertes, distinctes de l'ordre d'exécution.
    for g in svg.iter("g"):  # Nommer les éléments après leur placement.
        ident=g.attrib.pop("id","");typ=g.get("class");title=g.find("title")  # Lire les balises Graphviz.
        if title is not None:g.remove(title)  # Retirer la répétition des identifiants techniques.
        if typ=="edge":g.set("class","ag-edge");g.set("data-arc",ident[2:]);continue  # Liaisons.
        if typ!="node":continue  # Garder le groupe de transformation.
        k=ident[2:];n=nodes[k];g.set("class","ag-node");g.set("data-noeud",k);txt=g.find("text");x=txt.get("x");cy=float(txt.get("y"))-4;g.set("data-cy",str(cy))  # Centre du texte.
        if n["choix"]:  # Case élève à compléter.
            lettre=chr(ord("A")+places);places+=1;g.attrib.update({"data-place":k,"data-lettre":lettre,"data-role":"Test" if n["forme"]=="diamond" else "Commande","role":"button","tabindex":"0","aria-haspopup":"dialog","aria-label":lettre+" · Compléter"});ls=[lettre+" · Compléter"]  # Activation accessible.
        else:ls=lignes(labels.get(n["texte"],[n["texte"]])[0])  # Préremplir les aides.
        txt.text=None  # Remplacer le point utilisé pour le placement.
        for i,v in enumerate(ls):ET.SubElement(txt,"tspan",x=x,y=f"{cy+(i-(len(ls)-1)/2)*15+4:.2f}").text=v  # Centrer chaque ligne.
    return ET.tostring(svg,encoding="unicode",short_empty_elements=False)  # HTML lisible par le navigateur et hors connexion.
def fragment(code,nom):  # Engendrer un atelier avec son SVG initial visible même avant le script.
    cfg=asdict(CAT[code]);cfg["code"]=code;cfg["stockage"]=("algoDomotiqueV12Atelier:" if nom=="tp_algorigrammes_domotique" else "ag385:"+nom+":")+code  # Persistance par page et situation.
    cfg["lignes"]={k:lignes(v[0]) for k,v in cfg["etiquettes"].items()}  # Même découpage à l'écran et dans la palette.
    for k,n in cfg["noeuds"].items():random.Random(code+k).shuffle(n["choix"])  # Un ordre stable qui ne donne pas systématiquement la réponse.
    dessin=graphe(cfg);view=float(re.search(r'viewBox="0.00 0.00 ([\d.]+)',dessin)[1]);largeur=round(view)  # Maintenir 13 px au minimum dans le dessin.
    cases="".join(f'<label><input type="radio" name="ag-cas-{code}" value="{i}"> {html.escape(c["titre"])}</label>' for i,c in enumerate(cfg["essais"]))  # Cas lisibles, sans sélecteur fermé.
    capteur = '<label class="ag-capteur">Luminosité du hall <output>49 lux</output><input type="range" min="0" max="200" value="49" step="1" aria-label="Luminosité du hall en lux"></label>' if code=="lumiere" else ""  # Variable à manipuler librement dans le TP pilote.
    lampe = '<div class="ag-lampe"><svg aria-hidden="true" viewBox="0 0 42 46" width="38" height="42"><path class="ag-verre" d="M12 19a9 9 0 1 1 18 0c0 5-4 7-5 11h-8c-1-4-5-6-5-11Z"/><path d="M17 34h8m-7 4h6"/><path class="ag-rayons" d="M21 1v4M3 9l4 4m28 0 4-4M2 21h5m29 0h5"/></svg><strong>Lampe éteinte au départ</strong></div>' if code in ("lumiere","couloir","presence","lampadaire") else ""  # État textuel et lumineux de l’actionneur.
    return f'''<div class="ag-atelier" data-ag="{code}" style="--ag-largeur:{largeur}px">
<h4>{html.escape(cfg["titre"])}</h4>
<p>{html.escape(cfg["mission"])}</p>
<p>Choisis une étiquette dans chaque forme en pointillés. Tu peux modifier tes choix.</p>
<div class="ag-disposition"><div class="ag-plan" tabindex="0" role="region" aria-label="Algorigramme de {html.escape(cfg["titre"],quote=True)} · dessin défilable">{dessin}</div>
<div class="ag-commandes">{lampe}{capteur}<fieldset class="ag-cas"><legend>Choisir une situation d’essai</legend>{cases}</fieldset>
<label>Que va faire le système ? <input class="ag-prevision" type="text" placeholder="Ma prévision" autocomplete="off"></label>
<button type="button" class="ag-pas">Pas suivant</button> <button type="button" class="ag-lire">Jouer le trajet</button>
<p class="ag-trace" role="status"></p><p class="ag-etat" aria-live="polite">Aucune commande exécutée.</p>
<button type="button" class="ag-verifier">Vérifier ma construction</button> <button type="button" class="ag-papier">Fiche vierge à imprimer</button>
<p class="ag-bilan" role="status"></p></div></div>
<dialog aria-label="Choisir une étiquette"><h4 class="ag-titre-palette">Étiquettes</h4><div class="ag-options"></div><button type="button" class="ag-fermer">Fermer</button></dialog>
<script type="application/json">{j(cfg).replace("<",chr(92)+"u003c")}</script></div>'''  # Le texte du modèle ne peut pas fermer la balise script.
def poser(texte,nom):  # Mettre à jour uniquement les emplacements explicitement identifiés.
    if not ZONE.search(texte):return texte  # Les documents de lecture ne deviennent pas des exercices automatiquement.
    moteur=DEBUT+"\n<style>\n"+(ICI/"atelier.css").read_text()+"</style>\n<script>\n"+(ICI/"atelier.js").read_text()+"</script>\n"+FIN  # Aucune dépendance au moment de la lecture.
    texte=MOTEUR.sub(lambda _:moteur,texte) if MOTEUR.search(texte) else re.sub(r"<head(?:\s[^>]*)?>",lambda m:m.group()+ "\n"+moteur,texte,count=1,flags=re.I)  # Une seule installation par page.
    return ZONE.sub(lambda m:"<!-- atelier-algorigramme : "+m[1]+" -->\n"+fragment(m[1],nom)+"\n<!-- /atelier-algorigramme -->",texte)  # Préserver les marqueurs de fabrication.
def main():  # Outil réexécutable depuis Windows et Linux.
    arg=argparse.ArgumentParser(description=__doc__);arg.add_argument("--verifier",action="store_true");arg.add_argument("pages",nargs="*",type=pathlib.Path);args=arg.parse_args();n=0;ecarts=[]  # Paramètres de la recette.
    for p in args.pages or sorted(RACINE.glob("theme-*/**/*.html")):  # Examiner les pages des trois thèmes.
        s=p.read_text(encoding="utf-8");  # Lire l'original.
        if not ZONE.search(s):continue  # Aucun atelier à poser.
        out=poser(s,p.stem);n+=1  # Régénérer à partir de la source.
        if out!=s:  # Écrire ou simplement signaler les écarts.
            ecarts.append(p.name)  # Consigner le fichier.
            if not args.verifier:p.write_text(out,encoding="utf-8")  # Ne pas écrire en mode contrôle.
    print(f"{n} pages avec atelier, {len(ecarts)} à régénérer.",*ecarts,sep="\n");return int(args.verifier and bool(ecarts))  # Faire échouer une vérification périmée.
if __name__=="__main__":raise SystemExit(main())  # Point d'entrée.
