#!/usr/bin/env python3
"""Recalcul final : comparer chaque entrée de seances.json à un arbre Git récursif non tronqué."""
import argparse,json,sys
from pathlib import Path

def check(m,t):
 errors=[];seen=set();count=0;lots=0
 if t.get('truncated') is not False:errors.append(['arbre','absent ou tronqué'])
 blobs={o['path']:(o['sha'],o.get('size')) for o in t.get('tree',[]) if o.get('type')=='blob'}
 for page,ss in m.get('pages',{}).items():
  for s,l in ss.items():
   lots+=1
   for f in l.get('files',[]):
    count+=1;seen.add(f['path']);want=(f['sha'],f['size']);got=blobs.get(f['path'])
    if got!=want:errors.append([page,s,f['path'],want,got])
 if not count:errors.append(['manifeste','aucune ressource'])
 return {'entrees':count,'ressources_distinctes':len(seen),'lots':lots,'errors':errors}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('manifest');p.add_argument('tree');a=p.parse_args();read=lambda x:json.loads(Path(x).read_text());r=check(read(a.manifest),read(a.tree));print(json.dumps(r,ensure_ascii=False,indent=2));sys.exit(bool(r['errors']))
if __name__=='__main__':main()
