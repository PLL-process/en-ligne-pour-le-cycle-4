import fs from 'node:fs'; import vm from 'node:vm';
const name='sequence_3e_C2_pekin_borne.html';
const choice2={a2_v1:"un storyboard",a2_v2:"une carte d'empathie",a2_v3:"un algorigramme",a2_v4:"un parcours utilisateur",a2_v5:"un tableau comparatif",a2_v6:"un graphique",a2_1:"à écarter : il se lit trop lentement",a2_2:"à écarter : ses formes ne lui disent rien",a2_3:"insuffisante seule : il lui faut la logique exacte",a2_4:"oui, en l'adaptant pour l'un des deux",a2_5:"montrer que son angle mort ne gêne pas ce destinataire",a2_6:"faible : elle vaudrait pour n'importe quel destinataire"};
const choice4={a4_1:"ton destinataire peut agir, dans le temps qu'il a",a4_2:"tenir en une page, sans jargon, avec un ordre de grandeur",a4_3:"être compris en trois secondes",a4_4:"le destinataire, le mode, et ce que tu as laissé de côté"};
const good2="Technicien : algorigramme, ordre exact ; angle mort : ressenti inutile.\nÉlue : graphique, budget ; angle mort : détails techniques.\nUsager : storyboard, geste immédiat ; angle mort : chiffres inutiles.";
const good4="Pour l’élue, le graphique quantifie les abandons pour décider du budget. J’ai écarté les détails du programme, inutiles pour sa décision.";
const bad2=Array.from({length:3},()=>("technicien élue usager algorigramme graphique storyboard angle mort rien ").repeat(3)).join('\n');
const bad4=("élue graphique laissé de côté rien ").repeat(9);
const compare=process.argv.includes('--compare');
const inputs=compare ? [['before','pekin_before/'+name],['after','pekin_after/'+name]] : [['after',process.argv[2]||new URL(name,import.meta.url)]];
for(const [phase,path] of inputs){
 const html=fs.readFileSync(path,'utf8');const raw=html.slice(html.indexOf('const CHECKS = {'),html.indexOf('$("pekin-jouer").addEventListener'));
 let n=0,passed=0;
 function check(i,values,boxes=[],prior=true){let c={val:id=>values[id]||"", $:id=>({checked:boxes.includes(id)}),localStorage:{getItem:()=>JSON.stringify({reussi:prior})}};return vm.runInNewContext(raw+'\nCHECKS['+i+']()',c)}
 const b2=[1,2,3,4].map(i=>'a2_relue_'+i),b4=[1,2,3].map(i=>'a4_relue_'+i);
 let cases=[
 ['A2 concis relu',2,{...choice2,a2_appar:good2},b2,true,true],
 ['A2 répétition non relue',2,{...choice2,a2_appar:bad2},[],true,false],
 ['A2 vide',2,{...choice2,a2_appar:''},b2,true,false],
 ['A2 trois déclarations',2,{...choice2,a2_appar:good2},b2.slice(0,3),true,false],
 ['A2 score seuil 10/12',2,{...choice2,a2_1:'x',a2_2:'x',a2_appar:good2},b2,true,true],
 ['A2 vocab <5 sur 6',2,{...choice2,a2_v1:'x',a2_v2:'x',a2_appar:good2},b2,true,false],
 ['A2 score 9/12',2,{...choice2,a2_1:'x',a2_2:'x',a2_3:'x',a2_appar:good2},b2,true,false],
 ['A4 concis relu',4,{...choice4,a4_prod:good4},b4,true,true],
 ['A4 répétition non relue',4,{...choice4,a4_prod:bad4},[],true,false],
 ['A4 vide',4,{...choice4,a4_prod:''},b4,true,false],
 ['A4 deux déclarations',4,{...choice4,a4_prod:good4},b4.slice(0,2),true,false],
 ['A4 préalable absent',4,{...choice4,a4_prod:good4},b4,false,false],
 ['A4 score seuil 3/4',4,{...choice4,a4_4:'x',a4_prod:good4},b4,true,true],
 ['A4 score 2/4',4,{...choice4,a4_4:'x',a4_3:'x',a4_prod:good4},b4,true,false],
 ];
 for(const [label,i,v,boxes,prior,expected] of cases){const r=check(i,v,boxes,prior);let ok=r.valide===expected;console.log(phase,label,r.score+'/'+r.total,r.valide,ok?'OK':'ÉCHEC');n++;passed+=ok;}
 console.log(phase,passed+'/'+n);if(phase==='after'&&passed!==n)process.exitCode=1;
}
