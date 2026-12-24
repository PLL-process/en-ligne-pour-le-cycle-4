#!/usr/bin/env python3
"""N°395 : contrôle ciblé des libellés de tests binaires dans les sources structurées.

Analyse les choix explicitement liés à un losange SVG par data-sac, les graphes
JSON noeuds/etiquettes, et les collections de tests identifiées des deux ateliers
Toulouse et capteur confort. Ne prétend pas interpréter tout SVG, script, PDF,
capture, texte libre ou dessin externe. La revue graphique et logique reste
obligatoire. Les textes de code/les valeurs techniques ne sont pas modifiés.
"""
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
import argparse
import json
import re
import sys


class Sources(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.schemas, self.graphs, self.inputs = [], [], []
        self.shapes, self.labels = {}, {}
        self.label = None
        self.script = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'data-sac' in a:
            try: self.schemas.append(json.loads(a['data-sac']))
            except (TypeError, ValueError): pass
        if tag in ('polygon', 'path', 'rect') and a.get('id'):
            self.shapes[a['id']] = (tag, a)
        if tag == 'input' and a.get('type') == 'radio':
            self.inputs.append(a)
        if tag == 'label' and a.get('for'):
            self.label = (a['for'], [])
        if tag == 'script' and a.get('type') == 'application/json':
            self.script = []

    def handle_data(self, data):
        if self.label is not None: self.label[1].append(data)
        if self.script is not None: self.script.append(data)

    def handle_endtag(self, tag):
        if tag == 'label' and self.label is not None:
            self.labels[self.label[0]] = ' '.join(''.join(self.label[1]).split())
            self.label = None
        if tag == 'script' and self.script is not None:
            try: self.graphs.append(json.loads(''.join(self.script)))
            except ValueError: pass
            self.script = None


def est_losange(shape):
    if not shape: return False
    tag, a = shape
    if tag != 'polygon': return False
    vals = [float(x) for x in re.findall(r'[-+]?\d*\.?\d+', a.get('points', ''))]
    pts = list(zip(vals[::2], vals[1::2]))
    if len(pts) == 5 and pts[0] == pts[-1]: pts.pop()
    if len(pts) != 4: return False
    xs, ys = zip(*pts)
    l,r,t,b = min(xs),max(xs),min(ys),max(ys)
    if r-l < 20 or b-t < 20: return False
    expected=[((l+r)/2,t),(r,(t+b)/2),((l+r)/2,b),(l,(t+b)/2)]
    return all(any(abs(x-u)<=max(2,(r-l)*.12) and abs(y-v)<=max(2,(b-t)*.12) for x,y in pts) for u,v in expected)


def question(texte):
    """Un test visuel fermé porte le signe interrogatif. Pas une règle de syntaxe du code."""
    return isinstance(texte, str) and texte.rstrip().endswith('?')


def audit(path, source):
    d=Sources(); d.feed(source); ret=[]
    # ID de groupe et valeur radio stables ; seule l'étiquette visible est évaluée.
    byname=defaultdict(list)
    for a in d.inputs: byname[a.get('name')].append(a)
    for conf in d.schemas:
        if not isinstance(conf,dict): continue
        pairs=dict(conf.get('cases') or {})
        if conf.get('auto')=='miroir':
            for a in d.inputs:
                if a.get('data-miroir'): pairs[a['data-miroir']]=a.get('name')
        for ident,field in pairs.items():
            shape=d.shapes.get(ident) or d.shapes.get(ident+'-cadre')
            if not est_losange(shape): continue
            for a in byname.get(field, []):
                t=a.get('data-texte') or d.labels.get(a.get('id'),a.get('value',''))
                ret.append((ident+':'+str(a.get('id')),t))
    for graph in d.graphs:
        if not isinstance(graph,dict) or not isinstance(graph.get('noeuds'),dict) or not isinstance(graph.get('etiquettes'),dict):continue
        for ident, n in graph['noeuds'].items():
            if not isinstance(n,dict) or n.get('forme') not in ('diamond','losange','decision'): continue
            for op in n.get('choix') or [n.get('texte')]:
                val=graph['etiquettes'].get(op,[op])
                label=val[0] if isinstance(val,list) and val else val
                ret.append((str(graph.get('code'))+':'+ident+':'+str(op),label))
    name=Path(path).name
    if name=='atelier_toulouse_algorigrammes.html':
        motif=r"\bT\s*\(\s*'([^']+)'\s*,\s*'([^']+)'|\bkind\s*:\s*'test'\s*,\s*label\s*:\s*'([^']+)'|\blabel\s*:\s*'([^']+)'\s*,\s*kind\s*:\s*'test'"
        for i,m in enumerate(re.finditer(motif,source),1):
            t=next((x for x in m.groups()[1:] if x),None)
            if t:ret.append(('test:'+str(i),t))
    if name=='sequence_3e_C7_capteur-confort-ny.html':
        m=re.search(r"options=\{decision:\[(.*?)\]",source)
        if m:
            for i,t in enumerate(re.findall(r"'([^']+)'",m[1]),1):ret.append(('decision:'+str(i),t))
    if name=='sequence_4e_C9_jardin-programme.html':
        motif=r'forme:\s*"decision"[^}]{0,300}?texte:\s*(\[[^\]]*\])'
        for i,m in enumerate(re.finditer(motif,source),1):
            try: ret.append(('decision-native:'+str(i),' '.join(json.loads(m[1]))))
            except (TypeError, ValueError): pass
    return list(dict.fromkeys(ret))


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--racine',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('fichiers',nargs='*',type=Path)
    a=p.parse_args(argv);files=a.fichiers or sorted(f for t in a.racine.glob('theme-*') for f in t.rglob('*.html'))
    rows=[]
    for f in files:
        if not f.is_file():continue
        for ident, texte in audit(f,f.read_text(encoding='utf-8',errors='replace')):rows.append((f,ident,texte))
    bad=[x for x in rows if not question(x[2])]
    for f,ident,t in bad:print(f'✘ {f} | {ident} : {t}')
    print(f'{len(files)} HTML · {len(rows)} propositions de losange structurées · {len(bad)} sans question ; SVG libres et autres moteurs : revue humaine.')
    return 2 if not rows else int(bool(bad))

if __name__=='__main__':sys.exit(main())
