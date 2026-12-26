import fs from 'node:fs'; import vm from 'node:vm';
const name='sequence_3e_C4.3-C4.6_station_alerte_cyclonique.html';
const paths=process.argv.includes('--compare')?[['avant','station_energie_before/'+name],['après','station_energie_after/'+name]]:[['après',process.argv[2]||new URL(name,import.meta.url)]];
for (const [phase,fn] of paths){
 const h=fs.readFileSync(fn,'utf8');
 const data=h.slice(h.indexOf('const DATA='),h.indexOf('/* ══════ Sauvegarde locale'));
 const check=h.slice(h.indexOf('const CHECKS = {'),h.indexOf('const ENCOURAGE_OK'));
 let vals={},checked=[];
 const c={window:{},$:id=>({value:vals[id]??"",checked:checked.includes(id)}),txt:id=>String(vals[id]??"").trim().toLowerCase(),num:id=>parseFloat(String(vals[id]??"").replace(',','.'))};
 vm.createContext(c);const run=code=>vm.runInContext(code,c);run(data+'\n'+check);
 const ref=run('[DATA.find(r=>r[5]==="rouge")[0],Math.min(...DATA.map(r=>r[3])),Math.max(...DATA.map(r=>r[2])),DATA.findIndex(r=>r[5]==="violette")-DATA.findIndex(r=>r[5]==="orange")]');
 if(JSON.stringify(ref)!=='["29 08:00",966.8,223,24]')throw Error('données divergentes');
 const base={a6_1:'08',a6_2:'966.8',a6_3:'223',a6_4:'24',a6_conc:'La pression décroît lorsque le vent augmente. Deux mesures concordantes limitent les fausses alertes liées à un capteur défaillant.'};
 let n=0,total=0;
 function trial(label,changes={},relues=[1,2],score=4,valid=true){
  vals={...base,...changes};checked=relues.map(i=>'a6_relue_'+i);
  const r=run('CHECKS[6]()');let ok=r.score===score&&r.valide===valid;total++;if(ok)n++;console.log(phase,label,r.score,r.valide,ok?'OK':'ÉCART');
 }
 trial('conclusion pertinente sans mots imposés');
 trial('8',{a6_1:'8'});trial('08 h',{a6_1:'08 h'});trial('8:00',{a6_1:'8:00'});
 for(const v of ['-8','8abc','8.0','h8','08:30','18',''])trial('heure '+v,{a6_1:v},[1,2],3,true);
 for(const v of ['966.7','966.9','966.8abc',''])trial('pression '+v,{a6_2:v},[1,2],3,true);
 trial('virgule',{a6_2:'966,8'});trial('rafale fausse',{a6_3:'224'},[1,2],3,true);
 trial('durée fausse',{a6_4:'25'},[1,2],3,true);
 trial('deux relevés faux',{a6_1:'-8',a6_2:'966.9'},[1,2],2,false);
 trial('répétition sans relecture',{a6_conc:'baisse '.repeat(8)},[],4,false);
 trial('texte vide déclaré',{a6_conc:''},[1,2],4,false);
 trial('une déclaration',{},[1],4,false);
 trial('aucune déclaration',{},[],4,false);
 trial('relevé faux et sans relecture',{a6_1:'-8'},[],3,false);
 console.log(phase,n+'/'+total);if(phase==='après'&&n!==total)process.exitCode=1;
}
