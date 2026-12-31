#!/usr/bin/env python3
"""Pré-audit direct, lecture seule. Pas de preuve hors réseau ni de fermeture dynamique."""
import argparse,collections,json,pathlib,posixpath,re,urllib.parse
from html.parser import HTMLParser
class Parse(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.refs=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        for k,v in attrs.items():
            if not v: continue
            if k in ('src','href','poster','data-src','data-href','data-url','data-file','data-model','data-audio','data-video'):
                self.refs.append((tag,k,v))
            if k=='srcset' and not v.startswith('data:'):
                for src in v.split(','):
                    if src.strip():self.refs.append((tag,k,src.strip().split()[0]))
    handle_startendtag=handle_starttag
def inspect(repo,tree,manifest,sw):
    z=re.search(r'var EXTENSIONS\s*=\s*/\\\.\(\?:([^/]+)\)\$/i;',sw)
    if not z:raise ValueError('Allowlist du worker non reconnue : revue manuelle nécessaire')
    ext=re.compile(r'\.(?:'+z.group(1)+r')$',re.I)
    paths=sorted(k for k in tree if k.startswith('theme-') and re.search(r'/(?:sequence_|tp_)[^/]*\.html$',k,re.I))
    result=[]; missing_pages=[]
    for page in paths:
        f=repo/page
        if not f.is_file():missing_pages.append(page);continue
        parsed=Parse();parsed.feed(f.read_text(encoding='utf-8')); seen=set(); folder=posixpath.dirname(page)+'/'
        listed=set(manifest.get(folder,[])); rows=[]
        for tag,k,v in parsed.refs:
            u=urllib.parse.urlsplit(v.strip()); path=urllib.parse.unquote(u.path)
            if u.scheme in ('data','blob','javascript','mailto','tel') or (not path and not u.netloc):continue
            if u.netloc or u.scheme:
                key=('external',u.scheme,u.netloc,path,u.query)
                if key in seen:continue
                seen.add(key);rows.append({'ref':v,'kind':'external','status':'REVIEW_EXTERNAL','tag':tag});continue
            if path.startswith('/'):
                known='/en-ligne-pour-le-cycle-4/'
                target=path[len(known):] if path.startswith(known) else path.lstrip('/')
            else:target=posixpath.normpath(posixpath.join(folder,path))
            if target in seen:continue
            seen.add(target)
            exists=target in tree or (target.rstrip('/')+'/index.html') in tree
            suffix=pathlib.PurePosixPath(target).suffix.lower()
            if target.startswith('../'):status='OUTSIDE_REVIEW'
            elif not exists:status='MISSING'
            elif suffix in ('.html','.htm') or not suffix:
                status='PAGE_SAME_FOLDER_REVIEW' if target.startswith(folder) else 'PAGE_CROSS_FOLDER_REVIEW'
            elif ext.search(target) or target in listed:status='DISCOVERABLE_NOT_TESTED'
            else:status='NOT_DISCOVERED'
            rows.append({'ref':v,'target':target,'kind':suffix or 'page','status':status,'tag':tag,'in_manifest':target in listed})
        result.append({'page':page,'references':rows})
    return {'scope':'direct refs only; no recursive JS/CSS or actual cache test','nominal':len(paths),'read':len(result),'missing_pages':missing_pages,'status_counts':dict(collections.Counter(r['status'] for x in result for r in x['references'])),'pages':result}
def main():
    a=argparse.ArgumentParser();a.add_argument('--repo',type=pathlib.Path,required=True);a.add_argument('--tree',type=pathlib.Path);a.add_argument('--sw',type=pathlib.Path,required=True);a.add_argument('--manifest',type=pathlib.Path,required=True);a.add_argument('--out',type=pathlib.Path,required=True);x=a.parse_args()
    tree=json.loads(x.tree.read_text()) if x.tree else {f.relative_to(x.repo).as_posix():True for f in x.repo.rglob('*') if f.is_file() and '.git' not in f.parts}
    r=inspect(x.repo,tree,json.loads(x.manifest.read_text()),x.sw.read_text());x.out.write_text(json.dumps(r,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in r.items() if k!='pages'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
