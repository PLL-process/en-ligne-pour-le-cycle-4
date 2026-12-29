/* Test du script réel du banc de liaison, indépendamment du navigateur.
 * Exécution : node --test tests_3e_C7.8_banc_temps.mjs
 * Ou BANC_HTML=/chemin/page.html node --test tests_3e_C7.8_banc_temps.mjs
 * Le DOM de test reproduit uniquement les propriétés et événements utilisés par le banc.
 * Pas de navigateur réel ici, pas de test du rendu ou de la sauvegarde locale. */
import fs from 'node:fs';
import vm from 'node:vm';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {test} from 'node:test';
import assert from 'node:assert/strict';

const html = fs.readFileSync(process.env.BANC_HTML || path.join(path.dirname(fileURLToPath(import.meta.url)), 'sequence_3e_C7.8_deux-stations.html'), 'utf8');
const code = html.slice(html.indexOf('const CHAMPS ='), html.indexOf('const CHECKS ='));
assert.ok(code.includes('function envoyer()'), 'extraction du script réel');
const ids = new Set([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]));
class El {
  constructor(id=''){this.id=id;this.checked=false;this.value='';this.dataset={};this.handlers={};this.children=[];this.firstChild={textContent:''};this.textContent='';this.classList={toggle(){}};}
  set innerHTML(x){this.children=[];this.textContent=x;}
  get innerHTML(){return this.textContent;}
  addEventListener(e,fn){(this.handlers[e] ||= []).push(fn);}
  appendChild(x){this.children.push(x);}
  click(){assert.ok(this.handlers.click?.length,'aucun gestionnaire click : '+this.id);this.handlers.click.forEach(fn=>fn());}
}
function fixture(){
  const nodes=Object.fromEntries([...ids].map(id=>[id,new El(id)]));
  const win={__exp:{}};
  const progress=new El('suivi');
  function node(id){assert.ok(nodes[id], 'ID manquant: '+id);return nodes[id];}
  const document={getElementById:node,createElement:()=>new El(),querySelectorAll:s=>s==='[data-suivi-coupure]'?[progress]:[]};
  const ctx=vm.createContext({document,window:win,save(){}});
  vm.runInContext(code,ctx);
  for(let i=0;i<6;i++)node('ch'+i).checked=true;
  vm.runInContext('majLien()',ctx);
  const logs=()=>node('journal').children.map(n=>n.textContent);
  const log=()=>logs().at(-1)||'';
  const send=()=>node('envoyer').click();
  const cut=()=>node('couper').click();
  const choose=v=>{node('hors').value=v;};
  const repeat=()=>node('retransmettre').click();
  const reset=()=>node('resetBanc').click();
  const clear=()=>node('vider').click();
  const next=()=>JSON.parse(node('trame').textContent).seq;
  return {node,win,progress,logs,log,send,cut,choose,repeat,reset,clear,next};
}
const modeSignal="déclenche seule, et signale qu'elle est seule";
const modeSeule="déclenche seule, sans rien signaler";
const modeJamais="ne déclenche jamais sans l'accord de l'autre";
test('mesures normales : 417, 418, 419 et heures 14:05, 14:10, 14:15', ()=>{
  const f=fixture();assert.equal(f.next(),417);
  f.send();f.send();f.send();
  assert.match(f.logs()[0],/14:05.*"t":"14:05".*"seq":417/);
  assert.match(f.logs()[1],/14:10.*"t":"14:10".*"seq":418/);
  assert.match(f.logs()[2],/14:15.*"t":"14:15".*"seq":419/);
  assert.equal(f.next(),420);
});
test('couper ne crée pas une mesure ni ne fait avancer l’horloge',()=>{
  const f=fixture();f.send();f.cut();
  assert.match(f.log(),/^14:05.*lien coupé/);
  assert.equal(f.next(),418);
});
test('attente à 5 et 10 min, seuil de 15 min appliqué seulement au 3e envoi manqué',()=>{
  const f=fixture();f.choose(modeSignal);f.cut();f.send();
  assert.match(f.log(),/5 min/);assert.doesNotMatch(f.log(),/ALERTE déclenchée|muette depuis/);
  assert.equal(f.win.__exp.degrade,undefined);
  f.send();assert.match(f.log(),/10 min/);assert.doesNotMatch(f.log(),/ALERTE déclenchée|muette depuis/);
  f.send();assert.match(f.log(),/NON CORROBORÉE.*muette depuis 15 min/);assert.equal(f.win.__exp.degrade,true);
  f.send();assert.match(f.log(),/muette depuis 20 min/);
});
test('sans comportement choisi, le banc affiche toujours que l’objet ne sait pas quoi faire',()=>{
  const f=fixture();f.cut();f.send();assert.match(f.log(),/ne sait pas quoi faire/);
});
test('les trois comportements évalués après le délai, preuve conservée',()=>{
  const f=fixture();f.choose(modeSignal);f.cut();f.send();f.send();f.send();
  f.choose(modeJamais);f.send();assert.match(f.log(),/AUCUNE alerte/);
  f.choose(modeSeule);f.send();assert.match(f.log(),/ALERTE déclenchée seule/);
  assert.match(f.progress.textContent,/3\/3/);
});
test('rétablissement : aucun paquet inventé, nouveau paquet détecte le trou',()=>{
  const f=fixture();f.send();f.cut();f.send();f.send();f.send();f.cut();
  assert.match(f.log(),/^14:20.*lien rétabli/);assert.doesNotMatch(f.log(),/reçu/);
  f.send();assert.match(f.log(),/14:25.*"seq":421/);
  assert.match(f.logs().join('\n'),/418.*420.*manquants/);
  f.cut();f.choose(modeSignal);f.send();assert.match(f.log(),/5 min/);assert.doesNotMatch(f.log(),/NON CORROBORÉE/);
});
test('retransmission : le même numéro et la même heure, doublon ignoré, compteur inchangé',()=>{
  const f=fixture();f.send();f.repeat();assert.match(f.log(),/14:05.*doublon.*417.*ignoré/i);
  assert.equal(f.next(),418);f.send();assert.match(f.log(),/14:10.*"seq":418/);
});
test('retransmission du dernier paquet perdu, avec son horodatage d’origine',()=>{
  const f=fixture();f.send();f.cut();f.send();f.cut();f.repeat();
  assert.match(f.log(),/14:10.*reçu.*"t":"14:10".*"seq":418/);
  f.repeat();assert.match(f.log(),/doublon.*418.*ignoré/i);assert.equal(f.next(),419);
});
test('sans champ seq, une copie ne peut pas être identifiée comme doublon',()=>{
  const f=fixture();f.node('ch5').checked=false;f.send();f.repeat();
  assert.match(f.log(),/sans seq.*doublon/i);assert.doesNotMatch(f.log(),/doublon.*ignoré/i);
});
test('vider uniquement le journal laisse l’état du banc ; recommencer remet horloge/numéros/lien à zéro sans effacer les preuves',()=>{
  const f=fixture();f.choose(modeSignal);f.cut();f.send();f.send();f.send();
  f.clear();assert.equal(f.next(),420);
  f.reset();assert.equal(f.next(),417);assert.match(f.node('canalTxt').textContent,/lien établi/);
  assert.equal(f.win.__exp.degrade,true);
  f.send();assert.match(f.log(),/^14:05.*"seq":417/);
});
