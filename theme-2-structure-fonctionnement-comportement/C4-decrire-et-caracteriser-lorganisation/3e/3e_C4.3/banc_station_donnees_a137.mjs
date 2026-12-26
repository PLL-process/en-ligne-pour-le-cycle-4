import fs from 'node:fs'; import vm from 'node:vm';
const name='sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html';
const paths=process.argv.includes('--compare')?[['avant','station_donnees_a137_before/'+name],['après','station_donnees_a137_after/'+name]]:[['après',process.argv[2]||new URL(name,import.meta.url)]];
for (const [phase,fn] of paths){
 const h=fs.readFileSync(fn,'utf8');
 const start=h.includes('function depotRelu(n,id)')?h.indexOf('function depotRelu(n,id)'):h.indexOf('const CHECKS = {');
 const check=h.slice(start,h.indexOf('const ENCOURAGE_OK'));
 const marge=h.slice(h.indexOf('  function reponseNumeriqueDansMarge('),h.indexOf('  // Le champ natif number'));
 const attrs=Object.fromEntries([...h.matchAll(/<input\b([^>]*\bid="(a[137]_[^"]+)"[^>]*)>/g)].map(m=>[m[2],Object.fromEntries([...m[1].matchAll(/data-nombre-(attendu|marge)="([^"]*)"/g)].map(z=>['nombre'+z[1][0].toUpperCase()+z[1].slice(1),z[2]]))]));
 let vals={},checked=[];const c={window:{},$:id=>({value:vals[id]??"",checked:checked.includes(id)}),document:{getElementById:id=>({dataset:attrs[id]||{}})},txt:id=>String(vals[id]??"").trim().toLowerCase(),num:id=>String(vals[id]??'').trim()?Number(String(vals[id]).replace(',','.')):NaN};
 vm.createContext(c);const run=code=>vm.runInContext(code,c);run(marge+'\n'+check);
 const base={
 1:{a1_1:'Acquérir',a1_2:'Alimenter',a1_3:'Acquérir',a1_4:'Acquérir',a1_5:'Traiter',a1_6:'Communiquer',a1_7:'Communiquer',a1_8:'Communiquer',a1_just:'Non. Il fournit l’énergie, pas l’information.'},
 3:{a3_l1:'512',a3_l2:'1023',a3_c1:'1024',a3_c2:'0.15',a3_c3:'971',a3_exp:'Une grandeur continue varie sans saut ; le CAN la représente par des paliers.'},
 7:{a7_1:"l'accéléromètre",a7_2:"le microcontrôleur",a7_3:"l'émetteur satellite",a7_4:'256',a7_5:'8.0',a7_6:'nombre décimal',a7_7:'.csv',a7_just:'La liaison peut être interrompue. La copie locale conserve alors les mesures.'}
 };
 const score={1:8,3:5,7:7},fields={1:'a1_just',3:'a3_exp',7:'a7_just'};
 let n=0,total=0;
 function trial(i,label,changes={},relues=[1,2],s=score[i],valid=true){
  vals={...base[i],...changes};checked=relues.map(j=>'a'+i+'_relue_'+j);
  const r=run('CHECKS['+i+']()');let ok=r.score===s&&r.valide===valid;total++;if(ok)n++;console.log(phase,i,label,r.score,r.valide,ok?'OK':'ÉCART');
 }
 for(const i of [1,3,7]){
  trial(i,'réponse pertinente relue');
  trial(i,'mots ou répétition sans relecture',{[fields[i]]:i===3?'palier continu':'99. '.repeat(12)},[],score[i],false);
  trial(i,'une case',{},[1],score[i],false);
  trial(i,'texte vide déclaré',{[fields[i]]:''},[1,2],score[i],false);
 }
 trial(1,'seuil 7/8',{a1_1:'Traiter'},[1,2],7,true);trial(1,'6/8 refus',{a1_1:'Traiter',a1_2:'Traiter'},[1,2],6,false);
 for(const l of ['511','513'])trial(3,'lecture ±1 '+l,{a3_l1:l});
 for(const l of ['510','514'])trial(3,'lecture ±2 refus '+l,{a3_l1:l},[1,2],4,false);
 for(const v of ['0.14','0.16'])trial(3,'pas erroné '+v,{a3_c2:v},[1,2],4,false);
 trial(3,'virgule',{a3_c2:'0,15'});
 for(const v of ['970','972'])trial(3,'pression arrondie fausse '+v,{a3_c3:v},[1,2],4,false);
 trial(3,'explication sans lexique imposé au moteur',{a3_exp:'Le capteur mesure une grandeur sans saut, le CAN l’arrondit à l’un de ses 1024 codes.'});
 for(const v of ['7.9','8.1'])trial(7,'houle fausse '+v,{a7_5:v},[1,2],6,false);
 trial(7,'virgule',{a7_5:'8,0'});
 console.log(phase,n+'/'+total);if(phase==='après'&&n!==total)process.exitCode=1;
}
