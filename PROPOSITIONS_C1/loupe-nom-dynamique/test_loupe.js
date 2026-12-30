const assert=require('node:assert/strict');let callback,observed=[];class MutationObserver{constructor(f){callback=f} observe(el,o){observed.push([el,o])}};
  function nommerImage(img){
    if (!img.classList.contains("loupe-cliquable") || img.dataset.loupe === "non" || img.closest(".loupe-fond")) return;
    img.setAttribute("aria-label", img.alt ? "Agrandir l'image : " + img.alt : "Agrandir l'image");
  }
  // Observer uniquement les images déjà armées, sans observer aria-label lui-même.
  var observateurAlt = typeof MutationObserver === "function" ? new MutationObserver(function(mutations){
    mutations.forEach(function(m){ nommerImage(m.target); });
  }) : null;


function make(alt,armed=true,opt="",overlay=false){return {alt,attrs:{},classList:{contains:()=>armed},dataset:{loupe:opt},closest:()=>overlay,setAttribute(k,v){this.attrs[k]=v}}}
let a=make('Tour de guet'), b=make('Autre image'), x=make('Exclue',false), y=make('Opt-out',true,'non'), z=make('Overlay',true,'',true);
      nommerImage(a);
      if (observateurAlt) observateurAlt.observe(a, {attributes:true, attributeFilter:["alt"]});
assert.equal(a.attrs['aria-label'],"Agrandir l'image : Tour de guet");assert.deepEqual(observed[0][1],{attributes:true,attributeFilter:['alt']});a.alt='Réseau 2024/2026';callback([{target:a}]);assert.equal(a.attrs['aria-label'],"Agrandir l'image : Réseau 2024/2026");a.alt='';callback([{target:a}]);assert.equal(a.attrs['aria-label'],"Agrandir l'image");a.alt='Retour Q1';callback([{target:a},{target:b},{target:x},{target:y},{target:z}]);assert.equal(a.attrs['aria-label'],"Agrandir l'image : Retour Q1");assert.equal(b.attrs['aria-label'],"Agrandir l'image : Autre image");for(const i of [x,y,z]) assert.equal(i.attrs['aria-label'],undefined);console.log('9 assertions GREEN (DOM simulé)');