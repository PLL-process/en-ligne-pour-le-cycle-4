import fs from 'node:fs'; import vm from 'node:vm'; import assert from 'node:assert/strict';
const name='sequence_3e_C8.2_mat-de-la-station.html';
const html=fs.readFileSync(process.argv[2]||new URL(name,import.meta.url),'utf8');
// DOM minimal : logique de migration et sauvegarde ; ni navigateur ni mise en page.
const save=html.slice(html.indexOf('function save(){'),html.indexOf('document.addEventListener("input", () => {',html.indexOf('function save(){')));
const rel=html.slice(html.indexOf('function relectureProtocole(){'),html.indexOf('const CHECKS = {'));
const migration=html.slice(html.indexOf('// Les validations antérieures fondées'),html.indexOf('bascule("flex"); majLecture100();',html.indexOf('// Les validations antérieures fondées')));
const names=['a2proto','a2q1','a2q2','a2q3','a2q4','a2q5','a2q6','a2_relue_1','a2_relue_2','a2_relue_3','a2_relue_4','a2_relue_5','a2_relue_6','a2_relue_7','rappel-test','fb2','hyp','rappelHyp'];
function app(initial){
 const fields=Object.fromEntries(names.map(id=>[id,{id,value:'',checked:false,type:id.includes('_relue_')||id==='rappel-test'?'checkbox':'text',className:'',textContent:'',handlers:{},addEventListener(e,fn){this.handlers[e]=fn;}}]));
 const key='seq_3e_C8_2_mat_station',db={[key]:JSON.stringify(initial)},window={};
 const document={querySelectorAll:s=>{
   if(s.includes('.note-autocontrole'))return Object.values(fields).filter(f=>f.type==='checkbox');
   if(s.startsWith('input, select'))return Object.values(fields).filter(f=>!['fb2','rappelHyp'].includes(f.id));
   if(s.includes('a2q1 input'))return names.filter(id=>/^a2q[1-6]$/.test(id)).map(id=>fields[id]);
   if(s.includes('#billet')||s.includes('.positionnement'))return [];
   throw Error(s);
 },querySelector:()=>null};
 const c={KEY:key,$:id=>fields[id]||null,document,window,rompus:{flex:new Set(),trac:new Set()},ongletActif:null,location:{hash:'#a2proto'},localStorage:{getItem:k=>db[k],setItem:(k,v)=>db[k]=v},majProto(){},majBandeau(){}};
 vm.createContext(c);vm.runInContext(save+'\n'+rel+'\nrestore();\n'+migration,c);
 return {fields,window,stored:()=>JSON.parse(db[key])};
}
const old={inputs:{a2proto:'protocole conservé',a2q4:'300','rappel-test':true},exp:{valides:{1:1,2:1,3:1},flex5:true},flex:['x'],trac:[],billet:{},radios:{}};
const newer=structuredClone(old);for(let i=1;i<=7;i++)newer.inputs['a2_relue_'+i]=true;
let n=0;function test(label,fn){fn();n++;console.log('OK',label)}
test('migration A2 seule ; texte, décisions et flexion conservés',()=>{let a=app(old);assert.equal(a.window.__exp.valides[2],0);assert.equal(a.window.__exp.valides[1],1);assert.equal(a.window.__exp.valides[3],1);assert.equal(a.fields.a2proto.value,'protocole conservé');assert.equal(a.fields.a2q4.value,'300');assert.equal(a.fields['rappel-test'].checked,true);assert.equal(a.stored().exp.flex5,true);assert.deepEqual(a.stored().flex,['x'])});
test('relecture déclarée et validation restaurées',()=>{let a=app(newer);assert.equal(a.window.__exp.valides[2],1);assert.equal(a.fields.a2_relue_7.checked,true)});
test('modification du protocole : toutes déclarations retirées et texte sauvegardé',()=>{let a=app(newer);a.fields.a2proto.value='nouveau';a.fields.a2proto.handlers.input();assert.equal(a.window.__exp.valides[2],0);assert.equal(a.window.__exp.valides[1],1);assert.equal(a.fields.a2_relue_1.checked,false);assert.equal(a.stored().inputs.a2proto,'nouveau');assert.equal(a.stored().inputs.a2_relue_7,false)});
test('décocher : validation A2 retirée, protocole conservé',()=>{let a=app(newer);a.fields.a2_relue_7.checked=false;a.fields.a2_relue_7.handlers.change();assert.equal(a.window.__exp.valides[2],0);assert.equal(a.stored().inputs.a2proto,'protocole conservé');assert.equal(a.stored().inputs.a2_relue_7,false)});
test('changer un seuil retire A2 sans effacer le protocole et la relecture',()=>{let a=app(newer);a.fields.a2q4.value='999';a.fields.a2q4.handlers.input();assert.equal(a.window.__exp.valides[2],0);assert.equal(a.stored().inputs.a2q4,'999');assert.equal(a.stored().inputs.a2_relue_7,true);assert.equal(a.stored().inputs.a2proto,'protocole conservé')});
console.log(n+'/5');
