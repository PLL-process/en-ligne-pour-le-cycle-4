"""Régénère les schémas fonctionnels SVG des chaînes d'énergie et leurs sources draw.io.

Fonctions dans les blocs, composants en dessous, énergies sur les flèches.
La batterie porte une annotation de stock, distincte des flux électriques.
Une fonction absente se dessine en pointillés, grisée, avec sa raison (règle d'or n°131).
Aucune bibliothèque, police ou ressource distante n'est nécessaire.

Usage : python _outils/regenerer_chaines_energie.py [figure…]
Sans argument, toutes les figures ; sinon seulement celles nommées (voir FIGURES en bas du fichier).
"""
from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET
import json
import re

ROOT = Path(__file__).resolve().parents[1]
C4 = Path('theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation')
C9 = Path('theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2')
C9_4E = Path('theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1')
C9_5E = Path('theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/5e/5e_C9.1')
C6 = Path('theme-2-structure-fonctionnement-comportement/C6-comprendre-et-modifier-un-programme-associe/4e/4e_C6.2')
CONVENTION = 'Convention de la technologie : l’information en haut, l’énergie en bas, l’ordre qui descend.'
PIED_CONVENTION = 'Convention : l’information EN HAUT, l’énergie EN BAS — l’ordre descend, comme le cerveau commande les muscles.'
BG, BOX, WHITE = '#050f24', '#0d2347', '#e4eaf5'
CYAN, YELLOW, VIOLET, GREEN, ORANGE, BLUE = '#61dafb', '#ffd66b', '#c68ef2', '#81fba1', '#ffb454', '#81aaff'
RED = '#ff8a8a'
GREY = '#9aa5b8'   # fonction absente (règle d'or n°131)


class Diagram:
    def __init__(self, title, desc, h=900, w=1600):
        self.w, self.h, self.title, self.desc = w, h, title, desc
        self.parts = []
        self.model = ET.Element('mxGraphModel', page='1', pageWidth=str(w), pageHeight=str(h), background=BG, adaptiveColors='auto')
        self.root = ET.SubElement(self.model, 'root')
        ET.SubElement(self.root, 'mxCell', id='0')
        ET.SubElement(self.root, 'mxCell', id='1', parent='0')
        self.n = 1
        self.text(w / 2, 44, title, BLUE, 30, True)

    def cell(self, value, style, x, y, w, h):
        self.n += 1
        c = ET.SubElement(self.root, 'mxCell', id=str(self.n), value=value, style=style, vertex='1', parent='1')
        ET.SubElement(c, 'mxGeometry', x=str(x), y=str(y), width=str(w), height=str(h), **{'as': 'geometry'})

    def text(self, x, y, text, color=WHITE, size=20, bold=False, anchor='middle', role=None, italic=False):
        # Chaque ligne est un vrai texte SVG : lisible et imprimable sans foreignObject.
        lines = text.split('\n')
        width = max(len(s) for s in lines) * size * .58 + 12
        left = x - width / 2 if anchor == 'middle' else (x - width if anchor == 'end' else x)
        for i, line in enumerate(lines):
            ry = y + i * (size + 7)
            attrs = f' data-role="{role}"' if role else ''
            attrs += ' font-style="italic"' if italic else ''
            self.parts.append(f'<text x="{x}" y="{ry}" fill="{color}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}"{attrs}>{escape(line)}</text>')
        style = (1 if bold else 0) + (2 if italic else 0)
        self.cell(text, f'text;html=0;whiteSpace=wrap;align={ {"middle": "center", "end": "right"}.get(anchor, "left")};verticalAlign=middle;fontFamily=Arial;fontColor={color};fontSize={size};fontStyle={style};', left, y-size, width, len(lines)*(size+7))

    def panel(self, x, y, w, h, color):
        # Un cadre sous des textes (banc de tests) : à poser AVANT les textes qu'il contient.
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{BOX}" stroke="{color}" stroke-width="2"/>')
        self.cell('', f'rounded=1;arcSize=6;html=0;fillColor={BOX};strokeColor={color};strokeWidth=2;', x, y, w, h)

    def absent(self, x, y, function, reason, w=210):
        # Règle d'or n°131 : une fonction absente se dessine en pointillés, grisée, avec sa raison écrite dessous.
        h = 76
        self.parts.append(f'<g data-role="absent"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/>')
        self.text(x+w/2, y+46, function, GREY, 23, True)
        self.parts.append('</g>')
        self.cell(function, f'rounded=1;arcSize=16;html=0;whiteSpace=wrap;fillColor=none;strokeColor={GREY};strokeWidth=3;dashed=1;dashPattern=8 6;fixDash=1;fontColor={GREY};fontSize=23;fontStyle=1;fontFamily=Arial;', x, y, w, h)
        self.text(x+w/2, y+111, reason, GREY, 19, role='absent', italic=True)

    def block(self, x, y, function, component, color=ORANGE, w=210, stock=False, ident=None, csize=21, cpos='below'):
        h = 76
        self.parts.append(f'<g data-role="function"{f" id={chr(34)}{ident}{chr(34)}" if ident else ""}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{BOX}" stroke="{color}" stroke-width="3"/>')
        lines = function.split('\n')
        self.text(x+w/2, y+(46 if len(lines)==1 else 31), function, color, 23, True)
        self.parts.append('</g>')
        self.cell(function, f'rounded=1;arcSize=16;html=0;whiteSpace=wrap;fillColor={BOX};strokeColor={color};strokeWidth=3;fontColor={color};fontSize=23;fontStyle=1;fontFamily=Arial;', x,y,w,h)
        if cpos == 'left':   # chaîne verticale : le composant à gauche du bloc, centré sur sa hauteur
            n = len(component.split('\n'))
            self.text(x-16, y+38+csize/3-(n-1)*(csize+7)/2, component, WHITE, csize, anchor='end', role='component')
        else:
            self.text(x+w/2, y+111-(21-csize), component, WHITE, csize, role='component')
        if stock:
            # stock : True écrit la forme stockée ; un texte la remplace (un gabarit muet la laisse à trouver)
            self.text(x+w/2, y+111+len(component.split('\n'))*28, stock if isinstance(stock, str) else 'Énergie chimique\nstockée', YELLOW, 19, role='stock')

    def arrow(self, points, color=ORANGE, label=None, lx=None, ly=None, dashed=False, both=False, lanchor='middle'):
        d='M '+' L '.join(f'{x} {y}' for x,y in points)
        dash=' stroke-dasharray="8 6"' if dashed else ''
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round" marker-end="url(#a{color[1:]})"{f" marker-start={chr(34)}url(#a{color[1:]}){chr(34)}" if both else ""}{dash}/>')
        self.n+=1
        c=ET.SubElement(self.root,'mxCell',id=str(self.n),style=f'edgeStyle=none;html=0;strokeColor={color};strokeWidth=3;endArrow=block;endFill=1;startArrow={"block" if both else "none"};dashed={1 if dashed else 0};flowAnimation=1;',edge='1',parent='1')
        g=ET.SubElement(c,'mxGeometry',relative='1',**{'as':'geometry'})
        ET.SubElement(g,'mxPoint',x=str(points[0][0]),y=str(points[0][1]),**{'as':'sourcePoint'})
        ET.SubElement(g,'mxPoint',x=str(points[-1][0]),y=str(points[-1][1]),**{'as':'targetPoint'})
        a=ET.SubElement(g,'Array',**{'as':'points'})
        for x,y in points[1:-1]: ET.SubElement(a,'mxPoint',x=str(x),y=str(y))
        if label:
            self.text(lx if lx is not None else (points[0][0]+points[-1][0])/2, ly if ly is not None else points[0][1]-30, label, color, 18, anchor=lanchor, role='flow')

    def section(self,y,label,color):
        self.text(35,y,label,color,23,True,anchor='start')

    def save(self,path):
        dest=ROOT/path
        # Les cellules texte de fonction sont redondantes avec leur rectangle draw.io :
        # seul le SVG conserve les deux primitives nécessaires au rendu natif.
        for c in list(self.root):
            if c.get('style','').startswith('text;') and c.get('value') in {'ACQUÉRIR','TRAITER','COMMUNIQUER','CONVERTIR','DISTRIBUER','STOCKER','TRANSMETTRE','ALIMENTER'}:
                self.root.remove(c)
        mxfile=ET.Element('mxfile',host='app.diagrams.net',type='device')
        dg=ET.SubElement(mxfile,'diagram',id='chaine',name=self.title)
        dg.append(self.model)
        native=ET.tostring(mxfile,encoding='unicode')
        source=dest.parent.parent/('_generation/chaines_energie/'+dest.stem+'.drawio')
        if dest.name == 'chaine_energie_book-train.svg':
            source=dest.parent.parent/'fichiers_drawio/chaine_energie_book-train.drawio'
        source.parent.mkdir(parents=True,exist_ok=True)
        source.write_text(native+'\n',encoding='utf-8')
        markers=''.join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="M0 0L10 5L0 10Z" fill="{c}"/></marker>' for c in (CYAN,YELLOW,VIOLET,GREEN,ORANGE,BLUE))
        css='@media print{.paper{fill:white}rect[fill="'+BOX+'"]{fill:white}text[fill="'+WHITE+'"]{fill:#172a49}}'
        # Le gris (fonction absente) n'entre dans la feuille d'impression que s'il sert : les figures sans fonction absente restent identiques à l'octet.
        for c,dark in [(CYAN,'#006a86'),(YELLOW,'#805600'),(VIOLET,'#7836ad'),(GREEN,'#126c2a'),(ORANGE,'#925000'),(BLUE,'#244e9a'),(RED,'#a01818')]+([(GREY,'#5f6672')] if any(GREY in x for x in self.parts) else []):
            css+='@media print{[fill="%s"]{fill:%s}[stroke="%s"]{stroke:%s}}' % (c,dark,c,dark)
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" style="width:100%;height:auto" viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="t d" font-family="Segoe UI, Arial, sans-serif" content="{escape(native,quote=True)}">\n<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>\n<defs>{markers}</defs><style>{css}</style><rect class="paper" width="{self.w}" height="{self.h}" fill="{BG}"/>\n'+ '\n'.join(self.parts)+'\n</svg>\n'
        # Règle d'or n°312 : une unité écrite dans le dessin sans son nom → la ligne « Unités : V (volts) » sous le dessin
        import sys as _sys
        _sys.path.insert(0, str(Path(__file__).resolve().parent))
        import legende_unites
        svg = legende_unites.poser(svg)
        # Demande de Pascal du 15/11/2026 : tous les flux animés (points qui avancent dans le sens de chaque flèche ;
        # fixes à l'impression et quand le système demande moins de mouvement). La source draw.io porte flowAnimation=1.
        import animer_flux
        svg = animer_flux.animer(svg)[0]
        dest.write_text(svg,encoding='utf-8')
        print(path)


def incruster(html, svg, marqueur):
    """Pose le SVG, en ligne, dans chaque <figure data-chaines="marqueur" data-prefixe="P"> de la page (avant sa légende).
    Les id sont préfixés (P) : la même figure peut revenir plusieurs fois dans la page (règle d'or n°331 : un schéma qui
    sert à plusieurs activités est répété à chacune). La source draw.io reste dans son fichier : elle n'est pas recopiée."""
    def remp(m):
        pref = m.group(2)
        inline = re.sub(r'\scontent="[^"]*"', '', svg.rstrip('\n'), count=1)
        for ident in re.findall(r'\bid="([^"]+)"', inline):
            inline = inline.replace(f'id="{ident}"', f'id="{pref}{ident}"').replace(f'url(#{ident})', f'url(#{pref}{ident})')
        inline = inline.replace('aria-labelledby="t d"', f'aria-labelledby="{pref}t {pref}d"')
        return m.group(1) + '\n' + inline + '\n      ' + m.group(3)
    motif = r'(<figure\b[^>]*data-chaines="%s"[^>]*data-prefixe="([\w-]+)"[^>]*>).*?(<figcaption)' % re.escape(marqueur)
    return re.subn(motif, remp, html, flags=re.S)


# 28/11/2026 : une flèche part 12 px SOUS le texte du composant, jamais à travers (« entités qui ne se touchent pas »,
# Pascal) — mesuré par getBBox sur les SVG produits : lampadaire, jardin, Book Train et chaîne à élaborer corrigés.
def lampadaire():
    d=Diagram('Lampadaire solaire : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' Les capteurs de luminosité et de mouvement acquièrent les informations. La carte traite et communique un ordre à l’interrupteur électronique. Le panneau convertit l’énergie lumineuse en énergie électrique. Le régulateur de charge relie panneau, batterie et alimentation des LED. La batterie stocke de l’énergie chimique ; ses échanges avec le régulateur sont électriques, dans les deux sens. L’interrupteur distribue l’énergie électrique au bloc LED qui la convertit en lumière pour éclairer la zone.',935)
    d.section(95,"CHAÎNE D’INFORMATION — en haut (elle décide)",CYAN)
    d.block(160,125,'ACQUÉRIR','Capteur de luminosité\nDétecteur de mouvement',CYAN)
    d.block(590,125,'TRAITER','Carte électronique\nSi nuit et passage : allumer',VIOLET,w=250)
    d.block(1060,125,'COMMUNIQUER','Sortie de commande\nde la carte',GREEN,w=240)
    d.arrow([(370,163),(580,163)],CYAN,'Mesures',475,143)
    d.arrow([(840,163),(1050,163)],CYAN,'Décision',945,143)
    d.arrow([(1180,276),(1180,315),(945,315),(945,390)],GREEN,'Ordre d’allumage : l’ordre descend',1195,300,dashed=True,lanchor='start')
    d.section(352,"CHAÎNE D’ÉNERGIE — en bas (elle obéit)",ORANGE)
    for args in [(155,'CONVERTIR','Panneau solaire',VIOLET),(510,'ALIMENTER','Régulateur de charge',YELLOW),(840,'DISTRIBUER','Interrupteur électronique\n(ou pilote de LED)',CYAN),(1195,'CONVERTIR','Bloc LED',VIOLET)]:
        d.block(args[0],410,*args[1:])
    d.arrow([(15,448),(145,448)],ORANGE,'Énergie\nlumineuse',76,385)
    for x1,x2 in [(365,500),(720,830),(1050,1185)]: d.arrow([(x1,448),(x2,448)],ORANGE,'Énergie\nélectrique',(x1+x2)/2,385)
    d.arrow([(1405,448),(1555,448)],ORANGE,'Énergie\nlumineuse',1480,385)
    d.text(1480,500,'Éclairer\nla zone',WHITE,22,True)
    d.block(510,650,'STOCKER','Batterie',YELLOW,stock=True)
    d.arrow([(720,470),(780,470),(780,688),(720,688)],YELLOW,'Énergie électrique\nCharge / décharge',795,600,both=True,lanchor='start')
    d.text(800,872,PIED_CONVENTION,BLUE,19)
    d.text(800,908,'Les fonctions sont dans les blocs ; les composants en dessous ; les formes d’énergie sur les flèches.',BLUE,18)
    d.save(C4/'5e/5e_C4.1/Images/chaines_energie_information_lampadaire.svg')


def jardin():
    d=Diagram('Jardin connecté : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' Les capteurs d’humidité transmettent les mesures à la carte qui décide et communique les données au réseau et à l’application. Les ordres pilotent les interfaces de puissance de la pompe et des électrovannes. Le panneau fournit de l’énergie électrique au régulateur de charge. La batterie, reliée au régulateur, stocke de l’énergie chimique. La pompe convertit l’énergie électrique en énergie cinétique : l’eau est mise en mouvement. Les électrovannes distribuent l’eau : leur actionneur reçoit de l’énergie électrique et ouvre ou ferme l’arrivée d’eau. Le circuit d’eau, séparé, va du réservoir à la pompe puis aux électrovannes et aux bacs. Une vanne commune arrose simultanément ; une vanne par bac permet une commande indépendante.',1165)
    d.section(95,"CHAÎNE D’INFORMATION — en haut (elle décide)",CYAN)
    d.block(100,120,'ACQUÉRIR','Capteurs d’humidité\nun par bac',CYAN)
    d.block(580,120,'TRAITER','Carte programmable\nCompare aux seuils',VIOLET,w=250)
    d.block(1160,120,'COMMUNIQUER','Module Wi-Fi et application\nMesures et courbes',GREEN,w=290)
    d.arrow([(310,158),(570,158)],CYAN,'Mesures',440,138)
    d.arrow([(830,158),(1150,158)],CYAN,'Données à afficher',990,138)
    d.arrow([(705,274),(705,304),(940,304),(940,380)],GREEN,'Ordres d’arrosage : l’ordre descend',960,288,dashed=True,lanchor='start')
    d.section(350,"CHAÎNE D’ÉNERGIE — en bas (elle obéit)",ORANGE)
    d.block(150,400,'CONVERTIR','Panneau solaire',VIOLET)
    d.block(495,400,'ALIMENTER','Régulateur de charge',YELLOW)
    d.block(835,400,'DISTRIBUER','Relais ou transistors\nCommande des actionneurs',CYAN)
    d.block(1190,400,'CONVERTIR','Électropompe',VIOLET)
    d.arrow([(12,438),(140,438)],ORANGE,'Énergie\nlumineuse',75,375)
    for a,b in [(360,485),(705,825),(1045,1180)]: d.arrow([(a,438),(b,438)],ORANGE,'Énergie\nélectrique',(a+b)/2,375)
    d.arrow([(1400,438),(1565,438)],ORANGE,'Énergie\ncinétique',1480,375)
    d.text(1480,497,'L’eau est mise\nen mouvement',WHITE,20,True)
    d.block(495,650,'STOCKER','Batterie 12 V',YELLOW,stock=True)
    d.arrow([(705,465),(760,465),(760,688),(705,688)],YELLOW,'Énergie électrique\nCharge / décharge',590,582,both=True)
    d.block(1190,650,'DISTRIBUER','Électrovanne(s)\n(ouvre ou ferme)',CYAN)
    d.arrow([(940,550),(940,688),(1180,688)],ORANGE,'Énergie électrique',1040,620)
    d.arrow([(1400,688),(1565,688)],ORANGE,'Énergie\ncinétique',1480,625)
    d.text(1480,746,'Ouvrir / fermer\nl’arrivée d’eau',WHITE,20,True)
    d.section(875,'CIRCUIT D’EAU — trajet de la matière, distinct des flèches d’énergie',CYAN)
    for x,txt in [(150,'Réservoir'),(550,'Pompe'),(975,'Électrovanne(s)'),(1430,'Bacs A, B, C')]: d.text(x,945,txt,WHITE,24,True)
    for a,b in [(245,445),(635,835),(1120,1300)]: d.arrow([(a,936),(b,936)],CYAN,'Eau',(a+b)/2,904)
    d.text(800,1005,'La pompe et les électrovannes sont les mêmes composants que dans la chaîne d’énergie.',BLUE,20)
    d.text(800,1050,'Vanne commune : arrosage simultané. Une vanne par bac : commande indépendante des bacs.',BLUE,20)
    d.text(800,1093,'Schéma de principe : les raccordements du régulateur et les interfaces dépendent du matériel choisi.',BLUE,18)
    d.text(800,1138,PIED_CONVENTION,BLUE,20)
    d.save(C4/'4e/4e_C4.1/Images/chaines_jardin_connecte.svg')


def _gabarit(muet=False, corrige=False):
    # corrige (18/11/2026, règle n°332 et contrôle D1) : la correction de l'activité 1 montre la chaîne complète —
    # composants, fonctions et énergies — à côté de la question muette.
    # muet (18/11/2026, décision de Pascal sur l'audit de 3e_C4.1) : l'élève de 3e ÉLABORE la chaîne — il trouve aussi
    # la fonction de chaque bloc ; la version à imprimer de la séquence ne la lui donne pas. La version avec les
    # fonctions reste celle du QCM.
    d=Diagram('Station autonome : élaborer son alimentation électrique' + (' — corrigé' if corrige else ''),
        ('La chaîne d’énergie complète de l’alimentation de la station. Le panneau solaire (CONVERTIR) reçoit l’énergie lumineuse et fournit de l’énergie électrique au régulateur de charge (ALIMENTER). Le régulateur charge et décharge la batterie 12 V (STOCKER), qui garde l’énergie sous forme chimique, et alimente le basculement secteur / batterie (DISTRIBUER), qui choisit la source ; l’alimentation secteur isolée en 12 V y arrive aussi. Le convertisseur 12 V → 5 V (ALIMENTER) fournit enfin la station en énergie électrique. L’ampoule et le haut-parleur, hors du périmètre, n’y figurent pas.') if corrige else ('En haut, le gabarit à compléter : cinq blocs vides reliés par des flèches, chacun avec sa fonction à écrire et son composant à placer. L’énergie entre par le premier bloc ; une flèche double (charge et décharge) relie deux blocs ; une alimentation secteur isolée de 12 volts arrive sur un autre bloc ; le dernier bloc fournit la station en 5 volts. En bas, la palette des sept composants : panneau solaire, ampoule, régulateur de charge, batterie 12 V — 40 Ah, haut-parleur, basculement des sources, convertisseur 12 V → 5 V. Deux composants ne vont dans aucun bloc : à toi de les trouver.') if muet else (
        'En haut, le gabarit à compléter ; en bas, la palette des composants. Gabarit : conversion solaire, régulation de charge, sélection de la source puis adaptation de tension vers les équipements de la station. La batterie est une branche de stockage reliée au régulateur, avec énergie chimique stockée et échanges électriques de charge et décharge. Une alimentation secteur isolée de 12 volts constitue une autre branche vers le sélecteur de source, utilisable quand le secteur est disponible. Cinq composants à placer : panneau (1), batterie (2), régulateur (3), convertisseur de tension (4) et basculement (5). L’ampoule et le haut-parleur sont hors du périmètre de cette alimentation ; ils seraient des récepteurs alimentés par elle.'),1080)
    d.text(800,88,'Corrigé : chaque composant à sa place, la fonction de chaque bloc, les énergies sur les flèches.' if corrige
           else 'À compléter : place les composants, écris la fonction de chaque bloc, puis nomme les énergies sur les flèches.' if muet
           else 'À compléter : associe les composants aux fonctions, puis nomme les énergies sur les flèches.',WHITE,22)
    d.section(145,'CORRIGÉ — fonctions, composants et énergies' if corrige else 'GABARIT — fonctions et composants à trouver' if muet
              else 'GABARIT — fonctions fournies, composants à choisir',ORANGE)
    VIDE='…………………'
    COMPOSANTS={1:'Panneau solaire',2:'Batterie 12 V — 40 Ah',3:'Régulateur de charge',4:'Convertisseur 12 V → 5 V',5:'Basculement des sources'}
    def comp(n): return COMPOSANTS[n] if corrige else '%d. ………………………' % n
    for x,f,n in [(155,'CONVERTIR',1),(500,'ALIMENTER',3),(850,'DISTRIBUER',5),(1200,'ALIMENTER',4)]: d.block(x,235,VIDE if muet else f,comp(n),YELLOW)
    ENERGIES=['Énergie\nlumineuse','Énergie\nélectrique','Énergie\nélectrique','Énergie\nélectrique','Énergie\nélectrique']
    for i,(a,b) in enumerate([(15,145),(365,490),(710,840),(1060,1190),(1410,1560)]): d.arrow([(a,273),(b,273)],ORANGE,ENERGIES[i] if corrige else 'Énergie\n…………',(a+b)/2,202)
    d.text(1490,440 if corrige else 340,'Alimenter\nla station',WHITE,21,True)
    d.block(500,490,VIDE if muet else 'STOCKER',comp(2),YELLOW,stock='Énergie …………\nstockée' if muet else True)
    d.arrow([(710,290),(760,290),(760,528),(710,528)],YELLOW,'Énergie\nélectrique\nCharge / décharge',772,420,both=True,lanchor='start')
    d.text(955,390,'Sélectionner la source',BLUE,18)
    d.text(1305,390,'12 V continu → 5 V continu',BLUE,18)
    d.block(850,650,'ALIMENTER','Alimentation secteur\nisolée : sortie 12 V continu',CYAN)
    d.arrow([(955,640),(955,406)],CYAN,'Énergie électrique\nSecteur disponible',1200,525)
    d.text(315,712,'Entrée secteur',BLUE,21)
    d.arrow([(440,704),(840,704)],CYAN,'Énergie électrique',635,744)
    d.section(820,'LES CINQ COMPOSANTS SONT PLACÉS — deux restent hors du périmètre' if corrige
              else 'PALETTE DES COMPOSANTS — sept composants, cinq à placer' if muet
              else 'PALETTE DES COMPOSANTS — cinq à placer, deux hors du périmètre',VIOLET)
    labels=['Panneau solaire','Régulateur de charge','Batterie 12 V — 40 Ah','Basculement des sources','Convertisseur 12 V → 5 V']
    if muet:   # le gabarit muet montre les sept composants : trouver les deux intrus fait partie du travail
        sept=['Panneau solaire','Ampoule','Régulateur de charge','Batterie 12 V — 40 Ah','Haut-parleur','Basculement des sources','Convertisseur 12 V → 5 V']
        for i,txt in enumerate(sept): d.text(200+i*400 if i<4 else 400+(i-4)*400,862 if i<4 else 897,txt,WHITE,19,True)
    elif not corrige:
        for i,txt in enumerate(labels): d.text(175+i*310,875,txt,WHITE,19,True)
    d.text(800,935,'Deux composants ne vont dans aucun bloc : à toi de les trouver.' if muet
           else 'Hors du périmètre de l’alimentation : ampoule et haut-parleur, qui en seraient des récepteurs.',BLUE,20)
    d.text(800,987,('Les branchements : le régulateur' if corrige else 'Justifie les branchements : le régulateur')+' contrôle la charge ; le sélecteur choisit la source disponible.',WHITE,20)
    d.text(800,1035,'Pendant une coupure du secteur, la batterie peut alimenter la station ; l’autonomie de 72 h reste à vérifier.',BLUE,19)
    d.save(C4/('3e/3e_C4.1/Images/chaine_energie_a_elaborer%s.svg' % ('_corrige' if corrige else '_muet' if muet else '')))


def gabarit():
    _gabarit()


def gabarit_muet():
    _gabarit(muet=True)


def gabarit_corrige():
    _gabarit(corrige=True)


def station():
    d=Diagram('Station d’alerte : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' La chaîne d’information acquiert une tension analogique simulant le vent sur A1, convertie par le CAN, et un signal logique du bouton sur D2. Le programme traite les mesures et l’acquittement. Le LCD, les voyants et le buzzer communiquent l’alerte à l’agent. Un ordre issu du traitement commande la distribution de l’énergie par les sorties de la carte et les interfaces des modules. L’alimentation USB fournit de l’énergie électrique ; les voyants et le buzzer la convertissent en énergies lumineuse et sonore. La présence d’un transistor intégré dépend du module. Aucune transmission mécanique séparée n’est nécessaire.',885)
    d.section(100,"CHAÎNE D’INFORMATION — en haut (elle décide)",CYAN)
    d.block(130,130,'ACQUÉRIR','Anémomètre simulé : A1\nBouton d’acquittement : D2',CYAN,w=300)
    d.text(280,308,'A1 : CAN 10 bits (0 à 1023)\nD2 : entrée logique (0 ou 1)',BLUE,19)
    d.block(660,130,'TRAITER','Microcontrôleur et programme\nSeuils et mémoire d’acquittement',VIOLET,w=300)
    d.block(1200,130,'COMMUNIQUER','Écran LCD, voyants, buzzer\nVers l’agent d’accueil',GREEN,w=300)
    d.arrow([(430,168),(650,168)],CYAN,'Données',540,148)
    d.arrow([(960,168),(1190,168)],CYAN,'Résultats / décisions',1070,148)
    d.arrow([(810,290),(810,365),(755,365),(755,470)],GREEN,'Ordres de commande : l’ordre descend et arrive sur DISTRIBUER',830,335,dashed=True,lanchor='start')
    # Deux lignes : d'un seul tenant, ce titre court jusqu'à x = 893, au-dessus de tout DISTRIBUER, et la flèche
    # d'ordre le traverse forcément (règle d'or n°315).
    d.section(398,"CHAÎNE D’ÉNERGIE — en bas (elle obéit)\n— signalisation lumineuse et sonore",ORANGE,)
    d.block(160,490,'ALIMENTER','USB de l’ordinateur\n5 V continu',YELLOW,w=240)
    d.block(610,490,'DISTRIBUER','Sorties de la carte et\ninterfaces des modules',CYAN,w=290)
    d.block(1120,490,'CONVERTIR','Voyants et buzzer',VIOLET,w=250)
    d.arrow([(15,528),(150,528)],ORANGE,'Énergie\nélectrique',80,465)
    d.arrow([(400,528),(600,528)],ORANGE,'Énergie\nélectrique',500,465)
    d.arrow([(900,528),(1110,528)],ORANGE,'Énergie\nélectrique',1005,465)
    d.arrow([(1370,510),(1565,510)],ORANGE,'Énergie lumineuse',1470,480)
    d.arrow([(1370,550),(1565,550)],ORANGE,'Énergie sonore',1470,589)
    d.text(1470,640,'Avertir l’agent',WHITE,22,True)
    d.text(755,663,'Shield Grove : raccordement\nInterface de commande : intégrée ou séparée selon le module',BLUE,19)
    d.text(800,748,'Un voyant ou un buzzer convertit de l’énergie et communique une information : deux points de vue sur le même composant.',BLUE,19)
    d.text(800,797,'Pas de transmission mécanique séparée nécessaire. Vérifier le câblage et les caractéristiques des modules utilisés.',BLUE,19)
    d.text(800,846,'L’information en haut, l’énergie en bas, la flèche d’ordre qui descend : la disposition montre qui commande.',BLUE,19)
    d.save(C9/'Images/chaine_info_energie_station.svg')



def ecall():
    # 4e_C4.4 (18/11/2026) : le QCM eCall passe au gabarit commun ; ses questions lisent cette chaîne (n°331)
    d=Diagram('eCall : la chaîne d’information d’une voiture qui appelle les secours',
        'En haut, la chaîne d’information. ACQUÉRIR : l’accéléromètre détecte le choc, le récepteur de positionnement par satellites (GNSS : GPS, Galileo) donne la position, le bouton SOS permet un appel à la main. TRAITER : le calculateur embarqué et son programme décident d’appeler. COMMUNIQUER : le module de téléphonie mobile et son antenne envoient l’alerte et le jeu de données minimal au centre 112 ; le micro et le haut-parleur permettent de parler aux secours. En bas, la chaîne d’énergie : la batterie 12 V du véhicule et une batterie de secours alimentent les capteurs, le calculateur et le module GSM.',860)
    d.section(100,"CHAÎNE D’INFORMATION — elle décide d’appeler",CYAN)
    d.block(130,130,'ACQUÉRIR','Accéléromètre : le choc\nRécepteur GNSS : la position\nBouton SOS : l’appel à la main',CYAN,w=320)
    d.block(660,130,'TRAITER','Calculateur embarqué\net son programme',VIOLET,w=300)
    d.block(1200,130,'COMMUNIQUER','Module GSM et antenne\nMicro et haut-parleur',GREEN,w=300)
    # étiquettes des flèches à 20 (et non 18) : le QCM affiche le schéma à 800 px de large au plus (⚠ minuscule)
    d.arrow([(450,168),(650,168)],CYAN)
    d.text(550,148,'Mesures',CYAN,20,role='flow')
    d.arrow([(960,168),(1190,168)],CYAN)
    d.text(1075,148,'Alerte et données',CYAN,20,role='flow')
    d.text(1350,330,'Vers le centre d’urgence 112\npar le réseau mobile',WHITE,20,True)
    d.section(420,"CHAÎNE D’ÉNERGIE — elle alimente",ORANGE)
    d.block(610,500,'ALIMENTER','Batterie 12 V du véhicule\nBatterie de secours',YELLOW,w=330)
    d.text(800,690,'Elle alimente les capteurs, le calculateur et le module GSM.',BLUE,20)
    d.text(800,790,'L’information en haut, l’énergie en bas : la chaîne d’information ne marche que si elle est alimentée.',BLUE,20)
    d.save(C4/'4e/4e_C4.4/Images/chaine_information_ecall.svg')

def trois_cas():
    """Planche de 3e_C9.2 : trois cas, une seule règle — l'ordre arrive TOUJOURS sur DISTRIBUER ; ce qui change, c'est le préactionneur
    (la sortie de la carte, un transistor intégré au module, une carte séparée), et cela se dit sous le bloc."""
    cas = [
        dict(titre='CAS 1 — NOTRE STATION : un voyant 5 V (≈ 20 mA) et un buzzer Grove', couleur=CYAN,
             traiter='Microcontrôleur (D4)', blocs=[('ALIMENTER', 'USB de l’ordinateur\n5 V continu', YELLOW),
                                                    ('DISTRIBUER', 'Sortie D4 de la carte\n(le préactionneur, c’est la broche)', CYAN),
                                                    ('CONVERTIR', 'Voyant et buzzer', VIOLET)],
             notes=['Voyant : la broche suffit (≈ 20 mA)', 'Buzzer Grove : transistor intégré au module'],
             sortie='Énergie\nlumineuse et sonore', action='Avertir\nl’agent',
             conclusion='➜ L’ordre arrive sur DISTRIBUER : ici la sortie de la carte, et le transistor intégré du buzzer.'),
        dict(titre='CAS 2 — ET SI C’ÉTAIT UN GYROPHARE 12 V (≈ 1 A) ?', couleur=ORANGE,
             traiter='Microcontrôleur (D4)', blocs=[('ALIMENTER', 'Alimentation 12 V\nséparée', YELLOW),
                                                    ('DISTRIBUER', 'Carte relais séparée\n(le préactionneur)', CYAN),
                                                    ('CONVERTIR', 'Gyrophare 12 V\n≈ 1 A', VIOLET)],
             notes=['Elle laisse passer l’énergie du 12 V :', 'un interrupteur commandé'],
             sortie='Énergie\nlumineuse', action='Signaler\nl’alerte',
             avertissement=['⚠ En direct sur la broche : destruction', '1 A = 50 × les 20 mA nominaux'],
             conclusion='➜ L’ordre arrive sur DISTRIBUER : ici une carte relais séparée.'),
        dict(titre='CAS 3 — ET SI LA STATION FERMAIT UN PORTAIL ANTICYCLONIQUE ?', couleur=VIOLET,
             traiter='Microcontrôleur (D4, D5)', blocs=[('ALIMENTER', 'Alimentation\ndu portail', YELLOW),
                                                        ('DISTRIBUER', 'Pont en H\n(carte de puissance séparée)', CYAN),
                                                        ('CONVERTIR', 'Moteur', VIOLET),
                                                        ('TRANSMETTRE', 'Réducteur et crémaillère\nvite et faible → lent et fort', GREEN)],
             notes=['Le préactionneur choisit aussi', 'le sens de rotation'],
             energies=['Énergie\nélectrique', 'Énergie\nélectrique', 'Énergie cinétique\nde rotation'], sortie='Énergie\ncinétique', action='Le vantail\nse ferme',
             pied='C’est parce que quelque chose se DÉPLACE qu’il faut TRANSMETTRE : allumer et sonner ne déplacent rien.',
             conclusion='➜ L’ordre arrive sur DISTRIBUER : ici un pont en H séparé, et la chaîne est complète.'),
    ]
    haut = 80 + len(cas) * 540 + 120
    d = Diagram('Où arrive la flèche d’ORDRE ? Trois cas, une seule règle : sur DISTRIBUER',
        CONVENTION + ' Trois bandes, une par cas, avec la même chaîne : l’ordre descend du bloc TRAITER de la chaîne d’information et arrive toujours sur le bloc DISTRIBUER de la chaîne d’énergie. '
        'Cas 1, notre station : DISTRIBUER est la sortie de la carte pour le voyant 5 V d’environ 20 milliampères, et un transistor intégré au module pour le buzzer Grove. '
        'Cas 2, un gyrophare 12 V d’environ 1 ampère : DISTRIBUER est une carte relais séparée, alimentée en 12 V séparés ; brancher le gyrophare directement sur la broche la détruirait, car un ampère vaut cinquante fois les vingt milliampères nominaux. '
        'Cas 3, un portail anticyclonique : DISTRIBUER est un pont en H séparé, qui choisit aussi le sens ; le moteur convertit l’électricité en rotation, puis TRANSMETTRE, réducteur et crémaillère, achemine ce mouvement jusqu’au vantail qui se ferme. '
        'La règle : l’ordre arrive toujours sur DISTRIBUER ; le préactionneur — sortie de la carte, transistor intégré au module ou carte séparée — se dit sous le bloc.', haut)
    for k, c in enumerate(cas):
        y0 = 80 + k * 540
        ye = y0 + 230
        d.section(y0, c['titre'], c['couleur'])
        d.block(480, y0 + 20, 'TRAITER', c['traiter'], VIOLET)
        d.arrow([(585, y0 + 148), (585, ye - 8)], GREEN, 'Ordre : l’ordre descend', 600, y0 + 176, dashed=True, lanchor='start')
        xs = [130 + i * 350 for i in range(len(c['blocs']))]
        for x, (f, comp, col) in zip(xs, c['blocs']):
            d.block(x, ye, f, comp, col)
        d.arrow([(15, ye + 38), (xs[0] - 10, ye + 38)], ORANGE, 'Énergie\nélectrique', 70, ye - 28)
        etiquettes = c.get('energies', ['Énergie\nélectrique'] * (len(xs) - 1))
        for i in range(len(xs) - 1):
            d.arrow([(xs[i] + 220, ye + 38), (xs[i + 1] - 10, ye + 38)], ORANGE, etiquettes[i], (xs[i] + 220 + xs[i + 1] - 10) / 2, ye - 28)
        xf = xs[-1] + 220
        d.arrow([(xf, ye + 38), (1570, ye + 38)], ORANGE, c['sortie'], (xf + 1570) / 2 - (30 if len(xs) == 4 else 0), ye - 28)
        d.text(1475, ye + 108, c['action'], WHITE, 22, True)
        for j, n in enumerate(c['notes']):
            d.text(xs[1] + 105, ye + 111 + 2 * 28 + 20 + j * 26, n, BLUE, 18)
        for j, n in enumerate(c.get('avertissement', [])):
            d.text(1180, ye + 190 + j * 26, n, RED, 18)
        if c.get('pied'):
            d.text(800, y0 + 472, c['pied'], BLUE, 19)
        d.text(800, y0 + 507, c['conclusion'], GREEN, 21, True)
    d.text(800, 80 + len(cas) * 540 + 25, 'La règle : l’ordre arrive TOUJOURS sur DISTRIBUER.', YELLOW, 25, True)
    d.text(800, 80 + len(cas) * 540 + 62, 'Le préactionneur — sortie de la carte, transistor intégré au module ou carte séparée — se dit sous le bloc.', WHITE, 20)
    d.save(C9 / 'Images/ordre_preactionneur_trois_cas.svg')


def book():
    d=Diagram('Book Train : chaîne d’énergie du déplacement',
        CONVENTION + ' Modèle fonctionnel simplifié du Book Train. Le réseau du bâtiment fournit de l’énergie électrique alternative (480 V ~) à un convertisseur 480 V ~ / 24 V ⎓, qui fournit de l’énergie électrique continue (24 V ⎓). L’armoire (contacteurs, relais, variateur) distribue cette énergie, modulée, au moteur, sur l’ordre qui part de COMMUNIQUER et descend. Le moteur électrique 24 V ⎓ convertit l’énergie électrique en énergie cinétique de rotation. Le réducteur et les galets transmettent le mouvement : énergie cinétique de translation, pour déplacer le wagonnet et sa nacelle. Les capteurs fournissent des comptes rendus à la chaîne d’information. Le 480 V est la tension habituelle des grands bâtiments américains, pas une valeur publiée par la bibliothèque.',765)
    d.section(100,"CHAÎNE D’INFORMATION — en haut (rappel)",CYAN)
    # L'ordre part de COMMUNIQUER, comme la leçon de 2.3 l'exige (« jamais d'ACQUÉRIR ni de TRAITER »), et non de TRAITER (22/12/2026)
    d.block(300,150,'TRAITER','Automate et programme',VIOLET,w=260)
    d.block(720,150,'COMMUNIQUER','Ordres au variateur',GREEN,w=260)
    d.arrow([(560,188),(710,188)],CYAN)
    d.arrow([(850,275),(850,325),(585,325),(585,430)],GREEN,'Ordres : démarrer, ralentir, arrêter',870,312,dashed=True,lanchor='start')
    d.arrow([(1265,415),(1265,112),(545,112),(545,142)],CYAN,'Comptes rendus des capteurs',1120,140,dashed=True)
    d.section(376,"CHAÎNE D’ÉNERGIE — en bas",ORANGE)
    d.block(135,450,'ALIMENTER','Convertisseur\n480 V ~ / 24 V ⎓',YELLOW,w=200)
    d.block(485,450,'DISTRIBUER','Armoire : contacteurs,\nrelais, variateur',CYAN,w=200)
    d.block(835,450,'CONVERTIR','Moteur électrique\n24 V ⎓',VIOLET,w=200)
    d.block(1185,450,'TRANSMETTRE','Réducteur\net galets',GREEN,w=220)
    d.text(80,625,'Source : réseau électrique du bâtiment',BLUE,20,anchor='start')
    d.arrow([(15,488),(125,488)],ORANGE,'Énergie électrique\nalternative (480 V ~)',15,412,lanchor='start')
    d.arrow([(335,488),(475,488)],ORANGE,'Énergie électrique\ncontinue (24 V ⎓)',405,412)
    d.arrow([(685,488),(825,488)],ORANGE,'Énergie électrique\ncontinue, modulée (24 V ⎓)',755,412)
    d.arrow([(1035,488),(1175,488)],ORANGE,'Énergie cinétique\nde rotation',1105,412)
    d.arrow([(1405,488),(1570,488)],ORANGE,'Énergie cinétique\nde translation',1488,412)
    d.text(1490,555,'Déplacer\nle wagonnet\net sa nacelle',WHITE,20,True)
    d.text(800,675,'Modèle fonctionnel : le 24 V ⎓ est publié par la bibliothèque ; le 480 V ~ est la tension habituelle des grands bâtiments américains.',BLUE,18)
    d.text(800,722,'Schéma original CC0 — séquence « Book Train » · convention : information en haut, énergie en bas, la flèche d’ordre descend.',BLUE,17)
    d.save(C4/'4e/4e_C4.1_book-train/Images/chaine_energie_book-train.svg')
    # Même schéma disponible depuis le dossier des fichiers modifiables.
    src=ROOT/C4/'4e/4e_C4.1_book-train/Images/chaine_energie_book-train.svg'
    (src.parent.parent/'fichiers_drawio/chaine_energie_book-train.svg').write_bytes(src.read_bytes())
    lot=src.parent.parent
    complete=(lot/'fichiers_drawio/chaine_energie_book-train.drawio').read_text(encoding='utf-8')
    template=ET.fromstring(complete)
    components={'Convertisseur\n480 V ~ / 24 V ⎓','Armoire : contacteurs,\nrelais, variateur','Moteur électrique\n24 V ⎓','Réducteur\net galets'}
    for cell in template.iter('mxCell'):
        if cell.get('value') in components:
            cell.set('value','Composant : ………………………')
        elif cell.get('value') in {'ALIMENTER','DISTRIBUER','CONVERTIR','TRANSMETTRE'}:
            cell.set('value','Fonction : ……………')
        elif cell.get('value','').startswith('Énergie'):
            cell.set('value','Énergie : ……………')
        elif cell.get('value','').startswith('Modèle fonctionnel'):   # la tension est à trouver : la note du modèle ne la dit pas ici
            cell.set('value','À toi : écris la fonction dans chaque bloc, le composant dessous, l’énergie sur chaque flèche.')
    blank=ET.tostring(template,encoding='unicode')+'\n'
    (lot/'fichiers_drawio/chaine_energie_a_completer.drawio').write_text(blank,encoding='utf-8')
    page=lot/'sequence_4e_C4.1-C4.2-C4.4_book-train.html'
    html=page.read_text(encoding='utf-8')
    inline=src.read_text(encoding='utf-8').rstrip('\n')
    ids=re.findall(r'\bid="([^"]+)"',inline)
    for ident in ids:
        inline=inline.replace(f'id="{ident}"',f'id="fig4{ident}"').replace(f'url(#{ident})',f'url(#fig4{ident})')
    inline=inline.replace('aria-labelledby="t d"','aria-labelledby="fig4t fig4d"')
    html,n=re.subn(r'<svg\b[^>]*aria-labelledby="fig4t fig4d"[^>]*>.*?</svg>',lambda _:inline,html,count=1,flags=re.S)
    if n!=1: raise RuntimeError('Figure 4 du Book Train introuvable')
    # Idempotence : pas de ligne vide entre la figure réinsérée et sa légende, quel que soit le nombre d'exécutions.
    html=re.sub(r'(</svg>)\s*\n(\s*<figcaption>Fig\. 4)',r'\1\n\2',html)
    def downloads(m):
        files=json.loads(m.group(1))
        files['chaine_energie_book-train.drawio']=complete
        files['chaine_energie_a_completer.drawio']=blank
        return 'var FICHIERS = '+json.dumps(files,ensure_ascii=False)+';'
    # n°332 : la correction de 2.2 montre le modèle complet, tel que le fichier draw.io le dessine
    html,n=incruster(html,src.read_text(encoding='utf-8'),'modele-energie')
    if n!=1: raise RuntimeError('Correction 2.2 du Book Train : emplacement du modèle introuvable')
    html,n=re.subn(r'var FICHIERS = (\{[^\n]*\});',downloads,html,count=1)
    if n!=1: raise RuntimeError('Fichiers incorporés du Book Train introuvables')
    page.write_text(html,encoding='utf-8')
    # Le QCM ne montre plus cette figure depuis le 22/12/2026 (elle portait le corrigé) : ses documents viennent de documents_qcm.py.


def _book_deux_chaines(complete):
    """Book Train : les deux chaînes, à lire PENDANT la question (règle d'or n°331, demande de Pascal du 15/11/2026 :
    « à cette question, l'élève ne visualise pas la chaîne d'énergie et d'information »).
    En ligne, comme toutes les chaînes du site (règle d'or n°376, 03/12/2026 — avant, une colonne : l'énergie se lisait
    de haut en bas). L'information en haut (trois blocs, de gauche à droite), l'énergie en bas (quatre blocs, de gauche à
    droite), l'ordre qui descend de COMMUNIQUER et arrive sur DISTRIBUER, par un trajet qui ne traverse aucun texte. La
    version des questions est muette sur les énergies (ce que 2.1 et 2.2 demandent) ; la version complète va dans la
    correction. Dès 1 000 px, la page la montre sur toute la largeur, au-dessus des questions ; au téléphone, elle
    s'agrandit au doigt."""
    W, H = 1640, 790
    if complete:
        entree = 'Réseau du bâtiment : énergie\nélectrique alternative (480 V ~)'
        energies = ['Énergie électrique\ncontinue (24 V ⎓)', 'Énergie électrique\ncontinue, modulée (24 V ⎓)',
                    'Énergie cinétique\nde rotation', 'Énergie cinétique\nde translation']
        resume = ('Les énergies sur les flèches : le réseau du bâtiment apporte de l’énergie électrique alternative (480 V ~) ; '
                  'ALIMENTER en fait de l’énergie électrique continue (24 V ⎓) ; DISTRIBUER la module sur ordre ; CONVERTIR la change '
                  'en énergie cinétique de rotation ; TRANSMETTRE la change en énergie cinétique de translation.')
    else:
        entree = 'Réseau du bâtiment\nénergie : ?'
        energies = ['énergie : ?'] * 4
        resume = 'Les flèches d’énergie portent un point d’interrogation : les énergies sont à trouver.'
    d = Diagram('Book Train : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' En haut, de gauche à droite, la chaîne d’information : ACQUÉRIR (terminal de commande, capteurs du rail) reçoit la demande du lecteur '
        'et la position du wagonnet ; TRAITER (automate et serveur, destination programmée) décide ; COMMUNIQUER (ordres au variateur, '
        'écran du comptoir) transmet. L’ordre descend de COMMUNIQUER et arrive sur DISTRIBUER. En bas, de gauche à droite, la chaîne d’énergie : '
        'ALIMENTER (convertisseur 480 V ~ / 24 V ⎓, rail qui alimente), DISTRIBUER (armoire : contacteurs, relais, variateur), '
        'CONVERTIR (moteur électrique 24 V ⎓), TRANSMETTRE (réducteur et galets), pour déplacer le wagonnet. ' + resume, H, W)
    # ── en haut : la chaîne d'information, de gauche à droite
    d.section(118, 'CHAÎNE D’INFORMATION — en haut : elle décide', CYAN)
    yi = 168                                     # le haut des blocs d'information
    d.arrow([(20, yi + 50), (220, yi + 50)], CYAN, 'Demande du lecteur,\nposition du wagonnet', 20, yi - 2, lanchor='start')
    xi = [(230, 'ACQUÉRIR', 'Terminal de commande\nCapteurs du rail', CYAN),
          (620, 'TRAITER', 'Automate et serveur\nDestination\nprogrammée', VIOLET),
          (1010, 'COMMUNIQUER', 'Ordres au variateur\nÉcran du comptoir', GREEN)]
    for x, f, comp, col in xi:
        d.block(x, yi, f, comp, col, w=230, csize=20)
    d.arrow([(466, yi + 38), (610, yi + 38)], CYAN)    # 6 px d'air au départ, 10 au bout : aucune pointe ne touche un bloc
    d.arrow([(856, yi + 38), (1000, yi + 38)], CYAN)
    # ── en bas : la chaîne d'énergie, de gauche à droite
    ye = 498                                     # le haut des blocs d'énergie
    xe, le = [230, 570, 910, 1250], 200          # quatre blocs de 200, des flèches entre eux
    cx_dist = xe[1] + le / 2
    # ── l'ordre descend : il sort de COMMUNIQUER par la droite, passe sous les composants, arrive sur DISTRIBUER
    yo = 360
    d.arrow([(1246, yi + 38), (1290, yi + 38), (1290, yo), (cx_dist, yo), (cx_dist, ye - 10)], GREEN,
            'Ordres : démarrer,\nralentir, arrêter', 1306, yi + 96, dashed=True, lanchor='start')
    d.section(396, 'CHAÎNE D’ÉNERGIE — en bas : elle obéit', ORANGE)
    ya, yl = ye + 38, ye - 52                    # la ligne des flèches ; la première ligne de leurs étiquettes
    d.arrow([(20, ya), (xe[0] - 10, ya)], ORANGE, entree, 20, yl, lanchor='start')
    for x, f, comp, col in zip(xe, ['ALIMENTER', 'DISTRIBUER', 'CONVERTIR', 'TRANSMETTRE'],
                               ['Convertisseur\n480 V ~ / 24 V ⎓\nRail qui alimente', 'Armoire :\ncontacteurs,\nrelais, variateur',
                                'Moteur électrique\n24 V ⎓', 'Réducteur\net galets'], [YELLOW, CYAN, VIOLET, GREEN]):
        d.block(x, ye, f, comp, col, w=le, csize=20)
    for i, lab in enumerate(energies):
        x0 = xe[i] + le + 6
        x1 = xe[i + 1] - 10 if i < 3 else W - 40
        d.arrow([(x0, ya), (x1, ya)], ORANGE, lab, (x0 + x1) / 2 if i < 3 else W - 14, yl, lanchor='middle' if i < 3 else 'end')
    d.text(W - 90, ye + 128, 'Déplacer\nle wagonnet', WHITE, 22, True)
    d.text(W / 2, H - 58, 'L’information en haut, l’énergie en bas : l’ordre descend.', BLUE, 18)
    d.text(W / 2, H - 28, 'Schéma original CC0 — séquence « Book Train ».', BLUE, 16)
    nom = 'chaines_book-train_complete.svg' if complete else 'chaines_book-train_question.svg'
    d.save(C4 / '4e/4e_C4.1_book-train/Images' / nom)


def book_deux_chaines():
    _book_deux_chaines(False)
    _book_deux_chaines(True)
    lot = ROOT / C4 / '4e/4e_C4.1_book-train'
    page = lot / 'sequence_4e_C4.1-C4.2-C4.4_book-train.html'
    html = page.read_text(encoding='utf-8')
    html, n = incruster(html, (lot / 'Images/chaines_book-train_question.svg').read_text(encoding='utf-8'), 'question')
    if n != 4: raise RuntimeError('Book Train : %d figure(s) de question au lieu de 4 (1.2, 1.3, 2.1, 2.2)' % n)
    html, n = incruster(html, (lot / 'Images/chaines_book-train_complete.svg').read_text(encoding='utf-8'), 'complete')
    if n != 1: raise RuntimeError('Book Train : la correction de 2.1 n’a pas son emplacement')
    page.write_text(html, encoding='utf-8')


def borne_velo():
    """La borne de vélos de Hangzhou, vue de l'intérieur (24/12/2026) : les deux chaînes que le film « Voyage dans la borne »
    construit sous lui, bloc par bloc (`_outils/film_3d/films/borne_velo/film.json`, clé « chaine »). L'exemple travaillé qui ouvre
    la séance 2 du Book Train : un autre objet, les mêmes sept fonctions. Même disposition que le Book Train (n°6, 310, 376),
    mais basse, pour tenir à l'écran en même temps que le film. Chaque morceau porte `data-id` : le lecteur du film
    (`_ressources-communes/film3d/film3d.js`) le montre quand la voix en parle ; sans JavaScript, tout est là."""
    W, H = 1640, 420
    d = Diagram('La borne de vélos : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' En haut, de gauche à droite, la chaîne d’information : la carte de l’élève donne le numéro 27 ; ACQUÉRIR (lecteur de carte) ; '
        'TRAITER (carte de commande, avec la liste des abonnés) ; COMMUNIQUER (ordre au relais, écran). L’ordre « libérer le vélo » descend de COMMUNIQUER et '
        'arrive sur DISTRIBUER. En bas, de gauche à droite, la chaîne d’énergie : le réseau électrique apporte de l’énergie électrique ; ALIMENTER (alimentation) ; '
        'DISTRIBUER (relais) ; CONVERTIR (moteur électrique) change l’énergie électrique en énergie cinétique de rotation ; TRANSMETTRE (pignon et crémaillère) '
        'la change en énergie cinétique de translation, pour soulever le pêne : le vélo est libre.', H, W)
    d.parts.clear()                                  # le titre reste dans <title> : la page le dit déjà au-dessus du film

    def dire(x, y, texte, couleur, ancre='middle'):  # 20 px : au moins 10 px à l'écran dès que la page donne 820 px au schéma
        d.text(x, y, texte, couleur, 20, anchor=ancre, role='flow')

    def morceau(nom, *gestes):
        d.parts.append('<g data-id="%s">' % nom)
        for g in gestes: g()
        d.parts.append('</g>')
    yi, ye = 34, 262                                 # le haut des blocs d'information, puis d'énergie
    ai, ae = yi + 38, ye + 38                        # la ligne des flèches
    d.text(20, yi + 74, 'INFORMATION', CYAN, 22, True, anchor='start'); d.text(20, yi + 102, 'elle décide', CYAN, 20, anchor='start')
    d.text(20, ye + 74, 'ÉNERGIE', ORANGE, 22, True, anchor='start'); d.text(20, ye + 102, 'elle agit', ORANGE, 20, anchor='start')
    morceau('carte', lambda: d.arrow([(20, ai), (220, ai)], CYAN), lambda: dire(20, ai - 45, 'Ta carte :\nle n° 27', CYAN, 'start'))
    morceau('acquerir', lambda: d.block(230, yi, 'ACQUÉRIR', 'Lecteur de carte', CYAN, w=230, csize=20))
    morceau('numero', lambda: d.arrow([(466, ai), (610, ai)], CYAN), lambda: dire(538, ai - 45, 'n° 27, écrit\navec 0 et 1', CYAN))
    morceau('traiter', lambda: d.block(620, yi, 'TRAITER', 'Carte de commande\net liste des abonnés', VIOLET, w=230, csize=20))
    morceau('oui', lambda: d.arrow([(856, ai), (1000, ai)], CYAN), lambda: dire(928, ai - 45, 'abonné :\noui', CYAN))
    morceau('communiquer', lambda: d.block(1010, yi, 'COMMUNIQUER', 'Ordre au relais\nÉcran de la borne', GREEN, w=230, csize=20))
    xe, le = [230, 570, 910, 1250], 200
    morceau('ordre', lambda: d.arrow([(1246, ai), (1290, ai), (1290, 208), (xe[1] + le / 2, 208), (xe[1] + le / 2, ye - 10)], GREEN, dashed=True),
            lambda: dire(1306, ai + 40, 'Ordre :\nlibérer le vélo', GREEN, 'start'))
    morceau('reseau', lambda: d.arrow([(20, ae), (xe[0] - 10, ae)], ORANGE), lambda: dire(20, ae - 45, 'Réseau électrique :\nénergie électrique', ORANGE, 'start'))
    for i, (nom, f, comp, col) in enumerate([('alimenter', 'ALIMENTER', 'Alimentation', YELLOW), ('distribuer', 'DISTRIBUER', 'Relais', CYAN),
                                             ('convertir', 'CONVERTIR', 'Moteur électrique', VIOLET), ('transmettre', 'TRANSMETTRE', 'Pignon\net crémaillère', GREEN)]):
        morceau(nom, lambda: d.block(xe[i], ye, f, comp, col, w=le, csize=20))
    for nom, i, lab in (('electrique', 0, 'énergie\nélectrique'), ('passe', 1, 'énergie\nélectrique'), ('rotation', 2, 'énergie cinétique\nde rotation')):
        morceau(nom, lambda: d.arrow([(xe[i] + le + 6, ae), (xe[i + 1] - 10, ae)], ORANGE), lambda: dire(xe[i] + le + 68, ae - 45, lab, ORANGE))
    morceau('action', lambda: d.arrow([(xe[3] + le + 6, ae), (W - 20, ae)], ORANGE), lambda: dire(xe[3] + le + 88, ae - 45, 'énergie cinétique\nde translation', ORANGE),
            lambda: d.text(W - 98, ae + 40, 'Soulever le pêne :\nle vélo est libre', WHITE, 20, True))
    d.save(C4 / '4e/4e_C4.1_book-train/Images/chaines_borne-velo.svg')


def circuit_eau(d, y, etapes):
    """Le circuit d'eau, à part : l'eau est de la matière, pas de l'énergie (n°310, piège 4)."""
    d.section(y, 'CIRCUIT D’EAU — trajet de la matière, distinct des flèches d’énergie', CYAN)
    xs = [x for x, _ in etapes]
    for x, txt in etapes:
        d.text(x, y + 70, txt, WHITE, 24, True)
    for (a, ta), (b, tb) in zip(etapes, etapes[1:]):
        g = a + len(ta) * 24 * .58 / 2 + 20
        h = b - len(tb) * 24 * .58 / 2 - 20
        d.arrow([(g, y + 61), (h, y + 61)], CYAN, 'Eau', (g + h) / 2, y + 41)


def jardin_programme():
    """4e_C9.1 (le jardin qu'on programme) : le même jardin que 4e_C4.1, vu depuis le programme — deux entrées
    (l'humidité, l'heure), une pompe 12 V commandée par un relais. Fichier distinct de celui de 4e_C4.1."""
    d=Diagram('Jardin connecté : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' En haut, la chaîne d’information. Deux entrées arrivent à ACQUÉRIR : l’humidité du sol, grandeur physique lue par le capteur d’humidité, et l’heure, donnée par l’horloge de la carte, sans capteur. '
        'Une flèche « Mesures » mène à TRAITER : la carte et son programme, qui compare les mesures aux seuils et décide. '
        'Une flèche « Décision » mène à COMMUNIQUER : l’écran ou la console affiche POMPE ON ou POMPE OFF, avec un voyant, vers le jardinier. '
        'L’ordre descend de TRAITER et arrive sur DISTRIBUER. '
        'En bas, la chaîne d’énergie. L’énergie électrique entre dans ALIMENTER : une alimentation 12 V séparée, pas l’USB de la carte. L’énergie électrique passe à DISTRIBUER : le relais, le préactionneur. '
        'Puis à CONVERTIR : la pompe 12 V, dont le moteur entraîne la turbine. Elle fournit de l’énergie cinétique : l’eau est mise en mouvement. '
        'TRANSMETTRE est dessiné en pointillés, grisé : cette fonction est absente, car la pompe met elle-même l’eau en mouvement, sans mécanisme entre le moteur et la turbine. '
        'Le circuit d’eau, à part, va du réservoir à la pompe puis au sol du jardin : l’eau est de la matière, pas de l’énergie. '
        'Pourquoi un relais : la pompe 12 V demande bien plus de courant qu’une broche de la carte n’en fournit ; le relais reçoit l’ordre et laisse passer l’énergie de l’alimentation, il n’en fabrique pas. '
        'Avec un simple voyant, la broche de la carte suffirait : l’ordre arrive toujours sur DISTRIBUER.',1075)
    d.section(95,"CHAÎNE D’INFORMATION — en haut (elle décide)",CYAN)
    d.block(200,130,'ACQUÉRIR','Capteur d’humidité\net horloge de la carte',CYAN,w=230)
    d.block(600,130,'TRAITER','Carte et son programme\ncompare les mesures aux seuils\net décide',VIOLET,w=280)
    d.block(1060,130,'COMMUNIQUER','Écran ou console\nPOMPE ON / OFF et voyant\nvers le jardinier',GREEN,w=300)
    d.arrow([(15,150),(190,150)],CYAN,'Humidité du sol',20,138,lanchor='start')
    d.arrow([(15,192),(190,192)],CYAN,'Heure',20,180,lanchor='start')
    d.arrow([(430,168),(590,168)],CYAN,'Mesures',510,148)
    d.arrow([(880,168),(1050,168)],CYAN,'Décision',965,148)
    d.arrow([(740,315),(740,372),(605,372),(605,450)],GREEN,'Ordre : l’ordre descend',755,357,dashed=True,lanchor='start')
    d.section(400,"CHAÎNE D’ÉNERGIE — en bas (elle obéit)",ORANGE)
    d.block(150,460,'ALIMENTER','Alimentation 12 V séparée\npas l’USB de la carte',YELLOW)
    d.block(500,460,'DISTRIBUER','Relais\nle préactionneur',CYAN)
    d.block(850,460,'CONVERTIR','Pompe 12 V\nmoteur et turbine',VIOLET)
    d.arrow([(15,498),(140,498)],ORANGE,'Énergie\nélectrique',77,435)
    for a,b in [(360,490),(710,840)]: d.arrow([(a,498),(b,498)],ORANGE,'Énergie\nélectrique',(a+b)/2,435)
    d.arrow([(1060,498),(1565,498)],ORANGE,'Énergie\ncinétique',1300,435)
    d.text(1495,560,'Mettre l’eau\nen mouvement',WHITE,22,True)
    d.absent(1135,535,'TRANSMETTRE','Absente : la pompe met\nelle-même l’eau en mouvement')
    circuit_eau(d,745,[(200,'Réservoir'),(620,'Pompe'),(1080,'Sol du jardin')])
    d.text(800,895,'Pourquoi un relais ? La pompe 12 V demande bien plus de courant qu’une broche de la carte n’en fournit.',BLUE,19)
    d.text(800,935,'Le relais reçoit l’ordre et laisse passer l’énergie de l’alimentation : il distribue, il ne fabrique rien.',BLUE,19)
    d.text(800,975,'Avec un simple voyant, la broche de la carte suffirait : l’ordre arrive toujours sur DISTRIBUER.',BLUE,19)
    d.text(800,1035,PIED_CONVENTION,BLUE,20)
    d.save(C9_4E/'Images/chaines_jardin_programme.svg')


def arrosage():
    """4e_C6.2 (arrosage automatique) : le prototype du lot, alimenté par une pile ; la pile stocke l'énergie (STOCKER)."""
    d=Diagram('Arrosage automatique : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' En haut, la chaîne d’information. L’humidité du sol entre dans ACQUÉRIR : le capteur d’humidité du sol. '
        'Une flèche « Mesure » mène à TRAITER : la carte Arduino et son programme, qui compare l’humidité au seuil. '
        'Une flèche « État du sol » mène à COMMUNIQUER : l’écran LCD affiche l’état du sol. '
        'L’ordre descend de TRAITER et arrive sur DISTRIBUER. '
        'En bas, la chaîne d’énergie. STOCKER : la pile, en très basse tension ; sous elle, l’énergie chimique stockée. '
        'L’énergie électrique passe à DISTRIBUER : le relais. Puis à CONVERTIR : la petite pompe, dont le moteur entraîne la turbine. '
        'Elle fournit de l’énergie cinétique : l’eau est mise en mouvement. '
        'TRANSMETTRE est dessiné en pointillés, grisé : cette fonction est absente, car la pompe met elle-même l’eau en mouvement. '
        'Le circuit d’eau, à part, va du réservoir à la pompe puis au pot de la plante : l’eau est de la matière, pas de l’énergie. '
        'Le programme relie les deux chaînes : il lit le capteur, compare au seuil et donne l’ordre au relais.',985)
    d.section(95,"CHAÎNE D’INFORMATION — en haut (elle décide)",CYAN)
    d.block(200,130,'ACQUÉRIR','Capteur d’humidité\ndu sol',CYAN,w=230)
    d.block(600,130,'TRAITER','Carte Arduino et programme\ncompare l’humidité au seuil',VIOLET,w=280)
    d.block(1100,130,'COMMUNIQUER','Écran LCD\nl’état du sol',GREEN,w=260)
    d.arrow([(15,168),(190,168)],CYAN,'Humidité\ndu sol',20,123,lanchor='start')
    d.arrow([(430,168),(590,168)],CYAN,'Mesure',510,148)
    d.arrow([(880,168),(1090,168)],CYAN,'État du sol',985,148)
    d.arrow([(740,290),(740,372),(605,372),(605,450)],GREEN,'Ordre : l’ordre descend',755,357,dashed=True,lanchor='start')
    d.section(400,"CHAÎNE D’ÉNERGIE — en bas (elle obéit)",ORANGE)
    d.block(150,460,'STOCKER','Pile\ntrès basse tension',YELLOW,stock=True)
    d.block(500,460,'DISTRIBUER','Relais',CYAN)
    d.block(850,460,'CONVERTIR','Petite pompe\nmoteur et turbine',VIOLET)
    for a,b in [(360,490),(710,840)]: d.arrow([(a,498),(b,498)],ORANGE,'Énergie\nélectrique',(a+b)/2,435)
    d.arrow([(1060,498),(1565,498)],ORANGE,'Énergie\ncinétique',1300,435)
    d.text(1495,560,'Mettre l’eau\nen mouvement',WHITE,22,True)
    d.absent(1135,535,'TRANSMETTRE','Absente : la pompe met\nelle-même l’eau en mouvement')
    circuit_eau(d,745,[(200,'Réservoir'),(620,'Pompe'),(1080,'Pot de la plante')])
    d.text(800,895,'Le programme relie les deux chaînes : il lit le capteur, compare au seuil et donne l’ordre au relais.',BLUE,19)
    d.text(800,945,PIED_CONVENTION,BLUE,20)
    d.save(C6/'Images/schema_chaines_arrosage.svg')


def barriere():
    """5e_C9.1 (la boîte étiquetée) : la variable places décide ; la barrière est l'action, hors de la chaîne.
    Le banc reprend celui de la séance 3 (10, 32, 0)."""
    d=Diagram('Barrière du Cyclone : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' Ta variable places commande un objet réel. '
        'En haut, la chaîne d’information. ACQUÉRIR : le compteur des montées et des descentes. Une flèche « Données » mène à TRAITER : le programme et sa variable places, avec la règle SI places est plus grand que 0, OUVRIR, SINON, FERMER. '
        'Une flèche « Décision » mène à COMMUNIQUER : le panneau COMPLET, allumé quand la barrière est fermée. '
        'L’ordre descend de TRAITER et arrive sur DISTRIBUER. '
        'En bas, la chaîne d’énergie. L’énergie électrique entre dans ALIMENTER : une alimentation en très basse tension. L’énergie électrique passe à DISTRIBUER : la commande du moteur, dans les deux sens. '
        'Puis à CONVERTIR : le moteur électrique, qui fournit de l’énergie cinétique à TRANSMETTRE : le réducteur, lent et fort. '
        'L’énergie cinétique sort de la chaîne : ouvrir ou fermer la barrière. '
        'À droite, le banc de tests et le résultat attendu : places égale 10, barrière ouverte ; places égale 32, ouverte ; places égale 0, fermée, c’est le cas limite. '
        'Le programme est réglé quand les trois tests passent, cas limite compris.',835)
    d.text(800,88,'Ta variable places commande un objet réel.',WHITE,22)
    d.section(140,"CHAÎNE D’INFORMATION — en haut (elle décide)",CYAN)
    d.block(60,170,'ACQUÉRIR','Compteur des montées\net des descentes',CYAN,w=230)
    d.block(450,170,'TRAITER','Programme : variable places\nSI places > 0 : OUVRIR\nSINON : FERMER',VIOLET,w=280)
    d.block(880,170,'COMMUNIQUER','Panneau « COMPLET »\nallumé si fermé',GREEN,w=240)
    d.arrow([(290,208),(440,208)],CYAN,'Données',365,188)
    d.arrow([(730,208),(870,208)],CYAN,'Décision',800,188)
    d.panel(1180,120,390,262,GREEN)
    d.text(1375,160,'LE BANC DE TESTS',GREEN,21,True)
    d.text(1200,200,'places = 10 → OUVERTE',WHITE,19,anchor='start')
    d.text(1200,235,'places = 32 → OUVERTE',WHITE,19,anchor='start')
    d.text(1200,270,'places = 0 → FERMÉE',YELLOW,19,True,anchor='start')
    d.text(1200,298,'le cas limite : zéro pile',YELLOW,18,anchor='start')
    d.text(1200,335,'Réglé = les trois tests passent,\ncas limite compris.',BLUE,18,anchor='start')
    d.arrow([(590,352),(590,480)],GREEN,'Ordre : l’ordre descend',605,420,dashed=True,lanchor='start')
    d.section(425,"CHAÎNE D’ÉNERGIE — en bas (elle obéit)",ORANGE)
    d.block(135,490,'ALIMENTER','Alimentation\ntrès basse tension',YELLOW)
    d.block(485,490,'DISTRIBUER','Commande du moteur\n(dans les deux sens)',CYAN)
    d.block(835,490,'CONVERTIR','Moteur électrique',VIOLET)
    d.block(1185,490,'TRANSMETTRE','Réducteur\nlent et fort',GREEN)
    d.arrow([(15,528),(125,528)],ORANGE,'Énergie\nélectrique',70,465)
    d.arrow([(345,528),(475,528)],ORANGE,'Énergie\nélectrique',410,465)
    d.arrow([(695,528),(825,528)],ORANGE,'Énergie\nélectrique',760,465)
    d.arrow([(1045,528),(1175,528)],ORANGE,'Énergie\ncinétique',1110,465)
    d.arrow([(1395,528),(1570,528)],ORANGE,'Énergie\ncinétique',1483,465)
    d.text(1490,595,'Ouvrir ou\nfermer la\nbarrière',WHITE,22,True)
    d.text(800,705,'Ta variable places est dans TRAITER : c’est elle qui décide, la barrière obéit.',WHITE,20)
    d.text(800,750,'À toi de lire : que fait la barrière si places vaut exactement 0 ? Pourquoi ce test est-il le plus important ?',BLUE,19)
    d.text(800,800,PIED_CONVENTION,BLUE,19)
    d.save(C9_5E/'Images/barriere_cyclone_condition.svg')



def volet():
    # Les cinq conversions, lot 3e (17/11/2026) : le vérin en situation. Corrigé du défi « volet anti-cyclone » de
    # 3e_C4.1 — un vérin électrique ferme le volet de la station quand le vent dépasse le seuil.
    d=Diagram('Volet anti-cyclone : l’information (en haut) commande l’énergie (en bas)',
        CONVENTION + ' En haut, l’anémomètre acquiert la vitesse du vent ; la carte la compare au seuil de 100 km/h et communique un ordre de fermeture. En bas, la batterie de la station alimente ; un relais, commandé par la carte, distribue l’énergie électrique au vérin électrique, qui la convertit en énergie mécanique : sa tige sort ; le bras et les charnières transmettent ce mouvement au volet, qui se ferme.',
        h=800)
    d.section(95,"CHAÎNE D’INFORMATION — en haut (elle décide)",CYAN)
    d.block(160,125,'ACQUÉRIR','Anémomètre',CYAN,w=230)
    d.block(570,125,'TRAITER','Carte : vent > 100 km/h ?\nAlors fermer',VIOLET,w=290)
    d.block(1040,125,'COMMUNIQUER','Sortie de commande\nde la carte',GREEN,w=250)
    d.arrow([(390,163),(560,163)],CYAN,'Vitesse du vent',475,143)
    d.arrow([(860,163),(1030,163)],CYAN,'Décision',945,143)
    d.arrow([(1165,282),(1165,322),(595,322),(595,400)],GREEN,'Ordre de fermeture : l’ordre descend',1180,307,dashed=True,lanchor='start')
    d.section(352,"CHAÎNE D’ÉNERGIE — en bas (elle obéit)",ORANGE)
    d.block(150,410,'ALIMENTER','Batterie 12 V\nde la station',YELLOW,w=220,stock=True)
    d.block(480,410,'DISTRIBUER','Relais commandé\npar la carte',CYAN,w=230)
    d.block(830,410,'CONVERTIR','Vérin électrique\n(un moteur et une vis)',VIOLET,w=240)
    d.block(1190,410,'TRANSMETTRE','Bras et charnières\ndu volet',GREEN,w=240)
    d.arrow([(370,448),(470,448)],ORANGE,'Énergie\nélectrique',420,385)
    d.arrow([(710,448),(820,448)],ORANGE,'Énergie\nélectrique',765,385)
    d.arrow([(1070,448),(1180,448)],ORANGE,'Énergie\nmécanique',1125,385)
    d.arrow([(1430,448),(1555,448)],ORANGE,'Énergie\nmécanique',1492,385)
    d.text(1492,510,'Fermer\nle volet',WHITE,22,True)
    d.text(800,650,'Le vérin électrique : un moteur fait tourner une vis, la vis fait sortir la tige.',BLUE,19)
    d.text(800,690,'Électrique → mécanique : la tige pousse le volet. On dit aussi cinétique, pour le mouvement.',BLUE,19)
    d.text(800,750,PIED_CONVENTION,BLUE,19)
    d.save(C4/'3e/3e_C4.1/Images/chaine_volet_anticyclone.svg')

def ventilateur():
    """5e_C4.1, corrigé du défi maison (n°336) : la chaîne d'énergie du ventilateur, l'exemple 1. Faite main jusqu'au
    03/12/2026, en colonne ; redessinée EN LIGNE par ce générateur (règle d'or n°376 : une chaîne se lit de gauche à
    droite, comme au brevet). Une partie de l'énergie se perd en chaleur : une flèche en pointillés, à part."""
    W, H = 1640, 560
    d = Diagram('Exemple : la chaîne d’énergie du ventilateur',
        'Chaîne d’énergie à lire de gauche à droite. En entrée, l’énergie électrique du réseau. Premier bloc ALIMENTER : la prise '
        'et le câble ; flèche : énergie électrique. Deuxième bloc DISTRIBUER : l’interrupteur et le sélecteur de vitesse ; flèche : '
        'énergie électrique. Troisième bloc CONVERTIR : le moteur électrique ; une flèche en pointillés part vers le bas : de '
        'l’énergie thermique perdue, le moteur chauffe ; flèche suivante : énergie cinétique, la rotation. Quatrième bloc '
        'TRANSMETTRE : l’axe et l’hélice ; flèche de sortie : énergie cinétique. L’action finale : brasser l’air.', H, W)
    y, xe, le = 190, [250, 590, 930, 1270], 210
    ya, yl = y + 38, y - 52
    d.arrow([(20, ya), (xe[0] - 10, ya)], ORANGE, 'Énergie électrique\ndu réseau', 20, yl, lanchor='start')
    for x, f, comp, col in zip(xe, ['ALIMENTER', 'DISTRIBUER', 'CONVERTIR', 'TRANSMETTRE'],
                               ['La prise\net le câble', 'L’interrupteur,\nle sélecteur de vitesse', 'Le moteur\nélectrique',
                                'L’axe et l’hélice'], [YELLOW, CYAN, VIOLET, GREEN]):
        d.block(x, y, f, comp, col, w=le, csize=20)
    for i, lab in enumerate(['Énergie\nélectrique', 'Énergie\nélectrique', 'Énergie cinétique\n(rotation)']):
        x0, x1 = xe[i] + le + 6, xe[i + 1] - 10
        d.arrow([(x0, ya), (x1, ya)], ORANGE, lab, (x0 + x1) / 2, yl)
    d.arrow([(xe[3] + le + 6, ya), (W - 40, ya)], ORANGE, 'Énergie\ncinétique', W - 14, yl, lanchor='end')
    d.text(W - 90, y + 128, 'Brasser l’air', WHITE, 22, True)
    # la chaleur perdue : à part, en pointillés, sous le bloc CONVERTIR, à droite de son composant
    d.arrow([(xe[2] + le - 20, y + 82), (xe[2] + le - 20, y + 210)], ORANGE, 'Énergie thermique perdue\n(le moteur chauffe)',
            xe[2] + le - 4, y + 178, dashed=True, lanchor='start')
    d.text(W / 2, H - 58, 'La fonction dans le bloc · le composant dessous · la forme d’énergie sur chaque flèche.', BLUE, 18)
    d.text(W / 2, H - 28, 'Schéma original CC0 — séquence « Lampadaire intelligent », défi maison.', BLUE, 16)
    d.save(C4 / '5e/5e_C4.1/Images/chaine_ventilateur_corrige.svg')


FIGURES = {f.__name__: f for f in (lampadaire, jardin, gabarit, gabarit_muet, gabarit_corrige, station, ecall, trois_cas, book, jardin_programme, arrosage, barriere, book_deux_chaines, borne_velo, volet, ventilateur)}

if __name__=='__main__':
    import sys
    noms = sys.argv[1:] or list(FIGURES)
    inconnus = [n for n in noms if n not in FIGURES]
    if inconnus:
        sys.exit('Figure inconnue : ' + ', '.join(inconnus) + ' — figures : ' + ', '.join(FIGURES))
    for n in noms: FIGURES[n]()
