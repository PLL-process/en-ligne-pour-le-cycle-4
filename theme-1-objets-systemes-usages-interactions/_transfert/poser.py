"""Reposer les contre-épreuves du thème 1 après régénération des pages."""  # Python 3, bibliothèque standard.
from pathlib import Path  # Chemins indépendants du répertoire de travail.
import json, re, html  # Lecture des cas et balisage local.
ICI = Path(__file__).resolve().parent  # Dossier du module.
CAS = json.loads((ICI / 'cas.json').read_text(encoding='utf-8'))  # Un cas par page.
MODELE = (ICI / 'mission.html.in').read_text(encoding='utf-8').strip()  # Source unique.
DEBUT, FIN = '<!-- transfert t1 v1 début -->', '<!-- transfert t1 v1 fin -->'  # Balises de mise à jour.
RELAIS = 'document.dispatchEvent(new Event("effacer-transfert")); /* Effacer aussi la décision. */ '  # Après confirmation seulement.
def poser_texte(nom, cas, source):  # Le texte de la page avec sa contre-épreuve : sans lecture ni écriture (générateur des ateliers, 25/12/2026).
    page = ICI.parent / nom  # Destination déclarée : seuls son nom et son radical servent ici.
    texte = re.sub(re.escape(DEBUT)+'.*?'+re.escape(FIN), '', source, flags=re.S).replace(RELAIS, '')  # Pose idempotente.
    titre = re.findall(r'<h2[^>]*>(?:🎁 Bonus|🎁 Pour aller plus loin(?=</h2>)|🏁 Mon bilan du cahier|Récapitulatif & Export).*?</h2>', texte)  # Repère visible.
    if len(titre) != 1: raise ValueError(nom)  # Refuser une insertion ambiguë.
    lien = ''  # Par défaut, la page a son propre bouton.
    if nom.startswith('ateliers-representations/'):  # Le moteur des ateliers efface chaque clé déclarée.
        lien = '<span hidden data-cle="transfert-v1:'+page.stem+'"></span><!-- Clé effacée par la commande du cahier ou de l’atelier. -->'  # Sans champ noté.
    elif page.name.startswith('sequence'):  # Commandes confirmées des différents gabarits.
        reperes = ['localStorage.removeItem(KEY); location.reload()', 'effacer(); location.reload()', 'try{ localStorage.removeItem(cle); }catch(e){} location.reload()', 'localStorage.removeItem(KEY);saved=']  # Points d’effacement.
        repere, = [r for r in reperes if texte.count(r)==1]  # Un seul déclencheur.
        texte = texte.replace(repere, RELAIS+repere)  # Raccorder le bouton confirmé.
    bloc = MODELE.replace('@fichier@',page.stem).replace('@liaison@',lien)  # Identité locale.
    if page.name.startswith('activite'): bloc = bloc.replace('id="vider-t1"','id="btnEffacer"').replace('#vider-t1','#btnEffacer').replace('Effacer cet exercice','🗑 Tout effacer')  # Libellé de la page entière.
    import voix  # Identifiants des deux lectures Piper (21/12/2026).
    un, deux = voix.textes(cas); bloc = bloc.replace('@voix1@', voix.ident(un)).replace('@voix2@', voix.ident(deux))  # Fichiers de voix/.
    for cle, valeur in cas.items():  # Renseigner les textes uniquement.
        if any(c in valeur for c in '"<>\\&\n'): raise ValueError(valeur)  # Rejeter les caractères de contrôle HTML et JS.
        bloc = bloc.replace('@'+cle+'@',html.escape(valeur,quote=False))  # Échapper le texte.
    return texte.replace(titre[0],titre[0]+DEBUT+bloc+FIN,1)  # Préserver tous les exercices existants.
def poser(nom, cas):  # Intégration dans le parcours existant.
    page = ICI.parent / nom  # Destination déclarée.
    source = page.read_bytes().decode('utf-8')  # Conserver les fins de ligne.
    texte = poser_texte(nom, cas, source)  # Même pose que depuis le générateur.
    if texte != source: page.write_bytes(texte.encode('utf-8'))  # Ne modifier que le nécessaire.
if __name__ == '__main__':  # Exécution directe.
    for chemin, contenu in CAS.items(): poser(chemin,contenu)  # Parcourir le manifeste.
