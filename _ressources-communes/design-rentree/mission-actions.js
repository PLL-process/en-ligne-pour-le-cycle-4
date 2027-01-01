/* DESIGN-RENTREE C1. Composant de présentation opt-in, sans écriture de réponse,
   score, étoile, index natif ni appel à Vérifier. Les cinq pages gardent leurs moteurs. */
(function(){
 'use strict';
 const D=document, kind=D.currentScript?.dataset.page;
 const extra={
  reseau:'',serre:'',
  lamp:',button.verifier,button[aria-controls$="-verdict-local"],#sc-flow-check,#bmVerifier,button[data-m="check"]',
  station:',#verifierIntrus,button[aria-controls$="-verdict-local"]',
  robot:',button[data-verifier]'
 };
 if(!Object.hasOwn(extra,kind))return;
 const nativeSelector='button[data-reprise-verif],button[data-b8-check],button[data-check]'+extra[kind];
 const localKey='mission:'+decodeURIComponent(location.pathname).split('/').filter(Boolean).slice(-2).join('/');
 const uiKey='rentree-c1:'+localKey;
 const $=s=>D.querySelector(s),all=s=>Array.from(D.querySelectorAll(s));
 const visible=e=>{
  if(!e||e.hidden||!e.getClientRects().length||getComputedStyle(e).visibility==='hidden')return false;
  // Closed disclosures can retain layout rectangles although their contents are not displayed.
  for(let d=e.closest('details:not([open])');d;d=d.parentElement?.closest('details:not([open])')){
   if(!d.querySelector(':scope > summary')?.contains(e))return false;
  }
  return !e.checkVisibility||e.checkVisibility({visibilityProperty:true});
 };
 const read=(storage,k)=>{try{return JSON.parse(storage.getItem(k)||'null');}catch(e){return null;}};
 let skipped=read(localStorage,uiKey)||{},managed=new Set(),pending=false;
 // A native reset sets mission:efface; merely navigating without a saved answer can reset native cursor, not this presentation marker.
 const resetKey=uiKey+':reset';
 try {if(sessionStorage.getItem('mission:efface')==='1'||sessionStorage.getItem(resetKey)==='1'){skipped={};localStorage.removeItem(uiKey);sessionStorage.removeItem(resetKey);}}catch(e){}
 window.addEventListener('pagehide',()=>{try{if(sessionStorage.getItem('mission:efface')==='1')sessionStorage.setItem(resetKey,'1');}catch(e){}});
 const dirty=new WeakSet(),dirtyFooter=new Set(); // Une modification d'une réponse exige une nouvelle lecture du retour natif.
 function save(){try{if(Object.keys(skipped).length)localStorage.setItem(uiKey,JSON.stringify(skipped));else localStorage.removeItem(uiKey);}catch(e){}}
 function clearSkipped(){skipped={};dirtyFooter.clear();save();schedule();}
 function place(){
  const engine=D.documentElement._mission,g=engine?.gabarit?.(),e=engine?.ecran?.(),rail=$('#msRail .ici');
  const panel=g&&$(g.actif),n=rail?Number(rail.dataset.k):NaN;
  if(!D.body.classList.contains('ms')||!panel?.id||!e||!Number.isInteger(n))return null;
  return {panel:panel.id,n,id:panel.id+':'+n,engine:e,rail,panelEl:panel};
 }
 function footerDone(p){
  if(!p.rail.classList.contains('fait')||dirtyFooter.has(p.id))return false;
  const fields=Array.from(p.panelEl.querySelectorAll('fieldset.qcm-groupe,select[id]:not([data-interface])')).filter(f=>f._msCle!=null&&!f.closest('.ms-cache,.ms-tait')&&(visible(f)||f.classList.contains('ms-origine')));
  if(fields.length)return !fields.some(f=>f.classList.contains('ms-faux'))&&!all('.ms-retour.encore').some(visible);
  const r=p.engine.fb&&D.getElementById(p.engine.fb);
  // A native whole-activity check can be recorded even when the real feedback is mixed.
  // Never treat that label alone as a good answer.
  return !!r&&r.classList.contains('ok');
 }
 function result(b){
  let r=null;
  if(b.matches('[data-verifier]'))return !D.getElementById('fb-'+b.dataset.verifier)?.textContent.includes('⏳')&&!!D.getElementById('etat-'+b.dataset.verifier)?.classList.contains('reussi');
  if(b.matches('[data-reprise-verif]'))r=D.getElementById('fbReprise'+b.dataset.repriseVerif);
  else if(b.matches('button[aria-controls$="-verdict-local"]'))return D.getElementById(b.getAttribute('aria-controls'))?.dataset.verdict==='juste';
  else if(b.matches('[data-b8-check]')){r=b.closest('[data-b8-stage],.b8-transfer')?.querySelector('[data-b8-feedback]');return /^(Exact\.|✓ Raisonnement validé\s*:)/.test(r?.textContent.trim()||'');}
  else if(b.id==='sc-flow-check')return /^Oui\s*:/.test($('#sc-flow-out')?.textContent.trim()||'');
  else if(b.matches('[data-m="check"]'))return /^Bravo, c’est prouvé\s*:/.test(b.closest('section')?.querySelector('.sc-retour')?.textContent.trim()||'');
  else if(b.id==='bmVerifier')r=$('#bmRetour');
  else if(b.id==='verifierIntrus')r=$('#verdictIntrus');
  else if(b.matches('button.verifier'))r=b.closest('[data-exo],.exo')?.querySelector('.retour[data-retour]');
  else if(b.matches('[data-check]'))r=D.getElementById('fb'+b.dataset.check);
  return !!r&&r.classList.contains('ok');
 }
 function current(p){
  const footer=$('#msVerif'),next=$('#msSuiv'),inside=all(nativeSelector).filter(visible);
  const local=inside.filter(b=>!result(b)||dirty.has(b));
  const foot=visible(footer);
  const hasLocal=inside.length>0;
  // The station's intruder check is the actual on-card response; the footer is a separate whole-activity check.
  const footerRequired=foot&&!inside.some(b=>b.id==='verifierIntrus');
  const incomplete=[...local, ...(footerRequired&&!footerDone(p)?[footer]:[])];
  if(skipped[p.id]&&!incomplete.length){
   // A historic skipped screen remains pending until explicitly checked, even if the native rail marks it merely "visited".
   if(footerRequired)incomplete.push(footer);
   else if(hasLocal)incomplete.push(...inside);
  }
  return {footer,next,inside,incomplete,primary:incomplete[0]||(visible(next)?next:null),question:hasLocal||foot};
 }
 function mark(b,role){if(!b)return;if(b.dataset.rentreeC1!==role)b.dataset.rentreeC1=role;managed.add(b);}
 function unmark(b){if(b?.hasAttribute('data-rentree-c1'))b.removeAttribute('data-rentree-c1');managed.delete(b);}
 const suffix=' · À reprendre';
 function paintRail(p){
  for(const item of all('#msRail .ms-pas')){
   const v=skipped[p.panel+':'+item.dataset.k],aria=(item.getAttribute('aria-label')||'').replace(/ · À reprendre$/,'');
   if(v){if(!item.hasAttribute('data-rentree-reprendre'))item.setAttribute('data-rentree-reprendre','');if(item.getAttribute('aria-label')!==aria+suffix)item.setAttribute('aria-label',aria+suffix);}
   else{item.removeAttribute('data-rentree-reprendre');if(item.getAttribute('aria-label')!==aria)item.setAttribute('aria-label',aria);}
  }
  const small=$('#msOu small'),tag=$('#msOu .rentree-c1-reprise');
  if(skipped[p.id]&&small){if(!tag){const n=D.createElement('span');n.className='rentree-c1-reprise';n.textContent=suffix;small.append(n);}}
  else tag?.remove();
 }
 function clear(){for(const b of [...managed])unmark(b);all('#msRail [data-rentree-reprendre]').forEach(x=>{x.removeAttribute('data-rentree-reprendre');x.setAttribute('aria-label',(x.getAttribute('aria-label')||'').replace(/ · À reprendre$/,''));});$('#msOu .rentree-c1-reprise')?.remove();const n=$('#msSuiv');if(n?.dataset.rentreePasser){n.removeAttribute('aria-label');delete n.dataset.rentreePasser;}}
 function refresh(){
  pending=false;const p=place();if(!p){clear();return;}
  const c=current(p);
  const wanted=new Set([c.footer,c.next,...c.inside,...(kind==='robot'?all('button[data-simuler]').filter(visible):[])].filter(visible));
  for(const b of [...managed])if(!wanted.has(b))unmark(b);
  for(const b of wanted)mark(b,b===c.primary?'primary':'secondary');
  const n=c.next;
  if(visible(n)&&c.incomplete.length){if(!n.dataset.rentreePasser){n.dataset.rentreePasser='1';n.setAttribute('aria-label','Suivant : passer sans nouveau point, écran à reprendre');}}
  else if(n?.dataset.rentreePasser){n.removeAttribute('aria-label');delete n.dataset.rentreePasser;}
  paintRail(p);
 }
 function schedule(){if(!pending){pending=true;requestAnimationFrame(refresh);}}
 // No intercept of the native action. Capture its prior state, then observe the actual new screen.
 D.addEventListener('click',ev=>{
  const target=ev.target.closest?.('button');if(!target)return;
  if(target.matches('#btnReset,#btnEffacer,#btn-effacer,#clear')){try{const before=localStorage.getItem(localKey),flag=sessionStorage.getItem('mission:efface');const test=()=>{try{if(sessionStorage.getItem('mission:efface')==='1'&&(flag!=='1'||before!==localStorage.getItem(localKey)||!localStorage.getItem(localKey)))clearSkipped();}catch(e){}};setTimeout(test,0);setTimeout(test,300);}catch(e){}}
  const p=place();if(!p)return;
  const c=current(p);
  if(target===c.next&&c.question&&c.incomplete.length){
   setTimeout(()=>{const q=place();if(q&&q.id!==p.id){skipped[p.id]={panel:p.panel,n:p.n};save();schedule();}},0);
  }
  if(target===c.footer||c.inside.includes(target)){
   dirty.delete(target);
   // Native Python verification is asynchronous. Observe its actual success, not the click.
   const check=()=>{const q=place();if(!q||q.id!==p.id)return;const now=current(q);
    if(target===c.footer&&(all('.ms-retour.ok').some(visible)||(!all('.ms-retour.encore').some(visible)&&q.engine.fb&&D.getElementById(q.engine.fb)?.classList.contains('ok'))))dirtyFooter.delete(q.id);
    const good=target===c.footer?footerDone(q):result(target);
    if(good&&skipped[q.id]){
     const other=now.incomplete.filter(b=>b!==target&&((b===now.footer&&!footerDone(q))||(b!==now.footer&&!result(b))));
     if(!other.length){delete skipped[q.id];save();}
    }
    schedule();
   };
   setTimeout(check,0);setTimeout(check,180);setTimeout(check,750);setTimeout(check,2500);
   if(target.matches('[data-verifier]')){let tries=0;const t=setInterval(()=>{check();if(++tries>=20||!place()||place().id!==p.id||result(target))clearInterval(t);},500);}
  }
  schedule();
 },true);
 D.addEventListener('input',ev=>{
  const p=place();if(!p)return;
  if(visible($('#msVerif'))&&p.panelEl.contains(ev.target)&&ev.target.matches?.('input,select,textarea,fieldset')&&!ev.target.closest('#hl-seances'))dirtyFooter.add(p.id);
  for(const b of current(p).inside){
   const verdict=b.getAttribute('aria-controls');
   if(verdict?.endsWith('-verdict-local')){if(ev.target.id===verdict.slice(0,-14))dirty.add(b);continue;}
   const region=b.closest('[data-b8-stage],.b8-transfer,.reprise,[data-exo],section.card,.exercice,.activite');
   if(region?.contains(ev.target))dirty.add(b);
  }
  schedule();
 },true);
 D.addEventListener('change',schedule,true);D.addEventListener('toggle',schedule,true);
 function launch(){
  const relevant='body,#msRail,#msOu,#msVerif,#msSuiv,.ms-retour,.feedback,.retour,.etat-item,[data-b8-feedback],[data-verdict],#sc-flow-out,.sc-retour,[id$="-verdict-local"]';
  new MutationObserver(rs=>{if(rs.some(r=>{const t=r.target.nodeType===1?r.target:r.target.parentElement;return t?.matches(relevant)||t?.closest('#msRail,#msOu,.ms-retour,.feedback,.retour,.etat-item,[data-b8-feedback],[id$="-verdict-local"]');}))schedule();}).observe(D.body,{subtree:true,childList:true,attributes:true,attributeFilter:['class','hidden','open','data-verdict']});
  schedule();
 }
 if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',launch);else launch();
})();
