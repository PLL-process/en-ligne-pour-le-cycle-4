/* node banc_ep_revelation_t3.cjs source.ep ; callbacks de production réellement exécutés.
   Doubles DOM et iframe ; le dessin et la navigation sont contrôlés séparément dans Chrome. */
const fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(process.argv[2],'utf8');
const ident=src.match(/<figure class="ep" id="([^"]+)"/)[1], qsel='.ep-question-ecrite[data-ep="'+ident+'"]';
let n=0,f=0,els=new Map(),listener=null,frame=null,msg=[];
function check(name,ok){n++;if(!ok){f++;console.error('FAIL',name);}}
function element(){return {textContent:'',hidden:false,attrs:{},children:[],style:{setProperty(){}},classList:{toggle(){},add(){},remove(){}},getAttribute(k){return this.attrs[k]||null},setAttribute(k,v){this.attrs[k]=String(v)},removeAttribute(k){delete this.attrs[k]},appendChild(e){this.children.push(e);return e;},remove(){},querySelector(q){return q.includes('-eval')?null:el(q);},querySelectorAll(q){return ['.epme-l','.epmb-l'].includes(q)?['seuil','mes','if','elif','c2','else'].map(k=>{const x=el(q+k);x.setAttribute('data-l',k);return x;}):[];}}}
function el(id){if(!els.has(id))els.set(id,element());return els.get(id);}
const document={readyState:'complete',getElementById:el,querySelector:el,createElementNS:()=>element(),createElement:(tag)=>{let e=element();if(tag==='iframe'){frame=e;e.contentWindow={postMessage(o){msg.push(o.etat)}};}return e}};
let c;
vm.runInNewContext(src.match(/<script>([\s\S]*?)<\/script>/)[1],{document,setTimeout:fn=>fn(),window:{EssaiPredit:true,addEventListener:(name,fn)=>{if(name==='message')listener=fn;}},EssaiPredit:(_f,o)=>{c=o;}});
if(listener&&frame)listener({source:frame.contentWindow,data:{type:'simulab:pret'}});
function apply(s,visible,label){
 c.appliquer(s);
 check(label+' question',el(qsel).hidden===!visible);
 check(label+' attente',el(ident+'-attente').hidden===visible);
 if(frame)check(label+' état envoyé au jumeau sans flag de pédagogie',msg.length>0&&Object.keys(msg.at(-1)).every(k=>k!=='reponseEcrite'&&msg.at(-1)[k]===s[k]));
}
function expected(s,i){
 if(ident==='ep-jardin-memoire'){check('courbe complète',s.n===6);check('journée/'+i,s.jour===['A','B'][i]);}
 if(ident==='ep-pince'){check('force '+i,s.F===[37,5,37][i]);check('coquille '+i,s.casse===[true,false,true][i]);}
 if(ident==='ep-mbot-15cm'){check('distance '+i,s.d===[14,15,16][i]);check('mouvement '+i,s.mvt===['recul','avance','avance'][i]);}
 if(ident==='ep-mbot-echo'){check('mesure '+i,s.lu&&s.d===20);check('phase '+i,s.phase==='calcul');if(i===1)check('mouvement du programme modifié',s.seuil===25&&s.mvt==='recul');}
 if(ident==='ep-casquette'){check('couches '+i,s.n===10);check('supports '+i,s.support===(i===2)&&s.retire===(i===2));check('angle '+i,s.angle===[45,70,70][i]);}
}
let s={...c.depart};
for(let i=0;i<c.essais.length;i++){
 const e=c.essais[i];s={...s,...e.depart};
 apply(s,false,'départ '+(i+1));
 const steps=typeof e.etapes==='function'?e.etapes(e.juste):e.etapes;
 for(let j=0;j<steps.length;j++){s={...s,...steps[j].etat};apply(s,false,'pas '+(i+1)+'.'+(j+1));}
 s={...s,...e.final};apply(s,i===c.essais.length-1,'fin '+(i+1));
 expected(s,i);
}
apply({...c.depart},false,'reset');apply({...c.depart,...c.imprimer},true,'impression');apply({...c.depart},false,'retour impression');
check('question disponible sans JS',!/<div class="ep-question-ecrite"[^>]*\bhidden\b/.test(src));
check('message pas affiché sans JS',src.includes('id="'+ident+'-attente" hidden'));
check('aides et correction',src.includes('class="etayage"')&&/class="correction(?: aide)?"/.test(src)&&src.includes('Aide de niveau 2'));
console.log(ident,n-f+'/'+n);process.exitCode=f?1:0;
