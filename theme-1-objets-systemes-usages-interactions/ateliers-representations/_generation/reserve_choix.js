/* Réserve d'étiquettes pour les cases qui ont déjà un select, n°385–386.
   Le contrôle d'origine garde ses valeurs, événements et vérifications.
   Les options sont dérivées des contrôles, jamais d'un corrigé. */
(() => {
  'use strict';
  function activer(racine, controle, avant, titre, colonne, legende, cadreSelecteur = '.menu-case') {
    const champs = [...racine.querySelectorAll(controle)].filter(s => (s.id || (legende && s.dataset.reserveCle)) && s.closest(cadreSelecteur));
    if (!champs.length || !avant || racine.querySelector('.re-reserve')) return;
    const bouton = (texte, classe) => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = classe; b.textContent = texte; return b;
    };
    const lire = s => [...s.options].filter(o => o.value && !o.disabled);
    const nom = s => s.getAttribute('aria-label') || s.labels?.[0]?.textContent?.trim() || s.id || s.dataset.reserveCle;
    const groupe = s => legende ? s.closest('fieldset').querySelector('legend').textContent.trim() : colonne ? s.closest('td').cellIndex : 0;
    const reserve = document.createElement('div');
    reserve.className = 're-reserve'; reserve.setAttribute('role','group'); reserve.setAttribute('aria-label',titre);
    const indication = document.createElement('p');
    indication.className = 're-guide';
    indication.textContent = 'Touche une case puis une étiquette, ou une étiquette puis sa case.';
    const groupes = document.createElement('div'); groupes.className = 're-groupes';
    const banque = document.createElement('div'); banque.className = 're-banque';
    const message = document.createElement('p');
    message.className = 're-annonce'; message.setAttribute('role','status');
    const effacer = bouton('Vider la case', 're-effacer'); effacer.hidden = true;
    reserve.append(indication, groupes, banque, effacer, message);
    avant.parentNode.insertBefore(reserve, avant.nextSibling);
    const cases = new Map(), boutons = new Map(), onglets = new Map();
    const texte = o => o.textContent.replace(/\s+/g,' ').trim();
    let famille = groupe(champs[0]), cible = null, pris = null;
    const options = new Map();
    for (const s of champs) {
      const g = groupe(s);
      if (!options.has(g)) options.set(g,new Set());
      lire(s).forEach(o => options.get(g).add(texte(o)));
      const b = bouton('', 're-cible');
      const cadre = s.closest(cadreSelecteur);
      b.dataset.reserveCible = s.id || s.dataset.reserveCle;
      const desc = s.getAttribute('aria-describedby');
      if (desc) b.setAttribute('aria-describedby',desc);
      cadre.insertBefore(b,s);
      cadre.classList.add('re-active');
      s.tabIndex = -1;
      cases.set(s,b);
      s.addEventListener('change', () => repeindreCases());
      b.addEventListener('click', () => {
        if (pris !== null && famille === g) {
          const o = lire(s).find(o => texte(o) === pris);
          if (!o) { message.textContent = 'Cette étiquette ne va pas dans cette case. Choisis-en une de cette case.'; cible = s; pris = null; peindre(); return; }
          poser(s,o.value); return;
        }
        famille = g; cible = s; pris = null; peindre();
        message.textContent = nom(s) + ' : choisis une étiquette dans la réserve.';
      });
    }
    for (const [g, textes] of options) {
      if (colonne || legende) {
        const s = champs.find(s => groupe(s) === g);
        const b = bouton(legende ? g : s.closest('td').dataset.col || 'Colonne '+(g+1), 're-onglet');
        groupes.append(b); onglets.set(g,b);
        b.addEventListener('click', () => { famille=g; cible=null; pris=null; peindre(); });
      }
      const bloc = document.createElement('div'); bloc.className = 're-options';
      banque.append(bloc);
      const liste = [];
      for (const t of textes) {
        const b = bouton(t,'re-etiquette');
        bloc.append(b); liste.push([t,b]);
        b.addEventListener('click', () => {
          if (cible && groupe(cible) === g) {
            const o = lire(cible).find(o => texte(o) === t);
            if (o) { poser(cible,o.value); return; }
          }
          pris = pris === t ? null : t;
          peindre();
          message.textContent = pris === null ? 'Étiquette reposée.' : 'Étiquette choisie. Touche sa case.';
        });
      }
      boutons.set(g,{bloc,liste});
    }
    if (colonne || legende) {
      const papier=document.createElement('p');
      papier.className='re-papier';
      papier.textContent=[...options].map(([g,ts]) => onglets.get(g).textContent+' : '+[...ts].join(' · ')).join('  |  ');
      reserve.after(papier);
    }
    function repeindreCases(){
      for (const [s,b] of cases){
        const o=s.selectedOptions[0], t=s.value && o ? texte(o) : 'Case vide';
        b.textContent = t;
        b.setAttribute('aria-label',nom(s) + ' — ' + t);
        b.setAttribute('aria-pressed',String(s===cible));
        if (legende) b.setAttribute('aria-invalid',s.getAttribute('aria-invalid') || 'false');
      }
    }
    function peindre(){
      repeindreCases();
      const admis = cible ? new Set(lire(cible).map(texte)) : null;
      for (const [g,{bloc,liste}] of boutons) {
        bloc.hidden = g !== famille;
        for (const [t,b] of liste) {
          b.hidden = !!admis && groupe(cible) === g && !admis.has(t);
          b.setAttribute('aria-pressed',String(famille===g && t===pris));
        }
      }
      onglets.forEach((b,g)=>b.setAttribute('aria-pressed',String(g===famille)));
      effacer.hidden = !cible || !cible.value;
    }
    function poser(s,v) {
      s.value=v;
      if (!legende) s.dispatchEvent(new Event('input',{bubbles:true}));
      s.dispatchEvent(new Event('change',{bubbles:!legende}));
      cible=null; pris=null; peindre();
      const b=cases.get(s); b.focus({preventScroll:true});
      message.textContent = b.getAttribute('aria-label');
    }
    effacer.addEventListener('click',()=> { if(cible) poser(cible,''); });
    racine.addEventListener('focusin',()=>repeindreCases());
    racine.addEventListener('click',e=> { if (e.target.closest('button:not(.re-cible):not(.re-etiquette):not(.re-onglet):not(.re-effacer)')) setTimeout(peindre,0); });
    window.addEventListener('pageshow',peindre);
    peindre();
  }
  function lancer(){
    for (const id of ['bac_a','bac_c']) {
      const r=document.getElementById(id);
      if (r?.classList.contains('bac')) activer(r,'.bac-ctrl select',r.querySelector('.bac-dessin'),'Étiquettes de la bête à cornes',false);
    }
    for (const r of document.querySelectorAll('[data-reserve-rappel-station]')) {
      activer(r,'select[data-emplacement]',r.querySelector('.station-rappel-plan'),'Étiquettes du schéma de rappel',false,true);
      r.querySelector('.station-rappel-plan')?.addEventListener('click', e => {
        const repere = e.target.closest('[data-repere]');
        const cible = repere && r.querySelector('[data-reserve-cible="station-rappel-case-' + repere.dataset.repere + '"]');
        if (cible) { cible.click(); cible.focus({preventScroll:true}); }
      });
    }
    for (const r of document.querySelectorAll('[data-reserve-bac-menu]')) {
      activer(r,'.menus-schema .ms-menu select',r.querySelector('.menus-schema > .ms-dessin'),'Étiquettes de la bête à cornes',false,false,'.ms-menu');
    }
    for (const r of document.querySelectorAll('[data-reserve-cdc]')) {
      activer(r,'table.cdcf .case-menu select',r.querySelector('.tableau-menus > .defile'),'Étiquettes du cahier des charges',true);
    }
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',lancer,{once:true}); else lancer();
})();
