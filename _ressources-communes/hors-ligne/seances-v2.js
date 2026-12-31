/* Téléchargement ciblé : le cours original reste intact. Le worker vérifie le lot, pas seulement la page. */
(function(){
'use strict';
const src=document.currentScript;
const host=document.createElement('section');host.id='hl-seances';host.setAttribute('aria-labelledby','hl-seances-titre');
host.innerHTML='<h3 id="hl-seances-titre">📥 Préparer une séance sans réseau</h3><p>Choisis la séance de ton prochain cours. La page reste entière ; seules les ressources du lot choisi sont vérifiées. Les autres séances et les liens vers d’autres cours ou sites externes ne sont pas garantis.</p><div class="hl-s-ligne"><label for="hl-s-choix">Séance à garder</label><select id="hl-s-choix" disabled><option>Chargement…</option></select></div><p id="hl-s-poids"></p><div class="hl-s-actions"><button type="button" id="hl-s-garde" disabled>Garder cette séance</button><button type="button" id="hl-s-verif">Vérifier mes copies</button><a id="hl-s-ouvrir" hidden>Ouvrir cette séance</a></div><p id="hl-s-status" role="status" aria-live="polite">Préparation du téléchargement…</p><p id="hl-s-prerequis"></p><details id="hl-s-erreurs" hidden><summary>Ressources manquantes</summary><ul></ul></details><p class="hl-s-note">Prépare aussi les logiciels nécessaires avant la coupure. Une copie navigateur n’installe pas Packet Tracer, mBlock ni un autre logiciel ; les services en ligne restent soumis au réseau. Tes réponses et tes copies existantes ne sont pas supprimées.</p>';
const dest=document.getElementById('seances')||document.querySelector('.seances-nav')||document.querySelector('main');
if(!dest)return;
dest.insertAdjacentElement('afterend',host);
const $=id=>document.getElementById(id),select=$('hl-s-choix'),garde=$('hl-s-garde'),verif=$('hl-s-verif'),ouvrir=$('hl-s-ouvrir'),status=$('hl-s-status'),err=$('hl-s-erreurs'),poids=$('hl-s-poids'),pre=$('hl-s-prerequis');
let lots=[],busy=false,annulerMessage=null;
const fmt=n=>(n/1048576).toLocaleString('fr-FR',{maximumFractionDigits:1})+' Mio';
const current=()=>lots.find(x=>x.id===select.value);
function erreurs(urls){const ul=err.querySelector('ul');ul.replaceChildren();for(const url of urls||[]){const li=document.createElement('li');try{li.textContent=decodeURI(new URL(url).pathname.split('/').pop());}catch(e){li.textContent=String(url);}ul.append(li);}err.hidden=!ul.children.length;err.querySelector('summary').textContent='Ressources manquantes ('+ul.children.length+')';}
function actions(){select.disabled=busy||!lots.length;garde.disabled=busy||!current()||navigator.onLine===false;verif.disabled=busy;}
function show(){const s=current();actions();if(!s)return;poids.textContent=s.total+' fichiers · '+fmt(s.poids)+' au maximum pour ce lot (les fichiers déjà présents sont réutilisés).';pre.textContent=(s.prealables||[]).join(' ');ouvrir.href='#'+s.id;ouvrir.hidden=false;status.textContent=s.etat==='complete'?'✓ Lot vérifié sur cet appareil.':s.etat==='incomplete'?'⚠ Copie incomplète : '+s.manquants.length+' ressource(s) manquante(s). Réessaie avec le réseau.':'Pas encore de copie vérifiée pour cette séance.';status.dataset.etat=s.etat;erreurs(s.manquants);}
function message(type,id,onMessage){
  const sw=navigator.serviceWorker&&navigator.serviceWorker.controller;
  if(!sw){busy=false;actions();status.textContent='Service hors ligne pas encore prêt. Réessaie dans quelques secondes.';return;}
  if(annulerMessage)annulerMessage();
  const canal=new MessageChannel();let timeout,actif=true;
  const fermer=()=>{actif=false;clearTimeout(timeout);canal.port1.close();if(annulerMessage===fermer)annulerMessage=null;};
  annulerMessage=fermer;
  function relance(){clearTimeout(timeout);timeout=setTimeout(()=>{fermer();busy=false;actions();status.textContent=type==='etat-seances'?'⚠ La mise à jour hors ligne n’est pas encore prête. Appuie sur « Vérifier mes copies » ; ne supprime pas tes copies.':'⚠ Téléchargement non terminé. Réessaie ; aucune copie complète n’est annoncée.';},type==='etat-seances'?10000:120000);}
  canal.port1.onmessage=e=>{if(!actif)return;const d=e.data||{};if(d.type==='seance-progres'){relance();onMessage(d);return;}fermer();onMessage(d);};
  relance();sw.postMessage({type,url:location.href,id},[canal.port2]);
}
function refresh(){
  if(busy)return;busy=true;actions();status.textContent='Vérification des ressources enregistrées…';
  message('etat-seances',null,d=>{
    busy=false;if(d.type!=='seance-etat'){actions();status.textContent='⚠ '+(d.message||'Impossible de vérifier les lots.');return;}
    const old=select.value||location.hash.slice(1);lots=d.lots;select.replaceChildren();
    for(const s of lots){const opt=document.createElement('option');opt.value=s.id;opt.textContent=s.title;select.append(opt);}
    if(lots.some(s=>s.id===old))select.value=old;
    show();
  });
}
select.addEventListener('change',show);verif.addEventListener('click',refresh);
garde.addEventListener('click',()=>{
  const s=current();if(!s||busy)return;busy=true;actions();erreurs([]);status.dataset.etat='en-cours';status.textContent='Préparation du lot…';
  message('garder-seance',s.id,d=>{
    if(d.type==='seance-progres'){status.textContent='Vérification '+d.traites+'/'+d.total+' · '+fmt(d.poids)+' ajoutés…';return;}
    busy=false;actions();if(d.type==='seance-fini'){s.manquants=d.manquants;s.etat=d.manquants.length?'incomplete':'complete';show();status.textContent+=' '+d.faits+'/'+d.total+' fichiers exacts ; '+d.reutilises+' déjà disponibles, '+fmt(d.poids)+' ajoutés.';}else{status.textContent='⚠ Copie non terminée : '+(d.message||'erreur du téléchargement');status.dataset.etat='incomplete';}
  });
});
async function telechargerNatif(url,f){
  const cache=await caches.open('cycle4-pages'),rep=await cache.match(url);
  if(!rep||rep.status!==200)throw Error('Fichier non gardé');
  const bytes=new Uint8Array(await rep.arrayBuffer());
  const prefix=new TextEncoder().encode('blob '+bytes.length+'\0'),full=new Uint8Array(prefix.length+bytes.length);
  full.set(prefix);full.set(bytes,prefix.length);
  const sha=[...new Uint8Array(await crypto.subtle.digest('SHA-1',full))].map(x=>x.toString(16).padStart(2,'0')).join('');
  if(bytes.length!==f.size||sha!==f.sha)throw Error('Copie absente ou version différente');
  // Un clic direct sur un href de téléchargement peut contourner le cache du worker.
  // Une URL Blob recrée le vrai fichier depuis les octets locaux, sans requête réseau.
  const blob=new Blob([bytes],{type:'application/octet-stream'}),local=URL.createObjectURL(blob);
  const a=document.createElement('a');a.href=local;a.download=f.path.split('/').pop();document.body.append(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(local),30000);
}
// Liens natifs de la séquence : interception seulement pour un fichier connu du manifeste.
const racine=new URL('../../',src.src).href, inventaire=new URL('seances.json',src.src).href;
document.addEventListener('click',async e=>{
  if(e.defaultPrevented||e.button!==0||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
  const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
  const u=new URL(a.href);if(!u.href.startsWith(racine)||!/[.](?:pkt|pka|sb3|py|ino|fls|filius|mblock|drawio|ods|odt|odp|xlsx|stl|step|csv|zip|txt)$/i.test(u.pathname))return;
  // En ligne, une séance jamais gardée conserve son fonctionnement d'origine.
  if(navigator.onLine!==false&&!lots.some(s=>s.etat==='complete'))return;
  e.preventDefault();u.hash='';u.search='';
  let msg=a.parentElement.querySelector('.hl-natif-etat');
  if(!msg){msg=document.createElement('span');msg.className='hl-natif-etat';msg.setAttribute('role','status');a.insertAdjacentElement('afterend',msg);}
  msg.textContent=' Vérification du fichier…';
  try{
    const cache=await caches.open('cycle4-pages'),rep=await cache.match(inventaire);
    if(!rep)throw Error('Inventaire non gardé');
    const data=await rep.json(),page=decodeURI(location.href.split('#')[0].split('?')[0].slice(racine.length));
    const path=decodeURI(u.href.slice(racine.length));const f=Object.values(data.pages[page]||{}).flatMap(s=>s.files).find(x=>x.path===path);
    if(!f)throw Error('Fichier hors lot');
    await telechargerNatif(u.href,f);msg.textContent=' ✓ Fichier exact téléchargé. Ouvre-le dans le logiciel installé.';
  }catch(err){
    if(navigator.onLine!==false){msg.textContent=' Copie locale non vérifiée ; téléchargement en ligne.';location.assign(a.href);}
    else msg.textContent=' ⚠ Fichier non disponible hors ligne. Garde sa séance avec le réseau, puis réessaie.';
  }
});
window.addEventListener('online',actions);window.addEventListener('offline',actions);
if(navigator.serviceWorker){navigator.serviceWorker.addEventListener('controllerchange',()=>{if(annulerMessage)annulerMessage();busy=false;refresh();});navigator.serviceWorker.ready.then(refresh);}else{status.textContent='Le navigateur ne permet pas cette fonction hors ligne.';verif.disabled=true;}
})();
