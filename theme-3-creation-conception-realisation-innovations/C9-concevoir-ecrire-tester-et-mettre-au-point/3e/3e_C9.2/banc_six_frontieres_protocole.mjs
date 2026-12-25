/* Contrôle de présence des six valeurs entières, sans noter la rédaction.
   node banc_six_frontieres_protocole.mjs [page.html] */
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const paths=process.argv.slice(2);
if(!paths.length) paths.push(...['alerte_cyclonique','1_besoin-et-algorithme','2_programmer','3_interaction','4_recette'].map(n=>new URL('./sequence_3e_C9.2-C8.3_station_'+n+'.html',import.meta.url)));
let total=0,ok=0;
for(const path of paths){
 const html=fs.readFileSync(path,'utf8');
 const code=html.match(/const CHECKS = \{[\s\S]*?\n\};/)[0];
 let texte='', score=5;
 const reponses={a6_v1:'40 km/h',a6_v2:'117 ET 118',a6_v3:'OURAGAN MAJEUR',a6_v4:'chronométrer',a6_v5:'il faut prouver'};
 const fn=vm.runInNewContext(code+'\nCHECKS[6]',{$:id=>({value:Object.keys(reponses).indexOf(id)<score?reponses[id]:''}),txt:()=>texte.trim().toLowerCase()});
 const fin='Performance : chronométrer le délai entre le changement du vent et l’affichage. Interaction : appui bouton, puis nouvelle alerte. Décision : recette si 13/13 conformes.';
 const debut='Nominaux : 40, 90, 150, 200. Frontières : ';
 const normal='62, 63, 117, 118, 177, 178';
 function test(n,front,suite,attendu,nb=5,pre=debut){
  total++;texte=pre+front+'. '+suite;score=nb;
  const r=fn();try{assert.equal(r.score,nb);assert.equal(r.valide,attendu);ok++;console.log('OK',n)}
  catch(e){console.log('ÉCHEC',n,'valide=',r.valide,'attendu=',attendu,'score=',r.score)}
 }
 test('six exactes',normal,fin,true);
 test('ordre libre','177/178 ; 62/63 ; 117/118',fin,true);
 test('4 seulement','62, 63, 117, 118',fin,false);
 test('5 seulement','62, 63, 117, 118, 177',fin,false);
 test('sous-chaînes trompeuses','162, 163, 1117, 1118, 1177, 1178',fin,false);
 test('décimaux voisins','62,5 ; 63,5 ; 117,5 ; 118,5 ; 177,5 ; 178,5',fin,false);
 test('valeurs négatives','-62, -63, -117, -118, -177, -178',fin,false);
 test('62,0 entier','62,0 ; 63,0 ; 117,0 ; 118,0 ; 177,0 ; 178,0',fin,true);
 test('unités collées','62km/h, 63km/h, 117km/h, 118km/h, 177km/h, 178km/h',fin,true);
 test('paires avec tiret','62-63 ; 117-118 ; 177-178',fin,true);
 test('nombres incorporés dans des identifiants','x62, x63, x117, x118, x177, x178',fin,false);
 test('notations exponentielles','62e2, 63e2, 117e2, 118e2, 177e2, 178e2',fin,false);
 test('score 4/5 refusé',normal,fin,false,4);
 test('protocole concis',normal,'Chrono : délai < 1 s. Bouton : couper puis réarmer. 13/13 : recette.',true,5,'40,90,150,200 ; ');
 test('sans essai de temps',normal,'Interaction : bouton et alerte ; décision : les 13 essais doivent être conformes. Je dois aussi faire un protocole avant de procéder.',false);
 test('sans interaction',normal,'Performance : chronométrer. Décision : tous les essais conformes. Je dois aussi documenter les observations dans le rapport de recette.',false);
}
console.log(ok+'/'+total);if(ok!==total)process.exitCode=1;
