from pathlib import Path
import re,sys,subprocess
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
s=next(root.rglob('sequence_3e_C7_capteur-confort-ny.html')).read_text()
q=next(root.rglob('qcm_3e_C7_capteur-confort-ny.html')).read_text()
checks=[]
def check(name,value): checks.append((name,bool(value))); print(('GREEN' if value else 'RED'),name)
check('Activité 0 : aucun seuil donné dans le texte de transition', 'Compare les deux valeurs à "+SEUIL+' not in s)
check('Activité 0 : même algorithme strict, même plage, même verrou', 'const SEUIL = 28;' in s and 'const on = t > SEUIL;' in s and 'id="simT" min="15" max="40"' in s and 'window.__exp.simMontee' in s and 'window.__exp.simDescente' in s)
check('QCM : panneau de simulation près de la question', bool(re.search(r'id="qTexte".*?id="q12Thermo".*?id="qOptions"',q,re.S)))
check('QCM : panneau uniquement pour Trouver le seuil', '($("q12Thermo").hidden=Q.n!=="Trouver le seuil")' in q or '$("q12Thermo").hidden=Q.n!=="Trouver le seuil";' in q)
check('QCM : état désactivé au chargement, clavier et retour textuel', 'id="q12Thermo" hidden' in q and 'id="q12T" min="15" max="40" step="1" value="24"' in q and 'id="q12Etat" role="status"' in q)
match=re.search(r'/\* C7-confort : même modèle thermique que la séquence \*/(.*?)/\* fin C7-confort \*/',q,re.S)
source_model=re.search(r'const SEUIL = (\d+);.*?const on = t > SEUIL;',s,re.S)
check('QCM : moteur de simulation présent',bool(match))
if match and source_model:
 js=match.group(1)
 pre="""const vm=require('vm');const assert=require('node:assert/strict');let cells={};
const ctx={ $:id=>cells[id]??=( {value:'24',textContent:'',style:{},classList:{toggle:(k,v)=>{cells[id].on=v}},addEventListener:(e,fn)=>{cells[id].listener=fn}} ) };
vm.createContext(ctx);
"""
 script=pre+'vm.runInContext('+repr(js)+',ctx);\n'
 # JS string encoding via JSON rather than repr
 import json
 script=pre+'vm.runInContext('+json.dumps(js)+',ctx);\n'
 script+='''for(let t=15;t<=40;t++){cells.q12T.value=String(t);cells.q12T.listener();assert.equal(cells.q12Valeur.textContent,t+" °C");assert.equal(cells.q12Etat.textContent,t>28?"Alerte — voyant allumé":"Pas d’alerte — voyant éteint");assert.equal(cells.q12Led.on,t>28);}
for(const t of [27,28,29,30,29,28,27]){cells.q12T.value=String(t);cells.q12T.listener();assert.equal(cells.q12Led.on,t>28);}
console.log("26 températures et 7 transitions exactes, expression stricte");'''
 # ensure no answer disclosed in text beyond current temperature
 ret=subprocess.run(['node','-e',script],capture_output=True,text=True)
 print(ret.stdout,ret.stderr)
 check('Modèle QCM : 26 températures et 7 transitions vérifiées',ret.returncode==0)
sys.exit(0 if all(v for _,v in checks) else 1)
