/* Banc local : node banc_station_batteries.cjs [source .ep]. */
const fs = require('node:fs'), vm = require('node:vm'), path = require('node:path');
const src = fs.readFileSync(process.argv[2] || path.join(__dirname,'ep-station-batteries.ep'),'utf8');
const els = new Map(), id = s => {
  if (!els.has(s)) els.set(s,{textContent:'',hidden:false,style:{},attrs:{},setAttribute(k,v){this.attrs[k]=String(v)}});
  return els.get(s);
};
let config;
const doc={getElementById:id,querySelector:s=>id(s)};
const run = {document:doc,window:{EssaiPredit:true},EssaiPredit:(_f,c)=>{config=c;}};
vm.runInNewContext(src.match(/<script>([\s\S]*?)<\/script>/)[1],run);
let total=0, failures=0;
function check(name,good){total++;if(!good){failures++;console.error('FAIL',name);}}
const question=doc.querySelector('.ep-question-ecrite[data-ep="ep-station-batteries"]');
for (const [t,a,b,pa,pb] of [[0,0,0,6,12],[0.5,3,6,6,12],[1,6,12,6,0],[1.5,9,12,6,0],[2,12,12,0,0],[0,0,0,6,12]]) {
 config.appliquer({t});
 check(t+' A Wh',id('epsbEA').textContent==='énergie fournie : '+a+' Wh');
 check(t+' B Wh',id('epsbEB').textContent==='énergie fournie : '+b+' Wh');
 check(t+' A W',id('epsbPA').textContent.startsWith('puissance : '+pa+' W'));
 check(t+' B W',id('epsbPB').textContent.startsWith('puissance : '+pb+' W'));
 check(t+' A point',id('epsbCA').attrs.points.endsWith((40+140*t)+','+(210-12*a)));
 check(t+' B point',id('epsbCB').attrs.points.endsWith((40+140*t)+','+(210-12*b)));
 check(t+' question visible seulement à la fin',question.hidden===(t<2));
 check(t+' indicateur visible avant fin',id('epsbAttente').hidden===(t>=2));
}
check('prévisions et clés',config.essais.length===2 && config.essais[0].juste===1 && config.essais[1].juste===2);
check('repli final',src.includes('puissance : 0 W (fin d’essai)'));
check('aucune capacité épuisée présumée',!src.includes('a tout donné') && src.includes('capacité totale'));
config.appliquer(config.imprimer);
check('état imprimable complet',question.hidden===false && id('epsbEA').textContent.endsWith('12 Wh'));
console.log(total-failures+'/'+total+' assertions'); process.exitCode=failures?1:0;
