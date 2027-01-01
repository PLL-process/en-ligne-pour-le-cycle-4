(function(){
 'use strict';
 const D=document,$=(s,r=D)=>r.querySelector(s),all=(s,r=D)=>Array.from(r.querySelectorAll(s));
 // Schema de configuration: storageKey, activitySelector, intro [{title,selectors}], captures, reminders,
 // schemas [{selector,label,width}], semantic {recipes,table,diagnostic}. Aucun texte de cours dans ce composant.
 let cfg;try{cfg=JSON.parse($('#design-rentree-config')?.textContent||'null');}catch(e){return;}if(!cfg||!cfg.storageKey)return;
 const body=D.body,open=$('#ouverture'),bank=$(cfg.firstPanel||'#seance1'),introKey=cfg.storageKey+':accueil-b-v1',missionKey='mission:'+location.pathname.split('/').slice(-2).join('/');
 if(!open||!bank)return;
 const count=cfg.intro?.length||0, captureIds=new Set(cfg.captures||[]);
 const activitySelector=cfg.activitySelector||'.activite,section.card';
 const visible=e=>!!e&&!!e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden';
 const read=(k)=>{try{return localStorage.getItem(k);}catch(e){return null;}};
 const save=(k,v)=>{try{localStorage.setItem(k,v);}catch(e){}};
 // Lu AVANT le démarrage du moteur Mission. Les anciennes reprises restent prioritaires.
 let prior=null;try{prior=JSON.parse(read(missionKey)||'null');}catch(e){}
 let priorProgress=!!(prior&&(Object.values(prior.k||{}).some(v=>v>0)||Object.keys(prior.etoiles||{}).length||Object.keys(prior.fait||{}).length||Object.values(prior.loin||{}).some(v=>v>0)));
 let step=Number(read(introKey)||0);if(!Number.isInteger(step)||step<0||step>count)step=0;
 const firstHash=cfg.firstPanel||'#seance1';let direct=location.hash&&location.hash!==firstHash&&location.hash!=='#ouverture';
 let introAllowed=!priorProgress&&!direct,init=false,refreshing=false,lastId='',lastQuestion=null,rememberedOpen=new WeakMap(),reminderOpen=new Map(),captions=new Map(),mobileMoves=[],mobileLayout=null,layoutFrame=0,restorePriority=null,priorityReturn=null,priorityWrap=null;
 const phases=(cfg.intro||[]).map(phase=>phase.selectors.flatMap(sel=>all(sel,open)));
 const titles=(cfg.intro||[]).map(phase=>phase.title);
 if(phases.some(phase=>!phase.length))return;
 const introNav=D.createElement('div');introNav.className='lb-nav';introNav.innerHTML='<strong id="lb-intro-title" role="heading" aria-level="2" tabindex="-1"></strong><button type="button" class="lb-quitter">Afficher la page complète</button>';open.insertBefore(introNav,open.children[1]);
 const introEnd=D.createElement('div');introEnd.className='lb-nav';introEnd.innerHTML='<button type="button" class="lb-back">← Retour</button><button type="button" class="lb-primary">Continuer →</button>';open.append(introEnd);
 function clearIntro(){body.classList.remove('lb-intro');all('.lb-masque',open).forEach(n=>n.classList.remove('lb-masque'));}
 function renderIntro(scroll){
  if(!body.classList.contains('ms')||!introAllowed||step>=count||!bank.classList.contains('active')||!$('#msOu')||!$('#msOu small')?.textContent.includes('écran 1 sur')){clearIntro();return false;}
  body.classList.add('lb-intro');open.open=true;
  all('.lb-masque',open).forEach(n=>n.classList.remove('lb-masque'));
  const keep=phases[step];function walk(el){if(el===introNav||el===introEnd||['SUMMARY','STYLE','SCRIPT'].includes(el.tagName))return;if(keep.includes(el))return;
   if(keep.some(node=>el.contains(node))){for(const child of Array.from(el.children))if(!['H2','H3'].includes(child.tagName))walk(child);}
   else el.classList.add('lb-masque');}
  Array.from(open.children).forEach(walk);
  $('#lb-intro-title').textContent='Mission · Accueil '+(step+1)+' sur '+count+' : '+titles[step];
  all('.lb-back',open).forEach(b=>b.disabled=step===0);all('.lb-primary',open).forEach(b=>b.textContent=step===count-1?"Commencer le billet d’entrée →":'Continuer →');
  if(scroll){window.scrollTo({top:0,behavior:'instant'});$('#lb-intro-title').focus({preventScroll:true});}return true;
 }
 function advance(n){step=Math.max(0,Math.min(count,step+n));save(introKey,String(step));if(step<count){renderIntro(true);return;}clearIntro();open.open=false;const h=$('#msOu');if(h){h.scrollIntoView({block:'start'});h.focus?.({preventScroll:true});}refresh();}
 all('.lb-primary',open).forEach(b=>b.addEventListener('click',()=>advance(1)));all('.lb-back',open).forEach(b=>b.addEventListener('click',()=>advance(-1)));
 $('.lb-quitter',introNav).addEventListener('click',()=>{clearIntro();$('#msQuitter')?.click();});
 $('#btnReset')?.addEventListener('click',()=>{try{if(localStorage.getItem(cfg.storageKey)===null)localStorage.removeItem(introKey);}catch(e){} });
 const banner=$('.f27-mission-entree');if(banner){const link=$('a',banner);$('strong',banner).textContent='🎯 Mode Mission disponible';$('small',banner).textContent='Reprends tes exercices écran par écran.';link.textContent='Reprendre la mission';link.setAttribute('href','#btnMission');link.addEventListener('click',e=>{if(!body.classList.contains('ms')){e.preventDefault();$('#btnMission')?.click();}});}
 // Lecture des deux SVG sur mobile sans déformer ni changer les chemins ou les états de simulation.
 let wrapped=false;function wrapSchemas(){if(wrapped||!body.classList.contains('ms'))return;wrapped=true;for(const {selector:sel,label,width} of cfg.schemas||[]){
  const svg=$(sel);if(!svg)continue;const wrap=D.createElement('div'),note=D.createElement('p');wrap.className='lb-scroll';wrap.style.setProperty('--lb-svg-width',Number(width||760)+'px');wrap.setAttribute('role','region');wrap.setAttribute('aria-label',label+' : défilement horizontal');wrap.tabIndex=0;note.className='lb-schema-note';note.textContent='Schéma à taille lisible : fais défiler le dessin horizontalement pour lire tous les éléments.';svg.before(note,wrap);wrap.append(svg);
 }}
 let docRestore=null;
 function restoreDocument(){if(docRestore){docRestore();docRestore=null;}}
 function documentReader(f,act){
  const spec=(cfg.contextDocuments||[]).find(x=>x.ids.includes(f.id));if(!spec)return;
  const figure=$(spec.selector,act);if(!figure||!visible(figure))return;
  const contents=Array.from(figure.children).filter(n=>n.tagName!=='FIGCAPTION');if(!contents.length)return;
  const markers=contents.map(n=>{const m=D.createComment('lb document');n.before(m);return m;});
  const bar=D.createElement('div'),frame=D.createElement('div'),toggle=D.createElement('button');bar.className='lb-doc-bar';frame.className='lb-doc-reader';frame.tabIndex=0;frame.setAttribute('role','region');frame.setAttribute('aria-label',spec.label||'Documents originaux à lire');frame.id='lb-doc-'+f.id;
  toggle.type='button';toggle.className='lb-doc-action';toggle.textContent='Vue entière';toggle.setAttribute('aria-expanded','false');toggle.setAttribute('aria-controls',frame.id);bar.append(toggle);
  figure.classList.add('lb-doc-figure');markers[0].before(bar,frame);frame.append(...contents);
  const caption=$(':scope>figcaption',figure),captionMark=D.createComment('lb document caption'),meta=D.createElement('figure');meta.className='lb-doc-caption';if(caption){caption.before(captionMark);(priorityReturn||f).after(meta);meta.append(caption);}
  const images=all('img',frame),documents=spec.readingSelector?all(spec.readingSelector,frame):images;let dead=false;
  function go(index,fraction=0,anchor){if(dead||frame.classList.contains('lb-doc-full'))return;const doc=documents[index];if(!doc)return;const target=anchor?all('[data-rt4-key]',doc).find(x=>x.dataset.rt4Key===anchor)||doc:doc;const y=target.getBoundingClientRect().top-frame.getBoundingClientRect().top+frame.scrollTop+target.getBoundingClientRect().height*fraction;frame.scrollTop=Math.max(0,Math.round(y-4));}
  for(const [i,title] of (spec.links||[]).entries()){const b=D.createElement('button');b.type='button';b.className='lb-doc-action';b.textContent=title;b.addEventListener('click',()=>{if(frame.classList.contains('lb-doc-full'))toggle.click();if(spec.readingSelector)chosen={index:i,y:0};go(i);frame.focus({preventScroll:true});});bar.append(b);}
  const initial=spec.focus?.[f.id]||{index:0,y:0};let chosen=initial,resizeTimer=0;
  function position(){chosen=initial;go(initial.index||0,initial.y||0,initial.anchor);}
  function resizeReading(){clearTimeout(resizeTimer);resizeTimer=setTimeout(()=>{if(!dead)go(chosen.index||0,chosen.y||0,chosen.anchor);},110);}
  if(spec.readingSelector)window.addEventListener('resize',resizeReading,{passive:true});
  toggle.addEventListener('click',()=>{const full=frame.classList.toggle('lb-doc-full');toggle.setAttribute('aria-expanded',String(full));toggle.textContent=full?'Cadre compact':'Vue entière';if(!full)position();queueLayout();});
  const load=()=>{position();queueLayout();};images.forEach(im=>im.addEventListener('load',load,{once:true}));requestAnimationFrame(position);setTimeout(position,100);
  docRestore=()=>{dead=true;if(spec.readingSelector){window.removeEventListener('resize',resizeReading);clearTimeout(resizeTimer);}images.forEach(im=>im.removeEventListener('load',load));markers.forEach((m,i)=>m.replaceWith(contents[i]));if(caption)captionMark.replaceWith(caption);meta.remove();bar.remove();frame.remove();figure.classList.remove('lb-doc-figure');};
 }
 function restoreMobile(){for(const fn of mobileMoves.reverse())fn();mobileMoves=[];mobileLayout=null;}
 function layoutQuestion(){
  if(!lastQuestion||!body.classList.contains('ms'))return;
  const f=lastQuestion,q=$('.lb-question'),legend=$(':scope>legend',f),answers=all('.qcm-option',f).filter(visible);
  if(!q||!legend||!answers.length)return;$('.lb-reponse-question',f)?.remove();
  // Mesurer la configuration compacte, puis n'escamoter la légende que si la copie et TOUTES les réponses sont simultanément visibles.
  f.classList.add('lb-legend-fit');
  const top=Math.max(0,$('.ms-tete')?.getBoundingClientRect().bottom||0),bottom=Math.min(innerHeight,$('.ms-pied')?.getBoundingClientRect().top||innerHeight);
  const a=q.getBoundingClientRect(),z=answers.at(-1).getBoundingClientRect();
  if(!(a.top>=top-1&&z.bottom<=bottom+1&&a.bottom<=answers[0].getBoundingClientRect().top&&answers[0].getBoundingClientRect().top-a.bottom<=90)){
   f.classList.remove('lb-legend-fit');
   if(answers[0].getBoundingClientRect().top-legend.getBoundingClientRect().bottom>90){
    const repeat=D.createElement('p');repeat.className='lb-reponse-question';repeat.setAttribute('aria-hidden','true');repeat.textContent=legend.textContent.trim();answers[0].before(repeat);
   }
  }
  if(priorityWrap&&priorityReturn&&matchMedia('(min-width:1000px)').matches){
   const wrap=priorityWrap.getBoundingClientRect(),last=answers.at(-1).getBoundingClientRect();
   priorityWrap.style.setProperty('--lb-feedback-top',Math.max(0,last.bottom-wrap.top+12)+'px');
   priorityWrap.style.setProperty('--lb-feedback-left',Math.max(0,last.left-wrap.left)+'px');
   priorityWrap.style.setProperty('--lb-feedback-width',last.width+'px');
  }
 }
 function queueLayout(){if(layoutFrame)cancelAnimationFrame(layoutFrame);layoutFrame=requestAnimationFrame(()=>{layoutFrame=0;layoutQuestion();});}
 function addReader(f,im,width){
   if(width&&im){
    const reader=D.createElement('div'),toggle=D.createElement('button'),focus=cfg.captureInitialFocus?.[f.id];
    reader.className='lb-capture-reader';reader.style.setProperty('--lb-capture-width',width+'px');reader.tabIndex=0;reader.setAttribute('role','region');reader.setAttribute('aria-label','Capture originale');reader.id='lb-reader-'+f.id;
    toggle.type='button';toggle.className='lb-capture-toggle';toggle.setAttribute('aria-controls',reader.id);
    im.before(toggle,reader);reader.append(im);
    let active=true;function position(){if(!active||!reader.classList.contains('lb-expanded'))return;reader.scrollLeft=Math.round((focus?.x||0)*reader.scrollWidth);reader.scrollTop=Math.round((focus?.y||0)*reader.scrollHeight);}
    function show(expanded){reader.classList.toggle('lb-expanded',expanded);toggle.setAttribute('aria-expanded',String(expanded));toggle.textContent=expanded?'Vue entière':'Agrandir pour lire';reader.setAttribute('aria-label',expanded?'Capture originale, cadre défilable':'Capture originale entière');if(expanded){position();requestAnimationFrame(position);}else{reader.scrollLeft=0;reader.scrollTop=0;}queueLayout();}
    toggle.addEventListener('click',()=>show(!reader.classList.contains('lb-expanded')));
    const onload=()=>position();im.addEventListener('load',onload,{once:true});show(!!focus);
    mobileMoves.push(()=>{active=false;im.removeEventListener('load',onload);reader.replaceWith(im);toggle.remove();});
   }
 }
 function arrangeMobile(f){
  const narrow=matchMedia('(max-width:600px)').matches;if(mobileLayout===narrow)return;restoreMobile();mobileLayout=narrow;
  if(!narrow)return;
  if(!captureIds.has(f.id)){
   const context=(cfg.contextImages||[]).find(x=>x.ids.includes(f.id));
   if(context){const host=f.closest(activitySelector),im=host&&$(context.selector,host);if(im&&visible(im))addReader(f,im,Number(context.width||0));}
   return;
  }
  // La capture reste à sa taille ; la légende native est alors située immédiatement avant les réponses.
  for(const d of all(':scope>details.capture-pres-question,:scope>figure.capture-pt-figure',f)){
   const marker=D.createComment('lb capture');d.before(marker);f.before(d);d.classList.add('lb-capture-mobile');
   const figure=d.matches('figure')?d:$('figure',d),cap=figure&&$('figcaption',figure),zoom=figure&&$('.agrandir',figure),credit=figure&&$('.capture-pt-credit',figure);
   const width=Number(cfg.captureReadingWidths?.[f.id]||0),im=figure&&$('img',figure);
   addReader(f,im,width);
   const meta=D.createElement('figure');meta.className='lb-capture-meta';($('.lb-rappel')||priorityReturn||f).after(meta);
   for(const node of [cap,credit,zoom].filter(Boolean)){const m=D.createComment('lb provenance');node.before(m);meta.append(node);mobileMoves.push(()=>{m.replaceWith(node);});}
   mobileMoves.push(()=>{meta.remove();marker.replaceWith(d);d.classList.remove('lb-capture-mobile');});
  }
 }
 function updateRappel(error){const detail=$('.lb-rappel');if(detail)detail.classList.toggle('lb-rappel-erreur',!!error);}
 function resetQuestion(){restoreMobile();restoreDocument();if(restorePriority){restorePriority();restorePriority=null;priorityReturn=null;priorityWrap=null;}for(const [cap,nodes] of captions){cap.replaceChildren(...nodes);}captions.clear();all('.lb-question,.lb-reponse-question,.lb-rappel,.lb-rappel-lien,.lb-ress-proxy').forEach(n=>n.remove());all('.lb-doublon,.lb-rappel-source,.lb-question-active,.lb-h4-repeat,.lb-ress-source').forEach(n=>n.classList.remove('lb-doublon','lb-rappel-source','lb-question-active','lb-h4-repeat','lb-ress-source','lb-legend-fit'));if(lastQuestion){for(const d of all('details.capture-pres-question',lastQuestion)){if(rememberedOpen.has(d)){d.open=rememberedOpen.get(d);rememberedOpen.delete(d);}}}lastQuestion=null;lastId='';}
 function refresh(){
  if(refreshing)return;refreshing=true;try{
   if(!body.classList.contains('ms')){clearIntro();resetQuestion();return;}
   wrapSchemas();if(renderIntro(false)){resetQuestion();return;}
   if((step>=count||!introAllowed)&&bank.classList.contains('active')&&$('#msOu small')?.textContent.includes('écran 1 sur')&&!init){open.open=false;init=true;}
   const panel=$('.seance-panel.active');const engine=D.documentElement._mission?.ecran?.();
   // Reprises de mémoire, écrans d'atelier, questions de bilan : jamais de rappel créé.
   const fields=panel&&engine?.t==='partie'?all('fieldset.qcm-groupe[id]',panel).filter(f=>!f.closest('.reprise,.correction,.aide,.aide1,.aide2,.positionnement,.ms-origine')&&visible(f)):[];
   const f=fields.length===1?fields[0]:null;
   if(!f){resetQuestion();const label=cfg.documentScreens?.[engine?.id],head=$('#msOu');if(label&&head?.firstChild?.nodeType===3&&head.firstChild.data!==label)head.firstChild.data=label;return;}
   const error=f.classList.contains('ms-faux')||!!$('.ms-retour.encore:not(.ms-cache)',f.closest(activitySelector)||panel);
   if(lastId===f.id&&lastQuestion===f&&f.classList.contains('lb-question-active')&&visible($('.lb-question'))){updateRappel(error);arrangeMobile(f);queueLayout();return;}
   resetQuestion();lastId=f.id;lastQuestion=f;
   const act=f.closest(activitySelector);if(!act)return;
   // La question est reprise textuellement depuis sa légende. La légende native reste intacte pour les radios et l'accessibilité.
   const legend=$('legend',f);if(!legend)return;const q=D.createElement('p');q.className='lb-question';q.setAttribute('aria-hidden','true');q.textContent=legend.textContent.trim();
   // Au-dessus des ressources de l'activité : pas de déplacement de fieldset ni de changement des indices de Mission.
   const hook=Array.from(act.children).find(e=>visible(e)&&!e.matches('header')&&!e.classList.contains('lb-question'));if(hook)act.insertBefore(q,hook);else act.prepend(q);f.classList.add('lb-question-active');const titre=$(':scope>h4',f.parentNode);if(titre&&$('#msOu')?.textContent.startsWith(titre.textContent.trim()))titre.classList.add('lb-h4-repeat');
   const ds=all('details.capture-pres-question',f);for(const d of ds){rememberedOpen.set(d,d.open);d.open=true;}
   // Masquer seulement une seconde occurrence IDENTIQUE de la capture disponible sous la question ; le PNG et son accès sont conservés.
   const own=new Set(ds.flatMap(d=>all('img',d)).map(i=>i.getAttribute('src')));
   for(const fig of all(':scope > figure.capture-pt-figure',act)){const im=$('img',fig);if(im&&own.has(im.getAttribute('src')))fig.classList.add('lb-doublon');}
   // Some source figures have independent links (a project to download, for example).
   // Hide only the identical repeated image, never its caption or links.
   if(cfg.duplicateImageSelector)for(const im of all(cfg.duplicateImageSelector,act))if(own.has(im.getAttribute('src')))im.classList.add('lb-doublon');
   // Rappel lexicologique facultatif déjà rencontré lors de la conception ; aucune donnée de lecture, ni aucun guide opératoire masqué.
   // Pour les questions dont la capture jointe contient la preuve nécessaire, rapprocher le bloc entier
   // de la question d'en-tête. Tout le contexte d'origine reste en dessous, jamais effacé.
   if(cfg.prioritizeCapture&&captureIds.has(f.id)&&ds.length){const marker=D.createComment('lb question');f.before(marker);q.after(f);const retour=all('.ms-retour:not(.ms-cache)',act).filter(r=>!r.closest('.ms-cache'));let retourMarker=null;
    if(retour.length===1){priorityReturn=retour[0];retourMarker=D.createComment('lb retour');priorityReturn.before(retourMarker);priorityWrap=D.createElement('div');priorityWrap.className='lb-priority-wrap';f.before(priorityWrap);priorityWrap.append(f,priorityReturn);}
    restorePriority=()=>{if(retourMarker&&priorityReturn)retourMarker.replaceWith(priorityReturn);marker.replaceWith(f);priorityWrap?.remove();};setTimeout(()=>{if(lastQuestion===f&&q.isConnected){const head=$('.ms-tete'),anchor=head?(parseFloat(getComputedStyle(head).top)||0)+head.getBoundingClientRect().height+12:12;const dy=q.getBoundingClientRect().top-anchor;if(Math.abs(dy)>4)window.scrollBy({top:dy,behavior:'instant'});queueLayout();}},120);}
   // Some native returns are far below a single fieldset even without moving the question. Move only that existing return, never copy it.
   if(!restorePriority&&(cfg.adjacentReturnIds||[]).includes(f.id)){
    const returns=all('.ms-retour:not(.ms-cache)',act).filter(r=>!r.closest('.ms-cache'));
    if(returns.length===1){const r=returns[0],mark=D.createComment('lb retour adjacent');r.before(mark);f.after(r);f.classList.add('lb-adjacent-return');priorityReturn=r;restorePriority=()=>{mark.replaceWith(r);f.classList.remove('lb-adjacent-return');};}
   }
   documentReader(f,act);
   const reminder=(cfg.reminders||[]).find(r=>r.ids.includes(f.id));
   if(reminder){
    const source=all(reminder.selector||':scope>.retenir',act).find(x=>(!reminder.contains||x.textContent.includes(reminder.contains))&&visible(x));
    if(source){const detail=D.createElement('details');detail.className='lb-rappel';const sum=D.createElement('summary');sum.textContent=reminder.title||'Revoir le rappel';const p=D.createElement('div');if(!source.querySelector('[id],input,button,select,textarea,script,a')){for(const child of source.childNodes)p.append(child.cloneNode(true));}else p.textContent=source.textContent.trim();detail.append(sum,p);detail.open=reminderOpen.get(f.id)===true;detail.addEventListener('toggle',()=>reminderOpen.set(f.id,detail.open));source.classList.add('lb-rappel-source');(priorityReturn||f).after(detail);updateRappel(error);}
   }
   arrangeMobile(f);queueLayout();
  }finally{refreshing=false;}
 }
 function semantic(){
  const o=cfg.semantic||{};if(o.recipes)all(o.recipes).forEach(e=>e.classList.add('lb-recipe-stack'));
  if(o.table){const tab=$(o.table);if(tab){tab.classList.add('lb-plan-table');const head=Array.from(tab.rows[0]?.cells||[]).map(c=>c.textContent.trim());for(const row of Array.from(tab.rows).slice(1))Array.from(row.cells).forEach((c,i)=>c.dataset.lbLabel=head[i]||'');}}
  if(o.diagnostic){const p=$(o.diagnostic);if(p){p.classList.add('lb-diag-text');let block=null;
   for(const node of Array.from(p.childNodes)){if(node.nodeType===1&&node.tagName==='BR'){block=null;continue;}if(node.nodeType===1&&node.tagName==='B'){
    const previous=block;block=D.createElement('span');block.className='lb-diag-step';node.before(block);
    const carry=o.carryBeforeBold?.[node.textContent.trim()];const last=previous?.lastChild;
    if(carry&&last?.nodeType===3){const i=last.data.lastIndexOf(carry);if(i>=0)block.append(last.splitText(i));}
    block.append(node);
   }else if(block){if(o.tailMarker&&node.nodeType===3&&node.data.includes(o.tailMarker)){const last=node.splitText(node.data.indexOf(o.tailMarker));block.append(node);block=D.createElement('span');block.className='lb-diag-step';last.before(block);block.append(last);}else block.append(node);}}
  }}
 }
 function launch(){semantic();const h=$('#msOu');if(!h)return;let settleTimer=0;function settle(){refresh();clearTimeout(settleTimer);settleTimer=setTimeout(refresh,100);}
 new MutationObserver(settle).observe(h,{childList:true,subtree:true});
 // Le moteur peut changer la visibilité des écrans après la mise à jour du titre ; observer la classe de masquage, jamais les classes du correctif.
 new MutationObserver(records=>{if(records.some(r=>r.target.matches?.('fieldset.qcm-groupe,.seance-panel')&&['ms-cache','active','ms-tait'].some(k=>r.target.classList.contains(k)!==(r.oldValue||'').split(/\s+/).includes(k))))settle();}).observe(D.body,{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true});
 let lastMode=body.classList.contains('ms');new MutationObserver(()=>{const on=body.classList.contains('ms');if(on!==lastMode){lastMode=on;refresh();}}).observe(body,{attributes:true,attributeFilter:['class']});D.addEventListener('click',e=>{if(e.target.closest('#msVerif,#msSuiv,#msPrec,#msRail,#btnMission,#msQuitter,.ms-ressbtn,.seance-tab'))setTimeout(settle,0);
 if(cfg.keepFinalReturnVisible&&e.target.closest('#msVerif')){
  const f=lastQuestion,r=priorityReturn;
  if(f&&r)setTimeout(()=>{if(lastQuestion!==f||priorityReturn!==r||!r.classList.contains('ok')||!D.documentElement._mission?.ecran?.()?.dernier)return;
   // The engine also opens the full activity correction on its last item. Preserve that
   // correction, but leave the immediately preceding native feedback in view once.
   const head=$('.ms-tete')?.getBoundingClientRect().bottom||0,foot=$('.ms-pied')?.getBoundingClientRect().top||innerHeight,b=r.getBoundingClientRect();
   if(b.top<head+4||b.bottom>foot-8){window.scrollBy({top:b.bottom-foot+12,behavior:'instant'});queueLayout();}
  },150);
 }});D.addEventListener('toggle',()=>queueLayout(),true);D.addEventListener('load',e=>{if(e.target instanceof HTMLImageElement)queueLayout();},true);window.addEventListener('scroll',()=>{if(!lastQuestion?.classList.contains('lb-legend-fit'))return;const q=$('.lb-question'),top=$('.ms-tete')?.getBoundingClientRect().bottom||0,bottom=$('.ms-pied')?.getBoundingClientRect().top||innerHeight,last=all('.qcm-option',lastQuestion).filter(visible).at(-1);if(q&&last&&(q.getBoundingClientRect().top<top-1||last.getBoundingClientRect().bottom>bottom+1))queueLayout();},{passive:true});window.addEventListener('resize',()=>{if(lastQuestion){arrangeMobile(lastQuestion);queueLayout();}});window.addEventListener('hashchange',()=>{if(location.hash&&location.hash!==firstHash&&location.hash!=='#ouverture'){introAllowed=false;clearIntro();}setTimeout(refresh,0);});refresh();}
 if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',launch);else launch();
})();
