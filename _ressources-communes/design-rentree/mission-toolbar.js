/* DESIGN-RENTREE C2 : la présentation seule ; chaque action appelle le contrôle natif.
   Les lecteurs DOM et Audio détachés de ces cinq pages restent exactement les lecteurs d'origine. */
(function(){
 'use strict';
 const D=document,root=D.documentElement,kind=D.currentScript?.dataset.page;
 if(!['reseau','serre','lamp','station','robot'].includes(kind))return;
 const $=s=>D.querySelector(s),all=s=>Array.from(D.querySelectorAll(s));
 const visible=e=>!!e&&!e.hidden&&!!e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden';
 const playing=new Set(),watched=new WeakSet();let pauseButton=null, pending=false, mediaPending=false;
 function nativePlaying(){
  return all('button.voix-consigne[aria-pressed="true"],button[data-lpp="regarder"],button[data-lpp="ecouter"]').filter(b=>!b.hidden&&(b.matches('.voix-consigne')||/^(⏸\s*Pause|⏹\s*Arrêter la voix)/.test(b.textContent.trim())));
 }
 function pauseState(){
  mediaPending=false;
  for(const a of [...playing])if(a.paused||a.ended||a.error)playing.delete(a);
  for(const a of all('audio,video'))if(!a.paused&&!a.ended&&!a.error)playing.add(a);
  const on=!!(playing.size||nativePlaying().length||(window.speechSynthesis?.speaking&&!window.speechSynthesis.paused));
  if(pauseButton&&pauseButton.hidden===on)pauseButton.hidden=!on;
  if(on)scheduleMeasure();
 }
 function scheduleMedia(){if(!mediaPending){mediaPending=true;requestAnimationFrame(pauseState);}}
 function watch(a){if(watched.has(a))return;watched.add(a);
  for(const n of ['play','playing','pause','ended','error','emptied'])a.addEventListener(n,()=>{
   if(!a.paused&&!a.ended&&!a.error)playing.add(a);else playing.delete(a);scheduleMedia();
  });
 }
 // Audio() is also used for detached consigne and glossaire players. Observe the actual
 // native media element when play is called; forwards receiver, arguments and return unchanged.
 // No replacement of source, voice, playback speed, or timing. Limited to these pages.
 try{const nativePlay=HTMLMediaElement.prototype.play;
  HTMLMediaElement.prototype.play=function(...args){
   watch(this);const result=Reflect.apply(nativePlay,this,args);scheduleMedia();return result;
  };
 }catch(e){/* Standard DOM media events still work. */}
 function pauseAll(){
  // First invoke existing pause controls, so animation timers and native button states agree.
  for(const b of nativePlaying())b.click();
  for(const a of new Set([...playing,...all('audio,video')]))if(!a.paused&&!a.ended)a.pause();
  if(window.speechSynthesis?.speaking&&!window.speechSynthesis.paused)window.speechSynthesis.pause();
  scheduleMedia();
 }
 let active=false,nav,head,menu,toggle,dialog,offlineMark,resizeObserver,moves=[],lexique=null,
     prevVars={},measurePending=false,status=null,offlineScroll=0,lastScreen='',landingTimer=0;
 function scheduleMeasure(){if(!measurePending){measurePending=true;requestAnimationFrame(measure);}}
 function land(){
  if(!active||!visible(head)||dialog?.open)return;
  const q=all('.lb-question').find(visible),anchor=$('.ms-ancre');
  const mark=q||anchor;if(!mark)return;const desired=(q?head.getBoundingClientRect().bottom:nav.getBoundingClientRect().bottom)+8;
  const dy=mark.getBoundingClientRect().top-desired;
  if(dy < -12)window.scrollBy({top:dy,behavior:'instant'});
 }
 function newScreen(){
  const g=D.documentElement._mission?.gabarit?.(),panel=g&&$(g.actif),step=$('#msRail .ici')?.dataset.k;
  if(!panel||step==null)return;const k=panel.id+':'+step;
  if(k===lastScreen)return;lastScreen=k;clearTimeout(landingTimer);landingTimer=setTimeout(land,230);
 }
 function measure(){measurePending=false;if(!active||!nav||!head)return;
  const h=Math.ceil(nav.getBoundingClientRect().height),m=visible(head)?Math.ceil(head.getBoundingClientRect().height):0;
  const navVal=h+'px',pad=(h+m+8)+'px';
  if(root.style.getPropertyValue('--rt2-nav')!==navVal)root.style.setProperty('--rt2-nav',navVal);
  if(root.style.getPropertyValue('--rt2-padding')!==pad)root.style.setProperty('--rt2-padding',pad);
 }
 function move(el,dest){if(!el)return;const mark=D.createComment('rt2 emplacement natif');el.before(mark);dest.append(el);moves.push([el,mark]);}
 function button(id,text,action){const b=D.createElement('button');b.type='button';b.id=id;b.textContent=text;b.addEventListener('click',action);return b;}
 function menuOpen(on){if(!menu)return;menu.hidden=!on;toggle.setAttribute('aria-expanded',String(on));}
 function restoreOffline(){if(!offlineMark)return;const section=$('#hl-seances');if(section){offlineMark.replaceWith(section);}offlineMark=null;menuOpen(false);toggle?.focus({preventScroll:true});window.scrollTo({top:offlineScroll,behavior:'instant'});}
 function openOffline(){
  const section=$('#hl-seances');if(!section||!dialog)return;
  offlineScroll=window.scrollY;menuOpen(false);offlineMark=D.createComment('rt2 hors connexion natif');section.before(offlineMark);dialog.append(section);
  try{dialog.showModal();}catch(e){dialog.setAttribute('open','');}
 }
 function enter(){
  nav=$('#navharm');head=$('.ms-tete');if(!nav||!head)return;
  active=true;for(const k of ['--rt2-nav','--rt2-padding'])prevVars[k]=root.style.getPropertyValue(k);
  root.setAttribute('data-rentree-toolbar','');
  menu=D.createElement('div');menu.id='rt2-menu';menu.hidden=true;menu.setAttribute('aria-label','Outils de la séquence');
  toggle=button('rt2-outils','Outils',()=>menuOpen(menu.hidden));toggle.setAttribute('aria-expanded','false');toggle.setAttribute('aria-controls',menu.id);
  pauseButton=button('rt2-pause','⏸ Pause',pauseAll);pauseButton.setAttribute('aria-label','Mettre en pause le son ou le film');pauseButton.hidden=true;
  const links=Array.from(nav.querySelectorAll(':scope>a'));
  let existing=links.find(a=>/lexique/i.test(a.textContent));
  if(!existing&&kind==='robot'){
   lexique=D.createElement('a');lexique.id='rt2-lexique';lexique.href='lexique_3e_C9.1.html';lexique.textContent='📖 Lexique';nav.append(lexique);existing=lexique;
  }
  nav.append(toggle,pauseButton,menu);
  for(const a of links)if(a!==existing)move(a,menu);
  for(const id of ['msQuitter','btnSave','btnPrint','btnImprimer','msFiger']){
   const b=D.getElementById(id);if(b)move(b,menu);
  }
  if(kind==='robot'){
   const t=D.createElement('p');t.className='rt2-note';t.textContent='Tes réponses sont enregistrées automatiquement sur cet appareil.';menu.append(t);
  }
  if($('#hl-seances'))menu.append(button('rt2-garder','📥 Préparer une séance sans réseau',openOffline));
  const whole=$('.hl-garder');if(whole)move(whole,menu);
  status=D.createElement('p');status.className='rt2-note';status.setAttribute('role','status');menu.append(status);
  dialog=D.createElement('dialog');dialog.id='rt2-offline';dialog.setAttribute('aria-label','Préparer une séance sans réseau');
  const close=button('rt2-close','Fermer',()=>{dialog.close();restoreOffline();});close.className='rt2-close';dialog.append(close);D.body.append(dialog);
  dialog.addEventListener('close',restoreOffline);
  if(window.ResizeObserver){resizeObserver=new ResizeObserver(scheduleMeasure);resizeObserver.observe(nav);resizeObserver.observe(head);}
  scheduleMedia();measure();
 }
 function exit(){
  active=false;clearTimeout(landingTimer);lastScreen='';
  if(dialog?.open)dialog.close();restoreOffline();
  resizeObserver?.disconnect();resizeObserver=null;
  for(const [el,mark] of moves)if(mark.isConnected)mark.replaceWith(el);moves=[];
  lexique?.remove();lexique=null;
  toggle?.remove();pauseButton?.remove();menu?.remove();dialog?.remove();
  toggle=pauseButton=menu=dialog=status=null;
  root.removeAttribute('data-rentree-toolbar');D.body.removeAttribute('data-rt2-offline-screen');
  for(const k of Object.keys(prevVars)){if(prevVars[k])root.style.setProperty(k,prevVars[k]);else root.style.removeProperty(k);}
 }
 function refresh(){pending=false;const on=D.body.classList.contains('ms');
  if(on&&!active)enter();else if(!on&&active)exit();
  if(!active)return;
  const whole=$('.hl-garder');if(whole&&!menu.contains(whole))move(whole,menu);
  // Do not empty the native dedicated download card of the robot.
  const offline=kind==='robot'&&/^📥 Préparer une séance sans réseau/.test($('#msOu')?.textContent||'');
  if(offline!==D.body.hasAttribute('data-rt2-offline-screen'))D.body.toggleAttribute('data-rt2-offline-screen',offline);
  scheduleMeasure();scheduleMedia();newScreen();
 }
 function schedule(){if(!pending){pending=true;requestAnimationFrame(refresh);}}
 function launch(){
  new MutationObserver(rs=>{if(rs.some(r=>{const t=r.target.nodeType===1?r.target:r.target.parentElement;return t===D.body||Array.from(r.addedNodes||[]).some(n=>n.nodeType===1&&(n.matches('.hl-garder')||n.querySelector('.hl-garder')))||t?.closest('#msOu,#msRail,.voix-consigne,[data-lpp="regarder"],[data-lpp="ecouter"],#savedNote,#noteSauvegarde')||t?.matches('#msQuitter,#msFiger');}))schedule();}).observe(D.body,{subtree:true,attributes:true,childList:true,attributeFilter:['class','hidden','aria-pressed']});
  for(const n of ['play','playing','pause','ended','error','emptied'])D.addEventListener(n,ev=>{if(ev.target instanceof HTMLMediaElement){watch(ev.target);scheduleMedia();}},true);
  D.addEventListener('keydown',e=>{if(e.key==='Escape'&&active&&menu&&!menu.hidden){menuOpen(false);toggle.focus();}});
  D.addEventListener('click',e=>{
   if(!active)return;
   if(menu&&!menu.hidden&&!menu.contains(e.target)&&!toggle.contains(e.target))menuOpen(false);
   if(e.target.closest('#btnSave'))setTimeout(()=>{if(status)status.textContent=$('#savedNote')?.textContent||'';},80);
   scheduleMedia();schedule();
  });
  window.addEventListener('resize',scheduleMeasure);
  for(const n of ['wheel','touchmove','pointerdown'])D.addEventListener(n,()=>clearTimeout(landingTimer),{capture:true,passive:true});
  schedule();
 }
 if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',launch);else launch();
})();
