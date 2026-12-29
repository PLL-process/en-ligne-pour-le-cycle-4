import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";
import path from "node:path";
import {fileURLToPath} from "node:url";
const dir = path.dirname(fileURLToPath(import.meta.url));
const file = process.argv[2] || path.join(dir, 'sequence_3e_C8.1_mat-de-la-station.html');
const html = fs.readFileSync(file, 'utf8');
let tests = 0;
const ok = (condition, label) => { assert.ok(condition, label); tests++; };
const near = (a,b,eps=1e-8) => Math.abs(a-b) <= eps;
function context(source) {
  const elements = {};
  const elt = id => elements[id] ||= {attrs:{},innerHTML:'',setAttribute(k,v){this.attrs[k]=String(v);}};
  const code=source.slice(source.indexOf('const PROFILES ='),source.indexOf('\nfunction simuler(){'));
  const box=vm.createContext({document:{getElementById:elt}});
  vm.runInContext(code,box);
  return {elements,elt,box,run:expr=>vm.runInContext(expr,box)};
}
const m=context(html);
function parsePath(d) {
  const start=d.match(/^M([\d.\-]+) ([\d.\-]+)/);
  const segs=[...d.matchAll(/ C([\d.\-]+) ([\d.\-]+) ([\d.\-]+) ([\d.\-]+) ([\d.\-]+) ([\d.\-]+)/g)].map(s=>s.slice(1).map(Number));
  return {start:start.slice(1).map(Number),segs};
}
function normalized(t,h,cas) {
  // Independent normalized Euler–Bernoulli result: end force plus uniform line load.
  const cfg=m.run('CFG'),ref=m.run('PROFILES[0]');
  const p=.5*cfg.rho*(cfg.vent/3.6)**2;
  const w=p*ref.cd*(ref.largeur/1000)/1000,fb=p*cfg.cdBoitier*cfg.aireBoitier;
  const U=cas==='vent' ? w*h**4/8 : 0, P=cas==='vent' ? fb*h**3/3 : 1;
  return (P*(3*t*t-t*t*t)/2 + U*(6*t*t-4*t*t*t+t**4)/3)/(P+U);
}
for (const h of [1200,1500,2000]) for (const cas of ['banc','vent']) for (const f of [0,1,13,34]) {
  m.run(`dessiner(${h}, "${cas}", ${f})`);
  let {start,segs}=parsePath(m.elt('matPath').attrs.d);
  const yTete=252-192*h/2000;
  ok(start[0]===110 && start[1]===252, 'pied immobile');
  ok(segs.length===8 && segs.flat().every(Number.isFinite), '8 courbes cubiques finies');
  ok(near(segs[0][0],110) && segs[0][1]<252, 'tangente verticale au pied');
  ok(near(segs.at(-1)[4],110+f) && near(segs.at(-1)[5],yTete), 'tête à la flèche affichée');
  ok(f===0 ? near(segs[3][4],110) : segs[3][4]-110 < f/2, 'déplacement mi-hauteur inférieur à moitié flèche');
  ok(segs.every((seg,i)=>near(seg[4],110+f*normalized((i+1)/8,h,cas))), 'positions exactes aux noeuds');
  ok(segs.every((seg,i)=>i===0||seg[4]>=segs[i-1][4]-1e-8), 'déplacement monotone');
  ok(near(+m.elt('boitier').attrs.x,94+f)&&near(+m.elt('boitier').attrs.y,yTete-22),'coffret suit la tête');
  const arr=[...m.elt('fleches').innerHTML.matchAll(/ L([\d.\-]+) ([\d.\-]+)/g)].map(x=>[+x[1],+x[2]]);
  ok(cas==='banc'?arr.length===1:arr.length>1,'flèches conforme au cas de charge');
  ok(arr.every(([x,y])=>near(x,y<=yTete+2?92+f:104+f*normalized((252-y)/(252-yTete),h,cas),.051)),'pointes des flèches suivent le bord courbé');
}
const k=m.run('coefficient(PROFILES[4],2000,"vent","elastique")');
ok(k>1 && k<3, 'k=2,7 : contrainte sous limite, marge exigée manque');
ok(!html.includes("il resterait tordu") && /la contrainte calculée reste sous la limite élastique/i.test(html), 'correction scientifique');
if(process.argv[3]){
 const old=context(fs.readFileSync(process.argv[3],'utf8'));
 for (const h of [1200,1500,2000]) for (const cas of ['banc','vent']) for (const crit of ['elastique','rupture']) for(let i=0;i<5;i++){
  const expr=`JSON.stringify([moment(PROFILES[${i}],${h},"${cas}"),fleche(PROFILES[${i}],${h},"${cas}"),contrainte(PROFILES[${i}],${h},"${cas}"),coefficient(PROFILES[${i}],${h},"${cas}","${crit}"),tient(PROFILES[${i}],${h},"${cas}","${crit}")])`;
  ok(m.run(expr)===old.run(expr),'résultats avant/après identiques');
 }
 // Export du vrai SVG de la page, composé avec le résultat réel de dessiner(), sans navigateur.
 for(const [label,c,source] of [['avant',old,fs.readFileSync(process.argv[3],'utf8')],['apres',m,html]]){
   const f=c.run('Math.min(fleche(PROFILES[0],2000,"vent")*0.35,34)');
   const fmm=c.run('fr(fleche(PROFILES[0],2000,"vent"),0)');
   const mom=c.run('fr(moment(PROFILES[0],2000,"vent")/1000,0)');
   c.run(`dessiner(2000,"vent",${f})`);
   let svg=source.match(/<svg viewBox="0 0 220 300" role="img" aria-labelledby="mT mD">.*?<\/svg>/s)[0];
   svg=svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="440" height="600" ');
   svg=svg.replace('<g id="fleches"></g>', `<g id="fleches">${c.elt('fleches').innerHTML}</g>`);
   svg=svg.replace(/(<path id="matPath" d=")[^"]+"/,`$1${c.elt('matPath').attrs.d}"`);
   svg=svg.replace(/(<rect id="boitier" x=")[^"]+" y="[^"]+"/,`$1${c.elt('boitier').attrs.x}" y="${c.elt('boitier').attrs.y}"`);
   svg=svg.replace('flèche : —',`flèche : ${fmm} mm`).replace('moment : —',`moment : ${mom} N·m`);
   svg=svg.replace(/(<rect x="0" y="252")/, '<rect x="0" y="0" width="220" height="300" fill="#050f24"/>$1');
   fs.writeFileSync(path.join(dir,label+'.svg'),svg);
 }
}
console.log(`${tests} assertions réussies ; coefficient de référence = ${k.toFixed(3)}`);
