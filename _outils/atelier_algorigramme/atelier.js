/* Le graphe affiché et le moteur emploient les mêmes identifiants de nœuds et de liaisons. */
(() => { // Isoler le moteur du script de chaque séance.
  "use strict"; // Signaler les erreurs de saisie.
  function lire(op, s) { // Évaluer une condition avec les entrées de cet essai.
    const [nom,champ,valeur,limite] = op; // Décomposer l'expression déclarative.
    switch(nom) { // Une opération explicite par symbole de décision.
      case "non": return !lire(champ,s); // Inverser le résultat.
      case "et": return lire(champ,s) && lire(valeur,s); // Les deux conditions sont nécessaires.
      case "ou": return lire(champ,s) || lire(valeur,s); // Une condition suffit.
      case "val": return Boolean(s[champ]); // Lire une présence.
      case "<": return s[champ] < valeur; // Seuil strict inférieur.
      case "<=": return s[champ] <= valeur; // Inclure la borne supérieure.
      case ">": return s[champ] > valeur; // Seuil strict supérieur.
      case ">=": return s[champ] >= valeur; // Inclure la borne inférieure.
      case "eq": return s[champ] === valeur; // Reconnaître un matériau.
      case "index": return Boolean(s[champ][s[valeur]-1]); // Lire l'organe courant.
      case "serieLt": case "serieLe": { // Relever le délai de la tentative courante.
        const v=s[champ][Math.min(s[valeur]-1,s[champ].length-1)]; // La dernière mesure persiste.
        return nom==="serieLt" ? v<limite : v<=limite; // Comparer suivant l'étiquette posée.
      } // Fin du capteur temporisé.
      case "lireSerie": { // Un capteur change au cours du scénario.
        const i=s.indices[champ] || 0; // Nombre de lectures déjà effectuées.
        s.indices[champ]=i+1; // Avancer à la lecture suivante.
        return s[champ][Math.min(i,s[champ].length-1)]; // Conserver le dernier état après la série.
      } // Fin de la lecture pour une reprise.
      default: throw Error("Condition inconnue : "+nom); // Rendre explicite toute erreur de fabrication.
    } // Fin de l'évaluation.
  } // Fin du lecteur de conditions.
  function parcours(cfg, reponses, essai) { // Exécuter un tour sans consulter son corrigé.
    const s={n:0,d:0,indices:{},...essai.entree}; // Réinitialiser les entrées et les compteurs.
    const pas=[],sorties=[]; // Garder le trajet et les commandes effectivement produites.
    let id="start", arc="", arrive=false; // Commencer au terminal.
    while(id && pas.length < 65) { // Borner les constructions qui ne sortent jamais d'une boucle.
      const bloc=cfg.noeuds[id]; // Retrouver la forme active.
      const cle=bloc.choix.length ? reponses[id] : bloc.texte; // Utiliser exclusivement l'étiquette déposée.
      const [texte,op]=cfg.etiquettes[cle] || [cle,null]; // Les libellés fixes sans opération sont descriptifs.
      let suivant=bloc.suite, detail=texte, direction=""; // Préparer le pas courant.
      if(bloc.forme==="diamond") { // Évaluer le test dans le losange.
        const oui=lire(op,s); suivant=bloc.suite[oui?0:1]; direction=oui?"oui":"non"; detail+=" → "+(oui?"Oui":"Non"); // Choisir une seule liaison.
      } else if(op) { // Exécuter l'opération du rectangle.
        if(op[0]==="sortie") sorties.push(op[1]); // Mémoriser l'effet de la commande.
        if(op[0]==="afficher") {const valeur="Écran · "+s[op[1]];sorties.push(valeur);detail+=" → "+s[op[1]]} // Afficher la valeur du compteur à cet instant.
        if(op[0]==="inc") {s[op[1]]=(s[op[1]]||0)+1; detail+=" → "+s[op[1]]} // Rendre le compteur visible.
        if(op[0]==="set") {s[op[1]]=op[2]; detail+=" → "+op[2]} // Rendre visible l'initialisation.
      } // Fin de l'instruction.
      pas.push({id,arc,detail,sorties:[...sorties]}); // Photo du système après ce pas.
      arc=suivant ? id+"-"+(direction || "suite") : ""; // Même identifiant que celui du dessin.
      if(suivant && suivant===cfg.boucle && arrive) { // Une surveillance fait un tour et revient à la lecture.
        pas.push({id:suivant,arc,detail:"Retour à la lecture du capteur.",sorties:[...sorties]}); id=null; // Marquer le retour.
      } else { id=suivant; if(id===cfg.boucle) arrive=true } // Continuer sur la branche réellement choisie.
    } // Fin du tour ou du programme ponctuel.
    return {pas,sorties,bloque:Boolean(id),compteur:s.d}; // Rendre les observations, sans interpréter la réponse.
  } // Fin de l'exécution.
  function conforme(cfg,execution,essai) { // Comparer les effets, pas les mots posés sur le schéma.
    const compte=cfg.code!=="autotest" || execution.compteur===essai.entree.organes.filter(v=>!v).length; // Compter tous les défauts.
    return !execution.bloque && compte && JSON.stringify(execution.sorties)===JSON.stringify(essai.sorties); // Accepter les solutions équivalentes.
  } // Fin de la validation comportementale.
  function installer(root) { // Un espace autonome par algorigramme.
    const cfg=JSON.parse(root.querySelector("script[type='application/json']").textContent); // Données issues du cours.
    const get=s=>root.querySelector(s), tous=s=>Array.from(root.querySelectorAll(s)); // Limiter les sélecteurs à cet atelier.
    const rep={}, boutons={}, cle=cfg.stockage; // Sauvegarder chaque construction avec sa séance.
    const boite=get("dialog"), options=get(".ag-options"), retour=get(".ag-trace"), bilan=get(".ag-bilan"); // Contrôles accessibles.
    let cas=0, prevision="", execution=null, index=0, timer=null, actif=null, joue=false; // État de l'essai.
    const charger=()=>{try{return JSON.parse(localStorage.getItem(cle)||"{}")||{}}catch{return {}}}; // Accepter un stockage vide ou indisponible.
    const precedent=charger(); // Lire les étiquettes déjà déposées.
    if(!precedent.rep && cle.startsWith("algoDomotiqueV12Atelier:")){ // Reprendre les constructions de la version précédente du TP.
      try{const phase={couloir:1,lumiere:2,presence:3}[cfg.code];const ancienne=JSON.parse(localStorage.getItem("algoDomotiqueV12Zone"+phase)||"[]");const br=JSON.parse(localStorage.getItem("algoDomotiqueV12State")||"{}").br||{};precedent.rep={}; // Les points acquis gardent leur stockage d'origine.
        const actions={allumer:"on",eteindre:"off",attendre10:"att"}; // Traduction des étiquettes de la minuterie.
        if(phase===1){const suite=ancienne.filter(k=>actions[k]);["a","b","c"].forEach((id,i)=>{if(suite[i])precedent.rep[id]=actions[suite[i]]})} // Garder le véritable ordre de l'élève.
        else {if(ancienne.includes("testNuit"))precedent.rep.t0="nuit";if(phase===3 && ancienne.includes("testPres"))precedent.rep.t1="pres";const oui=phase===2?br.b2oui:br.b3presOui;const non=phase===2?br.b2non:br.b3presNon===br.b3lumNon?br.b3lumNon:null;if(actions[oui])precedent.rep.oui=actions[oui];if(actions[non])precedent.rep.non=actions[non]} // Restaurer uniquement les branches transposables.
      }catch{ /* Une ancienne sauvegarde incomplète laisse les formes disponibles. */ }
    } // Lire une seule fois à l'ouverture.
    cas=Number.isInteger(precedent.cas)&&cfg.essais[precedent.cas]?precedent.cas:0; // Restaurer un scénario valide.
    prevision=typeof precedent.prevision==="string"?precedent.prevision:""; // Restaurer la prévision.
    let luxLibre=Number.isInteger(precedent.luxLibre)?precedent.luxLibre:null; // Une mesure libre complète les trois essais imposés du hall.
    joue=precedent.joue===true; // Restaurer la preuve du dernier trajet dans le même scénario.
    function sauver(){try{localStorage.setItem(cle,JSON.stringify({rep,cas,prevision,joue,luxLibre}))}catch{/* L'atelier reste utilisable sans stockage. */}} // Enregistrer chaque geste.
    function nom(k){return cfg.etiquettes[k]?.[0] || k} // Nommer une commande et une condition.
    function arreter(){clearInterval(timer);timer=null;get(".ag-lire").textContent="Jouer le trajet"} // Pause sans perte de la position.
    function effacerTrace(){arreter(); execution=null;index=0;joue=false;tous(".ag-actif").forEach(e=>e.classList.remove("ag-actif"));retour.textContent="";bilan.textContent="";get(".ag-etat").textContent="Aucune commande exécutée.";afficherLampe([])} // Un essai ne survit pas à une modification.
    function etiqueter(g, lignes){ // Centrer les lignes d'une étiquette sans modifier la taille du symbole.
      const txt=g.querySelector("text"); const x=txt.getAttribute("x"), y=Number(g.dataset.cy); txt.replaceChildren(); // Réutiliser la zone de texte du dessin.
      lignes.forEach((v,i)=>{const t=document.createElementNS("http://www.w3.org/2000/svg","tspan");t.setAttribute("x",x);t.setAttribute("y",y+(i-(lignes.length-1)/2)*15+4);t.textContent=v;txt.append(t)}); // Centrer sur le nœud.
    } // Fin de l'étiquetage.
    function dessiner(id){ // Mettre à jour la représentation de la réponse.
      const g=boutons[id], choix=rep[id], lettre=g.dataset.lettre; // Retrouver la case.
      etiqueter(g,choix?cfg.lignes[choix]:[lettre+" · Compléter"]); // Afficher le texte dans la forme même.
      g.classList.toggle("ag-rempli",Boolean(choix)); // Rendre l'emplacement vide reconnaissable.
      g.setAttribute("aria-label",lettre+" · "+g.dataset.role+" · "+(choix?nom(choix):"Choisir une étiquette")); // Nom accessible.
    } // Fin du dessin d'une case.
    function ouvrir(id){ // Ouvrir la palette au toucher ou au clavier.
      arreter();actif=id;options.replaceChildren();get(".ag-titre-palette").textContent=boutons[id].dataset.lettre+" · "+boutons[id].dataset.role; // Désigner la case.
      cfg.noeuds[id].choix.forEach(k=>{ // Toutes les propositions ont la même présentation.
        const b=document.createElement("button");b.type="button";b.textContent=nom(k);b.setAttribute("aria-pressed",String(rep[id]===k)); // Une option par étiquette.
        b.addEventListener("click",()=>{rep[id]=k;dessiner(id);effacerTrace();sauver();boite.close();retour.textContent="Étiquette posée. "+Object.keys(rep).length+" / "+Object.keys(boutons).length+" formes complétées.";root.dispatchEvent(new CustomEvent("ag-modification",{bubbles:true}))}); // Modifier puis revenir à la forme.
        options.append(b); // Compléter la palette.
      }); // Fin des propositions.
      boite.showModal();options.firstElementChild.focus(); // Placer le focus dans la palette.
    } // Fin de l'ouverture d'une palette.
    tous("g[data-place]").forEach(g=>{ // Activer les seules formes à compléter.
      const id=g.dataset.place;boutons[id]=g;if(cfg.noeuds[id].choix.includes(precedent.rep?.[id]))rep[id]=precedent.rep[id]; // Restaurer une réponse encore proposée.
      dessiner(id);g.addEventListener("click",()=>ouvrir(id)); // Toucher ou cliquer dans la forme.
      g.addEventListener("keydown",ev=>{if(["Enter"," "].includes(ev.key)){ev.preventDefault();ouvrir(id)}}); // Accès clavier.
    }); // Fin de pose des contrôles.
    get(".ag-fermer").onclick=()=>boite.close();boite.addEventListener("close",()=>boutons[actif]?.focus()); // Retour clavier à la forme.
    const curseur=get(".ag-capteur input"); // Régler librement le capteur du hall.
    const situation=()=>curseur && luxLibre!==null ? {titre:luxLibre+" lux",entree:{lux:luxLibre},sorties:[luxLibre<50?"on":"off"]} : cfg.essais[cas]; // Employer la mesure effectivement affichée.
    function afficherLux(){if(curseur){const v=situation().entree.lux;curseur.value=v;get(".ag-capteur output").textContent=v+" lux"}} // Synchroniser le curseur et son libellé.
    function afficherLampe(sorties){const l=get(".ag-lampe");if(!l)return;const etat=sorties.filter(v=>["on","off","fort","veille"].includes(v)).at(-1);l.classList.toggle("ag-allumee",Boolean(etat && etat!=="off"));l.querySelector("strong").textContent=etat?({on:"Lampe allumée",off:"Lampe éteinte",fort:"Pleine puissance",veille:"En veille · 30 %"}[etat]):"Lampe éteinte au départ"} // Répercuter la dernière commande qui agit sur la lampe.
    const radios=tous(".ag-cas input");radios[cas].checked=luxLibre===null;afficherLux(); // Préparer le sélecteur d'essais.
    radios.forEach((el,i)=>el.addEventListener("change",()=>{cas=i;luxLibre=null;afficherLux();prevision="";get(".ag-prevision").value="";effacerTrace();sauver()})); // Une nouvelle situation appelle une nouvelle prévision.
    if(curseur)curseur.oninput=()=>{luxLibre=Number(curseur.value);radios.forEach(r=>r.checked=false);afficherLux();prevision="";get(".ag-prevision").value="";effacerTrace();sauver()}; // Prévoir à nouveau après un changement de lumière.
    get(".ag-prevision").value=prevision;get(".ag-prevision").oninput=e=>{prevision=e.target.value;sauver()}; // Prévoir en quelques mots.
    function complet(){const manque=Object.keys(boutons).find(k=>!rep[k]);if(manque){retour.textContent="Complète la forme "+boutons[manque].dataset.lettre+" avant de lancer un essai.";boutons[manque].focus();return false}return true} // Refuser une copie vide.
    function avancer(){ // Montrer un pas de l'essai courant.
      if(!complet())return false; // Chaque case doit être renseignée.
      if(!prevision.trim()){retour.textContent="Écris ta prévision avant d’essayer.";get(".ag-prevision").focus();return false} // Distinguer prévision et essai.
      if(!execution || index>=execution.pas.length){execution=parcours(cfg,rep,situation());index=0;bilan.textContent=""} // Rejouer depuis le début.
      const courant=execution.pas[index++];tous(".ag-actif").forEach(e=>e.classList.remove("ag-actif")); // Effacer la surbrillance précédente.
      get('[data-noeud="'+courant.id+'"]').classList.add("ag-actif");if(courant.arc)get('[data-arc="'+courant.arc+'"]').classList.add("ag-actif"); // Montrer la liaison et la forme atteintes.
      retour.textContent=index+" / "+execution.pas.length+" · "+courant.detail; // Annoncer le pas courant.
      afficherLampe(courant.sorties);get(".ag-etat").textContent=courant.sorties.length?courant.sorties.map(nom).join(" → "):"Aucune commande exécutée."; // Afficher les effets dans l'ordre.
      if(index===execution.pas.length){arreter();joue=true;sauver();const ok=conforme(cfg,execution,situation());bilan.textContent=execution.bloque?"Le trajet se répète encore après 65 étapes. Vérifie comment le compteur et la condition permettent de sortir de la boucle.":ok?"Ce trajet respecte le besoin pour cet essai. Essaie une autre situation.":"Ce trajet ne produit pas le résultat demandé. Compare la sortie suivie et l’action atteinte avec ta prévision."} // Retour formatif sans donner le corrigé.
      return true; // Pas effectivement joué.
    } // Fin de la lecture pas à pas.
    get(".ag-pas").onclick=()=>{arreter();avancer()}; // Un clic, une instruction.
    get(".ag-lire").onclick=()=>{if(timer!==null){arreter();return}if(!avancer())return;if(index<execution.pas.length){timer=setInterval(avancer,850);get(".ag-lire").textContent="Pause"}}; // Lecture avec pause.
    root.verifierConstruction=()=>{if(!complet())return null;if(!joue){retour.textContent="Joue un trajet jusqu’à son terme avant de vérifier ta construction.";return null}const e=cfg.essais.find(v=>!conforme(cfg,parcours(cfg,rep,v),v));bilan.textContent=e?"À reprendre. Essaie le cas « "+e.titre+" » et suis les flèches.":"Tous les essais respectent le besoin.";return !e}; // Vérifier par exécution de tous les cas.
    get(".ag-verifier").onclick=()=>{const ok=root.verifierConstruction();if(ok!==null)root.dispatchEvent(new CustomEvent("ag-verifie",{bubbles:true,detail:{ok}}))}; // Transmettre le résultat au bilan de la séance.
    get(".ag-papier").onclick=()=>{ // Imprimer une version vierge sans modifier la copie élève.
      arreter();const frame=document.createElement("iframe");frame.title="Fiche élève à imprimer";frame.style.cssText="position:fixed;left:-200vw;width:800px;height:900px";document.body.append(frame); // Ouvrir un document d'impression local.
      const d=frame.contentDocument;d.open();d.write('<!doctype html><html lang="fr"><meta charset="utf-8"><title>Fiche élève</title><style>@page{size:A4;margin:13mm}body{font:15px Arial;color:black}svg{display:block;width:100%;height:auto;max-height:190mm}svg text{font:13px Arial}g.ag-node polygon,g.ag-node ellipse{fill:white;stroke:black}g.ag-edge path{fill:none;stroke:black}g.ag-edge polygon{fill:black}p{line-height:1.55}</style><body></body></html>');d.close(); // Mise en page papier.
      const h=d.createElement("h1");h.textContent=cfg.titre;d.body.append(h);const p=d.createElement("p");p.textContent=cfg.mission;d.body.append(p);const svg=get(".ag-dessin").cloneNode(true); // Copier le dessin.
      svg.querySelectorAll("[data-place]").forEach(g=>{g.querySelector("text").textContent=g.dataset.lettre+" · ……………"});svg.querySelectorAll("[tabindex]").forEach(g=>g.removeAttribute("tabindex"));d.body.append(svg); // Vider les étiquettes.
      const q=d.createElement("p");q.textContent="Pour le cas « "+situation().titre+" », indique le chemin suivi, puis explique l’effet de la commande.\n";d.body.append(q);frame.contentWindow.addEventListener("afterprint",()=>frame.remove(),{once:true});frame.contentWindow.focus();frame.contentWindow.print(); // Imprimer le cas sélectionné.
    }; // Fin de la fiche vierge.
    root.agTrace=()=>Object.entries(boutons).map(([id,g])=>g.dataset.lettre+" · "+(rep[id]?nom(rep[id]):"à compléter")).join(" / "); // Le bilan reprend les étiquettes réellement visibles.
    root.agEffacer=()=>{try{localStorage.removeItem(cle)}catch{ /* Une séance privée peut interdire la persistance. */ }}; // Participer à l’effacement volontaire de la page.
    root.agPret=true; // Repère pour les contrôles du dépôt.
  } // Fin de l'installation.
  document.addEventListener("DOMContentLoaded",()=>document.querySelectorAll(".ag-atelier").forEach(installer)); // Installer tous les ateliers de la page après construction du document.
})(); // Fin du moteur partagé.
