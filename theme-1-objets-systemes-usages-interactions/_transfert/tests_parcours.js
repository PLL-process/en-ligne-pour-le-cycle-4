const info=document.querySelector("pre"), cadre=document.querySelector("iframe"); // Rapport visible et page locale.
const pause=ms=>new Promise(r=>setTimeout(r,ms)); // Laisser le mode mission finir la mise en page.
const attendre=()=>new Promise(r=>cadre.onload=r); // Rechargement complet.
function test(ok,raison){if(!ok)throw Error(raison);} // Arrêter ce cas au premier écart.
async function verifier(nom,largeur){ // Un élève fictif par page.
 cadre.width=largeur;let charge=attendre();cadre.src=nom+"#nouvelle-donnee";await charge;await pause(95); // Accès direct.
 const page=()=>cadre.contentDocument, elem=s=>page().querySelector(s), champ=s=>elem("#preuve-t1").shadowRoot.querySelector(s); // Exercice dans son contexte.
 const clic=s=>champ(s).click(),ecrire=(s,v)=>{champ(s).value=v;champ(s).dispatchEvent(new Event('input',{bubbles:true}));}; // Saisie.
 const visible=s=>champ(s).getBoundingClientRect().width>0; // Contrôle de rendu réel.
 test(visible("#avant"),"départ masqué "+[...page().querySelectorAll(".ms-cache,.seance-panel,.panneau")].filter(x=>x.contains(elem("#preuve-t1"))).map(x=>x.id+"."+x.className)); // Ancre et onglet.
 test(!visible("aside")&&!visible("#apres"),"réponse visible trop tôt");clic("#suivant");test(visible("#avant")&&champ("#message").textContent,"vide accepté"); // Garde.
 clic("#aide summary");clic("#aide details summary");test(visible("#methode"),"démarche"); // Deux aides.
 ecrire("#avant","TEST-avant <em>texte</em>");clic("#suivant");test(visible("#apres")&&!visible("aside"),"seconde étape"); // Seconde situation.
 ecrire("#apres","TEST-apres");clic("#suivant");test(visible("aside"),"modèle manquant");clic("#fait");clic("#lien"); // Relecture.
 test(elem("#preuve-t1").scrollWidth<=elem("#preuve-t1").clientWidth+1,"débordement"); // Mesurer le composant.
 cadre.contentWindow.dispatchEvent(new Event("beforeprint"));test(elem("#trace-t1").textContent.includes("TEST-apres")&&!elem("#trace-t1").textContent.includes(champ("aside p").textContent),"trace");cadre.contentWindow.dispatchEvent(new Event("afterprint")); // Vérifier le texte imprimé.
 charge=attendre();cadre.contentWindow.location.reload();await charge;await pause(80);test(visible("aside")&&champ("#lien").checked&&champ("#apres").value==="TEST-apres","reprise"); // Stockage réel.
 ecrire("#apres","TEST-modif");test(!visible("aside")&&!champ("#fait").checked,"validation périmée"); // Retrait du statut.
 const bouton=elem("#btnReset,#clear,#btnEffacer"); // Effacement de toute la page.
 if(bouton){bouton.click();if(bouton.id!=="clear")bouton.click();await pause(200);}else{clic("#btnEffacer");clic("#btnEffacer");} // Deux confirmations selon le gabarit.
 test(!localStorage.getItem("transfert-v1:"+nom.split("/").pop().replace(".html","")),"reste une réponse"); // Aucune donnée après effacement.
} // Fin d’un cas.
async function lancer(){ // Rapport pour chaque largeur.
 let ok=0;for(let largeur of [390,1024])for(let [i,nom] of pages.entries()){ // Téléphone et tablette.
  try{await verifier(nom,largeur);ok++;console.error("OK",i,largeur);}catch(e){console.error("NON",i,e.message);info.textContent+='\n'+largeur+' '+i+' '+e.message;} // Conserver toutes les anomalies.
  document.querySelector("h1").textContent=ok+" réussites · "+largeur+" px · page "+(i+1); // Progression.
 }console.error("FIN",ok);info.textContent+="\nFIN "+ok+"/"+(pages.length*2); // Résultat global.
} // Fin de la campagne.
lancer(); // Essais locaux exclusivement.
