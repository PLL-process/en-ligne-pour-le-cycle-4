import fs from 'node:fs'; import vm from 'node:vm'; import assert from 'node:assert/strict';
const name='sequence_4e_C9_jardin-programme.html';
const html=fs.readFileSync(process.argv[2]||new URL(name,import.meta.url),'utf8');
// DOM minimal : vérifie la logique propre au lot collect/restore, migration et écouteurs.
// Ce n'est pas un test de navigateur : le rendu, le moteur Mission et la console Python sont vérifiés séparément.
let fragment=html.slice(html.indexOf('const KEY = "seq_4e_C9_jardin-connecte"'),html.indexOf('document.addEventListener("input", e=>{\n  if(e.target.matches',html.indexOf('const KEY = "seq_4e_C9_jardin-connecte"')));
const migration=html.slice(html.indexOf('// Une ancienne validation par longueur'),html.indexOf('atelierInit();',html.indexOf('// Une ancienne validation par longueur')));
const names=['a3_journal','a6_just','py_a3','reinv','a3_relue_1','a3_relue_2','a3_relue_3','a6_relue_1','a6_relue_2','fb3','fb6','savedNote','rappel-test'];
const makeDOM=()=>{
 const fields=Object.fromEntries(names.map(id=>[id,{id,value:'',checked:false,type:id.includes('_relue_')||id==='rappel-test'?'checkbox':'textarea',className:'',textContent:'',handlers:{},addEventListener(e,fn){this.handlers[e]=fn;}}]));
 return {...fields};
};
let n=0;
function test(label,fn){fn();n++;console.log('OK',label)}
function app(initial){
 const fields=makeDOM(), key='seq_4e_C9_jardin-connecte', db={[key]:JSON.stringify(initial)}, win={};
 const document={getElementById:id=>fields[id]||null,querySelectorAll:s=>{
   if(s.includes('.note-autocontrole'))return Object.values(fields).filter(f=>f.type==='checkbox');
   if(s==='input[id], select[id], textarea[id]')return Object.values(fields).filter(f=>!f.id.startsWith('fb')&&f.id!=='savedNote');
   if(s.includes('radio'))return [];
   throw Error(s);
 },querySelector:()=>null};
 const c={document,window:win,localStorage:{getItem:k=>db[k],setItem:(k,v)=>db[k]=v},majProgress(){},majTaches(){},setTimeout(){}};
 vm.createContext(c);vm.runInContext(fragment+'\nrestore();\n'+migration,c);
 return {fields,win,db,key,save:()=>vm.runInContext('save(false)',c),stored:()=>JSON.parse(db[key])};
}
const old={inputs:{a3_journal:'abc',a6_just:'def','rappel-test':true},radios:{},valid:{act1:true,act3:true,act6:true},exp:{varie:true,plage:true}};
test('migration retire A3/A6 et conserve A1, textes et essais',()=>{let a=app(old);assert.equal(a.win.__valid.act1,true);assert.equal(a.win.__valid.act3,false);assert.equal(a.win.__valid.act6,false);assert.equal(a.fields.a3_journal.value,'abc');assert.equal(a.fields.a6_just.value,'def');assert.equal(a.win.__exp.varie,true);assert.equal(a.stored().valid.act3,false);assert.equal(a.fields['rappel-test'].checked,true)});
const complete=structuredClone(old);for(const id of names.filter(id=>id.includes('_relue_'))) complete.inputs[id]=true;
test('les validations relues restent valides et les cases restaurées',()=>{let a=app(complete);assert.equal(a.win.__valid.act3,true);assert.equal(a.win.__valid.act6,true);assert.equal(a.fields.a3_relue_2.checked,true);assert.equal(a.fields.a6_relue_1.checked,true)});
test('modifier le journal vide les seules déclarations A3, retire son état et le sauvegarde',()=>{let a=app(complete);a.fields.a3_journal.value='nouveau';a.fields.a3_journal.handlers.input();assert.equal(a.win.__valid.act3,false);assert.equal(a.win.__valid.act6,true);assert.equal(a.fields.a3_relue_1.checked,false);assert.equal(a.fields.a6_relue_1.checked,true);assert.equal(a.stored().inputs.a3_journal,'nouveau');assert.equal(a.stored().inputs.a3_relue_1,false)});
test('décocher A6 retire A6 seul et conserve le texte',()=>{let a=app(complete);a.fields.a6_relue_1.checked=false;a.fields.a6_relue_1.handlers.change();assert.equal(a.win.__valid.act6,false);assert.equal(a.win.__valid.act3,true);assert.equal(a.stored().inputs.a6_just,'def');assert.equal(a.stored().inputs.a6_relue_1,false)});
test('changer le programme du lampadaire retire les déclarations A6, pas A3',()=>{let a=app(complete);a.fields.reinv.handlers.input();assert.equal(a.win.__valid.act6,false);assert.equal(a.fields.a6_relue_2.checked,false);assert.equal(a.win.__valid.act3,true);assert.equal(a.fields.a3_relue_2.checked,true)});
test('changer le programme du jardin retire les déclarations A3, pas A6',()=>{let a=app(complete);a.fields.py_a3.handlers.input();assert.equal(a.win.__valid.act3,false);assert.equal(a.fields.a3_relue_2.checked,false);assert.equal(a.win.__valid.act6,true);assert.equal(a.fields.a6_relue_2.checked,true)});
test('un texte vidé au rechargement retire la validation même si les cases sont cochées',()=>{let data=structuredClone(complete);data.inputs.a3_journal=' ';let a=app(data);assert.equal(a.win.__valid.act3,false);assert.equal(a.win.__valid.act6,true)});
console.log(n+'/7');
