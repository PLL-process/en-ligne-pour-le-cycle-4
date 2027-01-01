/* DESIGN-RENTREE C3 — présentation seulement ; texte et boutons natifs conservés. */
(function(){
 'use strict';
 const D=document,root=D.documentElement,kind=D.currentScript?.dataset.page;
 if(!['reseau','serre','lamp','station','robot'].includes(kind))return;
 root.dataset.rentreeConsignes=kind;
 const all=(s,r=D)=>Array.from(r.querySelectorAll(s));
 const consigne=e=>[...e.classList].some(c=>c!=='voix-consigne'&&(c==='consigne'||c.startsWith('consigne')||c.endsWith('-consigne')));
 const verbs=new Set(('réalise observe réponds suis lis réalise-la vérifie organisez-vous ouvre fais tape prends clique avance recommence compare donne remets utilise complète prédis vise livre range pose écris recopie trouve dis choisis calcule teste laisse sélectionne règle rédige garde construis place regarde change justifie démasque modifie coche décris associe lance relis suis-le note marque déplace enlève ajoute mesure reproduis explique identifie indique colorie entoure cherche propose prévois lire concevoir comparer livrer observer envoyer donner répondre').split(' '));
 function controls(){
  for(const b of all('button.voix-consigne')){
   if(b.closest('.rt3-audio'))continue;
   const next=b.nextElementSibling;
   const row=D.createElement('span');row.className='rt3-audio';
   b.before(row);row.append(b);
   if(next?.matches('button.voix-lent')&&next.parentElement===row.parentElement)row.append(next);
  }
 }
 // Collect logical lines without altering characters, punctuation, code or existing nodes.
 const block=new Set(['P','LI','DIV','UL','OL','TABLE','TR','TD','SECTION','H2','H3','H4']);
 function lines(e){
  const out=[];let cur=[];const flush=()=>{if(cur.some(n=>n.data.trim()))out.push(cur);cur=[];};
  function walk(n){if(n.nodeType===3){cur.push(n);return;}if(n.nodeType!==1)return;
   if(n.matches('button,.rt3-audio,script,style,svg,textarea,select,[aria-hidden="true"]'))return;
   if(n.tagName==='BR'){flush();return;}
   const b=block.has(n.tagName);if(b)flush();
   for(const c of n.childNodes)walk(c);
   if(b)flush();
  }
  for(const n of e.childNodes)walk(n);flush();return out;
 }
 function point(nodes,offset){for(const n of nodes){if(offset<n.data.length)return [n,offset];offset-=n.data.length;}return null;}
 function wrap(nodes,start,length,cls){
  const p=point(nodes,start);if(!p||p[1]+length>p[0].length)return;
  const [n,i]=p;if(n.parentElement.closest('code,pre,abbr,.rt3-num,.rt3-verb'))return;
  if(cls==='rt3-verb'&&n.parentElement.closest('b,strong,[data-relief]'))return;
  const r=D.createRange();r.setStart(n,i);r.setEnd(n,i+length);const s=D.createElement('span');s.className=cls;if(cls==='rt3-num'&&/^[①-⑳]$/.test(n.data.slice(i,i+length)))s.classList.add('rt3-num-circled');r.surroundContents(s);
 }
 const number=/^\s*([①-⑳]|\d{1,2}[.)]|[a-h]\))\s*/i;
 const action=/^\s*(?:(?:Consigne\s*[:—–-])\s*)?(?:(?:Puis|Ensuite|Enfin|Et|D'abord|Seulement ensuite)\s*[, ]*\s*)?([\p{L}]+(?:-[\p{L}]+)*)/iu;
 function decorate(e){
  if(e.dataset.rt3Done)return;e.dataset.rt3Done='1';
  const ls=lines(e),data=ls.map(nodes=>{const t=nodes.map(n=>n.data).join(''),num=number.exec(t),off=num?num[0].length:0;let a=action.exec(t.slice(off));
   // In the IP-address activity, the intervening location is not the action.
   if(kind==='reseau'&&e.querySelector('[data-voix="voix/c2f288be4a6"]'))a=/^\s*Puis,\s*dans\s+Packet Tracer,\s+(ouvre)\b/i.exec(t.slice(off))||a;
   let word=a?.[1]||'',is=verbs.has(word.toLocaleLowerCase('fr'));
   return {nodes,t,num,off,word,is,at:is?off+a[0].lastIndexOf(word):-1};});
  const multiple=data.filter(x=>x.is).length>1,numbered=data.some(x=>x.num)||!!e.querySelector('ol');
  // Explicitly reviewed mixed lines: introductory or explanatory text does not count
  // as an action. Other unrecognised lines disable automatic numbering conservatively.
  const voice=e.querySelector('button.voix-consigne')?.dataset.voix;
  const reviewedMixed=new Set(['voix/c2f288be4a6','voix/c2a8cedfedb','voix/cd7065c3fde','voix/cacb879fc37','voix/ccbcd44ed4d']);
  const questionNumbers=data.some(x=>/\bquestions?\s+\d/i.test(x.t));
  const allowOrdinals=multiple&&!numbered&&!questionNumbers&&
   (data.every(x=>x.is||/^\s*Consigne\s*[:—–-]\s*$/i.test(x.t))||reviewedMixed.has(voice));
  let step=0;
  for(const x of data){
   // In unnumbered action sequences only, UI markers are not new spoken words.
   if(allowOrdinals&&x.is){
    const first=x.nodes.find(n=>n.isConnected&&n.data.trim());if(first){const m=D.createElement('span');m.className='rt3-ordinal';m.dataset.step=String(++step);m.setAttribute('aria-hidden','true');first.before(m);}
   }
   // Descending offset: preserve previously mapped text nodes.
   if(x.is){wrap(x.nodes,x.at,x.word.length,'rt3-verb');}
   if(x.num){const at=x.num[0].indexOf(x.num[1]);wrap(x.nodes,at,x.num[1].length,'rt3-num');}
  }
 }
 function start(){
  controls();
  const candidates=all('[class]').filter(consigne).filter(e=>!e.closest('script,style,template')&&![...e.parentElement?.classList||[]].some(c=>c==='rt3-audio')&&!e.parentElement?.closest('.rt3-audio'));
  for(const e of candidates)if(!candidates.some(p=>p!==e&&p.contains(e)))decorate(e);
  if(kind!=='station')return;
  const observed=new Map();let pending=false;
  function refresh(){
   pending=false;
   for(const [frame,cleanup] of observed)if(!frame.isConnected){cleanup();observed.delete(frame);}
   for(const frame of all('.activite > .lb-doc-figure > .lb-doc-reader'))if(!observed.has(frame)){
    for(const old of all(':scope>.rt3-doc-tip',frame.parentElement))old.remove();
    const note=D.createElement('p');note.className='rt3-doc-tip';note.textContent='↓ Fais défiler pour lire la suite';note.hidden=true;frame.after(note);
    function measure(){const more=frame.scrollHeight-frame.clientHeight-frame.scrollTop>12;note.hidden=!(matchMedia('(max-width:600px)').matches&&frame.getClientRects().length&&more&&!frame.classList.contains('lb-doc-full'));}
    frame.addEventListener('scroll',measure,{passive:true});
    const ro=new ResizeObserver(measure);ro.observe(frame);for(const n of frame.children)ro.observe(n);
    const images=all('img',frame);images.forEach(n=>n.addEventListener('load',measure));
    const mo=new MutationObserver(measure);mo.observe(frame,{attributes:true,attributeFilter:['class']});
    observed.set(frame,()=>{ro.disconnect();mo.disconnect();frame.removeEventListener('scroll',measure);images.forEach(n=>n.removeEventListener('load',measure));note.remove();});
    requestAnimationFrame(measure);
   }
  }
  function queue(){if(!pending){pending=true;requestAnimationFrame(refresh);}}
  new MutationObserver(rs=>{if(rs.some(r=>[...r.addedNodes,...r.removedNodes].some(n=>n.nodeType===1&&(n.matches('.lb-doc-reader')||n.querySelector('.lb-doc-reader')))))queue();}).observe(D.body,{subtree:true,childList:true});
  window.addEventListener('resize',()=>{for(const frame of observed.keys())frame.dispatchEvent(new Event('scroll'));},{passive:true});
  refresh();
 }
 if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',start);else start();
})();
