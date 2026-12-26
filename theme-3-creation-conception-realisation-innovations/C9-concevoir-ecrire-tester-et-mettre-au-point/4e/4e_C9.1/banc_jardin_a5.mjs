import fs from 'node:fs'; import vm from 'node:vm';
const name='sequence_4e_C9_jardin-programme.html';
const paths=process.argv.includes('--compare')?[['avant','jardin_a5_before/'+name],['après','jardin_a5_after/'+name]]:[['après',process.argv[2]||new URL(name,import.meta.url)]];
for (const [phase,f] of paths){
 const h=fs.readFileSync(f,'utf8');
 const model=h.slice(h.indexOf('const TREMBLEMENT ='),h.indexOf('\nif($("btnTrembler"))'))+'\n'+h.slice(h.indexOf('const MATINEE ='),h.indexOf('/* ── Le Python, écrit par les blocs'));
 const checks=h.slice(h.indexOf('const CHECKS = {'),h.indexOf('/* ── Le lampadaire (activité 6)'));
 const values={at_n:"2",at_sb:"35",at_sh:"45",at_b1_cmp:"<",at_b1_ref:"SEUIL_BAS",at_b1_act:"on",at_b2_on:"1",at_b2_cmp:">",at_b2_ref:"SEUIL_HAUT",at_b2_act:"off",at_sinon_on:"1",at_sinon_act:"rien",a5_q1:"6 fois",a5_q2:"oui : c'est la règle",a5_q3:"d'un capteur réel",a5_q4:"RIEN",a5_q5:"une mémoire",a5_diag:"Le relais s’use, la pompe s’arrête souvent : arrosage irrégulier.",a5_n1:"8",a5_n2:"0"};
 const flags={clignote:true,hysteres:true};let checksRead=[1,2];
 const c={window:{__exp:flags},$:id=>({value:values[id]||"",checked:checksRead.includes(Number(id.split('_').at(-1)))}),txt:id=>(values[id]||"").trim(),num:id=>parseInt(values[id],10)};
 vm.createContext(c);const run=code=>vm.runInContext(code,c);run(model+'\n'+checks);
 const j=run('atelierJuger()');values.at_res_sig=run('atSignature(atLire())');values.at_res_t=String(j.t.n);values.at_res_m=String(j.a.n);
 const base={...values}; let n=0,all=0;
 function check(label,vars={},opts={},expected=false){Object.assign(values,base,vars);Object.assign(flags,{clignote:true,hysteres:true},opts.flags||{});checksRead=opts.read||[1,2];let result=run('CHECKS[5]()');all++;if(result.valide===expected)n++;console.log(phase,label,result.valide, result.valide===expected?'OK':'ÉCART');}
 const long='Le relais s’use et la pompe s’arrête sans cesse, l’arrosage est donc irrégulier pour la plante.';
 check('diagnostic concis, 8 et 0',{}, {},true);
 for(const [a,b] of [['99','-7'],['999','-1'],['8.5','0.9'],['4','1'],['','0'],['8',''],['8','1'],['6','0']])check('compteurs '+a+'/'+b,{a5_diag:long,a5_n1:a,a5_n2:b});
 check('diagnostic long, correct', {a5_diag:long},{},true);
 check('diagnostic répété sans relecture',{a5_diag:'99. '.repeat(30)},{read:[]});
 check('diagnostic vide',{a5_diag:''},{});
 check('une seule case',{a5_diag:long},{read:[1]});
 check('signature obsolète',{a5_diag:long,at_res_sig:'autre'});
 check('trace tremblement absente',{a5_diag:long,at_res_t:''});
 check('trace matinée absente',{a5_diag:long,at_res_m:''});
 check('trace tremblement incompatible',{a5_diag:long,at_res_t:'1'});
 check('trace matinée incompatible',{a5_diag:long,at_res_m:'99'});
 check('programme de départ non exécuté',{a5_diag:long},{flags:{clignote:false}});
 check('programme courant faux',{a5_diag:long,at_sinon_act:'off'});
 check('choix faux',{a5_diag:long,a5_q4:'incorrect'});
 console.log(phase,n+'/'+all);if(phase==='après'&&n!==all)process.exitCode=1;
}
