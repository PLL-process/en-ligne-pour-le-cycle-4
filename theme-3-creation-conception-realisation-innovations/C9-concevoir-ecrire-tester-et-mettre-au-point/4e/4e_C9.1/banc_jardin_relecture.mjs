import fs from 'node:fs'; import vm from 'node:vm';
const name='sequence_4e_C9_jardin-programme.html';
const compare=process.argv.includes('--compare');
const paths=compare?[['avant','jardin_before/'+name],['après','jardin_after/'+name]]:[['après',process.argv[2]||new URL(name,import.meta.url)]];
const choix3={a3_q1:"pour changer le réglage à un seul endroit",a3_q2:"au losange de décision",a3_q3:"la pompe s'allume dès qu'UNE condition est vraie",a3_q4:"les lignes H = 25, heure = 8 et les print"};
const choix6={a6_q1:"la grandeur mesurée, les seuils et l'action",a6_c1:"DISTRIBUER",a6_c2:"CONVERTIR",a6_c3:"Ordre",a6_c4:"Énergie électrique",a6_c5:"Énergie lumineuse"};
const texte3='H 25, 8 h : ON ; 23 h : OFF. Je pensais que le sol sec suffisait.';
const texte6='L<20 ON, L>60 OFF : marge contre les phares et nuages.';
const mauvaise='99. '.repeat(30);
const cases3=['a3_relue_1','a3_relue_2','a3_relue_3'],cases6=['a6_relue_1','a6_relue_2'];
for(const [phase,path] of paths){
 const html=fs.readFileSync(path,'utf8');
 const block=html.slice(html.indexOf('const CHECKS = {'),html.indexOf('/* ── Le lampadaire (activité 6)'));
 const lamp=html.slice(html.indexOf('function lampJuger(r){'),html.indexOf('const ENCOURAGE_OK'));
 // Ces fixtures isolent le validateur de rédaction. Le banc Python réel n’est pas exécuté par ce test Node.
 const code="while True:\n    L = lire_luminosite()\n    if L < 20:\n        allumer_lampadaire()\n    elif L > 60:\n        eteindre_lampadaire()";
 const sortie="Fin de la nuit\nle soir : 1 basculement\npendant la nuit noire : 0 basculement\nle matin : 1 basculement\nà la nuit noire, le lampadaire était allumé\nen plein jour, il était éteint";
 const simulation={code,sortie};
 function run(n,answer,checks,exp={varie:true,plage:true},be=true,l=simulation){
   const z={...answer,reinv:code};
   const c={$:id=>({value:z[id]??"",checked:checks.includes(id)}),txt:id=>String(z[id]??"").trim(),window:{__exp:exp,__lamp:l},beOk:()=>be,beMsg:()=>"banc non exécuté"};
   return vm.runInNewContext(block+'\n'+lamp+'\nCHECKS['+n+']()',c);
 }
 const Q3=(txt=texte3,changes={})=>({...choix3,a3_journal:txt,...changes});
 const Q6=(txt=texte6,changes={})=>({...choix6,a6_just:txt,...changes});
 const essais=[
 ['A3 texte concis relu',3,Q3(),cases3,undefined,true,undefined,true,4],
 ['A3 texte absurde non relu',3,Q3(mauvaise),[],undefined,true,undefined,false,4],
 ['A3 vide',3,Q3(''),cases3,undefined,true,undefined,false,4],
 ['A3 relecture partielle',3,Q3(),cases3.slice(0,2),undefined,true,undefined,false,4],
 ['A3 choix faux',3,Q3(texte3,{a3_q1:"faux"}),cases3,undefined,true,undefined,false,3],
 ['A3 aucun essai banc',3,Q3(),cases3,{varie:false,plage:false},true,undefined,false,4],
 ['A3 plage manquante',3,Q3(),cases3,{varie:true,plage:false},true,undefined,false,4],
 ['A3 Python non validé',3,Q3(),cases3,undefined,false,undefined,false,4],
 ['A6 justification concise relue',6,Q6(),cases6,undefined,true,undefined,true,6],
 ['A6 texte absurde non relu',6,Q6(mauvaise),[],undefined,true,undefined,false,6],
 ['A6 vide',6,Q6(''),cases6,undefined,true,undefined,false,6],
 ['A6 relecture partielle',6,Q6(),cases6.slice(0,1),undefined,true,undefined,false,6],
 ['A6 seuil 4/5 étiquettes',6,Q6(texte6,{a6_c1:"faux"}),cases6,undefined,true,undefined,true,5],
 ['A6 3/5 étiquettes',6,Q6(texte6,{a6_c1:"faux",a6_c2:"faux"}),cases6,undefined,true,undefined,false,4],
 ['A6 QCM faux',6,Q6(texte6,{a6_q1:"faux"}),cases6,undefined,true,undefined,false,5],
 ['A6 exécution absente',6,Q6(),cases6,undefined,true,null,false,6],
 ['A6 programme modifié',6,Q6(),cases6,undefined,true,{...simulation,code:"autre"},false,6],
 ['A6 simulation non conforme',6,Q6(),cases6,undefined,true,{...simulation,sortie:sortie.replace("le soir : 1","le soir : 3")},false,6],
 ];
 let ok=0;
 for(const [label,n,answer,check,exp,be,l,valid,score] of essais){const t=run(n,answer,check,exp,be,l);const out=t.valide===valid&&t.score===score&&t.total===(n===3?4:6);console.log(phase,label,t.score+'/'+t.total,t.valide,out?"OK":"ÉCHEC");if(out)ok++}
 console.log(phase,ok+'/'+essais.length); if(phase==='après'&&ok!==essais.length)process.exitCode=1;
}
