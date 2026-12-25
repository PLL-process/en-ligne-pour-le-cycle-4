/* n°340 : contrôler chaque durée moyenne et maximale. CSV indépendant.
   node banc_mesures_graphique.mjs [sequence.html] [donnees.csv] */
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const html=fs.readFileSync(process.argv[2]||new URL('./sequence_4e_C2_hangzhou_borne.html',import.meta.url),'utf8');
const csv=fs.readFileSync(process.argv[3]||new URL('./donnees_parcours_borne_hangzhou_simulees.csv',import.meta.url),'utf8');
const rows=csv.trim().split(/\r?\n/).slice(1).map(l=>l.split(';'));
assert.equal(rows.length,150);
const stats=['arriver','identifier','choisir','deverrouiller','partir'].map(k=>{
 const g=rows.filter(r=>r[1]===k).map(r=>Number(r[3])); assert.equal(g.length,30);
 return {nom:k==='deverrouiller'?'déverrouiller':k,moy:g.reduce((a,b)=>a+b)/g.length,max:Math.max(...g)};
});
let saisie='', choix=4;
const code=html.match(/const CHECKS = \{[\s\S]*?\n\};/)[0];
const reponses={"a2_1":"parce que personne ne vit la moyenne","a2_2":"que près d'un usager sur trois a dû recommencer","a2_3":"dit ce qui se passe, mais pas ce que les gens ressentent","a2_4":"l'étape « choisir »"};
const fn=vm.runInNewContext(code+'\nCHECKS[2]',{val:id=>id==='a2_graph'?saisie: Object.keys(reponses).indexOf(id)<choix?reponses[id]:''});
const lignes=stats.map(x=>x.nom+' : '+Math.round(x.moy)+' s et '+x.max+' s');
const lecture="Choisir est le plus long en moyenne ; déverrouiller présente le plus grand écart.\nLe graphique ne montre pas le ressenti.";
const longue=lecture+" Les durées renseignent sur la dispersion mais ne prouvent pas la cause du retard.";
let ok=0,total=0;
function test(n,ls,fin,attendu,nb=4){
 total++;saisie=[...ls,fin].join('\n');choix=nb;let r=fn();
 try{assert.equal(r.score,nb);assert.equal(r.valide,attendu);ok++;console.log('OK',n)}
 catch(e){console.log('ÉCHEC',n,'valide=',r.valide,'attendu=',attendu)}
}
test('calculs exacts, lecture concise',lignes,lecture,true);
test('ordre des étapes différent',lignes.slice().reverse(),lecture,true);
test('moyennes décimales exactes',stats.map(x=>x.nom+' : '+x.moy.toFixed(2).replace('.',',')+' s et '+x.max+' s'),lecture,true);
test('libellés maximum puis moyenne',stats.map(x=>x.nom+': max '+x.max+' s, moyenne '+Math.round(x.moy)+' s'),lecture,true);
test('moyenne erronée',[lignes[0],lignes[1], 'choisir : 99 s et 62 s',...lignes.slice(3)],longue,false);
test('maximum erroné',[...lignes.slice(0,3),'déverrouiller : 29 s et 999 s',lignes[4]],longue,false);
test('inversion des valeurs',lignes.map((l,i)=>i===1?'identifier : 27 s et 14 s':l),longue,false);
test('étape dupliquée',[...lignes.slice(0,4),lignes[0]],longue,false);
test('étape absente',lignes.slice(0,4),longue,false);
test('dix chiffres sans mesures',lignes.map((l,i)=>l.split(':')[0]+': 11 s et 11 s'),longue,false);
test('durée négative',lignes.map((l,i)=>i===1?'identifier : -14 s et 27 s':l),longue,false);
test('lecture absente',lignes,'',false);
test('lecture incomplète',lignes,'Choisir et déverrouiller.',false);
test('seuil 3/4',lignes,lecture,true,3);
test('seuil 2/4',lignes,lecture,false,2);
console.log(ok+'/'+total);if(ok!==total)process.exitCode=1;
