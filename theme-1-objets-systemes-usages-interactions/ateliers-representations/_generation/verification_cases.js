(() => {
  'use strict';
  function poser() {
    const source = document.getElementById('donnees-page');
    const config = document.getElementById('verification-cases-mission-config');
    if (!source || !config) return;
    let d, noms;
    try { d=JSON.parse(source.textContent); noms=new Set(JSON.parse(config.textContent)); } catch(_){return;}
    Object.values(d.exercices || {}).forEach(ex => (ex.widgets || []).forEach(w => {
      if (w.type !== 'cases' || !noms.has(w.name) || !w.bonnes?.length) return;
      const inputs=[...document.querySelectorAll('input[type="checkbox"][name="'+CSS.escape(w.name)+'"]')];
      const groupe=inputs[0]?.closest('fieldset');
      if(!groupe || !inputs.every(c=>groupe.contains(c)) || groupe.querySelector('.verif-cases-mission')) return;
      const attendus=new Set(w.bonnes);
      const zone=document.createElement('div'); zone.className='verif-cases-mission';
      const bouton=document.createElement('button'); bouton.type='button'; bouton.className='btn small';
      bouton.textContent='Vérifier mes cases'; bouton.dataset.verifierCases=w.name;
      const retour=document.createElement('p'); retour.id=w.name+'-verdict-local'; retour.setAttribute('role','status');
      bouton.setAttribute('aria-controls',retour.id);
      zone.append(bouton,retour);groupe.append(zone);
      groupe.addEventListener('change',()=> {retour.textContent='';retour.removeAttribute('data-verdict');});
      bouton.addEventListener('click',()=>{
        const choisis=new Set(inputs.filter(c=>c.checked).map(c=>c.value));
        const manquent=[...attendus].filter(v=>!choisis.has(v)).length;
        const hors=[...choisis].filter(v=>!attendus.has(v)).length;
        if(!choisis.size){retour.dataset.verdict='vide';retour.textContent='Coche les cases qui correspondent à ta réponse.';}
        else if(!manquent&&!hors){retour.dataset.verdict='juste';retour.textContent='✓ Correct : toutes les bonnes cases, et aucune autre.';}
        else {
          retour.dataset.verdict='revoir';
          const a=manquent ? manquent+' choix à ajouter' : '';
          const b=hors ? hors+' choix à retirer' : '';
          retour.textContent='À revoir : '+[a,b].filter(Boolean).join(' et ')+'. '+(w.indice||'Relis la consigne et vérifie chaque proposition.');
        }
      });
    }));
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',poser,{once:true});else poser();
})();
