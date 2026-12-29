import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const dir=path.dirname(fileURLToPath(import.meta.url));
const file=process.argv[2]||path.join(dir,'sequence_4e_C1.1-C1.3_tsinghua_feux.html');
const html=fs.readFileSync(file,'utf8');
const env=vm.createContext({});
const fragment=html.slice(html.indexOf('const bas = t => t.toLowerCase()'),html.indexOf('/* ══════ Vérificateurs ══════ */',html.indexOf('const equivalencesEcrites')));
vm.runInContext(fragment,env);
const check=t=>{env.texte=t;return vm.runInContext('equivalencesEcrites(texte)',env)};
const bon=[
 'Voiture : 13,9 milliards de km. Question : combien de personnes dans la voiture ?',
 'TGV : 676 milliards de passager-km. Question : taux de remplissage ?',
 'Avion : 11,9 milliards de passager-km. Question : durée du trajet ?',
 'Repas : 398 millions de repas. Question : quelle viande ?'
];
let n=0;const ok=(v,m)=>{assert.ok(v,m);n++};
const evalRows=arr=>check(arr.join('\n'));
const row=(i,t)=>bon.map((x,j)=>j===i?t:x);
ok(evalRows(bon).complet,'corrigé arrondi');
ok(evalRows(row(0,'Voiture : 13 943 661 972 km. Question : taux de remplissage ?')).complet,'entier avec espaces');
ok(evalRows(row(0,'Voiture : 1,39 × 10^10 km. Question : quel trajet ?')).complet,'notation scientifique');
ok(evalRows(row(2,'Avion : 11.9 milliards de km par passager. Question : quel trajet ?')).complet,'point décimal et unité équivalente');
ok(evalRows(row(3,'Repas : 398000000 repas. Question : quelle viande ?')).complet,'entier sans espaces');
ok(!evalRows(row(1,'TGV : 676 milliards de km. Question : taux de remplissage ?')).complet,'refuse km au lieu de passager-km');
ok(!evalRows(row(0,'Voiture : 13,9 km. Question : quel trajet ?')).complet,'refuse échelle absente');
ok(!evalRows(row(0,'Voiture : 13,9 millions de km. Question : quel trajet ?')).complet,'refuse échelle fausse');
ok(!evalRows(row(0,'Voiture : -13,9 milliards de km. Question : quel trajet ?')).complet,'refuse signe négatif après deux-points');
ok(!evalRows(row(0,'Voiture -13,9 milliards de km. Question : quel trajet ?')).complet,'refuse négatif sans séparateur');
ok(!evalRows(row(0,'Voiture : 676 milliards de passager-km. Question : quel trajet ?')).complet,'refuse autre activité');
ok(!evalRows(row(3,'Repas : aucun nombre. Question : quoi ?')).complet,'refuse un résultat manquant');
ok(!evalRows(row(3,'Repas : 398 millions de repas.')).complet,'refuse absence de question');
ok(!evalRows(row(3,'Repas : 398 millions de repas. ????')).complet,'refuse ponctuation seule');
ok(!evalRows([bon[0],bon[1],bon[1],bon[3]]).complet,'refuse activité répétée');
ok(!evalRows([bon[0],bon[1],bon[2]]).complet,'refuse trois lignes');
ok(!check(bon.join(' ')).complet,'refuse concentrer sur une ligne');
ok(!evalRows(row(0,'Voiture : 13,9 milliards de km par passager. Question : quel trajet ?')).complet,'refuse passager pour voiture');
ok(!evalRows(row(3,'Repas : 398 milliards de repas. Question : quelle viande ?')).complet,'refuse mauvaise échelle repas');
if(process.argv[3]){
 const old=fs.readFileSync(process.argv[3],'utf8');
 const start=old.indexOf('const bas = t => t.toLowerCase()'),end=old.indexOf('function exosReussis(',start);
 const fake={a3_1:'est un piège : les périmètres diffèrent',a3_2:'« équivalences »',a3_3:'que les quantités de CO₂ sont du même ordre',a3_4:'de rendre une quantité lisible',a3_5:'des avantages ET des inconvénients',
  a3_equiv:['Voiture : 13,9 milliards de km. Quel trajet ?','TGV : 676 milliards de km. Taux de remplissage ?','Avion : 11,9 milliards de passager-km. Quel trajet ?','Repas : ???'].join('\n')};
 const oldEnv=vm.createContext({val:id=>fake[id]||''});vm.runInContext(old.slice(start,end),oldEnv);
 ok(vm.runInContext('CHECKS[3]().valide',oldEnv)===true,'reproduction faux positif avant');
 ok(check(fake.a3_equiv).complet===false,'même défaut corrigé après');
}
console.log(`${n} assertions réussies`);
