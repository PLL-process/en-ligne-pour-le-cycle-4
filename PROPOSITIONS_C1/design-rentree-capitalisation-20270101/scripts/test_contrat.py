#!/usr/bin/env python3
"""Rejeu de rapports de banc réels + réinjection des défauts mesurés (mutations, pas de nouveau test navigateur)."""
import argparse,copy,json,sys
from pathlib import Path
from controle_revue_mission import check as screens
from controle_manifeste_arbre import check as manifest

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('avant');p.add_argument('apres');p.add_argument('offline');p.add_argument('manifeste');p.add_argument('arbre');p.add_argument('--ip');p.add_argument('--sortie');args=p.parse_args();read=lambda x:json.loads(Path(x).read_text());a,b,o,m,t=map(read,[args.avant,args.apres,args.offline,args.manifeste,args.arbre]);titles={'6:7':"Valider l'activité : le FAST du lampadaire"};caps={'e10_1','e10_2','e10_4','e10_5','e10_6'};cases=[]
 def record(name,r,expected):
  actual=not r['errors'];assert actual==expected,(name,r['errors']);cases.append({'cas':name,'attendu':'VERT' if expected else 'ROUGE','obtenu':'VERT' if actual else 'ROUGE','erreurs':r['errors'][:3]})
 record('réel V1→V2 : 172 écrans, 6 ensembles réseau coupé',screens(a,b,titles,caps,o),True)
 record('réel manifeste final : 1 332 fichiers référencés',manifest(m,t),True)
 def mutate(name,edit,offline_edit=False):
  c=copy.deepcopy(b);d=copy.deepcopy(o);edit(d if offline_edit else c);record(name,screens(a,c,titles,caps,d),False)
 row=lambda b:next(r for r in b['rows'] if r['viewport']==390 and r['id']=='e10_1')
 mutate('réseau : question lointaine mesurée 7091 px',lambda b:row(b).update(gap=7091))
 mutate('serre : retour laissé loin, 7454 px',lambda b:row(b).update(feedback_gap=7454))
 mutate('réseau : premier choix hors écran, y845',lambda b:row(b)['first'].update(bottom=845))
 mutate('serre : absence de mesure d’un retour',lambda b:row(b).update(feedback_gap=None))
 mutate('lampadaire : titre document incorrect',lambda b:next(r for r in b['rows'] if r['seance']==6 and r['n']==7).update(heading='Document à lire — Le FAST du lampadaire'))
 mutate('un écran identique dupliqué',lambda b:b['rows'].append(copy.deepcopy(b['rows'][0])))
 mutate('débordement page',lambda b:row(b).update(documentWidth=767))
 mutate('preuve hors ligne sur mauvais head',lambda o:o.update(candidate='0'*40),True)
 mutate('preuve hors ligne avec un octet périmé',lambda o:o['hors_ligne'][0].update(bad=[['capture.png',200,'périmé']]),True)
 c=copy.deepcopy(m);next(iter(next(iter(c['pages'].values())).values()))['files'][0]['sha']='0'*40;record('empreinte d’un fichier avant dernière retouche',manifest(c,t),False)
 tt=copy.deepcopy(t);tt['truncated']=True;record('arbre récursif tronqué',manifest(m,tt),False)
 record('manifeste vide (aucune preuve)',manifest({'pages':{}},t),False)
 if args.ip:
  rows=read(args.ip);assert len(rows)==20 and all(x['gap']=={390:22,1280:12}[x['width']] for x in rows)
  assert all(x['feedbackBottom']<=x['footer'] and x['feedbackTop']>=x['head'] for x in rows if x['id']=='e10_6' and not x['wrong']);cases.append({'cas':'réel : 20 erreurs/corrections IP y compris retour final','attendu':'VERT','obtenu':'VERT','erreurs':[]})
 result={'cas':cases,'bilan':{k:sum(c['obtenu']==k for c in cases) for k in ['ROUGE','VERT']},'limites':'Les mutations sont des exemples de défauts reproduits sur rapports, pas de nouvelles exécutions. Cadrage utile, texte et titre vérifiés manuellement ; tests C2/C3 indépendants à faire.'};out=json.dumps(result,ensure_ascii=False,indent=2);print(out)
 if args.sortie:Path(args.sortie).write_text(out+'\n',encoding='utf-8')
if __name__=='__main__':main()
