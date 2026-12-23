/* node banc_ep_revelation.cjs source.ep ; exécute le callback réel sur les états de toutes les étapes.
   Le moteur commun est laissé intact. Les transitions reprennent la fusion et la propriété final qu'il utilise. */
const fs = require('node:fs'),vm = require('node:vm');
const src=fs.readFileSync(process.argv[2],'utf8');
const ident=src.match(/<figure class="ep" id="([^"]+)"/)[1], qsel='.ep-question-ecrite[data-ep="'+ident+'"]';
const els=new Map();
function el(id){
 if(!els.has(id))els.set(id,{textContent:'',hidden:false,attrs:{},style:{setProperty(){}},classList:{toggle(){},add(){},remove(){}},getAttribute(k){return this.attrs[k]||null},setAttribute(k,v){this.attrs[k]=String(v)},querySelectorAll(){return []}});
 return els.get(id);
}
const document={getElementById:el,querySelector:el};let c;
vm.runInNewContext(src.match(/<script>([\s\S]*?)<\/script>/)[1],{document,window:{EssaiPredit:true},EssaiPredit:(_f,o)=>{c=o;}});
let n=0,f=0;
const check=(name,ok)=>{n++;if(!ok){f++;console.error('FAIL',name);}};
const appliquer=(s,visible,name)=>{
 c.appliquer(s);
 check(name+' question',el(qsel).hidden===!visible);
 check(name+' attente',el(ident+'-attente').hidden===visible);
 check(name+' synthèse',el('epsnRetenir').hidden===!visible);
};
let s={...c.depart};
for(let i=0;i<c.essais.length;i++){
 const e=c.essais[i];s={...s,...e.depart};
 appliquer(s,false,'départ essai '+(i+1));
 for(const [j,p] of (e.etapes||[]).entries()){
  s={...s,...p.etat};
  appliquer(s,false,'pas '+(i+1)+'.'+(j+1));
 }
 s={...s,...e.final};
 appliquer(s,i===c.essais.length-1,'fin essai '+(i+1));
}
appliquer({...c.depart},false,'remise à zéro');
appliquer({...c.depart,...c.imprimer},true,'impression');
appliquer({...c.depart},false,'retour après impression');
check('question disponible sans JS',!/<div class="ep-question-ecrite"[^>]*\bhidden\b/.test(src));
check('message pas affiché sans JS',src.includes('id="'+ident+'-attente" hidden'));
check('aides et correction',src.includes('class="etayage"')&&src.includes('class="correction"')&&src.includes('class="aide aide2"'));
console.log(ident,n-f+'/'+n);process.exitCode=f?1:0;
