(() => {
  'use strict';
  function poser(racine){
    const reserve=racine?.querySelector('.re-reserve');
    const tableau=racine?.querySelector('.tableau-menus > .defile');
    if(!reserve || !tableau || reserve.parentElement!==tableau.parentElement || racine.querySelector('.re-cdc-plus')) return;
    const zone=tableau.parentElement;
    zone.classList.add('re-cdc-plus');
    tableau.before(reserve);
    const barre=document.createElement('div');barre.className='re-plus-entete';
    const titre=document.createElement('strong');titre.textContent='Étiquettes';
    const bilan=document.createElement('span');bilan.className='re-plus-progression';
    barre.append(titre,bilan);reserve.prepend(barre);
    const aide=document.createElement('p');aide.className='re-plus-aide';
    aide.textContent='Choisis une case du tableau, puis son étiquette.';
    barre.after(aide);
    const champs=[...tableau.querySelectorAll('select')];
    // 26/12/2026 : à l'impression, la case vide doit laisser la place d'écrire la plus longue étiquette proposée.
    // Environ 19 caractères manuscrits par ligne dans la colonne « Désignation » (48 mm sur A4) : 2 ou 3 lignes.
    champs.forEach(s=>{
      const long=Math.max(0,...[...s.options].filter(o=>o.value).map(o=>o.textContent.trim().length));
      const lignes=long>38?3:long>18?2:1;
      if(lignes>1) s.closest('td')?.setAttribute('data-lignes',lignes);
    });
    const maj=()=>{bilan.textContent=champs.filter(s=>s.value).length+' / '+champs.length+' cases remplies';};
    const mesurer=()=>{
      const barres=[document.getElementById('navharm'),document.querySelector('.ms-tete')];
      const y=barres.reduce((bas,e)=>{
        if (!e || !e.getClientRects().length || !['sticky','fixed'].includes(getComputedStyle(e).position)) return bas;
        return Math.max(bas,(parseFloat(getComputedStyle(e).top)||0)+e.getBoundingClientRect().height);
      },0);
      zone.style.setProperty('--re-top',Math.round(y+8)+'px');
      zone.style.setProperty('--re-haut',Math.ceil(reserve.getBoundingClientRect().height)+'px');
    };
    if(window.ResizeObserver){
      const o=new ResizeObserver(mesurer);o.observe(reserve);
      const bande=document.querySelector('.ms-tete');if(bande)o.observe(bande);
    }
    window.addEventListener('resize',mesurer,{passive:true});
    racine.addEventListener('change',maj);
    racine.addEventListener('focusin',()=>{mesurer();maj();});
    racine.addEventListener('click',e=>{
      const c=e.target.closest('.re-cible');if(!c)return;
      requestAnimationFrame(()=>{
        mesurer();
        const tete=reserve.getBoundingClientRect();
        const caseRect=c.getBoundingClientRect();
        if (matchMedia('(min-height:521px)').matches && ((caseRect.top<tete.bottom && caseRect.bottom>tete.top) || caseRect.top<0 || caseRect.bottom>innerHeight))
          c.scrollIntoView({block:'center',inline:'nearest',behavior:'instant'});
        if(e.detail===0 && c.getAttribute('aria-pressed')==='true')
          [...reserve.querySelectorAll('.re-etiquette')].find(x=>x.getClientRects().length)?.focus({preventScroll:true});
      });
    });
    reserve.addEventListener('keydown',e=>{
      if(e.key!=='Escape')return;
      tableau.querySelector('.re-cible[aria-pressed="true"]')?.focus({preventScroll:true});
    });
    maj();mesurer();
  }
  function ouvrirLien(racine){
    let id;
    try{id=decodeURIComponent(location.hash.slice(1));}catch(e){return;}
    const cible=id ? document.getElementById(id) : null;
    // Un lien d'exercice ou de cellule, pas un ancrage dans le corrigé.
    if(cible!==racine && !(cible?.closest('table.cdcf') && racine.contains(cible)))return;
    let change=false;
    const panneau=racine.closest('.seance-panel[id],.panneau[id]');
    if(panneau){
      const o=[...document.querySelectorAll('button[role="tab"]')].find(t=>
        (t.dataset.panel===panneau.id || t.getAttribute('aria-controls')===panneau.id));
      if(o?.getAttribute('aria-selected')==='false'){o.click();change=true;}
    }
    for(let n=racine.parentElement;n;n=n.parentElement) if(n.tagName==='DETAILS'&&!n.open){n.open=true;change=true;}
    return change || !racine.querySelector('.re-reserve')?.getClientRects().length;
  }
  function lancer(){
    const rappels=[...document.querySelectorAll('[data-reserve-cdc]')];
    rappels.forEach(poser);
    window.addEventListener('hashchange',()=>rappels.forEach(ouvrirLien));
    // La navigation Mission et l'ouverture native de la séance peuvent se faire après ce bloc.
    const realigner=()=>{
      const r=rappels.find(ouvrirLien);
      if(!r)return;
      setTimeout(()=>{
        // Une fiche peut rester visible à l'écran d'introduction, alors que le tableau est sur l'écran suivant.
        // On indique alors au mode Mission sa cellule, tout en préservant l'URL de partage de la fiche.
        const choix=r.querySelector('table.cdcf select[id]');
        const lien=location.href;
        if(document.body.classList.contains('ms') && choix && location.hash==='#'+r.id
            && !r.querySelector('.re-reserve')?.getClientRects().length){
          history.replaceState(history.state,'','#'+encodeURIComponent(choix.id));
          window.dispatchEvent(new Event('hashchange'));
          history.replaceState(history.state,'',lien);
        } else window.dispatchEvent(new Event('hashchange'));
      },0);
    };
    setTimeout(realigner,0);
    if(document.readyState!=='complete')window.addEventListener('load',()=>setTimeout(realigner,0),{once:true});
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',lancer,{once:true});else lancer();
})();
