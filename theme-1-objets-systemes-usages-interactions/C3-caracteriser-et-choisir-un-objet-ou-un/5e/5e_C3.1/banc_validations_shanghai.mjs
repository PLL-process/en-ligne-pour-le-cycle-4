import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const args=process.argv.slice(2); let passes=0,total=0;
for(const p of args){
 const html=readFileSync(p,'utf8'), code=html.match(/const CHECKS = \{[\s\S]*?\n\};/)[0];
 const answers={a3_1:"parce qu'on ne change qu'une chose à la fois",a3_2:"parce qu'une mesure seule peut être ratée",a3_3:"rien : il compare deux conditions différentes, pas deux véhicules",a3_4:"S3, le robot",a3_5:"que, de ces deux-là, le plus lourd freine le plus long",a3_6:"le rayon de braquage",a5_1:"S2, la fourgonnette",a5_2:"qu'une solution n'est bonne que pour un besoin donné"};
 let vals={}, flags={}; const ctx=vm.createContext({val:id=>vals[id]??answers[id]??'', $:id=>({checked:!!flags[id]}), window:{__exp:{}}}); vm.runInContext(code+'\nresult=n=>CHECKS[n]()',ctx);
 const distances = {a3_mesure_1:'3,2',a3_mesure_2:'5.8',a3_mesure_3:'1,60'};
 const af={a3_relue_1:true,a3_relue_2:true,a3_relue_3:true}, bf={a5_relue_1:true,a5_relue_2:true,a5_relue_3:true,a5_relue_4:true};
 const bad3='99 m, 88 m. '.repeat(5)+' On ne sait pas pourquoi.'; const good3='S3 s’arrête le plus court. Même protocole. Pluie non étudiée.';
 const good5='S2 : 650 kg, 210 km. Limite : 165 Wh/km. En Martinique, prévoir des protections contre les embruns.';
 const cases=[
 [3,'vide',{}, {},false,6,6],
 [3,'nombre arbitraire', {a3_conc:bad3},af,false,6,6],
 [3,'valeurs exactes et relecture', {...distances,a3_conc:good3},af,true,6,6],
 [3,'chiffre incorrect', {...distances,a3_mesure_1:'32',a3_conc:good3},af,false,6,6],
 [3,'saisie ambiguë', {...distances,a3_mesure_3:'1,6; 2,0',a3_conc:good3},af,false,6,6],
 [3,'sans phrase libre',distances,af,false,6,6],
 [3,'sans relecture',{...distances,a3_conc:good3},{},false,6,6],
 [3,'cinq choix justes',{...distances,a3_conc:good3,a3_3:'faux'},af,true,5,6],
 [3,'quatre choix justes',{...distances,a3_conc:good3,a3_3:'faux',a3_5:'faux'},af,false,4,6],
 [5,'vide',{},bf,false,2,2],
 [5,'numéros répétés',{a5_choix:'12. '.repeat(45)},{},false,2,2],
 [5,'réponse concise relue',{a5_choix:good5},bf,true,2,2],
 [5,'relecture incomplète',{a5_choix:good5},{...bf,a5_relue_3:false},false,2,2],
 [5,'une réponse objective fausse',{a5_choix:good5,a5_1:'faux'},bf,false,1,2],
 [5,'production ouverte déclarée',{a5_choix:'Une proposition à discuter.'},bf,true,2,2]
 ];
 for(const [n,label,v,f,valid,score,max] of cases){ vals=v;flags=f; const r=ctx.result(n); total++; try {assert.equal(r.valide,valid);assert.equal(r.score,score);assert.equal(r.total,max);passes++}catch(e){console.log(p.split('/').at(-1),n,label,'FAIL',JSON.stringify(r))}}
}
console.log(passes+'/'+total); if(passes!==total)process.exitCode=1;
