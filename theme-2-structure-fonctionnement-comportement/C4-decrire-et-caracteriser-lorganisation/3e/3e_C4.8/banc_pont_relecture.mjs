import fs from 'node:fs'; import vm from 'node:vm'; import {fileURLToPath} from 'node:url';
const name='sequence_3e_C4.7-C4.8_pont_numerique_packet_tracer.html';
let files=process.argv.slice(2);if(!files.length)files=[fileURLToPath(new URL(name,import.meta.url))];if(files[0]==='--compare')files=[`pont_before/${name}`,`pont_after/${name}`];
for(const file of files){
 const h=fs.readFileSync(file,'utf8');
 const code=h.slice(h.indexOf('const txt = id => String($(id).value'),h.indexOf('const ENC_OK='));
 const defaults={e1c_1:"parce que les deux machines sont dans deux rues différentes",e1c_2:"le routeur passe d'un réseau à l'autre",e1c_3:"deux : une dans son quartier, une sur la rue-pont",e1c_4:"entre les terminaux du quartier et son routeur",e1_1:"192.168.30.10, passerelle 192.168.30.1",e1_2:"trois : deux quartiers et la rue-pont",e1_3:"le pied « quartier » d'un vrai routeur",e2_1:"je l'envoie sur la rue-pont, vers R-NY",e2_2:"je la rends à mon quartier",e2_3:"je la détruis à la frontière",e2_4:"elle est détruite à la frontière",e2_5:"les routeurs eux-mêmes, par un protocole de routage",e5_1:"PC-MQ → Switch-MQ → R-MQ → R-NY → Switch-NY → Serveur-NY",e5_2:"il a lu sa table et transmis sur la rue-pont",e5_3:"que cet aller-retour met 10 millisecondes dans cette simulation",e5_4:"sans table, aucune communication entre réseaux"};
 let ids={...defaults}, checks={},w={__exp:{}};
 const $=id=>({value:ids[id]||'',checked:!!checks[id]}); const ctx=vm.createContext({$,window:w});vm.runInContext(code+'\nthis.C=CHECKS',ctx);
 let pass=0,total=0;
 const set=(n,id,t,c)=>{ids={...defaults,[id]:t};checks={};for(let i=1;i<=c;i++)checks[`e${n}_relue_${i}`]=true};
 const assert=(n,label,expected,score)=>{let r=ctx.C[n]();total++;let ok=!!r.valide===expected&&r.score===score;if(ok)pass++;console.log(n,label,r.score,r.valide,ok?'OK':'ÉCHEC')};
 for(const [n,id,bad,good,f,v] of [[1,'e1c_prod','routeur '.repeat(20),'PC-MQ (192.168.10.0) → commutateur MQ → R-MQ → liaison 10.0.0.0 → R-NY → commutateur NY → serveur (192.168.30.0). Les commutateurs distribuent dans chaque réseau ; les deux passerelles transmettent entre réseaux.','e1c_1','faux'],[2,'e2_just','protocole '.repeat(20),'À deux quartiers, la saisie est facile. À grande échelle, les réseaux changent sans cesse ; les équipements doivent échanger leurs mises à jour.','e2_1','faux']]){
  const max=n===1?7:5, count=n===1?3:2;
  set(n,id,bad,0);assert(n,'absurde sans relecture',false,max);
  set(n,id,good,count);assert(n,'pertinent relu',true,max);
  set(n,id,good,count-1);assert(n,'relecture incomplète',false,max);
  set(n,id,'   ',count);assert(n,'vide déclaré',false,max);
  set(n,id,good,count);ids[f]=v;assert(n,'une réponse objective fausse',false,max-1);
 }
 ids={...defaults};
 for(const x of [{},{frontiere_ok:1},{frontiere_sans:1},{frontiere_ok:1,frontiere_sans:1}]){w.__exp=x;assert(5,'verrou expérimental '+JSON.stringify(x),!!(x.frontiere_ok&&x.frontiere_sans),4);}
 console.log(file,pass+'/'+total);if(files.length===1&&pass!==total)process.exitCode=1;
}
