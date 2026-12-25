/* n°340 : les taux réellement calculés comptent, pas cinq signes %. 
   Lancer : node banc_taux_abandon.mjs [sequence.html] [observations.csv] */
import fs from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';
const page = fs.readFileSync(process.argv[2] || new URL('./sequence_3e_C2_pekin_borne.html', import.meta.url), 'utf8');
const data = fs.readFileSync(process.argv[3] || new URL('./observations_borne_pekin_simulees.csv', import.meta.url), 'utf8');
const rows = data.trim().split(/\r?\n/).slice(1).map(l => l.split(';'));
const noms = {habitue:'habitués', occasionnel:'occasionnels', touriste:'touristes', personne_agee:'personnes âgées', avec_poussette:'avec poussette'};
const taux = Object.keys(noms).map(p => {
  const g = rows.filter(r => r[1] === p);
  return [noms[p], 100*g.filter(r => r[3] === 'oui').length/g.length];
});
assert.equal(rows.length, 40);
const lignes = taux.map(([n,v]) => n + ' : ' + Math.round(v) + ' %');
const phrase = "Les habitués n’abandonnent pas, alors que les personnes âgées renoncent le plus.";
const code = page.match(/const CHECKS = \{[\s\S]*?\n\};/)[0];
const fn = vm.runInNewContext(code + '\nCHECKS[1]', {
 val: id => id === 'a1_lecture' ? texte : ({
 a1_1:'exact, mais insuffisant pour décider',
 a1_2:'la moyenne cache des profils très différents',
 a1_3:"montre qu'elle est utilisable, quand on la connaît déjà",
 a1_4:"est vraie, mais hors sujet : on parle d'usages, pas de pannes"})[id] || ''
});
let texte; let reussis=0, total=0;
function test(n, ls, fin, attendu){
  total++; texte=[...ls,fin].join('\n'); const r=fn();
  try { assert.equal(r.valide, attendu); assert.equal(r.score,4); reussis++; console.log('OK',n); }
  catch(e){ console.log('ÉCHEC',n,'valide =',r.valide,'attendu =',attendu); }
}
test('cinq taux, phrase concise',lignes,phrase,true);
test('ordre différent des profils',lignes.slice().reverse(),phrase,true);
test('exact calcul décimal',taux.map(([n,v])=>n+': '+v.toFixed(2).replace('.',',')+' %'),phrase,true);
test('une valeur fausse mais tous les profils',[...lignes.slice(0,1),'occasionnels : 99 %',...lignes.slice(2)],phrase,false);
test('permutation des taux',lignes.map((l,i)=>i===1?'occasionnels : 43 %':i===2?'touristes : 11 %':l),phrase,false);
test('profil répété',[...lignes.slice(0,4),lignes[0]],phrase,false);
test('un taux manquant',lignes.slice(0,4),phrase,false);
test('zéro non isolé',lignes.map((l,i)=>i===0?'habitués : 100 %':l),phrase,false);
test('négatif',lignes.map((l,i)=>i===1?'occasionnels : -11 %':l),phrase,false);
test('pas de phrase',lignes,'',false);
test('phrase trop vague',lignes,'Ça dépend des profils.',false);
test('cinq lignes, plusieurs pourcentages',lignes.map((l,i)=>i===1?'occasionnels : 99 % ou 11 %':l),phrase,false);
console.log(reussis+'/'+total); if(reussis!==total)process.exitCode=1;
