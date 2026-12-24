/* node banc_ep_revelation_t2.cjs source.ep ; callbacks de production réellement exécutés.
   Les SVG sont des doubles DOM ; le rendu navigateur est testé séparément. */
const fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(process.argv[2],'utf8');
const ident=src.match(/<figure class="ep" id="([^"]+)"/)[1], qsel='.ep-question-ecrite[data-ep="'+ident+'"]';
let n=0,f=0;
function check(name,ok){n++;if(!ok){f++;console.error('FAIL',name);}}
function fixture(){
 const els=new Map();
 function element(){return {textContent:'',hidden:false,attrs:{},children:[],style:{setProperty(){}},classList:{toggle(){},add(){},remove(){}},getAttribute(k){return this.attrs[k]||''},setAttribute(k,v){this.attrs[k]=String(v)},appendChild(e){this.children.push(e);return e;},querySelectorAll(q){return q==='.epst-duo svg'?[el('svg-A'),el('svg-B')]:[];}}}
 function el(id){if(!els.has(id))els.set(id,element());return els.get(id);}
 el('svg-A').setAttribute('data-prog','A');el('svg-B').setAttribute('data-prog','B');
 for(let i=0;i<6;i++)el('epltCopeaux').appendChild(element());
 const document={getElementById:el,querySelector:el,createElementNS:()=>element()};
 let c;
 vm.runInNewContext(src.match(/<script>([\s\S]*?)<\/script>/)[1],{document,window:{EssaiPredit:true},EssaiPredit:(_f,o)=>{c=o;}});
 return {c,el};
}
const variants=ident==='ep-domotique-stores'?[0,1,2]:[0];
for(const variant of variants){
 let {c,el}=fixture();
 function apply(s,visible,label){
  c.appliquer(s);
  check(label+' question',el(qsel).hidden===!visible);
  check(label+' attente',el(ident+'-attente').hidden===visible);
  if(ident==='ep-lampadaire-trou'&&!s.montre)check(label+' description neutre',el('epltD').textContent.includes('machines sont masquées')&&!/perceuse|copeaux|imprimante/i.test(el('epltD').textContent));
 }
 let s={...c.depart};
 for(let i=0;i<c.essais.length;i++){
  const e=c.essais[i];s={...s,...e.depart};
  apply(s,false,'départ '+(i+1));
  let p=i===c.essais.length-1?variant:e.juste;
  const steps=typeof e.etapes==='function'?e.etapes(p):e.etapes;
  for(let j=0;j<steps.length;j++){s={...s,...steps[j].etat};apply(s,false,'pas '+(i+1)+'.'+(j+1));}
  s={...s,...e.final};apply(s,i===c.essais.length-1,'fin '+(i+1));
  if(ident==='ep-domotique-stores'){
   const [a,b]=i===0?['bas','bas']:i===1?['haut','bas']:['haut',variant===0?'haut':'bas'];
   check('état A '+(i+1),s.sA===a);check('état B '+(i+1),s.sB===b);
  }
  if(ident==='ep-pont-retour'){
   check('serveur reçu',s.recu===true);
   check('retour coupé/timing',i===0?!s.detruit:s.detruit&&s.pc.includes('Request timed out'));
  }
  if(ident==='ep-lampadaire-trou'){check('matériau à la fin de l’essai',s.p===(i===0?0:1));check('description révélée',el('epltD').textContent.includes(i===0?'bloc plein':'huit couches'));}
 }
 apply({...c.depart},false,'reset');apply({...c.depart,...c.imprimer},true,'impression');apply({...c.depart},false,'retour impression');
}
check('question disponible sans JS',!/<div class="ep-question-ecrite"[^>]*\bhidden\b/.test(src));
check('message pas affiché sans JS',src.includes('id="'+ident+'-attente" hidden'));
check('aides et correction',src.includes('class="etayage"')&&/class="correction(?: aide)?"/.test(src)&&src.includes('Aide de niveau 2'));
console.log(ident,n-f+'/'+n);process.exitCode=f?1:0;
