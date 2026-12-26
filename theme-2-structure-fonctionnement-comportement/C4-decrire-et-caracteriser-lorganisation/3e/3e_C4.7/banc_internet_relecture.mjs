import fs from 'node:fs';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';
const name='sequence_3e_C4.7-C4.8_internet_sainte_luce.html';
const cases=[
[2,'b2_cahier','99 '.repeat(20),'Station → routeur → opérateur → câble → centre d’échange → box → téléphone.','b2_e1','2'],
[4,'b4_just','protocole '.repeat(20),'Elles permettent de lire les annonces de routes entre équipements différents.','b4_p1','R1'],
[5,'b5_exp','chemin table '.repeat(20),'Plusieurs chemins sont possibles ; les routeurs actualisent leurs tables après une coupure.','b5_q1','faux'],
[6,'b6_just','99 '.repeat(30),'Les réseaux doivent comprendre les paquets selon des conventions compatibles. Ils les transmettent de proche en proche.','b6_2','2001']];
let files=process.argv.slice(2);
if(!files.length)files=[fileURLToPath(new URL(name,import.meta.url))];
if(files[0]==='--compare')files=[`internet_before/${name}`,`internet_after/${name}`];
for(const file of files){
 const html=fs.readFileSync(file,'utf8');
 const code=html.slice(html.indexOf('const num = id => parseFloat'),html.indexOf('const ENCOURAGE_OK='));
 if(!code.includes('const CHECKS =')) throw Error('vérificateur introuvable');
 const defaults={b2_e1:'3',b2_e2:'1',b2_e3:'6',b2_e4:'2',b2_e5:'5',b2_e6:'4',b2_q1:'par les câbles sous-marins',b4_p1:'R4',b4_p2:'R1',b4_p3:'R3',b4_p4:'R3',b5_q1:'il a trouvé automatiquement',b5_q2:"l'alerte ne peut plus",b6_1:'le routeur',b6_2:'2000',b6_3:'des câbles sous-marins successifs',b6_4:'seul le paquet',b6_5:'faux',b6_6:'les routeurs re-routent'};
 let ids={...defaults}, checks={}, w={__preuveRoute:null,__valid:{}};
 const proof={reference:['R1','R4','R5'],detour:['R1','R3','R5'],absence:true};
 const $=id=>({value:ids[id]||'',checked:!!checks[id],dataset:{nombreAttendu:'2000'}});
 const ctx=vm.createContext({$,window:w,document:{getElementById:$}});
 vm.runInContext(code+'\nthis.C=CHECKS',ctx);
 let pass=0,total=0;
 const set=(n,id,t,c1,c2)=>{ids={...defaults,[id]:t};checks={['b'+n+'_relue_1']:c1,['b'+n+'_relue_2']:c2};w.__preuveRoute=proof;w.__valid={5:true}};
 const assert=(n,label,expected,score)=>{let r=ctx.C[n]();total++;let ok=r.valide===expected&&r.score===score;if(ok)pass++;console.log(n,label,r.score,r.valide,ok?'OK':'ÉCHEC')};
 for(const [n,id,bad,good,f,v] of cases){
  const max={2:7,4:4,5:2,6:6}[n];
  set(n,id,bad,false,false);assert(n,'absurde sans relecture',false,max);
  set(n,id,good,true,true);assert(n,'pertinent relu',true,max);
  set(n,id,good,true,false);assert(n,'une seule déclaration',false,max);
  set(n,id,'   ',true,true);assert(n,'vide déclaré',false,max);
  set(n,id,good,true,true);ids[f]=v;assert(n,'une réponse objective fausse',false,max-1);
 }
 const [n,id,,good]=cases[2];
 for(const p of [null,{reference:proof.reference},{reference:proof.reference,detour:proof.detour},{reference:proof.reference,absence:true}]){
  set(n,id,good,true,true);w.__preuveRoute=p;assert(5,'preuve incomplète même ancien valid=true',false,2)
 }
 console.log(file,pass+'/'+total);if(files.length===1&&pass!==total)process.exitCode=1;
}
