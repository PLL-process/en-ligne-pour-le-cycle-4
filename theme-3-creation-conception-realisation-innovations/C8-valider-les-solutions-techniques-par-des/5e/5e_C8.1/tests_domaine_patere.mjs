import assert from 'node:assert/strict';
import vm from 'node:vm';
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';

const f = process.argv[2] || fileURLToPath(new URL('sequence_5e_C8.1_patere-du-hall.html', import.meta.url)); 
const html = fs.readFileSync(f, 'utf8');
const start = html.indexOf('const MAT = ');
const end = html.indexOf('/* ── vérificateurs', start);
assert.ok(start >= 0 && end > start);
const code = html.slice(start, end);
const elements = new Map();
function make(){
  const o = {textContent:'', innerHTML:'', style:{}, attrs:{}, hidden:false, tBodies:[{innerHTML:''}], children:[],
    addEventListener(name,fn){this[name]=fn},
    setAttribute(k,v){this.attrs[k]=String(v)},
    removeAttribute(k){delete this.attrs[k]},
    focus(){this.focused=true},
    replaceChildren(){this.children=[]},
    appendChild(n){this.children.push(n)}
  }; return o;
}
function el(id){if(!elements.has(id))elements.set(id,make());return elements.get(id);}
const context={document:{getElementById:el,createElement:make},window:{__exp:{}},save:()=>{context.saves++},saves:0,console};
vm.createContext(context);
vm.runInContext(code,context);
const mats=vm.runInContext('MAT',context);
const geo=vm.runInContext('GEO',context);
assert.equal(vm.runInContext('typeof domaineModele',context), 'function'); 
const classify=(m,s)=>{context.matTest=m;context.sTest=s;return vm.runInContext('domaineModele(matTest,sTest)',context)};
const calc=(m,kg,which='calculer')=>{el('mat').value=m.nom;el('charge').valueAsNumber=kg;el(which).click();};
let n=0;
function check(condition,label){assert.ok(condition,label);n++;}
for(const mat of mats){
 const e=mat.sigma_e,r=mat.sigma_r, delta=0.01;
 const cases=[[e/geo.coef-delta,'marge'],[e/geo.coef,'marge'],[e/geo.coef+delta,'sans-marge'],[e-delta,'sans-marge'],[e,'limite'],[e+delta,'hors-domaine'],[r-delta,'hors-domaine'],[r,'rupture-atteinte'],[r+delta,'rupture-depassee']];
 for(const [s,etat] of cases){
  const res=classify(mat,s);
  check(res.etat===etat,mat.nom+' '+s+' expected '+etat+' got '+res.etat);
  if(s>=e)check(/modèle|calcul/i.test(res.explication)&&!/plie pour toujours|le crochet casse|reste tordu/.test(res.explication),'pas de prédiction '+etat);
 }
 for(let kg=1;kg<=250;kg++){
  let s=kg*geo.g*geo.L/geo.module,k=e/s; 
  const expected=s>r?'rupture-depassee':s===r?'rupture-atteinte':s>e?'hors-domaine':s===e?'limite':k>=geo.coef?'marge':'sans-marge';
  calc(mat,kg);
  check(el('lSigma').textContent===s.toFixed(1).replace('.',',')+' MPa','contrainte inchangée '+mat.nom+' '+kg);
  check(el('lEtatModele').attrs['data-etat']===expected,'état intégré '+mat.nom+' '+kg);
  check(el('lRupture').textContent===r+' MPa','rupture tabulée '+mat.nom);
  check(/ret[eu]nu/.test(el('lVerdict').innerHTML)===(k>=geo.coef),'verdict inchangé '+mat.nom+' '+kg);
 }
}
const pla=mats.find(m=>m.nom.startsWith('PLA'));
calc(pla,250,'ajouter');
check(el('lSigma').textContent==='245,3 MPa','250 kg rendu arrondi');
check(Math.abs(vm.runInContext('contrainte(250)',context)-245.25)<1e-10,'250 kg calcul exact');
check(el('lEtatModele').attrs['data-etat']==='rupture-depassee','PLA hors rupture');
check(/ne (prévoit|calcule) pas/.test(el('lEtatModele').textContent),'mise en garde explicite');
check(el('listeExploration').children.some(e=>/250 kg/.test(e.textContent)&&/rupture/i.test(e.textContent)),'feedback récapitulatif exploration');
check(el('nEssais').textContent===0,'exploration ne remplit pas tableau à 12 kg');
for(const mat of mats) calc(mat,12,'ajouter');
check(el('nEssais').textContent===5,'service 5 essais');
check(el('nRetenus').textContent===4,'service 4 retenus');
check(context.window.__exp.tous===true&&context.window.__exp.bois===true,'preuves service intactes');
for(const kg of [0,251,12.5,NaN]){const before=context.saves;calc(pla,kg,'ajouter');check(el('charge').attrs['aria-invalid']==='true'&&context.saves===before,'entrée rejetée '+kg);}
console.log('PASS '+n+' assertions, 5 matériaux × 250 masses, seuils exacts et boutons sur DOM minimal ; pas de test navigateur visuel.');
