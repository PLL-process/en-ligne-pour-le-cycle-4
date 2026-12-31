#!/usr/bin/env python3
"""controle_numerotation.py : signaux de numéros, titres et questions répétés (HTML et parcours mission), lecture seule.

Écrit par la Sentinelle (31/12/2026), relu et corrigé par Claude : « Activité 1.1 » et « Activité 1.2 » étaient lues
comme deux « Activité 1 » (6 faux signaux sur le Book Train). Skill : coherence-numerotation-activites.
Usage : python3 _outils/controle_numerotation.py page.html… [--mission-json releve.json] [--strict]
Sortie : 0 (ou aucun signal en --strict) ; 1 en --strict s'il reste un signal ; 2 usage ou fichier illisible.

Le mode statique n'exécute ni JavaScript ni CSS : un signal n'est pas une
preuve de doublon rendu. Le JSON Mission est un relevé de navigateur fourni
par l'opérateur, pas un écran simulé par ce script.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from dataclasses import dataclass, field
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import unicodedata

VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
IGNORED={'script','style','template','noscript'}
REFERENCE_TAGS={'nav','footer','aside'}
REFERENCE_CLASSES={'correction','corrige','aide','aide1','aide2','sommaire','navigation','menu','rappel','aide-zone','retour-carte'}
EXO_SCOPE={'exo','exercice','reprise','billet','billet-entree','billet-sortie','revision','recuperation'}

def normal(t):
    t=''.join(c for c in unicodedata.normalize('NFD',str(t)) if unicodedata.category(c)!='Mn')
    return ' '.join(t.casefold().replace('’',"'").split())

def plain(t):
    return re.sub(r'[^\w]+',' ',normal(t)).strip()

@dataclass(eq=False)
class Node:
    tag: str
    attrs: dict[str,str]
    line: int
    col: int=0
    parent: Node|None=None
    children: list=field(default_factory=list)
    def ancestors(self):
        n=self.parent
        while n:
            yield n;n=n.parent
    def has_class(self,names):
        return bool(set(self.attrs.get('class','').split())&set(names))
    def text(self):
        return ''.join(x if isinstance(x,str) else x.text() for x in self.children if isinstance(x,str) or x.tag not in IGNORED)
    def label(self):
        return self.attrs.get('id') or f'{self.tag}@{self.line}:{self.col}'

class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.root=Node('document',{},0);self.stack=[self.root];self.nodes=[]
    def handle_starttag(self,tag,attrs):
        p=self.stack[-1];n=Node(tag,{k:v or '' for k,v in attrs},self.getpos()[0],self.getpos()[1],p)
        self.nodes.append(n);p.children.append(n)
        if tag not in VOID:self.stack.append(n)
    def handle_startendtag(self,tag,attrs):
        self.handle_starttag(tag,attrs)
        if tag not in VOID:self.handle_endtag(tag)
    def handle_endtag(self,tag):
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag==tag:self.stack=self.stack[:i];return
    def handle_data(self,data):
        self.stack[-1].children.append(data)

def container(node, pred):
    return next((a for a in node.ancestors() if pred(a)),None)

def inert(node):
    return node.tag in IGNORED or any(n.tag in IGNORED for n in node.ancestors())

def reference(node):
    return node.tag in REFERENCE_TAGS or node.has_class(REFERENCE_CLASSES) or any(
        n.tag in REFERENCE_TAGS or n.has_class(REFERENCE_CLASSES) for n in node.ancestors())

def activity_token(text):
    # Not "activité 1" merely mentioned in a sentence. Optional leading icon.
    m=re.match(r"^[^\w]*activite\s+([0-9]+(?:\.[0-9]+)*)\s*(bis|ter|quater|[a-z])?(?=\s|[.:–—-]|$)",normal(text))
    return m.group(1)+(m.group(2) or '') if m else None

def question_parts(text):
    t=normal(text);m=re.match(r'^[^\w]*(?:question\s*|q\s*)?([0-9]+(?:\.[0-9]+)*[a-z]?)(?!\.?[0-9])\s*[.):–—-]\s*(.+)$',t) or re.match(r'^[^\w]*(?:question\s+|q\s*)([0-9]+[a-z]?)\s+(.+)$',t)
    return (m.group(1),plain(m.group(2))) if m else (None,plain(t))

def evidence(n):
    return {'ligne':n.line,'colonne':n.col,'id':n.attrs.get('id'),'texte':' '.join(n.text().split())[:220],'balise':n.tag}

def result(code,token,first,second,scope,niveau='A_VERIFIER'):
    return {'code':code,'niveau':niveau,'token':token,'scope':scope,'occurrences':[first,second]}

def is_session(n):
    return n.has_class({'seance-panel','seance-bloc','seance'}) or bool(re.fullmatch(r'(?:s|seance[-_])\d+',n.attrs.get('id','')))

def audit_html(text: str):
    parser=Tree();parser.feed(text);out=[]
    ids={};activities={};global_by_token={};questions_by_num={};questions_by_text={};subactivities={};current_session='page';current_activity='intro';current_main_activity='intro'
    for n in parser.nodes:
        if inert(n):continue
        id_=n.attrs.get('id')
        if id_:
            if id_ in ids:out.append(result('ID_DOM_REPETE',id_,evidence(ids[id_]),evidence(n),'document','BLOQUANT'))
            else:ids[id_]=n
        if reference(n):continue
        session=container(n,is_session)
        scope=session.label() if session else current_session
        if n.tag in {'h2','h3','h4'}:
            t=normal(n.text())
            sm=re.match(r'^[^\w]*seance\s+([0-9]+)\b',t)
            if sm and not session:
                current_session='seance '+sm.group(1);scope=current_session;current_activity='intro';current_main_activity='intro'
            token=activity_token(n.text())
            if token:
                k=(scope,token)
                if k in activities:
                    first=activities[k]
                    # Two headings inside a single explicit activity can be a visual mirror,
                    # not a second pedagogical activity. They remain a review signal.
                    a1=container(first,lambda a:a.has_class({'activite','activity','card'}))
                    a2=container(n,lambda a:a.has_class({'activite','activity','card'}))
                    code='ACTIVITE_TITRE_MIROIR' if a1 is not None and a1 is a2 else 'ACTIVITE_NUMERO_REPETE'
                    out.append(result(code,token,evidence(first),evidence(n),scope))
                else:
                    if token in global_by_token and global_by_token[token][0]!=scope:
                        old_scope,first=global_by_token[token]
                        out.append(result('ACTIVITE_REPRISE_INTER_SEANCES',token,evidence(first),evidence(n),f'{old_scope} → {scope}'))
                    activities[k]=n
                    global_by_token.setdefault(token,(scope,n))
                current_activity=f'{scope}:{token}@{n.line}:{n.col}'
                current_main_activity=current_activity
                continue
            bare=re.match(r'^[^\w]*([0-9]+)\s*(bis|ter|quater|[a-z])\s*[.:–—-]+',t) if n.tag in {'h3','h4'} else None
            if bare and current_main_activity!='intro':
                token=bare.group(1)+bare.group(2);k=(scope,current_main_activity,token)
                if k in subactivities:out.append(result('SOUS_ACTIVITE_REPETEE',token,evidence(subactivities[k]),evidence(n),current_main_activity))
                else:subactivities[k]=n
                current_activity=f'{current_main_activity}/{token}@{n.line}:{n.col}'
                continue
        if n.tag=='legend' and n.parent and n.parent.tag=='fieldset' or n.tag in {'h3','h4'} and re.match(r'^[^\w]*(?:question\s+|q\s*)\d+',normal(n.text())):
            t=n.text();num,base=question_parts(t)
            if not base:continue
            local=container(n,lambda a:a.has_class(EXO_SCOPE))
            activity=container(n,lambda a:a.has_class({'activite','activity'}))
            qscope=scope+'/'+(local.label() if local else activity.label() if activity else current_activity)
            # Fieldset canonical ID matters more than repeated text (numbering may be deliberately restarted).
            ev=evidence(n)
            if n.parent and n.parent.tag=='fieldset':ev['question_id']=n.parent.attrs.get('id')
            if num is not None:
                key=(qscope,num)
                if key in questions_by_num:out.append(result('QUESTION_NUMERO_REPETE',num,questions_by_num[key],ev,qscope))
                else:questions_by_num[key]=ev
            key=(qscope,base)
            if key in questions_by_text:out.append(result('QUESTION_TEXTE_REPETE',base,questions_by_text[key],ev,qscope))
            else:questions_by_text[key]=ev
    return out

def mirror(text):
    # Strip only the navigation progress suffix, not a meaningful subpart or question number.
    t=normal(text);t=re.sub(r'\s*[·|—–]\s*\d+\s+sur\s+\d+\s*$','',t)
    return plain(t)

def audit_mission(rows):
    if not isinstance(rows,list):raise ValueError('Le relevé Mission doit être une liste JSON.')
    out=[];screens={};questions={};texts={}
    for row in rows:
        index=row.get('screen_index');key=row.get('screen_key')
        if index is None or not key:raise ValueError('screen_index et screen_key sont requis pour chaque écran réel.')
        ev={'ecran':index,'screen_key':key,'activite':row.get('activity')}
        if key in screens:out.append(result('MISSION_ECRAN_REPETE',key,screens[key],ev,'parcours', 'BLOQUANT'))
        else:screens[key]=ev
        bar=row.get('toolbar_title')
        if bar:
            for h in row.get('body_headings',[]):
                if h.get('visible') is True and mirror(bar) and mirror(bar)==mirror(h.get('text','')):
                    out.append(result('MISSION_TITRE_MIROIR',mirror(bar),{**ev,'titre_barre':bar},{**ev,'titre_corps':h['text']},'écran', 'A_VERIFIER'))
        for q in row.get('questions',[]):
            ident=q.get('canonical_id')
            if not ident:continue
            phase=q.get('phase') or None
            qe={**ev,'question_id':ident,'phase':phase,'texte':q.get('text','')}
            # Explicit, different pedagogical stages are legitimate. Missing metadata is review-only.
            for old in questions.get(ident,[]):
                if phase is None or old['phase'] is None or phase==old['phase']:
                    out.append(result('MISSION_QUESTION_REPETEE',ident,old,qe,'parcours','BLOQUANT' if phase and old['phase']==phase else 'A_VERIFIER'))
                    break
            questions.setdefault(ident,[]).append(qe)
            qt=plain(q.get('text',''))
            # A different canonical ID with the same wording is only a candidate, and only within the same activity and known phase.
            if qt and phase and row.get('activity'):
                tk=(row['activity'],phase,qt)
                old=texts.get(tk)
                if old and old['question_id']!=ident:out.append(result('MISSION_TEXTE_REPETE',qt,old,qe,'activité/phase'))
                texts.setdefault(tk,qe)
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('html', nargs='*',type=Path,help='HTML sources locaux (lecture seule)')
    p.add_argument('--mission-json',type=Path)
    p.add_argument('--strict',action='store_true',help='Code 1 si un signal reste, y compris à vérifier')
    args=p.parse_args()
    if not args.html and not args.mission_json:p.error('Fournir au moins une source ou un relevé Mission.')
    results=[]
    for f in args.html:
        for x in audit_html(f.read_text(encoding='utf-8-sig')):results.append({'fichier':str(f),**x})
    if args.mission_json:
        for x in audit_mission(json.loads(args.mission_json.read_text(encoding='utf-8'))):results.append({'releve':str(args.mission_json),**x})
    print(json.dumps({'mode':'signaux à instruire, aucune correction automatique','signaux':results,'nombre':len(results)},ensure_ascii=False,indent=2))
    return int(bool(results) and args.strict)

if __name__=='__main__':raise SystemExit(main())
