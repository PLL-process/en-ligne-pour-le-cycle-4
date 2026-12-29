import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const dir=path.dirname(fileURLToPath(import.meta.url));
const file=process.argv[2]||path.join(dir,'sequence_3e_C3.1-C3.4_shenzhen.html');
const html=fs.readFileSync(file,'utf8');
const env=vm.createContext({});
const i=html.indexOf('const structureProtocole'),j=html.indexOf('/* ══════ Vérificateurs',i);
vm.runInContext(html.slice(i,j),env);
const check=t=>{env.texte=t;return vm.runInContext('structureProtocole(texte)',env)};
let n=0;const ok=(v,m)=>{assert.ok(v,m);n++};
const bon=['1. Je mesure la température en °C avec un thermomètre.',
 '2. Je relève en trois points : entrée, machines, plafond.',
 '3. Je relève le matin, à midi et le soir.',
 '4. Je répète trois fois la mesure.',
 '5. Je garde constants la porte fermée et les machines allumées.'];
const rows=arr=>check(arr.join('\n'));
const row=(i,t)=>bon.map((x,j)=>i===j?t:x);
ok(rows(bon).complet,'structure complète');
ok(rows(row(0,'1) Je mesure la température en degrés Celsius avec une sonde.')).complet,'unité écrite');
ok(rows(row(3,'4 : Je fais 3 relevés à ces moments.')).complet,'nombre chiffré');
ok(!check(bon.join(' ')).complet,'refuse cinq numéros sur une seule ligne');
ok(!rows([bon[0],bon[1],bon[2],bon[3]]).complet,'refuse quatre lignes');
ok(!rows(row(4,'4. Je garde les conditions constantes.')).complet,'refuse numéro dupliqué');
ok(!rows(row(0,'1. Je mesure la température avec un thermomètre.')).complet,'unité manque');
ok(!rows(row(0,'1. Je mesure la température en degrés avec un thermomètre.')).complet,'degré seul ambigu');
ok(!rows(row(0,'1. Je mesure la température en °C.')).complet,'appareil manque');
ok(!rows(row(1,'2. Je ne précise rien.')).complet,'points manquent');
ok(!rows(row(4,'5. Je passe ensuite au tableau.')).complet,'conditions manquent');
ok(!rows(row(3,'4. Je regarde le tableau.')).complet,'nombre manque');
ok(!rows(row(3,'4.')).complet,'étape vide');
ok(!rows([bon[0],bon[2],bon[1],bon[3],bon[4]]).complet,'ordre incorrect');
ok(html.includes('la faisabilité et la rigueur du protocole restent à évaluer avec ton professeur'),'limites explicites');
if(process.argv[3]){
 const old=fs.readFileSync(process.argv[3],'utf8'),start=old.indexOf('const CHECKS = {'),end=old.indexOf('const ENC_OK',start);
 const fake={a3_1:"la grandeur mesurée, son unité et l'appareil",a3_2:"ne suffit pas : l'air n'est pas aussi chaud partout",a3_3:"à plusieurs moments, dont le plus chaud de la journée",a3_4:"la place du capteur, la porte fermée, les machines allumées",a3_5:"que la solution doit faire gagner au moins 9 °C au pic",a3_6:"ne dit rien du pic d'été",a3_prot:bon.join(' ')};
 const oldEnv=vm.createContext({val:id=>fake[id]||''});vm.runInContext(old.slice(start,end),oldEnv);
 ok(vm.runInContext('CHECKS[3]().valide',oldEnv)===true,'reproduction faux positif avant');
 ok(!check(fake.a3_prot).complet,'même défaut corrigé après');
}
console.log(`${n} assertions réussies`);
