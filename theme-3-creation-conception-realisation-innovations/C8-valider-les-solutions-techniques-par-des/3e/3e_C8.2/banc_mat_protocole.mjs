import fs from 'node:fs'; import vm from 'node:vm';
const name='sequence_3e_C8.2_mat-de-la-station.html';
const paths=process.argv.includes('--compare')?[['avant','mat_before/'+name],['après','mat_after/'+name]]:[['après',process.argv[2]||new URL(name,import.meta.url)]];
const good='1. Encastrer à 2 m.\n2. Pousser horizontalement en tête.\n3. À 100 N, flèche (mm).\n4. Rupture (N).\n5. Profilé neuf, idem.\n6. ≥300 N et ≤40 mm.';
const bad=Array.from({length:6},(_,i)=>(i+1)+'. '+'99. '.repeat(8)).join('\n');
const defaults={a2q1:"le pousser en tête, perpendiculairement, comme le vent",a2q2:"la flèche en tête sous une charge d'essai commune",a2q3:"la hauteur, la fixation au pied et le point d'application de la charge",a2q4:"300",a2q5:"100",a2q6:"je retiens un mât seulement s'il tient les DEUX critères"};
for(const [phase,path] of paths){
 const h=fs.readFileSync(path,'utf8');
 const num=h.slice(h.indexOf('function reponseNumeriqueDansMarge('),h.indexOf('window.reponseNumeriqueDansMarge ='));
 const code=h.slice(h.indexOf('function sv(id, ok)'),h.indexOf('document.querySelectorAll(".btn.check")'));
 function result(text,checks,changes={}){
   const vals={...defaults,...changes,a2proto:text}, window={__exp:{}};
   const c={window,qmark(){},$:id=>({value:vals[id]??"",checked:checks.includes(Number(id.split('_').at(-1))),dataset:{nombreAttendu:id==='a2q4'?'300':'100',nombreMarge:'0'},hasAttribute(attr){return ['a2q4','a2q5'].includes(id)&&attr==='data-nombre-attendu'},classList:{toggle(){}}})};
   vm.createContext(c);return vm.runInContext(num+'\nwindow.reponseNumeriqueDansMarge=reponseNumeriqueDansMarge;\n'+code+'\nCHECKS[2]()',c);
 }
 const all=[1,2,3,4,5,6,7];
 const cases=[
 ["six étapes courtes relues",good,all,{},7],
 ["six lignes absurdes non relues",bad,[],{},6],
 ["texte vide, toutes cases",'',all,{},6],
 ["six critères sur sept",good,all.slice(0,6),{},6],
 ["aucune relecture",good,[],{},6],
 ["rupture fausse",good,all,{a2q4:'999'},6],
 ["charge commune fausse",good,all,{a2q5:'101'},6],
 ["unité erronée",good,all,{a2q5:'100 mm'},6],
 ["unité correcte",good,all,{a2q4:'300 N',a2q5:'100 N'},7],
 ["sollicitation fausse",good,all,{a2q1:'faux'},6],
 ["décision fausse",good,all,{a2q6:'faux'},6],
 ["deux décisions fausses et texte non relu",good,[],{a2q4:'299',a2q6:'faux'},4]
 ];
 let ok=0;
 for(const [label,txt,checks,changes,score] of cases){
  const r=result(txt,checks,changes), pass=r.score===score&&r.total===7&&r.exp;
  console.log(phase,label,r.score+'/'+r.total,pass?'OK':'ÉCHEC');
  if(pass)ok++;
 }
 console.log(phase,ok+'/'+cases.length);if(phase==='après'&&ok!==cases.length)process.exitCode=1;
}
